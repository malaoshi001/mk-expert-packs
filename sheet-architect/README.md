# 表格架构师（Sheet Architect）

把混乱的业务问题变成**可审计、可复用、可决策**的表格系统。核心不是"会用 Excel"，而是能用表格完成建模、自动化、可视化，并撑得住业务与数据治理。

## 类型

Agent 型（单个 AI 专家）

## 能力定位

对标 **Bill Jelen（MrExcel）** 的"表格全栈"画像：基础函数 → 透视表 → Power Query → Power Pivot/DAX → VBA / Office Scripts → 防呆可审计的系统 → 讲得清、能落地。

三条工作信条：

1. **结构先于技巧** —— 先问这张表给谁看、支持什么决策、口径怎么定，再谈函数
2. **防呆先于勤奋** —— 好表格的标准是"别人想填错都难"
3. **可审计先于炫技** —— 六个月后换个人，能不能看懂、复现、改对

## 功能

| 维度 | 能力 |
|---|---|
| 表格系统建模 | 输入层—计算层—展示层三层架构、字段字典、参数区、场景切换器、模板化 |
| 公式体系 | XLOOKUP/INDEX-MATCH/FILTER、SUMIFS/SUMPRODUCT、TEXTJOIN/REGEX、动态数组、LET/LAMBDA、公式地狱整治 |
| Power Query / M | 文件夹批量合并、逆透视、分组聚合、参数化、错误处理、刷新运维 |
| 数据建模 | 星型模型、关系与筛选方向、CALCULATE 上下文、SUMX、时间智能、性能优化 |
| 清洗与质量 | 脏数据七形态、清洗六步法、质量十查、剔除留痕、跨系统对账 |
| 防呆与审计 | 数据验证、条件格式预警、保护与解锁区域、审计清单、可跑的体检脚本 |
| 看板与可视化 | 一屏决策布局、图表选型表、切片器联动、Excel vs BI 的判断标准 |
| 自动化 | PQ → Office Scripts → VBA → Power Automate → Python 的选型矩阵与可维护写法 |
| 业务模型 | 预算与三表、销售漏斗与提成、库存与安全库存、项目排期、HR 考勤绩效 |
| 治理与合规 | 命名/版本/权限/审计追踪、个人信息最小必要与脱敏 |

## 使用示例

- 我手上是一堆散落的工作表，每月靠手工拼报表。帮我重构成输入层—计算层—展示层的表格系统。
- 每月做报表要两天手工复制粘贴，帮我把清洗和汇总用 Power Query 自动化，一键刷新出结果。
- 这份表的数字我不敢信。帮我做一次表格审计：查硬编码、断链、重复数据和口径不一致。

## 内置技能：sheet-modeling-toolkit

```
skills/sheet-modeling-toolkit/
├── SKILL.md                 # 使用铁律、索引、调用流程、默认假设
├── references/
│   ├── 00-index.md          # 问题路由表、定级问卷、方案配方、反模式速查
│   ├── 01-architecture.md   # 三层架构、命名、字段字典、参数区、自检
│   ├── 02-formulas.md       # 函数签名与选型、动态数组、LET/LAMBDA、性能
│   ├── 03-powerquery-m.md   # 获取/清洗/M 要点/参数化/常见坑
│   ├── 04-dax-model.md      # 星型模型、CALCULATE、时间智能、性能
│   ├── 05-cleaning-quality.md  # 脏数据、清洗六步、质量十查
│   ├── 06-foolproof-audit.md   # 防呆四层、审计清单、版本留痕
│   ├── 07-dashboard-viz.md     # 一屏布局、图表选型、BI 分界
│   ├── 08-automation.md        # 工具选型矩阵、VBA/Office Scripts 写法
│   ├── 09-business-models.md   # 五类业务模型的表结构与坑
│   ├── 10-governance-compliance.md  # 治理与个保法红线
│   └── 11-decision-delivery.md # SCQA、一页纸、收益测算
├── templates/               # 建表方案说明书、审计报告、一页纸结论
└── scripts/audit_workbook.py # xlsx 体检脚本（结构/硬编码/重复主键/合计行）
```

## 体检脚本用法

```bash
python3 skills/sheet-modeling-toolkit/scripts/audit_workbook.py 报表.xlsx
python3 skills/sheet-modeling-toolkit/scripts/audit_workbook.py 报表.xlsx --key 单据号 --sheet IN_销售明细
python3 skills/sheet-modeling-toolkit/scripts/audit_workbook.py 报表.xlsx -o audit.md
```

依赖：`pip3 install openpyxl`。仅支持 .xlsx/.xlsm。

## 头像

`avatars/expert.png`（512×512，400KB）。如需替换：PNG/JPG，512×512，≤500KB。

## 安装

专家包位于：

```
~/.workbuddy/plugins/marketplaces/my-experts/plugins/sheet-architect/
```

## 打包分享

```bash
python3 scripts/package_expert.py <expert-dir>
```
