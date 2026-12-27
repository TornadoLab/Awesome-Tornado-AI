# Curation and search protocol

**Edition 0.10.0 · 2026-12-27**. A broad source-linked research atlas, with explicit bibliographic and annotated stages. This is not a PRISMA review or an exhaustive bibliography.

## Task selection and release evidence

The [task list](../data/ai_tasks.json) groups selected works by the target evaluated. One entry can have several tasks. A stack of past radar scans can predict the present. Its duration alone gives no warning lead time. Record whether a forecast refers to a storm, a future time window, a grid cell or a regional outlook. Keep building type, damage severity, conditional intensity and tornado EF rating separate. The [task export](../papers/AI_TASKS.csv) has one row per catalog ID.

The [candidate ledger](../data/curation/2026-12-27-r6-screen.csv) records version and companion decisions separately from new publications. For a withdrawn arXiv deposit, document the notice in the ledger, record the unversioned identifier in `withdrawn_arxiv` and remove all active copies of that deposit. Keep published records and their own identifiers. A correction or a partial manuscript requires separate review.

Check the title page or journal credits when a metadata provider places affiliations among the author names. Preserve institutional credits for group-authored documents. A shared surname and initials alone cannot establish duplicate authorship.

For new PDF links, verify file type, page count and title or provenance. A supplementary file belongs in materials. For conference volumes, link to the PDF page where each contribution begins and record the checksum and page count of the whole volume. Keep programme-only records separate from open papers. For a data or weight deposit, record the provider and paper relationship. Document the scope of additional repositories or third-party software separately from the primary author release. [Search hits](../data/curation/2026-12-27-r6-github.csv) can indicate citations only.

## Sources and retrieval

Use original publisher/institutional records, author project pages and deposited Crossref metadata. The current edition combines targeted AMS, NOAA, NASA, UCAR, Nature/Science, PNAS, IEEE, Wiley, Springer, MDPI, PMLR, CVF, Chinese journal and arXiv searches with Crossref, OpenAlex and DataCite metadata. Evidence for the dated expansion, including caps and unsuccessful requests, is linked from the [collection log](COLLECTION_LOG.md). Public Awesome lists inform organization, not scientific truth.

Query families include early observations, vortex dynamics, radar signatures, detection/tracking, rating and wind inference, statistical forecasting, ML/deep learning, multimodal reasoning, numerical simulation and assimilation, field campaigns, remote-sensing damage, engineering, climatology, warning verification, social response and regional/non-supercell tornado families. Search both English and original-language terms such as 龙卷、识别、检测、分级、预测、数值模拟、水龙卷、灾损. A single English keyword search cannot establish international completeness.

Record the query, date window, provider, result cap, returned count, retrieval failure and per-candidate decision. Provider result totals are not counts of relevant studies. Capped queries and failed requests remain explicit limitations. Do not bypass rate limits; retain the failure or retry later with appropriate backoff.

### December 2026 screening procedure

Use the [dated query manifest](../data/curation/2026-12-26-search.json) to distinguish fully paginated queries from capped searches. Match normalized DOIs, then compare titles, authors, versions and dates. Check arXiv IDs against published works. A source may contribute one identifier to the [decision ledger](../data/curation/2026-12-26-screen.csv) even when another source provides the catalog metadata. The ledger counts candidate identifiers. The catalog counts accepted records.

Use domain, publication type, title and venue to screen out unrelated uses of the word “tornado”, including software, astronomical objects, brand names and industrial vortices. Hold uncertain items and ambiguous collisions for review. For theses, compare the university, title and DataCite registration. For journal pages without a DOI, preserve the direct publisher URL and original title. Retain historically useful early communications with their publication genre in mind.

The review uses automated filters and targeted source checks. Bibliographic topic assignments and geographic tags can be imperfect. The journal category includes short observations and correspondence when the provider classifies them as journal articles. A search that matches the provider's total may still miss papers because of indexing, language or query wording.

### Closing the deferred queue

For edition 0.4.0, select only `decision=deferred` from the original ledger. Keep the original identifiers, query tags and initial reasons in the [follow-up ledger](../data/curation/2026-12-26-r2-screen.csv). The [manifest](../data/curation/2026-12-26-r2-search.json) records the input file hash after normalizing line endings. Compare both identifier sets and require exactly one final decision per candidate.

