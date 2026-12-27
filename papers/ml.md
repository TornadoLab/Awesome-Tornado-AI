# Statistical & classical ML

统计学习与传统机器学习 · 133 records · snapshot 2026-12-27

[Back to the catalog](README.md) · [Scope and evaluation](../guides/TASKS.md)

<a id="ref-6f975a1983b3"></a>
**2026 · A Deep Learning Approach to Predict Severe Thunderstorms Using Lightning Mapping Array Data**

Krishna Calindi · *OakTrust (Texas A&M University Libraries)* · `thesis` · `context` · `bibliographic`

[Primary source](https://hdl.handle.net/1969.1/1612435) · [Evidence](https://openalex.org/W7236540885)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-61f4c21cac93"></a>
### 2026 · Deteksi dini kejadian angin puting beliung di Jawa Barat menggunakan data meteorologi permukaan berbasis machine learning

Ulfa Qurrotul Aini · *Universitas Hasanuddin* · **thesis** · `direct` · `annotated`

The thesis pairs 34 events in the Indonesia Tornado Database with station data to label 510 observations. The highest reported skill is at zero lead time.

论文用 34 次龙卷给 510 条地面观测标注，并按事件分组做五折交叉验证。对比 0 至 21 小时的 8 个时效，逻辑回归和随机森林都在 0 小时表现最好。

- **Method / input:** Logistic regression and random forest with five-fold event grouping / Bandung/Husein SYNOP surface observations, 2016–2024.
- **Target & horizon:** Local occurrence at eight lead times from 0 to 21 h.
- **Reading caution:** Repository abstract. Concurrent classification skill does not show advance warning skill. The observations come from one station.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://repository.unhas.ac.id/id/eprint/60930/) · [Evidence](https://openalex.org/W7225360177)

Code availability: not verified in this snapshot.

---

<a id="ref-5971077c42e0"></a>
**2026 · Evaluating the Skill of Medium-Range Machine Learning–Based Convective Hazard Forecasts Derived from Convection-Allowing Ensembles**

Ryan A. Sobash; Craig S. Schwartz; David A. Ahijevych · *Weather and Forecasting · vol. 41 · no. 8 · pp. 1719–1736* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-25-0243.1) · [Evidence](https://repository.library.noaa.gov/view/noaa/74051)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-0341ab79ded3"></a>
**2026 · Nine years of hazard predictions using machine learning: what have we (and the machines) learned?**

Russ Schumacher et al. (author metadata incomplete) · *National Weather Association Annual Meeting* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://nwas.org/2026-detailed-agenda/#:~:text=Nine%20years%20of%20hazard%20predictions%20using%20machine%20learning%3A%20what%20have%20we%20%28and%20the%20machines%29%20learned%3F)

Meeting summary. The program identifies the presenter and does not supply a full author byline.

---

<a id="ref-7c34f1fa8952"></a>
**2026 · Prediction of Supercell Storms and Tornadoes using Machine Learning**

Christopher Belanger · *ResearchGate* · `preprint` · `direct` · `bibliographic`

[DOI](https://doi.org/10.13140/rg.2.2.21033.02401) · [Evidence](https://openalex.org/W7250215798)

Repository manuscript. No peer-reviewed edition verified. The repository attribution may represent a poster, abstract or working paper.

---

<a id="hottinger2026storm"></a>
### 2026 · Storm: A Spatiotemporally Robust Machine Learning Framework for Multi Lead Probabilistic Tornado Forecasting

Howard Hottinger; Meisam S. Moradi; Naima Kaabouch; Timothy Pasch · *2026 IEEE International Conference on Electro Information Technology (eIT)* · **conference** · `direct` · `annotated`

STORM compares discrimination and calibration across forecast lead times in Mississippi.

STORM 从 HRRRv4 预报提取特征，对比多种分类器在密西西比州提前 0 至 6 小时预报龙卷的区分能力与概率校准。

- **Method / input:** LightGBM, XGBoost, random forest and support vector machine comparison / NOAA HRRRv4 forecast features and historical severe weather.
- **Target & horizon:** Probabilistic tornado forecasting at multiple lead times from 0 to 6 h.
- **Reading caution:** The regional evaluation should be repeated on independent regions and seasons.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.1109/eit68936.2026.11670437) · [Evidence](https://api.crossref.org/works/10.1109%2Feit68936.2026.11670437) · [Evidence](https://eurekamag.com/research/110/959/110959136.php)

Code availability: not verified in this snapshot.

---

<a id="martz2026wofs"></a>
### 2026 · The Impact of Target Dataset Choice on Machine Learning Prediction of Severe Hail, Wind, and Tornadoes

Ryan Martz; Eric Loken; Thea Sandmael; John Cintineo · *Artificial Intelligence for the Earth Systems* · **journal** · `direct` · `annotated`

Tests how training on spatially and temporally expanded storm reports versus weather-service warnings changes hazard probabilities.

固定 WoFS、ProbSevere v3 和 TORP 输入，对比用扩展后的风暴报告或气象部门预警作标签，如何影响未来 0–3 小时内各一小时窗口的概率预报。

- **Method / input:** Random forests trained on alternative event labels / WoFS, ProbSevere v3 and Tornado Probability Algorithm predictors.
- **Target & horizon:** One-hour severe-hazard probabilities at 0–3 h lead.
- **Reading caution:** A warning encodes a human decision. A storm report also reflects where observers were present. Use the paper-specific martz_latest branch identified by the NSSL project README.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/aies-d-26-0004.1) · [Code](https://github.com/NOAA-National-Severe-Storms-Laboratory/frdd-wofs-phi) · [Evidence](https://repository.library.noaa.gov/view/noaa/76708) · [Evidence](https://api.crossref.org/works/10.1175%2Faies-d-26-0004.1)

Code availability: author-linked release above.

---

<a id="ref-77d66cc26618"></a>
### 2026 · TorCast: Open-Source, Zero-Urban-Bias Multi-Modal Tornado Nowcasting (v1 & v2, Phases 1–8)

Reggie Dotson · *TorCast Open-Science Project* · **report** · `direct` · `annotated`

The project report describes two iterations of a regional radar and model system and illustrates its behavior on selected episodes. Version 2 targets a 30-minute window.

TorCast 第 2 版结合雷达、数值模式和地形，每 5 分钟更新一次未来 30 分钟的龙卷风险。项目报告展示了美国东南部的部分天气过程，不能由此推断普遍提前量或确认已消除城乡偏差。

- **Method / input:** Regional multimodal nowcasting pipeline / NEXRAD radar, HRRR fields and terrain.
- **Target & horizon:** 30-minute tornado outlook refreshed at five-minute intervals in version 2.
- **Reading caution:** Project-authored technical report. Independent evaluation is needed for the performance and bias claims in the title.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Primary source](https://github.com/ReggieDotson/TorCast/blob/67a22b6fe7956b2ea21c4c34ac4ec25c255ed148/docs/TORCAST_DISSERTATION_AND_PRIOR_ART.md) · [Code](https://github.com/ReggieDotson/TorCast)

Code availability: author-linked release above.

---

<a id="ref-1828acd5e6ac"></a>
### 2026 · Tornado damage prediction using machine learning

Zhuoshi Li; Nicoleta Cristea; Partha Sarkar; Dorothy Reed · *Frontiers in Built Environment* · **journal** · `direct` · `annotated`

The authors reconcile more than 630 historical EF3–EF5 events to estimate the probability of exceeding selected damage wind speed thresholds in the EF3 band.

作者核对三个数据库中 630 多次 EF3 至 EF5 龙卷，估计最大损伤风速超过 EF3 范围内不同阈值的概率。样本已限定为较强龙卷，不能直接用于所有事件的六档分级。

- **Method / input:** Random forest classification of damage wind speed thresholds / Storm Events, Damage Assessment Toolkit and Storm Prediction Center records from 2007–2025.
- **Target & horizon:** Exceedance of wind thresholds within the EF3 range for EF3–EF5 events.
- **Reading caution:** Damage wind speeds derive from surveys. The selected intensity range and post-event variables limit use for real-time prediction.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.3389/fbuil.2026.1971791) · [Open PDF](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2026.1971791/pdf) · [Evidence](https://api.crossref.org/works/10.3389%2Ffbuil.2026.1971791) · [Evidence](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2026.1971791/full)

Code availability: not verified in this snapshot.

---

<a id="ref-a5f9a4def97a"></a>
**2026 · XGBoost-derived tornado parameter for discriminating significant tornado and large-hail environments**

Aqsa Muhammadi; Piero Lionello; Nouman Iqbal; Sławomir Sulik · *Atmospheric Research* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1016/j.atmosres.2026.109490) · [Evidence](https://openalex.org/W7247733334)

OpenAlex metadata. Study design, results and code execution remain unverified.

---

<a id="zeng2025"></a>
### 2025 · A Novel Tornado Detection Algorithm Based on XGBoost

Qiangyu Zeng; Guoxiu Zhang; Shangdan Huang; Wenwen Song; Jianxin He; Hao Wang; Yin Liu · *Remote Sensing* · **journal** · `direct` · `annotated`

A recent tree-based alternative that belongs alongside deep models.

补齐近期树模型路线，方便与深度网络进行公平基线比较。

- **Method / input:** XGBoost / Radar-derived predictors.
- **Target & horizon:** Tornado detection.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://www.mdpi.com/2072-4292/17/1/167) · [DOI](https://doi.org/10.3390/rs17010167) · [Open PDF](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-17-00167/article_deploy/remotesensing-17-00167.pdf) · [Evidence](https://api.crossref.org/works/10.3390%2Frs17010167)

Code availability: not verified in this snapshot.

---

<a id="ref-e3fb26346a4a"></a>
**2025 · Analyzing Tornado Genesis Through Multivariate Statistical Modeling of Meteorological Data**

Jerry Zhang · *Theoretical and Natural Science* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.54254/2753-8818/2025.dl28337) · [Evidence](https://api.crossref.org/works/10.54254%2F2753-8818%2F2025.dl28337)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-1f62019b4f01"></a>
### 2025 · Can Ingredients-Based Forecasting Be Learned? Disentangling a Random Forest’s Severe Weather Predictions

Alexandra C. Mazurek; Aaron J. Hill; Russ S. Schumacher; Hanna J. McDaniel · *Weather and Forecasting · vol. 40 · no. 2 · pp. 237–258* · **journal** · `direct` · `annotated`

Maps how different atmospheric ingredients contribute to random-forest guidance and compares the contributions across time and space.

分解随机森林中各气象因子对预报概率的贡献，比较第 2、3 天的龙卷、风和冰雹分项预报，以及第 4 天的综合强天气预报。

- **Method / input:** Tree interpreter decomposition of random-forest probabilities / CSU-MLP forecasts driven by GEFS environmental predictors.
- **Target & horizon:** Individual hazards on days 2 and 3 and aggregate severe weather on day 4.
- **Reading caution:** Feature contributions describe a model prediction. They do not establish causal effects.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/waf-d-23-0193.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/70212/noaa_70212_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/70212)

Code availability: not verified in this snapshot.

---

<a id="ref-2a24ba407775"></a>
### 2025 · Combining Model and Observational Data Using Machine Learning for Short-Term Severe Weather Hazard Prediction

Eric D. Loken; Adam J. Clark; Kristin M. Calhoun; Thea N. Sandmael; Patrick Skinner; Patrick C. Burke; Pamela Heinselman; John L. Cintineo; Anthony Reinhart · *Artificial Intelligence for the Earth Systems · vol. 4 · no. 4* · **journal** · `direct` · `annotated`

Compares a random forest using both systems with models using each alone. The authors report the greatest gains at lead times below 90 minutes.

把 WoFS 集合预报与 ProbSevere 第 2 版融合，按预报时效和空间半径与单一来源模型比较。论文报告在提前量不足 90 分钟时改进最大。

- **Method / input:** Random-forest fusion of model guidance and observations / Warn-on-Forecast System ensembles and ProbSevere version 2 predictors.
- **Target & horizon:** Short-lead tornado, hail and wind probabilities over different radii and lead times.
- **Reading caution:** Results vary by hazard and forecast window. The linked operational implementation may differ from the experiments.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/aies-d-24-0102.1) · [Code](https://github.com/NOAA-National-Severe-Storms-Laboratory/frdd-wofs-phi) · [Open PDF](https://repository.library.noaa.gov/view/noaa/71974/noaa_71974_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/71974)

Code availability: author-linked release above.

---

<a id="ref-1da72b294652"></a>
**2025 · Prediction of possible tornado strike using complex m-polar fuzzy information based on Dombi operators**

M. Haris Mateen; Nazash Mustafa; Dragan Pamucar; Walid Emam · *Ain Shams Engineering Journal* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1016/j.asej.2025.103467) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.asej.2025.103467)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-d52af3917ff6"></a>
**2025 · Revealing the economic consequences of tornadoes using a two-stage SVM-based predictive approach**

