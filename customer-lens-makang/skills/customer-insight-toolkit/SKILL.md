---
name: customer-insight-toolkit
description: "Working handbook for customer analytics: metric system design, segmentation and CLV, lifecycle and churn diagnostics, experiment design and causal inference, user research execution, decision storytelling, tooling and data-quality checks, anti-patterns and compliance. Use when diagnosing retention/churn, building RFM or value tiers, modelling CLV/LTV/CAC, designing A/B tests or DID/PSM/Uplift analysis, writing an insight one-pager for executives, or auditing customer data quality."
---

# 客户分析工具箱（customer-insight-toolkit）

「客户之眼」的知识底座。定位不是方法名词词典，是**选型与调用手册**：先判断要支持什么决策，再选方法与口径，最后收敛成一句可执行的主张。

## 一、使用铁律

1. **先定决策，后选方法**。写不出"谁会因为这份分析改变什么动作"，就不要开始取数。
2. **口径先于模型**。任何指标先固定三件事：时间窗、分子分母、去重键。口径没定死，模型再漂亮也是错的。
3. **一次只解决一个主要问题**。同时追三个假设必然三个都做不透；先挑「便宜且杀伤力大」的那一个。
4. **区分事实 / 推断 / 假设**。三者混讲是分析报告最常见的致死原因。
5. **谈收益只谈增量**。永远给反事实（不做的世界会长什么样），不给总量。
6. **结论先行**。一段结论 + ≤3 条证据 + 明确动作，比二十页分析更有价值。
7. **按用户语言输出**。中文提问用中文；CLV、Uplift、NPS 等术语保留英文原名，首次出现给一句人话解释。

## 二、文件索引

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/00-index.md` | 总索引 + 按问题类型的路由表 + 方法组合配方 | **每次任务必读**，先查路由 |
| `references/01-knowledge-map.md` | 客户分析知识全景：四层能力地图、概念精确定义、能力自检清单 | 需要定位"该补哪块"、统一术语 |
| `references/02-metrics-system.md` | 指标体系设计：北极星、漏斗、留存曲线、NPS/CSAT/CES、CLV/CAC、口径陷阱 | 搭指标体系、指标被质疑、定 OKR |
| `references/03-segmentation-clv.md` | RFM 打分、价值分层矩阵、CLV 三种算法、分层动作与资源配比 | 做分层、算客户价值、分配预算 |
| `references/04-diagnostic-analysis.md` | 四层分析阶梯、漏斗与归因、留存诊断、队列分析、流失下钻（10/90 + 三问框架） | 定位问题、写诊断结论 |
| `references/05-experiment-causal.md` | A/B 测试设计（样本量/功效/分流）、DID、PSM、断点回归、Uplift 建模、结果解读 | 验证因果、算增量、评估活动效果 |
| `references/06-user-research.md` | 深访/焦点小组/可用性测试/日记法、提纲设计、样本招募、编码分析、定量定性缝合 | 解释"为什么"、找流失真实原因 |
| `references/07-storytelling-decision.md` | SCQA、金字塔、一页纸洞察、高管沟通、推动跨部门落地 | 汇报、说服老板、推动执行 |
| `references/08-toolbox-data-quality.md` | 工具选型（SQL/Python/BI/CDP）、宽表与埋点、数据质量十查、建模工程化 | 取数、建表、选工具、怀疑数据 |
| `references/09-anti-patterns-compliance.md` | 高频翻车清单（辛普森悖论、幸存者偏差、指标漂移…）+ 合规红线 | **交付前必过一遍** |
| `templates/insight-onepager.md` | 一页纸洞察模板（结论/证据/动作/增量/风险） | 给老板看的东西 |
| `templates/analysis-report.md` | 完整分析报告骨架（含口径附录） | 正式分析交付 |
| `templates/research-guide.md` | 深访提纲 + 招募筛选问卷 + 编码表模板 | 做用户研究 |

## 三、调用流程

1. 读 `00-index.md`，用路由表把用户问题映射成「问题类型 → 主方法 → 必备口径 → 输出形态」。
2. 打开对应分册，核对方法的**适用条件、计算公式、常见误用**，不要凭记忆简化公式。
3. 取数与建模参照 `08-toolbox-data-quality.md` 的十查清单。
4. 交付前过 `09-anti-patterns-compliance.md`，逐条排查是否踩坑。
5. 输出按 `templates/` 对应模板组织；给高管的一律用一页纸。

## 四、默认假设（用户没说明时采用，并显式声明）

| 维度 | 默认 |
|---|---|
| 客户定义 | 有≥1 次有效交易/激活行为的账号，去重键用客户 ID 而非设备 ID |
| 活跃定义 | 近 30 天有核心行为（非登录） |
| 流失定义 | 距上次核心行为超过 2 个平均购买周期（B2C 常取 90 天，B2B 取 180 天） |
| 观察期/验证期 | 观察期 6 个月建模，验证期后 3 个月 |
| CLV 折现率 | 年化 10%（内部资金成本），利润率用毛利率 |
| 显著性水平 | α=0.05，功效 1-β=0.8 |

用了默认值必须在输出里写明「本次采用口径：…；若与实际业务定义不同请替换」，不要让默认值变成隐形的错。
