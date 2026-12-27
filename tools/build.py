"""Deterministic generation from data/*.json. Use --check in CI."""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from catalog import ROOT, load, validate, bibtex, csv_text, doi_url, load_resources, resource_csv, load_ai_tasks, release_links

def pdf_label(p: dict) -> str:
    return {'arxiv':'arXiv PDF','preprint':'Preprint PDF','proceedings':'Proceedings PDF',
            'manuscript':'Manuscript PDF','report':'Report PDF'}.get(p.get('pdf_version'), 'Open PDF')

def md(p: dict) -> str:
    author='; '.join(p['authors'])+(' et al. (author metadata incomplete)' if not p['authors_complete'] else '')
    if p.get('editor_byline'):
        author+=' (eds.)'
    if not p['authors']:
        author='Author not identified in available metadata'
    venue=' · '.join(filter(None,[p['venue'], p.get('citation_locator')]))
    # Each destination appears only once even when the DOI is the primary URL.
    links=[]
    seen=set()
    def link(label, url):
        if url and url not in seen:
            links.append(f'[{label}]({url})')
            seen.add(url)
    if not p['doi'] or p['url'] != doi_url(p['doi']):
        link(pdf_label(p) if p.get('open_pdf_url')==p['url'] else 'Citing article' if p.get('reference_only') else 'Bibliographic index' if p.get('index_only') else 'Meeting record' if p['publication_status']=='abstract' else 'Primary source',p['url'])
    if p['doi'] and not p['url'].startswith('https://api.crossref.org/works/'):
        link('DOI',doi_url(p['doi']))
    if p['arxiv']:link('arXiv',f"https://arxiv.org/abs/{p['arxiv']}")
    link('Code',p['code_url'])
    link(pdf_label(p),p.get('open_pdf_url'))
    link('Presentation materials' if p['publication_status']=='abstract' else 'Research materials',p.get('materials_url'))
    link('Related software',p.get('related_code_url'))
    for url in p['sources']:
        link('Evidence',url)
    alt_titles=''.join('\n\nAlso indexed as *'+t.replace('*',r'\*')+'*' for t in p.get('alternate_titles',[]))
    if p['record_type']=='bibliographic':
        caution=p['caveat']
        return f'''<a id="{p['id']}"></a>
**{p['year']} · {p['title']}**{alt_titles}

{author} · *{venue}* · `{p['publication_status']}` · `{p['scope']}` · `bibliographic`

{' · '.join(links)}
''' + (f'\n{caution}\n' if caution else '')
    return f'''<a id="{p['id']}"></a>
### {p['year']} · {p['title']}{alt_titles}

{author} · *{venue}* · **{p['publication_status']}** · `{p['scope']}` · `annotated`

{p['summary']}

{p['summary_zh']}

- **Method / input:** {p['method']} / {p['inputs']}.
- **Target & horizon:** {p['target_and_horizon']}.
- **Reading caution:** {p['caveat']}
- **Provenance:** {p['verification']['level']} checked {p['verification']['checked_on']}; independently reproduced: {str(p['verification']['reproduced']).lower()}.

{' · '.join(links)}

Code availability: {'author-linked release above' if p['code_url'] else 'not verified in this snapshot'}.
'''

def resource_markdown(data: dict, papers: dict, site: str) -> str:
    items=data['items']
    lines=['# Datasets and software / 数据与工具','',
           f"[Search {len(items)} resources]({site}#resources) · [CSV](RESOURCES.csv) · [Paper and code index](CODE_INDEX.md)",'',
           'Entries describe releases, including distinct versions. They are separate from publication totals. '
           'Follow the provider for access, licensing and changes. A GitHub link can point to data, a demo or a dependency.', '',
           '这里按用途整理数据、软件、规程和配套资料。不同存档可对应同一项研究。请以来源页面的许可与访问条件为准。','']
    for key, topic in data['topics'].items():
        lines += [f"## {topic['name']} / {topic['zh']}",'',
                  '| Type | Release | 用途与范围 | Links |','|---|---|---|---|']
        for item in items:
            if item['topic']!=key: continue
            title=item['title'].replace('|',r'\|').replace('[',r'\[').replace(']',r'\]')
            refs=[]
            if item.get('portal'):refs.append(f"[Source]({item['portal']})")
            if item.get('github'):refs.append(f"[GitHub]({item['github']})")
            if item.get('paper_id'):
                p=papers[item['paper_id']]
                refs.append(f"[Paper]({p['category']}.md#{p['id']})")
            note=item['zh'].replace('|',r'\|')
            lines.append(f"| {data['types'][item['kind']]} | [{title}]({item['url']}) | {note} | {' · '.join(refs) or '—'} |")
        lines.append('')
    return '\n'.join(lines)