Ramazan Özgenç; Ömer Ekmekcioğlu; Ali Deniz · *Stochastic Environmental Research and Risk Assessment* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s00477-025-02975-5) · [Evidence](https://api.crossref.org/works/10.1007%2Fs00477-025-02975-5)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-ce5fb0d3a05a"></a>
**2024 · Airborne Radar Quality Control with Machine Learning**

Alexander J. DesRosiers; Michael M. Bell · *Artificial Intelligence for the Earth Systems · vol. 3 · no. 1* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/aies-d-23-0064.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/64095/noaa_64095_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/64095)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-4738aaebf895"></a>
**2024 · Evaluating Machine Learning–Based Probabilistic Convective Hazard Forecasts Using The HRRR: Quantifying Hazard Predictability and Sensitivity to Training Choices**

Ryan A. Sobash; David A. Ahijevych · *Weather and Forecasting · vol. 39 · no. 10 · pp. 1399–1415* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-23-0221.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/70213/noaa_70213_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/70213)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-38e22c90a79e"></a>
### 2024 · Event detection from novel data sources: Leveraging satellite imagery alongside GPS traces

Ekin Ugurel; Steffen Coenen; Minda Zhou Chen; Cynthia Chen · *arXiv* · **preprint** · `direct` · `annotated`

The paper tests the proposed detector on an EF1 tornado near Muskogee, Oklahoma. The authors compare unusual local visit patterns with changes in imagery before and after the storm.

论文用俄克拉何马州马斯科吉附近的一次 EF1 龙卷检验方法，对比事发前后的卫星图像与 GPS 轨迹反映的人流异常。

- **Method / input:** Joint analysis of mobility anomalies and satellite image changes / Geolocated GPS traces and satellite imagery.
- **Target & horizon:** Retrospective event detection around 15 May 2020.
- **Reading caution:** Preprint. A post-event response in mobility data cannot establish advance warning skill.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2401.10890) · [Code](https://github.com/ekinugurel/SatMobFusion) · [Preprint PDF](https://arxiv.org/pdf/2401.10890)

Code availability: author-linked release above.

---

<a id="ref-ba321ae314cc"></a>
**2024 · Exploring the Usefulness of Machine Learning Severe Weather Guidance in the Warn-on-Forecast System: Results from the 2022 NOAA Hazardous Weather Testbed Spring Forecasting Experiment**

Montgomery L. Flora; Burkely Gallo; Corey K. Potvin; Adam J. Clark; Katie Wilson · *Weather and Forecasting · vol. 39 · no. 7 · pp. 1023–1044* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-24-0038.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/67983/noaa_67983_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/67983)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-c846b7566dce"></a>
**2024 · Extraction of information for forecasters in convective-scale ensembles: supercell detection and rainfall synthesis**

Arnaud Mounier; Louis Soulard-Fischer · *EMS Annual Meeting 2024* · `abstract` · `context` · `bibliographic`

[DOI](https://doi.org/10.5194/ems2024-121) · [Evidence](https://openalex.org/W4400365925)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-5f43a0924b34"></a>
### 2024 · Machine Learning Estimation of Maximum Vertical Velocity from Radar

Randy J. Chase; Amy McGovern; Cameron R. Homeyer; Peter J. Marinescu; Corey K. Potvin · *Artificial Intelligence for the Earth Systems · vol. 3 · no. 2* · **journal** · `context` · `annotated`

The model retrieves storm updraft structure from reflectivity. The study examines radar-based proxies for storm intensity that can complement mesocyclone diagnostics.

研究用三维雷达反射率估计最大上升速度及上升气流的覆盖面积，可与中气旋等风暴强度指标结合分析。

- **Method / input:** U-Net regression / Gridded three-dimensional radar reflectivity and simulated vertical motion for training.
- **Target & horizon:** Maximum updraft speed and its spatial extent.
- **Reading caution:** These predictions concern vertical velocity. Tornado detection accuracy cannot be inferred from the retrieval metrics.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/aies-d-23-0095.1) · [Code](https://github.com/ai2es/hradar2updraft) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60688/noaa_60688_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/60688)

Code availability: author-linked release above.

---

<a id="ref-bfa4572775a8"></a>
**2024 · Predicting the Severity of Tornado Events by Learning a Statistical Manifold for Tornado Property Losses**

Thilini V. Mahanama; Pushpi Paranamana; Dimitri Volchenkov · *Journal of Environmental Accounting and Management* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.5890/jeam.2024.06.002) · [Evidence](https://api.crossref.org/works/10.5890%2Fjeam.2024.06.002) · [Evidence](https://lhscientificpublishing.com/index.php/jeam/article/view/962)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-b1a68c859fb5"></a>
**2024 · Using Machine Learning Methods to Develop an Algorithm for Recognizing a Risk of Waterspout Occurrence off the Black Sea Coast of Russia**

O. V. Kalmykova · *Russian Meteorology and Hydrology* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.3103/s1068373924040101) · [Evidence](https://doi.org/10.52002/0130-2906-2024-4-116-125) · [Evidence](https://openalex.org/W4400085245) · [Evidence](https://api.crossref.org/works/10.3103%2Fs1068373924040101)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-7217084a3049"></a>
### 2024 · Using Machine Learning to Predict Convection-Allowing Ensemble Forecast Skill: Evaluation with the NSSL Warn-on-Forecast System

Corey K. Potvin; Montgomery L. Flora; Patrick S. Skinner; Anthony E. Reinhart; Brian C. Matilla · *Artificial Intelligence for the Earth Systems · vol. 3 · no. 3* · **journal** · `context` · `annotated`

Estimates how much confidence to place in short-range storm forecasts. The candidate predictors include the significant tornado parameter.

用 106 个个例评估未来 1 至 3 小时的组合反射率预报，把预报技巧分为三档。显著龙卷参数（STP）是初选因子之一。

- **Method / input:** Logistic regression and random forests / WoFS ensembles and MRMS observations for 106 cases. STP appears in the full predictor table..
- **Target & horizon:** Three skill categories for 1–3 h composite reflectivity forecasts.
- **Reading caution:** Background. Labels describe reflectivity forecast skill. They carry no tornado occurrence labels.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/aies-d-23-0106.1) · [Code](https://github.com/coreypotvin/wofs_fcst_skill) · [Open PDF](https://repository.library.noaa.gov/view/noaa/67920/noaa_67920_DS1.pdf) · [Related software](https://github.com/leeprevost/OrdinalClassifier) · [Evidence](https://repository.library.noaa.gov/view/noaa/67920)

Code availability: author-linked release above.

---

<a id="ref-ef03289938a2"></a>
**2023 · Bayesian Analysis of Spatial Model for Frequency of Tornadoes**

Haitao Zheng; Yi Zhang; Qiaoju Chen; Qingshan Yang; Guoqing Huang; Dahai Wang; Ruili Liu · *Atmosphere* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.3390/atmos14030472) · [Open PDF](https://mdpi-res.com/d_attachment/atmosphere/atmosphere-14-00472/article_deploy/atmosphere-14-00472.pdf) · [Evidence](https://api.crossref.org/works/10.3390%2Fatmos14030472)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-242864e5abb3"></a>
**2023 · Discriminant Analysis for Severe Storm Environments in South-Central Brazil**

Letícia O. dos Santos; Ernani L. Nascimento; John T. Allen · *Monthly Weather Review · vol. 151 · no. 10 · pp. 2659–2681* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/mwr-d-22-0347.1) · [Manuscript PDF](https://par.nsf.gov/servlets/purl/10510960) · [Related software](https://github.com/xgcm/xcape) · [Evidence](https://par.nsf.gov/biblio/10510960) · [Evidence](https://par.nsf.gov/servlets/purl/10510960#page=5)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-3c856779d1b8"></a>
**2023 · Heuristic and Bayesian Tornado Prediction in Complex Terrain of Southern Wyoming**

Thomas A. Andretta · *Meteorology* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.3390/meteorology2020015) · [Open PDF](https://mdpi-res.com/d_attachment/meteorology/meteorology-02-00015/article_deploy/meteorology-02-00015.pdf) · [Evidence](https://api.crossref.org/works/10.3390%2Fmeteorology2020015)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-a9ffb7659e35"></a>
### 2023 · Student Research Abstract: Unsupervised Key Term Extraction of Tornado Narratives from NOAA Storm Events Database

Emma Louise McDaniel · *Proceedings of the 38th ACM/SIGAPP Symposium on Applied Computing · pp. 653–656* · **conference** · `direct` · `annotated`

Groups sentences by meaning and selects terms that distinguish each group. The student abstract describes a way to recover impact details from narrative reports.

将 NOAA 风暴事件库的龙卷叙述转成句向量，按语义聚类后提取关键词，用于查找结构化损失字段遗漏的影响信息。

- **Method / input:** Sentence embeddings, clustering and TF–IDF / NOAA Storm Events tornado narratives.
- **Target & horizon:** Extracting impact terms from event reports.
- **Reading caution:** Metadata and topic checked. Results and code execution remain unverified.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.1145/3555776.3577211)

Code availability: not verified in this snapshot.

---

<a id="sandmael2023"></a>
### 2023 · The Tornado Probability Algorithm: A Probabilistic Machine Learning Tornadic Circulation Detection Algorithm

Thea N. Sandmæl; Brandon R. Smith; Anthony E. Reinhart; Isaiah M. Schick; Marcus C. Ake; Jonathan G. Madden; Rebecca B. Steeves; Skylar S. Williams; Kimberly L. Elmore; Tiffany C. Meyer · *Weather and Forecasting* · **journal** · `direct` · `annotated`

A direct probabilistic tornado-circulation detector, distinct from long-lead environmental risk.

面向龙卷环流的概率检测，须与提前数小时的环境风险预报区分。

- **Method / input:** Random forest / Single-radar circulation features.
- **Target & horizon:** Tornadic circulation probability.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited. The linked NOAA TORP examples describe an unofficial implementation.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://repository.library.noaa.gov/view/noaa/48189) · [DOI](https://doi.org/10.1175/WAF-D-22-0123.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/48189/noaa_48189_DS1.pdf) · [Related software](https://github.com/NOAA-National-Severe-Storms-Laboratory/torp) · [Evidence](https://api.crossref.org/works/10.1175%2Fwaf-d-22-0123.1)

Code availability: not verified in this snapshot.

---

