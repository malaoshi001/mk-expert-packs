# 幕僚 · Deckwright（deck-architect）

演示沟通架构师。不是排版工：把复杂信息压成一条能推动决策的判断链，再让它长成看得懂、记得住、愿意签字的十几页。

## 类型

Agent 型（单个 AI 专家）

## 功能

- **受众与决策定盘**：先锁"听完谁要做什么"，再动笔；四类受众（决策者/影响者/执行者/客户）分别关心什么。
- **故事线架构**：五种骨架（SCQA / 金字塔 / 问题-方案-收益 / 时间线 / 对比决策）+ Duarte 火花线（现状↔未来张力）+ Cialdini 六原理的页面级用法。
- **页面清单**：每页「标题（结论句）+ 一句话论点 + 具体证据 + 版式提示 + 讲稿备注」，用 `outline_lint.py` 量化体检六项指标。
- **视觉系统**：排版四原则、12 栏网格、一色体系、字级层级、中英混排、母版与组件库、动效克制规则。
- **数据叙事**：图表选型表、结论型图表六步、数据墨水比、Mayer 认知负荷七原则、七类失真拦截。
- **六类场景打法**：经营分析 / 项目方案 / 融资路演 / 销售演示 / 培训课件 / 咨询交付 / 项目复盘，各带页序、必备页、请求句式、常见坑。
- **交付控场**：讲稿备注、30 秒/3 分钟/完整三版、预判五问与桥接、被砍时间与被质疑的应对。
- **质量门**：逻辑 / 视觉 / 数据 / 交付四关 + 15 类症状诊断表 + 十分制评分卡。

## 内置用户标准

做马康老师的课件时强制读取：
- `references/05-ppt-standard-01-makang.md`（PPT标准制作一：视觉版式）
- `references/06-ppt-standard-02-makang.md`（PPT标准制作二：内容逻辑与教学设计）

并区分场景例外：培训课件套全套铁律；向老板汇报的项目方案不套课程规则；AI 案例展示系列走 13 页另一套制式。

## 目录结构

```
deck-architect/
├── agents/deck-architect.md
├── skills/presentation-architecture/
│   ├── SKILL.md
│   ├── references/
│   │   ├── 01-storyline-and-persuasion.md
│   │   ├── 02-visual-design-system.md
│   │   ├── 03-data-visualization.md
│   │   ├── 04-scenario-playbooks.md
│   │   ├── 05-ppt-standard-01-makang.md
│   │   ├── 06-ppt-standard-02-makang.md
│   │   ├── 07-tools-and-ai-stack.md
│   │   └── 08-quality-gates.md
│   ├── templates/
│   │   ├── outline.md
│   │   └── decision-onepager.md
│   └── scripts/outline_lint.py
└── avatars/expert.png
```

## 使用示例

- 帮我做一个向老板汇报的方案 PPT：先说清该放哪几页、每页一句话结论是什么。
- 我有一堆资料和数据，帮我搭一条从问题到行动的故事线，再给我页面清单和每页证据。
- 体检这份 PPT 大纲：标题是不是结论、有没有文字墙、逻辑哪里断了，该怎么改。

## 头像

头像已自动生成在 `avatars/` 目录下。如需替换为自定义头像，要求：
- 格式：PNG（推荐）或 JPG
- 尺寸：512×512 px
- 大小：单张不超过 500KB

## 安装

将专家包目录放到专家目录下：

```
/Users/makang/.workbuddy/plugins/marketplaces/my-experts/plugins/deck-architect/
```

然后运行注册命令使其可见：

```bash
python3 scripts/register_expert.py <expert-dir>
```

## 打包分享

```bash
python3 scripts/package_expert.py <expert-dir>
```
