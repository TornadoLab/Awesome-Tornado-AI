"""Shared, dependency-free catalog utilities. Python 3.10+."""
from __future__ import annotations
import csv
import io
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ARXIV_ID = re.compile(r'(?:\d{4}\.\d{4,5}|[a-z][a-z0-9-]*(?:\.[A-Z]{2})?/\d{7})')
STATUSES = {'journal', 'conference', 'preprint', 'report', 'chapter', 'thesis', 'abstract', 'book'}
SCOPES = {'direct', 'context', 'transfer'}
RECORD_TYPES = {'annotated', 'bibliographic'}
REQUIRED = {'id','year','title','authors','authors_complete','venue',
            'publication_status','category','scope','method','inputs',
            'target_and_horizon','summary','summary_zh','region','url',
            'doi','arxiv','code_url','preprint_year','caveat','sources','verification','record_type'}

def load(root: Path = ROOT) -> tuple[list[dict], list[dict], dict, list[dict]]:
    def read(name: str):
        return json.loads((root / 'data' / name).read_text(encoding='utf-8'))
    return read('papers.json'), read('categories.json'), read('config.json'), read('routes.json')

def safe_url(value: object) -> bool:
    if not isinstance(value, str) or any(ch.isspace() for ch in value):
        return False
    try:
        parts = urlsplit(value)
        return parts.scheme == 'https' and bool(parts.hostname) and not parts.username and not parts.password
    except ValueError:
        return False

def normalized_title(value: str) -> str:
    return re.sub(r'[^\w]+', '', value.casefold())

def doi_url(doi: str) -> str:
    """Keep legacy AMS DOI punctuation from breaking Markdown/HTML links."""
    return 'https://doi.org/' + quote(doi, safe='/')

def arxiv_source(url: str) -> str | None:
    """Map record pages, versioned PDFs and DataCite DOI links to one deposit."""
    if not isinstance(url, str):
        return None
    match = re.fullmatch(
        r'https?://(?:(?:(?:www|export)\.)?arxiv\.org/(?:abs|pdf|html)/|(?:dx\.)?doi\.org/10\.48550/arxiv\.)'
        r'(' + ARXIV_ID.pattern + r')(?:v\d+)?(?:\.pdf)?(?:[?#].*)?', unquote(url), re.I)
    return match.group(1).casefold() if match else None


def source_ids(p: dict) -> set[str]:
    """Stable catalogue identifiers, including metadata-only records."""
    urls = p.get('sources')
    if not isinstance(urls, list):
        return set()
    return {url.rstrip('/') for url in urls if isinstance(url, str) and re.fullmatch(
        r'https://(?:openalex\.org/W\d+|pubmed\.ncbi\.nlm\.nih\.gov/\d+|pmc\.ncbi\.nlm\.nih\.gov/articles/PMC\d+|repository\.library\.noaa\.gov/view/noaa/\d+)/?',url)}

def byline_reference(p: dict) -> bool:
    if p.get('doi'):
        return True
    # Unsigned journal notes can share a scanned page with an unrelated DOI.
    # Require a page-level NOAA source and a complete, matching print locator.
    scan = re.fullmatch(
        r'https://library\.oarcloud\.noaa\.gov/docs\.lib/htdocs/rescue/mwr/(\d{3})/'
        r'mwr-\1-(\d{2})-(\d{4})[a-z]?\.pdf#page=([1-9]\d*)', str(p.get('url','')))
    if scan and p.get('venue') == 'Monthly Weather Review' and p.get('publication_status') == 'journal':
        volume, issue, start, offset = map(int, scan.groups())
        return (1 <= issue <= 12 and p.get('year') == 1872 + volume
                and p.get('citation_locator') == f'vol. {volume} · no. {issue} · p. {start + offset - 1}'
                and p.get('open_pdf_url') == p['url'] and p['url'] in (p.get('sources') or []))
    keys = source_ids(p)
    if any('.ncbi.nlm.nih.gov/' in key for key in keys):
        return True
    return bool(keys and re.search(r'CNKI [A-Z]+\d+$', str(p.get('citation_locator',''))))

def publication_ids(p: dict) -> set[str]:
    """Accept stable archive entries as evidence for reviewed title collisions."""
    keys = source_ids(p)
    # File names in the SPC author archive and individual thesis pages in
    # the OU IDEA lab index identify works. Shared index pages do not.
    for url in p.get('sources') or []:
        if isinstance(url, str) and re.fullmatch(
            r'https://(?:www\.spc\.noaa\.gov/publications/[a-z0-9_-]+/[A-Za-z0-9_.-]+\.pdf'
            r'|mcgovern-fagg\.org/idea_html/theses/[a-zA-Z0-9_-]+/?)', url
        ):
            keys.add(url.rstrip('/'))
    return keys

