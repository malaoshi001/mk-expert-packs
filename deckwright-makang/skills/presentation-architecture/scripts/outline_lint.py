#!/usr/bin/env python3
"""ppt-master - 演示大纲体检器。

读一份 markdown 大纲（## P<n> 分页），量化检查：
信息密度、标题类型、论点覆盖率、数据支撑率、讲稿备注覆盖率、节奏单调性。

只读，不修改大纲。

大纲格式：

    ## P1 · 封面
    - 标题：2026 企业 AI 落地路线图
    - 副标题：给业务负责人看的 12 页

    ## P2 · 结论先行
    - 论点：能落地的 AI 只解决三件事
    - 证据：访谈 23 家企业，其中 19 家卡在数据口径
    - 备注：这一页讲 40 秒，重点在"三件事"，不要展开

用法:
    python3 outline_lint.py outline.md
    python3 outline_lint.py outline.md --json
    python3 outline_lint.py a.md b.md --target-pages 12
"""

import argparse
import json
import re
import statistics
import sys

PAGE_RE = re.compile(r"^#{2,3}\s*(?!附录)(.+?)\s*$")
FIELD_RE = re.compile(r"^\s*[-*+]\s*([\u4e00-\u9fa5A-Za-z]{1,6})\s*[:：]\s*(.*)$")
BULLET_RE = re.compile(r"^\s*[-*+]\s+")
NUMBER_HINT = re.compile(r"\d+(\.\d+)?\s*(%|％|万|亿|元|倍|个|家|人|天|小时|分钟|次|页|台|条|%|pct)|[\d,]{3,}")

FIELD_ALIASES = {
    "title": {"标题", "题目", "页标题"},
    "subtitle": {"副标题", "说明"},
    "thesis": {"论点", "结论", "看点", "核心信息", "主张"},
    "evidence": {"证据", "支撑", "数据", "依据", "案例"},
    "note": {"备注", "讲稿", "口播", "讲稿备注", "备注讲稿"},
    "layout": {"版式", "排版", "形式", "图"},
}

VERB_HINT = re.compile(
    r"(是|为|要|需|应|能|会|可|让|把|用|做|变|降|升|增|减|省|快|慢|难|易|卡|赢|输|"
    r"没有|不是|只有|已经|正在|需要|应该|必须|导致|来自|取决于)")

COVER_HINT = re.compile(r"(封面|标题页)")
AGENDA_EXACT = re.compile(r"^(目录|目录页|议程|大纲|contents|agenda|roadmap)$", re.IGNORECASE)
TRANS_HINT = re.compile(r"(过渡|承上启下|章节页|分割页|分隔页)")
END_HINT = re.compile(r"(结尾|总结|下一步|行动项|感谢|Q&A|问答|收尾|结束页)")
APPENDIX_HINT = re.compile(r"(附录|附件|备查|参考资料|数据来源|名单)")


def count_cjk(s):
    return len(re.findall(r"[\u4e00-\u9fa5]", s))


def normalize_field(key):
    for canonical, alts in FIELD_ALIASES.items():
        if key in alts:
            return canonical
    return key


def parse_outline(text):
    pages = []
    cur = None
    free_lines = []
    for line in text.splitlines():
        m = PAGE_RE.match(line)
        if m:
            if cur:
                cur["bullets"] = free_lines
                pages.append(cur)
            heading = m.group(1).strip()
            cur = {"heading": heading, "fields": {}, "body": [], "raw": [line]}
            free_lines = []
            continue
        if cur is None:
            continue
        cur["raw"].append(line)
        fm = FIELD_RE.match(line)
        if fm:
            cur["fields"].setdefault(normalize_field(fm.group(1)), []).append(fm.group(2).strip())
        elif BULLET_RE.match(line):
            free_lines.append(re.sub(r"^\s*[-*+]\s+", "", line).strip())
        elif line.strip():
            cur["body"].append(line.strip())
    if cur:
        cur["bullets"] = free_lines
        pages.append(cur)
    return pages


def classify(page):
    """判断页面角色。带修饰词的标题（如「过渡 · 路线图」）优先按修饰词判定。"""
    h = page["heading"].strip()
    if not h or COVER_HINT.search(h):
        return "封面"
    if TRANS_HINT.search(h):
        return "过渡"
    if END_HINT.search(h):
        return "收尾"
    if APPENDIX_HINT.search(h):
        return "附录"
    # 「目录」需整页标题就是这个词，避免「路线图」这类正文页被误判
    bare = re.sub(r"^P?\d+\s*[·:：.\-—]?\s*", "", h).strip()
    if AGENDA_EXACT.match(bare):
        return "目录"
    return "正文"


def title_text(page):
    t = page["fields"].get("title")
    if t:
        return t[0]
    return re.sub(r"^P?\d+\s*[·:：.\-—]?\s*", "", page["heading"]).strip()


