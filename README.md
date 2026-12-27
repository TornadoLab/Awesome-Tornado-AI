<p align="center"><img src="assets/banner.svg" alt="Awesome Tornado AI — From the first echo to the next frontier." width="100%"></p>

<h1 align="center">🌪 Awesome Tornado AI</h1>
<p align="center"><strong>A living research atlas for understanding, detecting, rating and anticipating tornadoes.</strong><br>Physics → Radar → Statistics → Deep Learning → Multimodal Reasoning</p>
<p align="center"><a href="https://tornadolab.github.io/Awesome-Tornado-AI/">Live website</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="papers/README.md">Paper atlas</a> · <a href="guides/READING_ROUTES.md">Reading routes</a> · <a href="RESOURCES.md">Data & tools</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

> **9580 source-linked records · 15 directions · 1786–2026 · checked 2026-12-27**
>
> **556 annotated entries · 9024 bibliography-only entries · 140 entries with code links.** 8638 tornado-specific records, 925 severe-storm/operational-context records and 17 transferable weather-AI records. Retrieval is broad but not exhaustive. Metadata checking does not mean full-text review or independent experimental reproduction.

## Enter the observatory

**Browse the scholarship:** [Full catalog](papers/ALL_PAPERS.md) · [Paper + GitHub/code index](papers/CODE_INDEX.md) · [BibTeX](papers/references.bib) · [CSV](papers/catalog.csv).

