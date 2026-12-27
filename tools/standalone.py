"""Create a single-file, offline HTML preview with inline assets and catalog."""
from __future__ import annotations
import argparse
import base64
import re
from pathlib import Path
from catalog import ROOT

def render(root: Path = ROOT) -> str:
    docs=root/'docs';text=(docs/'index.html').read_text(encoding='utf-8')
    css=(docs/'style.css').read_text(encoding='utf-8')
    text,count=re.subn(r'<link rel="stylesheet" href="style\.css(?:\?[^"]*)?">',lambda _: '<style>\n'+css+'\n</style>',text)
    if count!=1:
        raise ValueError(f'Expected one local stylesheet, found {count}')
    favicon=base64.b64encode((docs/'favicon.svg').read_bytes()).decode('ascii')
    text=text.replace('href="favicon.svg"','href="data:image/svg+xml;base64,'+favicon+'"')
    # The website can version asset URLs. Resolve just the local filename
    # from a fixed set, fail if a required script is absent or duplicated.
    for name in ('catalog.js', 'motion.js', 'app.js'):
        content=(docs/name).read_text(encoding='utf-8').replace('</script','<\\/script')
        pattern=rf'<script src="{re.escape(name)}(?:\?[^"]*)?"></script>'
        text,count=re.subn(pattern,lambda _: '<script>\n'+content+'\n</script>',text)
        if count != 1:
            raise ValueError(f'Expected one script tag for {name}, found {count}')
    return text

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(render(),encoding='utf-8');print(args.output);return 0
if __name__=='__main__':raise SystemExit(main())
