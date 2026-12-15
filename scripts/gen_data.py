#!/usr/bin/env python3
"""扫描 subjects/ 与 cheatsheets/，生成 data/nav.json 与 data/index.json。

R02 增强：
- 每个章节/速查表条目带 round 字段，可按轮次检索；
- nav.json / index.json 新增 rounds 列表与 by_round 分组
  （轮次 → 学科 → 学段 的导航分组，以及各轮次的条目统计）；
- 当前轮次自动取 frontmatter 中出现的最新轮次，不硬编码 R01/R02。

R03 增强（导航 v2）：
- nav.json 新增 search 入口、round_tabs 轮次标签页、breadcrumb 面包屑定义，
  供所有页面页头统一渲染；学科交叉链接沿用 subjects 列表，不硬编码轮次。

R06 增强（三倍扩容）：
- index.json 新增 cheatsheet_index（按学科/按轮次/跨科专题的速查表分组），
  供速查表索引页按学科/轮次/主题检索与折叠呈现；
- nav.json 新增 cheatsheet_by_round（速查表按轮次导航）与 stats 规模摘要；
  轮次与数量始终由真实文件推导，不硬编码。

R07 增强（三倍基线）：
- 新增 by_round 每轮章节数「不减少」校验：相邻轮次章节数下降即中止构建，
  防止同名覆盖导致前轮条目丢失（R06 曾把 R05 一章覆盖成 R06）；
- 学段映射 STAGE_ROUND_MAP 新增 R07（选择性必修二/下册），
  解析轮次仍由真实文件推导。

R08 增强（五倍扩容）、R09/R10/R11/R12/R13/R14/R15/R16 沿用、R17 五倍基线第十轮沿用：
- nav.json / index.json 新增 baseline 元数据（五倍下限声明，取自
  tools/wiki_rules.py::ROUND_BASELINE，供规则校验与构建清单核对）；
- 轮次、by_round、cheatsheet_index、cheatsheet_by_round、stats 仍全部由真实文件
  推导，不硬编码 405/2025/165/1000/988/1432/1570/1558/2140/2128/2710/2698/3280/3268/3850/3838/4420/4408/4990/4978/5560/5548/6130/6118 等数量；
  R08 满量自动得到 702 章/3510 点/286 表/3432 要点，搜索页 988 条，构建 1000 页；
  R09 满量自动得到 1107 章/5535 点/451 表/5412 要点，搜索页 1558 条，构建 1570 页；
  R10 满量自动得到 1512 章/7560 点/616 表/7392 要点，搜索页 2128 条，构建 2140 页；
  R11 满量自动得到 1917 章/9585 点/781 表/9372 要点，搜索页 2698 条，构建 2710 页；
  R12 满量自动得到 2322 章/11610 点/946 表/11352 要点，搜索页 3268 条，构建 3280 页；
  R13 满量自动得到 2727 章/13635 点/1111 表/13332 要点，搜索页 3838 条，构建 3850 页；
  R14 满量自动得到 3132 章/15660 点/1276 表/15312 要点，搜索页 4408 条，构建 4420 页；
  R15 满量自动得到 3537 章/17685 点/1441 表/17292 要点，搜索页 4978 条，构建 4990 页；
  R16 满量自动得到 3942 章/19710 点/1606 表/19272 要点，搜索页 5548 条，构建 5560 页；
  R17 满量自动得到 4347 章/21735 点/1771 表/21252 要点，搜索页 6118 条，构建 6130 页。

只依赖 Python 标准库；可重复执行，始终以磁盘上的真实文件为准。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import wiki_rules as rules  # noqa: E402

# 五倍下限的政策元数据（与 rules.ROUND_BASELINE 单一来源），非数量推导常量。
BASELINE_META = dict(rules.ROUND_BASELINE)
BASELINE_META["effective_round"] = "R{:02d}".format(rules.FIVEX_EFFECTIVE_ROUND)
NAV_PATH = ROOT / "data" / "nav.json"
INDEX_PATH = ROOT / "data" / "index.json"
UNROUNDED = "未标注"

SUBJECTS = [
    ("yuwen", "语文", "必修上册"),
    ("shuxue", "数学", "必修一"),
    ("yingyu", "英语", "必修一"),
    ("wuli", "物理", "必修一"),
    ("huaxue", "化学", "必修一"),
    ("shengwu", "生物", "必修一"),
    ("lishi", "历史", "中外历史纲要上"),
    ("dili", "地理", "必修一"),
    ("zhengzhi", "思想政治", "必修一"),
]
NAME_BY_CODE = {code: name for code, name, _ in SUBJECTS}


def parse_frontmatter(text):
    """返回 (dict, 正文)。无 frontmatter 时 dict 为空。"""
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"\'')
    return meta, text[m.end():]


def round_key(r):
    """R11 排在 R10 之后；未标注轮次排最后。"""
    m = re.match(r"^R(\d+)$", str(r))
    return (0, int(m.group(1))) if m else (1, 0)


def sorted_rounds(rounds):
    """去重并按轮次序号排序。"""
    return sorted(set(rounds), key=round_key)


def count_points(body, meta):
    """要点数：优先 frontmatter 的 points/knowledge_points，否则数列表/表格行。"""
    for key in ("points", "knowledge_points", "要点数"):
        if key in meta and str(meta[key]).isdigit():
            return int(meta[key])
    bullets = len(re.findall(r"^\s*[-*+]\s+", body, re.M))
    numbered = len(re.findall(r"^\s*\d+[\.、)]\s*", body, re.M))
    return bullets + numbered


def rel(path):
    return path.relative_to(ROOT).as_posix()


def scan():
    chapters = []
    cheatsheets = []
    nav_subjects = []
    rounds = []

    for code, name, default_stage in SUBJECTS:
        sdir = ROOT / "subjects" / code
        stages = {}

        for md in sorted(sdir.rglob("*.md")):
            if md.name == "README.md":
                continue
            text = md.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(text)
            rnd = meta.get("round") or UNROUNDED
            if rnd != UNROUNDED:
                rounds.append(rnd)
            parts = md.relative_to(sdir).parts
            stage = meta.get("stage") or (parts[0] if len(parts) > 1 else default_stage)
            title = meta.get("chapter") or md.stem
            kp = meta.get("knowledge_points")
            kp = int(kp) if str(kp).isdigit() else count_points(body, meta)
            entry = {
                "subject": meta.get("subject") or name,
                "subject_code": code,
                "stage": stage,
                "chapter": title,
                "path": rel(md),
                "knowledge_points": kp,
                "round": rnd,
                "words": len(text),
            }
            chapters.append(entry)
            stages.setdefault(stage, []).append({
                "title": title,
                "path": rel(md),
                "knowledge_points": kp,
                "round": rnd,
            })

        nav_subjects.append({
            "code": code,
            "name": name,
            "home": rel(sdir / "README.md") if (sdir / "README.md").exists() else "",
            "stages": [
                {"name": stage, "chapters": items}
                for stage, items in sorted(stages.items())
            ],
        })

    cdir = ROOT / "cheatsheets"
    for md in sorted(cdir.rglob("*.md")):
        if md.name == "README.md":
            continue
        text = md.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        rnd = meta.get("round") or UNROUNDED
        if rnd != UNROUNDED:
            rounds.append(rnd)
        parts = md.relative_to(cdir).parts
        is_topic = parts[0] == "topics"
        code = "" if is_topic else parts[0]
        cheatsheets.append({
            "type": "topic" if is_topic else "subject",
            "subject_code": code,
            "subject": NAME_BY_CODE.get(code, "跨科专题"),
            "name": meta.get("title") or md.stem,
            "path": rel(md),
            "points": count_points(body, meta),
            "round": rnd,
            "words": len(text),
        })

    return nav_subjects, chapters, cheatsheets, rounds


def current_round(rounds):
    """取内容中出现的最新轮次（如 R02），无内容时回退 R01。不硬编码轮次号。"""
    valid = [r for r in rounds if r != UNROUNDED]
    return sorted_rounds(valid)[-1] if valid else "R01"


def build_grouping(nav_subjects, chapters, cheatsheets):
    """按轮次分组：index 用条目数与路径清单，nav 用 轮次→学科→学段 导航树。"""
    rounds = sorted_rounds(
        [c["round"] for c in chapters] + [c["round"] for c in cheatsheets]
    )
    by_round = {}
    for r in rounds:
        ch = [c for c in chapters if c["round"] == r]
        cs = [c for c in cheatsheets if c["round"] == r]
        by_round[r] = {
            "chapters": len(ch),
            "knowledge_points": sum(c["knowledge_points"] for c in ch),
            "cheatsheets": len(cs),
            "cheatsheet_points": sum(c["points"] for c in cs),
            "chapter_paths": [c["path"] for c in ch],
            "cheatsheet_paths": [c["path"] for c in cs],
        }

    nav_by_round = {}
    cheat_by_round = {}
    for r in rounds:
        subjects = {}
        for s in nav_subjects:
            stages = {}
            for stage in s["stages"]:
                items = [c for c in stage["chapters"] if c.get("round") == r]
                if items:
                    stages[stage["name"]] = items
            if stages:
                subjects[s["code"]] = {"name": s["name"], "stages": stages}
        if subjects:
            nav_by_round[r] = subjects
        # R06：速查表也纳入按轮次导航（学科表 + 跨科专题）
        cs = [c for c in cheatsheets if c["round"] == r]
        if cs:
            cheat_by_round[r] = {
                "subject": [c for c in cs if c["type"] == "subject"],
                "topic": [c for c in cs if c["type"] == "topic"],
            }
    return rounds, by_round, nav_by_round, cheat_by_round


def build_cheatsheet_index(cheatsheets):
    """R06：速查表按学科 / 按轮次 / 跨科专题分组，供索引页与检索使用。"""
    by_subject = []
    for code, name, _default_stage in SUBJECTS:
        items = [c for c in cheatsheets if c["subject_code"] == code]
        if not items:
            continue
        by_subject.append({
            "code": code,
            "name": name,
            "count": len(items),
            "points": sum(c["points"] for c in items),
            "rounds": sorted_rounds([c["round"] for c in items]),
            "paths": [c["path"] for c in items],
        })
    topics = [c for c in cheatsheets if c["type"] == "topic"]
    return {
        "by_subject": by_subject,
        "topics": {
            "count": len(topics),
            "points": sum(c["points"] for c in topics),
            "paths": [c["path"] for c in topics],
        },
        "total": len(cheatsheets),
        "total_points": sum(c["points"] for c in cheatsheets),
    }


def main():
    nav_subjects, chapters, cheatsheets, rounds = scan()
    total_kp = sum(c["knowledge_points"] for c in chapters)
    total_points = sum(c["points"] for c in cheatsheets)
    round_name = current_round(rounds)
    round_list, index_by_round, nav_by_round, cheat_by_round = build_grouping(
        nav_subjects, chapters, cheatsheets)

    # R07：每轮章节数不得减少（相邻轮次比较，下降即中止，防止同名覆盖）。
    def rn(r):
        m = re.match(r"^R(\d+)$", str(r))
        return int(m.group(1)) if m else -1
    ordered = sorted(round_list, key=rn)
    for prev, curr in zip(ordered, ordered[1:]):
        if rn(curr) != rn(prev) + 1:
            continue
        pc = index_by_round.get(prev, {}).get("chapters", 0)
        cc = index_by_round.get(curr, {}).get("chapters", 0)
        if cc < pc:
            raise SystemExit(
                "gen_data 校验失败：章节数下降 {}（{} 章）→ {}（{} 章），"
                "前轮章节数不得减少，请检查是否被同名覆盖".format(prev, pc, curr, cc))

    nav = {
        "schema_version": 2,
        "generated_by": "scripts/gen_data.py",
        "round": round_name,
        "rounds": round_list,
        "description": "全站导航数据源：学科 → 学段 → 章节；另提供按轮次分组的 by_round 与导航 v2 入口",
        "baseline": BASELINE_META,
        "by_round": nav_by_round,
        "subjects": nav_subjects,
        # —— 导航 v2（R03）：搜索入口 / 轮次标签 / 面包屑，均相对站点根 ——
        "search": {
            "title": "全站搜索",
            "path": "search/index.html",
            "description": "离线关键词 / 学科 / 轮次检索，索引覆盖全部章节与速查表",
        },
        "round_tabs": [
            {"round": r, "label": r, "current": r == round_name}
            for r in round_list
        ],
        "breadcrumb": {
            "root": {"title": "首页", "path": "index.html"},
            "search": {"title": "全站搜索", "path": "search/index.html"},
            "cheatsheets": {"title": "速查表", "path": "cheatsheets/index.html"},
        },
        "cross_links": [
            {"code": s["code"], "name": s["name"], "path": s["home"]}
            for s in nav_subjects if s.get("home")
        ],
        # —— R06 扩容：速查表按轮次导航 + 规模摘要 ——
        "cheatsheet_by_round": cheat_by_round,
        "stats": {
            "subjects": len([s for s in nav_subjects if s["stages"] or s["home"]]),
            "chapters": len(chapters),
            "knowledge_points": total_kp,
            "cheatsheets": len(cheatsheets),
            "cheatsheet_points": total_points,
        },
    }
    index = {
        "schema_version": 2,
        "generated_by": "scripts/gen_data.py",
        "round": round_name,
        "rounds": round_list,
        "description": "全站索引：章节与速查表条目（每条带 round），并提供按轮次统计的 by_round",
        "baseline": BASELINE_META,
        "stats": {
            "subjects": len([s for s in nav_subjects if s["stages"] or s["home"]]),
            "chapters": len(chapters),
            "knowledge_points": total_kp,
            "cheatsheets": len(cheatsheets),
            "cheatsheet_points": total_points,
        },
        "by_round": index_by_round,
        "cheatsheet_index": build_cheatsheet_index(cheatsheets),
        "chapters": chapters,
        "cheatsheets": cheatsheets,
    }

    NAV_PATH.parent.mkdir(parents=True, exist_ok=True)
    NAV_PATH.write_text(json.dumps(nav, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    INDEX_PATH.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("生成 {}: {} 学科，轮次 {}".format(rel(NAV_PATH), len(nav_subjects), round_list))
    print("生成 {}: {} 章 / {} 知识点 / {} 速查表，轮次 {}".format(
        rel(INDEX_PATH), len(chapters), total_kp, len(cheatsheets), round_list))


if __name__ == "__main__":
    main()