**Explore the interactive atlas:** [open the website](https://tornadolab.github.io/Awesome-Tornado-AI/), open `docs/index.html` locally, or serve it with the command below. It includes search in English and Chinese, year/task-family/scope/publication/annotation filters, direct paper and code links, random paper discovery, 6 reading routes, a local reading list and filtered CSV and BibTeX export. It has no frontend dependencies, analytics, external fonts or live data calls.

```bash
python -m http.server 8000 --directory docs
# Open http://localhost:8000
```

The site is published on **GitHub Pages**, with HTTPS enforced, from the `main` branch's `docs/` directory. See [setup and publishing](SETUP.zh-CN.md). The decorative vortex is original vector artwork, not a measured radar field.

The vortex rotates, sways and carries drifting particles. The site has a pause/play control and pauses artwork when offscreen. Reduced-motion visitors start with paused artwork and can choose **Play tornado**. The SVG banner also contains animation; hosts that suppress SVG motion show its static fallback.

[China’s 2018–2025 annual tornado studies](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=china-annual) follow the event year. Compare storm counts and rating coverage before comparing intensity distributions.

**Edition 0.10.0** · [1048 candidates](data/curation/2026-12-27-r6-screen.csv) yielded [754 additions](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.10.0), 17 versions, 61 companion records, 169 exclusions and 47 records awaiting stronger sources. We linked [781 open PDFs](data/curation/2026-12-27-r6-pdf-checks.csv), including 448 for earlier entries, and [22 author code releases](papers/NEW_CODE_LINKS.csv).

**Read by task** · [Visual recognition](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=recognition) · [Radar detection](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=detection) · [Intensity and rating](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=intensity) · [Tornado forecasting](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=forecast) · [Environments](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=environment) · [Damage assessment](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=damage) · [Traditional methods](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=reference)

[211 selected readings](papers/AI_TASKS.md) · [Download unique entries](papers/AI_TASKS.csv) · [2026 selection](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=all&year=2026) · [PDF and GitHub together](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=all&github=1&pdf=1) · [Supporting materials](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?materials=1). [Related weather AI](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=transfer) covers reflectivity, lightning and combined hazards separately.

[Queries](data/curation/2026-12-27-r6-queries.csv) · [GitHub file searches](data/curation/2026-12-27-r6-github.csv) · [Evidence](data/curation/2026-12-27-r6-search.json) · [400 earlier scan checks](data/curation/2026-12-27-r5-archive.csv) · [From eyewitness to radar](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=archive)

The [table of 1,742 decisions with current links](papers/REVIEW_1742.csv) preserves each original reason. The review yielded 1,021 additions, 63 versions, 34 companions and 624 exclusions. Columns beginning with `matched_` describe the linked publication. [Browse those additions](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.4.0) · [GitHub search checks](data/curation/2026-12-27-r5-github.csv) · [Original cohort with GitHub code](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.4.0&github=1) · [Open PDFs in that group](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.4.0&pdf=1) · [12 papers with GitHub code](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=code) · [Related software](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?related=1)

[New entries](papers/NEW_PAPERS.csv) · [226 Chinese references and matches](data/curation/2026-12-27-r4-screen.csv) · [950 NOAA records](data/curation/2026-12-27-r3-screen.csv) · [4,325 withheld and non-DOI checks](data/curation/2026-12-27-screen.csv) · [5,064 second reviews](data/curation/2026-12-27-r2-screen.csv) · [Search log](guides/COLLECTION_LOG.md)

[Search 156 datasets, software releases and supporting files](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) · [Browse by use](papers/RESOURCES.md) · [Resource CSV](papers/RESOURCES.csv). These releases have a separate index and do not increase the publication count.

**What you can open** · [3405 open PDFs](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?pdf=1) include preprints. Among [140 records with author-linked code](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?code=1), [123 link to GitHub](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?github=1) across 112 distinct repositories. [Search software and data](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) · [304 supporting materials and 132 related software links](papers/CODE_INDEX.md)

The collection includes [1338 meeting abstracts or presentations](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?status=abstract). You can [exclude them](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?status=nonabstract). [161 entries point to a bibliographic index](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=index). For [7 entries](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=reference) only a citation has been located. The **Citing article** button opens its source. [Exclude both groups](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=source).

**Reading path** · Trace the shift from [real-time Doppler display warnings](papers/radar.md#ref-63d40075c7bd) to [neuro-fuzzy detection](papers/ml.md#ref-8bde6cc15414) and [random forests for WSR-88D](papers/ml.md#ref-c49f7dc93f22). Compare [path-based intensity classification](papers/ml.md#ref-29471c0875ed) with [satellite damage mapping](papers/impacts.md#ref-53311bd78af2) and [street-view recovery tracking](papers/dl.md#ref-32227e0d95b2).

**Related reading** · Compare [NOAA's TDA parameter study](papers/radar.md#mccrone2026tda) with [random forests for China's radar network](papers/ml.md#zeng2023tdarf). Explore [MRMS and EF rating groups](papers/rating.md#cui2026mrms) and [Tornado4D laboratory vortex reconstruction](papers/sensing.md#zhu2026tornado4d). A [case study of Pangu, FengWu and FuXi](papers/evaluation.md#luo2026env) evaluates 24–168 h forecasts of environmental parameters. Those horizons should not be interpreted as warning lead times for individual tornadoes.

Try [early observations](papers/foundations.md#perkins1786), [NOAA’s revised detection tests](papers/radar.md#mccrone2026tda), [probabilistic guidance](papers/ml.md#hottinger2026storm), [EF classification](papers/rating.md#cui2026mrms) and [3D + time reconstruction](papers/sensing.md#zhu2026tornado4d). The website also searches DOI strings, arXiv identifiers and GitHub paths.

## Explore the research questions

| # | Research direction | Records |
|---|---|---:|
| 01 | [Foundations & dynamics](papers/foundations.md) | 2885 |
| 02 | [Climatology & environments](papers/climatology.md) | 1292 |
| 03 | [Radar signatures & tracking](papers/radar.md) | 914 |
| 04 | [Intensity & damage-based rating](papers/rating.md) | 204 |
| 05 | [Statistical & classical ML](papers/ml.md) | 133 |
| 06 | [Deep tornado detection & prediction](papers/dl.md) | 45 |
| 07 | [Probabilistic guidance & operations](papers/forecast.md) | 724 |
| 08 | [Datasets & benchmarks](papers/data.md) | 80 |
| 09 | [Multimodal reasoning & agents](papers/agents.md) | 13 |
| 10 | [Damage recognition & impacts](papers/impacts.md) | 497 |
| 11 | [Novel sensing & observation](papers/sensing.md) | 522 |
| 12 | [Evaluation, uncertainty & reviews](papers/evaluation.md) | 314 |
| 13 | [Transferable weather AI](papers/transfer.md) | 12 |
| 14 | [Wind engineering & structural resilience](papers/engineering.md) | 979 |
| 15 | [Warnings, health & social response](papers/social.md) | 966 |

The scope deliberately includes non-AI foundations. A stronger network does not remove the need to understand a tornado vortex signature, debris signature, damage label, sampling limitation or causal forecast horizon.

## Signals worth following

| Starting point | Why it belongs here | Keep this distinction |
|---|---|---|
| [Stout & Huff, 1953](papers/radar.md#stout1953) → [Donaldson, 1970](papers/radar.md#donaldson1970) | Hook echoes and Doppler vortex recognition before modern detection algorithms | A radar signature and a confirmed tornado are different observations. |
| [Ward, 1972](papers/foundations.md#ward1972) → [Lemon & Doswell, 1979](papers/foundations.md#lemon1979) → [Lee & Wilhelmson, 1997](papers/foundations.md#lee1997b) | Laboratory vortices, supercell structure and nonsupercell tornadogenesis | Mechanisms depend on the modeled and observed storm family. |
| [Fujita, 1971](papers/rating.md#fujita1971) → [Edwards et al., 2013](papers/rating.md#edwards2013) | The damage/intensity-rating lineage | Damage-based rating is not a direct radar measurement. |
| [Brown et al., 1978](papers/radar.md#brown1978) → [NSSL TDA, 1998](papers/radar.md#mitchell1998) | Radar signatures and operational detection algorithms | A circulation signature is evidence, not an infallible tornado label. |
| [Marzban & Stumpf, 1996](papers/ml.md#marzban1996) | Neural tornado prediction predates the current deep-learning era | A title alone does not establish a forecast lead time. |
| [Lagerquist et al., 2020](papers/dl.md#lagerquist2020) | 3D multiscale inputs and next-hour tornado prediction | Specify the issue time, event definition and available inputs. |
| [TPA, 2023](papers/ml.md#sandmael2023) → [forecaster evaluation](papers/evaluation.md#sandmael2023hwt) | Probabilities and human-facing evaluation | Retrospective skill and operational usefulness are different questions. |
| [TorNet, 2025; preprint 2024](papers/data.md#tornet2025) | A full-resolution polarimetric radar benchmark | TorNet is an MIT Lincoln Laboratory dataset; not a TornadoLab product. |
| [TorDet, 2026 journal volume](papers/dl.md#tordet2025) → [TDA-DARKNet, 2026](papers/dl.md#darknet2026) → [cross-domain evaluation, 2026](papers/evaluation.md#jiang2026) | Recent radar-specific deep learning and geographic generalization | A released inference interface is not necessarily a complete training pipeline. |
| [AgentCaster, 2025](papers/agents.md#agentcaster2025) | Reasoning-guided tornado forecasting with meteorological context | Its regional 12–36 h guidance task differs from radar-event detection. |
| [Erickson et al., 2026](papers/forecast.md#erickson2026) | Explainable probabilistic radar-reflectivity nowcasting | Predicting reflectivity in tornadic storms is not predicting tornado onset. |
| [ASTRA](papers/impacts.md#umeike2026), [TORAL (formerly TornadoNet)](papers/impacts.md#tornadonet2026) and [multi-stage vision-language assessment](papers/agents.md#shakya2026) | Recent post-tornado damage recognition and interpretation | Building damage states are separate from tornado occurrence and EF intensity. |

All entries link back to source records. [Wurman et al. (2021)](papers/rating.md#wurman2021) also carries its **2025 correction** in the provenance notes.

## A research compass

```text
Observe the atmosphere    Identify evidence          Ask the right question
──────────────────────    ─────────────────────      ────────────────────────────
Radar / sounding / NWP  →  Rotation, debris, storm  →  Is a tornado present now?
Satellite / lightning     structure, environment     Will one form after issue time?
Ground & damage imagery   Image or damage evidence   What intensity or damage class?
                                                     Can a model explain its evidence?
                                                     Does guidance help a forecaster?
```

Read [task definitions and evaluation](guides/TASKS.md) before comparing results. Six radar variables are not automatically six sensor modalities. EF labels are not free real-time features. A regional weather foundation model is not a demonstrated tornado detector unless tornado-specific evaluation is actually reported.

## Build and maintain

The canonical source is `data/papers.json`. Do not separately hand-edit generated paper pages, counts, CSV, BibTeX or the browser catalog.

```bash
python tools/validate.py
python tools/build.py
python tools/build.py --check
python -m unittest discover -s tests -v
node --check docs/app.js
```

New papers enter through a [source-checked contribution](CONTRIBUTING.md). The optional [arXiv scout](tools/discover_arxiv.py) only produces a human-review queue; it never silently promotes unreviewed results into the atlas. A manually triggered workflow is included. No recurring discovery is enabled by default.

```text
data/          Canonical paper records, categories, reading routes, configuration
papers/        Generated subject pages, full catalog, BibTeX and CSV
docs/          Static, accessible research explorer
assets/        Original radar/vortex identity and design notes
guides/        Task definitions, reading routes, search protocol and coverage gaps
tools/         Validate, build, discover, check links and safely install
tests/         Offline integrity, generation, discovery and installation tests
.github/       Contribution forms, CI and opt-in discovery workflow
```

## Coverage and provenance

The atlas spans early observations, vortex physics, traditional radar algorithms, intensity scales, statistical prediction, numerical simulation, machine learning, multimodal methods, wind engineering and social response. Coverage remains uneven across languages, regions and publication types; capped retrieval and bibliography-only indexing leave explicit work to do. See the [coverage backlog](guides/RESEARCH_GAPS.md) and [search protocol](guides/SEARCH_PROTOCOL.md).

Author lists follow the cited publisher or institutional metadata; unresolved authorship is flagged. Seventeen previously partial lists were completed during the first expansion. Verify publisher citation styles and later corrections before manuscript submission. Missing code links mean **not verified here**, not that no code exists. A journal label describes the publication venue, not a quality score. No paywalled PDFs are mirrored.

## Design references & acknowledgments

The structure draws inspiration from [Awesome WeatherAI](https://github.com/HeQinWill/awesome-WeatherAI), [Awesome AI4Earth](https://github.com/taohan10200/Awesome_AI4Earth), the searchable paper-database approach of [Awesome 3D Gaussian Splatting](https://github.com/MrNeRF/awesome-3D-gaussian-splatting), and the curation culture of [Awesome](https://github.com/sindresorhus/awesome). The interface, scripts, annotations and illustrations in this starter are original; third-party branding and figures are not reused.

Credit the original papers and dataset/tool authors. Use [CITATION.cff](CITATION.cff) to cite this **collection**, not in place of the research it indexes. [License scopes](LICENSE): MIT for code/site/artwork; CC BY 4.0 for original prose annotations. Third-party papers, datasets and trademarks retain their respective rights.

**This repository is for research discovery. It is not an operational warning service.**