| Decision | Meaning |
|---|---|
| `added` | An independent paper, conference contribution, chapter, thesis, report, or identifiable observation. Create a single catalog ID. |
| `version` | Another registration, edition, translation or prepublication of a catalog item. Keep the extra source on that item. |
| `companion` | Material such as a correction, companion document or research highlight. Point to the underlying work and retain both sources. |
| `excluded` | Record the reason in the ledger. Examples include nonmeteorological homonyms, reviews of books and standalone datasets. Related resources can still be useful in [RESOURCES](../RESOURCES.md). |

Screen with titles, publication details, original scripts and available source metadata. Use abstracts, issue tables, author pages and full-text excerpts for ambiguity or to support specific annotations. For generic historical titles such as *Tornadoes*, retain distinct accounts only when a source, date, byline, volume or page separates them. Set `title_disambiguation` on each matching record. Preserve a missing byline as an empty list with `authors_complete: false` only when the source is identifiable via DOI, PubMed, PMC, a documented CNKI ID with an index record, or a page-specific NOAA scan of a Monthly Weather Review note with matching year, volume, issue and printed page. Omit the author field from BibTeX in that case. Do not infer the author from a neighboring article.

For a broken DOI, keep its index key in the ledger and caveat, link a working journal or institutional record and leave an unregistered DOI out of the citation field. If the DOI is registered but the destination file has disappeared, use a metadata page with an explicit access caveat. The [manifest](../data/curation/2026-12-26-r2-search.json) records the exceptions.

### Recovering withheld and non-DOI records

Edition 0.5.0 checks the 75 withheld keys against the [original ledger](../data/curation/2026-12-26-screen.csv). It also checks the [list of 4,250 unique OpenAlex IDs](../data/curation/2026-12-26-openalex-no-doi.txt) recovered from the original search. A missing DOI at discovery describes the input. It does not prevent us linking a verified DOI later. The [decisions](../data/curation/2026-12-27-screen.csv) preserve the input identifier, title, search, evidence types, result and destination. A companion points to its associated work and remains outside the single-work count.

Check author lists, publication type and year against meeting pages, journal issues and repository files. A meeting abstract, poster or presentation belongs under `abstract`. Reserve `conference` for proceedings contributions. An edited volume uses `book` and an individually identified contribution uses `chapter`. A conference study and a later article may both remain when their records describe distinct scientific contributions. Alternate catalog records for the same paper share one destination.

Edition 0.6.0 rechecks every one of the 5,064 `screened_out` rows in the original file. The [second review](../data/curation/2026-12-27-r2-screen.csv) preserves each original key and rule, then records a new decision with its sources. The word “sign” in a clinical report, a tornado signature, an event dated in the title and a metaphor require different judgments. Neither a failed keyword match nor a broad publication type establishes irrelevance. Separately citable research letters and replies may enter the catalog. Correction notices are normally linked to the corrected work.

[Data, software and other releases](../papers/RESOURCES.md) have their own index. Match each release to a paper only when the evidence supports it. A NOAA report, an article describing a dataset and an archive containing that dataset can have three different identifiers. Treat a DOI registration as an identifier check. Check download conditions and version before using a file.

For a record lacking a working source page use its stable index link and set `index_only` when the fallback is OpenAlex. The [audit](../data/curation/2026-12-27-r2-search.json) records the search and the limits on link verification. The [PDF ledger](../data/curation/2026-12-27-r2-pdf-checks.csv) gives a document fingerprint, page count and origin for new file links. Keep conference slides and supplemental PDFs under `materials_url`. Use `related_code_url` for a relevant dependency or a separate implementation whose correspondence to the work is uncertain. Neither field contributes to the paper-code total.

### NOAA publications and storm case reports

