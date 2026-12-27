# Reading routes / 阅读路线

These suggested sequences group studies by topic. Read primary papers and inspect data availability before implementing.

### SCOUT / 01 · First contact / 从零进入龙卷研究

Start with the physics. Learn what the sensors see, and what the labels mean. 先理解物理、雷达信号与标签，再看模型。

1. [1953 — Radar Records Illinois Tornadogenesis](../papers/radar.md#stout1953)
2. [1979 — Severe Thunderstorm Evolution and Mesocyclone Structure as Related to Tornadogenesis](../papers/foundations.md#lemon1979)
3. [2015 — A review of supercell and tornado dynamics](../papers/foundations.md#daviesjones2015)
4. [1978 — Tornado Detection by Pulsed Doppler Radar](../papers/radar.md#brown1978)
5. [2005 — Polarimetric Tornado Detection](../papers/radar.md#ryzhkov2005)
6. [1971 — Proposed characterization of tornadoes and hurricanes by area and intensity](../papers/rating.md#fujita1971)
7. [2013 — Tornado Intensity Estimation: Past, Present, and Future](../papers/rating.md#edwards2013)
8. [2025 — A Benchmark Dataset for Tornado Detection and Prediction using Full-Resolution Polarimetric Weather Radar Data](../papers/data.md#tornet2025)

### STORM CHASER / 02 · Build your first baseline / 从传统算法到可复现基线

Follow the path from signature algorithms to neural detection and probabilistic guidance. 从特征算法走到神经检测与概率预报，逐项核对输入和时间窗。

1. [1998 — The National Severe Storms Laboratory Tornado Detection Algorithm](../papers/radar.md#mitchell1998)
2. [1996 — A Neural Network for Tornado Prediction Based on Doppler Radar-Derived Attributes](../papers/ml.md#marzban1996)
3. [2008 — Tornado Detection Using a Neuro–Fuzzy System to Integrate Shear and Spectral Signatures](../papers/ml.md#wang2008)
4. [2009 — Support vector machines for spatiotemporal tornado prediction](../papers/ml.md#adrianto2009)
5. [2020 — Deep Learning on Three-Dimensional Multiscale Data for Next-Hour Tornado Prediction](../papers/dl.md#lagerquist2020)
6. [2023 — The Tornado Probability Algorithm: A Probabilistic Machine Learning Tornadic Circulation Detection Algorithm](../papers/ml.md#sandmael2023)
7. [2025 — A Benchmark Dataset for Tornado Detection and Prediction using Full-Resolution Polarimetric Weather Radar Data](../papers/data.md#tornet2025)
8. [2026 — Analysis of Generalization Performance of Tornado Detection Models: A Cross-Domain Evaluation from U.S. to Chinese Weather Radar Observations](../papers/evaluation.md#jiang2026)
9. [2018 — Long-Term Performance Metrics for National Weather Service Tornado Warnings](../papers/evaluation.md#brooks2018)

### RESEARCHER / 03 · Read the frontier carefully / 走向多模态与智能体

Explore reasoning, regional emulators and new benchmarks—without confusing their tasks. 探索推理、区域天气模拟与新基准，不把任务差异包装成性能进步。

1. [2024 — WeatherQA: Can Multimodal Language Models Reason about Severe Weather?](../papers/agents.md#weatherqa2024)
2. [2025 — AgentCaster: Reasoning-Guided Tornado Forecasting](../papers/agents.md#agentcaster2025)
3. [2026 — TDA-DARKNet: A Deep Learning Model Based on Dual-Polarization Radar Data for Tornado Detection](../papers/dl.md#darknet2026)
4. [2026 — Developing Machine Learning-Based Watch-to-Warning Severe Weather Guidance from the Warn-on-Forecast System](../papers/forecast.md#flora2026)
5. [2026 — Explainable Deep Learning for Probabilistic Nowcasting of Radar Reflectivity in Tornadic Storms](../papers/forecast.md#erickson2026)
6. [2025 — RadarQA: Multi-modal Quality Analysis of Weather Radar Forecasts](../papers/agents.md#radarqa2025)
7. [2026 — ASTRA: Architectural inSights for post-ToRnado damAge recognition](../papers/impacts.md#umeike2026)
8. [2026 — TORAL: Transfer of ORdinal supervision Across reaL-time detectors for building damage assessment](../papers/impacts.md#tornadonet2026)
9. [2026 — From Pixels to Semantics: A Multi-Stage AI Framework for Structural Damage Detection in Satellite Imagery](../papers/agents.md#shakya2026)

### CHINA / 04 · Tornadoes in China / 中国龙卷年度研究

Follow eight annual studies from 2018 to 2025. Compare storm counts, damage ratings and gaps in reporting. 按龙卷发生年份阅读 2018—2025 年的八篇年度研究。区分天气过程、陆龙卷、水龙卷和可定级样本。最后两篇均发表于 2026 年。

1. [2019 — 2018年中国龙卷活动特征](../papers/climatology.md#ref-a0ec4625d5c1)
2. [2020 — 2019年中国龙卷等强对流大风过程及灾情特征](../papers/climatology.md#ref-e8c0bc51471b)
3. [2021 — 2020年中国龙卷过程及灾情特征](../papers/climatology.md#ref-ad6d8424981d)
4. [2022 — 2021年中国龙卷活动及灾情特征](../papers/climatology.md#ref-42cff0db152a)
5. [2023 — 2022年中国龙卷活动及灾情特征](../papers/climatology.md#ref-fce12a83eddb)
6. [2024 — 2023年中国龙卷活动及灾情特征](../papers/climatology.md#ref-5b94039a831d)
7. [2026 — 2024年中国龙卷时空分布和典型案例分析](../papers/climatology.md#ref-0d4ad9bbe19f)
8. [2026 — 2025年中国龙卷活动及灾情特征](../papers/climatology.md#cai2026china)

### HISTORY / 05 · From eyewitness to radar / 从目击记录到雷达观测

Follow reports, maps and radar signatures through two centuries of changing evidence. See how a single tornado can leave multiple reports. 从广州龙卷短讯和奥古斯塔路径图读到戈申县移动雷达观测。留意同一龙卷怎样产生多条报告，以及有旋转却未触地的反例。

1. [1878 — INTERNATIONAL METEOROLOGY](../papers/sensing.md#ref-c5e6efdc6086)
2. [1895 — SPECIAL CONTRIBUTIONS](../papers/sensing.md#ref-1163a6e5407e)
3. [1895 — Chart VIII. Path of tornado, Augusta, GA, March 20, 1895](../papers/foundations.md#ref-0866a92e20ab)
4. [1922 — IN TEXAS](../papers/climatology.md#ref-a71bff6bee76)
5. [1928 — Tornado in Wyoming, June 29, 1928](../papers/sensing.md#ref-bb970bd8087f)
6. [1929 — NOTES, ABSTRACTS, AND REVIEWS](../papers/sensing.md#ref-9d68476aad47)
7. [1963 — WEATHER NOTE: COMMENTS ON A RADAR HOOK ECHO OF THE “REVERSE 6” TYPE](../papers/radar.md#ref-bc66c4f3c14e)
8. [1978 — Oklahoma Thunderstorms on 29–30 April 1970. Part II: Radar-Observed Merger of Twin Hook Echoes](../papers/radar.md#ref-901b610af35f)
9. [2000 — Analysis of a Nontornadic Storm during VORTEX 95](../papers/radar.md#ref-78b9bfa37cf1)
10. [2012 — The Pretornadic Phase of the Goshen County, Wyoming, Supercell of 5 June 2009 Intercepted by VORTEX2. Part I: Evolution of Kinematic and Surface Thermodynamic Fields](../papers/foundations.md#ref-d40990e82d4c)
11. [2012 — The Pretornadic Phase of the Goshen County, Wyoming, Supercell of 5 June 2009 Intercepted by VORTEX2. Part II: Intensification of Low-Level Rotation](../papers/foundations.md#ref-a82255a150ff)
12. [2026 — The Combined Impacts of Midlevel Humidity and Low-Level Shear on Supercell Evolution on 22 May 2019](../papers/forecast.md#ref-59eea6c0ed11)

### CODE / 06 · Papers with GitHub code / 论文与配套代码

Trace radar inputs, detection, intensity estimates and forecasts to their GitHub repositories. Check what each team released before comparing methods. 从双偏振雷达资料出发，依次看检测、分级、预报和多模态分析。每篇都链接作者或机构发布的 GitHub 仓库。先对照代码用途、观测单位和预报时效，再比较方法。

1. [2025 — Dual‐Polarization Phased Array Radar Observations of Quasi‐Linear Convective System Tornadic Mesovortices](../papers/radar.md#ref-68d1ca0f7c2b)
2. [2026 — Bulk Analysis of Radar-Derived Mesocyclone Intensity and Transience Preceding Supercell Tornadogenesis and Tornadogenesis Failure](../papers/radar.md#ref-770f1b028136)
3. [2025 — A Benchmark Dataset for Tornado Detection and Prediction using Full-Resolution Polarimetric Weather Radar Data](../papers/data.md#tornet2025)
4. [2026 — TorDet: A Refined Two-Stage Deep Learning Approach for Radar-Based Tornado Detection](../papers/dl.md#tordet2025)
5. [2026 — TorViNet: A spatiotemporal deep learning network for tornado detection in user-captured social media videos](../papers/dl.md#ref-85ea1b95b91a)
6. [2019 — Tornado Damage Ratings Estimated with Cumulative Logistic Regression](../papers/rating.md#ref-fdd46d8c8cf4)
7. [2025 — The Prediction of Potential Tornado Damage Intensity Using Machine Learning](../papers/rating.md#sessa2025)
8. [2020 — Deep Learning on Three-Dimensional Multiscale Data for Next-Hour Tornado Prediction](../papers/dl.md#lagerquist2020)
9. [2024 — ProbSevere Version 3: Improved Exploitation of Data Fusion and Machine Learning for Nowcasting Severe Weather](../papers/forecast.md#cintineo2024)
10. [2020 — Using Machine Learning Techniques for Supercell Tornado Prediction with Environmental Sounding Data](../papers/ml.md#ref-e5858abe368e)
11. [2025 — AgentCaster: Reasoning-Guided Tornado Forecasting](../papers/agents.md#agentcaster2025)
12. [2026 — From Pixels to Semantics: A Multi-Stage AI Framework for Structural Damage Detection in Satellite Imagery](../papers/agents.md#shakya2026)

**Do not skip the timestamp audit.** A convincing model can still learn from observations unavailable at its claimed forecast issue time.
