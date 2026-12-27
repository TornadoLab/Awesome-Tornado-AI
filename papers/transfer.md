# Transferable weather AI

可迁移的天气 AI 方法 · 12 records · snapshot 2026-12-27

[Back to the catalog](README.md) · [Scope and evaluation](../guides/TASKS.md)

<a id="ref-11b41e719f86"></a>
### 2026 · Can LLM Agents Add Forecast Skill by Editing Network Weights? Lessons from a Thunderstorm-Nowcasting Experiment

Christoph Metzl; Kianusch Vahid Yousefnia; Tobias Bölle · *arXiv* · **preprint** · `transfer` · `annotated`

The authors ask language model agents to edit a trained neural network under a fixed protocol. They evaluate one selected edit on a held-out season.

研究让大语言模型智能体按预定协议修改已训练网络的权重，并把选出的修改放到独立季节上测试。目标是 3 小时后的闪电，适合参考实验设计。

- **Method / input:** LLM agents editing the weights of a convolutional model / A trained thunderstorm nowcasting network.
- **Target & horizon:** Lightning occurrence three hours ahead.
- **Reading caution:** Preprint. The only target here is lightning. Transfer to tornadoes remains untested.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2612.35333) · [DOI](https://doi.org/10.48550/arxiv.2612.35333) · [arXiv PDF](https://arxiv.org/pdf/2612.35333)

Code availability: not verified in this snapshot.

---

<a id="ref-b75119be5371"></a>
### 2026 · Environment-conditioned deep learning for severe convection nowcasting

Also indexed as *FuXi-Nowcast: Environment-conditioned deep learning for severe convection nowcasting*

Lei Chen; Zijian Zhu; Xiaoran Zhuang; Tianyuan Qi; Yuxuan Feng; Xiaohui Zhong; Hao Li · *npj Climate and Atmospheric Science* · **journal** · `transfer` · `annotated`

FuXi-Nowcast combines local observations with forecast environments to model growth and decay of convection. The evaluation covers April through July 2024.

伏羲临近预报结合精细观测和三维大气预报场，预测未来 12 小时内的反射率、降水、阵风和地面变量。论文在华东地区检验，提供推理和数据处理工具。

- **Method / input:** FuXi-Nowcast environment-conditioned deep learning / High-resolution observations and three-dimensional atmospheric forecasts.
- **Target & horizon:** Reflectivity, precipitation, gusts and surface fields up to 12 hours.
- **Reading caution:** No tornado label is evaluated here. The software release covers inference and data utilities.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1038/s41612-026-01558-7) · [arXiv](https://arxiv.org/abs/2512.08974) · [Code](https://doi.org/10.5281/zenodo.19911638) · [arXiv PDF](https://arxiv.org/pdf/2512.08974) · [Evidence](https://openalex.org/W7216340175) · [Evidence](https://doi.org/10.48550/arxiv.2512.08974) · [Evidence](https://arxiv.org/pdf/2512.08974#page=19)

Code availability: author-linked release above.

---

<a id="ref-f00d770dd5ea"></a>
### 2026 · Kilometer-scale convection-allowing model emulation using generative diffusion modeling

Jaideep Pathak; Yair Cohen; Piyush Garg; Peter Harrington; Noah Brenowitz; Dale Durran; Morteza Mardani; Arash Vahdat; Shaoming Xu; Karthik Kashinath; Michael Pritchard · *Science Advances · vol. 12 · no. 5 · eadv0423* · **journal** · `transfer` · `annotated`

StormCast emulates a convection-allowing numerical model. The publication links training examples, an archive and an earlier manuscript. A tornado application would need a separate diagnostic and event validation.

StormCast 用扩散模型模拟 HRRR，以一小时为步长推演 99 个大气变量。可以用这些场构造龙卷预报输入，仍需单独建立龙卷判据并用事件检验。

- **Method / input:** StormCast autoregressive generative diffusion model / HRRR atmospheric fields.
- **Target & horizon:** Hourly evolution of 99 atmospheric variables at kilometer scale.
- **Reading caution:** Model field fidelity does not quantify tornado detection or warning skill.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1126/sciadv.adv0423) · [arXiv](https://arxiv.org/abs/2408.10958) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/weather/regional_weather_diffusion) · [Open PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12857735.1/PMC12857735.1.pdf) · [Evidence](https://doi.org/10.48550/arxiv.2408.10958) · [Evidence](https://www.science.org/doi/10.1126/sciadv.adv0423) · [Evidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC12857735/) · [Evidence](https://pmc-oa-opendata.s3.amazonaws.com/PMC12857735.1/PMC12857735.1.pdf#page=17) · [Evidence](https://github.com/NVIDIA/physicsnemo/blob/main/examples/generative/stormcast/README.md) · [Evidence](https://github.com/NVIDIA/physicsnemo/blob/main/examples/weather/regional_weather_diffusion/README.md) · [Evidence](https://doi.org/10.5281/zenodo.15588531)

Code availability: author-linked release above.

---

<a id="ref-261a7e409ebe"></a>
### 2026 · Skillful Thunderstorm Forecasts Learned Directly from Observations

Also indexed as *Learning Accurate Storm-Scale Evolution from Observations*

Jaideep Pathak; Mohammad Shoaib Abbas; Peter Harrington; Corey Potvin; Adam Clark; Patrick Skinner; Aayush Gupta; Tao Ge; Suman Ravuri; Corey Adams; Noah Brenowitz; Alberto Carpentieri; Jason Stock; Jussi Leinonen; Zeyuan Hu; Oliver Hennigh; Nicholas Geneva; Mike Pritchard; Dale Durran · *arXiv · 2601.17268v2 · 30 October 2026* · **preprint** · `transfer` · `annotated`

StormScope learns to forecast evolving convective features directly from observations. The linked example runs inference. The separate training configuration identifies the earlier model version.

StormScope 从卫星、雷达和闪电观测学习强对流的短时演变。主仓库提供推理示例，附加仓库提供早期版本的训练配置。

- **Method / input:** StormScope generative nowcasting / Satellite, radar and lightning observations.
- **Target & horizon:** Storm evolution and strong radar echoes over the first two hours.
- **Reading caution:** The paper evaluates convective observables. Strong-echo forecast scores do not measure tornado warning skill.
- **Provenance:** full_text checked 2026-12-27; independently reproduced: false.

[Primary source](https://arxiv.org/abs/2601.17268) · [DOI](https://doi.org/10.48550/arxiv.2601.17268) · [Code](https://github.com/NVIDIA/earth2studio/tree/b433a69608cbe9db22085ec72d17da93164e5dfa/examples/04_nowcasting) · [arXiv PDF](https://arxiv.org/pdf/2601.17268v2) · [Research materials](https://huggingface.co/nvidia/stormscope-goes-mrms) · [Evidence](https://arxiv.org/abs/2601.17268v2) · [Evidence](https://arxiv.org/abs/2601.17268v1) · [Evidence](https://arxiv.org/pdf/2601.17268v2#page=19) · [Evidence](https://github.com/NVIDIA/physicsnemo/tree/d727d21513458b6d9421146b0adcaa05a6635d28/examples/weather/regional_weather_diffusion) · [Evidence](https://github.com/NVIDIA/physicsnemo/blob/d727d21513458b6d9421146b0adcaa05a6635d28/examples/weather/regional_weather_diffusion/README.md)

Code availability: author-linked release above.

---

<a id="aurora2025"></a>
### 2025 · A foundation model for the Earth system

Cristian Bodnar; Wessel P. Bruinsma; Ana Lucic; Megan Stanley; Anna Allen; Johannes Brandstetter; Patrick Garvan; Maik Riechert; Jonathan A. Weyn; Haiyu Dong; Jayesh K. Gupta; Kit Thambiratnam; Alexander T. Archibald; Chun-Chieh Wu; Elizabeth Heider; Max Welling; Richard E. Turner; Paris Perdikaris · *Nature* · **journal** · `transfer` · `annotated`

An adaptable foundation-model design to consider for transfer research.

地球系统基础模型的迁移设计参考；不把其通用能力当作龙卷任务实验证据。

- **Method / input:** Earth-system foundation model; Aurora / Diverse Earth-system data.
- **Target & horizon:** Multiple Earth-system forecast tasks.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://www.nature.com/articles/s41586-025-09005-y) · [DOI](https://doi.org/10.1038/s41586-025-09005-y) · [arXiv](https://arxiv.org/abs/2405.13063) · [Code](https://github.com/microsoft/aurora) · [arXiv PDF](https://arxiv.org/pdf/2405.13063) · [Evidence](https://api.crossref.org/works/10.1038%2Fs41586-025-09005-y)

Code availability: author-linked release above.

---

<a id="ref-dc6ffd381031"></a>
**2025 · MeteorPred: A Meteorological Multimodal Large Model and Dataset for Severe Weather Event Prediction**

Shuo Tang; Jian Xu; Jiadong Zhang; Yi Chen; Qizhao Jin; Lingdong Shen; Chenglin Liu; Shiming Xiang · *arXiv* · `preprint` · `transfer` · `bibliographic`

[Primary source](https://arxiv.org/abs/2508.06859) · [DOI](https://doi.org/10.48550/arxiv.2508.06859) · [arXiv PDF](https://arxiv.org/pdf/2508.06859)

Parent storm or related method. Check the original target before drawing conclusions about tornadoes.

---

<a id="ref-7d91f14c0899"></a>
### 2024 · Exploiting radar polarimetry for nowcasting thunderstorm hazards using deep learning

Nathalie Rombeek; Jussi Leinonen; Ulrich Hamann · *Natural Hazards and Earth System Sciences · vol. 24 · no. 1 · pp. 133–144* · **journal** · `transfer` · `annotated`

The study evaluates how polarimetric radar variables affect threshold probabilities for three thunderstorm hazards. Both software and a separate archive of patches and weights are available.

研究比较加入双偏振变量前后的雷暴灾害概率预报，按 5 分钟间隔预报未来 60 分钟的冰雹、闪电和强降雨。代码、样本和模型权重分开提供。

- **Method / input:** Recurrent convolutional hazard nowcasting / Swiss operational radar including polarimetric fields.
- **Target & horizon:** Hail, lightning and heavy rain in five-minute steps through 60 min.
- **Reading caution:** None of the three targets is a tornado. The underlying radar archive has separate access conditions.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.5194/nhess-24-133-2024) · [Code](https://github.com/MeteoSwiss/c4dl-polar) · [Open PDF](https://nhess.copernicus.org/articles/24/133/2024/nhess-24-133-2024.pdf) · [Research materials](https://doi.org/10.5281/zenodo.7760740) · [Evidence](https://nhess.copernicus.org/articles/24/133/2024/) · [Evidence](https://doi.org/10.5194/egusphere-egu23-12127) · [Evidence](https://openalex.org/W4322001589) · [Evidence](https://doi.org/10.5194/ecss2023-59) · [Evidence](https://openalex.org/W4323043499) · [Evidence](https://github.com/MeteoSwiss/c4dl-polar/blob/5e0e1658b5683142198d5bd45d1a1928679e7247/README.md) · [Evidence](https://nhess.copernicus.org/articles/24/133/2024/nhess-24-133-2024.pdf#page=9) · [Evidence](https://doi.org/10.5281/zenodo.6802292)

Code availability: author-linked release above.

---

<a id="bi2023pangu"></a>
### 2023 · Accurate medium-range global weather forecasting with 3D neural networks

Kaifeng Bi; Lingxi Xie; Hengheng Zhang; Xin Chen; Xiaotao Gu; Qi Tian · *Nature* · **journal** · `transfer` · `annotated`

Predicts atmospheric fields with a three-dimensional neural network. Later studies use these fields to assess tornado environments.

盘古气象用三维神经网络预报全球大气场。后续龙卷研究据此评估风切变和不稳定能量等环境量。

- **Method / input:** Pangu-Weather 3D Earth-specific transformer / Gridded upper-air and surface atmospheric fields.
- **Target & horizon:** Global medium-range weather forecasts.
- **Reading caution:** The original global model does not establish tornado occurrence skill. See the separate tornado-environment evaluations. The official repository distributes inference code, model links and pseudocode. Check the training and usage limitations.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[DOI](https://doi.org/10.1038/s41586-023-06185-3) · [arXiv](https://arxiv.org/abs/2211.02556) · [Code](https://github.com/198808xc/Pangu-Weather) · [arXiv PDF](https://arxiv.org/pdf/2211.02556) · [Evidence](https://api.crossref.org/works/10.1038%2Fs41586-023-06185-3) · [Evidence](https://www.nature.com/articles/s41586-023-06185-3)

Code availability: author-linked release above.

---

<a id="climax2023"></a>
### 2023 · ClimaX: A foundation model for weather and climate

Tung Nguyen; Johannes Brandstetter; Ashish Kapoor; Jayesh K. Gupta; Aditya Grover · *ICML / PMLR* · **conference** · `transfer` · `annotated`

Read for variable-aware pretraining and adaptation across datasets.

变量感知预训练与跨数据集迁移的参考，不宣称能直接解析龙卷尺度。

- **Method / input:** Transformer foundation model / Heterogeneous weather/climate variables.
- **Target & horizon:** General weather and climate transfer.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://proceedings.mlr.press/v202/nguyen23a.html) · [arXiv](https://arxiv.org/abs/2301.10343) · [Code](https://github.com/microsoft/ClimaX) · [arXiv PDF](https://arxiv.org/pdf/2301.10343)

Code availability: author-linked release above.

---

<a id="graphcast2023"></a>
### 2023 · Learning skillful medium-range global weather forecasting

Remi Lam; Alvaro Sanchez-Gonzalez; Matthew Willson; Peter Wirnsberger; Meire Fortunato; Ferran Alet; Suman Ravuri; Timo Ewalds; Zach Eaton-Rosen; Weihua Hu; Alexander Merose; Stephan Hoyer; George Holland; Oriol Vinyals; Jacklynn Stott; Alexander Pritzel; Shakir Mohamed; Peter Battaglia · *Science* · **journal** · `transfer` · `annotated`

A graph-based Earth-system modeling reference, not a resolved tornado model.

图神经网络全球天气预报代表方法，可借鉴结构，但不等于能解析龙卷。

- **Method / input:** Graph neural network; GraphCast / Global reanalysis.
- **Target & horizon:** Medium-range global weather.
- **Reading caution:** Bibliographic/abstract-level seed annotation; full-text methods, splits and performance have not been independently audited. The original author-linked GraphCast repository now redirects to google-deepmind/weathernext; select the GraphCast implementation/version within that evolving project. The original GraphCast repository now redirects to WeatherNext, which includes GraphCast.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://www.science.org/doi/10.1126/science.adi2336) · [DOI](https://doi.org/10.1126/science.adi2336) · [arXiv](https://arxiv.org/abs/2212.12794) · [Code](https://github.com/google-deepmind/weathernext) · [arXiv PDF](https://arxiv.org/pdf/2212.12794) · [Evidence](https://api.crossref.org/works/10.1126%2Fscience.adi2336) · [Evidence](https://github.com/google-deepmind/graphcast)

Code availability: author-linked release above.

---

<a id="nowcastnet2023"></a>
### 2023 · Skilful nowcasting of extreme precipitation with NowcastNet

Yuchen Zhang; Mingsheng Long; Kaiyuan Chen; Lanxiang Xing; Ronghua Jin; Michael I. Jordan; Jianmin Wang · *Nature* · **journal** · `transfer` · `annotated`

A transfer-method reference for combining physical constraints with generative prediction.

物理约束与生成模型融合的参考，不将强降水预测包装成龙卷发生预测。

- **Method / input:** Physics-conditioned generative modeling / Radar precipitation fields.
- **Target & horizon:** Extreme-precipitation nowcasting.
- **Reading caution:** Extreme-precipitation nowcasting is a transfer method, not tornado validation. The author-linked code and pretrained weights are a Code Ocean capsule, not an identified official GitHub repository. No independent reproduction was performed. The DOI resolves to Code Ocean capsule 3935105; automated retrieval returned HTTP 403 on 2026-09-29, so capsule execution/download was not verified.
- **Provenance:** metadata checked 2026-09-29; independently reproduced: false.

[Primary source](https://www.nature.com/articles/s41586-023-06184-4) · [DOI](https://doi.org/10.1038/s41586-023-06184-4) · [Code](https://doi.org/10.24433/CO.0832447.v1) · [Evidence](https://api.crossref.org/works/10.1038%2Fs41586-023-06184-4)

Code availability: author-linked release above.

---

<a id="dgmr2021"></a>
### 2021 · Skilful precipitation nowcasting using deep generative models of radar

Suman Ravuri; Karel Lenc; Matthew Willson; Dmitry Kangin; Remi Lam; Piotr Mirowski; Megan Fitzsimons; Maria Athanassiadou; Sheleem Kashem; Sam Madge; Rachel Prudden; Amol Mandhane; Aidan Clark; Andrew Brock; Karen Simonyan; Raia Hadsell; Niall Robinson; Ellen Clancy; Alberto Arribas; Shakir Mohamed · *Nature* · **journal** · `transfer` · `annotated`

A transferable generative forecasting and human-evaluation reference.

生成式雷达临近预报与人工评价的参考路线；降水技巧不代表龙卷预报技巧。

- **Method / input:** Deep generative radar nowcasting / Weather radar.
- **Target & horizon:** Precipitation nowcasting.
- **Reading caution:** Precipitation-field skill is not tornado-event skill. The linked release supplies pretrained generative models; existence of this repository is not a verification of a complete reproducible training pipeline. The project moved to the google-deepmind organization.
- **Provenance:** metadata checked 2026-12-27; independently reproduced: false.

[Primary source](https://www.nature.com/articles/s41586-021-03854-z) · [DOI](https://doi.org/10.1038/s41586-021-03854-z) · [arXiv](https://arxiv.org/abs/2104.00954) · [Code](https://github.com/google-deepmind/deepmind-research/tree/master/nowcasting) · [arXiv PDF](https://arxiv.org/pdf/2104.00954) · [Evidence](https://api.crossref.org/works/10.1038%2Fs41586-021-03854-z) · [Evidence](https://github.com/deepmind/deepmind-research/tree/master/nowcasting)

Code availability: author-linked release above.
