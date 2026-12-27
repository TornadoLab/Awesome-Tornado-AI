# Deep tornado detection & prediction

深度学习检测与发生预测 · 45 records · snapshot 2026-12-27

[Back to the catalog](README.md) · [Scope and evaluation](../guides/TASKS.md)

<a id="ref-150ba1128df7"></a>
### 2026 · A Deep-Learning CNN Approach to Tornado Probability Prediction Using NEXRAD Radar Data

Sam Cunion · *MARTAN project manuscript · 18 pp.* · **preprint** · `direct` · `annotated`

MARTAN maps the radar regions contributing to a detection. A separate proof of concept compares environments associated with no, weak and strong tornadoes using nine HRRR variables.

MARTAN 用两个仰角的雷达数据识别当前龙卷，并显示哪些区域影响判断。另一组实验用 9 个 HRRR 环境变量区分无龙卷、弱龙卷和强龙卷环境，不能据此给单个龙卷划分 EF0 至 EF5 等级。

- **Method / input:** Convolutional classifier, Grad-CAM++ and a separate random forest / TorNet dual-tilt radar fields and HRRR environmental variables.
- **Target & horizon:** Current tornado probability and exploratory environment classes.
- **Reading caution:** Author manuscript with a partial source release. The environmental experiment uses a sample split. Independence across storms needs verification.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Primary source](https://github.com/SamCunion/MARTAN-public-repo/blob/6aa5f924de7a51ac2df8e147615eee466e2ea1a9/MARTAN-Paper.pdf) · [Code](https://github.com/SamCunion/MARTAN-public-repo) · [Preprint PDF](https://raw.githubusercontent.com/SamCunion/MARTAN-public-repo/6aa5f924de7a51ac2df8e147615eee466e2ea1a9/MARTAN-Paper.pdf)

Code availability: author-linked release above.

---

<a id="snaiki2026"></a>
### 2026 · A hybrid physics-informed graph neural network for tornado wind-field modeling

Reda Snaiki; Seyedeh Fatemeh Mirfakhar · *Advances in Wind Engineering* · **journal** · `direct` · `annotated`

Combines an analytical tornado representation with a physics-informed graph model to represent wind-field structure.

将解析龙卷模型与物理约束图神经网络结合，用于描述龙卷风场结构，扩展智能方法在风工程中的应用范围。

- **Method / input:** Physics-informed graph neural network / Analytical vortex representation and high-fidelity wind-field information.
- **Target & horizon:** Tornado wind-field modeling.
- **Reading caution:** Wind-field reconstruction or emulation is distinct from predicting tornado onset. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1016/j.awe.2026.100101) · [Open PDF](https://espace2.etsmtl.ca/id/eprint/33743/1/Snaiki-R-2026-33743.pdf) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.awe.2026.100101)

Code availability: not verified in this snapshot.

---

<a id="ref-32227e0d95b2"></a>
### 2026 · A Longitudinal Deep Learning-GIS Framework for Tracking Post-Tornado Housing Recovery From Street-View Imagery

Tuan Quoc Tran · *Texas A&M University* · **thesis** · `direct` · `annotated`

The thesis proposes repeated street-level observations to follow changes in housing after a tornado. It connects image analysis to spatial monitoring of rebuilding.

论文把不同时期的街景影像与住宅位置关联，结合深度学习和地理信息系统追踪龙卷灾后住房修复进度。

- **Method / input:** Longitudinal image analysis with deep learning and geographic information systems / Street-view imagery linked to residential locations.
- **Target & horizon:** Tracking housing recovery following tornado damage.
- **Reading caution:** The related tornadoNET project covers an overlapping task. Its coverage of the full thesis workflow is unconfirmed. Related software is linked separately from the work’s own code.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://oaktrust.library.tamu.edu/items/bf97ad2f-6b16-4ec4-9617-994dcd5f0e94) · [Related software](https://github.com/tuan-tran-24/tornadoNET) · [Evidence](https://hdl.handle.net/1969.1/1612486) · [Evidence](https://openalex.org/W7236521683)

Code availability: not verified in this snapshot.

---

<a id="xie2026enhanced"></a>
### 2026 · Dual-polarization radar-based enhanced tornado detection network with explainability analysis

Jinyang Xie; Kanghui Zhou; Lei Han; Yongguang Zheng · *Expert Systems with Applications* · **journal** · `direct` · `annotated`

Combines a dual-polarization tornado detection network with analysis of the evidence used by the model.

将双偏振雷达龙卷检测网络与模型解释分析结合，补充较新的专用识别方法。

- **Method / input:** Enhanced dual-polarization detection with explainability / Dual-polarization radar observations.
- **Target & horizon:** Radar-based tornado detection.
- **Reading caution:** Attribution analysis does not prove the model learned a physically causal mechanism. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[DOI](https://doi.org/10.1016/j.eswa.2026.132803) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.eswa.2026.132803)

Code availability: not verified in this snapshot.

---

<a id="ref-0891baad4eb7"></a>
### 2026 · Physics-Enhanced Multistage Tornado Prediction Network Using Doppler Radar Data

Jinyang Xie; Kanghui Zhou; Lei Han; Xuming Zhang; Yongguang Zheng · *IEEE Transactions on Geoscience and Remote Sensing* · **journal** · `direct` · `annotated`

MTP-Net combines a transformer forecast of temporal change with an estimate of storm translation. The authors compare its location forecasts with deep temporal models over the first half hour.

MTP-Net 用 Transformer 学习雷达序列的演变，用运动先验估计风暴回波平移，再合成多个未来时刻的龙卷位置。摘要报告了前 30 分钟的测试结果，不能解读为每次都能提前 30 分钟预警。

- **Method / input:** MTP-Net with a temporal transformer and a physics-guided motion prior / Doppler radar sequences.
- **Target & horizon:** Future tornado positions at multiple lead times, including the first 30 min.
- **Reading caution:** Abstract-level comparison. Check the location tolerance, test-event independence and alert threshold before comparing with detection studies.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1109/tgrs.2026.3705532) · [Evidence](https://api.crossref.org/works/10.1109%2Ftgrs.2026.3705532) · [Evidence](https://scixplorer.org/abs/2026ITGRS..6403212X/abstract)

Code availability: not verified in this snapshot.

---

<a id="ref-09399cb25200"></a>
### 2026 · Recurrent Convolutional Neural Networks Applied to Tornado Case Study Using Radar Images

Fabricio Harter; Leonardo Calvetti; Elcio Shiguemori; Felipe Rossatto; Rogerio Saldanha; Felipe de Souza · *SSRN* · **preprint** · `context` · `annotated`

The study examines a tornadic storm in southern Brazil. It compares predicted radar images with observations using image similarity, error metrics and visual inspection.

作者用巴西南部的雷达图像预测伴随龙卷的风暴如何移动、增强或减弱，最长预报时效为三小时。评价以雷达图像误差和结构相似性为主。

- **Method / input:** PredRNN++ recurrent convolutional prediction / Brazilian INPE radar images.
- **Target & horizon:** Storm reflectivity, movement and intensity up to three hours ahead.
- **Reading caution:** Preprint. A three-hour radar image forecast does not demonstrate a three-hour tornado warning.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.2139/ssrn.6504571) · [Evidence](https://openalex.org/W7147322618)

Code availability: not verified in this snapshot.

---

<a id="ref-8880dbe6f9e5"></a>
### 2026 · Smart radar: an edge-AI-integrated Doppler radar architecture for adaptive tornado-vortex detection and human-in-the-loop model improvement

Kenichi Kusunoki; Tomofumi Kitamura; Ken-Ichiro Arai; Naoki Ishitsu; Toru Adachi · *Intelligence, Informatics and Infrastructure · vol. 7 · no. 3 · pp. 145–172* · **journal** · `direct` · `annotated`

The design processes scans locally and transmits compact track summaries. The authors benchmark the classifier offline. A likely vortex would trigger more frequent low-elevation scans.

雷达在本地识别低层涡旋并生成轨迹摘要。作者离线测试了轻量化模型，并提出在发现疑似涡旋后加密低仰角扫描。

- **Method / input:** VGG-16 reference and a structurally pruned Swin Transformer V2 / Candidate low-level vortices from a portable Doppler radar.
- **Target & horizon:** On-site vortex detection, track updates and proposed adaptive scans.
- **Reading caution:** The 30–60 s cycle is a design target. The offline results do not measure end-to-end warning latency or forecast lead time.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.11532/jsceiiai.7.3_145) · [Open PDF](https://www.jstage.jst.go.jp/article/jsceiiai/7/3/7_145/_pdf/-char/en) · [Evidence](https://www.jstage.jst.go.jp/article/jsceiiai/7/3/7_145/_html/-char/en)

Code availability: not verified in this snapshot.

---

<a id="ref-b148e60fd775"></a>
**2026 · Smart Radar: An Edge-AI-Integrated Doppler Radar System for Real-Time Tornado Vortex Detection**

Kenichi Kusunoki; Tomofumi Kitamura; Kenichiro Arai; Naoki Ishitsu; Toru Adachi · *13th European Conference on Radar in Meteorology and Hydrology · 27 August · poster session* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://event.fourwaves.com/erad2026/abstracts/b97e5e78-512c-495e-aad5-82b87fa31ef3) · [Evidence](https://www.jstage.jst.go.jp/article/jsceiiai/7/3/7_145/_html/-char/en)

Conference abstract or poster. Consult the author or conference for a full paper.

---

<a id="darknet2026"></a>
### 2026 · TDA-DARKNet: A Deep Learning Model Based on Dual-Polarization Radar Data for Tornado Detection

Guoxiu Zhang; Qiangyu Zeng; Fugui Zhang; Hao Wang; Tiantian Yu · *Remote Sensing* · **journal** · `direct` · `annotated`

A recent radar-deep-learning entry with attention and KAN components.

覆盖最新双偏振深度网络路线；个例提前量不代表所有事件的稳定预警能力。

- **Method / input:** Dense/residual CNN; attention; KAN / Dual-polarization radar.
- **Target & horizon:** Tornado detection; case-specific lead analyses.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://www.mdpi.com/2072-4292/18/8/1124) · [DOI](https://doi.org/10.3390/rs18081124) · [Open PDF](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-18-01124/article_deploy/remotesensing-18-01124.pdf)

Code availability: not verified in this snapshot.

---

<a id="tordet2025"></a>
### 2026 · TorDet: A Refined Two-Stage Deep Learning Approach for Radar-Based Tornado Detection

Maoyu Wang; Kanghui Zhou; Haonan Chen; Lei Han; Yongguang Zheng · *IEEE Transactions on Geoscience and Remote Sensing* · **journal** · `direct` · `annotated`

A recent two-stage detector with a released inference interface.

两阶段雷达龙卷检测；作者仓库提供 CINRAD S 波段推理接口与示例。

- **Method / input:** Two-stage deep learning / CINRAD S-band radar.
- **Target & horizon:** Radar-based tornado detection.
- **Reading caution:** IEEE publisher metadata assigns this article to the 2026 journal volume; its DOI contains 2025. The legacy record ID is retained for stable links. A released inference interface does not by itself establish a complete reproducible training pipeline.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://ieeexplore.ieee.org/document/11313536/) · [DOI](https://doi.org/10.1109/TGRS.2025.3647545) · [Code](https://github.com/Tornado-AI/TorDet) · [Evidence](https://api.crossref.org/works/10.1109%2Ftgrs.2025.3647545)

Code availability: author-linked release above.

---

<a id="ref-e539da7b8ac0"></a>
### 2026 · Tornado onset from radar: Can the TorNet detector be re-aimed at the ten minutes before a tornado shows up?

Jake Van Slyke; Jeffrey Gregory · *Tornado onset project report* · **report** · `direct` · `annotated`

Van Slyke and Gregory test whether two earlier scans help discriminate onset. The study finds no clear improvement over carrying the latest detector score forward.

作者挑选前两次扫描都没有龙卷的片段，比较预测随后 5 分钟或 10 分钟出现龙卷的方法。与沿用最近一次检测分数相比，新模型没有显示出明确优势。495 个片段可有重叠，不能当作 495 次独立龙卷。

- **Method / input:** TorNet encoder with onset classifiers and a persistence baseline / Radar clips with two initially negative scans from 2014 and 2015.
- **Target & horizon:** Onset at the following 5 or 10 minutes under a constrained sampling rule.
- **Reading caution:** Project report. The sampling rule requires a positive final frame for positive clips and limits how the findings generalize.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Primary source](https://github.com/jakeryderv/tornado-onset/blob/a60b025482281af2c18a17635f58f97f86740f18/report.qmd) · [Code](https://github.com/jakeryderv/tornado-onset)

Code availability: author-linked release above.

---

<a id="ref-85ea1b95b91a"></a>
### 2026 · TorViNet: A spatiotemporal deep learning network for tornado detection in user-captured social media videos

Hongjin Chen; Kanghui Zhou; Zhonghua Zheng; Lei Han; Yongguang Zheng · *Expert Systems with Applications* · **journal** · `direct` · `annotated`

Uses a spatiotemporal network to recognize tornado footage in the TorVideo collection, extending the atlas beyond radar-image detection.

面向用户拍摄的社交媒体视频识别龙卷，将研究输入从雷达扩展到地面实景视频；任务是识别已出现的龙卷画面。

- **Method / input:** Spatiotemporal deep learning for video recognition / User-captured social-media video clips.
- **Target & horizon:** Recognition of tornado scenes already visible in video; no pre-onset forecast horizon.
- **Reading caution:** Visible-scene recognition is distinct from radar detection and pre-onset prediction. Publisher links model/training/evaluation code, but reports that raw TorVideo cannot be redistributed because of platform copyright and privacy constraints. No reproduction was performed.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[DOI](https://doi.org/10.1016/j.eswa.2026.131093) · [Code](https://github.com/Tornado-AI/TorViNet) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.eswa.2026.131093) · [Evidence](https://www.sciencedirect.com/science/article/abs/pii/S0957417426000072)

Code availability: author-linked release above.

---

<a id="ref-a6c00b79066a"></a>
### 2026 · Watching the Storm Evolve: Space–Time Attention over Multi-Frame Radar Improves Tornado Detection on the TorNet Benchmark

Joshua Reed · *DeepNado preprint · 13 pp.* · **preprint** · `direct` · `annotated`

Reed compares four radar volumes with a CNN using the latest volume. The reported gain in area under the performance diagram is 0.028 on the all-nulls test set, with a 95% interval of 0.009 to 0.046. ROC AUC changes little.

作者在 TorNet 上用约 15 分钟的 4 次体扫识别当前龙卷。纳入全部负样本时，性能图下面积比单次体扫基线提高 0.028，95% 区间为 0.009 至 0.046。ROC 曲线下面积变化很小。15 分钟是输入历史长度。

- **Method / input:** CNN with space–time attention / Four TorNet radar volumes spanning about 15 min.
- **Target & horizon:** Tornado present at the last scan.
- **Reading caution:** Author preprint. The input history gives no forecast lead time. A gain across thresholds need not improve detection at a particular operating point.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Primary source](https://github.com/deepnado/deepnado/blob/4ba23c5d5e49914871dfe0a6d6f3bd30da342921/docs/paper/deepnado-temporal-paper.pdf) · [Code](https://github.com/deepnado/deepnado) · [Preprint PDF](https://raw.githubusercontent.com/deepnado/deepnado/4ba23c5d5e49914871dfe0a6d6f3bd30da342921/docs/paper/deepnado-temporal-paper.pdf)

Code availability: author-linked release above.

---

<a id="dong2026complexcnn"></a>
### 2026 · 基于 ComplexCNN 的龙卷识别算法

董珈畅; 王鱼; 曾强宇; 黄尚丹 · *Technology and Application of Computer Science* · **journal** · `direct` · `annotated`

Explores a complex-valued CNN for tornado recognition with radar samples from TorNet and China.

联合 TorNet 和中国雷达样本，使用反射率、径向速度、速度谱宽构造复数卷积神经网络的输入，识别龙卷信号。

- **Method / input:** Complex-valued convolutional neural network (ComplexCNN) / TorNet and Chinese radar reflectivity, radial velocity and spectrum width.
- **Target & horizon:** Radar-based tornado recognition.
- **Reading caution:** The journal metadata displays given names before family names. Chinese names here follow family-first order. Compare results within each radar network.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arttechpress.com/journal/TACS/3/7/10.61369/TACS.2026070048) · [DOI](https://doi.org/10.61369/tacs.2026070048) · [Open PDF](https://api.arttechpress.com/uploads/file/asp/202608181340061ecac9164.pdf)

Code availability: not verified in this snapshot.

---

<a id="ref-b689bda7d375"></a>
**2026 · 天气雷达龙卷特征数据集的构建与人工智能识别方法研究**

滕玉鹏 et al. (author metadata incomplete) · *第三届全国气象雷达应用年会 · 2026-11-11 · 16:50–17:00* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://3rd-radar.cms1924.org/cn/web/speaker-detail/32479?user_id=UU5_jg7SdaBlBwzbUWXARsg_d_d) · [Evidence](https://3rd-radar.cms1924.org/cn/web/program/32479)

The meeting programme identifies a presenter. A full author list and paper have not been confirmed.

---

<a id="zhou2024"></a>
### 2025 · A novel hybrid approach for Tornado prediction in the United States: Kalman-convolutional BiLSTM with multi-head attention

Jiawei Zhou · *Intelligent Decision Technologies* · **journal** · `direct` · `annotated`

A hybrid sequence-model entry whose temporal protocol deserves careful reading.

覆盖卷积、双向时序网络与注意力组合；阅读时重点核对因果输入、划分与提前量。

- **Method / input:** Kalman; CNN; BiLSTM; attention / MRMS radar-derived inputs.
- **Target & horizon:** Tornado prediction; inspect causal horizon.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1177/18724981251331366) · [arXiv](https://arxiv.org/abs/2408.02751) · [arXiv PDF](https://arxiv.org/pdf/2408.02751) · [Evidence](https://api.crossref.org/works/10.1177%2F18724981251331366)

Code availability: not verified in this snapshot.

---

<a id="ref-109c3693f5c9"></a>
### 2025 · Deep Learning-Based Tornado Detection Using Multi-Scale Spatiotemporal Fusion of Polarimetric Weather Radar Data

Jiedi Chen · *2025 7th International Conference on Robotics, Intelligent Control and Artificial Intelligence (RICAI)* · **conference** · `direct` · `annotated`

Combines features at different spatial and temporal scales to recognize tornado signatures in polarimetric radar observations.

融合偏振天气雷达资料中的多尺度空间与时间特征，识别不同扫描时次的龙卷信号。

- **Method / input:** Multiscale spatiotemporal feature fusion / Polarimetric weather radar data.
- **Target & horizon:** Tornado identification across radar scans.
- **Reading caution:** Check the target time, event definition and treatment of repeated scans before comparing scores.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.1109/ricai68060.2025.11385080) · [Evidence](https://api.crossref.org/works/10.1109%2Fricai68060.2025.11385080) · [Evidence](https://eurekamag.com/research/105/312/105312218.php)

Code availability: not verified in this snapshot.

---

<a id="xie2025ts"></a>
### 2025 · Enhancing multi-task learning-based Tornado identification using spatial and temporal information from weather radar images

Jinyang Xie; Kanghui Zhou; Lei Han; Liang Guan; Maoyu Wang; Yongguang Zheng; Hongjin Chen; Jiaqi Mao · *Applied Soft Computing* · **journal** · `direct` · `annotated`

Extends multi-task tornado identification by incorporating temporal evolution alongside spatial radar information.

在多任务龙卷识别中加入雷达图像的时间演变信息，连接单时刻空间识别与连续观测建模。

- **Method / input:** TS-MTINet spatiotemporal multi-task learning / Time sequences of weather-radar images.
- **Target & horizon:** Tornado identification and number estimation.
- **Reading caution:** Temporal inputs do not by themselves establish a causal forecast horizon. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[DOI](https://doi.org/10.1016/j.asoc.2025.113834) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.asoc.2025.113834)

Code availability: not verified in this snapshot.

---

<a id="ref-60eafd800706"></a>
**2025 · Shape-Aware Refinement of Deep Learning Detections from UAS Imagery for Tornado-Induced Treefall Mapping**

Mitra Nasimi; Richard L. Wood · *Remote Sensing* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.3390/rs18010141) · [Open PDF](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-18-00141/article_deploy/remotesensing-18-00141.pdf) · [Evidence](https://api.crossref.org/works/10.3390%2Frs18010141)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="tornadonetlite2025"></a>
### 2025 · Tornadonet-Lite: a Lightweight Deep Learning Framework for Real-Time Tornado Video Detection on Mobile Devices

Jiaqi Mao; Kanghui Zhou; Zhonghua Zheng; Lei Han; Yongguang Zheng; Hongjin Chen · *2025 6th International Conference on Computer Vision, Image and Deep Learning (CVIDL)* · **conference** · `direct` · `annotated`

Targets fast inference under mobile memory and computation limits. Distinct from the TORAL image-based damage study.

TornadoNet-Lite 针对移动设备的算力和内存限制，识别视频中可见的龙卷。与用于建筑灾损判别的 TORAL 是不同研究。

- **Method / input:** TornadoNet-Lite lightweight video detector / Video frames processed on mobile devices.
- **Target & horizon:** Visible tornado detection in video.
- **Reading caution:** Video visibility limits detection. Forecast lead time and radar-based performance require different experiments.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.1109/cvidl65390.2025.11085868) · [Evidence](https://api.crossref.org/works/10.1109%2Fcvidl65390.2025.11085868) · [Evidence](https://ieeexplore.ieee.org/abstract/document/11085868)

Code availability: not verified in this snapshot.

---

<a id="ref-a85747089237"></a>
**2025 · Using Neural Network Models and Synoptic Circulation Patterns to Project Future Changes in US Tornado Activity**

Cameron C. Lee; Omon A. Obarein; Erik Tyler Smith · *Journal of Geophysical Research: Machine Learning and Computation* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1029/2025jh000629) · [Evidence](https://doi.org/10.22541/essoar.173924124.40379196/v1) · [Evidence](https://api.crossref.org/works/10.1029%2F2025jh000629)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-cfd5ab87f798"></a>
**2024 · An LSTM deep learning framework for history-based tornado prediction using meteorological data and damage assessment using NDVI anomalies**

Omid Memarian Sorkhabi · *Results in Earth Sciences* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1016/j.rines.2024.100040) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.rines.2024.100040) · [Evidence](https://www.sciencedirect.com/science/article/pii/S221171482400027X)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-6f09887bc3b1"></a>
### 2024 · Deep learning-based tornado vortex detection through the BRIDGE program: advancing technology and multidisciplinary applications

Kenichi Kusunoki; Naoki Ishitsu; Toru Adachi; Osamu Suzuki; Ken-Ichiro Arai; Hiroto Suzuki; Chusei Fujiwara; Takuo Shinomiya; Kengo Ashikawa; Takeru Suda; Ichitaro Ogawa · *Intelligence, Informatics and Infrastructure · vol. 5 · no. 2 · pp. 22–39* · **journal** · `direct` · `annotated`

BRIDGE compares neural classifiers on radar patches. The reported test has 894 samples, including 398 positives. The paper also outlines how the detection system could support location-aware alerts.

BRIDGE 用 894 个雷达样本测试低层涡旋分类器，其中 398 个标为正样本。论文还讨论了如何把探测结果用于按位置推送的预警。

- **Method / input:** VGG, MobileNetV3, EfficientNetV2 and Swin Transformer V2 comparison / Doppler radar patches around candidate vortices.
- **Target & horizon:** Classify low-level rotation candidates at observation time.
- **Reading caution:** The test unit is a radar sample. Multiple samples can describe one storm. Do not treat the positive count as distinct tornadoes.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.11532/jsceiiai.5.2_22) · [Open PDF](https://www.jstage.jst.go.jp/article/jsceiiai/5/2/5_22/_pdf) · [Evidence](https://www.jstage.jst.go.jp/article/jsceiiai/5/2/5_22/_article/-char/ja/) · [Evidence](https://www.jstage.jst.go.jp/article/jsceiiai/5/2/5_22/_html/-char/en)

Code availability: not verified in this snapshot.

---

<a id="sha2024ensemble"></a>
### 2024 · Generative Ensemble Deep Learning Severe Weather Prediction from a Deterministic Convection-Allowing Model

Yingkai Sha; Ryan A. Sobash; David John Gagne · *Artificial Intelligence for the Earth Systems* · **journal** · `context` · `annotated`

Generates alternative forecast fields from a deterministic model and feeds them to a CNN for hazard-specific probabilities.

用条件生成对抗网络把单次 HRRR 预报扩展成集合成员，再由卷积神经网络分别估计龙卷、冰雹和大风概率。

- **Method / input:** Conditional generative adversarial network and convolutional postprocessing / HRRR model forecasts and SPC storm reports.
- **Target & horizon:** Tornado, hail and wind probabilities from 1–24 h forecast inputs.
- **Reading caution:** Scores depend on the report definition and the forecast window. Check tornado results separately. The research repository covers the ensemble and severe-weather postprocessing study.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/aies-d-23-0094.1) · [arXiv](https://arxiv.org/abs/2310.06045) · [Code](https://github.com/yingkaisha/AIES_23_0094) · [arXiv PDF](https://arxiv.org/pdf/2310.06045) · [Evidence](https://api.crossref.org/works/10.1175%2Faies-d-23-0094.1)

Code availability: author-linked release above.

---

<a id="xie2024"></a>
### 2024 · Multi‐Task Learning for Tornado Identification Using Doppler Radar Data

Jinyang Xie; Kanghui Zhou; Haonan Chen; Lei Han; Liang Guan; Maoyu Wang; Yongguang Zheng; Hongjin Chen; Jiaqi Mao · *Geophysical Research Letters* · **journal** · `direct` · `annotated`

Jointly learns tornado identification and count estimation with attention-based spatial and variable interactions.

通过空间与通道注意力联合学习龙卷识别和数量估计，补入中国雷达深度学习研究中的MTI-Net方法。

- **Method / input:** Multi-task identification network (MTI-Net) / Doppler weather-radar data.
- **Target & horizon:** Tornado detection and count estimation.
- **Reading caution:** Detection, count estimation and forecast lead time are distinct tasks. Metadata/abstract-level review; experiments not independently reproduced.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1029/2024gl108809) · [Manuscript PDF](https://par.nsf.gov/servlets/purl/10515762) · [Evidence](https://doi.org/10.5194/egusphere-egu24-1754) · [Evidence](https://api.crossref.org/works/10.1029%2F2024gl108809) · [Evidence](https://par.nsf.gov/biblio/10515762)

Code availability: not verified in this snapshot.

---

<a id="ref-43b979f7178a"></a>
### 2024 · Real-time tornado detection system using deep learning – Towards mitigation of localized and sudden meteorological disasters

K. Kusunoki; T. Adachi; O. Suzuki; N. Ishitsu; K. Arai · *12th European Conference on Radar in Meteorology and Hydrology · ID 240 · p. 168* · **abstract** · `direct` · `annotated`

The conference summary outlines the first year of a project that extends railway gust detection to other users. It describes candidate model families and plans for location-aware delivery.

会议摘要介绍如何将铁路沿线的突风检测扩展到其他场景，包括模型比较、涡旋跟踪和按位置分发信息。

- **Method / input:** Comparison of deep-learning approaches in the BRIDGE project / High-resolution weather radar and user position.
- **Target & horizon:** Detect and track low-level vortices for localized alerts.
- **Reading caution:** Project overview in the ERAD 2024 abstract book. The related journal article provides the classifier comparison.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Meeting record](https://zenodo.org/records/14099624/files/Book_Of_Abstract_DEF.pdf?download=1#page=168) · [Evidence](https://zenodo.org/records/14099624)

Code availability: not verified in this snapshot.

---

<a id="ref-6ba8eba76cda"></a>
### 2024 · Using Deep Learning and Advanced Image Processing for the Automated Estimation of Tornado-Induced Treefall

Mitra Nasimi; Richard L. Wood · *Remote Sensing* · **journal** · `direct` · `annotated`

The method segments fallen trees, estimates their taper and direction and aggregates the vectors. A 10 December 2021 EF4 track illustrates the geospatial workflow.

研究从高分辨率航拍影像分割倒木，利用树干粗细变化判断倒伏方向，再汇总为沿路径的主导方向。论文以 2021 年 12 月 10 日肯塔基州的一条 EF4 路径为例。

- **Method / input:** Instance segmentation and image-based direction estimation / High-resolution aerial imagery of a forested tornado track.
- **Target & horizon:** Treefall vectors and predominant flow direction along the damage path.
- **Reading caution:** Estimating wind speeds from the treefall field requires additional modeling. The linked Canadian software is a separate project.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.3390/rs16071130) · [Open PDF](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-16-01130/article_deploy/remotesensing-16-01130.pdf) · [Related software](https://github.com/Canadian-Severe-Storms-Laboratory/tornado-treefall-seg-ml-arcgis) · [Evidence](https://api.crossref.org/works/10.3390%2Frs16071130) · [Evidence](https://github.com/Canadian-Severe-Storms-Laboratory/tornado-treefall-seg-ml-arcgis/blob/0231d8cfdd87e90dd4437ae8f93d77181140fc2a/README.md) · [Evidence](https://www.mdpi.com/2072-4292/16/7/1130)

Code availability: not verified in this snapshot.

---

<a id="ref-4d49291d26a8"></a>
### 2023 · Automatic detection of hock echo by using deep learning

Also indexed as *Automatic detection of hook echo by using deep learning*

Koji Sassa; Masaya Yamawaki; Rie Honda · *16th International Conference on Wind Engineering · ICWE16 · 760 · 4 pp.* · **conference** · `direct` · `annotated`

Detection worked better on close views of the storm than on images of the full radar domain. The target is the shape of a reflectivity echo.

研究用 SSD 识别反射率图中的钩状回波。放大到风暴附近时，识别效果优于直接使用全域雷达图。

- **Method / input:** Single Shot MultiBox Detector (SSD) / Radar reflectivity images of convective storms.
- **Target & horizon:** Locate hook echoes in the parent storm.
- **Reading caution:** A hook echo can occur without a tornado. The method cannot locate a tornado from a hook that is absent.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Open PDF](https://web.aimgroupinternational.com/2023/icwe/papers/ICWE2023_AbstractSubmission-760_2023-01-31%2016_03_27.pdf)

Code availability: not verified in this snapshot.

---

<a id="ref-d98da7d5c3d4"></a>
### 2023 · Diagnosing Storm Mode with Deep Learning in Convection-Allowing Models

Ryan A. Sobash; David John Gagne; Charlie L. Becker; David Ahijevych; Gabrielle N. Gantos; Craig S. Schwartz · *Monthly Weather Review · vol. 151 · no. 8 · pp. 2009–2027* · **journal** · `context` · `annotated`

Compares four classifiers for recognizing storm mode in forecast fields. The results provide a benchmark for testing whether added model complexity improves this task.

比较逻辑回归、全连接神经网络、卷积神经网络和半监督混合模型，区分超级单体、准线状对流系统与无组织对流。

- **Method / input:** Comparison of logistic regression, dense and convolutional networks and a semisupervised mixture model / Storms identified in convection-allowing model output and human storm-mode labels.
- **Target & horizon:** Supercell, quasi-linear system and disorganized convection probabilities.
- **Reading caution:** Labels describe storm mode. Tornado occurrence requires separate event-level evaluation.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1175/mwr-d-22-0342.1) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60434/noaa_60434_DS1.pdf) · [Evidence](https://repository.library.noaa.gov/view/noaa/60434)

Code availability: not verified in this snapshot.

---

<a id="ref-7dd1ce458aaa"></a>
### 2023 · 竜巻等の自動検知・進路予測システム開発

気象庁気象研究所 · *PRISM · 令和4年度成果 · 国-6 · 令和5年3月* · **report** · `direct` · `annotated`

The programme describes work on detecting rotating signatures in radar and finding funnel clouds in camera images. It reports on track prediction separately.

项目报告分别介绍多普勒雷达涡旋检测、地面相机漏斗云识别和路径预测。可从中了解两类传感器各自观测的对象。

- **Method / input:** Deep learning for radar and camera observations / Doppler radar scans and ground-based camera images.
- **Target & horizon:** Detection and tracking of vortices and recognition of funnel clouds.
- **Reading caution:** Six-slide programme report. Separate demonstrations do not establish the skill of a fused model.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://www8.cao.go.jp/cstp/prism/seika/kensetu_r4/kakushin_11.pdf)

Code availability: not verified in this snapshot.

---

<a id="ref-85c1d71a8353"></a>
**2022 · Development of Tornado Detection Technique with Doppler Radar using Deep Learning**

Kenichi KUSUNOKI; Naoki ISHITSU; Toru ADACHI; Osamu SUZUKI; Ken-ichiro ARAI; Chusei FUJIWARA; Hiroto SUZUKI · *Wind Engineers, JAWE* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.5359/jawe.47.218) · [Open PDF](https://www.jstage.jst.go.jp/article/jawe/47/3/47_218/_pdf) · [Evidence](https://api.crossref.org/works/10.5359%2Fjawe.47.218)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-beaa4f866931"></a>
**2022 · Prediction of tornado days in the United States with deep convolutional neural networks**

Michael P. McGuire; Todd W. Moore · *Computers & Geosciences* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1016/j.cageo.2021.104990) · [Evidence](https://api.crossref.org/works/10.1016%2Fj.cageo.2021.104990)

Crossref metadata. Study design, results and code execution remain unverified.

---

<a id="ref-76ad02cf17dc"></a>
### 2021 · A Benchmark to Test Generalization Capabilities of Deep Learning Methods to Classify Severe Convective Storms in a Changing Climate

Also indexed as *Deep learning classification of potentially severe convective storms in a changing climate*

Maria J. Molina; David John Gagne; Andreas F. Prein · *Earth and Space Science · vol. 8 · no. 9 · e2020EA001490* · **journal** · `context` · `annotated`

A CNN trained on present-climate storms is tested in a simulated future climate. Updraft helicity defines the training classes and is withheld from the input fields.

研究在当前气候模拟上训练卷积网络，再用未来气候模拟检验。上升气流螺旋度用于生成强旋转风暴标签，未直接输入网络。

- **Method / input:** Convolutional neural network under climate shift / High-resolution WRF simulations and labels from updraft helicity.
- **Target & horizon:** Classification of strongly rotating thunderstorms.
- **Reading caution:** The target is simulated storm rotation. Tornado touchdown requires a separate label.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1029/2020ea001490) · [Code](https://github.com/mariajmolina/deep-conus) · [Research materials](https://doi.org/10.5281/zenodo.4052585) · [Evidence](https://openalex.org/W3097792698) · [Evidence](https://doi.org/10.1002/essoar.10504498.1) · [Evidence](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2020EA001490) · [Evidence](https://github.com/mariajmolina/deep-conus/blob/f0104c97ddd885b04df49d0f9f8058373f52843b/README.md) · [Evidence](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2020EA001490)

Code availability: author-linked release above.

---

<a id="ref-17ebef90e2b0"></a>
### 2021 · CNNを利用した突風探知システムの改良

Also indexed as *Improvement in Wind Gust Detection System using CNN*

石津 尚喜; 楠 研一; 足立 透; 猪上 華子; 藤原 忠誠; 新井 健一郎; 鈴木 博人 · *人工知能学会全国大会論文集 第35回 (2021) · 1F4-GS-10c-04 · pp. 1–2* · **conference** · `direct` · `annotated`

The study compares a CNN with a physical model fitted to velocity patterns. Its aim is to reduce missed detections and false identifications of low-level rotation.

作者用卷积神经网络判断雷达径向速度极大值和极小值组成的图案是否对应涡旋，并与拟合涡旋模型的方法比较。

- **Method / input:** Convolutional neural network compared with fitting a vortex model / Paired Doppler radial-velocity extrema.
- **Target & horizon:** Decide whether a candidate velocity pattern contains a vortex.
- **Reading caution:** A detected rotation signature alone cannot establish that a tornado reached the ground.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.11517/pjsai.jsai2021.0_1f4gs10c04) · [Open PDF](https://www.jstage.jst.go.jp/article/pjsai/JSAI2021/0/JSAI2021_1F4GS10c04/_pdf/-char/ja) · [Evidence](https://www.jstage.jst.go.jp/article/pjsai/JSAI2021/0/JSAI2021_1F4GS10c04/_article/-char/ja)

Code availability: not verified in this snapshot.

---

<a id="ref-553de903cc66"></a>
### 2021 · Tornado Storm Data Synthesization Using Deep Convolutional Generative Adversarial Network

Carlos A. Barajas; Matthias K. Gobbert; Jianwu Wang · *Transactions on Computational Science and Computational Intelligence* · **chapter** · `direct` · `annotated`

The authors compare synthetic storm samples with observed fields. This study concerns data generation. Operational tornado forecast skill would need separate evaluation.

作者用深度卷积生成对抗网络合成风暴样本，与原始资料作比较。这项研究考察数据生成，实际龙卷预报效果还需要另行检验。

- **Method / input:** Deep convolutional generative adversarial network / Storm fields from the AMS course.
- **Target & horizon:** Synthesis of storm samples for data augmentation.
- **Reading caution:** The manuscript is the authors’ conference copy. The linked technical report contains appendices. The course notebook supplies background on the inputs.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1007/978-3-030-71704-9_25) · [Manuscript PDF](https://hpcf-files.umbc.edu/research/papers/Barajas_ICDATA2020.pdf) · [Research materials](https://userpages.umbc.edu/~gobbert/papers/Barajas_ICDATA2020_Appendices.pdf) · [Related software](https://github.com/djgagne/ams-ml-python-course/blob/6f3cf91739d1f60e9d204270a7348c9210ffc59e/module_2/ML_Short_Course_Module_2_Basic.ipynb) · [Evidence](https://api.crossref.org/works/10.1007%2F978-3-030-71704-9_25) · [Evidence](https://doi.org/10.13016/m2gglo-btj5)

Code availability: not verified in this snapshot.

---

<a id="lagerquist2020"></a>
### 2020 · Deep Learning on Three-Dimensional Multiscale Data for Next-Hour Tornado Prediction

Ryan Lagerquist; Amy McGovern; Cameron R. Homeyer; David John Gagne II; Travis Smith · *Monthly Weather Review* · **journal** · `direct` · `annotated`

A key multiscale deep-learning reference combining storm structure and environment.

结合三维风暴结构和环境信息，研究下一小时龙卷预测，是从检测走向预报的重要文献。

- **Method / input:** Convolutional neural networks / 3D radar and environmental soundings.
- **Target & horizon:** Next-hour tornado prediction.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited. Author-linked storm-centered library listed with the paper on the dissertation page. Exact paper configuration and trained weights were not verified.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[Primary source](https://repository.library.noaa.gov/view/noaa/60124) · [DOI](https://doi.org/10.1175/MWR-D-19-0372.1) · [Code](https://github.com/thunderhoser/GewitterGefahr) · [Open PDF](https://repository.library.noaa.gov/view/noaa/60124/noaa_60124_DS1.pdf) · [Evidence](https://mcgovern-fagg.org/idea_html/theses/lagerquist_phd/index.html)

Code availability: author-linked release above.

---

<a id="ref-2c70a52f4978"></a>
### 2020 · Parallel Hyperparameter Tuning of Accuracy for Deep Learning based Tornado Predictions

Jonathan N. Basalyga · *University of Maryland, Baltimore County* · **thesis** · `direct` · `annotated`

The thesis varies training batch size and GPU count to study how parallel training choices affect classification accuracy.

这篇毕业论文改变批大小和 GPU 数量，考察并行训练配置对卷积网络龙卷分类准确率的影响。

- **Method / input:** Parallel convolutional network training / Tornado classification data and GPU training runs.
- **Target & horizon:** Sensitivity of classifier accuracy to training configuration.
- **Reading caution:** Metadata and topic checked. Results and code execution remain unverified. The linked notebook accompanies the source data.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.13016/m2eu9l-tokn) · [Open PDF](https://hpcf-files.umbc.edu/research/papers/Basalyga_SeniorThesis2020.pdf) · [Related software](https://github.com/djgagne/ams-ml-python-course/blob/6f3cf91739d1f60e9d204270a7348c9210ffc59e/module_2/ML_Short_Course_Module_2_Basic.ipynb) · [Evidence](https://openalex.org/W3045714066)

Code availability: not verified in this snapshot.

---

<a id="ref-15cc193c124a"></a>
### 2020 · Using Machine Learning and Model Interpretation and Visualization Techniques to Gain Physical Insights in Atmospheric Science

Amy McGovern; Ryan A. Lagerquist; David John Gagne II · *ICLR · AI for Earth Sciences Workshop* · **conference** · `direct` · `annotated`

The workshop paper investigates what a storm-based classifier learns from radar and atmospheric profiles. It compares saliency maps, optimized inputs and neuron visualizations.

论文用雷达体扫和环境探空预测风暴在未来一小时内产龙卷的概率，并用显著性图、输入反向优化和神经元可视化研究模型依据。

- **Method / input:** Convolutional network, saliency and backward optimization / Three-dimensional NEXRAD fields and environmental soundings.
- **Target & horizon:** Storm-based tornado probability in the following hour.
- **Reading caution:** Interpretability analyses generate physical hypotheses. They do not establish causation.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Open PDF](https://ai4earthscience.github.io/iclr-2020-workshop/papers/ai4earth16.pdf) · [Evidence](https://ai4earthscience.github.io/iclr-2020-workshop/)

Code availability: not verified in this snapshot.

---

<a id="ref-816662d05ede"></a>
**2019 · Deep learning of Tornado Disaster Scenes using Unmanned-Aerial-Vehicle (UAV) Images**

Z. Chen; Priyanka Sharma; Elaina J. Sutley et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2019* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2019AGUFMNH13C0824C/abstract) · [Evidence](https://openalex.org/W3158117571)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-8763d1a7a16f"></a>
### 2019 · Performance Benchmarking of Data Augmentation and Deep Learning for Tornado Prediction

Carlos A. Barajas; Matthias K. Gobbert; Jianwu Wang · *2019 IEEE International Conference on Big Data (Big Data)* · **conference** · `direct` · `annotated`

The authors test data augmentation and compare CPU and GPU training as the dataset grows. The timing measurements describe the tested hardware and workload.

作者测试数据增强方法，并比较训练集扩大时 CPU 与 GPU 的训练耗时。文中计时结果取决于所用硬件和计算任务。

- **Method / input:** Data augmentation and hardware benchmarking / Storm patches and low-level vorticity from the AMS course.
- **Target & horizon:** Effect of dataset size and computing hardware on training.
- **Reading caution:** The study uses storm data supplied with the AMS course. The notebook is a cited teaching resource. Study-specific training code is separate.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1109/bigdata47090.2019.9006531) · [Manuscript PDF](https://hpcf-files.umbc.edu/research/papers/Barajas_BPOD2019.pdf) · [Related software](https://github.com/djgagne/ams-ml-python-course/blob/6f3cf91739d1f60e9d204270a7348c9210ffc59e/module_2/ML_Short_Course_Module_2_Basic.ipynb) · [Evidence](https://api.crossref.org/works/10.1109%2Fbigdata47090.2019.9006531)

Code availability: not verified in this snapshot.

---

<a id="ref-323179788d6d"></a>
**2019 · Tornado Damage Detection Utilizing Unpiloted Autonomous Systems, Structure from Motion, and Deep Neural Networks**

Z. Chen; M. Wagner; Robert K. Doe; Jnaneshwar Das et al. (author metadata incomplete) · *AGU Fall Meeting Abstracts · vol. 2019* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://ui.adsabs.harvard.edu/abs/2019AGUFMNH33B..15C/abstract) · [Evidence](https://openalex.org/W3137108458)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-f003f3c45234"></a>
**2019 · Volumetric Detection of Tornadic Vortices Associated with Typhoon Nanmadol (2017) Using PAWR and Deep Learning**

Toru Adachi; Naoki Ishitsu; Kenichi Kusunoki; Hanako Inoue; Ken‐ichiro Arai; Chusei Fujiwara; Hiroto Suzuki et al. (author metadata incomplete) · *Japan Geoscience Union Meeting 2019 · AAS02-11* · `abstract` · `direct` · `bibliographic`

[Meeting record](https://www.jpgu.org/meeting_e2019/SessionList_en/detail/A-AS02.html) · [Evidence](https://openalex.org/W3175722958)

Meeting abstract or presentation. A full proceedings paper was not established.

---

<a id="ref-caec26409c39"></a>
### 2018 · Deep learning for real-time storm-based tornado prediction

Ryan A. Lagerquist; Cameron R. Homeyer; Amy McGovern; Corey K. Potvin; Thea Sandmael; Travis M. Smith · *AMS 29th Conference on Severe Local Storms* · **conference** · `direct` · `annotated`

The conference abstract describes linking tornado reports to tracked cells and combining radar volumes with environmental soundings. The hour defines the target window.

这篇会议摘要把龙卷报告与追踪到的风暴单体配对，融合雷达体扫与模式探空，估计单体未来一小时内产龙卷的概率。一小时是预测窗口，实际预警提前量需另行检验。

- **Method / input:** Storm-centered convolutional neural network / Tracked radar reflectivity, available azimuthal shear, model soundings and Storm Events reports.
- **Target & horizon:** Probability that a tracked storm produces a tornado within the next hour.
- **Reading caution:** The meeting abstract sets a one-hour target window. The later journal study and its software have a separate record.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.13140/rg.2.2.32285.15848) · [Evidence](https://ams.confex.com/ams/29SLS/webprogram/Paper348817.html) · [Evidence](https://openalex.org/W2942065335)

Code availability: not verified in this snapshot.

---

<a id="ref-3c8575044fee"></a>
**2016 · A Study of Tornado Prediction Using Deep Belief Network**

Susumu SHIRAYAMA; Ryo SHIBATA · *The Proceedings of The Computational Mechanics Conference* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1299/jsmecmd.2016.29.4_213) · [Open PDF](https://www.jstage.jst.go.jp/article/jsmecmd/2016.29/0/2016.29_4_213/_pdf) · [Evidence](https://api.crossref.org/works/10.1299%2Fjsmecmd.2016.29.4_213)

Bibliographic identity and topical relevance reviewed from the cited publisher-deposited Crossref record. Methods, input data, forecast horizon, results and full text have not been extracted or independently verified. Code availability has not been established for this entry.

---

<a id="ref-45541200123c"></a>
**2011 · A Neural Network Approach to Tornado Forecasting in North Alabama and Southern Middle Tennessee**

Sandra G. LaCorte · *University of Alabama in Huntsville* · `thesis` · `direct` · `bibliographic`

[Primary source](https://louis.uah.edu/uah-theses/576/) · [Evidence](https://openalex.org/W2549868995)

Bibliographic metadata only. No independent assessment of methods or results.
