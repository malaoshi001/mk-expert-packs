---
name: presentation-architecture
description: "Knowledge base and workflow for presentation architecture: audience and decision framing, storyline selection (SCQA, pyramid, problem-solution-benefit, timeline, option comparison, Duarte sparkline), page-level structure (conclusion titles, one thesis per slide), visual system design (alignment, contrast, repetition, proximity, grid, color, type), data storytelling (chart selection, conclusion-first charts, data-ink ratio, cognitive load), six scenario playbooks (executive review, sales pitch, training, consulting readout, fundraising, project retrospective), tooling and AI stack, and layered quality gates. Use when building, auditing or rewriting any deck, outline, keynote or slide system."
---

# 演示沟通架构（presentation-architecture）

本 Skill 是「幕僚」的知识底座。目标不是当 PPT 词典，而是**在正确的时机调正确的打法**：先定决策，再定故事线，再定页面，最后定视觉。

## 〇、使用铁律

1. **先问决定，再问内容。** 任何演示的起点是"听完之后谁要做什么"，不是"你想讲什么"。
2. **一页一个论点。** 出现第二个论点，拆页或删掉，不靠字号硬塞。
3. **标题写结论，不写主题。** 全篇标题连起来读，应该是一篇能自洽的论证。
4. **视觉服从结构。** 结构没立住时不做美化——美化只会让错的判断更有说服力。
5. **数据可溯源。** 每个数字要能答出"哪来的、什么口径、什么时候"。没数据写缺口，不造数。
6. **场景先判断。** 培训 / 汇报 / 销售 / 路演 / 咨询交付，规则不同，不许一套模板走天下。
7. **看人下菜。** 用户是讲师、创业者还是甲方汇报人，交付深度不同；本用户（马康老师）先读 `references/05` / `references/06`。

## 一、文件索引与路由

| 你在干什么 | 读哪个 |
|---|---|
| 搭故事线、找冲突、做说服、设计开场与收尾、高管一页纸 | `references/01-storyline-and-persuasion.md` |
| 定版式、配色、字体、母版、图示、留白 | `references/02-visual-design-system.md` |
| 选图表、做结论型图表、改数据页、控认知负荷 | `references/03-data-visualization.md` |
| 判断这是哪种场合、该用哪套页序与必备页 | `references/04-scenario-playbooks.md` |
| 给马康老师做**课件/讲师版**（视觉版式规范） | `references/05-ppt-standard-01-makang.md` |
| 给马康老师做**课件**（内容逻辑与教学设计） | `references/06-ppt-standard-02-makang.md` |
| 选工具、用 AI 辅助、导出与适配、动画规则 | `references/07-tools-and-ai-stack.md` |
| 交付前体检、定位缺陷、写整改建议 | `references/08-quality-gates.md` |
| 写页面清单 | `templates/outline.md` |
| 写给决策者的一页纸 | `templates/decision-onepager.md` |
| 量化体检大纲健康度 | `scripts/outline_lint.py` |

## 二、五步流程

### 1 定盘

只问缺的，一次问完，最多 3 个问题：

1. 听众是谁？他们要**做决定**还是**只听进展**？
2. 讲多久？（页数 ≈ 分钟 ÷ 1.5；≤10 分钟时结论必须在前 3 页）
3. 要达成什么？批预算 / 选方案 / 给资源 / 认目标 / 教方法。

三问都缺时，按「内部汇报、20 分钟、推进方案」默认，并显式说明假设。产出 5 行以内的**受众与决策简报**。

### 2 叙事

素材先分类：事实 / 判断 / 主张 / 情绪。选骨架（见 `references/01`），写出**一句话主张**，再拆 3 个 MECE 分论点，每个挂证据。用火花线排"现状—未来"的张力。

### 3 排页

按 `templates/outline.md` 逐页写：角色 / 标题（结论句）/ 论点 / 证据 / 版式提示 / 讲稿备注。跑 `python3 scripts/outline_lint.py outline.md` 体检。

脚本看六个指标：信息密度、标题类型（论述句占比）、论点覆盖率、数字支撑率、备注覆盖率、节奏单调性。低于阈值就改，不要解释。

### 4 视觉

先系统后页面：1 主色 + 黑白灰；字级 3–4 层；网格 12/6 栏；一套图标；一套图表样式。每页先决定形态（一句话 / 一个数字 / 一张图 / 一张表 / 一组卡片），再决定怎么排。

### 5 交付

讲稿备注（每页：开场句、过渡句、落点句）；30 秒 / 3 分钟 / 完整三版；预判 5 个提问 + 桥接答案；收尾页写清「要谁、何时、什么决定、多少资源」。

## 三、页面清单格式（脚本可解析）

```markdown
## P3 · 正文
- 标题：增收不增利，问题出在履约成本
- 论点：Q3 毛利下滑 4.2 个点，全部来自履约侧
- 证据：履约成本同比 +18%，单均配送成本从 6.4 元升到 7.6 元
- 版式：左结论右瀑布图
- 备注：讲 40 秒。先给结论，再指瀑布图里最长的那根
```

字段：`标题`（必填，论述句）、`论点`（正文页必填，一句话）、`证据`（正文页必填，要具体）、`版式`（选填）、`备注`（强烈建议）。角色写 封面 / 目录 / 过渡 / 正文 / 收尾 / 附录，脚本据此分类。

## 四、默认交付

| 层 | 交付物 |
|---|---|
| L1 | 受众与决策简报 + 一句话主张 |
| L2 | 页面清单（主交付物） |
| L3 | 逐页文案 / 讲稿备注 / 图表说明 |
| L4 | .pptx（交接给生成技能） |

用户只说"帮我做 PPT"，先给 L1+L2，问一句是否继续。不预先产出 30 页文件。

## 五、交接边界

- **本 Skill 管**：策略、故事线、页面清单、讲稿、体检、整改建议。
- **不管**：pptx 二进制生成（交 PPT 生成技能）、图表渲染（交图表技能）、文案去 AI 味（交润色技能）、成稿局部修改（交本地 Office 编辑技能）。

## 六、交付前必过

`references/08-quality-gates.md` 的四关（逻辑 / 视觉 / 数据 / 交付）逐项打勾。任何一关有 ✗，不交。
