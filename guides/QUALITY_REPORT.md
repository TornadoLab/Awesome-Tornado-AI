# Delivery checks · 2026-12-26

The current [source data](../data/papers.json) generate the website, reference lists, indexes and both READMEs. The [search log](COLLECTION_LOG.md) explains which sources were covered. Commit-specific CI and Pages results are available in [GitHub Actions](https://github.com/TornadoLab/Awesome-Tornado-AI/actions).

## Edition 0.4.0

| Check | Observed result |
|---|---|
| Source coverage | 4,792 distinct primary URLs and 15 populated categories. 4,746 DOI fields and 70 arXiv IDs overlap. 4,637 direct, 144 context and 11 transferable records. |
| Reconciliation | Tests compare the line-ending-normalized SHA-256 digest of the old ledger, the exact deferred key set and every action in the [follow-up ledger](../data/curation/2026-12-26-r2-screen.csv). 1,021 additions, 63 versions, 34 companion records, 624 exclusions. Two retirements are separate. |
| Metadata | 292 annotated entries and 4,500 bibliographic entries. Missing bylines stay explicit. Records with the same title require distinguishing metadata. 91 category changes are listed in the [manifest](../data/curation/2026-12-26-r2-search.json). |
| Access | 711 open PDF links, including 230 for additions. Three unresolved DOI strings are retained for search. Two NIST entries link to metadata because the original files were unavailable. |
| Software | The [code index](../papers/CODE_INDEX.md) lists 84 matches. 73 are GitHub links to 68 distinct repositories. A further ten links are listed as supporting materials. The release manifest records the author-linked GitLab project whose source tree could not be inspected. |
| Build | All 28 generated files matched a clean regeneration. JavaScript syntax checks passed for the app, generated catalog and motion controller. Tests compare the new-record and new-code CSV files to the source records. |
| Local regression | 44 tests run on Windows, 43 passed. Windows did not grant symlink creation for one test, which remains enabled on Linux. |
| Browser | 41 Chrome checks passed across local HTTP and offline HTML. These covered combined new-record and PDF filters, direct filter links, alternate DOI search, separate materials, missing bylines, the reading list, filtered BibTeX export, desktop and narrow phone layouts, and tornado motion with the radar hidden. |

The review used titles, metadata and selected original material. File signatures, identifiers and links establish provenance and access at the time checked. They cannot establish full-text review, long-term availability or independent reproduction. For the distinction between a new record, another version and associated material, see the [search protocol](SEARCH_PROTOCOL.md).

## Archived checks · 0.3.0 · 2026-12-26

| Check | Observed result |
|---|---|
| Catalog and identifiers | 3,773 entries across 15 populated categories. Every entry has a primary URL. 3,730 DOI fields and 70 arXiv IDs include overlaps. Validation covers required fields, identity, URL syntax, dates, publication types, evidence labels and reading-route references. |
| Provenance | [10,652 identifier decisions](../data/curation/2026-12-26-screen.csv) and a [search manifest](../data/curation/2026-12-26-search.json). The manifest lists all 27 updated IDs alongside the additions and records how older pending candidates were handled. |
| Code | 44 GitHub destinations checked against their public pages. One previously linked Code Ocean archive carried forward. The code index and source records distinguish release scope. No code execution claimed. |
| Generation | All 26 generated files match the canonical sources. JavaScript syntax checks passed for the app, generated data and motion controller. |
| Regression suite | 37 tests on Windows, 36 passed and one symlink creation test skipped for insufficient privileges. This test remains enabled on Linux. |
| Browser | 38 checks passed in Chrome with local HTTP and offline standalone HTML. Coverage includes DOI, arXiv and GitHub searches, thesis filtering, bilingual search, a saved reading list, reading routes, progressive loading, downloaded BibTeX, mobile layouts, blocked storage and JavaScript errors. |
| Animation | With the radar hidden, the tornado itself changes the rendered image. The pause check waits for the browser to apply the pause, verifies that animation times stay fixed and compares rendered pixels. The test also covers resuming, leaving the viewport, reduced motion and explicit playback. |

Only 201 records have task and method notes. The other 3,572 are bibliography-level records. All have metadata-level evidence. These checks cannot establish full-text accuracy, exhaustiveness, scientific validity, continued link availability or independent reproducibility.

## Archived checks · 2026-09-29

| Check | Result |
|---|---|
| Canonical catalog integrity | 930 records, 15 populated directions; required fields, IDs, normalized titles, DOI/arXiv duplication, date/status/scope consistency, routes and provenance URL syntax passed. |
| Deterministic generation | 26 generated files match canonical JSON, templates and original artwork. Includes both READMEs, topic pages, paper/code index, BibTeX, CSV and browser data. |
| Offline regression suite | 32 tests run on Windows/Python 3.14: 31 passed; one symlink-creation case skipped because Windows denied the required privilege. The case remains enabled on Linux CI. |
| JavaScript syntax | `node --check` passed for app, generated catalog and motion controls. |
| Real browser interaction | 31 checks passed over local HTTP and subsequently 31 checks passed against the public GitHub Pages HTTPS site, with installed Chrome/Playwright. Both runs also checked standalone offline HTML; no JavaScript errors or failed asset requests. |
| Motion behavior | Measured advancing flow between frames, freeze/resume from the control, offscreen pause/resume and reduced-motion behavior. Media-query event checks wait for the actual asynchronous state change. |
| Search and exports | English/Chinese search; topic/scope/year/status/entry-detail/code filters; direct code links; route order; random discovery; incremental loading; actual downloaded BibTeX matched all filtered records. |
| Reading list and accessibility | Same-origin reload preserved the reading list and URL filters; blocked storage retained session functionality; dialog dismissal, keyboard search and empty state worked. |
| Layout | Desktop 1440 × 1200 and mobile 390 × 844 / 320 px rendered without horizontal page overflow. Original artwork and rendered screenshots inspected. |
| Network-backed research | Live arXiv and Crossref retrieval/screening are recorded in the collection audits; three Crossref query families failed with HTTP 429 and remain documented. |
| Code destinations | 19 GitHub repositories responded successfully via the public API. NowcastNet's author-linked DOI resolved to Code Ocean but its automated retrieval returned HTTP 403. This is not a code-execution test. |
| GitHub access | SSH authenticated as `DerongDeng-dero`. The repository was made public with the owner's authorization. |
| Public deployment | [GitHub Pages](https://tornadolab.github.io/Awesome-Tornado-AI/) returned HTTP 200 without authentication; `main/docs` publishes with HTTPS enforced. [Initial deployment](https://github.com/TornadoLab/Awesome-Tornado-AI/actions/runs/36564176526) succeeded. |

### September scope

In September, the [collection log](COLLECTION_LOG.md) separated the 163 method-annotated entries from the 767 bibliography-only records. All scientific evidence levels were `metadata`; no experiments were independently reproduced. A schema/CI pass does not validate scientific results, comprehensive retrieval, every publication's current correction/retraction status, or every external URL's availability.

Browser validation covers local HTTP, the actual GitHub Pages HTTPS origin, localStorage persistence and offline HTML. This establishes the tested site's operation at the checked snapshot, not future uptime. Remote CI and deployment status should be read from the repository Actions page for each later commit.

## Re-run

```bash
python tools/validate.py
python tools/build.py --check
python -m unittest discover -s tests -v
node --check docs/app.js
node --check docs/catalog.js
node --check docs/motion.js
```

Optional browser checks require Playwright and Chromium, neither of which is a dependency of the published site:

```bash
python -m pip install playwright
python -m playwright install chromium
python tools/browser_smoke.py
# Or use an existing browser:
# python tools/browser_smoke.py --chromium /path/to/chromium
# Check the actual published site:
python tools/browser_smoke.py --url https://tornadolab.github.io/Awesome-Tornado-AI/ --output review/pages-browser
```

The smoke script derives paper counts and route membership from the canonical catalog. Browser evidence is written to the ignored `review/browser/` or `review/pages-browser/` directory; downloaded metadata, raw source pages and local tooling under `review/` are not part of the published repository. See [setup](../SETUP.zh-CN.md) for preview and publishing.
