<p align="center"><img src="assets/banner.svg" alt="Awesome Tornado AI：从第一束雷达回波，到下一代龙卷智能。" width="100%"></p>

<h1 align="center">🌪 Awesome Tornado AI</h1>
<p align="center"><strong>一张持续生长的龙卷研究地图：理解、识别、检测、分级、预测与推理。</strong><br>物理机制 → 雷达证据 → 传统统计 → 深度学习 → 多模态智能体</p>
<p align="center"><a href="https://tornadolab.github.io/Awesome-Tornado-AI/">在线网站</a> · <a href="README.md">English</a> · <a href="papers/README.md">论文地图</a> · <a href="guides/READING_ROUTES.md">阅读路线</a> · <a href="RESOURCES.md">数据与工具</a> · <a href="SETUP.zh-CN.md">部署说明</a></p>

> **已收录 9580 条文献 · 15 个研究方向 · 1786—2026 · 检索快照 2026-12-27**
>
> **556 条已有方法注释，9024 条为待深入阅读的书目记录，140 条有作者或机构提供的代码入口。** 龙卷直接相关 8638 条、强对流与业务背景 925 条、可迁移天气 AI 17 条。检索范围广，但**尚未穷尽全领域**；元数据核验不等于全文精读或独立复现。

## 不只是一个很长的 README

**阅读论文：** [完整目录](papers/ALL_PAPERS.md) · [论文与 GitHub／代码索引](papers/CODE_INDEX.md) · [分主题浏览](papers/README.md) · [BibTeX](papers/references.bib) · [CSV](papers/catalog.csv)。

