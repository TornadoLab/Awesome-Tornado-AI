# Collection log / 检索与搜集记录

## 2026-12-27 · 0.10.0 · 9,580 records

[专题选读](../papers/AI_TASKS.md) · [去重 CSV](../papers/AI_TASKS.csv) · [逐条决定](../data/curation/2026-12-27-r6-screen.csv) · [公开文档核对](../data/curation/2026-12-27-r6-pdf-checks.csv) · [代码检索](../data/curation/2026-12-27-r6-github.csv) · [来源、范围和仓库核验](../data/curation/2026-12-27-r6-search.json)

### 按任务查找龙卷 AI 论文

[图像与视频](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=recognition) · [雷达检测](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=detection) · [强度分级](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=intensity) · [发生与路径预测](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?ai=forecast)。211 条选读中有 49 条发表于 2026 年。各任务可交叉，CSV 按文献标识去重。

- [DeepNado 预印本](https://github.com/deepnado/deepnado/blob/4ba23c5d5e49914871dfe0a6d6f3bd30da342921/docs/paper/deepnado-temporal-paper.pdf) 使用此前约 15 分钟的 4 次体扫检测当前龙卷。[发生时刻试验](https://github.com/jakeryderv/tornado-onset/blob/a60b025482281af2c18a17635f58f97f86740f18/report.qmd) 则要求输入时还没有龙卷，研究 5 至 10 分钟后的发生。这两份作者自存材料分别列作预印本与报告。
- [Cui 等](https://doi.org/10.1029/2026JH001490) 对比不同 EF 强度分组。[Kim 等](https://repository.library.noaa.gov/view/noaa/74014) 区分 11 类非住宅建筑。前者研究龙卷强度，后者为灾调提供建筑类型。
- [MTP-Net](https://doi.org/10.1109/TGRS.2026.3705532) 研究未来位置。[White 与 Hill](https://doi.org/10.1175/AIES-D-25-0065.1) 研究未来 1 至 8 天的分灾种展望。[Clark 等](https://repository.library.noaa.gov/view/noaa/75340) 的 1 至 15 天展望针对综合强天气。
- [日本 BRIDGE 研究](https://doi.org/10.11532/jsceiiai.5.2_22) 比较低层涡旋分类器，测试单位为雷达样本。[2026 年智能雷达设计](https://doi.org/10.11532/jsceiiai.7.3_145) 测试轻量化模型的离线耗时，30 至 60 秒指计划中的观测更新周期。
- [M-DATING](https://github.com/feldmann-m/M-DATING) 识别中气旋。[StormScope](https://arxiv.org/abs/2601.17268v2) 预报强对流回波，提供[推理示例](https://github.com/NVIDIA/earth2studio/tree/b433a69608cbe9db22085ec72d17da93164e5dfa/examples/04_nowcasting)和[模型权重](https://huggingface.co/nvidia/stormscope-goes-mrms)。两种方法的评估都不能直接用于判断地面龙卷预警效果。
- [印尼单偏振雷达案例](https://doi.org/10.12928/telkomnika.v24i1.27451) 在同一案例内测试与留出整个案例测试时得到不同结果。比较方法前应检查训练和测试是否共享同一风暴。

### 候选如何产生

[五个数据库的查询和分页记录](../data/curation/2026-12-27-r6-queries.csv) 覆盖 OpenAlex、Crossref、arXiv、DataCite 和 Europe PMC。22,850 条返回记录按主标识聚合为 15,792 个检索键，3,537 个匹配原目录。在其余结果中以题名、摘要、出版类型和领域相关性初筛。另检索七种期刊的 13,656 条元数据，并追查 NSF PAR、NOAA 风暴预报中心与美国国家气象局技术档案、J-STAGE、海峡两岸气象会议、欧洲强风暴会议（ECSS）、欧洲雷达气象与水文会议（ERAD）、作者目录和公开项目。不同来源有交叉，检索有分页上限。这里只对列入候选表的记录作了逐条决定。

| 来源 | 新增 | 同作版本 | 相关记录 | 排除 | 待确认 |
|---|---:|---:|---:|---:|---:|
| 数据库初筛 | 293 | 11 | 32 | 58 | 46 |
| 期刊追查 | 44 | 0 | 0 | 109 | 0 |
| NSF PAR | 34 | 1 | 0 | 2 | 1 |
| NOAA SPC | 102 | 0 | 0 | 0 | 0 |
| 档案、机构、会议 | 276 | 5 | 29 | 0 | 0 |
| 项目手稿与报告 | 5 | 0 | 0 | 0 | 0 |
| 合计 | 754 | 17 | 61 | 169 | 47 |

新增 547 条直接龙卷研究、201 条背景文献、6 条可迁移方法。新增 346 个主 DOI 均核到注册目标。47 条待确认记录多为来源不明的转载、报告或机构条目，未计入文献总数。

### 全文和软件的证据

核验 962 条文档链接，按 SHA-256 去重后对应 933 个文件。会议合订本的链接直接定位到相关页面，哈希和页数对应整册。448 篇旧文、333 篇新文补入全文链接，另有 181 条摘要、海报或其他材料链接。[作者撤回说明](https://arxiv.org/abs/physics/0612216) 对应的旧稿不再列作在用全文，保留 [2008 年期刊版本](https://doi.org/10.1029/2007JD009027)。公开 PDF 从 2,625 个增至 3,405 个。未将任何论文全文复制到项目里。

GitHub 文件检索 2,034 次，另做 50 次公开仓库检索。按署名、论文自述和代码目录核对后，新增 22 个作者代码入口，含 20 个 GitHub 链接。全库 123 个主 GitHub 链接分属 112 个公开仓库，另核实了 10 个子目录。与代码相关的权重、输入数据、第三方工具和同作补充仓库单独显示。检索命中不证明作者关系，公开仓库也不保证实验可复现。

## 2026-12-27 · 0.9.0 · 8,826 records

[新增 193 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.9.0) · [245 条筛选决定](../data/curation/2026-12-27-r5-screen.csv) · [400 份旧刊档案](../data/curation/2026-12-27-r5-archive.csv) · [PDF 核验](../data/curation/2026-12-27-r5-pdf-checks.csv) · [检索与代码证据](../data/curation/2026-12-27-r5-search.json)

### 从目击记录到雷达观测

本轮按 DOI 比对 [Crossref 的 Monthly Weather Review 题录](https://api.crossref.org/journals/1520-0493/works)，检索 1873—2026 年返回的 41,788 条题名，原目录中有 807 个该刊 DOI。再按 [NOAA 作者与主题索引](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/mwr/MWRAuthorSubjectIndex1873_1935.pdf#page=351) 追查选定卷页。只查题名容易漏掉短讯。这些记录往往藏在 “Winds” 或 “Notes, Abstracts, and Reviews” 等栏目里。

| 线索 | 候选 | 新增 | 同作版本 | 排除 |
|---|---:|---:|---:|---:|
| 题名命中且 DOI 未列为主标识 | 163 | 140 | 5 | 18 |
| 索引、卷期及相邻页追查 | 78 | 49 | 0 | 29 |
| 印刷标题独立、未找到单独 DOI 的短讯 | 4 | 4 | 0 | 0 |
| 合计 | 245 | 193 | 5 | 47 |

108 条直接涉及龙卷，85 条涉及母风暴、观测、数值试验或术语背景。[阅读路线](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=archive) 从 [1878 年广州龙卷短讯](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/mwr/006/mwr-006-06-0005.pdf#page=2) 出发。1922 年得克萨斯州的 [11 条报告](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/mwr/050/mwr-050-04-0184b.pdf) 可能包含跨县重复上报。戈申县同一场风暴也有两篇分别分析[观测演变](https://doi.org/10.1175/MWR-D-11-00336.1)和[低层环流来源](https://doi.org/10.1175/MWR-D-11-00337.1)的论文。请分别统计文献、风暴、龙卷和报告。

另有 469 条旧记录得到更新。400 份历史档案中，399 份链接到完整记录，25 份据印刷版补充署名。卡斯伯特龙卷报告分在[第 110 页](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/mwr/037/mwr-037-03-0110b.pdf)和[第 111 页](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/mwr/037/mwr-037-03-0111a.pdf)，只计为资料。另补 4 份 UMBC 相关的论文公开副本。加上新增记录中的 65 份，全库增加 468 个 PDF 入口。

### 原 1,742 条候选的链接复核

[逐条决定及最新链接](../papers/REVIEW_1742.csv) 保留原始顺序、候选题名和排除或收录理由。以 `matched_` 开头的列指向目录里对应的正式记录。配套材料与论文可能有不同的作者或 DOI。

当时新增的 1,021 条文献里，967 条直接研究龙卷，54 条提供背景。全部有来源链接，1,018 条有 DOI，350 条有公开 PDF，850 条能列出作者或机构。三个未能确认 DOI 的条目保留期刊或高校页面。两条有已确认的代码，分别为 [UMBC 第八组](https://github.com/big-data-lab-umbc/cybertraining/tree/master/year-3-projects/team-8) 和 [TwisterForge](https://gitlab.inria.fr/geomerix/public/twisterforge)。另有三条关联教学或第三方软件。代码数量取决于可核查的归属证据。

[GitHub 逐条检索](../data/curation/2026-12-27-r5-github.csv) 覆盖 1,021 条新增、63 条版本和 34 条配套材料，共 1,118 条。用 1,115 个 DOI 和 3 个题名分别检索，68 次查询命中 198 项文件结果。很多结果是引文清单。另查了 59 个题名片段以及作者网页、课程和公开 PDF。[UMBC 项目页](https://cybertraining.umbc.edu/2020-program/) 将报告和后续论文与同一团队目录关联。团队代码含 13 个 Python 文件，未确定所有原始数据和图表脚本都在仓库内。

新增的三条作者代码链接包括这两篇 UMBC 文献和 [Kingfisher 冰雹轨迹模型](https://github.com/adams-selin/cm1_4dhailcast)。[相关软件](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?related=1) 单独筛选。其中包括依据 [NCAR 使用清单](https://github.com/NCAR/CM1/blob/38ea3449b33e9e8547419ef6959f2df8d1a75c63/docs/research_results.md) 关联 CM1 模型的 77 条文献。作者代码、基础模型、数据材料、第三方实现和实验复现是不同层次的证据。

## 2026-12-27 · 0.8.0 · 8,633 records

[查看 157 条新增中文文献](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.8.0) · [只看本轮新增且有公开 PDF 的文献](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.8.0&pdf=1) · [筛查清单](../data/curation/2026-12-27-r4-screen.csv) · [来源及核验记录](../data/curation/2026-12-27-r4-search.json)

本轮从 61 篇文献的参考文献表、[《气象科技进展》](https://cmalibrary.cn/amst/)等期刊目录、作者主页和中文题录中核对 226 条线索。136 条新增记录直接研究龙卷，21 条提供背景。另有 69 条与同一研究的其他记录关联。更新了 94 条已有记录，包括补充出处、作者和 [28 份公开 PDF](../data/curation/2026-12-27-r4-pdf-checks.csv)。

**如何读年度数据**　[2018 年](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?q=2018年中国龙卷活动特征)的评述把 10 次天气过程和 22 个龙卷分开统计。[2023 年](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?q=2023年中国龙卷活动及灾情特征)的评述分别统计陆龙卷、水龙卷和可以确定灾损等级的样本。跨年份比较之前，先检查分母及强度阈值。[2018—2025 年的八篇年度研究](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?route=china-annual)均有独立的中英文导读。2024 年对应的[《气象》论文](https://doi.org/10.7519/j.issn.1000-0526.2026.050701)和 [2025 年评述](https://qxkz.cbpt.cnki.net/portal/journal/portal/client/paper/956e32bdc857af8ba60c44ac0c041d5b)均在 2026 年发表。

**如何理解链接**　[只找到引文的 7 条记录](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=reference)可追溯到已发表文献中的参考文献表。网站和 BibTeX 均标明来源性质。[排除题录索引和二手引文](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?curation=source)后，部分期刊仍可能要求订阅。

The [publications and candidate sources](../data/curation/2026-12-27-r4-screen.csv) were compared using author names, original and translated titles, issue information, pagination and DOI registrations. Examples include the [Funing intensity study](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?q=ref-01b05bc3bdca) and the [2009 Taiwan Strait article](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?q=ref-c01f771fa5fe), whose Chinese edition has a different year and DOI.

The [resource directory](https://tornadolab.github.io/Awesome-Tornado-AI/#resources) now includes [DeepTornado-Benchmark](https://github.com/Tornado-AI/DeepTornado-Benchmark) and [JTang420/tornado](https://github.com/JTang420/tornado). Neither project was attributed to a publication. The separate code index still contains 115 works with a documented link to code.

## 2026-12-27 · 0.7.0 · 8,476 records

[本轮新增 455 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.7.0)，包括 305 篇期刊文章、149 份报告和 1 部会议文集。243 条直接研究龙卷，212 条提供相关背景。[查看附有可读 PDF 的新增文献](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.7.0&pdf=1)。

Six collections from the [NOAA archive](https://repository.library.noaa.gov/welcome) returned 47,747 collection memberships in [complete export batches](../data/curation/2026-12-27-r3-search.json). Metadata screening found 1,410 matching memberships and 950 distinct archive identifiers. A paper or report can belong to several collections. The [screening ledger](../data/curation/2026-12-27-r3-screen.csv) records one decision per identifier and keeps the link to the retained work.

| First signal | Reviewed | Added | Version | Companion | Excluded |
|---|---:|---:|---:|---:|---:|
| Title | 423 | 58 | 362 | 0 | 3 |
| Abstract | 327 | 283 | 7 | 1 | 36 |
| Keywords | 30 | 29 | 0 | 0 | 1 |
| Other metadata | 170 | 85 | 1 | 0 | 84 |
| Total | 950 | 455 | 370 | 1 | 124 |

A broad report can contain a tornado case even when the title names a larger event. Document checks covered 753 deposits, including 182 targeted text searches. Examples include [severe weather forecast parameters](https://repository.library.noaa.gov/view/noaa/6666) and an [Oklahoma predictability experiment](https://repository.library.noaa.gov/view/noaa/73128). Exclusions include incidental mentions, non-meteorological names, test records and grant notices. This search cannot detect every relevant chapter in image-only scans or unindexed collections.

A further 54 GitHub queries returned 451 distinct projects. Article statements, repository descriptions and file listings establish the link between a paper and [its code](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/87d559d787122ea8ad54533a1037f16adccdf794/papers/NEW_CODE_LINKS.csv). See [data and tools](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/87d559d787122ea8ad54533a1037f16adccdf794/papers/RESOURCES.md) for data archives, notebooks and protocols. The [PDF log](../data/curation/2026-12-27-r3-pdf-checks.csv) records page counts and hashes for the 460 newly linked documents. No archive files are redistributed here.

## 2026-12-27 · 0.6.0 · 8,021 records

[本轮新增 475 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.6.0)，其中 394 条直接研究龙卷，81 条提供背景。可[排除会议摘要和展示材料](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.6.0&status=nonabstract)查看其余 393 条。[数据和工具](https://tornadolab.github.io/Awesome-Tornado-AI/#resources)单列，点击关联文献即可打开对应论文。

Rechecked all 5,064 keys originally marked `screened_out` in the [10,652-record search](../data/curation/2026-12-26-screen.csv). The [ledger](../data/curation/2026-12-27-r2-screen.csv) keeps the initial reason alongside the new decision and evidence type. This completes the separate reviews of the three initial groups alongside the [1,742 deferred records](../data/curation/2026-12-26-r2-screen.csv) and the [75 withheld records](../data/curation/2026-12-27-screen.csv). Each of the latter ledgers retains the original snapshot.

| Initial reason | Reviewed | Added | Version | Companion | Excluded |
|---|---:|---:|---:|---:|---:|
| no title signal | 3,599 | 24 | 0 | 0 | 3,575 |
| notice, comment or update | 76 | 51 | 4 | 15 | 6 |
| other publication type | 626 | 198 | 117 | 62 | 249 |
| other usage | 321 | 122 | 8 | 0 | 191 |
| outside selected arXiv subset | 212 | 54 | 16 | 1 | 141 |
| previous excluded | 92 | 5 | 1 | 0 | 86 |
| previous merged_duplicate | 1 | 0 | 1 | 0 | 0 |
| scope, document type or edition | 137 | 21 | 5 | 1 | 110 |
| **Total** | **5,064** | **475** | **152** | **79** | **4,358** |

A broad exclusion by publication type missed archival observations, conference contributions, preprints and edited works. The second review also recovered papers in which a place name, a technical term or a different tornado-related meaning had triggered a keyword exclusion. The discovery tool now retains ambiguous titles and flags them for inspection. A shared title alone cannot establish that two works are the same.

The [evidence manifest](../data/curation/2026-12-27-r2-search.json) includes 123 title queries and 76 GitHub repository searches returning 423 distinct public projects. The 12 new code matches comprise eight new papers and four earlier entries. For instance, the [outbreak study](https://jds-online.org/journal/JDS/article/1356/info) identifies a [repository containing Tornado.R](https://github.com/adhi1000/discrete_extremes). A repository with only a readme was retained as supporting material.

The [document ledger](../data/curation/2026-12-27-r2-pdf-checks.csv) includes 196 files hosted by the NOAA Institutional Repository. Author names were corrected from the [Mahalik et al. paper](https://repository.library.noaa.gov/view/noaa/25111). The [Ward memorandum](https://repository.library.noaa.gov/view/noaa/31332) predates the journal article. Document labels identify earlier versions when established. No PDF is redistributed.

## 2026-12-27 · 0.5.0 · 7,546 records

[第 0.5.0 版新增的 2,754 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.5.0)中，1,028 条是会议摘要、海报或报告。网站可[只看本版其余 1,726 条](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?edition=0.5.0&status=nonabstract)。新旧条目共补充 533 个公开 PDF 链接，另核对 84 份配套文件。出现题名、年份或署名冲突时，优先用出版者的卷期和正文核对。

The 0.4.0 queue was already complete. This pass checks two different inputs from the original December retrieval. The 75 keys came from records marked `withheld`. The other 4,250 were the [OpenAlex work IDs](../data/curation/2026-12-26-openalex-no-doi.txt) with no DOI at retrieval, out of 10,792 unique works. Subsequent DOI recovery does not change the original input group.

| Source | Added | Version | Companion | Excluded | Total |
|---|---:|---:|---:|---:|---:|
| Withheld DOI | 10 | 60 | 2 | 3 | 75 |
| OpenAlex without DOI | 2,744 | 95 | 124 | 1,287 | 4,250 |
| Total | 2,754 | 155 | 126 | 1,290 | 4,325 |

The [decision file](../data/curation/2026-12-27-screen.csv) includes original search keys, source URLs, evidence types, reasons and catalog targets. The [manifest](../data/curation/2026-12-27-search.json) records checksums, metadata counts, changes to existing references and software checks. Screening combined title and publication metadata with targeted review of abstracts, proceedings, issue scans, repository records and papers. No systematic full-text review was performed. The discovery set does not establish exhaustive coverage.

### What changed

- The additions include 588 periodical contributions, 464 conference papers, 347 theses, 306 reports, 11 books, seven chapters, three preprints and 1,028 meeting abstracts or presentations. Of these, 2,574 are direct and 180 provide context. The edition adds 12 bilingual annotations and upgrades four earlier entries with source-based notes.
- 129 earlier entries received changes. For example, the [Balearic Islands study](../papers/impacts.md#ref-53311bd78af2) uses the publisher's 2025 byline and issue date. A [2009 radar assimilation manuscript](../papers/forecast.md#ref-4b7e141eee99) is filed under its 2011 final title. The record links both versions. Scans of [the 1913 Omaha account](../papers/foundations.md#ref-80a4829d1967) identify the periodical, volume and byline.
- The [file ledger](../data/curation/2026-12-27-pdf-checks.csv) records page counts and content fingerprints for 513 new and 20 previously indexed works with open PDFs, plus 84 supporting files. It excludes previously linked files. The public catalog contains no mirrored article text.
- 115 GitHub searches returned 1,205 distinct projects within the search caps. Matching used paper statements, author identities, repository contents and archived files. Newly linked projects include [kinetic energy](../papers/climatology.md#ref-62898fd489ac), [fatality tables and graphs](../papers/social.md#ref-f50f2c5292af), [compound hazard counts](../papers/climatology.md#ref-851fcc1ccd83) and [partial TDAM software](../papers/impacts.md#ref-93ddf8ce59e6). The [power analysis](../papers/climatology.md#ref-b087bf74adc0) links the release that identifies the paper and keeps both projects cited in the article. The TDAM project contains geospatial input utilities and a prediction stub. A missing project and a README-only release remain outside the code count.

## 2026-12-26 · 0.4.0 · 4,792 records

本轮逐一核对上轮暂缓的 1,742 个标识符，新增 [1,021 条文献](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/b4d33b02aea4b20bb7238bee6d56fc4d78163983/papers/NEW_PAPERS.csv)，合并 63 个重复版本，将 34 份配套资料关联到原文，排除 624 条。另修订旧库 664 条，移除两篇与气象龙卷无关的同名作品。现有 4,792 条，其中 4,637 条直接研究龙卷，144 条提供相关背景，11 条介绍可迁移方法。为新增的 91 条补写了中英文方法说明，全库共 292 条有注释，4,500 条为书目记录。另有 75 个在上轮标为 `withheld` 的标识符，未计入这批 `deferred` 候选。

The [original ledger](../data/curation/2026-12-26-screen.csv) is unchanged. The [follow-up ledger](../data/curation/2026-12-26-r2-screen.csv) maps every deferred identifier, including 81 carried forward from September, to one decision. The [manifest](../data/curation/2026-12-26-r2-search.json) stores the input hash, original reasons, links, searches, changes to earlier records and access exceptions. Filtering by `decision` reproduces this breakdown.

| Decision | Identifiers | Treatment |
|---|---:|---|
| `added` | 1,021 | Distinct records with a stable source. 967 directly address tornadoes and 54 provide context. |
| `version` | 63 | Alternate registrations, translations, preprints or other versions linked to one record. |
| `companion` | 34 | Corrections, related documents and research coverage linked to their underlying records. |
| `excluded` | 624 | Each row retains the reason and source. Examples include 340 homonyms or unrelated vortex applications, 129 news or editorial items without identifiable research or an event account, and 44 publication reviews. |
| **Total** | **1,742** | **One decision per input identifier, none pending in this queue.** |

### New research and access

The additions span 14 categories and include 707 journal records, 103 reports, 71 theses, 65 chapters, 44 conference contributions and 31 preprints. The journal count includes short observations and correspondence. Of 292 records dated 2026, 46 entered in this round. For historical titles shared by several accounts, compare the venue, byline, year and page or article number before merging.

| Question | Examples added in this edition |
|---|---|
| What can radar identify during a typhoon? | [Polarimetric phased-array radar during Mangkhut](../papers/radar.md#ref-76d94f3c6411) · [Storm survey and weather radar in Shandong](../papers/radar.md#ref-a6f456cabd0a) |
| How do observations inform ratings? | [Near-ground winds](../papers/rating.md#ref-a6503c678f78) · [Damage assessment in Brazil](../papers/rating.md#ref-3fbed8321d67) |
| How do prediction methods differ? | [Short-range forecasting in European Russia](../papers/forecast.md#ref-898b66a81be5) · [Environmental soundings and machine learning](../papers/ml.md#ref-e5858abe368e) · [Real-time storm-based deep learning](../papers/dl.md#ref-caec26409c39) |

Metadata sources overlap. Of the 1,742 identifiers, 1,598 had Crossref metadata, 1,700 had OpenAlex records, 73 had DataCite metadata and 1,739 had Handle targets. Of the additions, 467 had an abstract or repository description, 1,018 have registered DOI fields and 193 lack a confirmed byline. The original identifiers of three unresolved DOIs remain searchable through the ledger and the record caveats. Two NIST records use Crossref metadata because their registered files were unavailable. This accounts for three NIST identifiers, including an alternate version.

[Open PDFs](https://tornadolab.github.io/Awesome-Tornado-AI/#collection?pdf=1) cover 230 additions and 481 earlier records. We checked file signatures and source identity through DOI, title, version, author or institutional evidence. The files may be manuscripts or preprints. Abstracts, summaries and partial files alone do not qualify. Some access conditions may change.

### Paper and software matches

The [39 new links](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/b4d33b02aea4b20bb7238bee6d56fc4d78163983/papers/NEW_CODE_LINKS.csv) comprise 29 GitHub matches across 24 additional repositories, nine archived software releases and one GitLab project. Of these, 38 links enrich earlier records. The new GitLab link is on the [TwisterForge author's site](https://jiongchen.github.io/). We could not inspect its source tree. The original search did not confirm a GitHub release for the 1,021 additions. The [0.9.0 follow-up](../data/curation/2026-12-27-r5-github.csv) linked the [UMBC team’s implementation](https://github.com/big-data-lab-umbc/cybertraining/tree/master/year-3-projects/team-8) to its report. The author-cited TorU repository returned 404 and stays outside the count.

Across 189 GitHub searches, up to 100 results per query returned 2,013 unique public repository names. Another 34 DataCite queries returned 145 distinct records. The [code index](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/b4d33b02aea4b20bb7238bee6d56fc4d78163983/papers/CODE_INDEX.md) gives the scope of each release and lists ten materials links separately. It includes 73 paper links to 68 GitHub repositories, one GitLab link, nine archived releases and one Code Ocean capsule. Multiple survey papers share one repository with separate folders. No software was run to reproduce the studies.

### Corrections to earlier records

The 3,773 previous records plus 1,021 additions, less two retirements, give 4,792 active records. A [terrain point filter](https://isprs-annals.copernicus.org/articles/X-4-W1-2022/429/2023/) and [literary criticism](https://www.nature.com/articles/s41599-017-0022-3) used the term outside this collection's scope. Among the 664 records updated, 91 moved to a more appropriate category. For example, a keyword rule had found “mental” inside “environmental” and “experimental”. The manifest records each category change. Previously shared topic links lead to the corrected entry or a retirement notice.

## 2026-12-26 · 0.3.0 · 3,773 records (archived)

本轮保留原有 930 个条目 ID，补入 2,843 条，更新 27 条已有记录。按研究范围，3,673 条直接涉及龙卷，89 条提供强对流等背景，11 条属于可迁移方法。按阅读深度，201 条有方法与任务说明，3,572 条只核对到题录层面。历史短报、学位论文、会议论文和预印本都计入总数。246 条的出版或预印本年份为 2026，其中本轮新增 131 条。

The [search manifest](../data/curation/2026-12-26-search.json) records query strings, page counts, caps, old-ID changes and code checks. The [screening ledger](../data/curation/2026-12-26-screen.csv) records 10,652 identifier decisions. Each accepted record has a source link. A single study can have a DOI, an arXiv ID and alternative editions. The ledger counts these identifiers separately.

| Discovery source | Coverage and limits |
|---|---|
| Crossref | 9,713 distinct DOIs across the search. The nine single-term title searches for tornado, tornadoes, tornadic, tornadogenesis, mesocyclone, mesocyclones, waterspout, waterspouts and landspout reached their reported totals. Supplemental searches have caps. After two rejected sort requests, a pre-1951 filter returned 282 items. |
| OpenAlex | 10,792 distinct works. The DOI comparison used 6,542 distinct DOI strings. The remaining 4,250 works without DOIs did not enter the automatic DOI comparison. |
| arXiv | Title and abstract searches yielded 272 distinct accession numbers. Reconcile journal versions and earlier postings before using publication counts. |
| Journals, institutions and DataCite | Added 46 records from Chinese journal sites, 17 university theses and two NOAA reports. Five journal records use their publisher page without a DOI. These searches have narrower coverage than the English-language title pass. |

### What entered the catalog

- The 2,843 additions comprise 2,503 journal records, 169 chapters, 137 conference items, 17 theses, 15 preprints and two reports. Of these additions, 2,789 directly address tornadoes, 53 supply context and one describes a transferable weather model.
- 37 additions have original method notes. The annotated total rose by 38 because an existing record was also upgraded. Topic and geographic tags for bibliography-only records are provisional and often reflect wording in the title.
- Of 86 candidates held in September, three entered the catalog, one links to a companion record, one remains withheld and 81 remain deferred. The full ledger includes 1,742 deferred and 75 withheld identifiers across all sources. These queues may contain further duplicates or unrelated material.
- In 0.3.0 the [paper and code index](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/3b49496e3731f6e5a10c838fea9591073303b102/papers/CODE_INDEX.md) had 45 links, including 44 GitHub destinations. Release scope varies from demonstration notebooks and inference code to larger research pipelines. Separate [data and software resources](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/3b49496e3731f6e5a10c838fea9591073303b102/RESOURCES.md) are outside that count.

### Examples to explore

| Question | Starting points |
|---|---|
| What did early observers document? | [An account from 1786](https://www.jstor.org/stable/1005202) |
| How has radar detection changed? | [NOAA technical report](https://repository.library.noaa.gov/view/noaa/76538) · [2026 update](https://repository.library.noaa.gov/view/noaa/76539) · [Chinese random-forest detection study](https://rdqxxb.itmm.org.cn/cn/article/doi/10.16032/j.issn.1004-4965.2023.071) |
| How can radar observations be compared with damage ratings? | [MRMS and EF ratings](https://doi.org/10.1029/2026JH001490) |
| What do recent models predict? | [Tornado4D](https://arxiv.org/abs/2611.31435) · [Forecasting environments favorable for tornadoes](https://arxiv.org/abs/2611.31564) and [its analysis code](https://github.com/Mixtures-0218/Examine-ML-based-Models-Tornadic-Environment-Prediction-Performance). A favorable environment alone does not establish a tornado occurrence. |

This release covers selected databases, languages and publication types. Source metadata and targeted primary-source checks support discovery. Remaining gaps include non-DOI material, local and non-English archives, ambiguous historical titles and full-text checks. See the [protocol](SEARCH_PROTOCOL.md) and [open questions](RESEARCH_GAPS.md). No result has been independently reproduced.

---

## Archived snapshot · September 2026

Snapshot: **2026-09-29**. The collection contains **930 records**, spanning **1872–2026** and **15 directions**: **163 annotated** and **767 bibliographic**. Each entry links to a primary publication or institutional record. **20 entries have verified code links: 19 GitHub links and one Code Ocean archive.** See the generated [code index](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/e8ebf6f01f7545d408e30c1b9738eaba39b29573/papers/CODE_INDEX.md) and [statistics](https://github.com/TornadoLab/Awesome-Tornado-AI/blob/e8ebf6f01f7545d408e30c1b9738eaba39b29573/data/stats.json).

“Annotated” means that an original description of the task, method and inputs is present. It does not mean full-text audit or independent reproduction. “Bibliographic” means that identity and topical relevance were screened from the title, venue and deposited metadata; methods and findings remain unextracted. These labels can be filtered in the web explorer and are exported in CSV.

## How this edition was expanded

| Stage | Retrieval and screening | Outcome |
|---|---|---|
| Initial publisher/author searches | AMS, NOAA, NASA, UCAR, journal and institutional pages; classical-to-modern method searches | Original 67 records expanded to 155; 88 additions and 17 completed author lists. |
| 2026 arXiv sweep | Exact title/abstract query for tornado/tornadic, submitted 2026-01-01 through 2026-09-29; limit 200 | API reported 24 results. Five were already indexed; 19 new candidates were screened, with 11 included and eight excluded. These additions are already included in the 155 above. |
| Broad bibliography pass | 36 query families; 33 successful responses, three HTTP 429 failures; 40–200 results requested per query | 1,000 distinct matching titles/DOIs retrieved; 949 new candidates screened. After version review: 770 included records, 92 excluded, 86 pending, one merged duplicate. |
| Primary-source follow-up | Classic vortex dynamics and Chinese journal/institutional pages | Five additional annotated papers; three of the broad-pass records upgraded to annotated. |
| Code/publication follow-up | Author project pages, publisher code sections, CVF and NOAA repositories | 20 total code links; ASTRA and TorDet publication metadata reconciled; Shakya et al. linked to its CVPR 2026 workshop publication; Weather-R1 matched to the official ICASSP program. |

The arithmetic is **155 + 770 + 5 = 930**. The 770 broad-pass additions now comprise three annotated and 767 bibliography-only entries. The 163 annotated entries comprise the first 155, those three upgrades and five follow-up additions. Stage counts must not be added twice.

## Queries and decisions that can be inspected

- [Initial expansion](../data/curation/2026-09-29-expansion.json): individual added identities, source URLs and metadata corrections.
- [arXiv query and decisions](../data/curation/2026-09-29-arxiv.json): exact query URL, date window, requested limit, reported result count and inclusion/exclusion reasons.
- [Broad bibliography audit](../data/curation/2026-09-29-bibliography.json): successful query URLs and caps; every new candidate's DOI, title, topic and decision; failed query names are retained.
- [Primary-source follow-up](../data/curation/2026-09-29-source-followup.json): additional Chinese/classical sources, annotation upgrades, code provenance and the workshop publication update.

The broad pass covered historical/cited/recent work, radar and polarimetry, mesocyclones, intensity, forecasting, statistical ML, deep learning, multimodal work, remote-sensing damage, numerical and laboratory simulations, wind engineering, fragility, debris, waterspouts, nonsupercell/QLCS/tropical-cyclone tornadoes, environments, climatology, warnings, health/social response, regional studies, infrasound/lightning, assimilation, field campaigns and Chinese keywords.

Crossref's relevance search for multiword queries can return unrelated titles. The provider's `total` field is not a count of relevant tornado papers. Candidates were restricted by tornado-related titles and manually screened using title/venue evidence. Software called Tornado, Tornado Cash, solar/optical tornadoes, generic optimization names and metaphorical uses were excluded. Ambiguous genre/identity and insufficient author/venue information remain pending rather than being counted as accepted literature.

The [code availability check](../data/curation/2026-09-29-code-availability.json) confirmed 19 GitHub repositories via the public API. The NowcastNet DOI resolved to Code Ocean, whose automated response was HTTP 403; no capsule download or execution is claimed. This audit also records the official ICASSP 2026 program entry for Weather-R1.

## Version and authorship decisions

- Brotzge, Erickson and Brooks' 2011 false-alarm paper has early-online DOI `10.1175/waf-d-10-05004` and final DOI `10.1175/waf-d-10-05004.1`. It is counted once; both sources are retained.
- ASTRA was available online on 6 August 2026 but assigned to a January 2027 issue. Its record uses the available-online year 2026 and retains arXiv:2602.14523. This is not a second paper.
- TorDet's 2026 journal volume uses a DOI containing 2025. A DOI suffix is not automatically the publication year or a preprint year.
- Shakya et al.'s arXiv paper and CVPR 2026 Workshops (AI4RWC) publication are one record, with both sources retained.
- The 1884 Science item “Tornado Predictions” has only `G.` in the deposited author field. Authorship remains incomplete; it is not assigned to Finley by inference.
- Two fire-tornado simulation presentations in the 2014 and 2015 Tohoku proceedings are retained as distinct bibliographic records with explicit unresolved content-overlap notes. They are not asserted to be independent experiments.

## Limits that remain

This is a substantial expansion, **not an exhaustive search of all tornado literature**. The broad retrieval was capped; historical, ML and East-Asia query attempts returned HTTP 429. Related successful queries still cover some of those topics, but do not prove completeness. Chinese full-text databases, dissertations, monographs, conference archives and non-English national collections have not been searched comprehensively. Most new entries have no method-level annotation yet. All repository links identified here are source-backed, but absence of a code link means “not verified,” not “no code exists.”

No experiments were reproduced, no full-text screening completeness is claimed, and live availability/retraction status was not individually audited for every external URL. A DOI link is a persistent publication identifier, not a guarantee of open full text. See the [search protocol](SEARCH_PROTOCOL.md) and [remaining work](RESEARCH_GAPS.md).
