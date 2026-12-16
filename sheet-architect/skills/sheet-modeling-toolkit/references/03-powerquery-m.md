# 03 · Power Query 与 M：把手工活变成刷新

> 一句话价值：**清洗逻辑从"人的记忆"变成"可重复执行的步骤"**。刷新一次 = 完整重跑一遍清洗。

## 一、选型门槛（先判断该不该上 PQ）

| 该上 | 不该上 / 慎上 |
|---|---|
| 每月/每周重复同样的清洗动作 | 一次性处理，做完就丢 |
| 多文件、多系统、多 sheet 合并 | 单表 20 行、改两个数就完 |
| 需要逆透视、行列转换、分组聚合 | 只要补一个字段（XLOOKUP 更快） |
| 源数据格式稳定（列名大体固定） | 源表每次结构都变、需人工判断 |
| 希望留清洗痕迹、能交给人维护 | 需要复杂交互式录入（那该做表单） |

**判断口诀**：这件事**一年要做 6 次以上**，才值得自动化。

## 二、获取数据（Get）

| 源 | 路径 | 要点 |
|---|---|---|
| 工作簿内表 | 数据 → 来自表格/区域 | 先 Ctrl+T 转超级表 |
| **整个文件夹** | 数据 → 从文件夹 | 关键：`Folder.Files` + 自定义列解析 `Content` |
| CSV/TXT | 从文本/CSV | 注意编码（UTF-8 / GBK）与分隔符 |
| 数据库 | 从数据库 → SQL Server/MySQL | 优先写 SQL 在源头过滤（可折叠） |
| Web / API | 从 Web / 空查询 + `Web.Contents` | API 常需 Header、分页、JSON 解析 |
| 多 sheet 合并 | 从工作簿 → 选"选择多项" | 每 sheet 结构必须一致 |

### 文件夹批量合并（最常用）
```m
let
    源 = Folder.Files("D:\源数据\2026-11"),
    仅Excel = Table.SelectRows(源, each [Extension] = ".xlsx"),
    加数据 = Table.AddColumn(仅Excel, "数据", each Excel.Workbook([Content], null, true)),
    展开 = Table.ExpandTableColumn(加数据, "数据", {"Name", "Data"}, {"表名", "表内容"}),
    仅明细 = Table.SelectRows(展开, each [表名] = "明细"),
    展开行 = Table.ExpandTableColumn(仅明细, "表内容", {"日期","门店","SKU","数量","金额"}),
    加来源 = Table.AddColumn(展开行, "源文件", each [Name])
in
    加来源
```
> `Excel.Workbook([Content], null, true)` 第三参数 true = 把首行当列名。

## 三、清洗转换（Transform）

| 动作 | 界面 | M 函数 |
|---|---|---|
| 提升/降级标题 | 使用首行作为标题 | `Table.PromoteHeaders` / `Table.DemoteHeaders` |
| 改类型 | 转换 → 数据类型 | `Table.TransformColumnTypes(t, {{"金额", type number}})` |
| 去空行 | 删除行 → 删除空行 | `Table.SelectRows(t, each not List.IsEmpty(List.RemoveMatchingItems(Record.FieldValues(_), {"", null})))` |
| 去重复 | 删除行 → 删除重复项 | `Table.Distinct(t, {"单据号"})` |
| 替换值 | 替换值 | `Table.ReplaceValue(t, "—", null, Replacer.ReplaceValue, {"金额"})` |
| 拆分列 | 拆分列 → 按分隔符 | `Table.SplitColumn(t, "地址", Splitter.SplitTextByDelimiter("-"), {"省","市"})` |
| 合并列 | 合并列 | `Table.CombineColumns(t, {"省","市"}, Combiner.CombineTextByDelimiter("-"), "地区")` |
| 条件列 | 添加列 → 条件列 | `Table.AddColumn(t, "等级", each if [金额] > 100000 then "A" else "B")` |
| 自定义列 | 添加列 → 自定义列 | `Table.AddColumn(t, "毛利", each [收入] - [成本], type number)` |
| **逆透视** | 转换 → 逆透视列 | `Table.UnpivotOtherColumns(t, {"门店"}, "月份", "金额")` |
| 透视 | 转换 → 透视列 | `Table.Pivot(t, List.Distinct(t[月份]), "月份", "金额", List.Sum)` |
| 分组 | 转换 → 分组依据 | `Table.Group(t, {"门店"}, {{"总额", each List.Sum([金额]), type number}})` |
| 合并查询 | 主页 → 合并查询 | `Table.NestedJoin(a, {"ID"}, b, {"ID"}, "b", JoinKind.LeftOuter)` |
| 追加查询 | 主页 → 追加查询 | `Table.Combine({t1, t2})` |
| 排序列 | 排序 | `Table.Sort(t, {{"日期", Order.Descending}})` |
| 保留/删除列 | 选择列 | `Table.SelectColumns` / `Table.RemoveColumns` |

**逆透视是"宽表变长表"的唯一正解**。12 个月横着排的表，不逆透视就无法做趋势分析、无法切片。

## 四、M 语言要点

