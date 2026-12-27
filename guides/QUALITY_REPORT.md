# Delivery checks · 2026-12-27

The current [source data](../data/papers.json) generate the website, reference lists, indexes and both READMEs. The [search log](COLLECTION_LOG.md) explains which sources were covered. Commit-specific CI and Pages results are available in [GitHub Actions](https://github.com/TornadoLab/Awesome-Tornado-AI/actions).

## Edition 0.10.0

| Check | Observed result |
|---|---|
| Coverage | 9,580 records. 8,638 direct, 925 context and 17 transfer. 556 reading notes and 9,024 bibliographic records. |
| Selection | [1,048 decisions](../data/curation/2026-12-27-r6-screen.csv) yielded 754 additions, 17 versions, 61 related records, 169 exclusions and 47 deferred candidates. The 754 comprise 243 journal entries, 131 conference papers, 59 theses, 231 abstracts or presentations, 79 reports, 6 preprints, 4 chapters and one book. |
| Access | [964 document links](../data/curation/2026-12-27-r6-pdf-checks.csv) cover 783 open PDFs and 181 supporting document links. They refer to 935 distinct file hashes because a volume may contain multiple abstracts. One withdrawn preprint was removed. Totals are 3,407 open PDFs, 304 supporting materials, 6,160 DOI fields and 149 arXiv IDs. |
| Software | 140 primary paper-code links, including 123 links across 112 public GitHub projects. [Repository checks](../data/curation/2026-12-27-r6-search.json) include 10 nonempty subdirectories and one archived project. 132 related software links and 11 additional release links are separate. |
| Task filters | [211 unique records](../papers/AI_TASKS.csv) across eight overlapping groups. 107 link to a PDF and 35 have primary GitHub code. The browser checks cover combined filters, shared links, downloaded rows and citations, release details, mobile layout, motion and offline use. They do not execute the linked software. |
| Byline review | Nine records contained affiliations among personal names. Compared the bylines with the documents and publisher records. [NOAA’s bibliography](https://www.aoml.noaa.gov/general/lib/Disaster%20Series/Natural%20Disaster%20Series%20Bibliographies.pdf#page=41) also identifies the author of the 1923 Austin report. |
| Collection navigation | [Browser checks](../tools/browser_smoke.py) compare every rendered record ID with the source catalog. They cover all 799 default pages, 50 pages per sort order at 192 records per page, full CSV downloads from the last page, all 15 categories, empty reading lists and the unfiltered collection link. |

## Edition 0.9.0

| Check | Observed result |
|---|---|
| Coverage | 8,826 entries. 8,090 direct, 725 context, 11 transfer. The 5,581 journal contributions include notes and charts. The catalog also includes 1,110 meeting abstracts or presentations. |
| Review | [245 candidates](../data/curation/2026-12-27-r5-screen.csv) yielded 193 new entries, five alternate versions and 47 exclusions. The DOI Handle service returned targets for all 241 candidate DOIs. Four separately headed notes have scan links and no independent DOI. |
| Reading | 498 annotated, 8,328 bibliographic. This round adds 77 new notes and annotates four earlier entries. The archive review also recovered 25 printed credits. Across the collection 226 bylines remain unidentified. |
| Access | 5,814 DOI fields, 139 arXiv IDs, 2,625 public PDF links and 105 materials links. [469 document checks](../data/curation/2026-12-27-r5-pdf-checks.csv) cover 468 additional public PDFs and one two-part article whose first scan is filed under materials. [The archive ledger](../data/curation/2026-12-27-r5-archive.csv) includes the continuation URL and checksum. |
| Software | 118 author or institutional code links. 103 link to 95 distinct public GitHub repositories. The [access check](../data/curation/2026-12-27-r5-search.json) records 8 nonempty subdirectories and one archived repository. The 123 related software links are counted separately. |
| Original queue | [1,742 decisions with current links](../papers/REVIEW_1742.csv). The [file search ledger](../data/curation/2026-12-27-r5-github.csv) covers all 1,118 linked decisions. Files returned by a keyword search can be citations alone. |
| Navigation | Two new routes cover historical evidence and twelve papers with GitHub implementations. The related software filter persists across refreshes. Published links may change. A working link does not establish reproducibility. |

## Edition 0.8.0

| Check | Observed result |
|---|---|
| Coverage | 8,633 records. 7,982 direct, 640 context and 11 transferable. 5,625 DOI fields and 139 arXiv IDs can overlap. |
| Screening | The [Chinese-language review](../data/curation/2026-12-27-r4-screen.csv) links 226 targeted records to 157 additions and 69 version or metadata matches. The additions cover 152 periodical contributions, four theses and one book. The original 1,742 deferred decisions remain in their [separate ledger](../data/curation/2026-12-26-r2-screen.csv). |
| Reading | 417 annotated and 8,216 bibliographic records. This release adds 36 bilingual reading notes, including one for a previously indexed paper. No claim of reproduction. |
| Access | Among the 157 additions, 88 have a publication or document link, 62 link to a bibliographic index and seven link to a published reference list. Two additions have partial bylines. The entire catalog has 224 records without a byline, 161 index links and seven secondary citations. |
| PDF | [64 document checks](../data/curation/2026-12-27-r4-pdf-checks.csv) cover 36 new records and 28 older works. Each entry has a source, page count and SHA-256 digest. There are now 2,157 open PDF links. |
| Code | The [search manifest](../data/curation/2026-12-27-r4-search.json) records 26 GitHub searches and 204 distinct returned projects. Two enter the resource directory with public file listings and commit identifiers. The [code index](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/45b53b1703a31b5fc3e699b36b7778495801f7c0/papers/CODE_INDEX.md) remains at 115 works, of which 100 link to 93 distinct GitHub repositories. |
| Resources | 130 resources, 74 linked to papers. The collection also distinguishes 104 materials links from 39 links to related software. |

## Edition 0.7.0

| Check | Observed result |
|---|---|
| Coverage | 8,476 records in 15 categories. 7,847 direct, 618 context and 11 transferable. 5,547 DOI fields and 139 arXiv IDs can overlap. |
| Review | The [ledger](../data/curation/2026-12-27-r3-screen.csv) accounts for 950 NOAA identifiers across six collections. It adds 455 works and links 370 versions and one companion. 124 entries were excluded. |
| Metadata | 381 annotated and 8,095 bibliographic records. All 455 additions have a byline, including 51 institutional bylines. 452 have abstract metadata. The full collection retains 225 records without a confirmed byline and 95 index-only links. |
| Full text | [460 PDF checks](../data/curation/2026-12-27-r3-pdf-checks.csv) cover 453 additions and seven earlier records. The two remaining additions have DOI links and scheduled NOAA releases in January 2027. 2,093 open PDF links overall. |
| Code | [115 records with code](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/87d559d787122ea8ad54533a1037f16adccdf794/papers/CODE_INDEX.md), including 100 pointing to 93 distinct GitHub repositories. Supporting material on 104 records and related software on 39 are counted separately. |
| Resources | 128 separate entries, 74 linked to publications. The validation checks publication IDs, URL structure and available DOI evidence. |
| Limitations | Archive dates may differ from publication dates. Scans can impede text extraction. Code attribution does not guarantee complete training data or reproduction. |

## Edition 0.6.0

| Check | Observed result |
|---|---|
| Coverage | 8,021 distinct primary URLs in 15 categories. 7,604 direct studies, 406 context entries and 11 transferable methods. 5,225 DOI fields and 139 arXiv IDs can overlap. |
| Decisions | The [second review](../data/curation/2026-12-27-r2-screen.csv) matches the 5,064 original `screened_out` keys exactly. 475 additions, 152 versions, 79 companions and 4,358 exclusions. |
| Evidence | 337 annotated and 7,684 bibliographic records. 314 additions had abstract metadata. Byline unavailable for 225 records and primary links limited to index entries for 95. |
| Formats | The 1,110 meeting abstracts or presentations include 82 in this edition. The remaining 393 additions include 231 journal contributions. |
| Documents | 1,633 distinct open PDF URLs. [File checks](../data/curation/2026-12-27-r2-pdf-checks.csv) cover 136 additions, 253 older records and nine supporting PDFs. The 1970 Ward memorandum is labeled as a report under the 1972 journal citation. |
| Code | 100 paper-code matches, including 86 links to 80 distinct GitHub repositories. The [manifest](../data/curation/2026-12-27-r2-search.json) records evidence separately for 103 supporting materials and 11 related tools. |
| Resources | 95 resources outside the publication count. 41 reference a paper. 81 source DOIs were checked against the DOI Handle service. A DOI registration alone does not establish file access. |
| Tests | The build checked 30 generated files. Windows ran 53 unit tests with one platform skip. Browser tests include offline navigation, resource filters, cross-links, CSV and BibTeX, narrow layouts, and tornado motion. |

## Archived checks · 0.5.0 · 2026-12-27

| Check | Observed result |
|---|---|
| Coverage | 7,546 entries across 15 categories. 7,210 direct, 325 context and 11 transferable. 4,769 DOI fields and 70 arXiv IDs can overlap. |
| Queue | The [screening ledger](../data/curation/2026-12-27-screen.csv) accounts for all 75 withheld and 4,250 non-DOI inputs exactly once. 2,754 additions, 155 alternate versions, 126 companions and 1,290 exclusions. No retirements. |
| Evidence | 308 annotated and 7,238 bibliographic records. 216 bylines could not be established, including 23 among the additions. 95 primary URLs point to OpenAlex as an explicit fallback. |
| Formats | 1,028 meeting abstracts or presentations are labeled separately. The website can exclude these and filter additions by edition. |
| Files | 1,244 open document links. The [file checks](../data/curation/2026-12-27-pdf-checks.csv) cover the 533 newly linked manuscripts and 84 supporting PDFs. Other links may be access-controlled or move over time. |
| Software | 88 paper-code matches, including 77 links to 71 distinct GitHub projects. 94 materials links and four related software links are counted separately. The [manifest](../data/curation/2026-12-27-search.json) describes release scope and missing files. |
| Tests | Windows ran 48 unit tests with one symlink test skipped. Browser checks covered edition filters, exact identifiers, paper and code links, PDF duplication, meeting records, export, offline access, motion and 320 px through desktop layouts. |

The tests compare each previous ledger with the links valid at the time of that release. A later DOI correction or additional PDF therefore leaves the older evidence intact.

## Archived checks · 0.4.0 · 2026-12-26

| Check | Observed result |
|---|---|
| Source coverage | 4,792 distinct primary URLs and 15 populated categories. 4,746 DOI fields and 70 arXiv IDs overlap. 4,637 direct, 144 context and 11 transferable records. |
| Reconciliation | Tests compare the line-ending-normalized SHA-256 digest of the old ledger, the exact deferred key set and every action in the [follow-up ledger](../data/curation/2026-12-26-r2-screen.csv). 1,021 additions, 63 versions, 34 companion records, 624 exclusions. Two retirements are separate. |
| Metadata | 292 annotated entries and 4,500 bibliographic entries. Missing bylines stay explicit. Records with the same title require distinguishing metadata. 91 category changes are listed in the [manifest](../data/curation/2026-12-26-r2-search.json). |
| Access | 711 open PDF links, including 230 for additions. Three unresolved DOI strings are retained for search. Two NIST entries link to metadata because the original files were unavailable. |
| Software | The [code index](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/b4d33b02aea4b20bb7238bee6d56fc4d78163983/papers/CODE_INDEX.md) lists 84 matches. 73 are GitHub links to 68 distinct repositories. A further ten links are listed as supporting materials. The release manifest records the author-linked GitLab project whose source tree could not be inspected. |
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
