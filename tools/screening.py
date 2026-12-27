"""Collect review hints for human screening. Never decide acceptance by regex."""
from __future__ import annotations

import re
import unicodedata


def _fold(value: str) -> str:
    # Keep symbols and word boundaries. A title may have numeric footnote markers.
    text = unicodedata.normalize('NFKD', value.casefold())
    return ''.join(c for c in text if unicodedata.category(c) != 'Mn')


# Include words for waterspouts and historical names from the source languages.
# Strip accents for Latin words only after retaining the full source title.
_STORM = re.compile(
    r'\b(?:(?:pre|post|non|anti|quasi|proto|un|sub)?tornad(?:o(?:es|s|like)?|e[s]?|ic\w*|ogen\w*)'
    r'|water[- ]?spouts?|land[- ]?spouts?|gustnadoe?s?|tromb(?:e[n]?|as?)'
    r'(?: (?:d.agua|marin\w*|d.aria))?|su hortum\w*|puting beliung|смерч\w*|торнадо)'
    r'(?![^\W\d_])|竜巻|龍巻|龙卷|龍捲|용오름'
)
_RADAR = re.compile(
    r'\b(?:meso[- ]?(?:cyclon\w*|vort\w*)|tornad\w* (?:vortex |debris )?signature[s]?'
    r'|(?:debris|vortex) signatures?|hook echo(?:es)?|(?:enhanced )?fujita|ef[- ]?scale|tor-?net)\b'
    r'|中气旋|中氣旋|钩状回波|鉤狀回波'
)
_HOMONYM = re.compile(
    r'\b(?:solar tornado\w*|tornado (?:cash|beams?|diagrams?|charts?|codes?|sign|plots?|optimization)'
    r'|panavia tornado|python tornado|tornado web (?:framework|server)|tornado of (?:change|emotions))\b'
    r'|日冕|龙卷风优化'
)


def review_signals(title: str, abstract: str = '', source_type: str = '') -> list[str]:
    """Advisory tags only. Keep ambiguous and title-free records reviewable."""
    tags = []
    for label, value in [('title', title), ('abstract', abstract)]:
        text = _fold(value or '')
        if _STORM.search(text) or '용오름' in (value or ''):
            tags.append(label + ':storm')
        if _RADAR.search(text):
            tags.append(label + ':radar-or-rating')
        if _HOMONYM.search(text):
            tags.append(label + ':possible-homonym')
    if source_type.casefold() in {'dataset', 'software', 'other', 'posted-content', 'preprint', 'arxiv'}:
        tags.append('check-publication-and-versions')
    return tags


def journal_page_matches(papers: list[dict]) -> list[tuple[str, str]]:
    """Flag shared page boundaries for review, including an index's last-page-only record."""
    groups: dict[tuple, list[tuple[dict, str, str]]] = {}
    matches = set()
    for p in papers:
        if p.get('publication_status') != 'journal':
            continue
        fields = dict(part.split(' ', 1) for part in p.get('citation_locator','').split(' · ') if ' ' in part)
        pages = fields.get('pp.',fields.get('p.',''))
        if not fields.get('vol.') or not fields.get('no.') or not pages:
            continue
        # Many short items share a page. Consider the first printed range, not
        # a non-contiguous continuation page or a number inside a paper ID.
        match = re.fullmatch(r'(\d+)(?:\s*[–—-]\s*(\d+))?', pages.split(',')[0].strip())
        if not match:
            continue
        first,last = match[1],match[2] or match[1]
        key = (p['year'], _fold(p['venue']).strip(), fields['vol.'], fields['no.'])
        for other,start,end in groups.setdefault(key, []):
            if (first,last) == (start,end) and first != last:
                matches.add((other['id'],p['id']))
            elif (first == last) != (start == end) and (first == start or last == end):
                # Require a common author or a possible translation for a single
                # matching boundary. Adjacent articles often share that page.
                names = set(p.get('authors',[]))
                a = p.get('title','')
                b = other.get('title','')
                translated = bool(re.search('[\u3400-\u9fff]',a)) != bool(re.search('[\u3400-\u9fff]',b))
                if translated or names.intersection(other.get('authors',[])):
                    matches.add((other['id'],p['id']))
        groups[key].append((p,first,last))
    return sorted(matches)
