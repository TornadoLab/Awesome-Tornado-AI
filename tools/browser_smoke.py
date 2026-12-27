"""Optional Playwright checks over local HTTP or a deployed HTTPS site, plus offline HTML.

Install Playwright separately; --chromium accepts an existing browser.
Counts and route expectations follow the canonical catalog.
"""
from __future__ import annotations
import argparse
import base64
import csv
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading

from playwright.sync_api import sync_playwright
from catalog import ROOT, load, load_resources, load_ai_tasks, safe_url
from standalone import render


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def changed_pixels(page, before: bytes, after: bytes) -> float:
    """Compare rendered PNG pixels, without needing an image-library dependency."""
    frames = ['data:image/png;base64,' + base64.b64encode(b).decode('ascii')
              for b in (before, after)]
    return page.evaluate('''async frames => {
      const images = await Promise.all(frames.map(src => new Promise((resolve, reject) => {
        const image = new Image();
        image.onload = () => resolve(image); image.onerror = reject; image.src = src;
      })));
      const canvas = document.createElement('canvas');
      canvas.width = images[0].width; canvas.height = images[0].height;
      const ctx = canvas.getContext('2d', {willReadFrequently:true});
      const pixels = images.map(image => {
        ctx.clearRect(0, 0, canvas.width, canvas.height); ctx.drawImage(image, 0, 0);
        return ctx.getImageData(0, 0, canvas.width, canvas.height).data;
      });
      let changed = 0;
      for (let i = 0; i < pixels[0].length; i += 4) {
        if ([0,1,2].some(c => Math.abs(pixels[0][i+c] - pixels[1][i+c]) > 12)) changed++;
      }
      return changed / (canvas.width * canvas.height);
    }''', frames)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium', help='Installed Chromium executable; defaults to Playwright Chromium')
    parser.add_argument('--url', help='Test a deployed HTTPS site instead of starting local HTTP')
    parser.add_argument('--output', type=Path, default=ROOT/'review'/'browser')
    args = parser.parse_args()
    if args.url and not safe_url(args.url):
        parser.error('--url must be an HTTPS URL without embedded credentials')
    args.output.mkdir(parents=True, exist_ok=True)
    papers, _, config, routes = load()
    resources = load_resources(papers)['items']
    total = len(papers)
    checks, errors, failed_requests = [], [], []

    def record(name):
        checks.append(name)
        print('PASS', name, flush=True)

    def observe(page):
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('requestfailed', lambda r: failed_requests.append(r.url))
        page.on('response', lambda r: failed_requests.append(f'{r.status} {r.url}') if r.status >= 400 else None)
        page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)

    server = thread = None
    if args.url:
        origin = args.url
    else:
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(ROOT/'docs')))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        origin = f'http://127.0.0.1:{server.server_port}/'
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=args.chromium, headless=True)
            ctx = browser.new_context(viewport={'width':1440, 'height':1200}, device_scale_factor=1,
                                      accept_downloads=True, reduced_motion='no-preference')
            page = ctx.new_page()
            observe(page)
            response = page.goto(origin, wait_until='networkidle')
            assert response and response.ok, f'Page load failed: {origin}'
            count_text=page.locator('#stat-count').inner_text()
            assert count_text == str(total),(count_text,total,errors,failed_requests)
            assert page.locator('.paper-card').count() == min(12, total)
            record('HTTP(S) desktop render with catalog-derived counts')
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            record('Desktop: no horizontal overflow')
            page.screenshot(path=str(args.output/'desktop.png'))

            # Compare actual artwork pixels with the radar hidden: changing CSS values
            # or a moving radar alone must not pass a test for a moving tornado.
            flow = page.locator('.vortex-flow').first
            frame = page.locator('.storm-frame')
            page.locator('.radar-sweep').evaluate("e=>e.style.visibility='hidden'")
            offset = flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset')
            before = frame.screenshot(path=str(args.output/'motion-0.png'), animations='allow')
            page.wait_for_timeout(600)
            assert flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset') != offset
            after = frame.screenshot(path=str(args.output/'motion-1.png'), animations='allow')
            assert changed_pixels(page, before, after) > .005
            record('Tornado visibly changes rendered pixels with the radar hidden')
            page.locator('#motion-toggle').click()
            assert page.locator('#motion-toggle').get_attribute('aria-pressed') == 'true'
            # CSS pause is asynchronous. Wait for every animation's ready promise
            # and a painted frame before comparing both time and rendered pixels.
            paused_times = frame.evaluate('''async e => {
              const animations = e.getAnimations({subtree:true});
              await Promise.all(animations.map(a => a.ready));
              await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
              return animations.map(a => [a.playState, a.currentTime]);
            }''')
            assert paused_times and all(state == 'paused' for state, _ in paused_times)
            offset = flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset')
            before = frame.screenshot(animations='allow')
            page.wait_for_timeout(250)
            assert flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset') == offset
            assert frame.evaluate('e=>e.getAnimations({subtree:true}).map(a=>[a.playState,a.currentTime])') == paused_times
            after = frame.screenshot(animations='allow')
            drift = changed_pixels(page, before, after)
            if drift:
                (args.output/'paused-before.png').write_bytes(before)
                (args.output/'paused-after.png').write_bytes(after)
            assert drift == 0, f'Artwork still changed while paused ({drift:.6%} of pixels)'
            record('Pause control freezes tornado flow')
            page.locator('#motion-toggle').click()
            page.wait_for_timeout(150)
            assert flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset') != offset
            record('Play control resumes tornado flow')
            page.locator('.radar-sweep').evaluate("e=>e.style.removeProperty('visibility')")
            page.evaluate('scrollTo(0,document.body.scrollHeight)')
            page.wait_for_function("document.querySelector('.hero-visual').classList.contains('motion-paused')")
            page.evaluate('scrollTo(0,0)')
            page.wait_for_function("!document.querySelector('.hero-visual').classList.contains('motion-paused')")
            record('Artwork pauses outside viewport and resumes on return')

            page.locator('#collection').evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
            page.screenshot(path=str(args.output/'desktop-collection.png'))
            page.locator('#search').fill('AgentCaster')
            assert page.locator('.paper-card').count() == 1
            record('English search')
            page.locator('[data-open="agentcaster2025"]').first.click()
            assert page.locator('#paper-dialog').is_visible()
            assert '12' in page.locator('#dialog-body').inner_text()
            assert page.locator('.source-list a').count() > 0
            page.screenshot(path=str(args.output/'desktop-dialog.png'))
            record('Paper dialog includes horizon and primary provenance')
            page.keyboard.press('Escape')
            assert not page.locator('#paper-dialog').is_visible()
            record('Keyboard dialog dismissal')
            page.locator('#papers [data-save="agentcaster2025"]').click()
            assert page.locator('#saved-count').inner_text() == '1'
            page.reload(wait_until='networkidle')
            assert page.locator('#saved-count').inner_text() == '1'
            assert page.locator('#search').input_value() == 'AgentCaster'
            record('Reading list and URL search persist across same-origin reload')
            page.locator('#clear-filters').click()
            page.locator('#saved-toggle').click()
            assert page.locator('.paper-card').count() == 1
            record('Saved reading-list filtering')
            page.locator('#clear-filters').click()
            page.locator('#search').fill('雷达')
            assert page.locator('.paper-card').count() > 0
            record('Chinese annotation search')
            page.locator('#clear-filters').click()
            page.locator('#scope').select_option('transfer')
            transfers = sum(p['scope']=='transfer' for p in papers)
            assert page.locator('#result-count').inner_text().startswith(f'{transfers} ')
            assert set(page.locator('.paper-bottom .scope').all_text_contents()) == {'transfer'}
            record('Transfer scope remains separate from tornado-specific evidence')
            page.locator('#clear-filters').click()
            page.locator('[data-category="rating"]').click()
            assert page.locator('.paper-card').count() > 0
            assert page.evaluate("[...document.querySelectorAll('.paper-card')].every(e=>TORNADO_CATALOG.papers.find(p=>p.id===e.dataset.id).category==='rating')")
            record('Research-direction filter')
            page.locator('#clear-filters').click()
            page.locator('#curation').select_option('bibliographic')
            bibliography_count = sum(p['record_type']=='bibliographic' for p in papers)
            assert page.locator('#result-count').inner_text().startswith(f'{bibliography_count} ')
            page.locator('#papers [data-open]').first.click()
            assert 'Not extracted' in page.locator('#dialog-body').inner_text()
            assert 'Code repository: not verified' in page.locator('#dialog-body').inner_text()
            page.keyboard.press('Escape')
            page.reload(wait_until='networkidle')
            assert page.locator('#curation').input_value() == 'bibliographic'
            assert page.locator('#result-count').inner_text().startswith(f'{bibliography_count} ')
            record('Bibliographic filter, pending-method disclosure and reload persistence')
            page.locator('#curation').select_option('annotated')
            annotated_count = sum(p['record_type']=='annotated' for p in papers)
            assert page.locator('#result-count').inner_text().startswith(f'{annotated_count} ')
            page.locator('#clear-filters').click()
            assert page.locator('#curation').input_value() == ''
            record('Annotated filter and reset preserve entry-detail distinction')
            newest = str(max(p['year'] for p in papers))
            page.locator('#year').select_option(newest)
            page.locator('#status').select_option('preprint')
            assert page.locator('.paper-card').count() > 0
            assert set(page.locator('.paper-meta .year').all_text_contents()) == {newest}
            record('Combined year and publication-status filters')
            page.locator('#clear-filters').click()
            page.locator('#status').select_option('thesis')
            page.reload()
            page.wait_for_selector('.paper-card')
            assert page.locator('#status').input_value() == 'thesis'
            assert page.evaluate("[...document.querySelectorAll('.paper-card')].every(e=>TORNADO_CATALOG.papers.find(p=>p.id===e.dataset.id).publication_status==='thesis')")
            record('Thesis filter persists after reload')
            page.locator('#clear-filters').click()
            for status in ('abstract','book','nonabstract'):
                page.locator('#status').select_option(status)
                matches = [p for p in papers if (p['publication_status']!='abstract' if status=='nonabstract' else p['publication_status']==status)]
                assert matches and page.locator('#result-count').inner_text().startswith(f'{len(matches)} ')
                visible = set(page.locator('.paper-card').evaluate_all("cards=>cards.map(e=>e.dataset.id)"))
                assert visible and visible <= {p['id'] for p in matches}
            page.reload(wait_until='networkidle')
            assert page.locator('#status').input_value() == 'nonabstract'
            page.locator('#clear-filters').click()
            record('Meeting abstracts, books and exclusion of meeting abstracts match source types')
            editions = {p['added_in'] for p in papers if p.get('added_in')}
            assert config['edition'] in editions
            assert page.locator('.edition').first.inner_text().endswith(config['edition'])
            for edition in editions:
                page.locator('#edition').select_option(edition)
                n = sum(p.get('added_in')==edition for p in papers)
                assert page.locator('#result-count').inner_text().startswith(f'{n} ')
                assert page.locator('.paper-card').count() and f'edition={edition}' in page.url
            page.reload(wait_until='networkidle')
            assert page.locator('#edition').input_value()==edition
            assert page.locator('#result-count').inner_text().startswith(f'{n} ')
            page.locator('#recent-only').check()
            assert page.locator('#edition').input_value()==''
            page.locator('#edition').select_option('earlier')
            assert not page.locator('#recent-only').is_checked()
            assert page.locator('#result-count').inner_text().startswith(f"{sum('added_in' not in p for p in papers)} ")
            page.locator('#clear-filters').click()
            record('Archived editions are searchable independently of New this update')
            tasks = load_ai_tasks(papers)
            selector = page.locator('#ai')
            for task in tasks:
                selector.select_option(task['id'])
                assert page.locator('#result-count').inner_text().startswith(f"{len(task['papers'])} ")
                assert page.locator('#task-zh').inner_text() == task['description_zh']
            selector.select_option('detection')
            page.locator('#github-only').check()
            page.locator('#pdf-only').check()
            page.reload(wait_until='networkidle')
            assert selector.input_value()=='detection' and 'ai=detection' in page.url
            ids = set(next(t['papers'] for t in tasks if t['id']=='detection'))
            candidates = {p['id']:p for p in papers if p['id'] in ids and p.get('open_pdf_url')
                          and (p.get('code_url') or '').startswith('https://github.com/')}
            assert candidates and page.locator('#result-count').inner_text().startswith(f'{len(candidates)} ')
            assert page.locator('#task-zh').inner_text().strip()
            with page.expect_download() as download_csv:
                page.locator('#export-csv').click()
            csv_path = args.output/'selection.csv'
            download_csv.value.save_as(str(csv_path))
            with csv_path.open(encoding='utf-8-sig',newline='') as f:
                selection=list(csv.DictReader(f))
            assert len(selection)==len(candidates)==len({r['id']for r in selection})
            for row in selection:
                assert 'detection' in row['tasks'].split(' | ')
                for key in ('url','code_url','open_pdf_url','summary_zh'):
                    assert row[key]==candidates[row['id']][key]
                assert row['release_notes']
            page.locator('#clear-filters').click()
            assert not selector.input_value()
            selector.select_option('intensity')
            page.locator('#materials-only').check()
            page.reload(wait_until='networkidle')
            assert 'materials=1' in page.url and page.locator('#materials-only').is_checked()
            assert page.locator('[data-id="cui2026mrms"]').is_visible()
            page.locator('#papers [data-open="cui2026mrms"]').first.click()
            assert 'serialized model' in page.locator('[data-field="materials_url"]').inner_text()
            page.keyboard.press('Escape')
            page.locator('#clear-filters').click()
            assert not page.locator('#materials-only').is_checked()
            page.locator('#search').fill('ref-868f861a97a6')
            page.locator('#papers [data-open]').first.click()
            assert page.locator('.release-details [data-field="additional"] a').filter(has_text='Additional release').count()==2
            page.keyboard.press('Escape')
            page.locator('#clear-filters').click()
            record('Eight task filters, PDF and code intersection, CSV export, supporting and additional files')
            page.locator('#github-only').check()
            github = [p for p in papers if (p['code_url'] or '').startswith('https://github.com/')]
            assert github and page.locator('#result-count').inner_text().startswith(f'{len(github)} ')
            page.locator('#recent-only').check()
            new_github = [p for p in github if p.get('added_in') == config['edition']]
            assert page.locator('#result-count').inner_text().startswith(f'{len(new_github)} ')
            page.reload(wait_until='networkidle')
            assert page.locator('#github-only').is_checked() and page.locator('#recent-only').is_checked()
            assert page.locator('#result-count').inner_text().startswith(f'{len(new_github)} ')
            page.locator('#clear-filters').click()
            assert not page.locator('#github-only').is_checked()
            record('GitHub filter counts only author-linked code and persists with the edition')
            related = next(p for p in papers if p.get('related_code_url') and not p['code_url'])
            page.locator('#search').fill(related['id'])
            page.locator('#papers [data-open]').first.click()
            assert page.locator('.dialog-links a').filter(has_text='Related software').get_attribute('href')==related['related_code_url']
            assert page.locator('.dialog-links a').filter(has_text='Author-linked code').count()==0
            page.locator('#close-dialog').click()
            page.locator('#github-only').check()
            assert page.locator('.paper-card').count()==0
            page.locator('#clear-filters').click()
            record('Software used or discussed is separate from author-linked code')
            page.locator('#related-only').check()
            n_related = sum(bool(p.get('related_code_url')) for p in papers)
            assert page.locator('#result-count').inner_text().startswith(f'{n_related} ')
            assert 'related=1' in page.url
            page.reload(wait_until='networkidle')
            assert page.locator('#related-only').is_checked()
            page.locator('#clear-filters').click()
            assert not page.locator('#related-only').is_checked()
            page.locator('#edition').select_option('0.4.0')
            page.locator('#pdf-only').check()
            n_reviewed = sum(p.get('added_in')=='0.4.0' and bool(p.get('open_pdf_url')) for p in papers)
            assert page.locator('#result-count').inner_text().startswith(f'{n_reviewed} ')
            page.locator('#pdf-only').uncheck()
            page.locator('#github-only').check()
            cohort = [p for p in github if p.get('added_in')=='0.4.0']
            assert page.locator('#result-count').inner_text().startswith(f'{len(cohort)} ')
            page.locator('[data-open="ref-e5858abe368e"]').first.click()
            assert page.locator('.dialog-links a[href$="year-3-projects/team-8"]').count()==1
            assert page.locator('.resource-ref a[href$="year-3-projects/team-8"]').count()==0
            page.locator('#close-dialog').click()
            record('Team-level source code opens from the reviewed cohort, without duplicate actions')
            page.locator('#clear-filters').click()
            page.locator('#search').fill('Tornado in China 广州 1878')
            page.locator('#papers [data-open="ref-c5e6efdc6086"]').first.click()
            assert page.locator('.dialog-links a[href$="mwr-006-06-0005.pdf"]').count()==1
            page.locator('#close-dialog').click()
            page.locator('#search').fill('ref-bb970bd8087f')
            assert page.locator('.paper-card a[href$="0280.pdf#page=3"]').count()==1
            page.locator('#clear-filters').click()
            record('Related models, original review PDFs, bilingual archive search and scan-page link')
            abstract = next(p for p in papers if p['publication_status']=='abstract' and p.get('materials_url'))
            page.locator('#search').fill(abstract['id'])
            page.locator('#papers [data-open]').first.click()
            assert page.locator('.dialog-links a').filter(has_text='Presentation materials').get_attribute('href')==abstract['materials_url']
            assert page.locator('.dialog-links a').filter(has_text='Open PDF').count()==0
            page.locator('#close-dialog').click()
            page.locator('#clear-filters').click()
            record('Presentation materials remain distinct from open manuscripts')
            index = next(p for p in papers if p.get('index_only'))
            page.locator('#search').fill(index['id'])
            page.locator('#papers [data-open]').first.click()
            assert page.locator('.dialog-links a').filter(has_text='Bibliographic index').get_attribute('href')==index['url']
            page.locator('#close-dialog').click()
            page.locator('#clear-filters').click()
            record('Index-only sources are disclosed in the dialog')
            for value,keep in [('index',lambda p:p.get('index_only')),
                               ('source',lambda p:not (p.get('index_only') or p.get('reference_only'))),
                               ('reference',lambda p:p.get('reference_only'))]:
                page.locator('#curation').select_option(value)
                expected_count = sum(bool(keep(p)) for p in papers)
                assert page.locator('#result-count').inner_text().startswith(f'{expected_count} ')
                assert 'curation='+value in page.url
            page.reload(wait_until='networkidle')
            assert page.locator('#curation').input_value() == 'reference'
            assert page.locator('#result-count').inner_text().startswith(f'{expected_count} ')
            record('Index and secondary source filters can be shared or excluded')
            secondary = next(p for p in papers if p.get('reference_only'))
            page.locator('#search').fill(secondary['id'])
            page.wait_for_selector(f'.paper-card[data-id="{secondary["id"]}"]')
            assert page.locator('.paper-links a').filter(has_text='Citing article').get_attribute('href') == secondary['url']
            page.locator('#papers [data-open]').first.click()
            assert page.locator('.dialog-links a.primary').filter(has_text='Citing article').get_attribute('href') == secondary['url']
            assert 'Secondary citation' in page.locator('.bib-box').text_content()
            page.locator('#close-dialog').click()
            page.locator('#clear-filters').click()
            record('Secondary references are identified on cards, in details and in exported citations')
            for term,expected in [('10.2307/1005202','perkins1786'),('2611.31435','zhu2026tornado4d'),('crumeike/TORAL','tornadonet2026')]:
                page.locator('#search').fill(term)
                page.wait_for_selector(f'.paper-card[data-id="{expected}"]')
                assert page.locator('.paper-card').count() == 1
            record('DOI, arXiv identifier and GitHub path resolve to single records')
            page.locator('#clear-filters').click()
            page.locator('#recent-only').check()
            expected_new = [p for p in papers if p.get('added_in') == config['edition']]
            assert expected_new and page.locator('#result-count').inner_text().startswith(f'{len(expected_new)} ')
            page.locator('#pdf-only').check()
            with_pdf = [p for p in expected_new if p.get('open_pdf_url')]
            page.reload()
            page.wait_for_selector('.paper-card')
            assert page.locator('#pdf-only').is_checked() and page.locator('#recent-only').is_checked()
            assert page.evaluate("[...document.querySelectorAll('.paper-card')].every(e=>[...e.querySelectorAll('.paper-links a')].some(a=>a.getAttribute('href')===TORNADO_CATALOG.papers.find(p=>p.id===e.dataset.id).open_pdf_url))")
            assert with_pdf and page.locator('#result-count').inner_text().startswith(f'{len(with_pdf)} ')
            page.locator('#papers [data-open]').first.click()
            assert page.locator('.dialog-links a').filter(has_text='PDF').count()==1
            page.locator('#close-dialog').click()
            page.locator('#clear-filters').click()
            assert not page.locator('#pdf-only').is_checked() and not page.locator('#recent-only').is_checked()
            record('Edition and PDF filters intersect, restore on reload and reset')
            only_pdf = next(p for p in papers if p['url']==p.get('open_pdf_url'))
            page.locator('#clear-filters').click()
            page.locator('#search').fill(only_pdf['id'])
            links = page.locator('.paper-links a')
            assert links.evaluate_all('(ls,url)=>ls.filter(a=>a.getAttribute("href")===url).length',only_pdf['url'])==1
            assert links.filter(has_text='PDF').count()==1
            page.locator('#papers [data-open]').first.click()
            links = page.locator('.dialog-links a')
            assert links.evaluate_all('(ls,url)=>ls.filter(a=>a.getAttribute("href")===url).length',only_pdf['url'])==1
            assert links.filter(has_text='PDF').count()==1
            page.locator('#close-dialog').click()
            page.locator('#clear-filters').click()
            record('One PDF action when the paper link is itself the document')
            page.locator('#search').fill('10.3878/j.issn.1006-9585.2014.14127')
            assert page.locator('.paper-card').count()==1
            page.locator('#search').fill('10.13016/m2gglo-btj5')
            assert page.locator('.paper-card').count()==1
            assert page.locator('.paper-card').get_attribute('data-id')=='ref-553de903cc66'
            page.locator('#search').fill('10.1175/1520-0493(1909)37[112b:tim]2.0.co;2')
            assert 'W. S. Belden' in page.locator('.paper-author').first.inner_text()
            page.locator('#papers [data-open]').first.click()
            assert 'author = {W. S. Belden}' in page.locator('.bib-box').text_content()
            assert page.locator('.dialog-links a[href$="0112b.pdf"]').count()==1
            page.locator('#close-dialog').click()
            unsigned = next(p for p in papers if not p['authors'] and p.get('doi'))
            page.locator('#search').fill(unsigned['id'])
            assert 'Byline unavailable' in page.locator('.paper-author').first.inner_text()
            page.locator('#papers [data-open]').first.click()
            assert 'Author not identified' in page.locator('.dialog-authors').inner_text()
            assert 'author =' not in page.locator('.bib-box').text_content()
            page.locator('#close-dialog').click()
            page.locator('#search').fill('malcolmmaas/tornadoarchive-pub')
            page.locator('#papers [data-open]').first.click()
            assert page.locator('#paper-dialog a').filter(has_text='Research materials').count()==1
            page.locator('#close-dialog').click()
            page.locator('#clear-filters').click()
            record('Companion DOI, restored scan credit, unsigned citation and separate research materials')
            page.locator('#code-only').check()
            assert page.locator('.paper-card').count() > 0
            assert page.evaluate("[...document.querySelectorAll('.paper-card')].every(e=>!!TORNADO_CATALOG.papers.find(p=>p.id===e.dataset.id).code_url)")
            assert page.evaluate("[...document.querySelectorAll('.paper-card')].every(e=>[...e.querySelectorAll('.paper-links a')].some(a=>a.href===TORNADO_CATALOG.papers.find(p=>p.id===e.dataset.id).code_url))")
            record('Author-linked code filter')
            with page.expect_download() as downloaded:
                page.locator('#export-bib').click()
            download = downloaded.value
            assert download.suggested_filename == 'tornadolab-filtered.bib'
            target = args.output/'export.bib'
            download.save_as(str(target))
            exported = target.read_text(encoding='utf-8')
            for paper in papers:
                assert (f"{paper['id']}," in exported) == bool(paper['code_url'])
            record('Downloaded BibTeX matches the entire filtered set')
            page.locator('#clear-filters').click()
            page.locator('#sort').select_option('oldest')
            assert page.locator('.paper-meta .year').first.inner_text() == str(min(p['year'] for p in papers))
            record('Chronological ordering reaches the earliest catalog paper')
            page.locator('#clear-filters').click()
            page.locator('#sort').select_option('title')
            page.locator('#page-size').select_option('192')
            page.locator('#page-number').fill('3')
            page.locator('#page-number').press('Enter')
            assert 'page=3' in page.url and 'size=192' in page.url
            page.reload(wait_until='networkidle')
            assert page.locator('#page-number').input_value()=='3'
            assert page.locator('#page-range').inner_text()==f'Showing 385–576 of {total}'
            page.locator('#pager-top [data-page="last"]').click()
            last_page=(total+191)//192
            assert page.locator('#page-number').input_value()==str(last_page)
            assert page.locator('.paper-card').count()==(total-1)%192+1
            assert page.locator('#pager-top [data-page="next"]').is_disabled()
            page.locator('#pager-top [data-page="first"]').click()
            assert page.locator('#page-number').input_value()=='1'
            assert page.locator('#pager-top [data-page="prev"]').is_disabled()
            record('Jump, bookmark, first and last page controls use the filtered length')

            # Check the actual cards, not just the result counter. Traversal also
            # covers every default-size page, including a partial last page.
            def walk_pages(size):
                batches = page.evaluate('''size => {
                    const pages=[];
                    const next=document.querySelector('#pager-bottom [data-page="next"]');
                    const last=Number(document.getElementById('page-number').max);
                    const total=TORNADO_CATALOG.papers.length;
                    for (let n=1;n<=last;n++) {
                        if (Number(document.getElementById('page-number').value)!==n || next.disabled!==(n===last)) throw Error('page '+n);
                        const ids=Array.from(document.querySelectorAll('.paper-card'),e=>e.dataset.id);
                        const first=(n-1)*size+1, end=Math.min(n*size,total);
                        if (ids.length!==end-first+1 || document.getElementById('page-range').textContent!=='Showing '+first+'–'+end+' of '+total)
                            throw Error('invalid range on page '+n);
                        pages.push(ids);
                        if (n<last) next.click();
                    }
                    return pages;
                }''',size)
                assert len(batches)==(total+size-1)//size
                ids=[key for batch in batches for key in batch]
                assert len(ids)==total and set(ids)=={p['id'] for p in papers}
                return ids

            # Downloads from the final page must include the entire sorted result.
            for order in ('title', 'newest', 'oldest'):
                page.locator('#sort').select_option(order)
                ids = walk_pages(192)
                if order!='title':
                    years={p['id']:p['year'] for p in papers}
                    assert [years[k] for k in ids]==sorted(years.values(),reverse=order=='newest')
                else:
                    assert page.evaluate('''ids=>{
                      const titles=new Map(TORNADO_CATALOG.papers.map(p=>[p.id,p.title]));
                      return ids.every((id,i)=>!i || titles.get(ids[i-1]).localeCompare(titles.get(id))<=0);
                    }''',ids)
                with page.expect_download() as data:
                    page.locator('#export-csv').click()
                target=args.output/'all-pages.csv'
                data.value.save_as(str(target))
                with target.open(encoding='utf-8-sig',newline='') as handle:
                    assert [row['id'] for row in csv.DictReader(handle)]==ids, order
                if order=='newest':
                    newest_ids=ids
            record(f'Each of {total} records appears exactly once across {last_page} pages in all three sort orders')
            record('Full CSV from the last page matches every displayed ID in all three sort orders')
            page.locator('#page-size').select_option('48')
            assert page.locator('#page-number').input_value()==str((last_page-1)*4+1)
            page.locator('#pdf-only').check()
            assert page.locator('#page-number').input_value()=='1'
            assert page.locator('.paper-card').count()==48
            page.locator('#clear-filters').click()
            assert page.locator('#page-size').input_value()=='12'
            record('Changing page size keeps the anchor record and filters restart on page one')

            assert walk_pages(12)==newest_ids
            record(f'All {(total+11)//12} default pages contain the same records in the same order')
            page.locator('#clear-filters').click()

            counts={key:sum(p['category']==key for p in papers) for key in {p['category'] for p in papers}}
            for key,expected in counts.items():
                button=page.locator(f'[data-category="{key}"]')
                assert button.locator('small').inner_text()==str(expected)
                button.click()
                assert page.locator('#result-count').inner_text().startswith(f'{expected} ')
                assert page.locator('.paper-card').count()==min(12,expected)
                assert page.locator('.category-button[aria-pressed="true"]').count()==1
            record(f'All {len(counts)} direction buttons and their counts match the canonical catalog')
            page.locator('#clear-filters').click()
            page.locator('#ai').select_option('detection')
            page.locator('#sort').select_option('title')
            detection=set(next(t['papers'] for t in tasks if t['id']=='detection'))
            for key in counts:
                expected=sum(p['id'] in detection and p['category']==key for p in papers)
                assert page.locator(f'[data-category="{key}"] small').inner_text()==str(expected)
            page.locator('[data-category="foundations"]').click()
            assert page.locator('#active-filters [data-clear="ai"]').is_visible()
            assert page.locator('.empty-state').is_visible()
            assert page.locator('#pager-top').is_hidden()
            page.locator('[data-only-direction]').click()
            assert page.locator('#result-count').inner_text().startswith(f"{counts['foundations']} ")
            assert page.locator('#sort').input_value()=='title'
            page.locator('[data-clear="category"]').click()
            assert page.locator('#result-count').inner_text().startswith(f'{total} ')
            record('Task intersection shows its real counts, applied filters and one-click direction recovery')
            page.locator('#search').fill('no-match-fixture-9283492834')
            page.locator('.topbar a[href="#collection"]').click()
            page.wait_for_function("!document.querySelector('#search').value")
            assert page.locator('#result-count').inner_text().startswith(f'{total} ')
            assert page.locator('#active-filters').is_hidden()
            assert page.locator('#sort').input_value()=='newest'
            page.evaluate("location.hash='collection?category=invalid&year=0000&size=999999&page=999999'")
            page.wait_for_function("document.querySelector('#page-number').value===document.querySelector('#page-number').max")
            assert page.locator('.paper-card').count()==(total-1)%12+1
            assert page.locator('#page-size').input_value()=='12'
            assert 'invalid' not in page.url
            page.locator('#clear-filters').click()
            record('Bare atlas link clears earlier filters and stale URLs cannot point past the last record')
            for route in routes:
                page.locator(f'[data-route="{route["id"]}"]').click()
                actual = page.locator('.paper-card').evaluate_all('(es)=>es.map(e=>e.dataset.id)')
                assert actual == route['papers'][:12]
            record('Every reading route preserves its editorial order')
            page.locator('#random-hero').click()
            assert page.locator('#paper-dialog').is_visible()
            page.locator('#close-dialog').click()
            record('Random paper discovery')
            page.locator('#clear-filters').click()
            page.locator('#search').fill('no-match-fixture-9283492834')
            assert page.locator('.empty-state').is_visible()
            assert page.locator('#export-bib').is_disabled()
            record('Empty state and disabled empty export')
            page.locator('#clear-filters').click()
            page.locator('#search').blur()
            page.keyboard.press('/')
            assert page.locator('#search').evaluate('(e)=>e===document.activeElement')
            record('Search keyboard shortcut')
            page.evaluate("scrollTo({top:0,behavior:'instant'})")
            page.emulate_media(reduced_motion='reduce')
            # Chromium dispatches MediaQueryList.change asynchronously after CSS updates.
            page.wait_for_function("document.getElementById('motion-toggle').getAttribute('aria-pressed') === 'true'")
            assert flow.evaluate('(e)=>getComputedStyle(e).animationPlayState') == 'paused'
            assert page.locator('.radar-sweep').evaluate('(e)=>getComputedStyle(e).animationPlayState') == 'paused'
            assert page.locator('#motion-toggle').is_enabled()
            record('Reduced motion pauses vortex and sweep with Play still available')
            page.locator('#motion-toggle').click()
            offset = flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset')
            page.wait_for_timeout(350)
            assert flow.evaluate('(e)=>getComputedStyle(e).strokeDashoffset') != offset
            assert page.locator('.radar-sweep').evaluate('(e)=>getComputedStyle(e).animationPlayState') == 'running'
            record('Explicit Play overrides reduced-motion default for both animations')
            page.locator('#motion-toggle').click()
            page.evaluate("scrollTo({top:document.body.scrollHeight,behavior:'instant'})")
            page.wait_for_timeout(100)
            page.evaluate("scrollTo({top:0,behavior:'instant'})")
            page.wait_for_timeout(100)
            assert flow.evaluate('(e)=>getComputedStyle(e).animationPlayState') == 'paused'
            record('Manual pause survives leaving and returning to the viewport')
            page.emulate_media(reduced_motion='no-preference')
            page.wait_for_function("!document.querySelector('.hero-visual').classList.contains('motion-paused')")
            record('Changing the system motion preference updates playback')

            for width in (1440, 1100, 820, 760, 390, 320):
                page.set_viewport_size({'width':width, 'height':1000})
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
                sizes = page.evaluate('''() => Object.fromEntries(
                  ['.paper-card h3','.paper-summary','#search','.filters select','.text-button',
                   '.category-button','.paper-meta'].map(s => [s,parseFloat(getComputedStyle(document.querySelector(s)).fontSize)]))''')
                assert sizes['.paper-card h3'] >= 20, sizes
                assert sizes['.paper-meta'] >= 13, sizes
                assert all(value >= 16 for key, value in sizes.items() if key != '.paper-meta'), sizes
            record('Larger reading and control text without overflow at six viewport widths')

            mobile = browser.new_context(viewport={'width':390, 'height':844}, device_scale_factor=1,
                                         is_mobile=True, has_touch=True, reduced_motion='reduce')
            mp = mobile.new_page()
            observe(mp)
            mp.goto(origin, wait_until='networkidle')
            assert mp.locator('#motion-toggle').is_enabled()
            assert mp.locator('.vortex-flow').first.evaluate('(e)=>getComputedStyle(e).animationPlayState') == 'paused'
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            mp.screenshot(path=str(args.output/'mobile.png'), full_page=True)
            mp.screenshot(path=str(args.output/'mobile-viewport.png'))
            mp.locator('#search').evaluate("(e)=>e.scrollIntoView({block:'start',behavior:'instant'})")
            mp.screenshot(path=str(args.output/'mobile-filters.png'))
            mp.locator('#saved-toggle').click()
            mp.locator('[data-category="foundations"]').click()
            assert mp.locator('#active-filters [data-clear="saved"]').is_visible()
            assert mp.locator('[data-category="foundations"] small').inner_text()=='0'
            assert 'reading list is empty' in mp.locator('.empty-state').inner_text()
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            mp.locator('[data-show-all]').click()
            assert mp.locator('#result-count').inner_text().startswith(f'{total} ')
            mp.locator('#pager-top [data-page="next"]').click()
            assert mp.locator('#page-number').input_value()=='2'
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            mp.locator('#clear-filters').click()
            record('Mobile empty reading list can be identified, cleared and paged without overflow')
            mp.locator('#ai').select_option('detection')
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            mp.locator('#search').fill('TorNet')
            assert mp.locator('.paper-card').count() >= 1
            mp.locator('#papers [data-open]').first.click()
            assert mp.locator('#paper-dialog').is_visible()
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            mp.screenshot(path=str(args.output/'mobile-dialog.png'))
            record('390 px mobile search and detail dialog without overflow')
            mp.keyboard.press('Escape')
            mp.set_viewport_size({'width':320, 'height':700})
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            record('320 px narrow viewport without overflow')
            mp.locator('#motion-toggle').click()
            mp.locator('.storm-frame').scroll_into_view_if_needed()
            mf = mp.locator('.vortex-flow').first
            offset = mf.evaluate('(e)=>getComputedStyle(e).strokeDashoffset')
            mp.wait_for_timeout(350)
            assert mf.evaluate('(e)=>getComputedStyle(e).strokeDashoffset') != offset
            mp.locator('.hero-visual').screenshot(path=str(args.output/'mobile-tornado.png'))
            record('Mobile reduced-motion visitor can explicitly play the tornado')

            blocked = browser.new_context(reduced_motion='reduce')
            bp = blocked.new_page()
            observe(bp)
            bp.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new DOMException('Blocked','SecurityError')}})")
            bp.goto(origin + '#collection?recent=1', wait_until='networkidle')
            assert bp.locator('#recent-only').is_checked()
            assert bp.locator('#result-count').inner_text().startswith(f'{len(expected_new)} ')
            assert abs(bp.locator('#collection').evaluate('e=>e.getBoundingClientRect().top')) < 75
            destinations = bp.locator('.edition-links a').evaluate_all('links=>links.map(a=>a.href)')
            for suffix in ['papers/NEW_PAPERS.csv', 'papers/REVIEW_1742.csv', f"data/curation/{config['curation_prefix']}-screen.csv", 'papers/CODE_INDEX.md']:
                assert any(url.endswith('/'+suffix) for url in destinations)
            bp.locator('#clear-filters').click()
            record('Fresh edition link opens at the filtered atlas with current CSV and code destinations')
            bp.locator('#search').fill('AgentCaster')
            bp.locator('#papers [data-save="agentcaster2025"]').click()
            bp.locator('#saved-toggle').click()
            assert bp.locator('.paper-card').count() == 1
            assert bp.locator('#saved-count').inner_text() == '1'
            record('Blocked storage retains a working session reading list')

            bp.locator('#clear-filters').click()
            original = 'A Data-Driven Explainable Framework for Diagnosing Cluster Assignments of Right-Moving Tornadic Supercell Soundings'
            bp.locator('#search').fill(original)
            assert bp.locator('.paper-card').get_attribute('data-id')=='ref-53bc5f6eb5b0'
            bp.locator('#papers [data-open]').first.click()
            assert original in bp.locator('#dialog-body').inner_text()
            bp.locator('#close-dialog').click()
            bp.locator('#search').fill('physics/0610217')
            assert bp.locator('.paper-card').get_attribute('data-id')=='ref-b8f157906bdf'
            bp.locator('#papers [data-open]').first.click()
            assert bp.locator('.dialog-links a').filter(has_text='arXiv PDF').count()==1
            bp.locator('#close-dialog').click()
            record('Search resolves alternate titles and legacy arXiv deposits with PDF version labels')
            bp.locator('#search').fill('DeepTornado')
            bp.locator('#resource-hint').click()
            bp.wait_for_function("document.getElementById('resource-search').value === 'DeepTornado'")
            assert bp.locator('[data-resource="source-3791"] a').first.get_attribute('href')=='https://doi.org/10.57760/sciencedb.j00264.00015'
            bp.reload(wait_until='networkidle')
            assert bp.locator('#resource-search').input_value()=='DeepTornado'
            assert bp.locator('[data-resource="source-3791"]').is_visible()
            bp.locator('#resource-reset').click()
            assert bp.locator('#resource-count').inner_text().startswith(f'{len(resources)} ')
            bp.locator('#resource-more').click()
            assert bp.locator('.resource-item').count()==min(len(resources),18)
            record('Resource search hint, bookmarked query and progressive loading')
            bp.locator('#resource-topic').select_option('radar')
            bp.locator('#resource-kind').select_option('dataset')
            bp.locator('#resource-linked').check()
            bp.locator('#resource-github').check()
            wanted=[r['id'] for r in resources if r['topic']=='radar' and r['kind']=='dataset'
                    and r.get('paper_id') and (r.get('github') or r['url'].startswith('https://github.com/'))]
            bp.reload(wait_until='networkidle')
            assert wanted and bp.locator('#resource-count').inner_text().startswith(f'{len(wanted)} ')
            assert bp.locator('.resource-item').evaluate_all('(rows)=>rows.map(r=>r.dataset.resource)')==wanted[:6]
            bp.locator('#resource-reset').click()
            bp.locator('#resource-search').fill('10.5281/zenodo.5122518')
            bp.locator('[data-resource="source-3805"] [data-open]').click()
            assert bp.locator('#paper-dialog').is_visible()
            assert bp.locator('.resource-ref a[href="https://doi.org/10.5281/zenodo.5122518"]').count()==1
            bp.locator('#close-dialog').click()
            bp.locator('#resource-reset').click()
            bp.locator('#resources').evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
            bp.screenshot(path=str(args.output/'resources.png'))
            record('Combined resource filters, reload and two-way paper links')
            mp.locator('#resources').evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
            mp.screenshot(path=str(args.output/'mobile-resources.png'))
            mp.locator('#resource-search').fill('雷达')
            assert mp.locator('.resource-item').count()>0
            assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth')
            record('Chinese resource search without overflow at 320 px')

            offline = browser.new_context(reduced_motion='reduce')
            op = offline.new_page()
            observe(op)
            requests = []
            op.on('request', lambda r: requests.append(r.url))
            op.set_content(render(), wait_until='load')
            assert op.locator('#stat-count').inner_text() == str(total)
            op.locator('#ai').select_option('forecast')
            assert 'ai=forecast' in op.url or op.url == 'about:blank'
            assert op.locator('.paper-card').count()
            op.locator('#ai').select_option('')
            op.locator('#search').fill('Stout')
            assert op.locator('.paper-card').count() >= 1
            op.locator('#resource-search').fill('DeepTornado')
            assert op.locator('[data-resource="source-3791"]').is_visible()
            assert not [u for u in requests if u.startswith(('http:', 'https:'))]
            record('Standalone HTML renders and searches without external requests')
            assert not errors, errors
            assert not failed_requests, failed_requests
            record('No JavaScript console errors or failed asset requests')
            browser.close()
    finally:
        if server:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)
    (args.output/'results.json').write_text(json.dumps({
        'mode':'remote HTTPS plus standalone HTML' if args.url else 'loopback HTTP plus standalone HTML',
        'origin':origin, 'checks':checks, 'count':len(checks),
        'catalog_records':total, 'errors':errors, 'failed_requests':failed_requests
    }, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