def distinct_publications(left: dict, right: dict) -> bool:
    """Same title requires an explicit review plus independent citation evidence."""
    if left['doi'] and right['doi']:
        if left['doi'].casefold() == right['doi'].casefold():
            return False
    else:
        # A second URL for one index record cannot establish a second publication.
        a, b = publication_ids(left), publication_ids(right)
        if not (a or left['doi']) or not (b or right['doi']) or a & b or left['url'] == right['url']:
            return False
    if not (left.get('title_disambiguation') and right.get('title_disambiguation')):
        return False
    if left['year'] != right['year'] or normalized_title(left['venue']) != normalized_title(right['venue']):
        return True
    for key in ('authors', 'citation_locator'):
        a, b = left.get(key), right.get(key)
        if a and b and normalized_title(str(a)) != normalized_title(str(b)):
            return True
    return False

def validate(papers: list[dict], categories: list[dict], config: dict,
             routes: list[dict]) -> list[str]:
    errors: list[str] = []
    try:
        snapshot = date.fromisoformat(config['snapshot_date'])
    except (KeyError, TypeError, ValueError):
        return ['config.snapshot_date must be an ISO calendar date']
    cat_ids = {c['id'] for c in categories}
    for c in categories:
        if not re.fullmatch(r'[a-z][a-z0-9-]*', c['id']):
            errors.append('Invalid category ID')
    if len(cat_ids) != len(categories):
        errors.append('Duplicate category ID')
    seen: dict[str, set] = {k: set() for k in ['id','doi','arxiv']}
    withdrawn = {key.casefold() for key in config.get('withdrawn_arxiv', [])}
    by_title: dict[str, list[dict]] = {}
    by_cnki: dict[str, str] = {}
    for index, p in enumerate(papers):
        name = str(p.get('id', f'row {index}'))
        missing = REQUIRED - p.keys()
        if missing:
            errors.append(f'{name}: missing {sorted(missing)}')
            continue
        if not re.fullmatch(r'[a-z][a-z0-9-]*', p['id']):
            errors.append(f'{name}: invalid ID')
        if not isinstance(p['year'], int) or not 1700 <= p['year'] <= snapshot.year:
            errors.append(f'{name}: invalid/future year')
        if p['publication_status'] not in STATUSES or p['scope'] not in SCOPES:
            errors.append(f'{name}: invalid status/scope')
        if p['record_type'] not in RECORD_TYPES:
            errors.append(f'{name}: invalid record type')
        if p['category'] not in cat_ids:
            errors.append(f'{name}: unknown category')
        if not isinstance(p['authors'], list) or not all(isinstance(a,str) and a.strip() for a in p['authors']):
            errors.append(f'{name}: authors must be non-empty strings')
        elif len(p['authors']) > 1 and not p.get('institutional_byline'):
            # Some registries interleave affiliation rows with personal names.
            # Require a byline review instead of silently deleting a contributor.
            for author in p['authors']:
                if re.search(r'\b(?:University|Department of|Faculty of|School of|Weather Forecast Office)\b|^NOAA/NWS[/,]', author, re.I):
                    errors.append(f'{name}: possible affiliation in author list, check the printed byline')
                    break
        elif not p['authors'] and (p['authors_complete'] is not False or not byline_reference(p)):
            errors.append(f'{name}: missing byline requires a citable identifier and incomplete author flag')
        if type(p['authors_complete']) is not bool:
            errors.append(f'{name}: authors_complete must be boolean')
        for field in ['title','venue','method','inputs','target_and_horizon','summary','summary_zh','region','caveat']:
            if not isinstance(p[field], str) or not p[field].strip():
                errors.append(f'{name}: empty/invalid {field}')
        for field in ('citation_locator', 'title_disambiguation'):
            if field in p and (not isinstance(p[field], str) or not p[field].strip()):
                errors.append(f'{name}: invalid {field}')
        if 'added_in' in p and not re.fullmatch(r'\d+\.\d+\.\d+', str(p['added_in'])):
            errors.append(f'{name}: invalid edition')
        if 'alternate_titles' in p:
            aliases=p['alternate_titles']
            if (not isinstance(aliases,list) or not aliases or
                    any(not isinstance(t,str) or not t.strip() for t in aliases) or
                    len({normalized_title(t) for t in [p['title'],*aliases]})!=len(aliases)+1):
                errors.append(f'{name}: invalid or duplicate alternate title')
        if 'pdf_version' in p and (not p.get('open_pdf_url') or p['pdf_version'] not in ('arxiv','preprint','proceedings','manuscript','report')):
            errors.append(f'{name}: pdf_version needs a document and a supported version')
        if 'institutional_byline' in p and (type(p['institutional_byline']) is not bool or not p['authors'] or p.get('editor_byline')):
            errors.append(f'{name}: institutional_byline requires an organization and no editor byline')
        if 'editor_byline' in p and (type(p['editor_byline']) is not bool or p['publication_status']!='book' or not p['authors']):
            errors.append(f'{name}: editor_byline needs named book editors')
        for field in ('open_pdf_url', 'materials_url', 'related_code_url'):
            if field in p and (not safe_url(p[field]) or not isinstance(p['sources'], list) or p[field] not in p['sources']):
                errors.append(f'{name}: {field} requires an HTTPS source')
        for field in ('url', 'code_url'):
            if p.get(field) and (not isinstance(p['sources'], list) or p[field] not in p['sources']):
                errors.append(f'{name}: {field} must be in the evidence sources')
        if p.get('materials_url') and p['materials_url'] == p['code_url']:
            errors.append(f'{name}: separate materials from code')
        if p.get('related_code_url') and p['related_code_url'] == p['code_url']:
            errors.append(f'{name}: separate related software from paper code')
        if p['publication_status'] == 'abstract' and 'open_pdf_url' in p:
            errors.append(f'{name}: conference abstract cannot claim a full paper PDF')
        if 'index_only' in p and type(p['index_only']) is not bool:
            errors.append(f'{name}: index_only must be boolean')
        if 'reference_only' in p:
            if type(p['reference_only']) is not bool:
                errors.append(f'{name}: reference_only must be boolean')
            elif p['reference_only'] and (p['record_type'] != 'bibliographic' or
                    any(p.get(k) for k in ('index_only','doi','arxiv','code_url','open_pdf_url','materials_url','related_code_url'))):
                errors.append(f'{name}: reference_only cannot claim a primary identifier, annotation or asset')
        for field in ['url','code_url']:
            if (field == 'url' or p[field] is not None) and not safe_url(p[field]):
                errors.append(f'{name}: unsafe/invalid {field}')
        if not isinstance(p['sources'],list) or not p['sources'] or not all(safe_url(u) for u in p['sources']):
            errors.append(f'{name}: require HTTPS provenance URLs')
        if p['doi'] is not None and not re.fullmatch(r'10\.\d{4,9}/\S+',p['doi'],flags=re.I):
            errors.append(f'{name}: invalid DOI')
        if withdrawn:
            deposits = {str(p.get('arxiv') or '').casefold()}
            if isinstance(p['sources'],list):
                deposits.update(arxiv_source(url) for url in p['sources'])
            if deposits & withdrawn:
                errors.append(f'{name}: withdrawn arXiv deposit in active links')
        if p['arxiv'] is not None and not ARXIV_ID.fullmatch(p['arxiv']):
            errors.append(f'{name}: invalid arXiv ID')
        if p['preprint_year'] is not None and (not isinstance(p['preprint_year'],int) or not 1800 <= p['preprint_year'] <= p['year']):
            errors.append(f'{name}: invalid preprint year')
        v=p['verification']
        if not isinstance(v,dict) or v.get('level') not in {'metadata','full_text','reproduced'} or type(v.get('reproduced')) is not bool:
            errors.append(f'{name}: invalid verification record')
        else:
            try:
                checked=date.fromisoformat(v.get('checked_on',''))
                if checked>snapshot:
                    errors.append(f'{name}: verification after snapshot')
            except (ValueError,TypeError):
                errors.append(f'{name}: invalid checked_on')
            if v.get('reproduced') != (v.get('level')=='reproduced'):
                errors.append(f'{name}: inconsistent reproduction claim')
        titles = p.get('alternate_titles')
        keys = {normalized_title(t) for t in [p['title'], *(titles if isinstance(titles,list) else [])] if isinstance(t,str)}
        for title_key in sorted(keys):
            for other in by_title.setdefault(title_key, []):
                if not distinct_publications(other, p):
                    errors.append(f"{name}: duplicate title with {other['id']}")
            by_title[title_key].append(p)
        for cnki in set(re.findall(r'\bCNKI ([A-Z]+\d+)\b',str(p.get('citation_locator','')))):
            if cnki in by_cnki:
                errors.append(f'{name}: duplicate CNKI {cnki} with {by_cnki[cnki]}')
            by_cnki[cnki] = name
        for key in seen:
            value = p[key].casefold() if isinstance(p[key], str) else p[key]
            if value:
                if value in seen[key]:
                    errors.append(f'{name}: duplicate {key}: {value}')
                seen[key].add(value)
    route_ids=set()
    for route in routes:
        if not re.fullmatch(r'[a-z][a-z0-9-]*', route['id']):
            errors.append('Invalid route ID')
        if route['id'] in route_ids:
            errors.append(f"Duplicate route: {route['id']}")
        route_ids.add(route['id'])
        for paper_id in route['papers']:
            if paper_id not in seen['id']:
                errors.append(f"{route['id']}: unknown route paper {paper_id}")
    return errors

