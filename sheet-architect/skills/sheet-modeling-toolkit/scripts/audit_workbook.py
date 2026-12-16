#!/usr/bin/env python3
"""
audit_workbook.py — 表格体检（结构与统计层面）

用法：
    python3 audit_workbook.py 报表.xlsx
    python3 audit_workbook.py 报表.xlsx --key 单据号 --sheet IN_销售明细
    python3 audit_workbook.py 报表.xlsx -o audit.md
    python3 audit_workbook.py 报表.xlsx --max-rows 50000

检查项：
    工作表清单/规模/可见性、合并单元格、公式与常量比例（硬编码程度）、
    外部链接、命名区域、超级表、隐藏行列、疑似合计行、指定主键重复、空主键。

边界：
    只做结构与统计层面的体检，不做业务口径判断。报告是线索，不是结论。
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

try:
    from openpyxl import load_workbook
except ImportError:
    sys.exit("缺少依赖：pip3 install openpyxl")

TOTAL_WORDS = ("合计", "总计", "小计", "合 计", "总 计", "total", "Total", "TOTAL", "subtotal")
MAX_REPORT_ROWS = 12


def clip(value, width=60):
    text = "" if value is None else str(value)
    text = text.replace("\n", " ").replace("|", "/")
    return text if len(text) <= width else text[: width - 1] + "…"


def sheet_stats(ws, max_rows):
    """逐格统计：公式数、数值常量、文本常量、错误值、空行。"""
    stats = {
        "formula": 0,
        "num_const": 0,
        "text_const": 0,
        "errors": 0,
        "bool_const": 0,
        "data_cells": 0,
        "rows_scanned": 0,
    }
    limit = min(ws.max_row or 1, max_rows)
    for row in ws.iter_rows(min_row=1, max_row=limit):
        stats["rows_scanned"] = row[0].row
        for cell in row:
            value = cell.value
            if value is None:
                continue
            stats["data_cells"] += 1
            if cell.data_type == "f" or (isinstance(value, str) and value.startswith("=")):
                stats["formula"] += 1
            elif isinstance(value, bool):
                stats["bool_const"] += 1
            elif isinstance(value, (int, float)):
                stats["num_const"] += 1
            elif isinstance(value, str):
                if value.startswith("#") and value.endswith(("!", "?", "A", "0", "E")):
                    stats["errors"] += 1
                else:
                    stats["text_const"] += 1
    return stats


def find_total_rows(ws, max_rows):
    limit = min(ws.max_row or 1, max_rows)
    hits = []
    for row in ws.iter_rows(min_row=2, max_row=limit, max_col=min(ws.max_column or 1, 6)):
        for cell in row:
            if isinstance(cell.value, str):
                text = cell.value.strip()
                if any(word in text for word in TOTAL_WORDS) and len(text) <= 12:
                    hits.append((cell.row, text))
                    break
    return hits


def hidden_tracks(ws, max_rows):
    hidden_rows = [r for r, dim in (ws.row_dimensions or {}).items() if dim.hidden][:5]
    hidden_cols = [c for c, dim in (ws.column_dimensions or {}).items() if dim.hidden][:5]
    return hidden_rows, hidden_cols


def duplicate_keys(path, sheet_name, key, header_row=1, max_rows=100000):
    """用缓存值查主键重复与空值。"""
    wb = load_workbook(path, data_only=True, read_only=True)
    if sheet_name not in wb.sheetnames:
        wb.close()
        return None, f"工作表不存在：{sheet_name}"
    ws = wb[sheet_name]
    header = None
    col_idx = None
    values = []
    for i, row in enumerate(ws.iter_rows(min_row=header_row, max_row=max_rows, values_only=True), start=header_row):
        if i == header_row:
            header = ["" if v is None else str(v).strip() for v in row]
            if key in header:
                col_idx = header.index(key)
            else:
                wb.close()
                return None, f"未找到列「{key}」，当前表头：{', '.join(header[:15])}"
            continue
        values.append(row[col_idx] if col_idx < len(row) else None)
    wb.close()

    cleaned = [v for v in values if v is not None and not (isinstance(v, str) and v.strip() == "")]
    counter = Counter(str(v).strip() for v in cleaned)
    dups = {k: c for k, c in counter.items() if c > 1}
    blank = len(values) - len(cleaned)
    return {
        "total": len(values),
        "non_blank": len(cleaned),
        "blank": blank,
        "duplicate_keys": len(dups),
        "duplicate_rows": sum(dups.values()),
        "samples": sorted(dups.items(), key=lambda kv: -kv[1])[:5],
    }, None


def audit(path, key=None, sheet=None, max_rows=100000):
    wb = load_workbook(path, data_only=False)
    lines = []
    add = lines.append

    file_size = Path(path).stat().st_size / 1024
    add(f"# 表格体检报告：{Path(path).name}")
    add("")
    add(f"> 文件大小 {file_size:,.0f} KB ｜ 工作表 {len(wb.sheetnames)} 张 ｜ 扫描上限 {max_rows:,} 行 ｜ 仅结构与统计层面，业务口径需人工判断。")
    add("")

    # ---- 概览 ----
    add("## 1. 工作表概览")
    add("")
    add("| 工作表 | 状态 | 已用范围 | 行×列 | 公式 | 数值常量 | 文本常量 | 合并单元格 | 超级表 |")
    add("|---|---|---|---|---|---|---|---|---|")
    total_formula = total_num = total_merged = 0
    details = []
    for name in wb.sheetnames:
        ws = wb[name]
        state = "可见" if ws.sheet_state == "visible" else ("隐藏" if ws.sheet_state == "hidden" else "极隐藏")
        stats = sheet_stats(ws, max_rows)
        merged = len(ws.merged_cells.ranges)
        tables = list(ws.tables.keys()) if hasattr(ws, "tables") else []
        total_formula += stats["formula"]
        total_num += stats["num_const"]
        total_merged += merged
        add(
            f"| `{name}` | {state} | {clip(ws.dimensions, 18)} | {ws.max_row or 0}×{ws.max_column or 0} "
            f"| {stats['formula']:,} | {stats['num_const']:,} | {stats['text_const']:,} | {merged} "
            f"| {', '.join(tables) if tables else '—'} |"
        )
        details.append((name, ws, stats))

    add("")
    hardcode_ratio = (total_num / total_formula * 100) if total_formula else 0
    add("### 体检摘要")
    add("")
    add(f"- 公式单元格合计：**{total_formula:,}**；数值常量合计：**{total_num:,}**")
    add(f"- 常量/公式比：**{hardcode_ratio:.1f}%**（>100% 说明大量数字是手填的，硬编码风险高）")
    add(f"- 合并单元格合计：**{total_merged}** 处（>0 即影响透视表与 Power Query）")
    hidden_sheets = [n for n in wb.sheetnames if wb[n].sheet_state != "visible"]
    if hidden_sheets:
        add(f"- 隐藏/极隐藏工作表：**{', '.join(hidden_sheets)}**（清理旧逻辑或确认仍在用）")
    add("")

    # ---- 外部链接 / 命名区域 ----
    add("## 2. 外部链接与命名区域")
    add("")
    external = []
    try:
        external = [getattr(link, "file_link", None) or getattr(link, "Target", None) or str(link) for link in wb._external_links]
    except Exception:
        external = []
    if external:
        add("**外部链接（断链风险）：**")
        add("")
        for item in external:
            add(f"- {clip(item, 120)}")
    else:
        add("- 外部链接：无")
    try:
        names = list(wb.defined_names.keys()) if hasattr(wb.defined_names, "keys") else []
    except Exception:
        names = []
    add(f"- 命名区域：{len(names)} 个" + (f"（{', '.join(names[:10])}）" if names else ""))
    add("")

    # ---- 问题线索 ----
    add("## 3. 问题线索（按严重度）")
    add("")
    add("| 级别 | 问题 | 位置 | 为什么要管 |")
    add("|---|---|---|---|")
    issues = 0
    for name, ws, stats in details:
        merged = len(ws.merged_cells.ranges)
        if merged > 0:
            issues += 1
            add(f"| P2 | 合并单元格 {merged} 处 | `{name}` | 透视表/PQ 无法正确处理 |")
        if ws.max_row and ws.max_row > max_rows:
            add(f"| P2 | 行数超过扫描上限（{ws.max_row:,}） | `{name}` | 报告未覆盖全部数据，需提高 --max-rows |")
        totals_found = find_total_rows(ws, max_rows)
        if totals_found and ws.max_row and ws.max_row > 5:
            issues += 1
            sample = "；".join(f"第 {r} 行「{clip(t, 10)}」" for r, t in totals_found[:3])
            add(f"| P1 | 疑似合计行混入明细 | `{name}` {sample} | 双重计数，聚合必错 |")
        hidden_rows, hidden_cols = hidden_tracks(ws, max_rows)
        if hidden_rows or hidden_cols:
            add(f"| P2 | 存在隐藏行列 | `{name}` 行 {hidden_rows} 列 {hidden_cols} | 可能藏着旧逻辑或被遗忘的数据 |")
        if stats["errors"]:
            issues += 1
            add(f"| P0 | 错误值单元格 {stats['errors']} 个 | `{name}` | 计算链已断，结论不可信 |")
        if stats["formula"] and stats["num_const"] > stats["formula"]:
            add(f"| P1 | 手填数字多于公式（{stats['num_const']:,} vs {stats['formula']:,}） | `{name}` | 无计算链，改一次手工改一片 |")
        if ws.max_column and ws.max_column > 60:
            add(f"| P2 | 列数异常多（{ws.max_column}） | `{name}` | 可能是按月横排的宽表，应逆透视 |")
    if issues == 0:
        add("| — | 未发现结构性问题线索 | — | 仍需人工核对口径与公式范围 |")
    add("")

    # ---- 主键检查 ----
    add("## 4. 主键检查")
    add("")
    if key:
        target = sheet or (details[0][0] if details else None)
        result, err = duplicate_keys(path, target, key)
        if err:
            add(f"- ⚠️ {err}")
        else:
            status = "通过" if result["duplicate_keys"] == 0 and result["blank"] == 0 else "不通过"
            add(f"- 工作表：`{target}`｜主键列：`{key}`｜**{status}**")
            add(f"- 数据行 {result['total']:,}；空值 {result['blank']:,}；重复键 {result['duplicate_keys']:,} 个（涉及 {result['duplicate_rows']:,} 行）")
            if result["samples"]:
                add("")
                add("| 重复键 | 出现次数 |")
                add("|---|---|")
                for value, count in result["samples"]:
                    add(f"| {clip(value, 30)} | {count} |")
    else:
        add("- 未指定主键。建议加参数复查：`--key 单据号 --sheet 工作表名`")
        add("- 主键是明细表的命门：不唯一 → 金额虚高；有空值 → 关联丢失。")
    add("")

    # ---- 下一步 ----
    add("## 5. 建议的下一步")
    add("")
    add("1. P0 先修：错误值、断链、引用范围不足（这三类会直接让结论错）。")
    add("2. P1 再修：合计行混入、主键重复、手填数字（会导致返工与口径争议）。")
    add("3. P2 最后：合并单元格、隐藏行列、宽表逆透视（影响效率与可维护性）。")
    add("4. 与业务确认这三件事：金额含税口径、时间口径（下单/发货/入账）、主键重复是否有业务原因。")
    add("")
    add("> 本报告由 `audit_workbook.py` 自动生成，只覆盖结构与统计特征；口径一致性与业务正确性必须人工核对。")

    wb.close()
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Excel 工作簿结构与质量体检")
    parser.add_argument("file", help="xlsx 文件路径")
    parser.add_argument("--key", help="主键列名（如 单据号）")
    parser.add_argument("--sheet", help="主键所在工作表名")
    parser.add_argument("--max-rows", type=int, default=100000, help="每表扫描行数上限（默认 100000）")
    parser.add_argument("-o", "--output", help="输出 Markdown 文件路径；不给则打印到终端")
    args = parser.parse_args()

    if not Path(args.file).exists():
        sys.exit(f"文件不存在：{args.file}")
    if not args.file.lower().endswith((".xlsx", ".xlsm")):
        sys.exit("仅支持 .xlsx / .xlsm（.xls 请先另存为 xlsx）")

    report = audit(args.file, key=args.key, sheet=args.sheet, max_rows=args.max_rows)
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"已生成报告：{args.output}")
    else:
        print(report)


if __name__ == "__main__":
    main()
