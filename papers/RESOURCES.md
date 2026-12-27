# Datasets and software / 数据与工具

[Search 156 resources](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) · [CSV](RESOURCES.csv) · [Paper and code index](CODE_INDEX.md)

Entries describe releases, including distinct versions. They are separate from publication totals. Follow the provider for access, licensing and changes. A GitHub link can point to data, a demo or a dependency.

这里按用途整理数据、软件、规程和配套资料。不同存档可对应同一项研究。请以来源页面的许可与访问条件为准。

## Radar & detection / 雷达与识别

| Type | Release | 用途与范围 | Links |
|---|---|---|---|
| Dataset | [DeepTornado: A Tornado Radar Dataset over China](https://doi.org/10.57760/sciencedb.j00264.00015) | 中国 CINRAD 雷达数据，覆盖 2017 至 2024 年的 143 次确认龙卷。含 2,064 个标注样本和 5,314 个背景样本，网格间距 250 米。WRN 类没有确认龙卷报告。 | [Source](https://www.scidb.cn/detail?dataSetId=69f36cf11d964e5cb7d8551d36b4a279) |
| Software | [DeepTornado-Benchmark · Chinese radar detection](https://github.com/Tornado-AI/DeepTornado-Benchmark) | 中国龙卷雷达数据的检测基线，含数据加载、可视化和模型选择代码。仓库说明论文在投，未确认与已发表论文的对应关系。 | — |
| Software | [Decision trees for tornadic mesocyclones](https://github.com/JTang420/tornado) | 用决策树区分龙卷和非龙卷中气旋，查看误判样本、切变与空间分布。未确认对应论文。 | — |
| Dataset | [TorNet · MIT Lincoln Laboratory](https://github.com/mit-ll/tornet) | 全分辨率双偏振天气雷达龙卷识别与预测基准，含参考代码。 | [Source](https://huggingface.co/tornet-ml/tornado_detector_baseline_v1) · [Paper](data.md#tornet2025) |
| Software | [Xunxingle/PhyFormer-Tornado-Detection: PhyFormer v1.0.0](https://doi.org/10.5281/zenodo.24567792) | PhyFormer 提供基于雷达的龙卷候选验证、预训练权重与推理示例。公开包未包含完整训练流程。 | [GitHub](https://github.com/Xunxingle/PhyFormer-Tornado-Detection) |
| Dataset | [MYRORSS Storm Cluster Dataset for Tornado Detection and Climatology (2005–2011)](https://doi.org/10.5281/zenodo.19644585) | 多雷达风暴簇、变量表和已训练模型。MYRORSS 数据题名标注 2005 至 2011 年，数据说明为 2006 至 2011 年，使用前需核对起止年份。 | [Paper](rating.md#cui2026mrms) |
| Dataset | [Debris Fallout Atlas: Archive-Scale Catalog of Lofted Tornado Debris Signatures in Dual-Polarization NEXRAD Level II Radar (2011-2024)](https://doi.org/10.5281/zenodo.22754401) | 双偏振 NEXRAD 雷达高空碎屑特征图集，包含 2011 至 2024 年的强龙卷。 | — |
| Dataset | [Radar-based mesocyclone detections in Switzerland from 2016-2020](https://doi.org/10.5281/zenodo.5122518) | 瑞士 2016 至 2020 年雷达中气旋识别结果。中气旋记录须与地面龙卷报告区分。 | [Source](https://zenodo.org/records/5122519) · [Paper](climatology.md#ref-94b4fff1f3a5) |
| Dataset | [Radar data and wind syntheses for the 5 June 2009 tornadic supercell intercepted by VORTEX2 in Goshen County, Wyoming](https://doi.org/10.26208/0wzj-8785) | VORTEX2 对怀俄明州戈申县超级单体的雷达观测与风场合成。 | — |
| Dataset | [VHF Source Data Exported Files for the Cypress/Klein and Katy/Splendora Tornado Cases](https://doi.org/10.18738/t8/z3ifkf) | 得克萨斯州龙卷个例的甚高频闪电辐射源观测。 | — |
| Dataset | [Data associated with "Lightning and radar characteristics of tornadic cells in landfalling tropical cyclones"](https://doi.org/10.5281/zenodo.8206536) | 登陆热带气旋中产龙卷单体的闪电和雷达数据。 | [Paper](radar.md#ref-1308c3fd051a) |
| Dataset | [Tornado Detection From Full-Resolution Polarimetric Weather Radar Data (SAMPLE)](https://doi.org/10.5281/zenodo.8274627) | 全分辨率双偏振雷达龙卷识别研究的早期样本，约占原始数据的 1%。 | — |
| Supporting material | [An improved U-Net deep learning model for automatic tornado detection using weather radar data](https://doi.org/10.5281/zenodo.25182965) | CLA-U-Net 雷达龙卷检测研究的补充材料。下方另收录同名公开实现，作者关系尚未确认。 | — |
| Dataset | [NOAA NEXRAD Level II radar archive](https://registry.opendata.aws/noaa-nexrad/) | 美国 NEXRAD 二级雷达资料，须另配事件标签。 | — |
| Dataset | [RadarQA · analysis of forecast quality](https://github.com/hexmSeeU/RadarQA) | 天气雷达预报质量多模态分析，评估对象是回波预报。 | [Paper](agents.md#radarqa2025) |
| Dataset | [MYRORSS · multi-year radar reanalysis](https://registry.opendata.aws/noaa-oar-myrorss-pds/) | 美国本土雷达再分析资料，含多种三维雷达与强风暴诊断产品。 | [Paper](data.md#ref-28e507090f20) |
| Dataset | [Left-moving supercells · 2011–2022](https://doi.org/10.5281/zenodo.10551964) | 可获得双偏振雷达资料的左移超级单体样本清单，适合复查风暴运动。 | [Paper](forecast.md#ref-9e10aff71954) |
| Software | [ZDR arc and KDP–ZDR separation](https://github.com/mwilson14/ZDRArcAlgorithm) | 定量提取超级单体差分反射率弧和双偏振特征间距，含示例文件。 | [Paper](radar.md#ref-d57c0148296e) |
| Software | [processorCorrect · radar velocity correction](https://github.com/aaddisonalford/processorCorrect) | 订正交错脉冲重复时间和双脉冲重复频率雷达的速度误差。 | [Paper](radar.md#ref-7012bca623c8) |
| Software | [SPORK-SPIN · polarimetric signatures](https://github.com/mwilson14/SPORK-SPIN) | 论文引用的双偏振雷达特征提取软件，研究数据另行获取。 | [Paper](radar.md#ref-14e5547740ce) |
| Software | [WINDoe · wind profile retrieval](https://github.com/OAR-atmospheric-observations/WINDoe) | 风廓线最优估计反演软件，论文用其处理多普勒测风激光雷达观测。 | [Paper](climatology.md#ref-81be11192f31) |
| Software | [MultiDop · multiple-Doppler radar analysis](https://github.com/nasa/MultiDop) | 从多部雷达资料反演三维风场，含示例工作流程。 | [Paper](sensing.md#ref-15ed9da5038e) |
| Software | [SPORK · polarimetric signature tracking](https://github.com/mwilson14/SPORK) | 超级单体双偏振特征提取与追踪工具，含示例笔记本。 | [Paper](radar.md#ref-bee8c069a4e5) |
| Software | [glmtools · GOES-R lightning data](https://github.com/deeplycloudy/glmtools) | GOES-R 静止卫星闪电成像仪数据处理工具，可用于将闪电观测映射到模式网格。 | [Paper](forecast.md#ref-14910cf234bb) |
| Software | [Py-ART · radar processing](https://github.com/ARM-DOE/pyart) | 天气雷达数据读写、处理与可视化工具，强降雨与龙卷共同发生的个例研究引用此工具。 | [Paper](foundations.md#ref-1aac0f59c34d) |
| Dataset | [TOBAC tracks and polarimetric columns · VORTEX-SE & PERiLS](https://doi.org/10.5281/zenodo.8141113) | 美国东南部风暴的目标跟踪与双偏振雷达分析资料。 | [Paper](radar.md#ref-6638e74913c7) |
| Dataset | [MYRORSS data on OSF](https://osf.io/9gzp2/) | 用于超级单体与其他对流单体合并研究的雷达再分析资料。 | [Paper](climatology.md#ref-bdb129432604) |
| Supporting material | [MYRORSS project on OSF](https://osf.io/8f4v2/) | 雷达再分析项目档案，2011 年 4 月美国龙卷爆发研究引用了此项目。 | [Paper](foundations.md#ref-cd7d43b20c57) |
| Software | [U-Net updraft retrieval from radar](https://github.com/ai2es/hradar2updraft) | 从雷达资料反演上升气流，含模型评估脚本。训练数据另行获取。 | [Paper](ml.md#ref-5f43a0924b34) |
| Software | [SVRIMG · severe storm radar composites](https://github.com/ahaberlie/SVRIMG) | 获取强天气报告附近的雷达组合反射率资料，含龙卷个例分析。 | [Paper](radar.md#ref-8b3f99b854f1) |
| Software | [Southern England storm notebooks · 23 October 2022](https://github.com/kenpryor67/RMETS_WXCONF_MCS) | 英格兰南部强风和龙卷个例的卫星、探空和降水分析笔记本。 | [Paper](foundations.md#ref-72831afb0ef2) |
| Software | [Supercell Explorer · Goshen hodograph example](https://github.com/murkatopiya/supercell) | 独立开发者依据戈申县研究第一篇的图 2b 制作了风矢端迹图示例。代码来自第三方。 | [Paper](foundations.md#ref-d40990e82d4c) |
| Software | [PI-STDNet · physics-guided radar detection](https://github.com/zhiyuanwang0525-collab/PI-STDNet) | 把多尺度方位切变和物理注意力引入 TorNet 雷达检测。作者标注论文在审。提供代码、配置和轻量测试，训练数据与预训练权重未随库发布。 | — |
| Software | [CLA-U-Net · TorNet implementation](https://github.com/shiquexi/CLA-U-Net) | 基于 NEXRAD 和 TorNet 的 CLA-U-Net 实现，提供脚本与模型权重入口。与同名 Zenodo 补充材料的作者关系尚未确认。 | [Source](https://huggingface.co/shiquexi/CLA-U-Net) |
| Software | [DeepNado · single-scan and temporal models](https://github.com/deepnado/deepnado) | 同一数据上比较单次体扫与连续四次体扫。作者提供 PyTorch 实验和预印本，需另取 TorNet 数据。 | [Paper](dl.md#ref-a6c00b79066a) |
| Software | [MARTAN · tornado probability and localization](https://github.com/SamCunion/MARTAN-public-repo) | 雷达检测网络、数据准备和部分训练评估代码。项目说明明确部分源码未发布。 | [Paper](dl.md#ref-150ba1128df7) |
| Software | [TorNet and MADIS surface observations](https://github.com/evanshabsove/tornet-with-pws) | 把雷达样本与 MADIS 地面观测配对的独立扩展，适合检查空间距离和观测到达时间。 | — |
| Software | [TorNet · transfer learning across scans](https://github.com/jwm-dev/tornet-transfer-learning) | 冻结 TorNet 编码器，比较四种预测头。按风暴分组的实验同时报告排序指标和选定阈值下的误报。 | — |
| Software | [TorNet · frame-level PyTorch experiments](https://github.com/aemotyka/DL-Tornado-Detection) | 用二维和时空模型识别当前扫描是否含龙卷，项目说明列出验证集和测试集的精确率、召回率相关指标。 | — |
| Software | [TorNet · convolutional course project](https://github.com/baevv/tornado-cnn) | 使用 TorNet 雷达图像判断是否存在接地龙卷的课程项目，适合阅读数据准备和卷积网络示例。 | — |
| Software | [TorCNN · storm classification experiments](https://github.com/jlc248/torcnn) | 以 Sandmæl 等人的数据库开展 CNN 试验，属于独立探索，未作为原论文作者代码。 | — |

## Modeling & prediction / 模拟与预测

| Type | Release | 用途与范围 | Links |
|---|---|---|---|
| Dataset | [Processed datasets for the tornado supercell case occurred on 3 July 2019 in Kaiyuan](https://doi.org/10.7910/dvn/xcu0ta) | 2019 年 7 月 3 日辽宁开原龙卷超级单体个例处理数据。 | [Paper](foundations.md#ref-da215f8ddf4a) |
| Dataset | [AgentCaster · reasoning-guided tornado forecasting](https://huggingface.co/datasets/agentcaster/agentcaster) | 龙卷预报推理研究的数据与作者项目。 | [GitHub](https://github.com/agentcaster/agentcaster) · [Paper](agents.md#agentcaster2025) |
| Software | [kuiper2000/seasonal_tornado_forecast_demo: v1.0.0 — Seasonal CONUS Tornado Forecast Demo](https://doi.org/10.5281/zenodo.20110306) | 用海温主成分预测美国龙卷季节活动的演示代码。 | [GitHub](https://github.com/kuiper2000/seasonal_tornado_forecast_demo) · [Paper](forecast.md#ref-c9ede2663d0d) |
| Dataset | [GEFS-based U.S. Tornado Outbreak Synthetic Event Set](https://doi.org/10.5281/zenodo.15706144) | 基于 GEFS 集合预报构造的美国龙卷暴发合成事件集。 | [Source](https://zenodo.org/records/15706145) · [Paper](forecast.md#ref-85444d1bce81) |
| Dataset | [Data and code for “A tornadic supercell in marginal shear: the 4 July 2020 southern Saskatchewan storm”](https://doi.org/10.6084/m9.figshare.34189770) | 加拿大萨斯喀彻温省弱切变条件下的超级单体个例数据与脚本。 | — |
| Dataset | [Replication Data for: Trailing Horizontal Vortices in Observed and Numerically Simulated Tornadoes](https://doi.org/10.7910/dvn/fu7ms3) | 观测和数值模拟中龙卷后侧水平涡旋的研究数据。 | [Paper](foundations.md#ref-84ecab8af469) |
| Dataset | [tornado-PGW](https://doi.org/10.13012/b2idb-4479773_v1) | 伊利诺伊大学 tornado-PGW 模式试验资料。 | [Source](https://experts.illinois.edu/en/datasets/tornado-pgw/) |
| Dataset | [Data and movies for Finley et al. "Impact of the Streamwise Vorticity Current on Low-level Mesocyclone Development in a Simulated Supercell"](https://doi.org/10.5281/zenodo.7268890) | 研究沿流涡度气流与低层中气旋演变的模拟数据和动画。 | [Paper](foundations.md#ref-c8d7251dea3d) |
| Dataset | [Supporting information, WRF output, and processed WRF files used for the generation of the manuscript "Observational and modelling analysis of Canada's only F5/EF5 tornado"](https://doi.org/10.5281/zenodo.10125833) | 加拿大强龙卷个例的 WRF 模式输出及处理数据。 | [Paper](foundations.md#ref-1b6f545f2fb1) |
| Dataset | [Data for "Supercells and Tornado-like Vortices in an Idealized Global Atmosphere Model"](https://doi.org/10.5281/zenodo.8428464) | 理想化全球大气模式中的超级单体和类龙卷涡旋数据。 | [Paper](engineering.md#ref-bbb58a1b3dce) |
| Dataset | [Data for Numerical Simulation of Tornado-like Vortices Induced by Small-Scale Cyclostrophic Wind Perturbations](https://doi.org/10.5281/zenodo.10455893) | 小尺度旋衡风扰动引发类龙卷涡旋的数值模拟。 | [Paper](foundations.md#ref-9641a561677f) |
| Dataset | [WP5.1 Stochastic and Empirical Multi-Hazard Event Sets for Europe: Tornado Stochastic Event Set for Europe](https://doi.org/10.5281/zenodo.18327569) | 欧洲多灾种风险评估的随机事件集，包含合成龙卷。 | — |
| Dataset | [WRF data for "Projections of the 2011 Super Tornado Outbreak Into the Future Under Global Warming and Stratospheric Aerosol Injection"](https://doi.org/10.5281/zenodo.18624599) | 2011 年龙卷大暴发在不同气候情景下的 WRF 数据。 | — |
| Software | [Dew-Point Anchor Hypothesis (DPAH): Application to Tornado Environments – 2013 Moore, Oklahoma EF5 Case Study with STP-like Parameter and Markov Transitions](https://doi.org/10.5281/zenodo.20656427) | 以穆尔 EF5 龙卷为例探索露点假设的脚本和图件。 | — |
| Software | [Analysis code for "Evaluation of Machine-Learning Weather Models in Reproducing Mesoscale Tornado-Favorable Convective Environments"](https://doi.org/10.5281/zenodo.24481471) | 比较机器学习天气模式再现有利龙卷环境能力的分析代码。 | [GitHub](https://github.com/Mixtures-0218/Examine-ML-based-Models-Tornadic-Environment-Prediction-Performance) · [Paper](evaluation.md#luo2026env) |
| Protocol | [FCLT Tornado Precursor Index Validation](https://doi.org/10.17605/osf.io/gdc7k) | 龙卷前兆指标回顾性验证的预注册记录。 | [Paper](forecast.md#ref-bece0965cdda) |
| Supporting material | [Supplementary Information: Tornado outbreak variability follows Taylor’s power law of fluctuation scaling and increases dramatically with severity](https://doi.org/10.7916/d8tx3f8w) | 龙卷暴发变率与泰勒幂律研究的补充材料。 | [Paper](foundations.md#ref-7929fab5d9e8) |
| Supporting material | [Supplemental video 1 from: A violently tornadic supercell thunderstorm simulation spanning a quarter-trillion grid volumes: Computational challenges, I/O framework, and visualizations of tornadogenesis](https://doi.org/10.21231/rhja-kd44) | 高分辨率超级单体与龙卷数值模拟配套视频。 | [Paper](foundations.md#ref-b37738816e2e) |
| Supporting material | [Supplemental Materials for "Projected Changes in U.S. Tornado Occurrence Using a Nonlinear STP-Based Statistical Model"](https://doi.org/10.5281/zenodo.22967381) | 用非线性显著龙卷参数模型预估美国龙卷变化的补充材料。 | — |
| Dataset | [WeatherQA · multimodal severe-weather reasoning](https://github.com/chengqianma/WeatherQA) | 多模态强天气推理基准，含龙卷相关问题。 | [Paper](agents.md#weatherqa2024) |
| Dataset | [Windstorm, flood and tornado outbreak cases](https://github.com/davidath/severe-weather-dataset) | 无监督多模态强天气识别研究的事件数据，代码另存于作者仓库。 | [GitHub](https://github.com/davidath/severe-weather-detect) · [Paper](ml.md#ref-a03d70ecd379) |
| Dataset | [WoFS, NWS and NSSL soundings](https://doi.org/10.5281/zenodo.10689798) | 登陆热带气旋环境研究使用的预报和观测探空资料。 | [Paper](forecast.md#ref-ed4ea0d56da7) |
| Dataset | [NSSL mobile hurricane soundings](https://doi.org/10.5281/zenodo.10067475) | 美国国家强风暴实验室的飓风移动探空观测，论文同时引用了另一份对照数据。 | [Paper](forecast.md#ref-ed4ea0d56da7) |
| Software | [WoFS-PHI · short-term severe weather probabilities](https://github.com/NOAA-National-Severe-Storms-Laboratory/frdd-wofs-phi) | 结合预报和观测生成强天气概率的业务代码。训练配置可能与论文不同。 | [Paper](ml.md#ref-2a24ba407775) |
| Software | [VAPOR · three-dimensional visualization](https://github.com/NCAR/VAPOR) | 地球系统模拟数据的三维可视化工具，可用于检查风暴数值模拟。 | [Paper](sensing.md#ref-5d6dffd8d2ba) |
| Software | [MontePython · storm objects](https://github.com/NOAA-National-Severe-Storms-Laboratory/frdd-monte-python) | 风暴分割、分类、匹配和追踪工具，含相关论文中的分类方法。 | [Paper](radar.md#ref-46b66b141a2b) |
| Software | [AI2ES · frontal boundary detection](https://github.com/ai2es/fronts) | 训练和评估天气锋面机器学习模型的代码，用于干线与强对流气候研究。 | [Paper](climatology.md#ref-2d208e35ef8f) |
| Software | [Heterogeneous terrain and boundary layer flow](https://github.com/mattammon/MWR-D-24-0108) | 地形和边界层气流研究的分析与制图脚本。 | [Paper](foundations.md#ref-8b2f6be9da60) |
| Software | [PermutationImportance · model interpretation](https://github.com/gelijergensen/PermutationImportance) | 用特征置换等方法解释机器学习预报，包含教学示例。 | [Paper](evaluation.md#ref-d61a189b3cf8) |
| Supporting material | [CM1 · vortex sensitivity experiment inputs](https://github.com/mdflournoy/tornado-cold-blobs) | 控制试验和前侧下沉气流试验的 CM1 参数与探空文件。仓库仅提供选定的输入文件。 | [Paper](foundations.md#ref-5978fdbf74ce) |
| Software | [Midlevel shear and parcel analysis](https://github.com/andrewtornado11/MLSResearch) | 中层风切变模拟研究的诊断和气块分析笔记本。 | [Paper](foundations.md#ref-919306a998a7) |
| Software | [QLCS observing system experiments](https://doi.org/10.5281/zenodo.7109050) | 美国东南部产龙卷准线状对流系统的观测系统模拟实验脚本，包含资料同化和预报后处理。 | [Paper](foundations.md#ref-17e247051553) |
| Dataset | [QLCS experiment initialization and observations](https://doi.org/10.5281/zenodo.7126769) | 模拟实验初始场与准备好的观测数据。对应脚本另有独立的存档版本。 | [Paper](foundations.md#ref-17e247051553) |
| Software | [WoFS forecast skill models](https://github.com/coreypotvin/wofs_fcst_skill) | 训练与解释雷达反射率预报技巧模型，含因子筛选和验证脚本。 | [Paper](ml.md#ref-7217084a3049) |
| Software | [Appalachian supercell simulation and processing](https://github.com/riotrogerriot/CSTAR_Supercell_Appalachians_Modeling) | 模拟超级单体穿越阿巴拉契亚山脉，跟踪中气旋随地形的变化。 | [Paper](foundations.md#ref-f49339efe4f9) |
| Software | [NCAR Cloud Model 1](https://github.com/NCAR/CM1) | 用于大气对流理想化数值试验的云模式。研究清单可追溯使用 CM1 的论文，实际版本和配置请查阅各原文。 | — |
| Software | [4D HAILCAST in CM1](https://github.com/adams-selin/cm1_4dhailcast) | 金菲舍尔超级单体研究使用的四维冰雹轨迹模型。作者发布了嵌入 CM1 的实现。 | [Paper](forecast.md#ref-cee7ebe12de0) |
| Software | [AMS short course · Machine learning in Python](https://github.com/djgagne/ams-ml-python-course) | 美国气象学会短课材料，含风暴数据预处理、机器学习、深度学习、解释性分析和检验图表。 | — |
| Software | [Tornadogenesis research and nowcasting pipeline](https://github.com/noble3212/Machine-Learning-with-tornadogenesis-research-and-future-predictions) | 独立项目，包含 NEXRAD 雷达和 HRRR 环境资料读取、U-Net 分割、风暴追踪与临近预报脚本。 | — |
| Software | [UMBC Team 8 · Tornado prediction from RUC soundings](https://github.com/big-data-lab-umbc/cybertraining/tree/master/year-3-projects/team-8) | 团队公开的随机森林与卷积神经网络脚本。包含探空插值、归一化和重采样。使用前请检查数据路径。 | [Paper](ml.md#ref-e5858abe368e) |
| Software | [Tornado onset · pre-onset tests](https://github.com/jakeryderv/tornado-onset) | 用早期雷达扫描预测 5 至 10 分钟内的龙卷发生。模型页提供 PyTorch 检测器，研究报告说明抽样限制。 | [Source](https://huggingface.co/jakeryderv/tornet-detector-torch) · [Paper](dl.md#ref-e539da7b8ac0) |
| Software | [TorCast · regional research system](https://github.com/ReggieDotson/TorCast) | 结合雷达、数值模式和地形的美国东南部短临预报研究。附项目技术报告，业务预警能力有待独立验证。 | [Paper](ml.md#ref-77d66cc26618) |
| Software | [Short-term tornado prediction with HRRR](https://github.com/evanshabsove/short_term_tornado_predictor) | 用 HRRR 预报场与美国风暴预报中心的报告构造 0 至 8 小时龙卷预报试验。 | — |
| Software | [Generative storm evolution · radar ensembles](https://github.com/evanshabsove/generative_storm_evolution) | 生成未来 0 至 120 分钟的多种可能雷达演变，再检验集合特征能否提高龙卷预测能力。 | — |
| Software | [Predicting tornadoes in Oklahoma City](https://github.com/Erdos-Projects/fall-2025-predicting-tornadoes) | 针对俄克拉荷马城的预测实验，包含数据整理脚本、方法说明和分析笔记。需留意项目所用的地点和事件定义。 | — |

## Climatology & environments / 气候与环境

| Type | Release | 用途与范围 | Links |
|---|---|---|---|
| Software | [Reproducibility Package for "Stable but Overlapping Thermodynamic–Kinematic Environmental Configurations of Tornadoes in China and Their Multilevel Backgrounds"](https://doi.org/10.5281/zenodo.22918524) | 中国龙卷环境聚类、稳健性和多层环境背景分析的复现资料包。 | [Source](https://zenodo.org/records/22918525) · [GitHub](https://github.com/Yanx-1/china-tornado-environment-configurations) |
| Dataset | [Tornado Database in China (2007~2016)](https://doi.org/10.18170/dvn/qkqhtg) | 中国龙卷个例库，覆盖 2007 至 2016 年。 | — |
| Dataset | [Registro Georreferenciados Tornado Puerto Varas 2025](https://doi.org/10.13140/rg.2.2.17426.62404) | 智利巴拉斯港龙卷的地理定位记录。 | — |
| Dataset | [SPC tornado data](https://doi.org/10.6084/m9.figshare.1356175) | 美国风暴预报中心历史龙卷数据的存档版本。 | — |
| Dataset | [Data for "Reconstruction of Violent Tornado Environments in Europe: High-Resolution Dynamical Downscaling of ERA5"](https://doi.org/10.6084/m9.figshare.23804319) | 欧洲强龙卷环境的动力降尺度重建数据。 | [Paper](climatology.md#ref-8646fd94d9df) |
| Dataset | [Data for: "What do large hail, tornado, and severe thunderstorm wind environments have in common across continents?"](https://doi.org/10.6084/m9.figshare.34037019) | 比较冰雹、龙卷与雷暴大风的环境变量。 | [Paper](climatology.md#ref-73ab924fdba8) |
| Dataset | [Bexar County Texas Tornado Events 1950–2026](https://doi.org/10.34740/kaggle/dsv/18078723) | 美国得克萨斯州贝克萨尔县历史龙卷记录。 | — |
| Dataset | [Code and data for Kiefer et al. (2025) The Climatological Relationship Between United States Tornadoes and Extratropical Cyclones](https://doi.org/10.4231/gcmb-0246) | 美国龙卷与温带气旋关系研究的早期数据和代码存档。 | [Paper](climatology.md#ref-7235d52e6700) |
| Dataset | [Tornadoes in the U.S., 1950-2015](https://doi.org/10.24097/wolfram.33875.data) | 美国 1950 至 2015 年龙卷数据存档。 | — |
| Dataset | [Annual tornado counts](https://doi.org/10.5281/zenodo.4037564) | 按年统计的龙卷次数。 | — |
| Dataset | [Trends in tornadoes](https://doi.org/10.5281/zenodo.4037605) | 龙卷发生趋势分析资料。 | — |
| Dataset | [United States tornado reports in landfalling tropical cyclones used in Paredes et al. (2021)](https://doi.org/10.5281/zenodo.5719432) | 登陆热带气旋伴生的美国龙卷报告。 | [Paper](impacts.md#ref-6ea4ff720e29) |
| Dataset | [Tornado Reports in Southeast South America](https://doi.org/10.5281/zenodo.7072780) | 南美洲东南部 1991 至 2020 年龙卷报告。 | [Source](https://zenodo.org/records/10476311) · [Paper](climatology.md#ref-f7415a8ba96e) |
| Dataset | [Data used in the study titled "Significant Tornado Environments In Canada Using ERA5-Derived Convective Parameters"](https://doi.org/10.5281/zenodo.10257360) | 加拿大强龙卷环境的探空与 ERA5 对流参数。 | [Paper](climatology.md#ref-352a0af8fa77) |
| Dataset | [Tornado event history in the United States, by county](https://doi.org/10.5281/zenodo.17547276) | 按县汇总的美国龙卷历史记录。 | — |
| Dataset | [Soil Moisture and Tornadogenesis in the United States](https://doi.org/10.5281/zenodo.17820265) | 美国本土龙卷生成位置与土壤湿度的配对数据。 | — |
| Dataset | [Data and Code for the results in: The Climatological Relationship between U.S. Tornadoes and Extratropical Cyclones.](https://doi.org/10.5281/zenodo.18109117) | 美国龙卷与温带气旋关系研究的数据和分析代码。 | [Paper](climatology.md#ref-7235d52e6700) |
| Dataset | [Data and analysis code for "Extratropical Cyclone Track Regimes as a Control on the Spatial and Seasonal Climatology of U.S. Tornadoes"](https://doi.org/10.5281/zenodo.21711034) | 美国气旋路径类型与龙卷时空分布研究的配套数据和代码。 | [Paper](climatology.md#ref-6094465696fd) |
| Dataset | [Illinois Tornado Climatology Dataset (2007–2025)](https://doi.org/10.5281/zenodo.22432157) | 伊利诺伊州 2007 至 2025 年暖季与冷季龙卷数据。 | — |
| Dataset | [Soil Moisture Percentiles at Tornado Start Locations in the Contiguous United States, 2015–2019](https://doi.org/10.5281/zenodo.24108719) | 美国本土 2015 至 2019 年龙卷起始位置的土壤湿度百分位数。 | — |
| Dataset | [Reproducibility materials for Tornado and waterspout report climatology and atmospheric environments in Türkiye](https://doi.org/10.5281/zenodo.24601965) | 土耳其龙卷和水龙卷气候、环境研究的分析资料。 | — |
| Dataset | [Northeast Tornado Features using HRRR](https://doi.org/10.5281/zenodo.24712593) | 美国东北部的龙卷报告、HRRR 模式与地形特征。 | — |
| Software | [R code for "An updated tornado climatology for Romania" (Bărăscu et al., 2025)](https://doi.org/10.6084/m9.figshare.31223566) | 罗马尼亚龙卷气候研究的 R 脚本。 | [Paper](climatology.md#ref-67e2bf85a5cd) |
| Software | [iberian-tornado-hazard: code and reproducible workflow for environmental regionalization and tornado wind-speed exceedance analysis](https://doi.org/10.5281/zenodo.21225631) | 西班牙龙卷与水龙卷环境分区和强风超越概率分析流程。 | [GitHub](https://github.com/gagurt01/iberian-tornado-hazard) · [Paper](climatology.md#ref-5336956e43b7) |
| Software | [中国龙卷的稳定但重叠热力—动力环境配置及其多层背景](https://doi.org/10.5281/zenodo.21993417) | 利用中国 790 次龙卷个例研究热力与动力环境配置的初版代码。 | [GitHub](https://github.com/Yanx-1/china-tornado-environment-configurations) |
| Software | [Illinois Tornado Climatology Analysis and Reproducibility Code (2007–2025)](https://doi.org/10.5281/zenodo.22462107) | 伊利诺伊州 2007 至 2025 年龙卷气候统计的分析代码。 | — |
| Software | [Code for "Antecedent snow-cover memory modulates the convective environment of tornadoes over China"](https://doi.org/10.5281/zenodo.22932837) | 前期积雪对中国龙卷对流环境影响的研究代码。 | — |
| Software | [Orientação dos vales e canalização do vento: tornados de 4/11/2026 em Chapecó e Xanxerê (SC) — scripts e dados](https://doi.org/10.5281/zenodo.24083895) | 巴西南部河谷走向、气流通道和龙卷分析脚本与数据。 | — |
| Software | [Code and data: Is the Tornado Belt Relocating or Reorganizing? U.S. Tornado Activity, 1950–2025](https://doi.org/10.5281/zenodo.25257894) | 美国 1950 至 2025 年龙卷带位置与空间结构变化分析。 | — |
| Software | [Plotting scripts for "Synoptic circulation overrides antecedent snowpack memory in Northern Hemisphere tornado environments"](https://doi.org/10.5281/zenodo.25422802) | 北半球天气尺度环流与前期积雪研究的绘图脚本。 | — |
| Dataset | [NOAA Storm Events Database](https://www.ncei.noaa.gov/access/storm-events-database/) | 美国风暴事件报告和影响记录。 | — |
| Dataset | [Tornado Archive public data](https://github.com/malcolmmaas/tornadoarchive-pub) | 全球历史龙卷数据库论文的配套数据。 | [Paper](data.md#maas2024) |
| Dataset | [Northern Tornadoes Project · Canada](https://www.uwo.ca/ntp/blog/2022/How_to_download_ntp_datasets_Updated.html) | 加拿大北方龙卷项目数据的获取说明。 | — |
| Dataset | [China tornado reports, 1961–2013](https://doi.org/10.5281/zenodo.5644416) | 中国龙卷历史个例与空间分布资料。 | — |
| Software | [Practically perfect hindcasts](https://github.com/ahaberlie/PPer_Climo) | 按阈值统计美国强对流事件频率、空间分布和累积日数的资料与分析笔记本。 | [Paper](evaluation.md#ref-03a08333e381) |
| Supporting material | [Monthly Weather Review · Author and subject index, 1873–1935](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/mwr/MWRAuthorSubjectIndex1873_1935.pdf) | 美国国家海洋和大气管理局（NOAA）保存的原刊索引。PDF 第 351–357 页列出龙卷，第 367–368 页列出水龙卷。 | — |
| Software | [Significant tornado environments · soundings](https://github.com/rossbaker0/Significant-Tornado-Classifier) | 使用探空类比资料比较逻辑回归和随机森林，区分伴随显著龙卷的强风暴环境。 | — |

## Damage & recovery / 灾损与恢复

| Type | Release | 用途与范围 | Links |
|---|---|---|---|
| Dataset | [CRASAR-U-DROIDs · aerial building damage](https://huggingface.co/datasets/CRASAR/CRASAR-U-DROIDs) | 无人机正射影像、建筑轮廓及灾损标签，包括梅菲尔德龙卷。 | [Paper](data.md#ref-97fa9cee4821) |
| Dataset | [Regina Tornado Scenario Windspeed Maps](https://doi.org/10.25810/d0qa-2f46) | 加拿大里贾纳龙卷情景风速图。 | — |
| Supporting material | [Appendix C. Responses of selected groundcover plants to tornado damage.](https://doi.org/10.6084/m9.figshare.3517106) | 龙卷扰动后地被植物响应研究的附录。 | — |
| Dataset | [Data for "Predicting property damage from tornadoes with zero-inflated neural networks"](https://doi.org/10.6084/m9.figshare.6792206) | 用于估算龙卷财产损失的数据。 | [Paper](impacts.md#diaz2018) |
| Dataset | [Numerical analysis of fluid-body interaction considering vortex and tornado-like flows](https://doi.org/10.6084/m9.figshare.23259468) | 涡旋和类龙卷流作用下的流固耦合数值分析资料。 | [Paper](engineering.md#ref-e620815ec539) |
| Dataset | [Synthetic Aperture Radar as a Tool for Tornado Classification in Forested Areas](https://doi.org/10.6084/m9.figshare.30698444) | 加拿大林区龙卷的合成孔径雷达灾损分级资料。 | [Paper](impacts.md#ref-772d7a80001e) |
| Dataset | [Canada Tornado Treefall Semantic Segmentation](https://doi.org/10.34740/kaggle/dsv/16270613) | 加拿大龙卷树倒区域语义分割数据。 | — |
| Dataset | [Alternatives for Resilient Communities: Tornado Model](https://doi.org/10.18434/mds2-3826) | 美国国家标准与技术研究院的社区韧性龙卷模型。 | — |
| Dataset | [RAPID: Tornado Damage to Steel Structures, Pampa, TX (November 2015)](https://doi.org/10.17603/ds2hx23) | 得克萨斯州潘帕龙卷的钢结构受损调查。 | — |
| Dataset | [Remote data collection for historic buildings damaged by the Nashville tornadoes in March 2020, in Documenting historic buildings damaged by the Nashville tornadoes in March 2020](https://doi.org/10.17603/ds2-d377-qm08) | 纳什维尔龙卷破坏历史建筑的远程勘察资料。 | — |
| Dataset | [Longitudinal Observations of Housing Recovery from 2011 to 2016, in Housing Recovery after the 2011 Joplin Tornado](https://doi.org/10.17603/ds2-9fq1-am39) | 乔普林龙卷后 2011 至 2016 年的住房恢复追踪资料。 | — |
| Dataset | [Pressure Measurements from Laboratory Study of Tornadic Loading on a Low-Rise Building Model Considering Transient Effects, in Assessment of Building Resiliency in Tornadoes Considering Transient Internal Pressure Effects](https://doi.org/10.17603/ds2-anew-7760) | 实验室模拟龙卷荷载的压力测量。 | — |
| Supporting material | [Instructions to Apply TornadoNET to 2011 Joplin Tornado and 2021 Mayfield Tornado Datasets, in TornadoNET: A Deep Learning Approach for Geospatial Data to Automate Housing Recovery Assessment](https://doi.org/10.17603/ds2-p294-gg97) | 将 TornadoNET 用于乔普林、梅菲尔德两场龙卷后住房恢复研究的操作资料。 | [GitHub](https://github.com/tuan-tran-24/tornadoNET) · [Paper](impacts.md#ref-a962b9e596ac) |
| Protocol | [A Protocol for Linking Survivor Stories to Forensic Engineering Studies of Tornadoes, in A Protocol for Talking with Survivors of Tornadoes](https://doi.org/10.17603/ds2-xjyf-nc93) | 将亲历者叙述与工程灾损证据相互核对的研究规程。 | [Paper](engineering.md#ref-5d7bcf66f9a9) |
| Dataset | [Soil moisture observations from shortwave infrared channels reveal tornado tracks: A case in December 10-11, 2021 tornado outbreak](https://doi.org/10.5281/zenodo.7648805) | 用短波红外土壤湿度信号识别龙卷路径的个例资料。 | [Paper](climatology.md#ref-6f2dc7eddb80) |
| Supporting material | [Supplemental Materials for "Tornado Loading on a Hyperbolic Paraboloid Tensile Membrane Using Large Eddy Simulation: Pressure Coefficients, Effect of Curvature, Translating Speed, and Comparison with ASCE 7-22"](https://doi.org/10.5281/zenodo.25536438) | 双曲抛物面膜结构龙卷荷载大涡模拟研究的补充材料。 | — |
| Supporting material | [DisasterWorld · simulation environments](https://disasterworld.github.io/) | 包含龙卷场景的多灾种搜救模拟基准项目页。 | [Paper](data.md#ref-ea3bec7bd372) |
| Dataset | [Incidents1M · disaster imagery](https://github.com/ethanweber/IncidentsDataset) | 多标签灾害图像和场景基准的项目仓库。 | [Paper](data.md#ref-30125d1a71eb) |
| Software | [ICS-209-PLUS · incident data pipeline](https://github.com/lisestdenis/ics209plus) | 整理美国多灾种应急事件的脚本。研究使用覆盖 1999–2020 年的第 2 版。 | [Paper](data.md#ref-b6f85e5b86da) |
| Software | [IN-CORE · Tornado impacts on electric networks](https://github.com/IN-CORE/pyincore/blob/37ede3cc4056b04f1dedf72586e03b6d4e0311de/pyincore/analyses/tornadoepndamage/tornadoepndamage.py#L27) | 电力网络受龙卷影响的分析模块。项目手册引用了相关研究，代码由 IN-CORE 团队维护。 | [Paper](engineering.md#ref-d48240943b3a) |
| Software | [Distribution poles · Tornado fragility curve](https://github.com/vaduraes/TemoaHurricane_V2/blob/cfe014564e53c18675f510bb6d7e926f2fd359dc/CreateDB_NC/InputData/FragilityCurvesData/fragility_curves_2023.py#L499) | 第三方项目采用 Braik 等人研究的电杆易损性曲线。链接定位到引用原文的计算分支。 | [Paper](engineering.md#ref-0740b5f0b0aa) |
| Software | [TDAM · damage indicator classification](https://github.com/madiej6/TDAM) | 从地理数据识别建筑物对应的灾调损伤指标。项目尚在开发，完整损失预测功能未完成。 | — |
| Software | [Tornado text to trajectory · spatial inference](https://github.com/semantic-systems/tornado-text-to-trajectory) | 把文字描述与灾损几何范围对应，供地理人工智能研究从事件叙述推断影响范围。该项目仍在整理数据。 | — |

## Warnings & society / 预警与社会影响

| Type | Release | 用途与范围 | Links |
|---|---|---|---|
| Dataset | [Tornado Quick Response Surveys](https://doi.org/10.7910/dvn/lebjht) | 龙卷发生后的快速调查资料。 | — |
| Protocol | [Tornado Hazard Experience Measure](https://doi.org/10.1037/t75128-000) | 龙卷灾害经历的测量量表。 | — |
| Protocol | [Bilingual Questionnaire, in Interview Instruments for a Qualitative Study of Spanish Speakers' Interpretations of Tornado Wireless Emergency Alerts](https://doi.org/10.17603/ds2-bmcn-4g13) | 灾后定性访谈使用的双语问卷。 | — |
| Dataset | [Nocturnal Tornado and Flash flood: Public Survey and Practitioner Interview Guide , in Improving warning reception and response to nocturnal tornadoes and Flash floods in the Southeast](https://doi.org/10.17603/ds2-s4z3-7j56) | 夜间龙卷和山洪预警的公众与从业者调查。 | — |
| Dataset | [Public Comprehension and Response to Tornado Emergencies](https://doi.org/10.17603/ds2-wder-c210) | 公众对龙卷紧急预警的理解与反应。 | — |
| Dataset | [Tornadoes in the News 2019–2026: article-level dataset and coverage tables](https://doi.org/10.5281/zenodo.23445944) | 2019 至 2026 年龙卷新闻报道数据与统计表。GitHub 链接指向通用新闻查询工具。 | [Source](https://huggingface.co/datasets/fliarbi/tornadoes-news-2019-2026) · [GitHub](https://github.com/fliarbi/prism-news-api) · [Paper](social.md#ref-31b726a819ad) |
| Dataset | [Tornado Alley Map: 50,464 Tornado Warnings by State](https://doi.org/10.5281/zenodo.24663421) | 美国各州龙卷预警的汇总地图。预警次数与确认事件数需分别统计。 | — |
| Dataset | [Research Data and Code for Empirical Diagnostics of Tornado Warning Records (2008–2025)](https://doi.org/10.5281/zenodo.24934435) | 美国 2008 至 2025 年龙卷预警覆盖分析数据和代码。 | — |
| Dataset | [Natural Hazards Twitter Dataset](https://github.com/Dong-UTIL/Natural-Hazards-Twitter-Dataset) | 多灾种社交媒体文本数据。数据仓库未计入论文代码量。 | [Paper](data.md#ref-3577d431d5d5) |
| Protocol | [Color-coded uncertainty in warning decisions](https://osf.io/4uc67/) | 动态龙卷预警情境下的决策实验。OSF 项目记录了研究假设。 | [Paper](social.md#ref-af53f7232e6d) |