def bib_escape(value: str) -> str:
    mapping={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(mapping.get(c,c) for c in value)

def bibtex(p: dict) -> str:
    kind={'journal':'article','conference':'inproceedings','report':'techreport','chapter':'incollection','book':'book'}.get(p['publication_status'],'misc')
    fields={'title':bib_escape(p['title'])}
    if p['authors']:
        names = [bib_escape(a) for a in p['authors']]
        if p.get('institutional_byline'):
            # Protect agency names, especially those containing "and", as literal BibTeX authors.
            names = ['{' + name + '}' for name in names]
        fields['editor' if p.get('editor_byline') else 'author']=' and '.join(names)+(' and others' if not p['authors_complete'] else '')
    fields['year']=str(p['year'])
    if p.get('citation_locator'):
        for item in p['citation_locator'].split(' · '):
            label, _, value = item.partition(' ')
            key = {'vol.':'volume', 'no.':'number', 'p.':'pages', 'pp.':'pages'}.get(label)
            if key and value:
                fields[key] = bib_escape(value.replace('–', '--'))
    venue_key={'journal':'journal','conference':'booktitle','chapter':'booktitle','report':'institution','book':'publisher'}.get(p['publication_status'],'howpublished')
    # Degree level is not always deposited. Avoid inferring a PhD.
    prefix={'abstract':'Conference abstract or presentation, ', 'thesis':'Thesis, '}.get(p['publication_status'],'')
    fields[venue_key]=bib_escape(prefix + p['venue'])
    if p['doi']: fields['doi']=p['doi']
    fields['url']=p['url']
    if p['arxiv'] and p['publication_status']=='preprint':
        fields.update({'archivePrefix':'arXiv','eprint':p['arxiv']})
    if not p['authors']:
        fields['note']='Author not identified in available metadata. Check the original byline before citing'
    elif not p['authors_complete']:
        fields['note']='Partial author metadata; verify the full author list at the primary source before manuscript submission'
    if p.get('reference_only'):
        warning='Secondary citation. The URL opens the citing article. Verify the original publication before citing'
        fields['note']='. '.join(filter(None,(fields.get('note'),warning)))
    return '@'+kind+'{'+p['id']+',\n'+',\n'.join(f'  {k} = {{{v}}}' for k,v in fields.items())+'\n}\n'

def load_ai_tasks(papers: list[dict], root: Path = ROOT) -> list[dict]:
    """Read manually selected task groups. Membership may overlap across tasks."""
    tasks = json.loads((root/'data'/'ai_tasks.json').read_text(encoding='utf-8'))
    ids = {p['id'] for p in papers}
    seen = {'all'}
    for task in tasks:
        key = task['id']
        if not re.fullmatch('[a-z][a-z0-9-]*', key) or key in seen:
            raise ValueError(f'{key}: duplicate or invalid task')
        if not all(task[f].strip() for f in ('name','name_zh','description','description_zh')):
            raise ValueError(f'{key}: missing task description')
        members = task['papers']
        if not members or len(members) != len(set(members)) or not set(members) <= ids:
            raise ValueError(f'{key}: missing, unknown or duplicate task member')
        seen.add(key)
    return tasks


def release_links(report: dict, papers: list[dict]) -> dict:
    """Keep each release's relationship to the publication in the exported data."""
    by_id = {p['id']:p for p in papers}
    result = {}
    for ledger, field in (('code_checks','code_url'), ('materials_checks','materials_url'),
                          ('related_software_checks','related_code_url'), ('additional_repositories','additional')):
        for row in report[ledger]:
            pid, url = row['catalog_id'], row['url']
            p = by_id[pid]
            if not safe_url(url) or (field != 'additional' and p.get(field) != url):
                raise ValueError(f'{pid}: incorrect release URL in {ledger}')
            if row.get('evidence') and not safe_url(row['evidence']):
                raise ValueError(f'{pid}: invalid attribution link')
            item = {k:row[k] for k in ('url','release_scope','evidence') if row.get(k)}
            result.setdefault(pid, []).append(dict(field=field, **item))
    return result


def load_resources(papers: list[dict], root: Path = ROOT) -> dict:
    """Load the separate release directory. A dataset never increments the paper count."""
    data = json.loads((root/'data'/'resources.json').read_text(encoding='utf-8'))
    ids = {p['id'] for p in papers}
    keys, destinations = set(), set()
    for item in data['items']:
        key = item['id']
        if not re.fullmatch('[a-z0-9-]+', key) or key in keys or item['url'] in destinations:
            raise ValueError(f'{key}: duplicate resource or invalid ID')
        if item['kind'] not in data['types'] or item['topic'] not in data['topics']:
            raise ValueError(f'{key}: invalid resource type or topic')
        if not item['title'].strip() or not item['zh'].strip():
            raise ValueError(f'{key}: missing resource name or description')
        if 'paper_id' in item and item['paper_id'] not in ids:
            raise ValueError(f'{key}: unknown resource paper')
        for field in ('url', 'portal', 'github'):
            if field in item and not safe_url(item[field]):
                raise ValueError(f'{key}: resource requires a public HTTPS URL')
        if 'github' in item and not re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+',item['github']):
            raise ValueError(f'{key}: expected GitHub repository')
        if item.get('source_key') and item['url'] != doi_url(item['source_key']):
            raise ValueError(f'{key}: unexpected DOI URL')
        keys.add(key)
        destinations.add(item['url'])
    return data

def resource_csv(data: dict) -> str:
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=['id','topic','kind','title','zh','url','portal',
                                            'github','paper_id','source_key'], lineterminator='\n')
    writer.writeheader()
    for item in data['items']:
        writer.writerow({k:"'"+s if s.startswith(('=','+','-','@','\t','\r')) else s for k,s in item.items()})
    return buf.getvalue()

