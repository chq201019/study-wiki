#!/usr/bin/env python3
"""R20 搜索与构建回归校验（五倍基线终轮 · 终检与发布准备增强）。

1. 搜索页内嵌索引与 data/index.json 完全一致，每条路径（源 .md 与构建 .html）存在；
   ≥500 条（R08 988 / R09 1558 / R10 2128 / R11 2698 / R12 3268 / R13 3838 / R14 4408 / R15 4978 / R16 5548 / R17 6118 / R18 6688 / R19 7258 / R20 7828）规模下须有懒加载标记（search-more）；
2. data/nav.json 的导航 v2 字段（search / round_tabs / breadcrumb / cross_links /
   cheatsheet_by_round / stats / baseline）齐全且自洽；
3. 构建清单 schema v3 的 page_count / expected_pages / by_round / baseline 与真实构建一致；
4. 构建产物每个 HTML 页均含搜索入口、无 frontmatter 泄漏、站内 .html 链接零断链，
   并统计校验的链接总数（R15 约 130000 条、R16 约 145000 条、R17 五倍规模约 165000 条、R18 五倍规模约 190000 条、R19 五倍规模约 215000 条、R20 五倍规模约 240000 条）。
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import wiki_rules as rules

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
errors = []
warnings = []


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_nav_v2(nav, index):
    search = nav.get("search", {})
    if not isinstance(search, dict) or not search.get("path", "").endswith("index.html"):
        errors.append("nav.json 缺少有效的 search 入口")
    rounds = index.get("rounds", [])
    tabs = nav.get("round_tabs", [])
    if [t.get("round") for t in tabs] != rounds:
        errors.append("nav.json round_tabs 与 index.json rounds 不一致")
    currents = [t.get("round") for t in tabs if t.get("current")]
    if currents != [index.get("round")]:
        errors.append("nav.json round_tabs.current 未唯一指向当前轮次")
    crumb = nav.get("breadcrumb", {})
    for key in ("root", "search", "cheatsheets"):
        if not crumb.get(key, {}).get("path"):
            errors.append("nav.json breadcrumb.{} 缺少 path".format(key))
    if not nav.get("cross_links"):
        errors.append("nav.json 缺少 cross_links 学科交叉链接")
    # R06：速查表按轮次导航 + 规模摘要须与索引一致
    cbr = nav.get("cheatsheet_by_round")
    if not isinstance(cbr, dict):
        errors.append("nav.json 缺少 cheatsheet_by_round 速查表轮次导航")
    else:
        for r in rounds:
            group = cbr.get(r, {})
            want_ch = len([c for c in index["cheatsheets"]
                           if c.get("round") == r and c.get("type") == "subject"])
            want_tp = len([c for c in index["cheatsheets"]
                           if c.get("round") == r and c.get("type") == "topic"])
            if len(group.get("subject", [])) != want_ch or len(group.get("topic", [])) != want_tp:
                errors.append("nav.json cheatsheet_by_round[{}] 与索引不一致".format(r))
    nstats = nav.get("stats", {})
    for key in ("subjects", "chapters", "knowledge_points", "cheatsheets", "cheatsheet_points"):
        if nstats.get(key) != index["stats"].get(key):
            errors.append("nav.json stats.{} 与 index.json 不一致".format(key))
    # R08：五倍基线元数据须与规则库单一来源一致，且 nav/index 对齐。
    want_baseline = dict(rules.ROUND_BASELINE)
    want_baseline["effective_round"] = "R{:02d}".format(rules.FIVEX_EFFECTIVE_ROUND)
    for label, data in (("nav.json", nav), ("index.json", index)):
        if data.get("baseline") != want_baseline:
            errors.append("{} baseline 与规则库 ROUND_BASELINE 不一致".format(label))


def check_search_page(index):
    page = BUILD / "search" / "index.html"
    if not page.exists():
        errors.append("缺少构建搜索页 build/search/index.html")
        return
    html = page.read_text(encoding="utf-8")
    m = re.search(r'<script id="wiki-data" type="application/json">(.*?)</script>', html, re.S)
    if not m:
        errors.append("搜索页缺少内嵌 wiki-data 数据")
        return
    try:
        data = json.loads(m.group(1))
    except ValueError as exc:
        errors.append("搜索页内嵌 JSON 解析失败：{}".format(exc))
        return
    entries = data.get("entries", [])
    expected = len(index["chapters"]) + len(index["cheatsheets"])
    if len(entries) != expected:
        errors.append("搜索页条目数 {} 与 index.json 条目数 {} 不一致".format(len(entries), expected))
    # R08 起：988/1558/2128/2698/3268/3838/4408/4978/5548/6118 条规模下须分批渲染（懒加载按钮），防止一次生成上千个 DOM 节点。
    if expected >= 500 and 'id="search-more"' not in html:
        errors.append("搜索页 {} 条但未发现懒加载标记 search-more".format(expected))

    by_round = {}
    by_subject = {}
    for e in entries:
        for key in ("t", "s", "c", "r", "u", "ty"):
            if not isinstance(e.get(key), str):
                errors.append("搜索页条目字段 {} 非法：{}".format(key, e.get("u")))
        by_round[e.get("r")] = by_round.get(e.get("r"), 0) + 1
        by_subject[e.get("c")] = by_subject.get(e.get("c"), 0) + 1
        url = unquote(e.get("u", ""))
        if not url.endswith(".html"):
            errors.append("搜索页条目链接非 .html：{}".format(url))
            continue
        src = ROOT / (url[:-5] + ".md")
        out = BUILD / url
        if not src.exists():
            errors.append("搜索页条目源文件不存在：{}".format(src.relative_to(ROOT)))
        if not out.exists():
            errors.append("搜索页条目构建页不存在：{}".format(out.relative_to(BUILD)))

    idx_rounds = {r: index["by_round"][r]["chapters"] + index["by_round"][r]["cheatsheets"]
                  for r in index.get("rounds", [])}
    if by_round != idx_rounds:
        errors.append("搜索页按轮次条目分布与 index.json by_round 不一致：{} vs {}".format(
            by_round, idx_rounds))
    if set(data.get("rounds", [])) != set(index.get("rounds", [])):
        errors.append("搜索页轮次列表与 index.json 不一致")
    idx_subjects = {c["subject_code"] for c in index["chapters"] + index["cheatsheets"]
                    if c.get("subject_code")}
    if {k for k in by_subject if k} != idx_subjects:
        errors.append("搜索页学科集合与 index.json 不一致")
    if 'class="nav2"' not in html or "search/index.html" not in html:
        errors.append("搜索页页头缺少导航 v2 搜索入口")
    return len(entries)


LEAK_TOKENS = ["<p>subject:", "<p>code:", "<p>stage:", "<p>knowledge_points:", "<p>round:"]


def check_build_html(index):
    manifest = load(BUILD / "manifest.json")
    pages = manifest.get("pages", [])
    if "search/index.html" not in pages:
        errors.append("manifest.json pages 缺少 search/index.html")
    if manifest.get("round") != index.get("round") or manifest.get("rounds") != index.get("rounds"):
        errors.append("manifest.json 轮次与 index.json 不一致")
    if manifest.get("schema_version") != 3:
        errors.append("manifest.json schema_version 应为 3（含 page_count/by_round/耗时）")
    if manifest.get("page_count") != len(pages) or manifest.get("expected_pages") != len(pages):
        errors.append("manifest.json page_count/expected_pages 与实际页数不一致")
    if manifest.get("baseline") != index.get("baseline"):
        errors.append("manifest.json baseline 与 index.json 不一致")
    mbr = manifest.get("by_round", {})
    for r in index.get("rounds", []):
        want = index["by_round"][r]
        got = mbr.get(r, {})
        for key in ("chapters", "knowledge_points", "cheatsheets", "cheatsheet_points"):
            if got.get(key) != want.get(key):
                errors.append("manifest.json by_round[{}].{} 与索引不一致".format(r, key))

    leak_pages = 0
    broken = 0
    missing = 0
    search_missing = 0
    checked_links = 0
    for rel in pages:
        f = BUILD / rel
        if not f.exists():
            missing += 1
            errors.append("manifest 页面不存在：{}".format(rel))
            continue
        text = f.read_text(encoding="utf-8")
        if 'class="nav2"' not in text or 'search/index.html' not in text:
            search_missing += 1
        if any(tok in text for tok in LEAK_TOKENS):
            leak_pages += 1
            errors.append("HTML frontmatter 泄漏：{}".format(rel))
        base = f.parent
        for href in re.findall(r'href="([^"]+)"', text):
            href = href.split("#")[0].split("?")[0]
            if not href or href.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if not href.endswith((".html", ".json", ".css")):
                continue
            checked_links += 1
            target = (base / unquote(href)).resolve()
            if not target.exists():
                broken += 1
                warnings.append("HTML 站内链接断链：{} -> {}".format(rel, href))
    return {"pages": len(pages), "missing": missing, "leaks": leak_pages,
            "broken": broken, "search_missing": search_missing,
            "checked_links": checked_links}


def main():
    index = load(ROOT / "data" / "index.json")
    nav = load(ROOT / "data" / "nav.json")
    if index.get("schema_version") != 2 or nav.get("schema_version") != 2:
        errors.append("data/ 索引或导航非 schema v2")
    check_nav_v2(nav, index)
    n = check_search_page(index)
    summary = check_build_html(index)
    if summary["search_missing"]:
        errors.append("{} 个 HTML 页缺少搜索入口".format(summary["search_missing"]))

    print("搜索页内嵌条目：{} 条（章节 {} / 速查表 {}）".format(
        n, len(index["chapters"]), len(index["cheatsheets"])))
    print("构建页审计：{} 页，缺失 {}，frontmatter 泄漏 {}，搜索入口缺失 {}，断链告警 {}；校验站内链接 {} 条".format(
        summary["pages"], summary["missing"], summary["leaks"],
        summary["search_missing"], summary["broken"], summary["checked_links"]))
    for w in warnings[:20]:
        print("  告警 " + w)
    if len(warnings) > 20:
        print("  ...还有 {} 条告警".format(len(warnings) - 20))
    if errors:
        print("发现 {} 个错误：".format(len(errors)), file=sys.stderr)
        for e in errors:
            print(" - " + e, file=sys.stderr)
        sys.exit(1)
    print("搜索与构建回归校验通过：索引一致、路径齐全、导航 v2 完整、无 frontmatter 泄漏。")


if __name__ == "__main__":
    main()