| 概念 | 写法 | 说明 |
|---|---|---|
| 结构 | `let 步骤1 = …, 步骤2 = … in 步骤2` | 每步是值不是命令，顺序可读 |
| 引用上一步 | `#"更改的类型"` | 含空格/中文要 `#""` 包起来，建议步骤改英文名 |
| 当前行 | `each [列名]` | `each` = `(_) =>`，`_` 代表当前行 |
| 类型 | `type number / text / date / datetime / logical / any` | 显式声明类型能提前暴露错误 |
| 空值 | `null` | 与空字符串 `""` 不同，聚合前要统一 |
| 错误处理 | `try 表达式 otherwise 替代值` | 如 `try Number.From([金额]) otherwise null` |
| 取值 | `[列名]`、`Record.Field`、`Table.Column(t,"列")` | 列是列表，`List.Sum(t[金额])` |
| 文本 | `Text.Trim / Text.Clean / Text.Proper / Text.Upper` | 清洗三件套先上 |
| 数字 | `Number.From / Number.Round(x, 2)` | 千分位、百分号会变 null |
| 日期 | `Date.From / Date.StartOfMonth / Date.AddMonths` | 生成月份列常用 |
| 缓存 | `Table.Buffer(t)` | 同一表被引用多次时提速，滥用会吃内存 |

```m
// 稳健的类型转换 + 错误标记
let
    转数值 = Table.TransformColumnTypes(源, {{"金额", type text}}),
    加数值 = Table.AddColumn(转数值, "金额_数值", each try Number.From(Text.Select([金额], {"0".."9",".","-"})) otherwise null, type number),
    标异常 = Table.AddColumn(加数值, "金额异常", each if [金额_数值] = null and [金额] <> null then "无法解析" else null)
in
    标异常
```

## 五、参数化与可复用

| 做法 | 实现 |
|---|---|
| 期间参数 | 新建参数 `期间`（文本，如 `2026-11`），查询里 `源 = Excel.Workbook(File.Contents(路径 & 期间 & ".xlsx"))` |
| 路径参数 | 参数 `源目录`，替换所有硬编码路径 |
| 自定义函数 | 把查询改成 `(文件名 as text) => let … in …`，再用"调用函数"列批量处理 |
| 模板复用 | 存成 `.xlsx` 模板，查询随文件复制；或存到"查询模板"文件夹 |

**参数放哪里**：一张 `CALC_参数区` 表，PQ 从该表读参数（`Excel.CurrentWorkbook(){[Name="参数"]}[Content]`），非技术同事改表即改参数。

## 六、加载与刷新

| 选项 | 何时用 |
|---|---|
| 仅创建连接 | 中间查询（不落地，减体积） |
| 表 | 需要人工查看/公式引用 |
| **数据模型** | 要多维分析、行数大、多表关联（推荐） |
| 数据透视表 | 直接出透视 |

- 刷新：`Ctrl+Alt+F5` 全刷新；右键查询 → 属性 → 勾选"刷新文件打开时"。
- 后台刷新 + 增量刷新需 Power BI Pro / Premium 或特定许可，Excel 桌面端不支持真正的增量刷新——**别向用户承诺做不到的事**。
- 交付时在说明页写清：刷新顺序、耗时、失败时看哪一步。

## 七、常见坑（按踩坑频率排序）

| 坑 | 现象 | 修法 |
|---|---|---|
| 列名变更 | 刷新报"找不到 Column1" | 步骤里用位置索引取列，或在源头锁定表头；也可用 `Table.ColumnNames` 做存在性检查 |
| 区域设置 | 小数逗号、日期 `dd/mm` 解析错 | 查询属性 → 区域设置显式指定；或 `Number.FromText(x, "en-US")` |
| 空值 vs 空串 | 分组后出现空组 | 统一转 null：`if Text.Trim(x) = "" then null else x` |
| 查询折叠失败 | 数据库被拉全表到本地，巨慢 | 用原生 SQL 先过滤；`Table.Buffer` 会阻止折叠，慎用 |
| 引用自身/循环 | 刷新报循环引用 | 拆成两个查询 |
| 隐私级别冲突 | "需要组合数据源"报错 | 文件 → 选项 → 隐私 → 忽略隐私级别（内部可信源时可接受，需注明风险） |
| 表结构漂移 | 源表多了/少了列 | 用 `Table.SelectColumns(t, 必需列, MissingField.Ignore)` |
| 日期跨年周 | 周次算错 | 用 `Date.WeekOfYear(d, Day.Monday)` 并明确定义周规则 |

## 八、交付清单（PQ 部分）

- [ ] 每个查询有业务语义命名（`明细_销售`、`维_门店`），不是 `查询1`
- [ ] 参数集中在参数表，无硬编码路径与期间
- [ ] 中间步骤命名清晰，删除无用步骤
- [ ] 加载方式正确（中间查询"仅连接"）
- [ ] 关键清洗步骤有注释（右键 → 属性 → 说明）
- [ ] 刷新耗时已实测并写进说明
- [ ] 刷新失败时的排查路径已写清（先看哪一步、看哪个警告）