**探索网页：** [在线访问研究地图](https://tornadolab.github.io/Awesome-Tornado-AI/)。也可本地打开 `docs/index.html`，或运行：

```bash
python -m http.server 8000 --directory docs
# 浏览器打开 http://localhost:8000
```

网页带有中英文关键词搜索、研究方向/年份/研究范围/发表状态/代码筛选、随机追论文、6 条阅读路线、浏览器本地阅读清单及筛选结果 CSV 与 BibTeX 导出。不需要 npm、服务器数据库或 API key。配色与矢量图围绕雷达、涡旋和科研观测站设计；图案是装饰性原创图，不冒充实测雷达图。

网站已通过 **GitHub Pages 上线**，启用 HTTPS，并从 `main` 分支的 `docs/` 目录发布。更新和本地预览步骤见 [SETUP.zh-CN.md](SETUP.zh-CN.md)。

龙卷图包含旋转流线、漏斗摆动和尘粒动画，支持播放、暂停及离屏暂停。系统开启“减少动态效果”时默认暂停，仍可点击 **Play tornado** 主动播放。README 的 SVG 横幅也包含动画；不支持 SVG 动画的阅读器仍能显示静态图。

[中国龙卷年度研究 2018—2025](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=china-annual) 按龙卷发生年份排列。比较强度分布前，请先看各年的天气过程数、龙卷总数和有强度分级的样本数。

**第 0.10.0 版** · [筛查 1048 条候选](data/curation/2026-12-27-r6-screen.csv)，[新增 754 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.10.0)。另关联 17 条同作版本和 61 条相关记录，排除 169 条，47 条暂缺可靠出处。补入 [783 个公开 PDF](data/curation/2026-12-27-r6-pdf-checks.csv)，其中 450 个属于原有文献。新增 [22 个作者代码入口](papers/NEW_CODE_LINKS.csv)。

**按研究任务选读** · [图像与视频识别](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=recognition) · [雷达检测](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=detection) · [强度与分级](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=intensity) · [发生与路径预测](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=forecast) · [环境判别](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=environment) · [灾损评估](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=damage) · [传统方法](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=reference)

[211 条选读文献](papers/AI_TASKS.md) · [下载去重清单](papers/AI_TASKS.csv) · [2026 年选读](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=all&year=2026) · [同时有 PDF 和 GitHub](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=all&github=1&pdf=1) · [数据、模型与报告材料](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?materials=1)。[相关气象 AI](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=transfer) 单列雷达回波、闪电和综合强天气研究。

[检索式](data/curation/2026-12-27-r6-queries.csv) · [论文与代码检索](data/curation/2026-12-27-r6-github.csv) · [来源与核对记录](data/curation/2026-12-27-r6-search.json) · [400 份旧刊扫描件](data/curation/2026-12-27-r5-archive.csv) · [从目击记录到雷达观测](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=archive)

[原 1,742 条候选及最新链接](papers/REVIEW_1742.csv) 保留每条的判断依据。1,021 条新增、63 条版本、34 条配套材料、624 条排除。`matched_` 列属于所关联的文献。[浏览这批新增文献](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.4.0) · [GitHub 逐条检索清单](data/curation/2026-12-27-r5-github.csv) · [仅看有 GitHub 配套代码的条目](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.4.0&github=1) · [仅看有公开 PDF 的条目](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.4.0&pdf=1) · [12 篇带 GitHub 代码的论文](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=code) · [检索相关软件](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?related=1)

[本轮新增清单](papers/NEW_PAPERS.csv) · [226 条中文文献与匹配记录](data/curation/2026-12-27-r4-screen.csv) · [950 条 NOAA 馆藏记录](data/curation/2026-12-27-r3-screen.csv) · [4,325 条搁置及无 DOI 记录](data/curation/2026-12-27-screen.csv) · [5,064 条复核记录](data/curation/2026-12-27-r2-screen.csv) · [检索记录](guides/COLLECTION_LOG.md)

[检索 156 份数据、软件与配套资料](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) · [按用途浏览](papers/RESOURCES.md) · [下载资源目录](papers/RESOURCES.csv)。资源与文献分开计数。可用旧题名、arXiv 编号和 DOI 搜索合并后的论文。

[从结果中排除只有索引或引文出处的条目](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=source)

**查找全文和代码** · 全库 [3407 条有公开 PDF](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?pdf=1)，含预印本。[140 条有作者或机构的代码入口](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?code=1)，其中 [123 条指向 GitHub](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?github=1)，涉及 112 个不同仓库。[检索数据与工具](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) · [304 条配套资料及 132 条相关软件链接](papers/CODE_INDEX.md)

全库含 [1338 条会议摘要或报告](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?status=abstract)，可[从结果中排除](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?status=nonabstract)。[161 条的主链接指向题录索引](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=index)。另有 [7 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=reference)只查到已发表文章中的引文，可点 **Citing article** 查看引用出处。

**本轮选读** · 从[多普勒速度显示与实时预警](papers/radar.md#ref-63d40075c7bd)读到[神经模糊检测](papers/ml.md#ref-8bde6cc15414)和[基于 WSR-88D 的随机森林](papers/ml.md#ref-c49f7dc93f22)。再比较[按路径长宽推断强度](papers/ml.md#ref-29471c0875ed)、[卫星影像灾损测绘](papers/impacts.md#ref-53311bd78af2)与[街景影像灾后追踪](papers/dl.md#ref-32227e0d95b2)。

**延伸阅读** · [NOAA 龙卷检测算法改进报告](papers/radar.md#mccrone2026tda)和[中国组网雷达 TDA-RF](papers/ml.md#zeng2023tdarf)分别讨论检测参数与随机森林分类。[MRMS 与 EF 分级研究](papers/rating.md#cui2026mrms)比较不同强度分组。[Tornado4D](papers/sensing.md#zhu2026tornado4d)重建实验室涡旋。[盘古、风乌和伏羲的个例评估](papers/evaluation.md#luo2026env)检验提前 24 至 168 小时对龙卷环境的预报能力，不能把这个时间当成单次龙卷的预警提前量。

可从[钩状回波](papers/radar.md#zhao2026hook)、[组网雷达与随机森林](papers/ml.md#zeng2023tdarf)、[复数卷积网络](papers/dl.md#dong2026complexcnn)、[阜宁多波段雷达](papers/radar.md#liu2025funing2)、[EF 分级](papers/rating.md#cui2026mrms)和[天气大模型环境预报](papers/evaluation.md#luo2026env)开始。网站支持 DOI、arXiv 编号及 GitHub 路径检索，学位论文可单独筛选。

## 先按问题分，再按方法找

| # | 研究方向 | 条目 |
|---|---|---:|
| 01 | [物理基础与龙卷动力学](papers/foundations.md) | 2885 |
| 02 | [气候统计、环境与区域研究](papers/climatology.md) | 1292 |
| 03 | [雷达特征、识别与追踪](papers/radar.md) | 914 |
| 04 | [强度估计与灾损分级](papers/rating.md) | 204 |
| 05 | [统计学习与传统机器学习](papers/ml.md) | 133 |
| 06 | [深度学习检测与发生预测](papers/dl.md) | 45 |
| 07 | [概率预报、数值模式与业务应用](papers/forecast.md) | 724 |
| 08 | [数据集与基准](papers/data.md) | 80 |
| 09 | [多模态推理与智能体](papers/agents.md) | 13 |
| 10 | [灾后视觉识别与影响评估](papers/impacts.md) | 497 |
| 11 | [新型观测与传感](papers/sensing.md) | 522 |
| 12 | [评估、不确定性与综述](papers/evaluation.md) | 314 |
| 13 | [可迁移的天气 AI 方法](papers/transfer.md) | 12 |
| 14 | [风工程、结构荷载与抗灾设计](papers/engineering.md) | 979 |
| 15 | [预警传播、健康与社会响应](papers/social.md) | 966 |

网站也为每篇文献显示研究方法、输入、目标与预测时间窗。传统研究不是 AI 的陪衬：TVS、TDS、环境判据、EF 分级、人工警报验证，都决定了一个机器学习实验究竟在解决什么。

## 三种研究范围，不能混为一谈

**Direct**：直接研究龙卷的物理、检测、发生预测、等级或灾损。**Context**：强对流、区域模式、预报员工作流等直接背景。**Transfer**：可能迁移到龙卷研究的通用天气 AI，但不能因此声称已经在龙卷任务上有效。

例如，[TorNet](papers/data.md#tornet2025) 是 MIT Lincoln Laboratory 的雷达数据集；[AgentCaster](papers/agents.md#agentcaster2025) 研究的是带气象背景的区域龙卷预报；[RadarQA](papers/agents.md#radarqa2025) 评估雷达预报质量；[2026 年的概率反射率临近预报研究](papers/forecast.md#erickson2026)预测龙卷风暴中的雷达回波演变。它们都值得收录，但不是同一个标签、尺度与时间窗上的模型竞赛。

从 [1953 年钩状回波观测](papers/radar.md#stout1953)、[1970 年多普勒涡旋识别](papers/radar.md#donaldson1970)、[1971 年藤田原始报告](papers/rating.md#fujita1971)、[1978 年脉冲多普勒检测](papers/radar.md#brown1978)、[1996 年神经网络预测](papers/ml.md#marzban1996)，到 [三维多尺度深度学习](papers/dl.md#lagerquist2020)、[TPA](papers/ml.md#sandmael2023)、[TorDet](papers/dl.md#tordet2025)、[跨国雷达泛化评估](papers/evaluation.md#jiang2026) 和 [AgentCaster](papers/agents.md#agentcaster2025)，可以沿着方法谱系阅读，也可以从 [6 条学习路线](guides/READING_ROUTES.md) 开始。

物理与传统方法还包括 [实验室涡旋](papers/foundations.md#ward1972)、[非超级单体龙卷模拟](papers/foundations.md#lee1997b)、[中国龙卷雷达同化](papers/forecast.md#chen2019funing)、[强度分级制度](papers/rating.md#doswell2009) 和 [预警长期检验](papers/evaluation.md#brooks2018)。近期智能方法包含 [ASTRA](papers/impacts.md#umeike2026)、[TORAL (formerly TornadoNet)](papers/impacts.md#tornadonet2026) 与 [视觉语言灾损解释](papers/agents.md#shakya2026)；灾后损伤识别与龙卷发生预测分别标注。

## 学术底线

[任务与评测指南](guides/TASKS.md) 专门处理容易混淆的地方：当前检测不等于未来发生预测；灾损等级不等于直接测得的风速；六种雷达变量不自动等于六个传感模态；区域天气模拟能力不等于龙卷事件级预报能力；缺少开放代码链接不代表代码不存在。

每条数据带来源、检查日期和核验级别。9 月首次扩充时补齐了 17 条作者名单。新增书目沿用期刊、机构或作者公开的元数据，作者不完整的条目已标记。正式投稿时仍需核对引用格式及后续更正。对 [Wurman 等人的强度研究](papers/rating.md#wurman2021) 保留了 2025 年更正来源；已识别出的同一工作版本合并计数。

## 持续扩充，而不是越积越乱

只维护 `data/papers.json`，然后自动生成网页数据、双语入口、主题目录、BibTeX 和 CSV：

```bash
python tools/validate.py
python tools/build.py
python tools/build.py --check
python -m unittest discover -s tests -v
```

新论文建议遵循 [贡献规范](CONTRIBUTING.md)。可选的 arXiv 发现脚本只生成“待人工审核队列”；不会自动把搜索结果当作可靠论文收入正式库，也没有默认开启定时任务。

早期观测、中文个例、非超级单体/水龙卷、数值模拟、风工程、卫星/闪电/次声、预警检验与社会影响均已扩充。接下来需要补足中文数据库、书籍和学位论文的检索，逐条完善书目记录的方法注释，并继续追查遗漏与版本关系；详见 [覆盖缺口与扩展路线](guides/RESEARCH_GAPS.md)。

## 致谢与授权

参考 [Awesome WeatherAI](https://github.com/HeQinWill/awesome-WeatherAI) 的领域资源组织、[Awesome AI4Earth](https://github.com/taohan10200/Awesome_AI4Earth) 的天气与气候研究分类、[Awesome 3D Gaussian Splatting](https://github.com/MrNeRF/awesome-3D-gaussian-splatting) 的可检索论文库设计，以及 [Awesome](https://github.com/sindresorhus/awesome) 的策展规范。没有复制它们的视觉素材或代码。

代码、网页与原创矢量素材采用 MIT；原创文字注释采用 CC BY 4.0。论文、数据集及第三方商标遵循原有权利和许可，见 [LICENSE](LICENSE)。引用索引本身可用 [CITATION.cff](CITATION.cff)，引用研究结论仍应引用原论文。

**用于研究检索与交流，不提供业务预警，也不应据此做紧急避险决策。**