<a id="ref-0efc062190fb"></a>
**2023 · 基于人工智能的龙卷识别算法研究**

卿智鹏 · *成都信息工程大学* · `thesis` · `direct` · `bibliographic`

[Citing article](https://castjournals.cast.org.cn/joweb/kxjsygc/CN/1333087644885561656#:~:text=%E5%9F%BA%E4%BA%8E%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E7%9A%84%E9%BE%99%E5%8D%B7%E8%AF%86%E5%88%AB%E7%AE%97%E6%B3%95%E7%A0%94%E7%A9%B6) · [Evidence](https://castjournals.cast.org.cn/joweb/kxjsygc/CN/1333087644885561656)

Secondary citation. Verify the title and byline against the original publication before citing.

---

<a id="zeng2023tdarf"></a>
### 2023 · 基于随机森林的组网雷达龙卷检测算法

曾强宇; 卿智鹏; 陈亚军; 王皓; 周红根; 刘寅 · *热带气象学报* · **journal** · `direct` · `annotated`

Develops a random forest detector using three radar moments from the Chinese operational radar network.

从我国组网天气雷达提取反射率、径向速度和速度谱宽特征，构建 TDA-RF 随机森林龙卷检测算法。

- **Method / input:** TDA-RF random forest / China New Generation Weather Radar network reflectivity, radial velocity and spectrum width.
- **Target & horizon:** Tornado detection in radar observations.
- **Reading caution:** Check how neighboring scans of the same storm were partitioned for evaluation.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[Primary source](https://rdqxxb.itmm.org.cn/cn/article/doi/10.16032/j.issn.1004-4965.2023.071) · [DOI](https://doi.org/10.16032/j.issn.1004-4965.2023.071)

Code availability: not verified in this snapshot.

---

<a id="qing2022"></a>
### 2022 · ADASYN-LOF Algorithm for Imbalanced Tornado Samples

Zhipeng Qing; Qiangyu Zeng; Hao Wang; Yin Liu; Taisong Xiong; Shihao Zhang · *Atmosphere* · **journal** · `direct` · `annotated`

A focused entry for class imbalance and training-data preparation.

专门讨论龙卷样本不平衡；重采样必须限制在训练集内以防泄漏。

- **Method / input:** Resampling and outlier detection / Imbalanced tornado samples.
- **Target & horizon:** Class-imbalance treatment.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://www.mdpi.com/2073-4433/13/4/544) · [DOI](https://doi.org/10.3390/atmos13040544) · [Open PDF](https://mdpi-res.com/d_attachment/atmosphere/atmosphere-13-00544/article_deploy/atmosphere-13-00544.pdf) · [Evidence](https://api.crossref.org/works/10.3390%2Fatmos13040544)

Code availability: not verified in this snapshot.

---

<a id="zeng2022"></a>
### 2022 · Application of Random Forest Algorithm on Tornado Detection

Qiangyu Zeng; Zhipeng Qing; Ming Zhu; Fugui Zhang; Hao Wang; Yin Liu; Zhao Shi; Qiu Yu · *Remote Sensing* · **journal** · `direct` · `annotated`

Develops TDA-RF using Chinese radar observations and tests it on later tornado cases with a range of intensities and radar distances.

利用中国雷达的速度、反射率和谱宽特征构建TDA-RF，并在后续不同强度、不同探测距离的龙卷个例上测试。

- **Method / input:** Random forest tornado detection / CINRAD-SA velocity, reflectivity and spectrum-width features.
- **Target & horizon:** Tornado identification from radar observations.
- **Reading caution:** A limited set of held-out tornado cases is not nationwide operational validation. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[DOI](https://doi.org/10.3390/rs14194909) · [Open PDF](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-14-04909/article_deploy/remotesensing-14-04909.pdf) · [Evidence](https://api.crossref.org/works/10.3390%2Frs14194909)

Code availability: not verified in this snapshot.

---

<a id="ref-6e137bc40ebd"></a>
**2022 · Diagnosing Supercell Environments: A Machine Learning Approach**

Stephen A. Shield; Adam L. Houston · *Weather and Forecasting · vol. 37 · no. 5 · pp. 771–785* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-21-0098.1) · [Manuscript PDF](https://par.nsf.gov/servlets/purl/10354601) · [Evidence](https://openalex.org/W4220799101) · [Evidence](https://par.nsf.gov/biblio/10354601)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-f25041e5c2d6"></a>
**2022 · Machine Learning–Derived Severe Weather Probabilities from a Warn-on-Forecast System**

Adam J. Clark; Eric D. Loken · *Weather and Forecasting · vol. 37 · no. 10 · pp. 1721–1740* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-22-0056.1) · [Manuscript PDF](https://repository.library.noaa.gov/view/noaa/45383/noaa_45383_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/45383)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="coccomini2022"></a>
### 2022 · Predicting Tornadoes days ahead with Machine Learning

Davide Alessandro Coccomini; Giuliano Zara · *arXiv* · **preprint** · `direct` · `annotated`

Explores whether widely collected meteorological inputs carry useful information about tornado occurrence several days ahead.

利用历史龙卷与气象记录，探索常规观测在最长五天的提前量下能否提供龙卷发生线索。

- **Method / input:** Supervised multi-day prediction / Meteorological records linked to historical tornado cases.
- **Target & horizon:** Tornado occurrence at lead times up to five days.
- **Reading caution:** Check sampling, time splits and probability calibration. A maximum reported probability is not an accuracy score. The authors provide code linked to their multi-day study.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2208.05855) · [Code](https://github.com/davide-coccomini/Predicting-Tornadoes-days-ahead-with-Machine-Learning) · [Preprint PDF](https://arxiv.org/pdf/2208.05855)

Code availability: author-linked release above.

---

<a id="gensini2021"></a>
### 2021 · Machine learning classification of significant tornadoes and hail in the U.S. using ERA5 proximity soundings

Vittorio A. Gensini; Cody Converse; Walker S. Ashley; Mateusz Taszarek · *Weather and Forecasting* · **journal** · `direct` · `annotated`

Compares classifiers using reanalysis proximity profiles to distinguish significant tornado and hail reports from less severe reports.

用事件附近的ERA5垂直廓线比较分类器，区分普通强天气与显著龙卷、冰雹事件。

- **Method / input:** Environmental ML classification / ERA5 profiles near tornado and hail reports.
- **Target & horizon:** Severe versus significant-severe event classification.
- **Reading caution:** Event-conditioned reanalysis classification differs from prospective warning with operational inputs. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/waf-d-21-0056.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/69375/noaa_69375_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/69375) · [Evidence](https://api.crossref.org/works/10.1175%2Fwaf-d-21-0056.1)

Code availability: not verified in this snapshot.

---

<a id="ref-42ef1c4a9f4b"></a>
### 2021 · Machine Learning with Feature Importance Analysis for Tornado Prediction from Environmental Sounding Data

Brice Coffer; Michaela Kubacki; Yixin Wen; Ting Zhang; Carlos A. Barajas; Matthias K. Gobbert · *PAMM* · **journal** · `direct` · `annotated`

The model ranks environmental variables across heights. Pressure contributed relatively little to this classification. This follow-up cites the team’s earlier comparison of classifiers.

研究按高度比较环境变量在随机森林中的重要性。气压对这项分类任务的贡献相对较低。文中引用了该团队此前的分类器对比报告。

- **Method / input:** Random forest feature importance / Rapid Update Cycle (RUC) environmental profiles for 20,194 supercell cases.
- **Target & horizon:** Pre-storm classification of right-moving supercells by tornado damage class.
- **Reading caution:** Project code covers the random forest workflow. Exact scripts for the published figures are unconfirmed. Feature importance is specific to this model and sample.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1002/pamm.202000112) · [Code](https://github.com/big-data-lab-umbc/cybertraining/tree/master/year-3-projects/team-8) · [Open PDF](https://par.nsf.gov/servlets/purl/10308568) · [Evidence](https://api.crossref.org/works/10.1002%2Fpamm.202000112) · [Evidence](https://cybertraining.umbc.edu/2020-program/) · [Evidence](https://github.com/big-data-lab-umbc/cybertraining/blob/2179fb771dcb69d4f302f693b30e057c366f6be1/year-3-projects/team-8/README.md) · [Evidence](https://github.com/big-data-lab-umbc/cybertraining/blob/2179fb771dcb69d4f302f693b30e057c366f6be1/year-3-projects/team-8/RandomForest/RF_model.py) · [Evidence](https://github.com/big-data-lab-umbc/cybertraining/blob/2179fb771dcb69d4f302f693b30e057c366f6be1/year-3-projects/team-8/CNN/cnn1D.py)

Code availability: author-linked release above.

---

<a id="ref-e8c995c38613"></a>
**2021 · Random Forest Model to Assess Predictor Importance and Nowcast Severe Storms using High-Resolution Radar–GOES Satellite–Lightning Observations**

Also indexed as *A Random-Forest Model to Assess Predictor Importance and Nowcast Severe Storms Using High-Resolution Radar–GOES Satellite–Lightning Observations*

John R. Mecikalski; Thea N. Sandmæl; Elisa M. Murillo; Cameron R. Homeyer; Kristopher M. Bedka; Jason M. Apke; Chris P. Jewett · *Monthly Weather Review* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/mwr-d-19-0274.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/31706/noaa_31706_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/31706)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-01eaeb7477d2"></a>
**2020 · A Comparison of Neural-Network and Surrogate-Severe Probabilistic Convective Hazard Guidance Derived from a Convection-Allowing Model**

Ryan A. Sobash; Glen S. Romine; Craig S. Schwartz · *Weather and Forecasting · vol. 35 · no. 5 · pp. 1981–2000* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-20-0036.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60435/noaa_60435_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/60435)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-c49f7dc93f22"></a>
### 2020 · A New Machine Learning–Based Tornado Detection Algorithm for the WSR-88D Network

Thea Sandmael; K. L. Elmore; B. R. Smith · *100th American Meteorological Society Annual Meeting* · **abstract** · `direct` · `annotated`

This update to the New Tornado Detection Algorithm describes training on events from 2011–2016 and specifies a later 2017–2018 evaluation period. The targeted negatives include severe hail and wind cases.

新龙卷检测算法用 2011 至 2016 年的单雷达资料训练随机森林，负样本包括强风和冰雹事件。摘要将 2017 至 2018 年列为后续评估时段。

- **Method / input:** Random forest classification and tracking of radar rotation signatures / Single-radar WSR-88D velocity, dual-polarization and derived products.
- **Target & horizon:** Tornado detection and short-term evolution of radar signatures.
- **Reading caution:** The abstract describes planned testing and preliminary results. It does not provide a completed evaluation over the full test period. Meeting abstract or presentation. A full proceedings paper was not established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://ams.confex.com/ams/2020Annual/webprogram/Paper363586.html) · [Evidence](https://openalex.org/W3135189217)

Code availability: not verified in this snapshot.

---

<a id="ref-921a6a7c01b0"></a>
**2020 · An Artificially Intelligent System for the Automated Issuance of Tornado Warnings in Simulated Convective Storms**

Dylan Steinkruger; Paul Markowski; George Young · *Weather and Forecasting* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-19-0249.1) · [Code](https://www.datacommons.psu.edu/commonswizard/MetadataDisplay.aspx?Dataset=6249) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60478/noaa_60478_DS1.pdf) · [Related software](https://github.com/NCAR/CM1) · [Evidence](https://repository.library.noaa.gov/view/noaa/60478) · [Evidence](https://api.crossref.org/works/10.1175%2Fwaf-d-19-0249.1) · [Evidence](https://doi.org/10.26208/my3d-x576) · [Evidence](https://github.com/NCAR/CM1/blob/38ea3449b33e9e8547419ef6959f2df8d1a75c63/docs/research_results.md#L415)

Crossref metadata. Study design, results and code execution remain unverified. Penn State Data Commons deposit of CM1 simulations and Python scripts for automated warnings on simulated storms.

---

<a id="ref-9880eb714368"></a>
**2020 · Constructing an Efficient Machine Learning Model for Tornado Prediction**

Fuad Aleskerov; Sergey Demin; Michael B. Richman; Sergey Shvydun; Theodore B. Trafalis; Vyacheslav Yakuba · *International Journal of Information Technology & Decision Making* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1142/s0219622020500261) · [arXiv](https://arxiv.org/abs/1806.05857) · [arXiv PDF](https://arxiv.org/pdf/1806.05857) · [Evidence](https://doi.org/10.2139/ssrn.3196968) · [Evidence](https://api.crossref.org/works/10.1142%2Fs0219622020500261)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-91891c32f93c"></a>
**2020 · EnSOMble Forecasting: Analyzing Simulated Supercell Environments from Convection-Allowing Models Using Self-Organizing Maps**

Burkely T. Gallo · *100th American Meteorological Society Annual Meeting* · `abstract` · `context` · `bibliographic`

[Meeting record](https://ams.confex.com/ams/2020Annual/webprogram/Paper367306.html) · [Evidence](https://openalex.org/W3032196933)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-fd30a77ca9bb"></a>
### 2020 · Forecasting Severe Weather with Random Forests

Aaron J. Hill; Gregory R. Herman; Russ S. Schumacher · *Monthly Weather Review · vol. 148 · no. 5 · pp. 2135–2161* · **journal** · `direct` · `annotated`

Fits national and regional ensembles and evaluates forecasts on later years against corresponding Storm Prediction Center outlooks.

利用 GEFS 历史回报资料训练全国和区域随机森林，在较晚年份检验预报。第 1 天单独预测龙卷、风和冰雹，第 1 至 3 天还评估综合强天气概率。

- **Method / input:** Random forests on ensemble reforecasts / GEFS reforecasts, including instability, inhibition and wind shear.
- **Target & horizon:** Day 1 tornado, wind and hail forecasts and days 1–3 severe-weather probabilities.
- **Reading caution:** The day-one tornado target is distinct from the longer-range combined hazard. The reforecast system and observation period constrain transfer.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/mwr-d-19-0344.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/55526/noaa_55526_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/55526)

Code availability: not verified in this snapshot.

---

<a id="ref-6b083f639454"></a>
**2020 · The Observed Relationship Between Pretornadic Mesocyclone Characteristics and Tornado Intensity with Machine Learning Applications**

Michael F. Sessa; Robert J. Trapp et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2020* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2020AGUFMA122.0005S/abstract) · [Evidence](https://openalex.org/W3199449294)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-a03d70ecd379"></a>
### 2020 · Unsupervised Severe Weather Detection Via Joint Representation Learning Over Textual and Weather Data

Athanasios Davvetas; Iraklis A. Klampanos · *Workshops of the 11th EETN Conference on Artificial Intelligence (SETN), CEUR Workshop Proceedings · vol. 2844 · pp. 83–87* · **conference** · `direct` · `annotated`

The authors augment weather features with text before clustering. Tornado outbreaks are one of three evaluation cases alongside floods and windstorms, which makes this an early multimodal comparison.

作者先联合学习文本与天气观测的特征，再用聚类识别强天气。论文把龙卷暴发、洪水和风暴大风作为三个案例，可用于考察早期多模态方法。

- **Method / input:** Unsupervised clustering in a jointly learned feature space / Textual information and weather observations.
- **Target & horizon:** Retrospective detection of three kinds of severe weather.
- **Reading caution:** Workshop paper. Three case studies provide limited evidence for generalization or event-level warning skill.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Open PDF](https://ceur-ws.org/Vol-2844/ainst7.pdf) · [arXiv](https://arxiv.org/abs/2005.07243) · [Code](https://github.com/davidath/severe-weather-detect) · [Evidence](https://github.com/davidath/severe-weather-dataset) · [Evidence](https://ceur-ws.org/Vol-2844/)

Code availability: author-linked release above.

---

<a id="ref-e5858abe368e"></a>
### 2020 · Using Machine Learning Techniques for Supercell Tornado Prediction with Environmental Sounding Data

Brice Coffer; Michaela Kubacki; Yixin Wen; Ting Zhang; Carlos A. Barajas; Matthias K. Gobbert · *University of Maryland, Baltimore County · HPCF–2020–18* · **report** · `direct` · `annotated`

The sample has 10,839 severe nontornadic cases, 7,743 F0–F1 cases and 1,612 F2–F5 cases. The report contrasts random forests and convolutional networks and examines resampling for class imbalance.

20,194 个超级单体样本中，10,839 个为未产龙卷的强风暴，7,743 个为 F0–F1 级，1,612 个为 F2–F5 级。作者比较随机森林和卷积神经网络，并测试重采样对类别不平衡的影响。

- **Method / input:** Random forests and convolutional neural networks / Rapid Update Cycle (RUC) environmental profiles for 20,194 supercell cases.
- **Target & horizon:** Pre-storm classification of right-moving supercells by tornado damage class.
- **Reading caution:** The unit is a supercell case. Accuracy over the entire sample can obscure errors in the smallest group. UMBC lists the Team 8 source code. No runs were reproduced.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.13016/m2izgp-yw55) · [Code](https://github.com/big-data-lab-umbc/cybertraining/tree/master/year-3-projects/team-8) · [Open PDF](https://userpages.umbc.edu/~gobbert/papers/CT2020Team8.pdf) · [Evidence](https://openalex.org/W3045538543) · [Evidence](https://cybertraining.umbc.edu/2020-program/) · [Evidence](https://github.com/big-data-lab-umbc/cybertraining/blob/2179fb771dcb69d4f302f693b30e057c366f6be1/year-3-projects/team-8/README.md) · [Evidence](https://github.com/big-data-lab-umbc/cybertraining/blob/2179fb771dcb69d4f302f693b30e057c366f6be1/year-3-projects/team-8/RandomForest/RF_model.py) · [Evidence](https://github.com/big-data-lab-umbc/cybertraining/blob/2179fb771dcb69d4f302f693b30e057c366f6be1/year-3-projects/team-8/CNN/cnn1D.py) · [Evidence](https://hpcf-files.umbc.edu/research/papers/CT2020Team8.pdf)

Code availability: author-linked release above.

---

<a id="ref-53f1bfe1ac53"></a>
### 2020 · Using statistical learning approaches to understand trends and variability of tornadoes across the continental United States

Niloufar Nouri · *CUNY Academic Works (City University of New York)* · **thesis** · `direct` · `annotated`

The thesis separates changes in reporting from climate variability. It compares how the same predictors relate to reported tornado frequency across US regions.

论文用分层贝叶斯模型分析各州的年度龙卷报告数，同时考虑人口密度、多普勒雷达部署和气候振荡。不同地区的报告趋势可能有不同成因。

- **Method / input:** Hierarchical Bayesian models with partial pooling across groups of states / Annual tornado reports, population, detection-system changes and climate indices.
- **Target & horizon:** Annual counts across US states from 1950 to 2018.
- **Reading caution:** The outcome is a report count that depends on observing practices. Interpret associations in light of that observation process.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://academicworks.cuny.edu/cc_etds_theses/940) · [Evidence](https://openalex.org/W3200901835)

Code availability: not verified in this snapshot.

---

<a id="ref-d72874ee5ff6"></a>
**2020 · What matters the most? Understanding individual tornado preparedness using machine learning**

Junghwa Choi; Scott Robinson; Romit Maulik; Wesley Wehde · *Natural Hazards* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s11069-020-04029-1) · [Open PDF](https://www.osti.gov/servlets/purl/1658916) · [Evidence](https://api.crossref.org/works/10.1007%2Fs11069-020-04029-1)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-553366c51982"></a>
**2019 · Classifying Convective Storms Using Machine Learning**

G. Eli Jergensen; Amy McGovern; Ryan Lagerquist; Travis Smith · *Weather and Forecasting · vol. 35 · no. 2 · pp. 537–559* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-19-0170.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60125/noaa_60125_DS1.pdf) · [Related software](https://github.com/gelijergensen/PermutationImportance) · [Evidence](https://repository.library.noaa.gov/view/noaa/60125)

Background research. Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-c290fc115ce2"></a>
**2019 · Quasi-Operational Testing of Real-Time Storm-Longevity Prediction via Machine Learning**

Amy McGovern; Christopher D. Karstens; Travis Smith; Ryan Lagerquist · *Weather and Forecasting · vol. 34 · no. 5 · pp. 1437–1451* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-18-0141.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60069/noaa_60069_DS1.pdf) · [Evidence](https://openalex.org/W2963292962)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-a38117b92bd2"></a>
**2019 · Using Machine Learning to Predict Tornadoes Based on Sounding and Reanalysis Data**

Maria Geogdzhayeva; Irina Repina et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2019* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2019AGUFM.A31O2785G/abstract) · [Code](https://github.com/geogdzh/tornado-ann) · [Evidence](https://openalex.org/W3164651093) · [Evidence](https://github.com/geogdzh/tornado-ann/blob/e0ce25b9e8e024f066e1e80d18c78a314c946c4b/README.md)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-6bc2a825d61a"></a>
**2019 · Weather Data Handlings for Tornado Recognition Using mHGN**

Benny Benyamin Nasution; Rahmat Widia Sembiring; Muhammad Syahruddin; Nursiah Mustari; Abdul Rahman Dalimunthe; Nisfan Bahri; Bertha br Ginting; Zulkifli Lubis · *IFIP Advances in Information and Communication Technology* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/978-3-030-18293-9_5) · [Open PDF](https://inria.hal.science/hal-02280323v1/file/467711_1_En_5_Chapter.pdf) · [Evidence](https://api.crossref.org/works/10.1007%2F978-3-030-18293-9_5)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-e0417c154637"></a>
**2018 · A machine learning informed algorithm for the identification of tornadic severe storms**

L. Munchak et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2018* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2018AGUFMIN13C0678M/abstract) · [Evidence](https://openalex.org/W2998938621)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-88bd923c6b1f"></a>
**2018 · A Research Framework for Supervised Image Classification For Tornado Chaos Phenomena**

W Wanayumini; O S Sitompul; M Zarlis; Saib Suwilo; A M H Pardede · *International Journal of Engineering & Technology* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.14419/ijet.v7i4.15.25254) · [Open PDF](https://engrxiv.org/preprint/download/367/933) · [Evidence](https://doi.org/10.31224/osf.io/g7vkb) · [Evidence](https://repository.una.ac.id/122/) · [Evidence](https://openalex.org/W3164159526) · [Evidence](https://api.crossref.org/works/10.14419%2Fijet.v7i4.15.25254)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-5d25b48d0d45"></a>
**2018 · APLIKASI JARINGAN SYARAF TIRUAN BACKPROPAGATION UNTUK MEMPREDIKSI KORBAN JIWA PADA KEJADIAN TORNADO DI AMERIKA SERIKAT (Studi Kasus: Data Tornado Di Amerika Serikat Tahun 2016)**

Nadya Amalia · *Universitas Islam Indonesia* · `thesis` · `direct` · `bibliographic`

[Primary source](https://dspace.uii.ac.id/handle/123456789/7811) · [Evidence](https://openalex.org/W3158526405)

Bibliographic metadata only. No independent assessment of methods or results.

---

<a id="ref-70535b8f7c2b"></a>
**2018 · Blending datasets through Machine Learning for Probabilistic Forecasts and Warnings of Hazardous Weather including Lightning, Hail, and Tornadoes**

Kristin M. Calhoun et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2018* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2018AGUFMNH24A..05C/abstract) · [Evidence](https://openalex.org/W3027112580)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-b1fb214f6600"></a>
### 2018 · Development of a Machine Learning-Based Tornado Detection Algorithm for the WSR-88D Network

Matthew C. Mahalik; K. L. Elmore; B. R. Smith · *29th Conference on Severe Local Storms* · **abstract** · `direct` · `annotated`

The prototype first locates rotation using velocity fields, then distinguishes tornadic from other rotation objects. This separates candidate generation from the classification decision.

原型系统先从单雷达速度场和方位切变找出旋转目标，再按切变直径、相邻距离库速度差等属性，用随机森林判断是否与龙卷相关。

- **Method / input:** Rotation candidate generation followed by random forest classification / Single-radar azimuthal shear, shear diameter, gate-to-gate velocity differences and related features.
- **Target & horizon:** Real-time classification of rotation objects.
- **Reading caution:** Classification is conditional on the initial rotation search. The presentation describes a prototype. Meeting abstract or presentation. A full proceedings paper was not established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://ams.confex.com/ams/29SLS/webprogram/Paper348679.html) · [Evidence](https://openalex.org/W2918030208)

Code availability: not verified in this snapshot.

---

<a id="ref-1ce00eb4fa14"></a>
**2018 · Forecasting Tornadoes with Machine Learning**

Michael J. Stroud; Daniel Q. Duffy; John H. Thompson et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2018* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2018AGUFMED13E0796S/abstract) · [Evidence](https://openalex.org/W3165915119)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-7779729436d3"></a>
**2018 · Simulating Tornado Probability and Tornado Wind Speed Based on Statistical Models**

Ariel E. Cohen; Joel B. Cohen; Richard L. Thompson; Bryan T. Smith · *Weather and Forecasting* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-17-0170.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/52892/noaa_52892_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/52892) · [Evidence](https://api.crossref.org/works/10.1175%2Fwaf-d-17-0170.1)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-895783a85074"></a>
### 2018 · Tornado Path Prediction Using Data Driven Techniques

Madiha Ahmed · *University of Illinois Chicago* · **thesis** · `direct` · `annotated`

The thesis compares two ways of extending a tornado track. Updating from earlier observations reduces the reported position error compared with repeatedly using model predictions.

论文以 2013 年埃尔里诺龙卷为例，按 1 分钟和 2 分钟间隔外推位置。作者比较了连续使用预测位置和每步用观测位置更新两种做法。

- **Method / input:** Iterative location prediction versus updates from observed positions / One- and two-minute position sequences for the 31 May 2013 El Reno tornado.
- **Target & horizon:** Short-step track positions during a single tornado.
- **Reading caution:** This is a single-event trajectory study. The sampling interval alone does not measure operational warning lead time.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://indigo.uic.edu/articles/thesis/Tornado_Path_Prediction_Using_Data_Driven_Techniques/10954805) · [Evidence](https://api.figshare.com/v2/articles/10954805) · [Evidence](https://openalex.org/W3004027326)

Code availability: not verified in this snapshot.

---

<a id="ref-27a30d06b742"></a>
### 2018 · Using Random Forests to Assess Environmental Modulation of Mesocyclone Intensity in the NSSL Experimental Warn-on-Forecast System for Ensembles

Patrick S. Skinner; C. K. Potvin; D. M. Wheatley; K. H. Knopfmeier; L. J. Wicker · *98th American Meteorological Society Annual Meeting* · **abstract** · `context` · `annotated`

The authors pair simulated storms with observed radar objects. Their proposed feature analysis focuses on which upstream conditions accompany strong rotation and better matches.

研究先在时间和空间上匹配集合预报与雷达观测中的风暴，再用随机森林分析入流环境对模拟中气旋强度及匹配结果的影响。

- **Method / input:** Object matching and proposed random forest importance analysis / NEWS-e ensemble thunderstorm tracks, inflow environments and Doppler radar objects.
- **Target & horizon:** Environmental modulation of simulated mesocyclone intensity and forecast matches.
- **Reading caution:** The targets are simulated rotation and storm matches. The abstract does not establish tornado occurrence skill. Meeting abstract or presentation. A full proceedings paper was not established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://ams.confex.com/ams/98Annual/webprogram/Paper334650.html) · [Evidence](https://openalex.org/W2786124377)

Code availability: not verified in this snapshot.

---

<a id="ref-9e800a83720c"></a>
**2017 · Large-Scale Machine Learning in the Earth Sciences**

Ashok N. Srivastava; Ramakrishna Nemani; Karsten Steinhaeuser (eds.) · *Chapman & Hall/CRC* · `book` · `direct` · `bibliographic`

[DOI](https://doi.org/10.4324/9781315371740) · [Evidence](https://openalex.org/W2753575503)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-a38a5259ef59"></a>
**2017 · Machine Learning for Real-Time Prediction of Damaging Straight-Line Convective Wind**

Ryan Lagerquist; Amy McGovern; Travis Smith · *Weather and Forecasting · vol. 32 · no. 6 · pp. 2175–2193* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-17-0038.1) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/waf-d-17-0038.1.pdf) · [Evidence](https://journals.ametsoc.org/doi/10.1175/WAF-D-17-0038.1)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-5432634ee24c"></a>
**2017 · Using Large-Scale Machine Learning to Improve Our Understanding of the Formation of Tornadoes**

Amy McGovern; Corey Potvin; Rodger A. Brown · *Large-Scale Machine Learning in the Earth Sciences* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.4324/9781315371740-6) · [Evidence](https://api.crossref.org/works/10.4324%2F9781315371740-6) · [Evidence](https://doi.org/10.1201/9781315371740-7)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-cbc1af5ce80d"></a>
### 2016 · Data Mining Tornadogenesis Precursors

Greg Foss; Amy McGovern; Corey Potvin; Greg Abram; Anne Bowen; Neena Hulkoti; Arnav Kaul · *Eurographics* · **conference** · `direct` · `annotated`

Uses three-dimensional views of updrafts, downdrafts, cold pools and vorticity to define storm features for data mining.

借助三维可视化观察模拟超级单体的上升气流、下沉气流、冷池和强涡度区，为挖掘龙卷生成前兆定义风暴特征。

- **Method / input:** 3D visualization and storm-object extraction / Simulated supercell flow fields.
- **Target & horizon:** Candidate precursors to tornadogenesis.
- **Reading caution:** Metadata and topic checked. Results and code execution remain unverified.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.2312/pgv.20161186) · [Open PDF](https://diglib.eg.org/bitstreams/556acc60-6d4a-4d7e-9f77-39760ddd2f2e/download) · [Evidence](https://diglib.eg.org/items/eef8ea41-d11d-49ac-879d-280e3e5c7ed7) · [Evidence](https://diglib.eg.org/handle/10.2312/pgv20161186) · [Evidence](https://openalex.org/W2411851644)

Code availability: not verified in this snapshot.

---

<a id="ref-1180ec8167cc"></a>
**2016 · Predicting the Climatology of Tornado Occurrences in North America with a Bayesian Hierarchical Modeling Framework**

Vincent Y. S. Cheng; George B. Arhonditsis; David M. L. Sills; William A. Gough; Heather Auld · *Journal of Climate* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1175/jcli-d-15-0404.1) · [Evidence](https://api.crossref.org/works/10.1175%2Fjcli-d-15-0404.1)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-c276a546b37c"></a>
**2016 · Self-Organizing Maps: Probing Spatial Patterns in Tornadic Near-Storm Environments**

Alexandra Anderson-Frey; Y. Richardson; A. R. Dean; R. L. Thompson; B. T. Smith · *28th Conference on Severe Local Storms* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ams.confex.com/ams/28SLS/webprogram/Paper301665.html) · [Evidence](https://openalex.org/W2790916390)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-51edc1e7a172"></a>
**2016 · The Statistical Severe Convective Risk Assessment Model**

John A. Hart; Ariel E. Cohen · *Weather and Forecasting · vol. 31 · no. 5 · pp. 1697–1714* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1175/waf-d-16-0004.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/53371/noaa_53371_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/53371)

Bibliographic metadata only. Methods and results have not been independently evaluated.

---

<a id="ref-442e5dba2008"></a>
### 2016 · Time series forecasting and data mining of tornadoes in the United States

Chirag Subramanian · *Digital Repository Service (Northeastern University)* · **thesis** · `direct` · `annotated`

The thesis separates Oklahoma time-series forecasts from statistical modeling of property losses across the United States.

分别研究俄克拉何马州的龙卷月尺度时间序列预测与全美龙卷财产损失的多变量建模。

- **Method / input:** Time-series forecasting and multivariate analysis / Historical tornado occurrence, path and loss records.
- **Target & horizon:** Monthly tornado characteristics and property losses.
- **Reading caution:** Metadata and topic checked. Results and code execution remain unverified. The author project describes the thesis objectives. Only the README was visible at review.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.17760/d20239505) · [Research materials](https://github.com/DataScientist248/Master-s-Thesis---Time-Series-Forecasting-and-Data-Mining-of-Tornadoes)

Code availability: not verified in this snapshot.

---

<a id="ref-e73cacc122b1"></a>
**2016 · Tornado Detection with Kernel-Based Classifiers from WSR-88D Radar Data**

Theodore B. Trafali̇s; Budi Santosa; Michael B. Richman et al. (author metadata incomplete) · *Dynamics of Disasters—Key Concepts, Models, Algorithms, and Insights · pp. 329–344* · `chapter` · `direct` · `bibliographic`

[Primary source](https://link.springer.com/book/10.1007/978-3-319-43709-5) · [Evidence](https://openalex.org/W2571846882)

Identifier from source metadata without a confirmed usable target: 10.1007/978-3-319-43709-5_16. Link opens the collected volume.

---

<a id="ref-969e0e9a1a59"></a>
**2016 · Tornadoes and related damage costs: statistical modelling with a semi-Markov approach**

Guglielmo D’Amico; Raimondo Manca; Chiara Corini; Filippo Petroni; Flavio Prattico · *Geomatics, Natural Hazards and Risk* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1080/19475705.2015.1124462) · [arXiv](https://arxiv.org/abs/1503.05127) · [arXiv PDF](https://arxiv.org/pdf/1503.05127) · [Evidence](https://api.crossref.org/works/10.1080%2F19475705.2015.1124462)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-15069eb2066d"></a>
**2015 · A Bayesian modelling framework for tornado occurrences in North America**

Vincent Y.S. Cheng; George B. Arhonditsis; David M.L. Sills; William A. Gough; Heather Auld · *Nature Communications* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1038/ncomms7599) · [Evidence](https://doi.org/10.1038/ncomms8457) · [Evidence](https://api.crossref.org/works/10.1038%2Fncomms7599)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-6699f3cc7ea5"></a>
**2015 · Applications of Data Mining to Predict Mesoscale Weather Events (Tornadoes and Cloudbursts)**

Gurbrinder Kaur · *International Journal of Computer Engineering & Technology · vol. 6 · no. 7 · pp. 20–26* · `journal` · `direct` · `bibliographic`

[Open PDF](https://iaeme.com/MasterAdmin/Journal_uploads/IJCET/VOLUME_6_ISSUE_7/IJCET_06_07_003.pdf) · [Evidence](https://openalex.org/W2556615359)

Bibliographic metadata only. No independent assessment of methods or results.

---

<a id="wang2015"></a>
### 2015 · Novel Tornado Detection Using an Adaptive Neuro-Fuzzy System with S-Band Polarimetric Weather Radar

Yadong Wang; Tian-You Yu · *Journal of Atmospheric and Oceanic Technology* · **journal** · `direct` · `annotated`

A bridge between expert-style fuzzy rules and trainable models.

连接专家模糊规则与可学习模型，补齐传统规则到深度学习之间的研究谱系。

- **Method / input:** Adaptive neuro-fuzzy system / S-band polarimetric radar.
- **Target & horizon:** Tornado detection.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://journals.ametsoc.org/view/journals/atot/32/2/jtech-d-14-00096_1.xml) · [DOI](https://doi.org/10.1175/JTECH-D-14-00096.1)

Code availability: not verified in this snapshot.

---

<a id="ref-86b1adde7aeb"></a>
**2014 · Automatic Recognition of Supercells Thunderstorms in Numerical Weather Data**

Thibault Lucidarme · *University of Oklahoma* · `thesis` · `context` · `bibliographic`

[Primary source](https://mcgovern-fagg.org/idea_html/theses/tlucidarme/) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/tlucidarme_thesis_2014.pdf)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-2b11d8ed2963"></a>
**2014 · Enhancing understanding and improving prediction of severe weather through spatiotemporal relational learning**

Amy McGovern; David J. Gagne; John K. Williams; Rodger A. Brown; Jeffrey B. Basara · *Machine Learning · vol. 95 · no. 1 · pp. 27–50* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s10994-013-5343-x) · [Evidence](https://openalex.org/W2071932996) · [Evidence](https://pubmed.ncbi.nlm.nih.gov/26549932/)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-009dd26ba783"></a>
**2014 · Machine-learning classifiers for imbalanced tornado data**

Theodore B. Trafalis; Indra Adrianto; Michael B. Richman; S. Lakshmivarahan · *Computational Management Science* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s10287-013-0174-6) · [Evidence](https://api.crossref.org/works/10.1007%2Fs10287-013-0174-6)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-29471c0875ed"></a>
### 2014 · Multinomial Logistic Regression Model for Predicting Tornado Intensity Based on Path Length and Width

Caleb Michael Akers; Nathaniel John Smith; Naima Shifa · *World Environment · vol. 4 · no. 2 · pp. 61–66* · **journal** · `direct` · `annotated`

The model estimates how the distribution of Fujita ratings changes with reported track geometry. It provides a statistical baseline for retrospective intensity classification.

模型根据已报告的路径长度和宽度估算藤田等级 F1 至 F5 的相对可能性，可用作灾后强度分类的统计基线。

- **Method / input:** Multinomial logistic regression / Reported damage-path length and width.
- **Target & horizon:** Conditional odds of F1 through F5 damage ratings.
- **Reading caution:** The dimensions describe a measured path. They cannot be assumed available before the event. Identifier from source metadata without a confirmed usable target: 10.5923/j.env.20140402.02.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://article.sapub.org/pdf/10.5923.j.env.20140402.02.pdf) · [Evidence](https://openalex.org/W117149313)

Code availability: not verified in this snapshot.

---

<a id="ref-86782084b8d6"></a>
**2014 · Objective classification of supercell environments using multivariate self-organizing maps for research and forecasting**

Christopher J. Nowotarski · *AMS Conference on Severe Local Storms* · `abstract` · `context` · `bibliographic`

[Meeting record](https://ams.confex.com/ams/27SLS/webprogram/Paper254697.html) · [Evidence](https://openalex.org/W2884406726)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-8b3dfdf103b5"></a>
### 2013 · Applications of Data Mining to Supercell Tornadogenesis

Brittany Anne Dahl; B. T. Katona; B. Pirtle; A. McGovern; R. A. Brown; L. J. Wicker · *93rd American Meteorological Society Annual Meeting* · **abstract** · `direct` · `annotated`

The authors outline a way to search across many simulated storms for conditions associated with strong, long-lived vortices. This is an early proposal for using simulations to study tornadogenesis.

研究用不同探空廓线驱动 CM1 超级单体模拟，计划从多组试验中寻找环境条件与涡旋强度、持续时间之间的联系。

- **Method / input:** Exploratory data mining of simulated storms / CM1 supercell simulations initialized with different soundings.
- **Target & horizon:** Relations between sounding characteristics, vortex strength and duration.
- **Reading caution:** The abstract describes a planned analysis of simulated vortices. Observed-event warning performance is outside its scope. Meeting abstract or presentation. A full proceedings paper was not established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://ams.confex.com/ams/93Annual/webprogram/Paper223459.html) · [Evidence](https://openalex.org/W2792931150)

Code availability: not verified in this snapshot.

---

<a id="ref-66061ff7af0c"></a>
**2013 · Enhanced spatiotemporal relational probability trees and forests**

Amy McGovern; Nathaniel Troutman; Rodger A. Brown; John K. Williams; Jennifer Abernethy · *Data Mining and Knowledge Discovery · vol. 26 · no. 2 · pp. 398–433* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s10618-012-0261-2)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-e95a1c24bc44"></a>
**2013 · On the identification of synoptic-scale controls associated with the presence or absence of tornado outbreaks**

Chad Shafer; Charles Doswell; Lance Leslie; Michael Richman; Andrew Mercer; Mason Rowell; Stacey Hitchcock · *7th European Conference on Severe Storms · ECSS 2013 · 109* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://www.essl.org/ECSS/2013/programme/abstracts/papers.html#A109) · [Presentation materials](https://www.essl.org/ECSS/2013/programme/presentations/109.pdf)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-4e8f70dab385"></a>
### 2013 · Using self-organizing maps to classify supercell proximity soundings from the rapid update cycle.

Christopher Nowotarski; Anders Jensen · *7th European Conference on Severe Storms · ECSS 2013 · 51* · **abstract** · `direct` · `annotated`

The authors group vertical profiles by their shape and examine how the frequency of tornado-producing storms varies among clusters. They consider weak and significant tornadic supercells separately.

作者用自组织映射对 1,185 份邻近探空廓线聚类，再比较不同类别中弱龙卷、显著龙卷及其他风暴的分布。

- **Method / input:** Self-organizing maps of atmospheric profiles / 1,185 Rapid Update Cycle proximity soundings.
- **Target & horizon:** Classify environments by observed storm type.
- **Reading caution:** Conference abstract on environmental classification. No fixed warning lead time is established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://www.essl.org/ECSS/2013/programme/abstracts/papers.html#A51)

Code availability: not verified in this snapshot.

---

<a id="ref-627326f2557e"></a>
**2011 · Identification of severe weather outbreaks using kernel principal component analysis**

Andrew E. Mercer; Michael B. Richman; Lance M. Leslie · *Procedia Computer Science · vol. 6 · pp. 231–236* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1016/j.procs.2011.08.043) · [Evidence](https://openalex.org/W2042450400)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-709c97a120bd"></a>
**2011 · Identifying predictive multi-dimensional time series motifs: an application to severe weather prediction**

Amy McGovern; Derek H. Rosendahl; Rodger A. Brown; Kelvin K. Droegemeier · *Data Mining and Knowledge Discovery · vol. 22 · no. 1-2 · pp. 232–258* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s10618-010-0193-7) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/mcgovern_dmkd2011.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-c825a87276bf"></a>
**2011 · Linear classification tikhonov regularization knowledge-based support vector machine for tornado forecasting**

Theodore B. Trafalis; Olutayo O. Oladunni; Michael B. Richman · *Computational Management Science* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/s10287-009-0120-9) · [Evidence](https://api.crossref.org/works/10.1007%2Fs10287-009-0120-9)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-93c1da5dc689"></a>
**2011 · Plenary lecture 3: new developments of kernel methods in weather prediction and applications**

Theodore B. Trafalis · *Annual Conference on Computers* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://dl.acm.org/citation.cfm?id=2028299.2028305) · [Evidence](https://openalex.org/W194146033)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-1fbf3f87fa41"></a>
### 2011 · Using spatiotemporal relational random forests to improve our understanding of severe weather processes

Amy McGovern; David John Gagne; Nathaniel Troutman; Rodger A. Brown; Jeffrey Basara; John K. Williams · *Statistical Analysis and Data Mining: The ASA Data Science Journal · vol. 4 · no. 4 · pp. 407–429* · **journal** · `direct` · `annotated`

The model learns relationships among evolving weather objects. The paper examines formation near strong fronts alongside separate turbulence and drought applications.

作者把位置、属性和对象之间随时间变化的关系引入随机森林。论文的三个应用中，龙卷部分研究强锋区附近的生成条件，另两个研究湍流和干旱。

- **Method / input:** Spatiotemporal relational random forests / Severe weather data with evolving locations and relationships.
- **Target & horizon:** Tornadogenesis near strong fronts, among three applications.
- **Reading caution:** The three applications have distinct targets. Results from other domains cannot be assigned to the tornado case.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1002/sam.10128) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/mcgovern_sadm2011.pdf) · [Evidence](https://openalex.org/W1999317054)

Code availability: not verified in this snapshot.

---

<a id="ref-b73b577215f9"></a>
**2011 · Using the Spatial Coverage of Favorable Severe Weather Parameters in Forecasts of Severe Convection**

Chad M. Shafer; Charles A. Doswell; Michael B. Richman; Lance M. Leslie; Andrew E. Mercer · *6th European Conference on Severe Storms · ECSS 2011 · 109* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://www.essl.org/ECSS/2011/programme/abstracts/papers.html#A109) · [Presentation materials](https://www.essl.org/ECSS/2011/programme/abstracts/109.pdf)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-097b1e8b393c"></a>
**2010 · Enhanced Spatiotemporal Relational Probability Trees and Forests**

Nathaniel Troutman · *University of Oklahoma* · `thesis` · `direct` · `bibliographic`

[Primary source](https://mcgovern-fagg.org/idea_html/theses/ntroutman/) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/ntroutman_thesis.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-dbdeeb899b64"></a>
**2010 · Machine Learning Techniques for Imbalanced Data: An Application for Tornado Detection**

Indra Adrianto; Michael B. Richman; Theodore B. Trafalis · *Intelligent Engineering Systems through Artificial Neural Networks, Volume 20* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1115/1.859599.paper63) · [Evidence](https://api.crossref.org/works/10.1115%2F1.859599.paper63) · [Evidence](https://openalex.org/W238739458)

Crossref + OpenAlex metadata. Study design, results and code execution remain unverified.

---

<a id="ref-1b8d8bcfea81"></a>
**2010 · Simultaneous analysis of impacts of human abundance and quasi-cyclic climate conditions in tornado counts with hierarchical Bayesian models**

Christopher J. Anderson; C. K. Wikle; A. Arab · *25th Conference on Severe Local Storms (11 - 14 October 2010)* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ams.confex.com/ams/25SLS/webprogram/Paper175829.html) · [Evidence](https://openalex.org/W2785373109)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-7fef4afc6f11"></a>
**2010 · Understanding Severe Weather Processes through Spatiotemporal Relational Random Forests**

Amy McGovern; Timothy Supinie; David John Gagne II; Nathaniel Troutman; Matthew Collier; Rodger A. Brown; Jeffrey Basara; John K. Williams · *Conference on Intelligent Data Understanding (CIDU)* · `conference` · `direct` · `bibliographic`

[Open PDF](https://mcgovern-fagg.org/idea_html/pubs/mcgovern_cidu2010.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-f78b8bf897a3"></a>
**2009 · Classification of Convective Areas Using Decision Trees**

David John Gagne II; Amy McGovern; Jerry Brotzge · *Journal of Atmospheric and Oceanic Technology · vol. 26 · no. 7 · pp. 1341–1353* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/2008jtecha1205.1) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/AMS_1341Gagne_EP.pdf)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-3403ebeab183"></a>
### 2009 · On the use of support vector machines to evaluate the capability of the WRF to discriminate tornadic and nontornadic outbreaks

Chad M. Shafer; L. M. Leslie; M. Richman; C. A. Doswell III · *23rd Conference on Weather Analysis and Forecasting/19th Conference on Numerical Weather Prediction (1-5 June 2009)* · **abstract** · `direct` · `annotated`

The study tests whether model-derived synoptic and mesoscale fields discriminate two types of severe-weather outbreaks. It evaluates predictors at several forecast ranges.

研究选取 50 次龙卷爆发和 50 次以非龙卷天气为主的强对流过程，用 WRF 环境变量、主成分分析与支持向量机区分两类过程，预报时效为 1 至 3 天。

- **Method / input:** Principal component analysis and support vector classification with resampled evaluation / WRF diagnostics for 50 tornadic and 50 predominantly nontornadic outbreaks.
- **Target & horizon:** Outbreak type at one, two and three days.
- **Reading caution:** The target is the type of outbreak. WRF does not directly resolve individual tornadoes in this experiment. Meeting abstract or presentation. A full proceedings paper was not established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://ams.confex.com/ams/23WAF19NWP/webprogram/Paper152762.html) · [Evidence](https://openalex.org/W2804912430)

Code availability: not verified in this snapshot.

---

<a id="ref-53dfe6a2b984"></a>
**2009 · Spatiotemporal Relational Random Forests**

Timothy A. Supinie; Amy McGovern; John Williams; Jennifer Abernethy · *2009 IEEE International Conference on Data Mining Workshops · pp. 630–635* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/icdmw.2009.89) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/supinie_etal_icdm2009.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="adrianto2009"></a>
### 2009 · Support vector machines for spatiotemporal tornado prediction

Indra Adrianto; Theodore B. Trafalis; Valliappa Lakshmanan · *International Journal of General Systems* · **journal** · `direct` · `annotated`

Applies support vector machines to spatiotemporal tornado prediction, providing a classical alternative to neural-network classifiers.

将支持向量机用于龙卷时空预测，为神经网络以外的传统机器学习方法提供代表文献。

- **Method / input:** Support vector machines / Spatiotemporal Doppler-radar-derived predictors.
- **Target & horizon:** Tornado probability classification in space and time.
- **Reading caution:** Check the exact event window and data split in the primary paper before comparing scores. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[DOI](https://doi.org/10.1080/03081070601068629) · [Evidence](https://api.crossref.org/works/10.1080%2F03081070601068629)

Code availability: not verified in this snapshot.

---

<a id="ref-b355974a7895"></a>
**2009 · Towards a power law distribution of tornadoes and cyclones and the relation to the Gutenberg-Richter law of earthquakes**

Lisa Schielicke; Peter Névir · *5th European Conference on Severe Storms · ECSS 2009 · P01-05* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://www.essl.org/ECSS/2009/preprints/P01-05-schielicke.pdf)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="ref-189b9ff514e1"></a>
**2008 · Active Learning with Kernel Machines for Tornado Detection**

Indra Adrianto; Michael Richman; Theodore Trafalis · *Intelligent Engineering Systems through Artificial Neural Networks Volume 18* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1115/1.802823.paper17) · [Evidence](https://api.crossref.org/works/10.1115%2F1.802823.paper17) · [Evidence](https://openalex.org/W2218481567) · [Evidence](https://ou.edu/oscer/research/publications)

Crossref + OpenAlex metadata. Study design, results and code execution remain unverified. The University of Oklahoma bibliography dates the chapter to 2008. OpenAlex assigns 2010 to the DOI record.

---

<a id="ref-f55fe27e027c"></a>
**2008 · Identifying Precursors to Strong Low-Level Rotation within Numerically Simulated Supercell Thunderstorms: A Data Mining Approach**

Derek Harold Rosendahl · *University of Oklahoma* · `thesis` · `direct` · `bibliographic`

[Primary source](https://mcgovern-fagg.org/idea_html/theses/drosendahl/) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/drosendahl_thesis.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-059bee62efcb"></a>
**2008 · Spatiotemporal Relational Probability Trees: An Introduction**

Amy McGovern; Nathan C. Hiers; Matthew Collier; David J. Gagne II; Rodger A. Brown · *2008 Eighth IEEE International Conference on Data Mining · pp. 935–940* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/icdm.2008.134) · [Open PDF](https://mcgovern-fagg.org/idea_html/pubs/McGovern_etal_ICDM2008.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-5620a64e5821"></a>
**2008 · The utility of severe weather parameters in the discrimination of tornadic and nontornadic outbreaks when analyzing reanalysis data: Emphasis on support vector machines**

Chad M. Shafer; A. E. Mercer; C. A. Doswell III; M. Richman; L. M. Leslie · *24th Conference on Severe Local Storms (27–31 October 2008)* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ams.confex.com/ams/24SLS/webprogram/Paper141878.html) · [Evidence](https://openalex.org/W2801202136)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="wang2008"></a>
### 2008 · Tornado Detection Using a Neuro–Fuzzy System to Integrate Shear and Spectral Signatures

Yadong Wang; Tian-You Yu; Mark Yeary; Alan Shapiro; Shamim Nemati; Michael Foster; David L. Andra Jr.; Michael Jain · *Journal of Atmospheric and Oceanic Technology* · **journal** · `direct` · `annotated`

Combines shear and spectral evidence through fuzzy membership functions refined by neural training.

用神经训练调整模糊隶属函数，综合多普勒切变和频谱特征识别龙卷，补入深度学习之前的混合学习方法。

- **Method / input:** Neuro-fuzzy tornado detection / Doppler shear and spectral descriptors.
- **Target & horizon:** Detection in the observed radar data.
- **Reading caution:** Evaluation on a small set of outbreaks does not establish nationwide operational performance. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[DOI](https://doi.org/10.1175/2007jtecha1022.1) · [Evidence](https://api.crossref.org/works/10.1175%2F2007jtecha1022.1)

Code availability: not verified in this snapshot.

---

<a id="ref-6b96afe8e9e8"></a>
**2007 · Active Learning with Support Vector Machines for Tornado Prediction**

Theodore B. Trafalis; Indra Adrianto; Michael B. Richman · *Lecture Notes in Computer Science* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/978-3-540-72584-8_148) · [Evidence](https://api.crossref.org/works/10.1007%2F978-3-540-72584-8_148)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-48b81a07c575"></a>
**2007 · Anticipating the Formation of Tornadoes through Data Mining**

Amy McGovern; Derek H. Rosendahl; Adrianna Kruger; Meredith G. Beaton; Rodger A. Brown; Kelvin K. Droegemeier · *5th Conference on Artificial Intelligence and Its Applications to Environmental Sciences · 4.3A · 19 pp.* · `conference` · `direct` · `bibliographic`

[Open PDF](https://mcgovern-fagg.org/idea_html/pubs/mcgovern_ams2007.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="lakshmanan2007"></a>
### 2007 · Creating spatio-temporal tornado probability forecasts using fuzzy logic and motion variability

Valliappa Lakshmanan; Kiel L. Ortega; Travis M. Smith · *AMS Fifth Conference on Artificial Intelligence Applications to Environmental Science* · **conference** · `direct` · `annotated`

Combines candidate-region motion uncertainty with fuzzy tornado potential to construct a spatiotemporal probability field.

将候选区域的运动不确定性与模糊逻辑龙卷潜势结合，构建未来时间窗的时空概率场。

- **Method / input:** Fuzzy logic and motion-uncertainty modeling / Radar low-level shear, reflectivity and storm-motion estimates.
- **Target & horizon:** Spatial tornado probability at a future time window.
- **Reading caution:** The conference abstract explicitly says the proposed neural probability training had not yet been developed. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://ams.confex.com/ams/87ANNUAL/techprogram/paper_119456.htm)

Code availability: not verified in this snapshot.

---

<a id="ref-9980dd5c6295"></a>
**2007 · Feature Selection with Support Vector Machines Applied on Tornado Detection**

Budi Santosa · *IPTEK The Journal for Technology and Science · vol. 18 · no. 1* · `journal` · `direct` · `bibliographic`

[Primary source](https://iptek.its.ac.id/index.php/jts/article/view/178) · [DOI](https://doi.org/10.12962/j20882033.v18i1.178) · [Evidence](https://iptek.its.ac.id/index.php/jts/article/download/178/158) · [Evidence](https://doi.org/10.12962/j20882033.v18i1.5938) · [Evidence](https://api.crossref.org/works/10.12962%2Fj20882033.v18i1.5938)

The original IPTEK issue gives volume 18, no. 1 (2007). The later registration had been indexed as 2025. Keep the original DOI and year.

---

<a id="ref-6b1475d5311c"></a>
### 2007 · Spectral Signature Classification Using A Support Vector Classifier For Real-Time Instrumentation

S. Nemati; M. Yeary; T.-Y. Yu; Y. Wang; Y. Zhai; A. H. Fagg · *2007 IEEE Instrumentation & Measurement Technology Conference IMTC 2007 · pp. 1–4* · **conference** · `direct` · `annotated`

The authors extract Doppler spectra and eigenvalue information from radar time series before classifying vortex signatures with a support vector machine.

研究从 WSR-88D 一级时间序列中提取多普勒谱和特征值信息，再用支持向量机识别龙卷涡旋信号，便于与后来的雷达图像分类方法对照。

- **Method / input:** Support vector machine with spectral and eigenvalue features / WSR-88D Level I time series from the NSSL research radar.
- **Target & horizon:** Tornadic vortex signature classification.
- **Reading caution:** The classification unit is a radar signature. It requires separate validation against tornado reports.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1109/imtc.2007.379046) · [Evidence](https://openalex.org/W2126053767)

Code availability: not verified in this snapshot.

---

<a id="ref-0fdde4110a2d"></a>
**2007 · Tornadic Time-Series Detection Using Eigen Analysis and a Machine Intelligence-Based Approach**

M. Yeary; S. Nemati; T.-Y. Yu; Y. Wang · *IEEE Geoscience and Remote Sensing Letters* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/lgrs.2007.895677) · [Evidence](https://api.crossref.org/works/10.1109%2Flgrs.2007.895677)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-e05ea95a380d"></a>
**2006 · A Technique for Creating Probabilistic Spatio-Temporal Forecasts**

V. Lakshmanan; Kiel Ortega · *Advances in Pattern Recognition · pp. 26–32* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1142/9789812772381_0003) · [Evidence](https://openalex.org/W2036723845)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-0d3f695bc085"></a>
**2006 · Detection of Tornados Using an Incremental Revised Support Vector Machine with Filters**

Hyung-Jin Son; Theodore B. Trafalis · *Lecture Notes in Computer Science* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/11758532_67) · [Evidence](https://api.crossref.org/works/10.1007%2F11758532_67)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-d3eae624e704"></a>
**2006 · Learning networks for tornado detection**

Theodore B. Trafalis; Budi Santosa; Michael B. Richman · *International Journal of General Systems* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1080/03081070500502850) · [Evidence](https://api.crossref.org/works/10.1080%2F03081070500502850)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-9afea5f54f01"></a>
**2006 · Open Problem: Dynamic Relational Models for Improved Hazardous Weather Prediction**

Amy McGovern; Adrianna Kruger; Derek Rosendahl; Kelvin Droegemeier · *Workshop on Statistical Relational Learning, Pittsburgh* · `conference` · `direct` · `bibliographic`

[Open PDF](https://mcgovern-fagg.org/idea_html/pubs/McGovernEtAlSRL2006.pdf)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-e6b87d34a45d"></a>
**2005 · A spatiotemporal approach to tornado prediction**

V. Lakshmanan; I. Adrianto; T. Smith; G. Stumpf · *Proceedings. 2005 IEEE International Joint Conference on Neural Networks, 2005.* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/ijcnn.2005.1556125) · [Evidence](https://api.crossref.org/works/10.1109%2Fijcnn.2005.1556125) · [Evidence](https://openalex.org/W1561631686)

Crossref + OpenAlex metadata. Study design, results and code execution remain unverified. Publication year from OpenAlex.

---

<a id="ref-ada2f0d3acdf"></a>
**2005 · Determination of the optimal batch size in incremental approaches: an application to tornado detection**

Hyung-Jin Son; T.B. Trafalis; M.B. Richman · *Proceedings. 2005 IEEE International Joint Conference on Neural Networks, 2005.* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/ijcnn.2005.1556352) · [Evidence](https://api.crossref.org/works/10.1109%2Fijcnn.2005.1556352) · [Evidence](https://openalex.org/W1597503112)

Crossref + OpenAlex metadata. Study design, results and code execution remain unverified. Publication year from OpenAlex.

---

<a id="ref-32f58c97356d"></a>
### 2005 · Feature selection of radar-derived attributes with linear programming support vector machines

T. B. Trafalis; B. Santosa; T. B. Richman · *WSEAS International Conference on Computers* · **conference** · `direct` · `annotated`

The authors use a sparse support vector machine to select attributes from a mesocyclone detector and discuss hits, false alarms, bias and Heidke skill.

作者用带 L1 约束的支持向量机选择中气旋检测算法输出的特征，研究如何区分不同环流。评价同时考虑检出、误报、偏差和 Heidke 技巧评分。

- **Method / input:** L1 linear-programming support vector machine / Circulation attributes from radar mesocyclone detection.
- **Target & horizon:** Selecting radar features for tornadic circulation discrimination.
- **Reading caution:** Check the circulation labels and timing in the source before interpreting a classification result as a forecast.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://www.wseas.us/e-library/conferences/2005athens/cscc/iccomp/papers.htm) · [Evidence](https://openalex.org/W38828122) · [Evidence](https://www.wseas.us/e-library/conferences/2005athens/cscc/papers/497-738.doc)

Code availability: not verified in this snapshot.

---

<a id="ref-b2e87940d0c7"></a>
### 2005 · Learning networks for tornado forecasting: a Bayesian perspective

Theodore B. Trafalis; Budi Santosa; Michael B. Richman · *Data Mining VI · vol. 35* · **conference** · `direct` · `annotated`

The paper compares conventional neural and kernel classifiers with Bayesian variants on the same radar-based forecasting problem. It provides an early baseline for uncertainty-aware learning.

论文把雷达速度特征和月份作为输入，对照神经网络、支持向量机及其贝叶斯版本，展示早期龙卷发生分类中的模型比较。

- **Method / input:** Neural networks, support vector machines and Bayesian variants / Radar-derived velocity predictors and calendar month.
- **Target & horizon:** Tornado occurrence classification.
- **Reading caution:** Compare the event definition and evaluation protocol before using these results as a modern benchmark. Identifier from source metadata without a confirmed usable target: 10.2495/DATA050011.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Open PDF](https://www.witpress.com/Secure/elibrary/papers/DATA05/DATA05001FU.pdf) · [Evidence](https://openalex.org/W2211188216)

Code availability: not verified in this snapshot.

---

<a id="ref-8bde6cc15414"></a>
### 2005 · Tornado detection using a neuro-fuzzy method

Yadong Wang; T. Y. Yu; M. Yeary; A. Shapiro; D. S. Zrnic; M. Foster; D. L. Andra Jr. · *32nd Conference on Radar Meteorology/11th Conference on Mesoscale Processes* · **conference** · `direct` · `annotated`

Wang and colleagues use spectral shape as an additional clue when radar sampling smooths the velocity gradient of a small or distant vortex. They compare detections with the existing radar algorithm.

雷达波束较宽时，小尺度或远距离涡旋的速度切变容易被平滑。作者结合多普勒谱形、速度和反射率，用神经模糊方法识别龙卷，并与原有检测算法对照。

- **Method / input:** Neuro-fuzzy classification of candidate vortices / Doppler spectra, radar velocities and reflectivity.
- **Target & horizon:** Tornado detection at radar scan time.
- **Reading caution:** The comparison is based on a small case study. A weak tornado was missed in the example discussed.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://ams.confex.com/ams/32Rad11Meso/webprogram/Paper96292.html) · [Open PDF](https://studio.m-anage.com/ams/pdfpapers/96292.pdf) · [Evidence](https://openalex.org/W2886709765)

Code availability: not verified in this snapshot.

---

<a id="ref-c404a7ca998f"></a>
**2004 · Rule-Based Support Vector Machine Classifiers Applied to Tornado Prediction**

Theodore B. Trafalis; Budi Santosa; Michael B. Richman · *Lecture Notes in Computer Science* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/978-3-540-24688-6_88) · [Evidence](https://api.crossref.org/works/10.1007%2F978-3-540-24688-6_88)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-7946f5d84fe7"></a>
**2003 · A Markov Chain Model of Tornadic Activity**

Mathias Drton; Caren Marzban; Peter Guttorp; Joseph T. Schaefer · *Monthly Weather Review* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1175/1520-0493%282003%29131%3C2941%3Aamcmot%3E2.0.co%3B2) · [Evidence](https://api.crossref.org/works/10.1175%2F1520-0493%282003%29131%3C2941%3Aamcmot%3E2.0.co%3B2)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-c59f58b659f3"></a>
**2003 · Climatological analysis of tornado report counts using a hierarchical Bayesian spatiotemporal model**

Christopher K. Wikle; Christopher J. Anderson · *Journal of Geophysical Research: Atmospheres* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1029/2002jd002806) · [Evidence](https://api.crossref.org/works/10.1029%2F2002jd002806)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-49c504bf3cb0"></a>
### 2003 · Data Mining Techniques for Pattern Recognition: Tornado Signatures in Doppler Weather Radar Data

Theodore B. Trafalis; Anderson White · *International Journal of Smart Engineering System Design · vol. 5 · no. 4 · pp. 347–359* · **journal** · `direct` · `annotated`

This 2003 study treats tornado signature identification as a pattern recognition problem. It offers a historical reference for comparing early data-mining approaches with later radar image classifiers.

这项 2003 年的研究把多普勒雷达中的龙卷特征识别表述为模式识别问题，可用于追溯雷达资料挖掘与后来图像分类方法的联系。

- **Method / input:** Data mining and pattern recognition / Doppler weather radar data.
- **Target & horizon:** Recognition of tornado signatures in radar observations.
- **Reading caution:** Bibliographic scope verified. Training samples, alarm thresholds and event-level scores still need source review.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1080/10255810390224107) · [Evidence](https://openalex.org/W2061701890)

Code availability: not verified in this snapshot.

---

<a id="ref-569bb989b7ce"></a>
**2003 · Tornado Detection with Support Vector Machines**

Theodore B. Trafalis; Huseyin Ince; Michael B. Richman · *Lecture Notes in Computer Science* · `chapter` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1007/3-540-44864-0_30) · [Evidence](https://api.crossref.org/works/10.1007%2F3-540-44864-0_30)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-1661ccc72eb4"></a>
### 2000 · A Neural Network for Tornado Diagnosis: Managing Local Minima

Caren Marzban · *Neural Computing & Applications · vol. 9 · no. 2 · pp. 133–141* · **journal** · `direct` · `annotated`

Examines how the choice of a local minimum during network training affects architecture selection and probability estimates for tornadic circulations.

用多层感知机区分产龙卷与未产龙卷的环流，讨论训练中的局部极小值如何影响模型选择和概率评估。

- **Method / input:** Multilayer perceptron with bootstrap model assessment / Storm circulation attributes.
- **Target & horizon:** Tornadic versus nontornadic circulation diagnosis.
- **Reading caution:** Metadata and topic checked. Results and code execution remain unverified.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.1007/s005210070024) · [Open PDF](https://faculty.washington.edu/marzban/tda.pdf)

Code availability: not verified in this snapshot.

---

<a id="ref-dbed1a17499e"></a>
**2000 · Classification of Volumetric Storm Cell Patterns**

M. Alexiuk; N. Pizzi; P. C. Li; W. Pedrycz · *Journal of Advanced Computational Intelligence and Intelligent Informatics · vol. 4 · no. 3 · pp. 206–211* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.20965/jaciii.2000.p0206) · [Evidence](https://openalex.org/W250027373)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-1da6f56900e9"></a>
**1998 · A Neural Network for Damaging Wind Prediction**

Caren Marzban; Gregory J. Stumpf · *Weather and Forecasting · vol. 13 · no. 1 · pp. 151–163* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/1520-0434%281998%29013%3C0151%3Aannfdw%3E2.0.co%3B2) · [Evidence](https://openalex.org/W2154939804)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-900a9bd74a53"></a>
**1997 · Affine scaling neural network training algorithm for prediction of tornados**

Nicolas Couellan; Theodore B. Trafalis; I., P., Li; Greg Stumpf; Andy White et al. (author metadata incomplete) · *Intelligent Engineering Systems Through Artificial Neural Networks · pp. 213–218* · `conference` · `direct` · `bibliographic`

[Primary source](https://hal.science/hal-01922705) · [Evidence](https://openalex.org/W4319449642)

Bibliographic metadata only. No independent assessment of methods or results.

---

<a id="marzban1996"></a>
### 1996 · A Neural Network for Tornado Prediction Based on Doppler Radar-Derived Attributes

Caren Marzban; Gregory J. Stumpf · *Journal of Applied Meteorology* · **journal** · `direct` · `annotated`

An early neural-network approach using engineered radar attributes.

神经网络并非近年才进入龙卷研究；这篇展示人工雷达特征与早期网络的结合。

- **Method / input:** Feed-forward neural network / Radar-derived attributes.
- **Target & horizon:** Tornado prediction; inspect original horizon.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[Primary source](https://journals.ametsoc.org/view/journals/apme/35/5/1520-0450_1996_035_0617_annftp_2_0_co_2.xml) · [DOI](https://doi.org/10.1175/1520-0450%281996%29035%3C0617%3Aannftp%3E2.0.co%3B2) · [Evidence](https://api.crossref.org/works/10.1175%2F1520-0450%281996%29035%3C0617%3Aannftp%3E2.0.co%3B2)

Code availability: not verified in this snapshot.

---

<a id="ref-369cffd216d8"></a>
**1991 · Shootout-89, A Comparative Evaluation of Knowledge-based Systems That Forecast Severe Weather**

W. R. Moninger; C. Lusk; W. F. Roberts; J. Bullas; Bde Lorenzis; J. C. McLeod; E. Ellison; J. Flueck; P. D. Lampru; K. C. Young; J. Weaver; R. S. Philips; R. Shaw; T. R. Stewart; S. M. Zubrick · *Bulletin of the American Meteorological Society · vol. 72 · no. 9 · pp. 1339–1354* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/1520-0477%281991%29072%3C1339%3Asaceok%3E2.0.co%3B2) · [Evidence](https://openalex.org/W2140928651) · [Evidence](https://arxiv.org/abs/1304.1520) · [Evidence](https://doi.org/10.48550/arxiv.1304.1520)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-3633c8709a30"></a>
**1983 · Learning interpretive decision algorithm for severe storm forecasting support**

John E. Gaffney; I. Randy Racer · *Office of Scientific and Technical Information (OSTI)* · `conference` · `context` · `bibliographic`

[Primary source](https://www.osti.gov/scitech/biblio/5342270) · [Evidence](https://openalex.org/W27511623)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.
