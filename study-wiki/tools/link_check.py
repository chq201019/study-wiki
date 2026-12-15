#!/usr/bin/env python3
"""本机校验（R20 五倍基线终轮 · 终检与发布准备增强）：相对链接 + 索引一致性 + 结构规则 + 构建产物回归。

在原「链接与索引一致性」基础上新增可机检规则（规则实现见 tools/wiki_rules.py）：
- 章节 frontmatter 字段/类型/未声明字段、stage-round 映射（含 R07）、byline、知识点连续编号、四段结构；
- 速查表 frontmatter 字段/类型/未声明字段、stage-round 映射、byline、中文层级连续、要点编号 1..points；
- README 示例轮次不得落后于当前轮次、禁旧轮次字面量；
- 构建产物搜索页入口、速查表索引页（分组/检索/条目数）、frontmatter 泄漏与 HTML 站内断链回归；
- R07 新增：by_round 每轮章节数不减少（防前轮被同名覆盖）；跨轮同名检测由
  build.sh 联动的 tools/check_no_overwrite.py 覆盖；
- R08 新增：结构审计覆盖 702 章/286 表，四段结构覆盖 2025 知识点，速查表表格列数
  与 chapter/title↔H1 同步校验，五倍基线数量下限（405/2025/165/每表12点）；
- R09 新增：结构审计覆盖 1107 章/451 表，四段结构覆盖 5535 知识点；接入
  R08 已修 6 组防复现、标题—内容一致性、同章模板重复、要点对应表名校验；
- R10 新增：满量审计 1512 章/616 表、四段 7560 点；接入四段语义对应、导语句句号、
  R09 已修 5 组防复现（后三者仅 R10+ 生效）。
- R11 新增：满量审计 1917 章/781 表、四段 9585 点；接入 R10 已修 4 组防复现
  （2-溴丙烷命名 / 概念五种基本关系 / 气体定律条件前提 / 台账数字，仅 R11+ 生效）。
- R12 新增：满量审计 2322 章/946 表、四段 11610 点；接入 R11 已修 5 组防复现
  （试剂口径 / wiki_rules 规则 / 侵蚀堆积 / 自治机关残句 / 台账数字，仅 R12+ 生效）。
- R13 新增：满量审计 2727 章/1111 表、四段 13635 点；接入 R12 已修 3 组防复现
  （细胞因子术语 / NaCl 电子式 / 台账数字，仅 R13+ 生效）；HTML 约 95000 条站内链接。
- R14 新增：满量审计 3132 章/1276 表、四段 15660 点；接入 R13 已修 3 组防复现
  （K/2 捕捞数量关系 / 年龄结构术语 / 台账数字，仅 R14+ 生效）；HTML 约 118000 条站内链接。
- R15 新增：满量审计 3537 章/1441 表、四段 17685 点；接入 R14 已修 3 组防复现
  （政治教材口径「发展是和平的保障」禁「基础」/ 跨轮同主题口径一致性 / 台账数字，
  逐行规则仅 R15+ 生效，跨轮一致性对 R13–R15 全量比对）；HTML 约 130000 条站内链接。
- R16 新增：满量审计 3942 章/1606 表、四段 19710 点；接入 R15 已修 2 组防复现
  （政治教材口径「经济全球化实质是以发达资本主义国家为主导的」禁「本质是资源在
  全球范围优化配置」/ 跨轮同主题口径 R15·R16 一致性 / 台账数字，逐行规则仅 R16+
  生效）；HTML 约 145000 条站内链接。
- R17 新增：满量审计 4347 章/1771 表、四段 21735 点；接入 R16 已修 2 组防复现
  （地理规律须限定「北回归线以北」禁泛写「北半球某地」/ 跨轮同主题口径 R16·R17
  一致性 / 台账数字，逐行规则仅 R17+ 生效）；HTML 约 165000 条站内链接。
- R18 新增：满量审计 4752 章/1936 表、四段 23760 点；接入 R17 已修 2 组防复现
  （历史阶段结论须含「清代设军机处」禁「明代废丞相使专制达到顶峰」/ 跨轮同主题口径
  R17·R18 一致性 / 台账数字，逐行规则仅 R18+ 生效）；HTML 约 190000 条站内链接。
- R19 新增：满量审计 5157 章/2101 表、四段 25785 点；接入 R18 已修 2 组防复现
  （正午太阳方位规律须限定北回归线以北、禁扩大为昼夜长短规律只适用于北回归线以北 /
  跨轮同主题口径 R17·R18·R19 一致性 / 台账数字，逐行规则仅 R19+ 生效）；
  HTML 约 215000 条站内链接。
- R20 新增：满量审计 5562 章/2266 表、四段 27810 点；接入 R19 撰写期已修 2 组
  防复现（全反射须光密到光疏禁光疏到光密 / 磁通量归物理禁入数学区；辨析语境
  不误报 / 跨轮同主题口径 R18·R19·R20 一致性 / 台账数字，逐行规则仅 R20+ 生效）；
  HTML 约 240000 条站内链接。
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import wiki_rules as rules

ROOT = Path(__file__).resolve().parent.parent
errors = []
checked_links = 0

md_files = [p for p in ROOT.rglob("*.md")
            if "build" not in p.relative_to(ROOT).parts]

link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for md in md_files:
    text = md.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        target = target.strip().split(" ")[0]
        if not target or target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = (md.parent / target.split("#")[0]).resolve()
        checked_links += 1
        if not path.exists():
            errors.append("{}: 链接目标不存在 -> {}".format(
                md.relative_to(ROOT).as_posix(), target))

for name in ("index.json", "nav.json"):
    path = ROOT / "data" / name
    if not path.exists():
        errors.append("缺少 {}".format(path.relative_to(ROOT).as_posix()))
        continue
    data = json.loads(path.read_text(encoding="utf-8"))

index = json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))
chapter_paths = set()
for entry in index["chapters"] + index["cheatsheets"]:
    chapter_paths.add(entry["path"])
    if not (ROOT / entry["path"]).exists():
        errors.append("index.json 条目文件不存在 -> {}".format(entry["path"]))
    for key in ("knowledge_points", "points"):
        if key in entry and not isinstance(entry[key], int):
            errors.append("index.json 条目 {} 的 {} 非整数".format(entry["path"], key))
    if not isinstance(entry.get("round"), str):
        errors.append("index.json 条目缺少 round 字段 -> {}".format(entry["path"]))

# 轮次检索字段一致性：rounds 列表、by_round 统计须与逐条 round 对得上
rounds = index.get("rounds")
by_round = index.get("by_round")
if not isinstance(rounds, list) or not isinstance(by_round, dict):
    errors.append("index.json 缺少 rounds 列表或 by_round 分组")
else:
    if set(rounds) != set(by_round):
        errors.append("index.json rounds 与 by_round 键不一致")
    for rnd in rounds:
        ch = [c for c in index["chapters"] if c.get("round") == rnd]
        cs = [c for c in index["cheatsheets"] if c.get("round") == rnd]
        group = by_round.get(rnd, {})
        expected = {
            "chapters": len(ch),
            "knowledge_points": sum(c["knowledge_points"] for c in ch),
            "cheatsheets": len(cs),
            "cheatsheet_points": sum(c["points"] for c in cs),
        }
        for key, value in expected.items():
            if group.get(key) != value:
                errors.append("index.json by_round[{}].{} 与条目不一致".format(rnd, key))
    # R08 新增：五倍基线专项（已开始写入的 R08+ 轮次须达 405/2025/165/每表12点）。
    rules.check_fivex_baseline(index, errors)
    # R07 新增：每轮章节数不得减少（R06 曾因同名覆盖使 R05 由 27 降为 26）。
    # 按轮次序号相邻比较章节数，下降即报错；不硬编码 27/81 等具体数量。
    def rn(r):
        m = re.match(r"^R(\d+)$", str(r))
        return int(m.group(1)) if m else -1
    ordered = sorted(rounds, key=rn)
    for prev, curr in zip(ordered, ordered[1:]):
        if rn(curr) != rn(prev) + 1:
            continue  # 轮次不连续时只比较序号相邻的实际轮次
        pc = by_round.get(prev, {}).get("chapters", 0)
        cc = by_round.get(curr, {}).get("chapters", 0)
        if cc < pc:
            errors.append("index.json by_round 章节数下降：{} 为 {} 章，{} 仅 {} 章"
                          "（前轮章节数不得减少，检查是否被同名覆盖）".format(prev, pc, curr, cc))

nav = json.loads((ROOT / "data" / "nav.json").read_text(encoding="utf-8"))
if not isinstance(nav.get("rounds"), list) or not isinstance(nav.get("by_round"), dict):
    errors.append("nav.json 缺少 rounds 列表或 by_round 分组")
for subject in nav["subjects"]:
    for stage in subject["stages"]:
        for chapter in stage["chapters"]:
            if not (ROOT / chapter["path"]).exists():
                errors.append("nav.json 章节文件不存在 -> {}".format(chapter["path"]))

stats = index["stats"]
if stats["chapters"] != len(index["chapters"]):
    errors.append("stats.chapters 与实际条目数不一致")
if stats["cheatsheets"] != len(index["cheatsheets"]):
    errors.append("stats.cheatsheets 与实际条目数不一致")
if stats["knowledge_points"] != sum(c["knowledge_points"] for c in index["chapters"]):
    errors.append("stats.knowledge_points 与实际不一致")
if stats.get("cheatsheet_points") != sum(c["points"] for c in index["cheatsheets"]):
    errors.append("stats.cheatsheet_points 与实际不一致")
if "cheatsheet_index" not in index:
    errors.append("index.json 缺少 cheatsheet_index 速查表分组数据")
else:
    ci = index["cheatsheet_index"]
    if ci.get("total") != len(index["cheatsheets"]):
        errors.append("index.json cheatsheet_index.total 与速查表条目数不一致")
    if ci.get("total_points") != sum(c["points"] for c in index["cheatsheets"]):
        errors.append("index.json cheatsheet_index.total_points 与实际不一致")
    for g in ci.get("by_subject", []):
        actual = [c for c in index["cheatsheets"] if c["subject_code"] == g["code"]]
        if g.get("count") != len(actual) or len(g.get("paths", [])) != len(actual):
            errors.append("index.json cheatsheet_index.by_subject[{}] 分组数量不一致".format(g["code"]))
        for path in g.get("paths", []):
            if not (ROOT / path).exists():
                errors.append("cheatsheet_index.by_subject 路径不存在 -> {}".format(path))

# —— R04 新增 / R05 增强：结构规则审计 ——
chapter_files = [p for p in (ROOT / "subjects").rglob("*.md")
                 if p.name != "README.md"]
cheat_files = [p for p in (ROOT / "cheatsheets").rglob("*.md")
               if p.name != "README.md"]
audited_kp = 0
audited_parts = 0
for md in chapter_files:
    text = md.read_text(encoding="utf-8")
    nums = rules.check_chapter(md, text, errors)
    audited_kp += len(nums or [])
    audited_parts += 4 * len(nums or [])
    rules.check_title_h1_sync(md, text, rules.parse_frontmatter(text)[0], errors)
    # R09 新增：反错配 / 反模板 / R08 已修问题防复现（后三项仅 R09+ 生效）
    rules.check_r08_fixes(md, text, errors)
    rules.check_title_content_consistency(md, text, errors)
    rules.check_template_repetition(md, text, errors)
    # R10 新增（仅 R10+ 生效）：四段语义对应 / 导语句句号 / R09 已修问题防复现
    rules.check_four_part_semantic_mapping(md, text, errors)
    rules.check_intro_sentence_period(md, text, errors)
    rules.check_r09_fixes(md, text, errors)
    # R11 新增（仅 R11+ 生效）：R10 已修 4 组问题防复现（有机命名/概念五种关系/气体条件/台账）
    rules.check_r10_fixes(md, text, errors)
    # R12 新增（仅 R12+ 生效）：R11 已修 5 组防复现（试剂口径/侵蚀堆积/自治机关残句等）
    rules.check_r11_fixes(md, text, errors)
    # R13 新增（仅 R13+ 生效）：R12 已修 3 组防复现（细胞因子/NaCl 电子式/台账数字）
    rules.check_r12_fixes(md, text, errors)
    # R14 新增（仅 R14+ 生效）：R13 已修 3 组防复现（K/2 捕捞/年龄结构/台账数字）
    rules.check_r13_fixes(md, text, errors)
    # R15 新增（仅 R15+ 生效）：R14 已修 3 组防复现（政治教材口径禁「基础」等）
    rules.check_r14_fixes(md, text, errors)
    # R16 新增（仅 R16+ 生效）：R15 已修 2 组防复现（经济全球化实质口径等）
    rules.check_r15_fixes(md, text, errors)
    # R17 新增（仅 R17+ 生效）：R16 已修 2 组防复现（地球运动适用条件限定等）
    rules.check_r16_fixes(md, text, errors)
    # R18 新增（仅 R18+ 生效）：R17 已修 2 组防复现（君主专制顶峰阶段结论等）
    rules.check_r17_fixes(md, text, errors)
    # R19 新增（仅 R19+ 生效）：R18 已修 2 组防复现（正午太阳方位规律条件精确化等）
    rules.check_r18_fixes(md, text, errors)
    # R20 新增（仅 R20+ 生效）：R19 撰写期已修 2 组口径防复现（全反射光密到光疏 / 磁通量归物理）
    rules.check_r19_fixes(md, text, errors)
for md in cheat_files:
    text = md.read_text(encoding="utf-8")
    rules.check_cheatsheet(md, text, errors)  # 含要点编号与表格列数校验
    rules.check_topic_stage(md, text, rules.parse_frontmatter(text)[0], errors)
    rules.check_title_h1_sync(md, text, rules.parse_frontmatter(text)[0], errors)
    rules.check_r08_fixes(md, text, errors)
    rules.check_point_title_mapping(md, text, errors)
    rules.check_r09_fixes(md, text, errors)
    rules.check_r10_fixes(md, text, errors)
    rules.check_r11_fixes(md, text, errors)
    rules.check_r12_fixes(md, text, errors)
    rules.check_r13_fixes(md, text, errors)
    rules.check_r14_fixes(md, text, errors)
    # R16 新增（仅 R16+ 生效）：R15 已修 2 组防复现（经济全球化实质口径等）
    rules.check_r15_fixes(md, text, errors)
    # R17 新增（仅 R17+ 生效）：R16 已修 2 组防复现（地球运动适用条件限定等）
    rules.check_r16_fixes(md, text, errors)
    # R18 新增（仅 R18+ 生效）：R17 已修 2 组防复现（君主专制顶峰阶段结论等）
    rules.check_r17_fixes(md, text, errors)
    # R19 新增（仅 R19+ 生效）：R18 已修 2 组防复现（正午太阳方位规律条件精确化等）
    rules.check_r18_fixes(md, text, errors)
    # R20 新增（仅 R20+ 生效）：R19 撰写期已修 2 组口径防复现（全反射光密到光疏 / 磁通量归物理）
    rules.check_r19_fixes(md, text, errors)
# R15 新增：R13/R14/R15 跨轮同主题口径一致性全量比对（一次，非逐文件）
rules.check_r14_cross_round_wording(chapter_files + cheat_files, errors)
# R16 新增：R15/R16 跨轮同主题「经济全球化实质」口径一致性全量比对（一次，非逐文件）
rules.check_r15_cross_round_wording(chapter_files + cheat_files, errors)
# R17 新增：R16/R17 同主题「地球运动夏至日正午太阳方位」口径一致性全量比对（一次）
rules.check_r16_cross_round_wording(chapter_files + cheat_files, errors)
# R18 新增：R17/R18 同主题「政治制度·君主专制顶峰阶段结论」口径一致性全量比对（一次）
rules.check_r17_cross_round_wording(chapter_files + cheat_files, errors)
# R19 新增：R17/R18/R19 同主题「地理规律适用条件」口径一致性全量比对（一次）
rules.check_r18_cross_round_wording(chapter_files + cheat_files, errors)
# R20 新增：R18/R19/R20 同主题「全反射条件」口径一致性全量比对（一次）
rules.check_r19_cross_round_wording(chapter_files + cheat_files, errors)
readme = ROOT / "README.md"
if readme.exists():
    rules.check_readme_rounds(readme.read_text(encoding="utf-8"),
                              index.get("round", "R01"), errors)
print("结构规则审计：{} 章 / {} 速查表（frontmatter 字段/类型/未声明字段、stage-round 映射、byline、层级、编号、表格列数、chapter/title↔H1、轮次示例、R10 四段语义对应/导语句句号、R11 R10 已修 4 组防复现、R12 R11 已修 5 组防复现、R13 R12 已修 3 组防复现、R14 R13 已修 3 组防复现 / R15 R14 已修 3 组防复现 / R16 R15 已修 2 组防复现 / R17 R16 已修 2 组防复现 / R18 R17 已修 2 组防复现 / R19 R18 已修 2 组防复现 / R20 R19 已修 2 组防复现）".format(
    len(chapter_files), len(cheat_files)))
print("四段结构覆盖：{} 个知识点 / {} 个段落（知识点 1–N 连续）".format(audited_kp, audited_parts))

# —— R04 新增 / R05 沿用：构建产物回归（搜索页入口 / frontmatter 泄漏 / HTML 断链）——
BUILD = ROOT / "build"
manifest_path = BUILD / "manifest.json"
if manifest_path.exists():
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    pages = manifest.get("pages", [])
    if "search/index.html" not in pages:
        errors.append("manifest.json pages 缺少搜索页 search/index.html")
    if "cheatsheets/index.html" not in pages:
        errors.append("manifest.json pages 缺少速查表索引页 cheatsheets/index.html")
    # R06：速查表索引页须含分组容器、检索控件与内嵌数据，且条目数与索引一致
    cs_page = BUILD / "cheatsheets" / "index.html"
    if cs_page.exists():
        cs_html = cs_page.read_text(encoding="utf-8")
        for marker in ('id="cs-q"', 'id="cs-static"', 'id="cs-data"', '<details'):
            if marker not in cs_html:
                errors.append("速查表索引页缺少分组/检索标记：{}".format(marker))
        m = re.search(r'<script id="cs-data" type="application/json">(.*?)</script>', cs_html, re.S)
        if not m:
            errors.append("速查表索引页缺少内嵌 cs-data 数据")
        else:
            try:
                d = json.loads(m.group(1))
                if len(d.get("entries", [])) != len(index["cheatsheets"]):
                    errors.append("速查表索引页内嵌条目数与 index.json 不一致")
            except ValueError as exc:
                errors.append("速查表索引页 cs-data JSON 解析失败：{}".format(exc))
    leak_tokens = ["<p>subject:", "<p>code:", "<p>stage:",
                   "<p>knowledge_points:", "<p>round:"]
    html_broken = 0
    for rel in pages:
        page = BUILD / rel
        if not page.exists():
            errors.append("构建页面不存在：{}".format(rel))
            continue
        html = page.read_text(encoding="utf-8")
        if 'class="nav2"' not in html or "search/index.html" not in html:
            errors.append("构建页面缺少搜索入口：{}".format(rel))
        if any(tok in html for tok in leak_tokens):
            errors.append("构建页面 frontmatter 泄漏：{}".format(rel))
        for href in re.findall(r'href="([^"]+)"', html):
            href = href.split("#")[0].split("?")[0]
            if not href or href.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if not href.endswith((".html", ".json", ".css")):
                continue
            if not (page.parent / unquote(href)).resolve().exists():
                html_broken += 1
                errors.append("构建页面 HTML 断链：{} -> {}".format(rel, href))
    print("构建产物回归：{} 页，HTML 断链 {}".format(len(pages), html_broken))
else:
    print("构建产物回归：未发现 build/manifest.json，跳过（请先运行 bash scripts/build.sh）")

print("检查 Markdown 文件 {} 个，相对链接 {} 条".format(len(md_files), checked_links))
print("索引条目：{} 章 / {} 速查表；轮次 {}（当前 {}）".format(
    len(index["chapters"]), len(index["cheatsheets"]),
    index.get("rounds", []), index.get("round", "R01")))
if errors:
    print("发现 {} 个问题：".format(len(errors)), file=sys.stderr)
    for e in errors:
        print(" - " + e, file=sys.stderr)
    sys.exit(1)
print("校验通过：链接与索引一致。")
