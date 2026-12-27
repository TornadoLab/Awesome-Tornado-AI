"""Validate provenance and catalog integrity without contacting external sites."""
from __future__ import annotations
import sys
from catalog import load, validate, load_resources
from screening import journal_page_matches

def main() -> int:
    try:
        data=load()
        errors=validate(*data)
        resources=load_resources(data[0])
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f'Catalog read/shape error: {exc}',file=sys.stderr);return 1
    if errors:
        print('\n'.join(errors),file=sys.stderr);return 1
    for left,right in journal_page_matches(data[0]):
        print(f'Review shared journal pagination for {left} and {right}',file=sys.stderr)
    print(f'OK: {len(data[0])} records, {len(data[1])} categories, {len(resources["items"])} resource links. Metadata integrity only; not an external link or scientific-result audit.')
    return 0
if __name__=='__main__':raise SystemExit(main())
