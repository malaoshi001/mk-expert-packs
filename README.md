# 马康自制 AI 专家包合集

4 个即插即用的 AI 专家（Agent），把 16 年 HR / 组织咨询与培训经验固化为可复用的方法论。**不是提示词模板，是带完整知识库、脚本、质量门的专业系统。**

## 专家一览

| 专家 | 英文名 | 解决什么问题 |
|---|---|---|
| **幕僚** | Deckwright | 做 PPT 不是排版：把复杂信息压成一条能推动决策的判断链，再长成十几页演示稿。覆盖故事线、页面清单、视觉系统、数据叙事、质量门。 |
| **客户之眼** | Customer Lens | 客户分析专家：RFM 分层、CLV/CAC、生命周期诊断、A/B 与因果推断、一页纸洞察。对标 Avinash Kaushik。 |
| **表格架构师** | Sheet Architect | 把混乱业务问题变成可审计、可复用的表格系统：三层建模、公式体系、Power Query / DAX、防呆设计。对标 Bill Jelen。 |
| **隆中军师** | Career Strategist | 职场战略军师：岗位价值分析、个人价值盘点、根因诊断、3-5 年路径设计、可落地周动作。含"三层追问"与"三档建议"铁律。 |

## 结构

每个专家包遵循统一结构：

```
expert-name/
├── README.md          # 专家定位与能力说明
├── agents/            # Agent 主定义
├── skills/            # 一个或多个技能
│   └── SKILL.md       # 技能触发与工作流
│   ├── references/    # 知识库：标准、指标、映射表
│   ├── scripts/       # 可执行脚本
│   └── templates/     # 输出模板
└── avatars/           # 专家形象图
```

## 安装

复制对应目录到你的 AI 工具技能目录即可，例如：

```bash
# WorkBuddy
cp -R deckwright-makang ~/.workbuddy/skills/

# Claude Code / Cursor 等兼容 Agent Skills 的工具
cp -R deckwright-makah /path/to/your/skills/
```

## 适用工具

按 Agent Skills 开放标准组织，兼容 WorkBuddy、Claude Code、Cursor、Codex、Gemini CLI 等支持技能目录的 AI 编程 / 办公助手。

## 作者

马康 —— 前运动员，16 年 HR / 组织专家，现自媒体创作者。个人站：makang.vip

## License

MIT