def analyze_page(idx, page):
    role = classify(page)
    title = title_text(page)
    thesis = page["fields"].get("thesis", [])
    evidence = page["fields"].get("evidence", [])
    note = page["fields"].get("note", [])
    layout = page["fields"].get("layout", [])

    # 正文字数：排除备注（备注只算覆盖率）
    body_text = " ".join(
        list(v for k, vals in page["fields"].items() if k != "note" for v in vals)
        + page.get("bullets", []) + page.get("body", []))
    chars = count_cjk(body_text)
    all_text = body_text + " " + " ".join(note)

    # 标题类型：论述型（含动词/判断） vs 标签型（纯名词短语）
    is_assertive = bool(VERB_HINT.search(title)) or title.endswith(("。", "！", "?")) \
        or "：" in title or ":" in title
    sn = count_cjk(title)

    points = len([b for b in page.get("bullets", []) if b]) + len(thesis) + len(evidence)
    has_data = bool(NUMBER_HINT.search(all_text))
    note_chars = count_cjk(" ".join(note))

    return {
        "index": idx,
        "heading": page["heading"],
        "role": role,
        "title": title,
        "title_chars": sn,
        "title_assertive": is_assertive,
        "chars": chars,
        "points": points,
        "has_thesis": bool(thesis),
        "has_evidence": bool(evidence),
        "has_data": has_data,
        "has_note": note_chars >= 15,
        "note_chars": note_chars,
        "has_layout": bool(layout),
    }


def lint(name, text, target_pages=None):
    pages = parse_outline(text)
    if not pages:
        return {"file": name, "error": "未识别到任何页（需要形如 `## P1 · 标题` 的分页标题）"}

    rows = [analyze_page(i + 1, p) for i, p in enumerate(pages)]
    content = [r for r in rows if r["role"] == "正文"]
    issues = []
    deductions = 0

    def add(sev, page_idx, msg, cost):
        nonlocal deductions
        issues.append({"severity": sev, "page": page_idx, "message": msg})
        deductions += cost

    # 1) 信息密度
    for r in content:
        if r["chars"] > 150:
            add("高", r["index"], f"正文 {r['chars']} 字，严重信息过载。PPT 不是文档，压到 60 字以内，细节移到讲稿备注", 6)
        elif r["chars"] > 90:
            add("中", r["index"], f"正文 {r['chars']} 字偏多，建议压到 60 字以内", 3)
        if r["points"] > 5:
            add("中", r["index"], f"{r['points']} 个要点，超过 5 个就没人记得住。拆页或删到 3 个", 3)

    # 2) 标题类型
    label_only = [r for r in content if not r["title_assertive"]]
    if content and len(label_only) / len(content) > 0.4:
        cost = 8 if len(label_only) / len(content) > 0.7 else 5
        add("高", None,
            f"{len(label_only)}/{len(content)} 页是标签型标题（纯名词，如「市场分析」）。"
            f"改成论述句（「华东是唯一还在增长的区」），观众只看标题就能读懂结论", cost)
    for r in content:
        if r["title_chars"] > 25:
            add("低", r["index"], f"标题 {r['title_chars']} 字过长，控制在 20 字内", 1)

    # 3) 论点与证据
    no_thesis = [r for r in content if not r["has_thesis"] and not r["has_evidence"] and not r.get("bullets")]
    if no_thesis:
        add("高", None,
            f"{len(no_thesis)} 页既没有「论点：」也没有「证据：」，属于只有标题的空页", 4 * len(no_thesis))
    no_data = [r for r in content if not r["has_data"]]
    if content and len(no_data) / len(content) > 0.5:
        add("中", None,
            f"{len(no_data)}/{len(content)} 页没有任何数字。没有具体数字的说法在汇报里等于没有说服力", 5)

    # 4) 讲稿备注
    no_note = [r for r in content if not r["has_note"]]
    if content and len(no_note) / len(content) > 0.5:
        add("中", None,
            f"{len(no_note)}/{len(content)} 页缺讲稿备注。备注只存在于备注栏，不占页面——"
            f"把不想写在页面上的判断、过渡句、时间控制放进去", 4)

    # 5) 节奏（仅在有实质内容时判断：每页都很短时长度齐整是正常现象）
    lens = [r["chars"] for r in content]
    if len(lens) >= 4 and statistics.mean(lens) >= 60:
        try:
            cv = statistics.pstdev(lens) / statistics.mean(lens) if statistics.mean(lens) else 0
        except ZeroDivisionError:
            cv = 0
        if cv < 0.3:
            add("中", None, f"各页字数变异系数 {cv:.2f}，节奏过平。让重点页字数多、过渡页只有一行", 4)

    # 6) 结构完整性
    roles = [r["role"] for r in rows]
    if "封面" not in roles:
        add("低", None, "缺封面页", 2)
    if "目录" not in roles and len(content) >= 8:
        add("低", None, f"{len(content)} 页正文却没有目录页，超过 8 页建议加一页", 2)
    if "收尾" not in roles:
        add("高", None, "缺收尾页（下一步 / 行动项 / Q&A）。没有明确收尾，汇报等于没有落点", 5)
    if not any(r["role"] == "过渡" for r in rows) and len(content) >= 12:
        add("低", None, f"{len(content)} 页正文没有过渡页，长汇报会失去章节锚点", 2)

    # 7) 页数与预设对比
    if target_pages:
        n = len(rows)
        if n > target_pages * 1.3:
            add("中", None, f"实际 {n} 页，超出目标 {target_pages} 页较多，先砍掉与主线无关的章节", 3)
        elif n < target_pages * 0.7:
            add("低", None, f"实际 {n} 页，少于目标 {target_pages} 页，检查是否漏了关键论证", 1)

    score = max(0, 100 - deductions)
    if score >= 85:
        band = "可直接生成"
    elif score >= 70:
        band = "小修后生成"
    else:
        band = "需重构大纲"

    return {"file": name, "score": score, "band": band,
            "pages_total": len(rows), "pages_content": len(content),
            "rows": rows, "issues": issues,
            "stats": {"avg_chars": round(statistics.mean(lens), 1) if lens else 0,
                      "max_chars": max(lens) if lens else 0,
                      "note_coverage": (len([r for r in content if r["has_note"]]) / len(content)) if content else 0,
                      "data_coverage": (len([r for r in content if r["has_data"]]) / len(content)) if content else 0,
                      "assertive_ratio": (len([r for r in content if r["title_assertive"]]) / len(content)) if content else 0}}


