#!/usr/bin/env python3
"""同名覆盖防护（R07 新增，R08 五倍扩容增强，R09/R10/R11/R12/R13/R14/R15/R16/R17 沿用，R18 五倍基线第十一轮增强，R19 全量查漏补缺沿用，R20 终检与发布准备沿用：写入前 / 构建时双重检查）。

背景：R06 曾把 R05 政治章节《国际关系与国家利益.md》以同名文件覆盖，
导致 R05 少 1 章、累计章节数下降。本脚本把「禁止覆盖前轮同名文件」
沉淀为可机检规则，分两种用法：

1. 写入前守卫（A/B 分支写文件前调用）：
     python3 tools/check_no_overwrite.py check <目标路径> [...]
   目标文件已存在且 frontmatter.round != 目标轮次时报错退出，要求改用
   区分性文件名并同步 frontmatter chapter 与正文 H1。

2. 构建期全量扫描（build.sh 联动，默认模式）：
     python3 tools/check_no_overwrite.py            # 目标轮次自动取 index.json 的下一轮
     python3 tools/check_no_overwrite.py --round R07
   扫描 subjects/ 与 cheatsheets/ 全部内容文件，检测跨轮次「相同文件名」
   与「相同章节/表名」，任何同名跨轮出现即报错；同时核对目标轮次文件
   已登记到 data/index.json（避免写入后忘记重建索引）。

目标轮次默认 = data/index.json 当前轮次的下一轮（R19 → R20），无需硬编码。

R08 新增、R09/R10/R11/R12/R13/R14/R15/R16/R17 沿用、R18 增强、R19/R20 沿用（五倍基线，R11/R12 为综合专题跨学段轮、
R13/R14 为高三一轮复习轮，R15 为高三二轮专题突破轮且用带「突破」的区分性文件名，
R16 为高三二轮深化轮且用带「深化」的区分性文件名，R17 为高三三轮模拟与速查强化轮且用带「强化」的区分性文件名，R18 为高三三轮深化轮且用带「深化」的区分性文件名，R19 为全量查漏补缺轮且用带「查漏补缺」的区分性文件名，R20 为终检与发布准备轮且用带「终检」的区分性文件名，与 R15/R16/R17/R18/R19 同学段（高三复习轮），覆盖风险最高，须逐一查同名）：
3. 批量目标路径预检：--targets-file <清单> [--dry-run] 逐行读取目标路径，
   打印写入前 dry-run 报告，0 冲突方可写入（A/B 可一次查 405 章 + 165 表）；
   --expect-chapters N 对已开始写入的目标轮次强制章节数下限（R16/R17/R18/R19/R20 均为 405）。
4. 改名同步校验：--verify-sync 检查目标轮次 frontmatter chapter/title 与正文 H1 一致。
5. R14 新增 --preflight、R15/R16/R17/R18/R19/R20 沿用：目标轮次（R20）对 R01–R19 全部文件做跨轮
   同名预检（按文件名 + chapter/title 双键），并校验各轮章节数不减少、405 章目标路径 0 冲突。

只依赖 Python 标准库，不修改任何文件。
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RE_FM = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)


def read_round(path):
    """读取文件 frontmatter 的 round；无 frontmatter 返回空串。"""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ""
    if not text.startswith("---"):
        return ""
    m = RE_FM.match(text)
    if not m:
        return ""
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            if k.strip() == "round":
                return v.strip().strip("\"'")
    return ""


def read_field(path, field):
    """读取 frontmatter 的标量字段（chapter/title）。"""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ""
    if not text.startswith("---"):
        return ""
    m = RE_FM.match(text)
    if not m:
        return ""
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            if k.strip() == field:
                return re.sub(r"\s+", "", v.strip().strip("\"'"))
    return ""


def index_round():
    p = ROOT / "data" / "index.json"
    if not p.exists():
        return "R00"
    import json
    return str(json.loads(p.read_text(encoding="utf-8")).get("round", "R00"))


def next_round(rnd):
    m = re.match(r"^R(\d+)$", str(rnd))
    return "R{:02d}".format(int(m.group(1)) + 1) if m else "R01"


def content_files():
    files = []
    for base in ("subjects", "cheatsheets"):
        d = ROOT / base
        if d.exists():
            files.extend(p for p in d.rglob("*.md") if p.name != "README.md")
    return sorted(files)


def rel(path):
    """相对工作目录的可读路径；工作目录外的文件回退为绝对路径。"""
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def check_targets(targets, target_round, errors):
    """写入前守卫：目标已存在且不是本轮文件即报错。"""
    for raw in targets:
        path = Path(raw)
        if not path.is_absolute():
            path = (ROOT / path).resolve()
        if not path.exists():
            continue  # 不存在，可安全写入
        found = read_round(path)
        if found and found != target_round:
            errors.append("写入前同名防护：{} 已存在且 round={}（目标轮次 {}）；"
                          "请改用区分性文件名并同步 frontmatter chapter 与正文 H1".format(
                              rel(path), found, target_round))
        elif not found:
            errors.append("写入前同名防护：{} 已存在但无 frontmatter.round，"
                          "禁止覆盖，请改用区分性文件名".format(rel(path)))


def scan(target_round, errors):
    """构建期扫描：跨轮次相同文件名 / 相同章节表名检测。"""
    files = content_files()
    by_name = defaultdict(list)
    by_title = defaultdict(list)
    for path in files:
        rnd = read_round(path)
        if not rnd:
            continue  # 无 round 的文件由 link_check / regression_check 处理
        rel = path.relative_to(ROOT).as_posix()
        by_name[path.name].append((rnd, rel))
        title = read_field(path, "chapter") or read_field(path, "title")
        if title:
            by_title[title].append((rnd, rel))

    dup_count = 0
    for label, groups in (("文件名", by_name), ("章节/表名", by_title)):
        for key, items in groups.items():
            rounds = {r for r, _ in items}
            if len(rounds) > 1:
                dup_count += 1
                detail = "、".join("{}（{}）".format(p, r) for r, p in sorted(items))
                errors.append("跨轮同名防护：{}「{}」被多个轮次使用：{}".format(
                    label, key, detail))

    # 目标轮次已写入的文件须能被索引收录（写入后必须重建 data/）
    target_files = [p for p in files if read_round(p) == target_round]
    if target_files:
        try:
            import json
            index = json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))
            paths = {e["path"] for e in index["chapters"] + index["cheatsheets"]}
            missing = [p.relative_to(ROOT).as_posix() for p in target_files
                       if p.relative_to(ROOT).as_posix() not in paths]
            if missing:
                errors.append("目标轮次 {} 有 {} 个文件未登记进 data/index.json，请先运行 "
                              "bash scripts/build.sh 重建索引：{}".format(
                                  target_round, len(missing), "、".join(missing[:10])))
        except (OSError, ValueError, KeyError) as exc:
            errors.append("无法读取 data/index.json 核对目标轮次登记：{}".format(exc))
    print("同名防护扫描：{} 个内容文件；跨轮同名 {} 项；目标轮次 {} 已写入 {} 个文件".format(
        len(files), dup_count, target_round, len(target_files)))
    return target_files


def round_num(rnd):
    m = re.match(r"^R(\d+)$", str(rnd))
    return int(m.group(1)) if m else 0


def per_round_counts(files):
    """按轮次统计章节/速查表数量，供「每轮章节数不减少」校验。"""
    counts = defaultdict(lambda: {"chapters": 0, "cheatsheets": 0})
    for p in files:
        rnd = read_round(p)
        if not rnd:
            continue
        key = "chapters" if "subjects" in p.parts else "cheatsheets"
        counts[rnd][key] += 1
    return counts


def check_round_counts(target_round, errors):
    """R14 新增、R15/R16/R17/R18/R19/R20 沿用：逐轮章节数不减少（升序相邻轮次对比，前轮被覆盖即拦截）。"""
    counts = per_round_counts(content_files())
    rounds = sorted((r for r, c in counts.items()
                     if (c["chapters"] or c["cheatsheets"]) and round_num(r)),
                    key=round_num)
    prev = None
    for r in rounds:
        cur = counts[r]["chapters"]
        if prev is not None and cur < prev[1]:
            errors.append("章节数回退：{} 章节数 {} 少于上一轮 {} 的 {}，疑似前轮被同名覆盖".format(
                r, cur, prev[0], prev[1]))
        prev = (r, cur)
    print("每轮章节数不减少校验：{}".format(
        "、".join("{}={}".format(r, counts[r]["chapters"]) for r in rounds)))
    return counts


def check_cross_round_preflight(target_round, errors):
    """R14 新增、R15/R16/R17/R18/R19/R20 沿用：目标轮次对更早轮次的跨轮同名预检（文件名 + chapter/title 双键）。"""
    files = content_files()
    earlier = [p for p in files if 0 < round_num(read_round(p)) < round_num(target_round)]
    target = [p for p in files if read_round(p) == target_round]
    earlier_name = defaultdict(list)
    earlier_title = defaultdict(list)
    for p in earlier:
        earlier_name[p.name].append(p)
        title = read_field(p, "chapter") or read_field(p, "title")
        if title:
            earlier_title[title].append(p)
    collisions = 0
    for p in target:
        for label, index, key in (("文件名", earlier_name, p.name),
                                  ("章节/表名", earlier_title,
                                   read_field(p, "chapter") or read_field(p, "title"))):
            if key and key in index:
                collisions += 1
                hits = "、".join(rel(x) for x in index[key][:5])
                errors.append("跨轮同名预检：{}「{}」与前轮同名（目标 {} ↔ 前轮 {}）".format(
                    label, key, rel(p), hits))
    print("跨轮同名预检：目标轮次 {} 文件 {} 个，对比更早轮次 {} 个文件，同名 {} 项".format(
        target_round, len(target), len(earlier), collisions))
    return target


def verify_sync(target_round, errors):
    """R08 新增、R09/R10/R11/R12/R13/R14/R15/R16/R17/R18/R19/R20 沿用：目标轮次 frontmatter chapter/title 与正文 H1 同步校验。"""
    import wiki_rules as rules
    files = [p for p in content_files() if read_round(p) == target_round]
    for path in files:
        text = path.read_text(encoding="utf-8")
        meta, _ = rules.parse_frontmatter(text)
        rules.check_title_h1_sync(path, text, meta, errors)
    print("改名同步校验：目标轮次 {}，检查 {} 个文件的 chapter/title 与正文 H1".format(
        target_round, len(files)))
    return files


def main():
    ap = argparse.ArgumentParser(description="study-wiki 同名覆盖防护（R20 终检与发布准备沿用）")
    ap.add_argument("paths", nargs="*", help="check 模式下的目标文件路径")
    ap.add_argument("--round", help="目标轮次；默认取 index.json 当前轮次的下一轮")
    ap.add_argument("--check", action="store_true", help="写入前守卫模式（检查 paths）")
    ap.add_argument("--targets-file", help="批量目标路径清单（每行一个，# 开头为注释）")
    ap.add_argument("--dry-run", action="store_true", help="打印写入前 dry-run 报告")
    ap.add_argument("--verify-sync", action="store_true", help="chapter/title 与正文 H1 同步校验")
    ap.add_argument("--preflight", action="store_true",
                    help="R14 新增、R15/R16/R17/R18/R19/R20 沿用：目标轮次对前轮跨轮同名预检 + 每轮章节数不减少校验")
    ap.add_argument("--expect-chapters", type=int,
                    help="目标轮次章节数下限（已开始写入时强制，R16/R17/R18/R19/R20 均为 405）")
    args = ap.parse_args()

    target_round = args.round or next_round(index_round())
    errors = []
    if args.preflight:
        check_cross_round_preflight(target_round, errors)
        check_round_counts(target_round, errors)
        if args.targets_file:
            lines = Path(args.targets_file).read_text(encoding="utf-8").splitlines()
            targets = [line.strip() for line in lines
                       if line.strip() and not line.lstrip().startswith("#")]
            check_targets(targets, target_round, errors)
            print("写入前 dry-run 报告（{}）：检查 {} 个目标路径（{}）".format(
                target_round, len(targets), "0 冲突方可写入" if not errors else "存在冲突"))
    elif args.verify_sync:
        verify_sync(target_round, errors)
    elif args.targets_file:
        lines = Path(args.targets_file).read_text(encoding="utf-8").splitlines()
        targets = [line.strip() for line in lines
                   if line.strip() and not line.lstrip().startswith("#")]
        check_targets(targets, target_round, errors)
        print("写入前 dry-run 报告（{}）：检查 {} 个目标路径（{}）".format(
            target_round, len(targets), "0 冲突方可写入" if not errors else "存在冲突"))
    elif args.check or args.paths:
        checked = [p for p in args.paths if p != "check"]  # 兼容 check <path> 字面量
        if not checked:
            ap.error("写入前守卫模式需要提供目标文件路径")
        check_targets(checked, target_round, errors)
        print("写入前守卫：目标轮次 {}，检查 {} 个路径".format(target_round, len(checked)))
    else:
        target_files = scan(target_round, errors)
        if args.expect_chapters and target_files:
            chapters = [p for p in target_files if "subjects" in p.parts]
            if len(chapters) < args.expect_chapters:
                errors.append("目标轮次 {} 已写入 {} 章，低于下限 {} 章（半成品，禁止构建）".format(
                    target_round, len(chapters), args.expect_chapters))

    if errors:
        print("同名防护未通过（{} 项）：".format(len(errors)), file=sys.stderr)
        for e in errors:
            print(" - " + e, file=sys.stderr)
        sys.exit(1)
    print("同名防护通过：无覆盖风险。")


if __name__ == "__main__":
    main()
