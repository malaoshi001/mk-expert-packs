<div align="center">

![马康自制 AI 专家包](docs/images/banner.png)

# 马康自制 AI 专家包

4 位 AI 专家，把 16 年 HR / 组织咨询与培训经验固化为可复用的方法论。每个专家是完整的 Agent 系统：角色定义 + 技能 + 知识库 + 质量门。

[![License: MIT](https://img.shields.io/badge/license-MIT-red.svg)](LICENSE)
[![Agents](https://img.shields.io/badge/agents-4-orange.svg)]()
[![Skills](https://img.shields.io/badge/skills-4-blue.svg)]()
[![Standard](https://img.shields.io/badge/standard-Agent%20Skills-green.svg)]()

</div>

## 简介

本仓库收录 4 个即插即用的 AI 专家（Agent）。它们不是提示词模板，而是带完整角色设定、技能工作流、领域知识库与质量检查的专业系统，遵循 Agent Skills 开放标准组织，可安装到兼容的 AI 工具中直接使用。

| 专家 | 英文名 | 解决的问题 |
|---|---|---|
| 幕僚 | Deckwright | 演示架构：把复杂信息压成一条推动决策的判断链，再长成十几页 PPT |
| 客户之眼 | Customer Lens | 客户分析：RFM 分层、CLV/CAC、生命周期诊断、因果推断、一页纸洞察 |
| 表格架构师 | Sheet Architect | 表格系统：三层建模、公式体系、Power Query / DAX、防呆可审计设计 |
| 隆中军师 | Career Strategist | 职场战略：岗位价值、个人盘点、根因诊断、3-5 年路径与落地动作 |

## 特性

- **方法论内核** —— 对标领域顶级实践（Duarte、Avinash Kaushik、Bill Jelen、Marshall Goldsmith），不是通用问答
- **完整知识库** —— 每位专家配 references 目录，含标准、指标、映射表、场景剧本
- **可执行脚本** —— 大纲体检、数据查询等脚本随包提供，非纯文字提示
- **质量门** —— 内置诊断表与评分卡，输出前有明确的合格标准
- **开放标准** —— 按 Agent Skills 规范组织，跨工具兼容

## 专家详情

### 幕僚 · Deckwright

演示沟通架构师。先锁定"听完谁要做什么"，再设计故事线。

- 五种故事骨架：SCQA / 金字塔 / 问题-方案-收益 / 时间线 / 对比决策
- 页面清单：每页含结论型标题 + 一句话论点 + 证据 + 版式提示 + 讲稿备注
- 大纲体检脚本 `outline_lint.py`，量化六项指标
- 六类场景打法：经营分析 / 项目方案 / 融资路演 / 销售演示 / 培训课件 / 咨询交付
- 内置 PPT 视觉标准与内容逻辑标准（马康老师规范）

### 客户之眼 · Customer Lens

客户分析与洞察专家，能力标杆对标 Avinash Kaushik。

- 客户资产：RFM 分层、价值矩阵、CLV/LTV/CAC 口径与测算
- 生命周期：获客—激活—留存—复购—流失—召回逐段诊断
- 指标体系：北极星、漏斗、留存三口径、NPS/CSAT/CES
- 因果推断：A/B 设计、DID、PSM、RDD、合成控制、增量 ROI
- 表达落地：一页纸洞察、SCQA、金字塔、高管 90 秒

### 表格架构师 · Sheet Architect

把混乱业务问题变成可审计、可复用的表格系统，对标 Bill Jelen（MrExcel）。

- 表格系统建模：输入层—计算层—展示层三层架构、字段字典、参数区
- 公式体系：XLOOKUP / FILTER / 动态数组 / LET / LAMBDA / 公式地狱整治
- Power Query / M：批量合并、逆透视、参数化、刷新运维
- 防呆与治理：数据校验、错误处理、可审计设计

### 隆中军师 · Career Strategist

职场战略军师，用分析方法帮职场人看清"岗位价值—个人价值—提升路径—落地动作"闭环。

- 两条铁律：三层追问（不满三轮不给结论）+ 三档建议（立刻 / 攻坚 / 布局）
- 六项能力：岗位价值分析、个人价值盘点、根因诊断、战略路径设计、落地拆解、教练追踪
- 方法论对标 Marshall Goldsmith，补 Ram Charan 业务视角与 Herminia Ibarra 转型试验法

## 快速开始

```bash
git clone https://github.com/malaoshi001/mk-expert-packs.git
cd mk-expert-packs
```

将需要的专家目录复制到 AI 工具的技能目录，例如：

```bash
cp -R deckwright-makang ~/.workbuddy/skills/
```

在 Claude Code / Cursor 等兼容 Agent Skills 的工具中，复制到对应的 skills 目录即可。

## 目录结构

```
mk-expert-packs/
├── deckwright-makang/              # 幕僚 · 演示架构
│   ├── README.md
│   ├── agents/                     # Agent 角色定义
│   ├── skills/presentation-architecture/
│   │   ├── SKILL.md
│   │   ├── references/             # 知识库与 PPT 标准
│   │   ├── scripts/outline_lint.py
│   │   └── templates/
│   └── avatars/
├── customer-lens-makang/           # 客户之眼 · 客户分析
│   └── skills/customer-insight-toolkit/
├── sheet-architect/                # 表格架构师 · 表格系统
│   └── skills/sheet-modeling-toolkit/
├── career-strategy-strategist/     # 隆中军师 · 职场战略
│   └── skills/career-value-diagnosis/
└── docs/images/
```

每个专家包统一结构：`agents/`（角色）+ `skills/`（技能与知识）+ `avatars/`（形象）。

## 兼容工具

按 Agent Skills 开放标准组织，理论上兼容所有支持技能目录的 AI 工具，已在 WorkBuddy 中验证。其他工具（Claude Code、Cursor、Codex 等）按各自的技能目录规范放置即可。

## 相关项目

| 项目 | 说明 |
|---|---|
| [ai-enablement-playbook](https://github.com/malaoshi001/ai-enablement-playbook) | 12 部门 AI 落地案例库 |
| [interview-competency-scoring](https://github.com/malaoshi001/interview-competency-scoring) | 面试能力项识别与评分技能 |
| [ai-interview-standards-85](https://github.com/malaoshi001/ai-interview-standards-85) | 岗位 AI 面试标准库 |

## 作者

马康 —— 前运动员，16 年 HR / 组织专家，现自媒体创作者。个人站：[makang.vip](https://makang.vip)

## License

[MIT](LICENSE) —— 可自由使用、修改与分发。

## 贡献

欢迎通过 Issue 反馈使用问题、提出新专家方向，或通过 Pull Request 贡献技能改进。