def report(r):
    if r.get("error"):
        return f"# 大纲体检 · {r['file']}\n\n**无法解析**：{r['error']}"
    out = [f"# 大纲体检 · {r['file']}", ""]
    out.append(f"**健康度 {r['score']} / 100 → {r['band']}**")
    s = r["stats"]
    out.append(f"共 {r['pages_total']} 页（正文 {r['pages_content']} 页）｜平均 {s['avg_chars']} 字/页｜"
               f"最长 {s['max_chars']} 字")
    out.append(f"讲稿备注覆盖 {s['note_coverage']:.0%}｜数字支撑 {s['data_coverage']:.0%}｜"
               f"论述型标题 {s['assertive_ratio']:.0%}")
    out.append("")

    if r["issues"]:
        order = {"高": 0, "中": 1, "低": 2}
        issues = sorted(r["issues"], key=lambda x: order.get(x["severity"], 3))
        out.append("## 问题（按严重度）")
        for it in issues:
            loc = f"P{it['page']}" if it["page"] else "全篇"
            out.append(f"- **[{it['severity']}] {loc}** {it['message']}")
        out.append("")
    else:
        out.append("## 问题\n- 未发现问题，可直接进入生成。\n")

    out.append("## 逐页体检")
    out.append("")
    out.append("| 页 | 角色 | 标题类型 | 正文字数 | 要点 | 数字 | 讲稿备注 |")
    out.append("|---|---|---|---|---|---|---|")
    for row in r["rows"]:
        tag = "论述" if row["title_assertive"] else "**标签**"
        out.append(f"| P{row['index']} | {row['role']} | {tag} | {row['chars']} | "
                   f"{row['points']} | {'✓' if row['has_data'] else '—'} | "
                   f"{'✓' if row['has_note'] else '—'} |")
    out.append("")
    out.append("## 修改顺序")
    out.append("1. 先补收尾页与缺失的论点/证据（结构问题优先）")
    out.append("2. 再把标签型标题改成论述句")
    out.append("3. 然后砍正文字数（细节移入讲稿备注）")
    out.append("4. 最后补数字与讲稿备注")
    out.append("5. 改完重跑本脚本对比健康度，≥85 再交给 tencent-pptx 生成")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="演示大纲体检器（只读）")
    ap.add_argument("files", nargs="*", help="markdown 大纲文件，或用 - 读 stdin")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--target-pages", type=int, default=None, help="目标页数")
    args = ap.parse_args()

    targets = args.files or ["-"]
    results = []
    for path in targets:
        if path == "-":
            text, name = sys.stdin.read(), "(stdin)"
        else:
            try:
                with open(path, "r", encoding="utf-8") as fh:
                    text = fh.read()
            except OSError as e:
                print(f"读取失败 {path}：{e}", file=sys.stderr)
                continue
            name = path
        results.append(lint(name, text, args.target_pages))

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    for i, r in enumerate(results):
        if i:
            print("\n" + "=" * 60 + "\n")
        print(report(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