In edition 0.7.0 we queried six [NOAA Institutional Repository](https://repository.library.noaa.gov/welcome) collections using the [export interface](https://github.com/NOAA-Central-Library-NCL/NOAA_IR/). The [manifest](../data/curation/2026-12-27-r3-search.json) lists the completed batches and the case-insensitive expression applied to their metadata. To keep large exports complete we split them by archive date from 2000 through 2026, including a one-day bulk export. Other collections fit in a single response. The date filter refers to archive activity. Older publications are eligible.

Count a NOAA identifier once across collections. Match journal articles using DOIs, titles, authors and source identities. Check similar titles for separate reports or editions. The [screen](../data/curation/2026-12-27-r3-screen.csv) records the NOAA identifier, the decision and the retained work where applicable. Inspect relevant passages when the metadata alone do not establish the role of tornadoes. Distinguish observed tornadoes and comparisons of warnings with reports from broader work on storm rotation, sensors and environments. Exclude matches confined to reference lists, unrelated applications and general hazard lists without supporting analysis.

Keep the landing page in the source list even when the primary link is a journal DOI. Link a public file after checking its structure and correspondence to that item. Keep known manuscript labels. Export institutional bylines as literal names to protect organizations containing “and” in BibTeX.

### Chinese publications and cited references

Edition 0.8.0 combines 61 source articles, 13 issues of [Advances in Meteorological Science and Technology](https://cmalibrary.cn/amst/), linked publisher pages and Chinese bibliographic indexes. An additional search matched the 2024 national inventory in [Meteorological Monthly](https://doi.org/10.7519/j.issn.1000-0526.2026.050701) to its issue and the DOI registry. The [manifest](../data/curation/2026-12-27-r4-search.json) lists the starting articles, issue URLs, DOI checks and search queries. The [ledger](../data/curation/2026-12-27-r4-screen.csv) counts 226 selected candidates, including versions and previously indexed articles. Search results unrelated to the subject and navigation links are outside that count.

The offline validator checks title aliases and CNKI identifiers across records. It flags shared journal pages for review. Compare original and translated titles with bylines in Chinese and romanized form. Check shared publication year, volume, issue and page numbers even when one index gives only the last page. Confirm the identity of the study before merging. Similar names and descriptions of the same storm can also identify different studies. Preserve title variants and earlier catalog identifiers. Use the DOI, year and pagination for a single edition in the exported citation. Keep identifiers of translated editions in the evidence links.

Use `index_only` when the best available entry is an index record. When an original title is known only from a published reference list, set `reference_only`. Link to the citation in the referring article and mark it as secondary in the site, CSV and BibTeX. Section anchors and text fragments depend on the browser and source page. If the jump fails, search the page for the title or author. A secondary reference cannot have a method annotation or a claimed primary identifier, document or software release.

### Monthly Weather Review and the original queue

Edition 0.9.0 compares DOI identifiers and searches titles in the journal records returned by Crossref for 1873–2026. The [report](../data/curation/2026-12-27-r5-search.json) records interval counts and the search expression. Additional checks use selected pages from the NOAA author and subject index and the original scans. The candidate ledger is the union of previously unmatched title hits, selected page overlaps and individually headed notes. It does not describe a full-text review of all journal content.

Retain the printed section title and registration when a section includes several accounts. Name the relevant account and page in the reading note. If an adjacent article has a DOI but the note is separate, use the heading and a permanent scan location including `#page=` instead. Never infer a tornado touchdown from a funnel description. Print page ranges exclude unrelated tables when the scan clearly shows the end of the contribution. A partial file is a materials link with a continuation source when available.

The [1,742-row export](../papers/REVIEW_1742.csv) joins the immutable 0.4.0 ledger to the current catalog by identifier. Original columns preserve the candidate. Columns beginning with `matched_` describe the linked publication. Do not count them again on companion rows. Exclusions have no matched publication. The [GitHub checks](../data/curation/2026-12-27-r5-github.csv) cover the other rows. Searches use the full DOI, or the source title if a DOI is unavailable, with up to 30 file results per query. A repository name in the results is a lead. Verify attribution against the paper, publication list, repository contents or release notes before attaching code. A no-hit result leaves availability unresolved.

## Identity, time and relevance

One final paper and its preprint normally share a record. Compare DOI, normalized title, authors, venue and version history; exact DOI/title checks alone do not catch every duplicate. Use a journal issue year when established and already within the snapshot, otherwise an established available-online year with an explicit caveat. Keep first-preprint year separately. DOI suffixes and upload dates do not by themselves determine publication year. Retain correction/retraction sources when found; their absence is not proof that none exists.

Include direct tornado understanding, identification, detection, rating, prediction, impacts and response as `scope: direct`. Related severe-storm/operational methods and physical analogues are `context`; general weather AI that could transfer is `transfer`. These are relevance labels, not rankings. Engineering/health papers may legitimately study tornado consequences without being meteorological models.

Exclude software frameworks, cryptocurrency mixers, unrelated vortex/optimization names, solar/optical tornadoes and metaphorical uses. Hold incomplete or ambiguous identities for review. Never inflate the accepted count using unresolved search hits. Do not mirror copyrighted abstracts, figures or full papers.

## Entry detail and evidence are different fields

| Field | Meaning |
|---|---|
| `record_type: bibliographic` | Title, available authorship, venue, identifier and relevance screened. Detailed extraction is pending. Explicit pending fields are required. |
| `record_type: annotated` | Original task/method/input/target notes supplied from source material. This does not imply a full-text audit. |
| `verification.level: metadata` | Bibliographic identity and, where annotated, abstract/source-level description checked. No full-text or experimental audit claimed. |
| `verification.level: full_text` | Full paper read; methods/splits/limitations recorded with page/section evidence. Still not reproduction. |
| `verification.level: reproduced` | Additionally requires a public reproduction artifact with data version, split manifest, commit and environment. |

All records in this edition remain at `metadata`, with `reproduced: false`. An official GitHub repository does not raise the evidence level. Author lists follow the cited source; set `authors_complete: false` for unresolved identities or partial lists. Even a complete deposited list may require correction before manuscript submission.

## Paper and code links

Every accepted record needs an HTTPS publication, institutional or bibliographic source URL and provenance. Retain a DOI/arXiv link where verified. For `code_url`, require the authors, publisher, project page or responsible institution to establish the paper/repository relationship. Note an inference-only release, partial code or restricted dataset. Code Ocean and other author-linked archives are valid code destinations but should not be called GitHub repositories. Third-party implementations can be listed as such in resources; do not silently treat them as authors' code.

Count GitHub links by catalog record, then group by case-insensitive owner and repository name for the unique count. For a shared repository, link the paper-specific directory where possible. Keep a separate `materials_url` for data, documents or non-executable supporting material. Put upstream dependencies and related implementations in the sources or resources. Give repository and archive searches, the evidence URL, availability caveats and release scope in the manifest.

Reserve `open_pdf_url` for public direct PDF links to a matching publication or preprint. Confirm the PDF signature and match by source identifier and title or the author or institution's document listing. Inspect ambiguous files for a cover, summary, abstract, or appendix. Such files can serve as supporting sources. The public PDF filter should return the paper itself. Use `pdf_version` for known differences between the public document and the primary citation. An arXiv copy, accepted manuscript or conference version may differ from the journal article. A link is not a grant to redistribute the text.

Missing `code_url` means **not verified in this snapshot**. It does not mean unavailable. URL syntax checks are not live availability tests; HTTP 403/429 can be access restrictions. A reachable URL is not evidence that the reported scientific result is correct.

## Updating

1. Resolve the paper's identity and version against existing DOI/arXiv/title/author records.
2. Screen relevance and bibliographic metadata. Use `bibliographic` if deeper reading is unfinished.
3. For `annotated`, inspect the abstract/full text and describe actual method, input, target and horizon in original words; keep unknown values explicit.
4. Add scope, primary links, verified code provenance, limitations and checked date. Keep maximum-case lead time distinct from typical operational performance.
5. Validate, regenerate and review the catalog, exports and site before committing.

The optional arXiv scout generates a review queue. It recognizes both numeric and historical subject-prefixed identifiers and compares them with the catalog and its source links. It tags a reused title as `possible_title_match` so a reviewer can compare authors and dates. The `review_hints` field distinguishes title and abstract matches, possible homonyms and version checks. It does not decide admission. Keep the search logs and decisions for subsequent review.
