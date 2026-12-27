# Coverage and remaining work / 覆盖与待办

The 2026-12-27 collection spans 15 directions, including early observations, physics, traditional radar detection, rating, forecasting, ML, multimodal methods, engineering and social consequences. A large entry count does not establish exhaustive or balanced coverage. The following gaps concern this collection, not an absence of research in these fields.

| Priority | Remaining work | Completion evidence |
|---|---|---|
| P0 | Read and annotate bibliography-only entries | Source-backed method/input/target/limitations notes; upgrade `record_type` only when completed. |
| P0 | Expand beyond capped retrieval | Extend capped secondary searches. The [non-DOI and withheld pass](../data/curation/2026-12-27-screen.csv) covers the original files, subject to those query limits. |
| P0 | Chinese-language and other national literature | Resolve the [seven secondary citations](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=reference) against archives and degree catalogs. Extend the [Chinese citation pass](../data/curation/2026-12-27-r4-screen.csv) to additional journals and compare translated titles and pagination. |
| P0 | Books, theses, conference proceedings and reports | Extend the [six-collection NOAA search](../data/curation/2026-12-27-r3-search.json) to other archives. Check scans, editions and journal versions. |
| P0 | Check exclusions for missing literature | Review newly retrieved records and check ambiguous translations or apparent homonyms against primary sources. The [5,064 earlier exclusions](../data/curation/2026-12-27-r2-screen.csv), the [1,742 deferred records](../data/curation/2026-12-26-r2-screen.csv) and the [75 withheld plus 4,250 OpenAlex records](../data/curation/2026-12-27-screen.csv) have separate ledgers. |
| P0 | Check missing bylines and unavailable destinations | Check scans and issue tables for unresolved bylines. Replace OpenAlex fallback pages with durable primary links as they become available. Recheck the DOI and NIST exceptions in the [manifest](../data/curation/2026-12-26-r2-search.json). |
| P0 | Continue code discovery | Check each relevant paper's code/data statement and authors' project pages; distinguish complete training releases, inference tools and third-party implementations. |
| P1 | Audit early authorship and duplicate versions | Resolve the 1884 Science author initial and similarly titled historical items; inspect the related 2014/2015 fire-vortex presentations. |
| P1 | Balance storm families and countries | Track supercell, QLCS, landspout, waterspout and tropical-cyclone cases by region; do not infer generalization from category membership. |
| P1 | Extract engineering and rating conventions | Distinguish EF/F/other scales, measured wind, damage indicators, structural vulnerability and uncertainty. |
| P1 | Harmonize forecasting/evaluation descriptions | Record issue time, observation availability, event radius, lead-time distribution, validation unit, split and calibration. |
| P1 | Check correction/retraction and live-link status | Recheck authoritative sources; retain rate/access failures distinctly from missing records. |
| P2 | Grounded multimodal reasoning | Extract localization, hallucination, abstention, expert truth and leakage controls; captions are not physical evidence by themselves. |
| P2 | Adaptive sensing and reinforcement learning | Find actual observation-policy work with state/action/cost and closed-loop evaluation; do not substitute generic LLM reinforcement fine-tuning. |
| P2 | Scientific reproduction | Add reproducible data/version/split/code/environment artifacts before changing evidence level. No current entry claims this. |

## What fuller coverage requires

The [collection log](COLLECTION_LOG.md) reports what was actually searched and screened. Continued expansion should preserve a shared identity/provenance schema, add topic maintainers, and publish source/date/version coverage at each milestone. DOI/title checks should be followed by author/version review for suspicious near-duplicates.

Structured facets for storm type, geography, sensor, exact horizon and dataset license become useful once enough records have been read to populate them honestly. Current descriptions are not a harmonized benchmark. A performance leaderboard would require matched datasets, event definitions, splits, metrics and operational latency; no such equivalence is claimed here.
