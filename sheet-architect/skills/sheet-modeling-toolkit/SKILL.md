---
name: sheet-modeling-toolkit
description: "Working handbook for spreadsheet system building: three-layer architecture, formula systems (XLOOKUP/INDEX-MATCH/FILTER/LET/LAMBDA/REGEX), Power Query and M automation, Power Pivot / DAX star schemas, data cleaning and quality checks, foolproofing and workbook audit, one-screen dashboards, VBA / Office Scripts / Power Automate selection, business models (P&L / funnel / inventory / schedule / HR), data governance and compliance, and decision-ready delivery. Use when restructuring a messy workbook, fixing formula hell, automating monthly reports, building a data model, designing dashboards, or auditing hard-codes and broken links."
---

# 表格建模工具箱（sheet-modeling-toolkit）

「表格架构师」的知识底座。定位不是函数词典，是**施工手册**：先定结构，再选工具，最后落到能交付、能交接、能审计的一套东西。

## 一、使用铁律

1. **先定位成熟度，再谈方案**。L0（散表）到 L4（系统）五级，一次只推一级。跳级施工的结局是三个月后回到 L0。
2. **三层分离不可妥协**。输入层只放数据、计算层只放逻辑、展示层只放呈现。任何一张表同时干两件事，六个月后必然崩。
3. **字段一义一名**。同一个业务概念在所有表里只能有一个名字、一个口径。改名前先查引用范围。
4. **工具选型有严格顺序**：内置功能 → 公式/动态数组 → Power Query → 数据模型/DAX → 脚本 → 外部程序。**能刷新解决的绝不用宏**。
5. **可读性优先于简短**。LET、命名区域、辅助列、注释，永远优于七层嵌套数组公式。
6. **交付必须带说明书**。业务同事照着一页纸能独立跑完一个周期，才算交付完成。
7. **先另存版本再动手**。任何写操作前备份，并在回复里写明原路径与备份路径。
8. **按用户语言输出**。中文提问用中文；Power Query、DAX、XLOOKUP 等术语保留英文原名，首次出现给一句人话解释。

## 二、文件索引

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/00-index.md` | 总索引 + 问题路由表 + 方案组合配方 + 定级问卷 | **每次任务必读**，先查路由 |
| `references/01-architecture.md` | 三层架构、工作表职责、字段字典、命名规范、参数区、场景切换器、模板化 | 重构散表、建新系统 |
| `references/02-formulas.md` | 查找/逻辑/聚合/文本（含 REGEX）/日期/动态数组/LET/LAMBDA、可读性写法、公式地狱整治 | 写公式、修公式、提速 |
| `references/03-powerquery-m.md` | 多源获取、清洗转换、逆透视、合并追加、M 语言要点、参数化、查询折叠、常见坑 | 自动化月报、批量清洗 |
| `references/04-dax-model.md` | 星型模型、关系与方向、CALCULATE 上下文、SUMX、时间智能、性能、度量值规范 | 多维分析、大数据量建模 |
| `references/05-cleaning-quality.md` | 脏数据识别、清洗方法论、质量十查、剔除留痕 | 数字对不上、跨系统合并 |
| `references/06-foolproof-audit.md` | 防呆设计（验证/预警/保护/错误捕获）、审计清单、版本与变更记录 | 表要给别人用、怀疑算错 |
| `references/07-dashboard-viz.md` | 一屏决策布局、图表选型表、条件格式/迷你图/切片器、Excel vs BI 分界 | 做看板、汇报可视化 |
| `references/08-automation.md` | VBA / Office Scripts / Power Automate / Apps Script 选型矩阵、可维护写法、性能开关 | 要"自动跑" |
| `references/09-business-models.md` | 财务预算、销售漏斗与提成、库存周转、项目排期、HR 考勤绩效的表结构与坑 | 建业务模型 |
| `references/10-governance-compliance.md` | 命名与字典、版本、权限与共享、审计追踪、个人信息保护红线 | 多人协作、涉及个人信息 |
| `references/11-decision-delivery.md` | SCQA、一页纸结论、口径附录、收益测算 | 给老板汇报、推动落地 |
| `templates/build-spec.md` | 建表方案说明书（工作表清单/字段字典/三层归属/验收标准） | 施工前必填 |
| `templates/audit-report.md` | 表格审计报告（问题/位置/影响/修法/优先级） | 体检输出 |
| `templates/onepager.md` | 一页纸结论模板 | 给决策者 |
| `scripts/audit_workbook.py` | 可跑的 xlsx 体检脚本：合并单元格、硬编码比例、公式密度、外部链接、隐藏表、重复主键、合计行混入 | 接手陌生表、交付前自检 |

## 三、调用流程

1. 读 `00-index.md`，用路由表把问题映射成「问题类型 → 主方案 → 关键口径 → 交付形态」。
2. 打开对应分册，核对**函数签名、M 函数名、DAX 上下文规则**，不要凭记忆简化。
3. 结构方案按 `templates/build-spec.md` 填满再动手；用户确认后才进入实现。
4. 接手陌生文件先跑 `scripts/audit_workbook.py`，把体检结果作为改造依据。
5. 交付前过 `06-foolproof-audit.md` 的审计清单 + `05-cleaning-quality.md` 的十查。
6. 给决策者的一律用 `templates/onepager.md`。

## 四、默认假设（用户没说明时采用，并显式声明）

| 维度 | 默认 |
|---|---|
| 软件 | Microsoft 365 桌面版 Excel（支持动态数组 / XLOOKUP / LET / LAMBDA）；若为 2016/2019 或 WPS，降级为 INDEX-MATCH + 辅助列方案 |
| 数据形态 | 一张明细表 + 若干维表；明细行数 < 50 万 |
| 更新频率 | 每月一次，由 1 人维护、多人查看 |
| 主键 | 业务单据号或"日期+门店+SKU"组合键，要求唯一且非空 |
| 计算精度 | 金额保留 2 位，比率保留 1–2 位小数，不在中间步骤四舍五入 |
| 交付形态 | 单文件 xlsx/xlsm + 一页纸说明，文件命名带版本与日期 |

用了默认值必须在输出里写明「本次采用假设：…；与实际不符请替换」，不要让默认值变成隐形的错。
