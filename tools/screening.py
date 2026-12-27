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
