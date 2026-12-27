# Data, code and research infrastructure

These are source-linked starting points, not mirrored datasets or guarantees of unrestricted access. Read each upstream license, version, provenance and data-use policy. Inclusion does not imply independent installation or testing. “Code” may mean inference code, not a full training pipeline.

The generated [paper and code index](papers/CODE_INDEX.md) lists paper-linked releases and their sources, including ASTRA, TORAL (formerly TornadoNet), TorViNet, TorDet, TorNet, AgentCaster, WoFSCast and HRRRCast. GitHub, GitLab and software archives have separate labels. The materials section identifies supporting files.

[Search the release directory](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) · [Browse by research area](papers/RESOURCES.md) · [Get the CSV](papers/RESOURCES.csv). The new directory keeps study files separate from publication counts. Follow a **Paper** link for the corresponding article when the connection is established.

## Regional datasets and study releases

| Resource | What to check |
|---|---|
| [DeepTornado](https://doi.org/10.57760/sciencedb.j00264.00015) · [ScienceDB](https://www.scidb.cn/detail?dataSetId=69f36cf11d964e5cb7d8551d36b4a279) | Low-elevation CINRAD radar patches from China. Distinguish cases from patches. The WRN label lacks a confirmed tornado report. |
| [Kaiyuan, Liaoning, 3 July 2019](https://doi.org/10.7910/dvn/xcu0ta) | Processed data for a tornado-producing supercell in China. The [paper](https://journals.ametsoc.org/view/journals/mwre/152/11/MWR-D-23-0248.1.xml) gives the simulation context. |
| [China tornado environments](https://github.com/Yanx-1/china-tornado-environment-configurations) · [Archived package](https://doi.org/10.5281/zenodo.22918525) | Thermodynamic and kinematic clustering for 790 Chinese events. The initial submission and later reproducibility archive describe the same research. |
| [Radar sample from the 2023 AMS meeting](https://doi.org/10.5281/zenodo.8274628) | A small subset for a demonstration. Use the versioned TorNet release for the published benchmark. |
| [MYRORSS storm clusters](https://doi.org/10.5281/zenodo.19644585) | The title says 2005–2011. The description says 2006–2011. Verify event years in the files before selecting a split. |
| [CRASAR-U-DROIDs](https://huggingface.co/datasets/CRASAR/CRASAR-U-DROIDs) | Building alignment and damage labels for ten disasters including the Mayfield tornado. The road damage benchmark is a different release. |

## Additional software and data repositories

These links are listed separately from the paper and code count. The release type determines what can be checked.

| Project | What is available |
|---|---|
| [SPC tornado track plotter](https://github.com/kylejgillett/TORNADO-TRACK-PLOTTER-TOOL) | A Jupyter notebook for plotting historical tornado tracks from Storm Prediction Center data. |
| [torcnn](https://github.com/jlc248/torcnn) | An independent CNN project using data from [Sandmæl et al.](papers/ml.md#sandmael2023). |
| [PhyFormer](https://github.com/Xunxingle/PhyFormer-Tornado-Detection) · [archived release](https://doi.org/10.5281/zenodo.24567792) | Radar candidate verification with a physics-aware transformer. The repository supplies model architecture, weights, inference and a demonstration case. A complete training pipeline has not been established. |
| [TORP utilities at NSSL](https://github.com/NOAA-National-Severe-Storms-Laboratory/torp) | The maintainers describe this as an unofficial repository for the Tornado Probability Algorithm. |
| [Nadocast](https://github.com/brianhempel/nadocast) | Gradient-boosted tree postprocessing of weather-model outputs for probabilistic severe-weather guidance, including tornadoes. |
| [NASA svrstormsig](https://github.com/nasa/svrstormsig) | GOES severe-storm signatures, including overshooting tops. Check the bundled instructions for model inputs. The signatures are indirect evidence. |
| [Tornado Archive public data](https://github.com/malcolmmaas/tornadoarchive-pub) | Data used in [Maas et al. (2024)](https://repository.library.noaa.gov/view/noaa/69259). |
| [SeasonalPrediction](https://github.com/jelsner/SeasonalPrediction) | Data files for seasonal prediction research. Verify time coverage and field definitions before reuse. |
| [Treefall segmentation](https://github.com/Canadian-Severe-Storms-Laboratory/tornado-treefall-seg-ml-arcgis) | The Canadian Severe Storms Laboratory provides ArcGIS integration, inference and code for studies on [treefall patterns](papers/impacts.md#ref-00e93d1e2e6a) and [Tree Tagger](papers/impacts.md#ref-fbd65c238fbf). |
| [Seasonal tornado forecast demo](https://github.com/kuiper2000/seasonal_tornado_forecast_demo) | Demonstration project. The [data access scripts](https://github.com/kuiper2000/tornado_forecast_2022) refer to a specific [Zenodo deposit](https://doi.org/10.5281/zenodo.6999423). |
| [Iberian tornado hazard](https://github.com/gagurt01/iberian-tornado-hazard) | [Regional hazard analysis](https://doi.org/10.5194/egusphere-2026-4053). Check the geographic extent and event sample before comparing regions. |

## Tornado and storm datasets

| Resource | Research use | Boundary / provenance |
|---|---|---|
| [Tornado data in China · 薛晓颖](https://doi.org/10.5281/zenodo.5644416) | Chinese tornado records from 1961 to 2013 | Standalone data deposit. See candidate 1603 in the [screening ledger](data/curation/2026-12-26-r2-screen.csv). |
| [Northern Tornadoes Project](https://www.uwo.ca/ntp/blog/2022/How_to_download_ntp_datasets_Updated.html) | Download instructions for Canadian tornado and severe-weather data | Check the source survey, event type and revision date. |
| [TorNet · MIT Lincoln Laboratory](https://github.com/mit-ll/tornet) | Full-resolution polarimetric radar benchmark and reference code | MIT Lincoln Laboratory authorship; preserve event/time splits and metadata; [paper record](https://journals.ametsoc.org/view/journals/aies/4/1/AIES-D-24-0006.1.xml). |
| [AgentCaster dataset](https://huggingface.co/datasets/agentcaster/agentcaster) | Context for reasoning-guided tornado forecasting | Follow the [paper](https://arxiv.org/abs/2510.03349) for regional forecasting targets; not a replacement for radar-event labels. |
| [WeatherQA](https://github.com/chengqianma/WeatherQA) | Multimodal severe-weather reasoning | Distinguish this 2024 benchmark from later datasets with reused names. |
| [RadarQA](https://github.com/hexmSeeU/RadarQA) | Radar forecast quality analysis | Not itself a tornado-occurrence dataset. |
| [NOAA NEXRAD open-data registry](https://registry.opendata.aws/noaa-nexrad/) | Raw radar archive access and format entry points | A raw observation archive, not a ready-made tornado labeling/splitting pipeline. |
| [NOAA Storm Events Database](https://www.ncei.noaa.gov/access/storm-events-database/) | Event reports and historical impacts | Reporting/metadata limitations must be audited before treating every row as ground truth. |
| [The Tornado Archive paper](https://repository.library.noaa.gov/view/noaa/69259) | Worldwide database compilation and visualization | Read the paper for cross-source harmonization and provenance. |
| [PERiLS project paper](https://repository.library.noaa.gov/view/noaa/66398) | Linear-storm evolution and rotation field campaign | A useful collection route beyond supercell-only work; use the campaign's official access instructions. |
| [European climatology / ESWD study](https://journals.ametsoc.org/view/journals/mwre/142/12/mwr-d-14-00107.1.xml) | European tornado reporting and climatology | The paper is an entry point; do not assume unrestricted download rights for underlying records. |

## Radar and meteorological tooling

| Tool | What to inspect |
|---|---|
| [Py-ART](https://arm-doe.github.io/pyart/) | Radar reading, analysis and visualization; confirm support for the specific radar format and coordinate assumptions. |
| [xradar](https://docs.openradarscience.org/projects/xradar/en/stable/) | Radar data structures and input/output workflows in the scientific Python ecosystem. |
| [MetPy](https://unidata.github.io/MetPy/latest/index.html) | Meteorological calculations and unit-aware analysis; keep units and conventions explicit. |
| [TorDet](https://github.com/Tornado-AI/TorDet) | Author-linked tornado-detection repository; inspect what is released rather than assuming the training system is complete. |
| [ProbSevere](https://cimss.ssec.wisc.edu/probsevere/ps/) | Operational/research product context; [v3 publication](https://repository.library.noaa.gov/view/noaa/67694) defines the method. |

## Adjacent weather-AI implementations

These remain **transfer/context resources**, not established tornado solutions merely because they forecast weather.

| Resource | Why follow it |
|---|---|
| [ClimaX](https://github.com/microsoft/ClimaX) | Weather/climate foundation-model transfer; [ICML paper](https://proceedings.mlr.press/v202/nguyen23a.html). |
| [Aurora](https://github.com/microsoft/aurora) | Earth-system foundation-model methodology; [Nature paper](https://www.nature.com/articles/s41586-025-09005-y). |
| [WeatherBench 2](https://github.com/google-research/weatherbench2) | Benchmark/evaluation practices for global forecasting; tornado-scale evaluation still needs separate design. |
| [Weather-R1](https://github.com/Marcowky/Weather-R1) | Meteorological reasoning and reinforcement fine-tuning; not automatically an adaptive radar-observation policy. |

## Institutional starting points

[ECMWF on puting beliung in Indonesia](https://www.ecmwf.int/en/about/media-centre/science-blog/2026/tornadoes-indonesia-understanding-environments-behind-puting-beliung) explains tornado environments and local terminology. This institutional feature is indexed here outside the paper count.

[NOAA NSSL tornado detection](https://www.nssl.noaa.gov/education/svrwx101/tornadoes/detection/) and [tornado types](https://www.nssl.noaa.gov/education/svrwx101/tornadoes/types/) are useful orientation resources, separate from peer-reviewed papers. Cite original research when making a quantitative scientific claim.

## Retrieval etiquette

Do not scrape full-text paywalls, mirror papers without permission or repeatedly hammer publisher sites. External link diagnostics are opt-in through `tools/check_links.py`; a 403, 405 or 429 response is recorded as an access/method restriction rather than proof that a source is nonexistent. The offline starter validation does not claim all external URLs were successfully fetched at runtime.