def review_csv(root: Path, byid: dict) -> str:
    """Keep the original screening decision separate from the linked work's current data."""
    source = root/'data'/'curation'/'2026-12-26-r2-screen.csv'
    original = ['number','source_key','decision','reason','title','year','venue','source_url','catalog_id']
    current = ['title','authors','year','venue','citation_locator','doi','url','open_pdf_url',
               'code_url','related_code_url','materials_url','scope','publication_status']
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=original + ['matched_'+key for key in current],
                            lineterminator='\n')
    writer.writeheader()
    with source.open(encoding='utf-8', newline='') as handle:
        for row in csv.DictReader(handle):
            result = {key:row[key] for key in original}
            if row['catalog_id']:
                paper = byid[row['catalog_id']]
                for key in current:
                    value = paper.get(key)
                    if key == 'authors':
                        value = '; '.join(value) + (' et al.' if value and not paper['authors_complete'] else '')
                    result['matched_'+key] = value
            writer.writerow({k: "'" + v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v
                             for k,v in result.items()})
    return buf.getvalue()


def task_files(tasks: list[dict], ordered: list[dict], releases: dict, site: str) -> dict[str,str]:
    """One row per paper in CSV, one entry per membership in the reading guide."""
    memberships = {}
    rows = ['# Tornado AI by task / 按任务读龙卷研究', '',
            f'[Explore the selection]({site}#collection?ai=all) · [CSV](AI_TASKS.csv) · [Full catalog](ALL_PAPERS.md)', '',
            'Selected papers, reports and benchmarks with traditional reference methods. A paper can address several tasks. '
            'Check the target, forecast window and evaluation unit before comparing scores.', '',
            '按研究目标选读。一个条目可以属于多组，CSV 按文献去重。作者代码、研究材料和相关软件分列，组内也保留可对照的传统方法。','']
    for task in tasks:
        name = f"{task['name']} / {task['name_zh']}"
        rows += [f"## [{name}]({site}#collection?ai={task['id']}) · {len(task['papers'])}", '',
                 task['description'], '', task['description_zh'], '']
        members = set(task['papers'])
        for p in ordered:
            pid = p['id']
            if pid not in members:
                continue
            memberships.setdefault(pid, []).append(task['id'])
            title = p['title'].replace('[',r'\[').replace(']',r'\]')
            links = [f"[{title}]({p['category']}.md#{pid})", p['publication_status']]
            if p.get('open_pdf_url') != p['url']:
                label = 'Citing article' if p.get('reference_only') else 'Index' if p.get('index_only') else 'Source'
                links.append(f"[{label}]({p['url']})")
            if p.get('open_pdf_url'):
                links.append(f"[{pdf_label(p)}]({p['open_pdf_url']})")
            for item in releases.get(pid, []):
                label = {'materials_url':'Materials','related_code_url':'Related software','additional':'Additional release'}.get(item['field'])
                if not label:
                    label = 'GitHub' if item['url'].startswith('https://github.com/') else 'Code'
                links.append(f"[{label}]({item['url']})")
            rows.append(f"- {p['year']} · "+' · '.join(links))
        rows.append('')
    selection = [p for p in ordered if p['id'] in memberships]
    return {'papers/AI_TASKS.md':'\n'.join(rows),
            'papers/AI_TASKS.csv':csv_text(selection, memberships)}