def csv_text(papers: list[dict], memberships: dict | None = None) -> str:
    buf=io.StringIO(newline='')
    fields=['id','year','title','authors','authors_complete','venue','publication_status','category','scope','record_type','method','inputs','target_and_horizon','summary','summary_zh','region','doi','arxiv','url','code_url','checked_on','citation_locator','open_pdf_url','materials_url','added_in','title_disambiguation','caveat','related_code_url','index_only','pdf_version','editor_byline','alternate_titles','institutional_byline','reference_only']
    if memberships is not None:
        fields += ['tasks','verification_level']
    out=csv.DictWriter(buf,fieldnames=fields,lineterminator='\n');out.writeheader()
    for p in papers:
        row={k:p.get(k,'') for k in fields}
        row['authors']='; '.join(p['authors'])+(' et al. [incomplete metadata]' if p['authors'] and not p['authors_complete'] else '')
        row['alternate_titles']=' | '.join(p.get('alternate_titles',[]))
        if memberships is not None:
            row['tasks']=' | '.join(memberships[p['id']])
            row['verification_level']=p['verification']['level']
        row['checked_on']=p['verification']['checked_on']
        for k,v in row.items():
            if isinstance(v,str) and v.startswith(('=','+','-','@')):row[k]="'"+v
        out.writerow(row)
    return buf.getvalue()

def filter_papers(papers: list[dict], query: str = '', category: str = '', scope: str = '') -> list[dict]:
    tokens=query.casefold().split()
    exact_id = tokens[0] if len(tokens)==1 and any(p['id'].casefold()==tokens[0] for p in papers) else None
    fields=['title','year','alternate_titles','authors','summary','summary_zh','method','inputs','target_and_horizon','venue','region','id','doi','arxiv','pdf_version','url','code_url','citation_locator','caveat','sources','related_code_url']
    def matches(p):
        if exact_id and p['id'].casefold()!=exact_id:
            return False
        values = [p.get(k) for k in fields]
        text=' '.join(' '.join(v) if isinstance(v,list) else str(v or '') for v in values).casefold()
        text += ' ' + unquote(text).casefold()
        return all(t in text for t in tokens) and (not category or p['category']==category) and (not scope or p['scope']==scope)
    return [p for p in papers if matches(p)]
