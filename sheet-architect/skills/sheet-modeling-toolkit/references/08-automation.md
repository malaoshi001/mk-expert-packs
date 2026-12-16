# 08 · 自动化：选型、写法、边界

## 一、选型矩阵（按顺序问下来）

| 顺序 | 工具 | 适用 | 不适用 | 维护成本 |
|---|---|---|---|---|
| 1 | **内置功能**（透视表刷新、表格、验证） | 几乎一切 | 复杂转换 | 极低 |
| 2 | **公式 / 动态数组** | 计算逻辑、报表取数 | 大批量、跨文件 | 低 |
| 3 | **Power Query** | 清洗、合并、定期刷新 | 需要写入/修改文件 | 低 |
| 4 | **数据模型 / DAX** | 多维分析、大数据量 | 单表小数据 | 中 |
| 5 | **Office Scripts（TS）** | 365 网页/桌面，定时、格式化、批量改表 | 无 365 许可、需离线 | 中 |
| 6 | **VBA（xlsm）** | 需要事件、窗体、复杂文件操作、老环境 | 跨平台（Mac 受限）、云端 | 高 |
| 7 | **Power Automate** | 定时触发、跨系统串流程（收邮件→存文件→跑脚本→发报表） | 单机简单任务、无许可 | 中高 |
| 8 | **Python（pandas/openpyxl）** | 百万行、复杂算法、与数据库/API 深度交互 | 需要业务同事自己改 | 高 |

**铁律**：能用刷新解决的，绝不用宏。宏的隐性成本是——写的人走了，没人敢动。

## 二、VBA：写给人看的宏

### 性能三开关（每个宏的第一段）
```vba
Sub 处理数据()
    Dim t0 As Double: t0 = Timer
    Application.ScreenUpdating = False
    Application.Calculation = xlCalculationManual
    Application.EnableEvents = False
    On Error GoTo 出错
    
    ' ---- 业务逻辑 ----
    Dim ws As Worksheet: Set ws = ThisWorkbook.Worksheets("IN_销售明细")
    Dim lo As ListObject: Set lo = ws.ListObjects("SalesDetail")
    ' 数组成批读写，比逐格快 100 倍
    Dim arr As Variant: arr = lo.DataBodyRange.Value
    
    ' ---- 收尾 ----
收尾:
    Application.EnableEvents = True
    Application.Calculation = xlCalculationAutomatic
    Application.ScreenUpdating = True
    Debug.Print "耗时 " & Format(Timer - t0, "0.00") & " 秒"
    Exit Sub
出错:
    MsgBox "处理失败：" & Err.Description & vbCrLf & "位置：" & Erl, vbCritical
    Resume 收尾
End Sub
```

### 可维护要求
| 要求 | 做法 |
|---|---|
| 模块化 | 一个 Sub 只干一件事；命名 `Sub 导入月报()` 而不是 `Macro1` |
| 不硬编码 | 表名、路径、列名走常量区或参数表 |
| 有错误处理 | 每个入口 Sub 有 `On Error`，且能恢复 Application 状态 |
| 不猜列位置 | 按表头名找列，不按 `Cells(1, 5)` |
| 有日志 | 写 `LOG_运行` sheet：时间、影响行数、结果 |
| 可回滚 | 运行前 `ThisWorkbook.SaveCopyAs` 备份 |

### 常见用途
- 批量拆分：按部门/门店拆成多个工作簿或 PDF
- 批量合并：把 30 个部门表汇总（PQ 更优，除非要写入）
- 一键出报表：刷新 PQ → 刷新透视 → 导出 PDF → 邮件发送
- 事件触发的防呆：`Worksheet_Change` 里校验输入、自动打时间戳
- 自定义函数（UDF）：规则复杂且要在单元格里用

### VBA 不该做的事
- 不该用它做数据清洗（PQ 更好维护）
- 不该用它做数据库（用 Access/SQLite）
- 不该把密码写进代码（任何人 Alt+F11 就能看）
- 不该在 Mac 上承诺完整功能（文件对话框、部分 API 不支持）

## 三、Office Scripts：云端的 VBA

```typescript
function main(workbook: ExcelScript.Workbook) {
  const sheet = workbook.getWorksheet("IN_销售明细");
  const table = sheet.getTable("SalesDetail");
  const rows = table.getRangeBetweenHeaderAndTotal().getValues();

  // 计算 + 回写
  const out: (string | number)[][] = rows.map(r => {
    const amount = Number(r[3]) || 0;
    return [r[0], amount, amount >= 100000 ? "A" : "B"];
  });
  workbook.getWorksheet("CALC_分级").getRange("A2").setValues(out);
}
```
| 要点 | 说明 |
|---|---|
| 语言 | TypeScript，语法接近 JS；Excel 对象模型与 VBA 不同（`getValues()` 批量） |
| 运行环境 | Excel for Web / Microsoft 365 桌面版；**不支持旧版与部分 Mac 功能** |
| 定时 | 靠 Power Automate 触发（"按计划"→"运行脚本"） |
| 优势 | 无宏安全警告、可版本管理、可共享给同事、跨平台 |
| 限制 | 无 UI 交互（不能弹窗等输入）、不能操作其他 Office 应用 |

## 四、Power Automate：串流程

```
触发器（每天 8:00 / 新邮件 / 文件新增）
  → 获取文件（OneDrive/SharePoint）
  → 运行 Office Script（清洗 + 出表）
  → 转换 PDF
  → 发邮件 / 发 Teams / 存归档
```
| 判断 | 结论 |
|---|---|
| 需要"定时 + 跨应用 + 通知" | Power Automate 云端流 |
| 只能在桌面软件里点（老 ERP 客户端） | 桌面流（需要有人值守或无人值守许可） |
| 只是本机定时刷新一个表 | 任务计划程序 + VBS 调用，或干脆手动（别过度工程） |

**许可提醒**：Power Automate 高级连接器、桌面流无人值守都需要额外许可。方案里必须写明"需要什么许可、谁申请"，否则上线即卡住。

## 五、Python 的边界

| 该用 | 不该用 |
|---|---|
| > 100 万行、需要复杂算法/机器学习 | 业务同事要自己维护的表 |
| 需要读写多个 xlsx 并保留格式（openpyxl） | 只是做透视表和图表（Excel 更快） |
| 与数据库/API 高频交互 | 需要交互式录入 |
| 生成固定格式的交付文件（报表批量出 PDF） | 一次性小任务（手工更快） |

> 交付 Python 方案时，必须同时交付：环境说明（Python 版本、依赖）、一键运行脚本（.command/.bat）、失败时的降级路径。

## 六、自动化项目的三条现实提醒

1. **先算账**：每次省 40 分钟 × 每月 1 次 × 2 人 = 16 小时/年。开发 3 天值得吗？值得就说清，不值得就直说。
2. **留人工口**：全自动流程一定会在某天因为"源文件改名"崩掉。要有失败告警（邮件/消息）和手工兜底步骤。
3. **写运维卡**：谁负责、什么时候跑、失败了看哪里、怎么重跑。没有运维卡的自动化，半年后就是祖传黑盒。