def outputs(root: Path = ROOT) -> dict[str,str]:
    papers,categories,config,routes=load(root)
    errors=validate(papers,categories,config,routes)
    if errors:raise ValueError('\n'.join(errors))
    ordered=sorted(papers,key=lambda p:(-p['year'],p['title'].casefold()))
    latest=[p for p in ordered if p.get('added_in')==config['edition']]
    manifest=root/'data'/'curation'/(config['curation_prefix']+'-search.json')
    report=json.loads(manifest.read_text(encoding='utf-8'))
    checks={r['catalog_id']:r for r in report['code_checks']}
    updated_code=set(report.get('updated_code_ids',[]))
    byid={p['id']:p for p in papers}
    resources=load_resources(papers,root)
    tasks=load_ai_tasks(papers,root)
    releases=release_links(report,papers)
    selected_ids={pid for task in tasks for pid in task['papers']}
    # Keep anchors from earlier editions when the active manifest changes.
    moved={}
    retired={}
    # The first snapshot has no edition field. Its '-search' suffix sorts
    # after '-r2-search', so filename order is not release order.
    editions = [json.loads(path.read_text(encoding='utf-8'))
                for path in manifest.parent.glob('*-search.json')]
    def version(item):
        return tuple(int(n) for n in item.get('edition','0').split('.'))
    for history in sorted(editions,key=version):
        if version(history) > version(report):
            break
        for item in history.get('recategorized',[]):
            moved[item['old'],item['catalog_id']]=item
        for item in history.get('retired',[]):
            retired[item['previous_category'],item['catalog_id']]=item
    counts=Counter(p['category'] for p in papers)
    scopes=Counter(p['scope'] for p in papers)
    detail=Counter(p['record_type'] for p in papers)
    # Keep one record per line so updates remain diffable as the catalog grows.
    def compact(obj):
        return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    metadata=compact({'config':config,'categories':categories,'routes':routes,'resources':resources,'ai_tasks':tasks,'releases':releases})
    records=',\n'.join(compact(dict(p,bibtex=bibtex(p))) for p in ordered)
    payload=metadata[:-1]+',"papers":[\n'+records+'\n]}'
    out={'docs/catalog.js':'// Generated by tools/build.py; edit data/*.json instead.\nwindow.TORNADO_CATALOG = '+payload+';\n',
         'papers/references.bib':'% Generated bibliography. Partial author records explicitly use "and others".\n% For missing bylines, the author field is omitted. Check publisher metadata before manuscript submission.\n\n'+'\n'.join(bibtex(p) for p in ordered),
         'papers/catalog.csv':csv_text(ordered),
         'papers/NEW_PAPERS.csv':csv_text(latest),
         'papers/REVIEW_1742.csv':review_csv(root,byid),
         'papers/RESOURCES.csv':resource_csv(resources),
         'papers/RESOURCES.md':resource_markdown(resources,byid,config['website_url'])}
    out.update(task_files(tasks,ordered,releases,config['website_url']))
    toc='\n'.join(f"- [{c['number']} · {c['name']} ({counts[c['id']]})]({c['id']}.md)" for c in categories)
    for c in categories:
        subset=[p for p in ordered if p['category']==c['id']]
        body=f"# {c['name']}\n\n{c['name_zh']} · {len(subset)} records · snapshot {config['snapshot_date']}\n\n[Back to the catalog](README.md) · [Scope and evaluation](../guides/TASKS.md)\n\n"+'\n---\n\n'.join(md(p) for p in subset)
        # Keep previously shared links usable without double-counting moved entries.
        notices=[]
        for item in moved.values():
            if item['old']==c['id'] and item['catalog_id'] in byid and byid[item['catalog_id']]['category']!=c['id']:
                p=byid[item['catalog_id']]
                notices.append(f"""<a id="{p['id']}"></a>\nMoved to [{p['title']}]({p['category']}.md#{p['id']}).""")
        for item in retired.values():
            if item['previous_category']==c['id'] and item['catalog_id'] not in byid:
                notices.append(f"""<a id="{item['catalog_id']}"></a>\nRetired [{item['title']}]({item['source']}). {item['reason']}""")
        if notices:
            body+='\n## Previous links / 旧链接\n\n'+'\n\n'.join(notices)+'\n'
        out[f"papers/{c['id']}.md"]=body
    out['papers/README.md']=f"# The literature atlas\n\n{len(papers)} source-linked records as of {config['snapshot_date']}. {detail['annotated']} annotated entries and {detail['bibliographic']} bibliographic entries awaiting detailed reading. Inclusion does not imply endorsement or reproduction.\n\n`direct`: tornado-specific. `context`: severe-storm or operational context. `transfer`: potentially useful weather AI, not tornado validation.\n\n[Full catalog](ALL_PAPERS.md) · [AI by task](AI_TASKS.md) · [New records (CSV)](NEW_PAPERS.csv) · [Code index](CODE_INDEX.md) · [Datasets and software](RESOURCES.md) · [BibTeX](references.bib) · [CSV](catalog.csv)\n\n{toc}\n"
    # A lightweight chronological index avoids duplicating the full category files.
    index=['# All papers by year / 分年目录','',
           f"{len(papers)} records · {config['snapshot_date']} · [Search the atlas]({config['website_url']}) · [Latest additions](NEW_PAPERS.csv) · [Topics](README.md) · [Code](CODE_INDEX.md) · [CSV](catalog.csv) · [BibTeX](references.bib)",
           '', 'Open a title for its citation, paper link, evidence and code where available. 点击题名查看出处、原文和相关代码。']
    previous=None
    for p in ordered:
        if previous!=p['year']:
            previous=p['year']
            index.extend(['',f"## {previous}",''])
        title=p['title'].replace('[','\\[').replace(']','\\]')
        code_link=f" · [Code]({p['code_url']})" if p['code_url'] else ''
        distinguish=''
        if p.get('title_disambiguation'):
            distinguish=' · '+' · '.join(filter(None,[next(iter(p['authors']),''),p['venue'],p.get('citation_locator')]))
        index.append(f"- [{title}]({p['category']}.md#{p['id']}){distinguish}{code_link}")
    out['papers/ALL_PAPERS.md']='\n'.join(index)+'\n'
    code_papers=[p for p in ordered if p['code_url']]
    github_links = [p['code_url'] for p in code_papers if urlsplit(p['code_url']).hostname == 'github.com']
    github_repos = {tuple(urlsplit(url).path.strip('/').casefold().split('/')[:2]) for url in github_links}
    out['papers/NEW_CODE_LINKS.csv']=csv_text([p for p in code_papers if p['id'] in updated_code])
    code_rows=[]
    for p in code_papers:
        host=urlsplit(p['code_url']).hostname or ''
        label={'github.com':'GitHub','gitlab.inria.fr':'GitLab','www.datacommons.psu.edu':'Penn State','zenodo.org':'Zenodo','figshare.com':'Figshare','codeocean.com':'Code Ocean'}.get(host,'Code archive')
        if host=='doi.org':
            label={'10.24433':'Code Ocean','10.5281':'Zenodo','10.26208':'Penn State','10.6084':'Figshare'}.get(p['code_url'].split('/')[3],label)
        title=p['title'].replace('|','\\|')
        pdf=f" · [{pdf_label(p) if p.get('pdf_version') else 'PDF'}]({p['open_pdf_url']})" if p.get('open_pdf_url') and p['open_pdf_url']!=p['url'] else ''
        check=checks.get(p['id'],{})
        scope=check.get('release_scope','See the archived release for scope.').replace('|','\\|')
        if check.get('evidence'):
            scope+=f" [Evidence]({check['evidence']})"
        code_rows.append(f"| {p['year']} | [{title}]({p['url']}){pdf} | [{label}]({p['code_url']}) | {scope} [Details]({p['category']}.md#{p['id']}) |")
    recent_code_link=f"[New paper and code links (CSV) · {len(updated_code)}](NEW_CODE_LINKS.csv) · " if updated_code else ""
    out['papers/CODE_INDEX.md']=f"# Paper and code links / 论文与代码\n\n{recent_code_link}[Browse all {len(code_papers)} papers with code]({config['website_url']}#collection?code=1). {len(github_links)} links point to {len(github_repos)} distinct GitHub repositories. Some papers share a repository and link to separate directories. See the [link checks](../data/curation/{config['curation_prefix']}-search.json) for sources and release scope. A release can cover data access, analysis, inference or training. Code execution and reported results have not been independently verified.\n\n| Year | Paper / primary source | Code | Release scope and evidence |\n|---|---|---|---|\n"+'\n'.join(code_rows)+'\n'
    table_en='\n'.join(f"| {c['number']} | [{c['name']}](papers/{c['id']}.md) | {counts[c['id']]} |" for c in categories)
    table_zh='\n'.join(f"| {c['number']} | [{c['name_zh']}](papers/{c['id']}.md) | {counts[c['id']]} |" for c in categories)
    route_lines=[]
    for r in routes:
        route_lines.append(f"### {r['level']} · {r['name']} / {r['name_zh']}\n\n{r['description']} {r['description_zh']}\n\n"+'\n'.join(f"{i+1}. [{byid[k]['year']} — {byid[k]['title']}](../papers/{byid[k]['category']}.md#{k})" for i,k in enumerate(r['papers'])))
    out['guides/READING_ROUTES.md']='# Reading routes / 阅读路线\n\nThese suggested sequences group studies by topic. Read primary papers and inspect data availability before implementing.\n\n'+'\n\n'.join(route_lines)+'\n\n**Do not skip the timestamp audit.** A convincing model can still learn from observations unavailable at its claimed forecast issue time.\n'
    related=[p for p in ordered if p.get('related_code_url')]
    if related:
        out['papers/CODE_INDEX.md']+='\n## Related software / 相关软件\n\nThese implementations or dependencies may help readers. They are excluded from the counts above.\n\n'
        for p in related:
            detail_text=next(item['release_scope'] for item in releases[p['id']] if item['field']=='related_code_url')
            out['papers/CODE_INDEX.md']+=f"- {p['year']} · [{p['title']}]({p['url']}) · [Related software]({p['related_code_url']}) · {detail_text} [Details]({p['category']}.md#{p['id']})\n"
    materials=[p for p in ordered if p.get('materials_url')]
    if materials:
        out['papers/CODE_INDEX.md']+='\n## Related materials / 配套资料\n\nData, configurations, slides or documents. These links are tracked separately from software releases.\n\n'
        for p in materials:
            detail_text=next(item['release_scope'] for item in releases[p['id']] if item['field']=='materials_url')
            out['papers/CODE_INDEX.md']+=f"- {p['year']} · [{p['title']}]({p['url']}) · [Materials]({p['materials_url']}) · {detail_text} [Details]({p['category']}.md#{p['id']})\n"
    additional = report.get('additional_repositories', [])
    if additional:
        out['papers/CODE_INDEX.md'] += '\n## Additional releases / 同篇研究的其他资源\n\nThese are separate from the primary author-code count. Read each relationship before use.\n\n'
        for item in additional:
            p = byid[item['catalog_id']]
            out['papers/CODE_INDEX.md'] += f"- [{p['title']}]({p['category']}.md#{p['id']}) · [Release]({item['url']}) · {item['release_scope']}\n"
    replacements={'COUNT':str(len(papers)),'CATEGORY_COUNT':str(len(categories)),'DATE':config['snapshot_date'],'START_YEAR':str(min(p['year'] for p in papers)),'END_YEAR':str(max(p['year'] for p in papers)),'DIRECT_COUNT':str(scopes['direct']),'CONTEXT_COUNT':str(scopes['context']),'TRANSFER_COUNT':str(scopes['transfer']),'CATEGORY_TABLE_EN':table_en,'CATEGORY_TABLE_ZH':table_zh}
    pdf_count=sum(bool(p.get('open_pdf_url')) for p in papers)
    abstract_count=sum(p['publication_status']=='abstract' for p in papers)
    index_count=sum(bool(p.get('index_only')) for p in papers)
    reference_count=sum(bool(p.get('reference_only')) for p in papers)
    replacements.update({'REFERENCE_COUNT':str(reference_count),'ABSTRACT_COUNT':str(abstract_count),'INDEX_COUNT':str(index_count),'RELATED_COUNT':str(len(related))})
    replacements.update({'PDF_COUNT':str(pdf_count),'MATERIALS_COUNT':str(len(materials)), 'PREVIOUS_COUNT':str(config['previous_count']), 'CURATION_PREFIX':config['curation_prefix'], 'EDITION':config['edition']})
    replacements.update({'ANNOTATED_COUNT':str(detail['annotated']),'BIBLIOGRAPHIC_COUNT':str(detail['bibliographic']),'CODE_COUNT':str(sum(bool(p['code_url']) for p in papers)),'ADDED_COUNT':str(len(latest)),'NEW_CODE_COUNT':str(len(updated_code)),'GITHUB_COUNT':str(len(github_links)),'GITHUB_REPOS':str(len(github_repos)),'WEBSITE_URL':config['website_url']})
    replacements.update({'TASK_COUNT':str(len(selected_ids)), 'NEW_PDFS':str(report['open_pdfs']['added']+report['open_pdfs']['attached_to_older_entries']), 'BACKFILLED_PDFS':str(report['open_pdfs']['attached_to_older_entries'])})
    decisions=report['screening']['decisions']
    replacements.update({k.upper()+'_COUNT':str(decisions.get(k,0)) for k in ('version','companion','excluded','deferred')})
    replacements.update({'ROUTE_COUNT':str(len(routes)),'REVIEW_COUNT':str(report['screening']['candidates']),'RESOURCE_COUNT':str(len(resources['items']))})
    for name in ['README.md','README.zh-CN.md']:
        text=(root/'templates'/name).read_text(encoding='utf-8')
        for key,value in replacements.items():text=text.replace('{{'+key+'}}',value)
        out[name]=text
    out['data/stats.json']=json.dumps({'records':len(papers),'ai_task_records':len(selected_ids),'ai_tasks':{t['id']:len(t['papers']) for t in tasks},'categories':len(categories),'by_scope':dict(sorted(scopes.items())),'by_category':dict(sorted(counts.items())),'by_record_type':dict(sorted(detail.items())),'by_status':dict(sorted(Counter(p['publication_status'] for p in papers).items())),'doi_links':sum(bool(p['doi']) for p in papers),'arxiv_links':sum(bool(p['arxiv']) for p in papers),'github_links':len(github_links),'github_repositories':len(github_repos),'edition':config['edition'],'new_records':len(latest),'new_code_links':len(updated_code),'code_links':sum(bool(p['code_url']) for p in papers),'open_pdf_links':pdf_count,'pdf_versions':dict(sorted(Counter(p['pdf_version']for p in papers if p.get('pdf_version')).items())),'resources':len(resources['items']),'resources_with_paper':sum('paper_id'in r for r in resources['items']),'materials_links':len(materials),'related_software_links':len(related),'index_only':index_count,'reference_only':reference_count,'snapshot':config['snapshot_date']},indent=2,ensure_ascii=False)+'\n'
    # Keep one canonical SVG; inline it so motion controls work offline and over HTTP.
    page=(root/'templates/index.html').read_text(encoding='utf-8')
    # Cache keys must also change when the interface or data is fixed within an edition.
    for name in ('style.css', 'app.js', 'catalog.js', 'motion.js'):
        path='docs/'+name
        content=out[path] if path in out else (root/path).read_text(encoding='utf-8')
        digest=hashlib.sha256((content.rstrip()+'\n').encode('utf-8')).hexdigest()[:12]
        page=page.replace('{{'+name.upper().replace('.', '_')+'_HASH}}',digest)
    out['docs/index.html']=page.replace('{{LAST_ROUTE}}',f'{len(routes):02d}').replace('{{EDITION}}',config['edition']).replace('{{CURATION_PREFIX}}',config['curation_prefix']).replace('{{STORM_SVG}}',(root/'docs/storm.svg').read_text(encoding='utf-8').strip())
    return {k:v.rstrip()+'\n' for k,v in out.items()}

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');args=ap.parse_args()
    try:generated=outputs()
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(f'Build failed: {exc}');return 1
    stale=[]
    for name,text in generated.items():
        path=ROOT/name
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8')!=text:stale.append(name)
        else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8',newline='\n')
    if stale:print('Regenerate with python tools/build.py:\n'+'\n'.join(stale));return 1
    print(f'{"Checked" if args.check else "Generated"} {len(generated)} deterministic files.');return 0
if __name__=='__main__':raise SystemExit(main())
