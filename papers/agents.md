# Multimodal reasoning & agents

多模态推理与智能体 · 13 records · snapshot 2026-12-27

[Back to the catalog](README.md) · [Scope and evaluation](../guides/TASKS.md)

<a id="ref-522e62e2e2f2"></a>
**2026 · A Locally-Hosted Agentic LLM Framework for Resilience-Focused Power System Planning**

Eric Keller; Jonathan M. Snodgrass; Thomas J. Overbye · *2026 58th North American Power Symposium (NAPS) · pp. 1–6* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/naps73692.2026.11799963) · [Evidence](https://openalex.org/W7242001165)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-ddae294b8d2b"></a>
### 2026 · A Multimodal Engineering GraphRAG Framework for Post-Wind-Event Building Assessment and Recovery Inference

Seyedeh Fatemeh Mirfakhar; Reda Snaiki; Rocio Lilen Segura · *arXiv* · **preprint** · `direct` · `annotated`

The authors connect photographed component damage with engineering evidence in a graph. The model distinguishes missing information from evidence of no damage and propagates uncertainty through a repair sequence.

作者把龙卷受损低层住宅的照片和勘察报告按建筑构件组织成图，区分没有证据与已确认无损伤，再沿维修任务之间的依赖关系估算停用时间及其不确定性。

- **Method / input:** Multimodal graph retrieval and Monte Carlo simulation / Reconnaissance reports and images of tornado-affected low-rise housing.
- **Target & horizon:** Post-event damage interpretation, repair actions and downtime.
- **Reading caution:** Preprint. Recovery estimates depend on the engineering assumptions and available inspection evidence. No field deployment was verified.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2610.28216) · [Preprint PDF](https://arxiv.org/pdf/2610.28216)

Code availability: not verified in this snapshot.

---

<a id="shakya2026"></a>
### 2026 · From Pixels to Semantics: A Multi-Stage AI Framework for Structural Damage Detection in Satellite Imagery

Bijay Shakya; Catherine Hoier; Khandaker Mamun Ahmed · *CVPR 2026 Workshops (AI4RWC)* · **conference** · `direct` · `annotated`

Combines image enhancement, object detection and a vision-language stage for damage interpretation, with experiments including a tornado-event subset.

将图像增强、目标检测和视觉语言解释结合，用于灾后建筑损伤分析，实验包含龙卷事件子集。

- **Method / input:** Super-resolution, object detection and vision-language interpretation / Pre- and post-disaster satellite imagery.
- **Target & horizon:** Post-event building-damage detection and semantic interpretation.
- **Reading caution:** CVF workshop publication and arXiv:2603.22768 identify the same work, counted once. Mixed-disaster test imagery and generated descriptions do not establish general tornado reasoning or physical localization accuracy. No independent reproduction.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://openaccess.thecvf.com/content/CVPR2026W/AI4RWC/html/Shakya_From_Pixels_to_Semantics_A_Multi-Stage_AI_Framework_for_Structural_CVPRW_2026_paper.html) · [arXiv](https://arxiv.org/abs/2603.22768) · [Code](https://github.com/Mamunahmed33/From-Pixels-to-Semantic) · [arXiv PDF](https://arxiv.org/pdf/2603.22768)

Code availability: author-linked release above.

---

<a id="weatherr12026"></a>
### 2026 · Weather-R1: Logically Consistent Reinforcement Fine-Tuning for Multimodal Reasoning in Meteorology

Kaiyu Wu; Pucheng Han; Hualong Zhang; Naigeng Wu; Keze Wang · *ICASSP 2026* · **conference** · `transfer` · `annotated`

A transferable reasoning-training method, not established tornado-detection evidence.

提供逻辑一致性的强化微调思路，但尚不能当成龙卷检测有效性的证据。

- **Method / input:** Reinforcement fine-tuning; VLM / Meteorological images and questions.
- **Target & horizon:** Meteorological reasoning consistency.
- **Reading caution:** Its WeatherQA is a different benchmark from Ma et al. (2024). Reinforcement fine-tuning is not the same task as adaptive radar scanning or operational tornado-warning control. Conference status checked against the official ICASSP 2026 accepted-paper program (paper 9095); final proceedings DOI not verified.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://www.cmsworkshops.com/ICASSP2026/view_paper.php?PaperNum=9095&bare=1) · [arXiv](https://arxiv.org/abs/2601.14044) · [Code](https://github.com/Marcowky/Weather-R1) · [arXiv PDF](https://arxiv.org/pdf/2601.14044)

Code availability: author-linked release above.

---

<a id="agentcaster2025"></a>
### 2025 · AgentCaster: Reasoning-Guided Tornado Forecasting

Michael Chen · *arXiv* · **preprint** · `direct` · `annotated`

Tests reasoning-guided agents on tornado-risk forecasting and explicit hallucination-related evaluation.

直接面向龙卷风险预报的智能体研究，关注风险区域、推理与幻觉评估。

- **Method / input:** Multimodal reasoning agents / Convection-allowing forecast maps and soundings.
- **Target & horizon:** 12–36 h tornado-risk polygon forecasting.
- **Reading caution:** This is forecast-map/sounding-based regional risk forecasting, not raw polarimetric-radar event detection. Peer-reviewed publication status was not established in this seed.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2510.03349) · [Code](https://github.com/agentcaster/agentcaster) · [Preprint PDF](https://arxiv.org/pdf/2510.03349) · [Evidence](https://arxiv.org/html/2510.03349v1) · [Evidence](https://huggingface.co/datasets/agentcaster/agentcaster) · [Evidence](https://openreview.net/forum?id=ZTQNYngIyF)

Code availability: author-linked release above.

---

<a id="ref-2e666a080f82"></a>
**2025 · Pixels and Predictions: Potential of GPT-4V in Meteorological Imagery Analysis and Forecast Communication**

John R. Lawson; Joseph E. Trujillo-Falcón; David M. Schultz; Montgomery L. Flora; Kevin H. Goebbert; Seth N. Lyman; Corey K. Potvin; Adam J. Stepanek · *Artificial Intelligence for the Earth Systems · vol. 4 · no. 1* · `journal` · `context` · `bibliographic`

[DOI](https://doi.org/10.1175/aies-d-24-0029.1) · [arXiv](https://arxiv.org/abs/2404.15166) · [arXiv PDF](https://arxiv.org/pdf/2404.15166) · [Evidence](https://journals.ametsoc.org/view/journals/aies/4/1/AIES-D-24-0029.1.xml) · [Evidence](https://doi.org/10.48550/arxiv.2404.15166)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="radarqa2025"></a>
### 2025 · RadarQA: Multi-modal Quality Analysis of Weather Radar Forecasts

Xuming He; Zhiyuan You; Junchao Gong; Couhua Liu; Xiaoyu Yue; Peiqin Zhuang; Wenlong Zhang; Lei Bai · *Advances in Neural Information Processing Systems 38 · pp. 145945–145975* · **conference** · `transfer` · `annotated`

Provides a radar-forecast assessment paradigm and the RQA-70K dataset.

评价雷达预报质量并生成描述性报告；不能当作已验证的龙卷识别模型。

- **Method / input:** Multimodal large language model / Radar forecast frames and sequences.
- **Target & horizon:** Quality analysis and descriptive forecast assessment.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.52202/085713-4385) · [arXiv](https://arxiv.org/abs/2508.12291) · [Code](https://github.com/hexmSeeU/RadarQA) · [arXiv PDF](https://arxiv.org/pdf/2508.12291) · [Evidence](https://api.crossref.org/works/10.52202%2F085713-4385) · [Evidence](https://papers.neurips.cc/paper_files/paper/2025/hash/beb667eee2fecb594dc3154950ef7aa4-Abstract-Conference.html)

Code availability: author-linked release above.

---

<a id="icmla2025damage"></a>
### 2025 · Structural Damage Detection Using AI Super Resolution and Vision Language Model

Catherine Hoier; Khandaker Mamun Ahmed · *2025 International Conference on Machine Learning and Applications (ICMLA)* · **conference** · `context` · `annotated`

Evaluates a super-resolution and vision-language workflow on imagery from multiple disasters, including a tornado case.

用视频复原模型增强图像，再让视觉语言模型判断建筑损毁，测试资料包含 2013 年美国摩尔龙卷和土耳其灾后影像。

- **Method / input:** Video Restoration Transformer and Gemma 3 vision-language model / Drone footage and satellite imagery including the 2013 Moore tornado.
- **Target & horizon:** Post-disaster structural damage assessment.
- **Reading caution:** Sensor and hazard differences matter. Evaluate the tornado subset separately.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1109/icmla66185.2025.00171) · [arXiv](https://arxiv.org/abs/2508.17130) · [arXiv PDF](https://arxiv.org/pdf/2508.17130) · [Evidence](https://api.crossref.org/works/10.1109%2Ficmla66185.2025.00171) · [Evidence](https://www.icmla-conference.org/icmla25/shortpapers.pdf)

Code availability: not verified in this snapshot.

---

<a id="ref-c7e8971c27a2"></a>
**2024 · Recursive Multi-agent Wind Structure Estimation Formulation**

Nafis Mohammad Nayeem; Imraan Faruque · *AIAA SCITECH 2024 Forum* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.2514/6.2024-2822) · [Evidence](https://openalex.org/W4391324728)

Bibliographic record. Consult the paper for methods and results.

---

<a id="weatherqa2024"></a>
### 2024 · WeatherQA: Can Multimodal Language Models Reason about Severe Weather?

Chengqian Ma; Zhanxiang Hua; Alexandra Anderson-Frey; Vikram Iyer; Xin Liu; Lianhui Qin · *arXiv* · **preprint** · `context` · `annotated`

A benchmark for ingredient-based multimodal reasoning, not raw-volume tornado detection.

多张诊断图与专家文本上的强对流推理评测；不是原始体扫龙卷检测。

- **Method / input:** Vision-language evaluation / Diagnostic images and expert forecast text.
- **Target & horizon:** Severe-weather reasoning and QA.
- **Reading caution:** Do not confuse this WeatherQA (Ma et al., 2024) with the identically named benchmark introduced in Weather-R1 (Wu et al., 2026). Later publication status was not independently established.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2406.11217) · [Code](https://github.com/chengqianma/WeatherQA) · [Preprint PDF](https://arxiv.org/pdf/2406.11217)

Code availability: author-linked release above.

---

<a id="ref-2bed19a9e48b"></a>
### 2023 · Harnessing AI for Scientific Illustration: Exploring Tornado Dynamics Through Midjourney

Hung-Cheng Chen · *2023 12th International Conference on Awareness Science and Technology (iCAST) · pp. 136–141* · **conference** · `context` · `annotated`

Explores whether generated images help explain a rotating storm. Visual plausibility alone cannot establish the wind or pressure field.

研究用生成式图像辅助讲解龙卷动力学。示意图可以展示涡旋形态，图像逼真程度无法验证真实风场和气压分布。

- **Method / input:** AI-assisted scientific illustration / Text prompts for scenes of tornado formation and structure.
- **Target & horizon:** Educational illustrations of tornado dynamics.
- **Reading caution:** Image generation and science communication only. No forecast or radar benchmark established.
- **Provenance:** metadata checked 2026-12-26; independently reproduced: false.

[DOI](https://doi.org/10.1109/icast57874.2023.10359310) · [Evidence](https://ieeexplore.ieee.org/document/10359310/)

Code availability: not verified in this snapshot.

---

<a id="ref-1c1bd5e17571"></a>
**2013 · Multiagent meta-level control for radar coordination**

Shanjun Cheng; Anita Raja; Victor Lesser · *Web Intelligence and Agent Systems: An International Journal · vol. 11 · no. 1 · pp. 81–105* · `journal` · `direct` · `bibliographic`

[DOI](https://doi.org/10.3233/wia-130264) · [Open PDF](https://mas.cs.umass.edu/Documents/WIAS_NetRads_Cheng.pdf) · [Evidence](https://openalex.org/W1506538356)

Bibliographic record. Consult the paper for methods and results.

---

<a id="ref-e8922b1aaa7d"></a>
**2010 · Multiagent Meta-level Control for a Network of Weather Radars**

Shanjun Cheng; Anita Raja; Victor Lesser · *2010 IEEE/WIC/ACM International Conference on Web Intelligence and Intelligent Agent Technology · pp. 157–164* · `conference` · `direct` · `bibliographic`

[DOI](https://doi.org/10.1109/wi-iat.2010.97) · [Open PDF](https://mas.cs.umass.edu/Documents/lesser/Cheng_IAT10.pdf) · [Evidence](https://openalex.org/W2084763257) · [Evidence](https://dblp.uni-trier.de/db/conf/iat/iat2010.html#ChengRL10) · [Evidence](https://openalex.org/W2487743205)

Bibliographic record. Consult the paper for methods and results.
