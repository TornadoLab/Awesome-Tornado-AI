"""Offline regression checks: no external services or optional packages required."""
from __future__ import annotations
import copy
import hashlib
from urllib.parse import unquote
import json
import re
import subprocess
import sys
import tempfile
import unittest
import csv
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from catalog import load, validate, bibtex, bib_escape, safe_url, csv_text, filter_papers, normalized_title, doi_url
from build import outputs, md
from standalone import render as standalone
from discover_arxiv import parse_feed, known_identifiers
from screening import journal_page_matches, review_signals
from catalog import load_resources, load_ai_tasks, release_links
from install_into_repo import install, plan

class CatalogTests(unittest.TestCase):
    def setUp(self):self.data=load()
    def test_catalog_valid(self):self.assertEqual(validate(*self.data),[])
    def test_unique_ids(self):self.assertEqual(len(self.data[0]),len({p['id'] for p in self.data[0]}))
    def test_duplicate_detected(self):
        p,c,s,r=copy.deepcopy(self.data);p.append(copy.deepcopy(p[0]));self.assertTrue(any('duplicate' in e for e in validate(p,c,s,r)))
    def test_future_year_rejected(self):
        p,c,s,r=copy.deepcopy(self.data);p[0]['year']=int(s['snapshot_date'][:4])+1;self.assertTrue(any('future' in e for e in validate(p,c,s,r)))
    def test_missing_field_rejected(self):
        p,c,s,r=copy.deepcopy(self.data);del p[0]['sources'];self.assertTrue(any('missing' in e for e in validate(p,c,s,r)))
    def test_unsafe_url_rejected(self):
        p,c,s,r=copy.deepcopy(self.data);p[0]['url']='javascript:alert(1)';self.assertTrue(any('url' in e for e in validate(p,c,s,r)))
    def test_unknown_route_paper_rejected(self):
        p,c,s,r=copy.deepcopy(self.data);r[0]['papers'].append('invented');self.assertTrue(any('unknown route paper' in e for e in validate(p,c,s,r)))
    def test_reproduction_claim_consistency(self):
        p,c,s,r=copy.deepcopy(self.data);p[0]['verification']['reproduced']=True;self.assertTrue(any('reproduction' in e for e in validate(p,c,s,r)))
    def test_safe_url_checks(self):
        self.assertTrue(safe_url('https://doi.org/10.0000/test'))
        for bad in ['http://example.org','javascript:alert(1)','https://user:pass@example.org','https://example.org/a b',None]:self.assertFalse(safe_url(bad))
    def test_bibtex_partial_authors(self):
        p=copy.deepcopy(self.data[0][0]);p['authors_complete']=False
        self.assertIn(' and others',bibtex(p));self.assertIn('Partial author',bibtex(p))
    def test_bibtex_escaping(self):self.assertEqual(bib_escape('A & B_1 {x}'),r'A \& B\_1 \{x\}')
    def test_legacy_doi_link_survives_markdown(self):
        from urllib.parse import unquote
        p=copy.deepcopy(self.data[0][0])
        p['doi']='10.1175/1520-0493(1978)106<0029:TDBPDR>2.0.CO;2'
        target=re.search(r'\[DOI\]\(([^)]+)\)',md(p)).group(1)
        self.assertEqual(target,doi_url(p['doi']))
        self.assertEqual(unquote(target.removeprefix('https://doi.org/')),p['doi'])
        self.assertNotRegex(target,r'[<>()]')
    def test_csv_formula_escape(self):
        p=copy.deepcopy(self.data[0][0]);p['title']='=1+1';self.assertIn("'=1+1",csv_text([p]))
    def test_exact_identifier_takes_precedence_over_prefix(self):
        papers=self.data[0]
        for key in ('sandmael2023','sandmael2023hwt'):
            self.assertEqual([p['id'] for p in filter_papers(papers,key.upper())],[key])
        self.assertGreaterEqual(len(filter_papers(papers,'sandmael202')),2)

    def test_identifier_search(self):
        papers=self.data[0]
        for key in ('doi','arxiv','code_url'):
            paper=next(p for p in papers if p[key])
            self.assertIn(paper,filter_papers(papers,query=paper[key].upper()))
    def test_search_includes_original_unresolved_identifier(self):
        key = '10.3878/j.issn.1006-9585.2014.14127'
        result = filter_papers(self.data[0], query=key)
        self.assertEqual(len(result),1)
        self.assertIsNone(result[0]['doi'])
        self.assertTrue(safe_url(result[0]['url']))

    def test_latest_csv_and_archive_links(self):
        papers,_,config,_ = self.data
        added = {p['id']:p for p in papers if p.get('added_in')==config['edition']}
        with (ROOT/'papers'/'NEW_PAPERS.csv').open(encoding='utf-8',newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertCountEqual(added.keys(), [p['id'] for p in rows])
        for row in rows:
            for field in ('url','code_url','open_pdf_url','materials_url'):
                self.assertEqual(added[row['id']].get(field) or '',row[field])
        for p in papers:
            if p['url'].startswith('https://api.crossref.org/works/'):
                self.assertNotIn('[DOI](',md(p))

    def test_historical_coverage_and_theses(self):
        papers=self.data[0]
        self.assertTrue(any(p['year']==1786 and p['doi']=='10.2307/1005202' for p in papers))
        thesis=next(p for p in papers if p['publication_status']=='thesis')
        self.assertIn('howpublished = {Thesis, ',bibtex(thesis))
        self.assertIn(thesis['url'],bibtex(thesis))
    def test_search_chinese(self):self.assertTrue(filter_papers(self.data[0],query='雷达'))
    def test_search_agentcaster(self):self.assertEqual([p['id'] for p in filter_papers(self.data[0],query='AgentCaster')],['agentcaster2025'])
    def test_scope_is_not_tornado_proof(self):
        transfer=filter_papers(self.data[0],scope='transfer');self.assertTrue(transfer);self.assertTrue(all(p['scope']=='transfer' for p in transfer))
    def test_site_assets_are_addressed_by_content(self):
        html=(ROOT/'docs/index.html').read_text(encoding='utf-8')
        for name in ('app.js','motion.js','style.css','catalog.js'):
            body=(ROOT/'docs'/name).read_text(encoding='utf-8')
            digest=hashlib.sha256((body.rstrip()+'\n').encode('utf-8')).hexdigest()[:12]
            self.assertIn(f'{name}?v={self.data[2]["edition"]}-{digest}"',html)

    def test_offline_catalog_inlines_versioned_scripts(self):
        html=standalone()
        self.assertNotIn('<script src=',html)
        self.assertIn('window.TORNADO_CATALOG = ',html)
        self.assertIn('const searchIndex = ',html)
        self.assertIn('zhu2026tornado4d',html)
    def test_deterministic_generation(self):self.assertEqual(outputs(),outputs())
    def test_generated_files_current(self):
        for path,text in outputs().items():self.assertEqual((ROOT/path).read_text(encoding='utf-8'),text,path)
    def test_no_unreplaced_template_tokens(self):
        for path in ['README.md','README.zh-CN.md','docs/index.html']:self.assertNotRegex((ROOT/path).read_text(encoding='utf-8'),r'\{\{[A-Z_]+\}\}')
    def test_historical_downloads_stay_with_their_edition(self):
        config = self.data[2]
        # The current edition can use relative links until it has a commit.
        # Older numbers must stay paired with the actual historical download.
        base = config['repository_url'] + '/blob/'
        pinned = {}
        for name in ('CHANGELOG.md', 'guides/COLLECTION_LOG.md', 'guides/QUALITY_REPORT.md'):
            doc = (ROOT / name).read_text(encoding='utf-8')
            for section in re.split(r'(?m)^## ', doc)[1:]:
                heading, _, body = section.partition('\n')
                version = re.search(r'\b\d+\.\d+\.\d+\b', heading)
                if not version or version[0] == config['edition']:
                    continue
                for link in re.findall(r'\]\(([^)\s]+)\)', body):
                    if not re.search(r'(?:^|/)papers/(?:NEW_PAPERS\.csv|NEW_CODE_LINKS\.csv|CODE_INDEX\.md|RESOURCES\.md)$',link):
                        continue
                    self.assertRegex(link, '^' + re.escape(base) + r'[a-f0-9]{40}/papers/', heading)
                    commit = link[len(base):].split('/')[0]
                    self.assertEqual(pinned.setdefault(version[0], commit), commit, heading)
        self.assertEqual(len(pinned), len(set(pinned.values())))
        self.assertIn('0.4.0', pinned)

    def test_local_markdown_links_and_explicit_anchors(self):
        anchors={}
        for file in list(ROOT.glob('*.md'))+list((ROOT/'guides').glob('*.md'))+list((ROOT/'papers').glob('*.md')):
            for link in re.findall(r'\]\(([^\s)]+)\)',file.read_text(encoding='utf-8')):
                if '://' in link or link.startswith('#'):continue
                name,_,anchor=link.partition('#');target=(file.parent/name).resolve()
                self.assertTrue(target.exists(),f'{file.name}: missing {link}')
                if anchor and target.suffix=='.md':
                    if target not in anchors:
                        anchors[target]=set(re.findall(r'id="([^"]+)"',target.read_text(encoding='utf-8')))
                    self.assertIn(anchor,anchors[target],f'{file.name}: missing explicit anchor {link}')
    def test_compact_index_reaches_every_paper(self):
        index=(ROOT/'papers/ALL_PAPERS.md').read_text(encoding='utf-8')
        targets=re.findall(r'\]\(([a-z-]+)\.md#([a-z0-9-]+)\)',index)
        self.assertCountEqual(targets,[(p['category'],p['id']) for p in self.data[0]])
    def test_missing_byline_is_explicit(self):
        papers,categories,config,routes = self.data
        p = next(p for p in papers if not p['authors'])
        self.assertFalse(p['authors_complete'])
        self.assertNotIn('author =', bibtex(p))
        self.assertIn('Author not identified', bibtex(p))
        row = next(csv.DictReader(csv_text([p]).splitlines()))
        self.assertEqual(row['authors'], '')
        for invalid in [dict(p, authors_complete=True),
                        dict(p, doi=None, sources=['https://example.org/item'], citation_locator='p. 7')]:
            self.assertTrue(any('missing byline' in e for e in validate([invalid], categories, config, [])))

    def test_same_title_requires_disambiguation(self):
        papers,categories,config,_ = self.data
        first = next(p for p in papers if p['title']=='TORNADOES IN KANSAS' and p['year']==1909)
        second = dict(first, id='other', doi='10.9999/test')
        self.assertTrue(any('duplicate title' in e for e in validate([first,second],categories,config,[])))
        second['citation_locator']='p. 9999'
        self.assertEqual(validate([first,second],categories,config,[]),[])
        unreviewed = [dict(first),dict(second)]
        unreviewed[1].pop('title_disambiguation',None)
        self.assertTrue(any('duplicate title' in e for e in validate(unreviewed,categories,config,[])))

    def test_independent_archive_evidence_for_identical_titles(self):
        from catalog import distinct_publications, publication_ids
        base = 'https://www.spc.noaa.gov/publications/edwards/'
        def entry(path, year):
            return dict(doi=None, url=path, sources=[path], title_disambiguation='Byline reviewed',
                        title='Overview of the Storm Prediction Center', year=year, venue='Proceedings')
        a = entry(base+'spc-over.pdf', 2015)
        b = entry(base+'barcaspc.pdf', 2013)
        self.assertTrue(distinct_publications(a, b))
        self.assertFalse(distinct_publications(a, dict(b, sources=a['sources'])))
        self.assertFalse(distinct_publications(a, dict(b, title_disambiguation='')))
        lab = 'https://mcgovern-fagg.org/idea_html/theses/'
        self.assertEqual(publication_ids(entry(lab+'ntroutman/', 2010)), {lab+'ntroutman'})
        for path in (base, lab, base+'a.pdf?download=1', lab+'../', lab+'student/file.pdf',
                     'https://www.spc.noaa.gov.invalid/publications/a/b.pdf'):
            self.assertFalse(publication_ids(entry(path, 2013)))

    def index_at_release(self, audit):
        folder = ROOT/'data'/'curation'
        # Compare the archived CSV against the links in force when it was issued.
        index = {p['id']:dict(p) for p in self.data[0]}
        reports = [json.loads(path.read_text(encoding='utf-8')) for path in folder.glob('*-search.json')]
        releases = {item['edition']:item for item in reports if 'edition' in item}
        edition = self.data[2]['edition']
        while edition != audit['edition']:
            change = releases.pop(edition)
            edition = change['previous_edition']
            for diff in change['link_changes']:
                p = index[diff['catalog_id']]
                field = diff['field']
                self.assertEqual(p.get(field), diff['new'])
                if diff['old'] is None and field not in {'url','code_url'}:
                    p.pop(field)
                else:
                    p[field] = diff['old']
            index = {k:p for k,p in index.items() if p.get('added_in') != change['edition']}
        self.assertEqual(len(index),audit['records'])
        return index

    def test_closed_deferred_queue(self):
        folder = ROOT/'data'/'curation'
        old = folder/'2026-12-26-screen.csv'
        prefix = '2026-12-26-r2'
        audit = json.loads((folder/(prefix+'-search.json')).read_text(encoding='utf-8'))
        with old.open(encoding='utf-8', newline='') as f:
            deferred = {r['source_key']:r for r in csv.DictReader(f) if r['decision']=='deferred'}
        with (folder/(prefix+'-screen.csv')).open(encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        digest = hashlib.sha256(old.read_bytes().replace(b'\\r\\n',b'\\n')).hexdigest()
        self.assertEqual(digest,audit['screening']['input_sha256_lf'])
        self.assertEqual(len(deferred),1742)
        self.assertCountEqual(deferred.keys(),[r['source_key'] for r in rows])
        index = self.index_at_release(audit)
        added = [r['catalog_id'] for r in rows if r['decision']=='added']
        self.assertCountEqual(added,[k for k,p in index.items() if p.get('added_in')==audit['edition']])
        self.assertEqual(len(added),len(set(added)))
        for row in rows:
            key, decision, pid = row['source_key'],row['decision'],row['catalog_id']
            self.assertIn(decision,{'added','companion','version','excluded'})
            self.assertTrue(row['reason'] and row['metadata'] and row['title'])
            self.assertEqual(row['initial_reason'],deferred[key]['reason'])
            self.assertEqual(row['queries'],deferred[key]['queries'])
            self.assertTrue(safe_url(row['source_url']))
            self.assertFalse(any(v.startswith(('=','+','-','@')) for v in row.values()))
            self.assertEqual(bool(pid),decision!='excluded')
            if not pid:continue
            p=index[pid]
            self.assertEqual(p['url'],row['catalog_url'])
            for field in ('code_url','open_pdf_url','materials_url'):
                self.assertEqual(p.get(field) or '',row[field])
            if decision in ('version','companion'):
                self.assertTrue(any(key in unquote(url).casefold() for url in p['sources']),key)
        self.assertCountEqual([r['url']for r in audit['materials_checks']],[p['materials_url'] for p in index.values() if p.get('materials_url')])
        self.assertEqual(audit['open_pdfs']['total'],sum('open_pdf_url' in p for p in index.values()))
        self.assertEqual(audit['repository_search']['github_paper_links'],sum((p['code_url'] or '').startswith('https://github.com/') for p in index.values()))
        self.assertEqual([p['id']for p in filter_papers(self.data[0],query='10.13016/m2gglo-btj5')],['ref-553de903cc66'])

    def test_withheld_and_no_doi_inputs_reconcile(self):
        folder = ROOT/'data'/'curation'
        audit = json.loads((folder/'2026-12-27-search.json').read_text(encoding='utf-8'))
        scope = audit['screening']
        for file, field in [('input','input_sha256_lf'),('without_doi','without_doi_sha256_lf'),('manifest','sha256_lf')]:
            content = (folder/scope[file]).read_bytes().replace(b'\r\n', b'\n')
            self.assertEqual(hashlib.sha256(content).hexdigest(),scope[field])
        with (folder/scope['input']).open(encoding='utf-8', newline='') as f:
            held = {r['source_key']:r for r in csv.DictReader(f) if r['decision']=='withheld'}
        no_doi = (folder/scope['without_doi']).read_text(encoding='utf-8').splitlines()
        self.assertEqual((len(held),len(no_doi),len(set(no_doi))),(75,4250,4250))
        self.assertTrue(all(re.fullmatch(r'W\d+',key) for key in no_doi))
        with (folder/scope['manifest']).open(encoding='utf-8',newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertCountEqual([r['source_key'] for r in rows],list(held)+no_doi)
        self.assertEqual([int(r['number']) for r in rows],list(range(1,4326)))
        for key, totals in scope['subsets'].items():
            self.assertEqual(Counter(r['decision'] for r in rows if r['source_type']==key),totals)
        index = self.index_at_release(audit)
        self.assertCountEqual([r['catalog_id'] for r in rows if r['decision']=='added'],
                              [k for k,p in index.items() if p.get('added_in')==audit['edition']])
        for r in rows:
            key, pid, decision = r['source_key'],r['catalog_id'],r['decision']
            self.assertIn(decision,{'added','version','companion','excluded'})
            self.assertTrue(r['title'] and r['metadata'] and r['reason'] and safe_url(r['source_url']))
            self.assertFalse(any(v.startswith(('=','+','-','@')) for v in r.values()))
            self.assertEqual(bool(pid), decision!='excluded')
            if key in held:
                self.assertEqual(r['initial_catalog_id'], held[key]['catalog_id'])
                self.assertEqual(r['initial_reason'], held[key]['reason'])
                self.assertEqual(r['queries'], held[key]['queries'])
                self.assertEqual(r['source_url'],doi_url(key))
            else:
                self.assertEqual(r['source_url'],'https://openalex.org/'+key)
            if not pid:
                continue
            p = index[pid]
            self.assertEqual(p['url'],r['catalog_url'])
            for field in ('code_url','materials_url','open_pdf_url','related_code_url'):
                self.assertEqual(p.get(field) or '',r[field])
            if decision=='added':
                self.assertIn(r['source_url'],p['sources'])

    def test_second_review_reconciles_all_screened_out_records(self):
        folder = ROOT/'data'/'curation'
        audit = json.loads((folder/'2026-12-27-r2-search.json').read_text(encoding='utf-8'))
        scope = audit['screening']
        self.assertEqual(scope['input_selection'],'screened_out')
        for path,digest in [('input','input_sha256_lf'),('manifest','sha256_lf')]:
            data=(folder/scope[path]).read_bytes().replace(b'\r\n',b'\n')
            self.assertEqual(hashlib.sha256(data).hexdigest(),scope[digest])
        with (folder/scope['input']).open(encoding='utf-8',newline='') as f:
            original={r['source_key']:r for r in csv.DictReader(f) if r['decision']=='screened_out'}
        with (folder/scope['manifest']).open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(original),5064)
        self.assertCountEqual([r['source_key'] for r in rows],original.keys())
        self.assertEqual([int(r['number']) for r in rows],list(range(1,len(original)+1)))
        self.assertEqual(set(scope['subsets']),{r['reason'] for r in original.values()})
        for reason,totals in scope['subsets'].items():
            self.assertEqual(Counter(r['decision'] for r in rows if r['initial_reason']==reason),totals)
        index=self.index_at_release(audit)
        self.assertCountEqual([r['catalog_id'] for r in rows if r['decision']=='added'],
                              [k for k,p in index.items() if p.get('added_in')==audit['edition']])
        for r in rows:
            key,pid,decision=r['source_key'],r['catalog_id'],r['decision']
            self.assertIn(decision,{'added','version','companion','excluded'})
            self.assertEqual(original[key]['queries'],r['queries'])
            self.assertEqual(original[key]['reason'],r['initial_reason'])
            self.assertTrue(r['title'] and r['reason'] and r['metadata'] and safe_url(r['source_url']))
            self.assertFalse(any(v.startswith(('=','+','-','@')) for v in r.values()))
            self.assertEqual(bool(pid),decision!='excluded')
            if not pid:continue
            p=index[pid]
            self.assertEqual(p['url'],r['catalog_url'])
            for field in ('code_url','materials_url','open_pdf_url','related_code_url'):
                self.assertEqual(p.get(field) or '',r[field])
            if key=='physics/0612216':
                self.assertEqual(decision,'companion')
                self.assertNotIn(r['source_url'],p['sources'])
            else:
                self.assertIn(r['source_url'],p['sources'])

    def test_noaa_membership_screen_and_references(self):
        folder = ROOT/'data'/'curation'
        audit = json.loads((folder/'2026-12-27-r3-search.json').read_text(encoding='utf-8'))
        count,query = audit['screening'],audit['discovery']
        snapshots=query['snapshots']
        self.assertEqual(sum(x['rows'] for x in snapshots),query['rows'])
        self.assertEqual(query['rows'],47747)
        self.assertEqual(sum(x['hits'] for x in snapshots),query['matches'])
        expected=Counter()
        for batch in snapshots:
            self.assertTrue(batch['url'].startswith('https://repository.library.noaa.gov/fedora/export/'))
            expected[str(batch['collection'])]+=batch['hits']
        self.assertEqual(len(expected),6)
        path=folder/count['manifest']
        self.assertEqual(hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),count['sha256_lf'])
        with path.open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),query['unique_pids'])
        self.assertEqual(len({r['source_key'] for r in rows}),950)
        self.assertEqual(len(rows),950)
        self.assertEqual(Counter(c for r in rows for c in r['collection_ids'].split('|')),expected)
        self.assertEqual(Counter(r['decision'] for r in rows),count['decisions'])
        index=self.index_at_release(audit)
        self.assertCountEqual([r['catalog_id'] for r in rows if r['decision']=='added'],
                              [k for k,p in index.items() if p.get('added_in')==audit['edition']])
        for n,r in enumerate(rows,1):
            self.assertEqual(int(r['number']),n)
            self.assertRegex(r['source_key'],r'^noaa:\d+$')
            self.assertEqual(r['source_url'],'https://repository.library.noaa.gov/view/noaa/'+r['source_key'][5:])
            self.assertTrue(r['reason'] and r['title'] and r['metadata'])
            self.assertFalse(any(v.startswith(('=','+','-','@')) for v in r.values()))
            self.assertEqual(bool(r['catalog_id']),r['decision']!='excluded')
            if r['catalog_id']:
                p=index[r['catalog_id']]
                self.assertIn(r['source_url'],p['sources'])
                self.assertEqual(r['catalog_url'],p['url'])
                for field in ('open_pdf_url','materials_url','code_url','related_code_url'):
                    self.assertEqual(r[field],p.get(field) or '')
        by_pid={r['source_key']:r for r in rows}
        self.assertEqual(by_pid['noaa:30344']['decision'],'added')
        self.assertEqual(by_pid['noaa:43112']['decision'],'excluded')
        self.assertEqual(by_pid['noaa:23640']['catalog_id'],by_pid['noaa:22035']['catalog_id'])

    def test_cm1_inputs_are_materials(self):
        item = next(p for p in self.data[0] if p['id']=='ref-5978fdbf74ce')
        self.assertIsNone(item['code_url'])
        self.assertEqual(item['materials_url'],'https://github.com/mdflournoy/tornado-cold-blobs')
        self.assertEqual(item['pdf_version'],'manuscript')
        report=json.loads((ROOT/'data'/'curation'/'2026-12-27-r3-search.json').read_text(encoding='utf-8'))
        check=next(c for c in report['materials_checks'] if c['catalog_id']==item['id'])
        self.assertRegex(check['commit'],r'^[0-9a-f]{40}$')
        self.assertEqual(check['evidence'],item['open_pdf_url'])

    def test_review_export_keeps_source_and_current_links_separate(self):
        with (ROOT/'data/curation/2026-12-26-r2-screen.csv').open(encoding='utf-8',newline='') as f:
            original=list(csv.DictReader(f))
        with (ROOT/'papers/REVIEW_1742.csv').open(encoding='utf-8',newline='') as f:
            export=list(csv.DictReader(f))
        self.assertEqual(len(export),1742)
        self.assertEqual(Counter(r['decision'] for r in export),
                         {'added':1021,'version':63,'companion':34,'excluded':624})
        index = {p['id']:p for p in self.data[0]}
        for row, source in zip(export,original,strict=True):
            self.assertFalse(any(v.startswith(('=','+','-','@')) for v in row.values()))
            for key in row:
                if not key.startswith('matched_'):
                    self.assertEqual(row[key],source[key])
            if row['decision']=='excluded':
                self.assertFalse(any(v for k,v in row.items() if k.startswith('matched_')))
                continue
            p=index[row['catalog_id']]
            for field in ('doi','url','open_pdf_url','code_url','related_code_url','materials_url'):
                self.assertEqual(row['matched_'+field],p.get(field) or '')
        reviewed = {r['catalog_id'] for r in export if r['decision']=='added'}
        self.assertEqual(reviewed,{k for k,p in index.items() if p.get('added_in')=='0.4.0'})

    def test_mwr_journal_screen_and_archive(self):
        folder=ROOT/'data'/'curation'
        report=json.loads((folder/'2026-12-27-r5-search.json').read_text(encoding='utf-8'))
        index=self.index_at_release(report)
        scope=report['discovery']
        self.assertEqual(sum(scope['crossref_intervals'].values()),41788)
        self.assertEqual(scope['previous_mwr_dois'],807)
        manifest=folder/report['screening']['manifest']
        self.assertEqual(hashlib.sha256(manifest.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                         report['screening']['sha256_lf'])
        with manifest.open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),245)
        self.assertEqual(Counter(r['decision'] for r in rows),{'added':193,'excluded':47,'version':5})
        self.assertEqual(Counter(r['signal'] for r in rows),{'title':163,'journal or index pages':78,'separate note':4})
        self.assertCountEqual([r['source_doi'] for r in rows if r['source_doi']],
                              [d['doi'] for d in report['doi_registration_checks']])
        self.assertEqual(len({d['doi'] for d in report['doi_registration_checks']}),241)
        self.assertCountEqual([r['catalog_id'] for r in rows if r['decision']=='added'],
                              [p['id'] for p in index.values() if p.get('added_in')==report['edition']])
        for i,row in enumerate(rows,1):
            self.assertEqual(int(row['number']),i)
            self.assertTrue(row['title'] and row['reason'] and row['metadata'])
            self.assertTrue(safe_url(row['source_url']))
            self.assertEqual(bool(row['catalog_id']),row['decision']!='excluded')
            if not row['catalog_id']:
                continue
            p=index[row['catalog_id']]
            self.assertIn(row['source_url'],p['sources'])
            self.assertEqual(p['url'],row['catalog_url'])
            for field in ('open_pdf_url','code_url','related_code_url','materials_url'):
                self.assertEqual(row[field],p.get(field) or '')
            if row['signal']=='separate note':
                self.assertIsNone(p['doi'])
                self.assertIn('.pdf#page=',p['url'])
                self.assertEqual(p['url'],p['open_pdf_url'])
        path=folder/scope['archive_manifest']
        self.assertEqual(hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                         scope['archive_sha256_lf'])
        with path.open(encoding='utf-8',newline='') as f:
            scans=list(csv.DictReader(f))
        self.assertEqual(len({r['catalog_id'] for r in scans}),400)
        self.assertEqual(Counter(r['field'] for r in scans),{'open_pdf_url':399,'materials_url':1})
        self.assertEqual(sum(bool(r['recovered_byline']) for r in scans),25)
        with (folder/report['open_pdfs']['evidence']).open(encoding='utf-8',newline='') as f:
            checks={r['catalog_id']:r for r in csv.DictReader(f)}
        for row in scans:
            p=index[row['catalog_id']]
            self.assertNotEqual(p.get('added_in'),report['edition'])
            self.assertEqual(p[row['field']],row['url'])
            self.assertEqual(checks[p['id']]['sha256'],row['sha256'])
            if row['recovered_byline']:
                self.assertEqual(p['authors'],row['recovered_byline'].split('; '))
            if row['additional_scan']:
                self.assertNotIn('open_pdf_url',p)
                self.assertIn(row['additional_scan'],p['sources'])
                self.assertRegex(row['additional_sha256'],r'^[0-9a-f]{64}$')

    def test_unsigned_scan_requires_an_exact_print_locator(self):
        papers,categories,config,_=self.data
        note=next(p for p in papers if p['id']=='ref-eb4bb08161c9')
        self.assertIn('p. 24',note['citation_locator'])
        self.assertFalse(note['authors'])
        self.assertNotIn('doi =',bibtex(note))
        self.assertNotIn('author =',bibtex(note))
        for invalid in (dict(note,citation_locator='vol. 57 · no. 1 · p. 23'),
                        dict(note,year=1928),dict(note,venue='Other journal'),
                        dict(note,url=note['url'].replace('#page=2','#page=1'))):
            self.assertTrue(any('missing byline' in e for e in validate([invalid],categories,config,[])))

    def test_deferred_repository_search_and_team_attribution(self):
        folder=ROOT/'data'/'curation'
        report=json.loads((folder/'2026-12-27-r5-search.json').read_text(encoding='utf-8'))
        index=self.index_at_release(report)
        search=report['deferred_repository_review']
        path=folder/search['manifest']
        self.assertEqual(hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                         search['sha256_lf'])
        with path.open(encoding='utf-8',newline='') as f:
            checks=list(csv.DictReader(f))
        with (folder/'2026-12-26-r2-screen.csv').open(encoding='utf-8',newline='') as f:
            expected=[r for r in csv.DictReader(f) if r['decision']!='excluded']
        self.assertEqual(len(checks),1118)
        self.assertEqual(Counter(r['query_field'] for r in checks),{'doi':1115,'title':3})
        for row, original in zip(checks,expected,strict=True):
            for key in ('catalog_id','decision','number','source_key'):
                self.assertEqual(row[key],original[key])
            p=index[row['catalog_id']]
            term=(p.get('doi') or p['title']) if row['decision']=='added' else original['source_key']
            self.assertEqual(row['query'],term)
            for field in ('code_url','materials_url','related_code_url'):
                self.assertEqual(row['matched_'+field],p.get(field) or '')
        for k in ('ref-e5858abe368e','ref-42ef1c4a9f4b'):
            p=index[k]
            self.assertEqual(p['code_url'],'https://github.com/big-data-lab-umbc/cybertraining/tree/master/year-3-projects/team-8')
            self.assertIn('https://cybertraining.umbc.edu/2020-program/',p['sources'])
            self.assertTrue(any(s.endswith('/CNN/cnn1D.py') for s in p['sources']))
            self.assertTrue(any(s.endswith('/RandomForest/RF_model.py') for s in p['sources']))
        self.assertFalse(index['ref-37449ae127d8']['code_url'])
        self.assertTrue(index['ref-37449ae127d8']['related_code_url'].endswith('Basic.ipynb'))

    def test_reading_routes_and_code_evidence(self):
        papers,_,_,routes=self.data
        index={p['id']:p for p in papers}
        code=next(r for r in routes if r['id']=='code')['papers']
        self.assertEqual(len(set(code)),12)
        self.assertTrue(all(index[k]['code_url'].startswith('https://github.com/') for k in code))
        history=next(r for r in routes if r['id']=='archive')['papers']
        self.assertEqual([index[k]['year'] for k in history],sorted(index[k]['year'] for k in history))
        first=index[history[0]]
        self.assertIn('广州',first['summary_zh'])
        self.assertIn('mwr-006-06-0005.pdf',first['open_pdf_url'])
        report=json.loads((ROOT/'data/curation/2026-12-27-r5-search.json').read_text(encoding='utf-8'))
        cm1=[r for r in report['related_software_checks'] if r['url']=='https://github.com/NCAR/CM1']
        access=report['repository_access']
        github={p['code_url'] for p in self.index_at_release(report).values()
                if (p['code_url'] or '').startswith('https://github.com/')}
        self.assertEqual({'/'.join(u.split('/')[3:5]) for u in github},
                         {r['repo'] for r in access['repositories'] if r['visibility']=='public'})
        self.assertEqual({u for u in github if '/tree/' in u},
                         {r['url'] for r in access['subdirectories'] if r['files']>0})
        self.assertEqual(len(cm1),77)
        for r in cm1:
            p=index[r['catalog_id']]
            self.assertNotEqual(r['url'],p['code_url'])
            self.assertRegex(r['evidence'],r'/blob/[0-9a-f]{40}/docs/research_results\.md#L\d+$')
            self.assertIn(r['evidence'],p['sources'])
        self.assertEqual(index['ref-cee7ebe12de0']['code_url'],'https://github.com/adams-selin/cm1_4dhailcast')

    def test_china_annual_route_uses_event_year(self):
        papers,_,_,routes=self.data
        index={p['id']:p for p in papers}
        route=next(r for r in routes if r['id']=='china-annual')
        series=[index[k] for k in route['papers']]
        self.assertEqual([p['title'][:4] for p in series],list(map(str,range(2018,2026))))
        self.assertEqual([p['year'] for p in series[-2:]],[2026,2026])
        self.assertTrue(all(p['record_type']=='annotated' and p['scope']=='direct' for p in series))
        self.assertEqual(series[-2]['doi'],'10.7519/j.issn.1000-0526.2026.050701')
        self.assertIn('pages = {2--15}',bibtex(series[-1]))

    def test_shared_title_aliases_and_index_identifiers(self):
        papers,categories,config,_=self.data
        first=next(p for p in papers if p['id']=='ref-01b05bc3bdca')
        second=dict(first,id='translated-entry',title=first['alternate_titles'][0],doi=None)
        del second['alternate_titles']
        for pair in ([first,second],[second,first]):
            errors=validate(pair,categories,config,[])
            self.assertTrue(any('duplicate title' in e for e in errors))
            self.assertTrue(any('duplicate CNKI' in e for e in errors))
        # An index can give only the last page or a different translated title.
        second.update(title='Alternate rendering',citation_locator='vol. 42 · no. 11 · p. 1303')
        self.assertEqual(journal_page_matches([first,second]),[(first['id'],second['id'])])
        self.assertEqual(validate([first,second],categories,config,[]),[])
        second['citation_locator']='vol. 42 · no. 11 · pp. 1304–1314'
        self.assertEqual(journal_page_matches([first,second]),[])

    def test_chinese_sources_and_publication_matches(self):
        folder = ROOT/'data'/'curation'
        report = json.loads((folder/'2026-12-27-r4-search.json').read_text(encoding='utf-8'))
        index = self.index_at_release(report)
        scope = report['screening']
        manifest = folder/scope['manifest']
        self.assertEqual(hashlib.sha256(manifest.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),scope['sha256_lf'])
        with manifest.open(encoding='utf-8',newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows),226)
        self.assertEqual(len({r['source_key'] for r in rows}),len(rows))
        self.assertEqual(Counter(r['decision'] for r in rows),{'added':157,'version':69})
        self.assertCountEqual([r['catalog_id'] for r in rows if r['decision']=='added'],
                              [k for k,p in index.items() if p.get('added_in')==report['edition']])
        self.assertEqual(len(report['discovery']['source_articles']),61)
        self.assertEqual(len(report['discovery']['issue_urls']),13)
        for n,r in enumerate(rows,1):
            p = index[r['catalog_id']]
            self.assertEqual(int(r['number']),n)
            self.assertTrue(r['year'] and r['venue'] and r['title'] and r['reason'] and r['metadata'])
            self.assertFalse(any(v.startswith(('=','+','-','@')) for v in r.values()))
            for col in ('source_url','catalog_url','citing_article','issue_url'):
                if r[col]:
                    self.assertTrue(safe_url(r[col]))
                    self.assertIn(r[col],p['sources'])
            self.assertEqual(p['url'],r['catalog_url'])
            self.assertEqual(p.get('open_pdf_url') or '',r['open_pdf_url'])
        for check in report['doi_registration_checks']:
            p = index[check['catalog_id']]
            self.assertTrue(safe_url(check['origin']))
            if check['published_as']=='primary':
                self.assertEqual(check['doi'],p['doi'])
            else:
                self.assertIn(doi_url(check['doi']),p['sources'])
                self.assertNotEqual(check['doi'],p['doi'])
        extras=report['resources']['new_software_checks']
        self.assertEqual(len(extras),2)
        resources={r['id']:r for r in load_resources(self.data[0])['items']}
        for check in extras:
            r=resources[check['resource_id']]
            self.assertEqual(r['url'],check['url'])
            self.assertRegex(check['commit'],r'^[0-9a-f]{40}$')
            self.assertNotIn('paper_id',r)
            self.assertNotIn(r['url'],{c['url'] for c in report['code_checks']})

    def test_translated_titles_and_discontinuous_pagination(self):
        papers=self.data[0]
        by_id={p['id']:p for p in papers}
        for title,expected in [('风速等级标准与2016年6月23日阜宁龙卷强度估计','ref-01b05bc3bdca'),
                               ('2016年6月23日江苏阜宁EF4级龙卷天气分析','ref-35e6da0e1ca0'),
                               ('一次山区龙卷的双部雷达回波监测分析','ref-e6ef694f08a8'),
                               ('台湾海峡中气旋结构特征的单多普勒雷达分析','ref-c01f771fa5fe')]:
            self.assertEqual([p['id'] for p in filter_papers(papers,query=title)],[expected])
        self.assertIn('pages = {1289--1303}',bibtex(by_id['ref-01b05bc3bdca']))
        self.assertIn('pages = {1514--1515, 1518}',bibtex(by_id['ref-4f9b1c950534']))
        english=by_id['ref-c01f771fa5fe']
        self.assertEqual(english['year'],2009)
        self.assertNotIn('doi = {10.11676/qxxb2008.060}',bibtex(english))
        self.assertIn('https://doi.org/10.11676/qxxb2008.060',english['sources'])
        self.assertEqual(len(by_id['ref-a8535ec5c903']['authors']),7)

    def test_secondary_citations_cannot_claim_a_primary_source(self):
        papers,categories,config,_=self.data
        secondary=[p for p in papers if p.get('reference_only')]
        self.assertTrue(secondary)
        for p in secondary:
            self.assertIn('Secondary citation',bibtex(p))
            self.assertIn('引文出处',p['summary_zh'])
            self.assertIn(p['url'],p['sources'])
            self.assertFalse(p.get('index_only'))
        sample=secondary[0]
        for field,value in [('record_type','annotated'),('doi','10.1234/example'),('index_only',True),
                            ('reference_only','yes'),('open_pdf_url',sample['url']),('code_url',sample['url'])]:
            errors=validate([{**sample,field:value}],categories,config,[])
            self.assertTrue(any('reference_only' in error for error in errors))
        output=list(csv.DictReader(csv_text(secondary).splitlines()))
        self.assertTrue(all(r['reference_only']=='True' for r in output))

    def test_group_authors_in_bibtex(self):
        papers,categories,config,_=self.data
        item=next(p for p in papers if p.get('institutional_byline'))
        literal=dict(item,authors=['National Oceanic and Atmospheric Administration','NWS'])
        self.assertIn('author = {{National Oceanic and Atmospheric Administration} and {NWS}}',bibtex(literal))
        self.assertTrue(any('institutional_byline' in error for error in
                            validate([dict(item,editor_byline=True)],categories,config,[])))

    def test_affiliations_do_not_become_authors(self):
        papers,categories,config,_=self.data
        index={p['id']:p for p in papers}
        article=index['ref-d1806a04bc44']
        self.assertEqual(article['authors'],['Adelyn Heuer','Ehsan Salari'])
        self.assertIn('author = {Adelyn Heuer and Ehsan Salari}',bibtex(article))
        self.assertEqual(len(index['ref-59eb2fcf352f']['authors']),10)
        self.assertEqual(len(index['ref-6c160ad5b673']['authors']),6)
        agency=index['ref-7085c9f94b3b']
        self.assertIn('author = {{South Carolina Department of Natural Resources} and others}',
                      bibtex(agency))
        self.assertFalse(agency['authors_complete'])
        for affiliation in ('Wichita State University','School of Engineering, Wichita, KS',
                            'NOAA/NWS, Jackson, Mississippi'):
            bad=dict(article,authors=[article['authors'][0],affiliation,article['authors'][1]])
            self.assertTrue(any('possible affiliation' in e for e in validate([bad],categories,config,[])))
        # Two contributors with the same name can still be different people.
        names=dict(article,authors=['J. Lee','J. Lee'])
        self.assertFalse(any('affiliation' in e for e in validate([names],categories,config,[])))

    def test_repository_copy_does_not_change_journal_authorship_or_date(self):
        index={p['id']:p for p in self.data[0]}
        for key,year,pid in [('ward1972',1972,31332),('ref-843363053a36',1986,14121),('ref-669c85cc2239',1994,14477)]:
            item=index[key]
            self.assertEqual((item['year'],item['publication_status']),(year,'journal'))
            if f'/noaa/{pid}/' in item.get('open_pdf_url',''):
                self.assertEqual(item.get('pdf_version'),'report')
        names=index['mahalik2019']['authors']
        self.assertEqual((names[0],names[3]),('Matthew C. Mahalik','Darrel M. Kingfield'))

    def test_resource_links_are_separate_from_bibliography(self):
        papers=self.data[0]
        resources=load_resources(papers)['items']
        folder=ROOT/'data'/'curation'
        with (ROOT/'papers'/'RESOURCES.csv').open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertEqual([r['id'] for r in resources],[r['id'] for r in rows])
        paper_ids={p['id'] for p in papers}
        self.assertFalse(paper_ids & {r['id'] for r in resources})
        with (folder/'2026-12-27-r2-screen.csv').open(encoding='utf-8',newline='') as f:
            source_keys={r['source_key']:r for r in csv.DictReader(f)}
        report=json.loads((folder/'2026-12-27-r2-search.json').read_text(encoding='utf-8'))
        checks=report['resources']['source_doi_checks']
        self.assertTrue(all(c['status']==1 and c['host'] for c in checks))
        for item,row in zip(resources,rows):
            self.assertTrue(all(row[k]==v for k,v in item.items()))
            if 'paper_id' in item:self.assertIn(item['paper_id'],paper_ids)
            if 'source_key' in item:
                source=source_keys[item['source_key']]
                self.assertEqual(source['source_url'],item['url'])
                self.assertNotEqual(source['decision'],'added')
        self.assertCountEqual([r['source_key'] for r in resources if r.get('source_key') in source_keys],
                              [c['doi'] for c in checks])
        self.assertFalse(any(r['url'].startswith('ftp:') for r in rows))

    def test_publication_alias_and_historical_identifier(self):
        papers=self.data[0]
        prior='A Data-Driven Explainable Framework for Diagnosing Cluster Assignments of Right-Moving Tornadic Supercell Soundings'
        self.assertEqual([p['id'] for p in filter_papers(papers,query=prior)],['ref-53bc5f6eb5b0'])
        thesis,=filter_papers(papers,query='physics/0610217')
        self.assertEqual((thesis['year'],thesis['publication_status'],thesis['pdf_version']),(2004,'thesis','arxiv'))
        book=next(p for p in papers if p.get('editor_byline'))
        self.assertIn('editor =',bibtex(book))
        self.assertNotIn('author =',bibtex(book))

    def test_screening_hints_preserve_real_events_and_possible_homonyms(self):
        for title in ('Tornado of May 3', 'Tornádo1', 'Tornadoes2', '龙卷风', '龍捲風', '竜巻', '용오름', 'Смерч', 'Waterspouts'):
            self.assertIn('title:storm',review_signals(title),title)
        self.assertNotIn('title:possible-homonym',review_signals('The tornado of 1876'))
        self.assertIn('title:possible-homonym',review_signals('Abdominal tornado sign'))
        self.assertNotIn('title:possible-homonym',review_signals('Doppler tornado signatures'))
        self.assertIn('title:radar-or-rating',review_signals('Doppler tornado signatures'))
        self.assertIn('abstract:storm',review_signals('Wind loads','A tornadic vortex'))
        self.assertIn('check-publication-and-versions',review_signals('A warning',source_type='dataset'))
        self.assertIn('title:possible-homonym',review_signals('Solar tornado observations'))

    def test_task_memberships_and_releases(self):
        papers,_,config,_=self.data
        tasks=load_ai_tasks(papers)
        by_id={p['id']:p for p in papers}
        audit=json.loads((ROOT/'data'/'curation'/(config['curation_prefix']+'-search.json')).read_text(encoding='utf-8'))
        stats=json.loads((ROOT/'data'/'stats.json').read_text(encoding='utf-8'))
        self.assertEqual(stats['ai_tasks'], {t['id']:len(t['papers']) for t in tasks})
        ids={k for t in tasks for k in t['papers']}
        self.assertEqual(len(ids),stats['ai_task_records'])
        with (ROOT/'papers'/'AI_TASKS.csv').open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertCountEqual([r['id'] for r in rows],ids)
        for row in rows:
            pid=row['id']
            self.assertEqual(row['tasks'].split(' | '),[t['id'] for t in tasks if pid in t['papers']])
            for key in ('url','open_pdf_url','code_url','related_code_url','materials_url'):
                self.assertEqual(row[key],by_id[pid].get(key) or '')
        members={t['id']:set(t['papers']) for t in tasks}
        self.assertIn('cui2026mrms',members['intensity'] & members['detection'])
        self.assertIn('ref-0b1908633c98',members['damage'] - members['intensity'])
        self.assertIn('ref-a6c00b79066a',members['detection'] - members['forecast'])
        self.assertIn('ref-11b41e719f86',members['transfer'] - members['forecast'])
        self.assertIn('martz2026wofs',members['forecast'])
        links=release_links(audit,papers)
        for pid,items in links.items():
            for item in items:
                self.assertIn(item['url'],by_id[pid]['sources'])
        for pid in ('ref-868f861a97a6','ref-5b94f17f7c9a'):
            self.assertTrue(any(item['field']=='additional' for item in links[pid]))
        bad=copy.deepcopy(audit)
        bad['additional_repositories'][0]['url']='javascript:alert(1)'
        with self.assertRaises(ValueError):
            release_links(bad,papers)

    def test_reject_invalid_task_members(self):
        tasks=load_ai_tasks(self.data[0])
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/'data').mkdir()
            for task in (dict(tasks[0],id='all'),dict(tasks[0],papers=['nonexistent']),
                         dict(tasks[0],papers=2*tasks[0]['papers']),dict(tasks[0],name_zh='')):
                (root/'data'/'ai_tasks.json').write_text(json.dumps([task]),encoding='utf-8')
                with self.assertRaises(ValueError):
                    load_ai_tasks(self.data[0],root)

    def test_task_search_evidence(self):
        folder=ROOT/'data'/'curation'
        audit=json.loads((folder/'2026-12-27-r6-search.json').read_text(encoding='utf-8'))
        for group,key in [(audit['discovery'],'queries'),(audit['repository_search']['file_search'],'manifest')]:
            path=folder/group[key]
            self.assertEqual(group['sha256_lf'],hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest())
            with path.open(encoding='utf-8',newline='') as handle:
                rows=list(csv.DictReader(handle))
            if key=='queries':
                self.assertEqual(sum(int(row['count']) for row in rows),group['retrieved'])
            else:
                self.assertEqual(len(rows),group['queries'])
                self.assertEqual(Counter(row['field'] for row in rows),group['fields'])
                self.assertEqual(sum(int(r['files'])>0 for r in rows),group['with_results'])
        self.assertEqual(len(audit['doi_registration_checks']),audit['metadata']['added_with_doi'])
        checked={r['repo'].lower() for r in audit['repository_access']['repositories'] if r['visibility']=='public'}
        self.assertEqual(checked,{'/'.join(c['url'].split('/')[3:5]).lower() for c in audit['code_checks']
                                  if c['url'].startswith('https://github.com/')})

    def test_pdf_evidence_and_materials(self):
        papers,_,config,_=self.data
        folder=ROOT/'data'/'curation'
        audit=json.loads((folder/(config['curation_prefix']+'-search.json')).read_text(encoding='utf-8'))
        path=folder/audit['open_pdfs']['evidence']
        self.assertEqual(hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                         audit['open_pdfs']['sha256_lf'])
        with path.open(encoding='utf-8',newline='') as f:
            checks=list(csv.DictReader(f))
        # Only supporting documents are PDF files. Validate dataset deposits and GitHub inputs separately.
        deposits = {r['url'] for r in audit['materials_checks'] if r.get('kind')=='deposit'
                    and r.get('check') and safe_url(r.get('evidence','')) and
                    r['url'].startswith(('https://doi.org/10.5281/zenodo.', 'https://doi.org/10.5061/dryad.',
                                         'https://doi.org/10.6084/m9.figshare.', 'https://figshare.com/projects/',
                                         'https://huggingface.co/nvidia/'))}
        self.assertEqual(deposits,{r['url'] for r in audit['materials_checks'] if r.get('kind')=='deposit'})
        repos = deposits | {r['url'] for r in audit['materials_checks'] if r.get('commit') and r['url'].startswith('https://github.com/')}
        expected=[(p['id'],field,p[field]) for p in papers if p.get('added_in')==audit['edition']
                  for field in ('open_pdf_url','materials_url') if p.get(field) and p[field] not in repos]
        expected.extend((d['catalog_id'],d['field'],d['new']) for d in audit['link_changes']
                        if d['new'] and d['new'] not in repos and d['field'] in ('open_pdf_url','materials_url'))
        self.assertCountEqual([(r['catalog_id'],r['field'],r['url']) for r in checks],expected)
        for r in checks:
            self.assertRegex(r['sha256'],r'^[0-9a-f]{64}$')
            self.assertGreater(int(r['pages']),0)
            self.assertTrue(safe_url(r['url']))
        self.assertCountEqual([(m['catalog_id'],m['url']) for m in audit['materials_checks']],
                              [(p['id'],p['materials_url']) for p in papers if p.get('materials_url')])

    def test_publication_formats_and_software_attribution(self):
        papers,categories,config,_=self.data
        report=ROOT/'data'/'curation'/(config['curation_prefix']+'-search.json')
        audit=json.loads(report.read_text(encoding='utf-8'))
        stats=json.loads((ROOT/'data'/'stats.json').read_text(encoding='utf-8'))
        self.assertEqual(stats['index_only'],sum(bool(p.get('index_only')) for p in papers))
        self.assertEqual(stats['related_software_links'],len(audit['related_software_checks']))
        self.assertCountEqual([(r['catalog_id'],r['url'])for r in audit['related_software_checks']],
                              [(p['id'],p['related_code_url'])for p in papers if p.get('related_code_url')])
        self.assertTrue(all(p['code_url']!=p['related_code_url'] for p in papers if p.get('related_code_url')))
        self.assertFalse(any(p.get('open_pdf_url') for p in papers if p['publication_status']=='abstract'))
        book=next(p for p in papers if p['publication_status']=='book')
        self.assertTrue(bibtex(book).startswith('@book{'))
        item=next(p for p in papers if p['publication_status']=='abstract' and p.get('materials_url'))
        self.assertIn('Conference abstract or presentation',bibtex(item))
        invalid=dict(item,open_pdf_url=item['materials_url'])
        self.assertTrue(any('full paper PDF' in e for e in validate([invalid],categories,config,[])))

    def test_access_and_repository_counts(self):
        papers,_,config,_ = self.data
        folder=ROOT/'data'/'curation'
        audit=json.loads((folder/(config['curation_prefix']+'-search.json')).read_text(encoding='utf-8'))
        stats=json.loads((ROOT/'data'/'stats.json').read_text(encoding='utf-8'))
        self.assertEqual(stats['edition'],config['edition'])
        self.assertEqual(stats['new_records'],audit['added'])
        self.assertEqual(stats['open_pdf_links'],audit['open_pdfs']['total'])
        self.assertEqual(stats['github_repositories'],audit['repository_search']['github_distinct_owner_repo'])
        self.assertEqual(stats['code_links'],len(audit['code_checks']))
        self.assertEqual(stats['materials_links'],len(audit['materials_checks']))
        by_id={p['id']:p for p in papers}
        for item in audit.get('recategorized',[]):
            self.assertEqual(by_id[item['catalog_id']]['category'],item['new'])
            self.assertNotEqual(item['old'],item['new'])
        for item in audit.get('unavailable_code',[]):
            self.assertNotEqual(item['url'],by_id[item['catalog_id']]['code_url'])
        for p in papers:
            if p.get('open_pdf_url'):
                self.assertNotIn('_summary.pdf',p['open_pdf_url'])
                self.assertNotIn('abstract only',p['caveat'].lower())
                self.assertIn(p['open_pdf_url'],p['sources'])
            if p.get('code_url'):
                self.assertIn(p['code_url'],p['sources'])
        self.assertEqual(sum(bool(p.get('open_pdf_url')) for p in papers if p.get('added_in')==config['edition']),audit['open_pdfs']['added'])

    def test_new_code_links_match_checked_pairs(self):
        papers,_,config,_=self.data
        audit=json.loads((ROOT/'data'/'curation'/(config['curation_prefix']+'-search.json')).read_text(encoding='utf-8'))
        ids=set(audit['updated_code_ids'])
        with (ROOT/'papers'/'NEW_CODE_LINKS.csv').open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertCountEqual([r['id'] for r in rows],audit['updated_code_ids'])
        self.assertCountEqual([(r['id'],r['url'],r['code_url']) for r in rows],
                              [(p['id'],p['url'],p['code_url']) for p in papers if p['id'] in ids])
        self.assertTrue(all(safe_url(r['code_url']) for r in rows))
        self.assertTrue(all(safe_url(c['evidence']) for c in audit['code_checks'] if c.get('evidence')))

    def test_release_manifest(self):
        papers,_,config,_=self.data
        prefix=ROOT/'data'/'curation'/config.get('curation_prefix',config['snapshot_date'])
        self.assertTrue(Path(str(prefix)+'-search.json').exists())
        report=json.loads(Path(str(prefix)+'-search.json').read_text(encoding='utf-8'))
        with Path(str(prefix)+'-screen.csv').open(encoding='utf-8',newline='') as handle:
            rows=list(csv.DictReader(handle))
        self.assertEqual(len(rows),report['screening']['candidates'])
        self.assertEqual(report['snapshot'],config['snapshot_date'])
        self.assertEqual(report['previous_count'],config['previous_count'])
        self.assertEqual(len(rows),len({r['source_key'] for r in rows}))
        self.assertEqual(Counter(r['decision'] for r in rows),report['screening']['decisions'])
        new_ids={r['catalog_id'] for r in rows if r['decision']=='added'}
        updated_ids=set(report['updated_ids'])
        self.assertFalse(new_ids & updated_ids)
        self.assertTrue(updated_ids <= {p['id'] for p in papers})
        for field in ['category','record_type','scope','publication_status']:
            totals=Counter(p[field] for p in papers if p['id'] in new_ids)
            key='status' if field=='publication_status' else field
            self.assertEqual(totals,report['new_by_'+key])
        catalog_ids={p['id'] for p in papers}
        self.assertTrue(all(not r['catalog_id'] or r['catalog_id'] in catalog_ids for r in rows))
        self.assertEqual(len({r['catalog_id'] for r in rows if r['decision']=='added'}),report['added'])
        retired={r['catalog_id'] for r in report.get('retired',[])}
        self.assertEqual(len(retired),len(report.get('retired',[])))
        self.assertFalse(retired & catalog_ids)
        self.assertTrue(all(safe_url(r['source']) and r['reason'] for r in report.get('retired',[])))
        self.assertEqual(report['added']+report['previous_count']-len(retired),report['records'])
        self.assertEqual(report['records'],len(papers))
        self.assertCountEqual([(r['catalog_id'],r['url']) for r in report['code_checks']],[(p['id'],p['code_url']) for p in papers if p['code_url']])
    def test_withdrawn_arxiv_does_not_replace_journal(self):
        papers,categories,config,_=self.data
        journal=next(p for p in papers if p['doi']=='10.1029/2007jd009027')
        self.assertIsNone(journal['arxiv'])
        self.assertNotIn('open_pdf_url',journal)
        for link in ('https://arxiv.org/abs/physics/0612216','https://arxiv.org/pdf/physics/0612216v1',
                     'https://doi.org/10.48550/arXiv.physics%2F0612216','https://export.arxiv.org/pdf/physics/0612216.pdf#page=2'):
            invalid=dict(journal,sources=journal['sources']+[link])
            self.assertTrue(any('withdrawn arXiv' in e for e in validate([invalid],categories,config,[])))
        feed=b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>https://arxiv.org/abs/physics/0612216v2</id><title>Early manuscript</title><summary>This paper has been withdrawn by its author.</summary></entry></feed>'
        self.assertEqual(parse_feed(feed,set(),set())[0][0]['review_status'],'withdrawn')
        self.assertEqual(parse_feed(feed.replace(b'This paper has been withdrawn',b'The warning was withdrawn'),set(),set())[0][0]['review_status'],'unreviewed')

    def test_discovery_fixture_deduplicates_known_arxiv(self):
        raw=(ROOT/'tests/fixtures/arxiv.xml').read_bytes();candidates,total=parse_feed(raw,{'2510.03349'},set())
        self.assertEqual(total,2);self.assertEqual(len(candidates),1);self.assertEqual(candidates[0]['arxiv'],'0000.00000');self.assertEqual(candidates[0]['review_status'],'unreviewed')
    def test_discovery_flags_known_titles_without_dropping_distinct_ids(self):
        raw=(ROOT/'tests/fixtures/arxiv.xml').read_bytes()
        candidates,_=parse_feed(raw,set(),{normalized_title('AgentCaster: Reasoning-Guided Tornado Forecasting')})
        self.assertEqual([c['possible_title_match'] for c in candidates],[True,False])
        self.assertIn('title:storm',candidates[0]['review_hints'])
        ids,titles=known_identifiers([dict(title='Final',alternate_titles=['Earlier'],arxiv='2510.03349',
                                     sources=['https://arxiv.org/abs/physics/0610217v2'])])
        self.assertEqual(ids,{'2510.03349','physics/0610217'})
        self.assertIn(normalized_title('Earlier'),titles)
        raw=raw.replace(b'2510.03349v1',b'physics/0610217v3')
        self.assertEqual(parse_feed(raw,set(),set())[0][0]['arxiv'],'physics/0610217')
        self.assertEqual(len(parse_feed(raw,ids,titles)[0]),1)
        self.assertFalse(parse_feed(raw.replace(b'arxiv.org',b'other.example/arxiv.org'),set(),set())[0])
    def test_discovery_rejects_document_types(self):
        with self.assertRaises(ValueError):parse_feed(b'<!DOCTYPE foo><feed/>',set(),set())
    def test_every_category_populated(self):self.assertTrue(all(any(p['category']==c['id'] for p in self.data[0]) for c in self.data[1]))

class ImportTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();base=Path(self.temp.name);self.source=base/'source';self.source.mkdir();self.repo=base/'repo';self.repo.mkdir();(self.source/'README.md').write_text('new\n');self.run_git('init')
    def tearDown(self):self.temp.cleanup()
    def run_git(self,*args):return subprocess.run(['git','-C',str(self.repo),*args],check=True,capture_output=True,text=True).stdout.strip()
    def commit(self):
        self.run_git('add','.');self.run_git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-m','fixture')
    def test_dry_run_never_copies(self):
        changed,conflicts=install(self.source,self.repo);self.assertEqual(changed,1);self.assertEqual(conflicts,0);self.assertFalse((self.repo/'README.md').exists())
    def test_empty_repo_import(self):
        install(self.source,self.repo,apply=True);self.assertEqual((self.repo/'README.md').read_text(),'new\n');self.assertEqual(self.run_git('symbolic-ref','--short','HEAD'),'curation/tornado-observatory')
    def test_dirty_repo_rejected(self):
        (self.repo/'work.txt').write_text('uncommitted')
        with self.assertRaises(ValueError):plan(self.source,self.repo)
    def test_overwrite_requires_explicit_flag(self):
        (self.repo/'README.md').write_text('old\n');self.commit()
        with self.assertRaises(ValueError):install(self.source,self.repo,apply=True)
        self.assertEqual((self.repo/'README.md').read_text(),'old\n')
    def test_explicit_overwrite_preserves_old_commit(self):
        (self.repo/'README.md').write_text('old\n');self.commit();old=self.run_git('rev-parse','HEAD');install(self.source,self.repo,apply=True,overwrite=True)
        self.assertEqual(self.run_git('rev-parse','HEAD'),old);self.assertEqual(self.run_git('show','HEAD:README.md'),'old');self.assertEqual((self.repo/'README.md').read_text(),'new\n')
    def test_symlink_rejected(self):
        try:(self.repo/'README.md').symlink_to(self.source/'README.md')
        except OSError as exc:
            if getattr(exc,'winerror',None)==1314:self.skipTest('Windows account lacks symlink-creation privilege; this case runs in Linux CI')
            raise
        self.commit()
        with self.assertRaises(ValueError):plan(self.source,self.repo)
    def test_nested_directory_rejected(self):
        with self.assertRaises(ValueError):plan(self.repo,self.repo)
    def test_ignored_existing_file_rejected(self):
        (self.repo/'.gitignore').write_text('README.md\n');self.commit();(self.repo/'README.md').write_text('ignored valuable file')
        with self.assertRaises(ValueError):plan(self.source,self.repo)

if __name__=='__main__':unittest.main()
