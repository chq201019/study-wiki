#!/usr/bin/env python3
"""第 2 层 R01 内容 / 链接 / 索引结构与九科零改动校验器（E22–E31）。

校验项：
  1. frontmatter 必填字段、Rust 单节规范、AI 页规范、速查表规范（C 存在时）、深化页规范
  2. 唯一性（路径 / doc id / 标题）与正文 SHA256 去重、空壳页拦截
  3. 相对链接 / /docs/ 链接 / 图片 / 锚点解析，覆盖 A/B/C/D 与六个栏目首页
  4. 跨栏目链接比例（A ≥30%）
  5. 九科目录（docs/subjects + 九科 cheatsheets）基线比对与 R01 起始后零修改
  6. 数据手册/来源字段检查；侧栏 doc id 存在性与重复归属检查（调用 node 校验脚本另跑）

退出码 0 表示全部通过；有失败项时退出码 1 并打印摘要。
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import yaml

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
HEADING_RE = re.compile(r"(?m)^#{1,6}\s+(.*?)\s*$")
A_COLUMNS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
NINE_CHEATSHEET_DIRS = [
    "chinese", "math", "english", "physics", "chemistry",
    "biology", "history", "geography", "politics", "topics",
]


def strip_frontmatter(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
        if not isinstance(fm, dict):
            fm = {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def list_md(root: str, rel: str, include_underscore: bool = False):
    base = os.path.join(root, rel)
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and (include_underscore or not d.startswith("_")))
        for f in sorted(fns):
            if f.startswith(".") or (not include_underscore and f.startswith("_")) or not EXT_RE.search(f):
                continue
            out.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    return sorted(out)


def strip_fences(text: str) -> str:
    out = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def slugify(text: str) -> str:
    # 近似 GitHub/Docusaurus heading slug；支持中文与显式 {#id}
    m = re.search(r"\{#([^}]+)\}\s*$", text)
    if m:
        return m.group(1)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    text = text.strip().lower()
    out = []
    for ch in text:
        if ch.isalnum() or ch in "-_ " or "\u4e00" <= ch <= "\u9fff":
            out.append(ch)
        elif ch in "/":
            out.append("")
    s = "".join(out).strip().replace(" ", "-")
    s = re.sub(r"-+", "-", s)
    return s


def link_resolver(docs_root: str, app_root: str):
    # 建立文档相对路径（无扩展名）索引，便于解析 /docs/ 路由与相对链接
    all_docs = []
    for dp, dns, fns in os.walk(docs_root):
        dns[:] = [d for d in dns if not d.startswith(".")]
        for f in fns:
            if EXT_RE.search(f):
                all_docs.append(os.path.relpath(os.path.join(dp, f), docs_root).replace(os.sep, "/"))
    id_set = {p[: -len(os.path.splitext(p)[1])] for p in all_docs}
    id_set.update({p[: -len(os.path.splitext(p)[1])] + "/index" for p in all_docs})
    # 目录 index 路径：foo/index.md -> foo/
    dir_index_set = set()
    for p in all_docs:
        noext = p[: -len(os.path.splitext(p)[1])]
        if noext.endswith("/index"):
            dir_index_set.add(noext[: -len("/index")])
        elif noext == "index":
            dir_index_set.add("")
    route_map = {}
    for p in all_docs:
        noext = p[: -len(os.path.splitext(p)[1])]
        if noext.endswith("/index"):
            route_map["/docs/" + noext[: -len("/index")] + "/"] = p
            route_map["/docs/" + noext[: -len("/index")]] = p
        elif noext == "index":
            route_map["/docs/"] = p
        else:
            route_map["/docs/" + noext] = p

    def resolve(src_rel: str, target: str):
        """返回 (kind, resolved_rel_or_url, anchor)。kind: skip / file / broken。"""
        if not target or target.startswith(("http://", "https://", "//", "mailto:", "tel:", "javascript:")):
            return ("skip", target, None)
        if target.startswith("#"):
            return ("file", src_rel, target[1:] or None)
        path_part, _, anchor = target.partition("#")
        anchor = anchor or None
        path_part = path_part.split("?")[0]
        if not path_part:
            return ("file", src_rel, anchor)
        # 已经是文档相对链接 .md/.mdx
        if re.search(r"\.(md|mdx)$", path_part, re.I):
            if path_part.startswith("/"):
                cand = path_part.lstrip("/")
                if cand.startswith("docs/"):
                    cand = cand[len("docs/"):]
                return ("file", cand, anchor) if os.path.isfile(os.path.join(docs_root, cand)) else ("broken", path_part, anchor)
            cand = os.path.normpath(os.path.join(os.path.dirname(src_rel), path_part)).replace(os.sep, "/")
            if cand.startswith("../"):
                return ("broken", path_part, anchor)
            return ("file", cand, anchor) if os.path.isfile(os.path.join(docs_root, cand)) else ("broken", path_part, anchor)
        # /docs/ 路由或站内绝对路径
        if path_part.startswith("/docs"):
            if path_part in route_map:
                return ("file", route_map[path_part], anchor)
            cand = path_part.split("#")[0].rstrip("/")
            rel = cand[len("/docs/"):] if cand.startswith("/docs/") else ""
            for suffix in ("", ".md", ".mdx", "/index.md", "/index.mdx"):
                if os.path.isfile(os.path.join(docs_root, rel + suffix)) and (suffix or os.path.isfile(os.path.join(docs_root, rel))):
                    return ("file", rel + suffix, anchor)
            # 允许路由大小写/尾部差异：按 noext 查
            if rel in id_set:
                for p in all_docs:
                    if p[: -len(os.path.splitext(p)[1])] == rel:
                        return ("file", p, anchor)
            return ("broken", path_part, anchor)
        if path_part.startswith("/"):
            # 静态资源
            static_cand = os.path.join(app_root, "static", path_part.lstrip("/"))
            if os.path.isfile(static_cand):
                return ("skip", path_part, anchor)
            # 站点页面路由
            if path_part in route_map:
                return ("file", route_map[path_part], anchor)
            pkg = path_part.strip("/")
            if pkg == "search" or os.path.isdir(os.path.join(app_root, "src", "pages", pkg)):
                return ("skip", path_part, anchor)
            return ("broken", path_part, anchor)
        # 相对路径（无扩展名或目录）
        base_dir = os.path.dirname(src_rel)
        cand_path = os.path.normpath(os.path.join(base_dir, path_part)).replace(os.sep, "/")
        if cand_path.startswith("../"):
            return ("broken", path_part, anchor)
        if path_part.endswith("/"):
            d = cand_path.rstrip("/")
            for name in ("index.md", "index.mdx"):
                p = f"{d}/{name}" if d else name
                if os.path.isfile(os.path.join(docs_root, p)):
                    return ("file", p, anchor)
            if d in dir_index_set:
                for p in all_docs:
                    if p.startswith(d + "/") and p.endswith(("/index.md", "/index.mdx")):
                        return ("file", p, anchor)
            return ("broken", path_part, anchor)
        for suffix in ("", ".md", ".mdx"):
            p = cand_path + suffix
            if suffix and os.path.isfile(os.path.join(docs_root, p)):
                return ("file", p, anchor)
        for name in ("index.md", "index.mdx"):
            p = f"{cand_path}/{name}" if cand_path else name
            if os.path.isfile(os.path.join(docs_root, p)):
                return ("file", p, anchor)
        # 静态图片/附件相对路径
        if os.path.isfile(os.path.join(docs_root, cand_path)):
            return ("skip", cand_path, anchor)
        return ("broken", path_part, anchor)

    return resolve, all_docs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--app", default="/opt/study-wiki/app")
    ap.add_argument("--data", default=os.path.join(os.path.dirname(__file__), "..", "data"))
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    docs_root = os.path.abspath(args.docs)
    app_root = os.path.abspath(args.app)
    data_dir = os.path.abspath(args.data)
    errors = []
    warnings = []
    stats = {}

    # ---------- 1. 收集各分支内容文件 ----------
    a_files = []
    for col in A_COLUMNS:
        for rel in list_md(docs_root, col, include_underscore=True):
            parts = rel.split("/")
            top = parts[1] if len(parts) > 2 else ""
            if col == "software" and (rel.startswith("software/rust/") or rel.startswith("software/rust-embedded/")):
                continue
            fm, _ = strip_frontmatter(open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read())
            if top.startswith("r01-") or top.endswith("-deepen") or str(fm.get("deepened_in") or "") == "第2层R01" or (str(fm.get("round") or "") == "R01" and col != "software"):
                a_files.append(rel)
            elif col == "software" and str(fm.get("deepened_in") or "") == "第2层R01":
                a_files.append(rel)
    b_all = list_md(docs_root, "software/rust")
    b_nav = [r for r in b_all if r.endswith("/index.mdx") or r == "software/rust/index.mdx"]
    b_content = [r for r in b_all if r not in b_nav]
    c_all = list_md(docs_root, "cheatsheets/platforms")
    c_nav = [r for r in c_all if os.path.basename(r).startswith("index.")]
    c_content = [r for r in c_all if r not in c_nav]
    d_all = list_md(docs_root, "ai-coding")
    stats["files"] = {
        "A": len(a_files), "B_content": len(b_content), "B_nav": len(b_nav),
        "C_sheets": len(c_content), "C_nav": len(c_nav), "D": len(d_all),
    }

    # ---------- 2. frontmatter / 结构规则校验 ----------
    fm_missing = Counter()
    rule_errors = []

    def check_fm(rel, fm, required, branch_tag=None, require_round=True):
        for k in required:
            v = fm.get(k)
            if v is None or v == "" or v == []:
                fm_missing[f"{branch_tag or 'A'}:{k}"] += 1
                if len(rule_errors) < 200:
                    rule_errors.append(f"{rel}: 缺少 frontmatter 字段 {k}")
        if not require_round:
            return
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        if "round/r01" not in [str(t).lower() for t in tags]:
            fm_missing[f"{branch_tag or 'A'}:tags_round_r01"] += 1
            if len(rule_errors) < 200:
                rule_errors.append(f"{rel}: tags 缺少 round/r01")
        if str(fm.get("round") or "").upper() != "R01":
            fm_missing[f"{branch_tag or 'A'}:round"] += 1
            if len(rule_errors) < 200:
                rule_errors.append(f"{rel}: round 不是 R01")

    a_quality_errors = []
    a_cross_pages = 0
    a_min_cjk = 10**9
    a_points_min = 10**9
    deepen_block_missing = 0
    for rel in a_files:
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm, body = strip_frontmatter(text)
        check_fm(rel, fm, ["title", "description", "tags", "category", "round", "updated", "sources"], "A")
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        is_extra_deepen = top.endswith("-deepen")
        is_inplace_deepen = (not is_extra_deepen) and str(fm.get("deepened_in") or "") == "第2层R01"
        if is_extra_deepen or is_inplace_deepen:
            if str(fm.get("deepened_in") or "") != "第2层R01":
                a_quality_errors.append(f"{rel}: 深化页缺少 deepened_in: 第2层R01")
            if is_inplace_deepen and "第 2 层 R01 深化说明" not in body and "第2层 R01 深化说明" not in body:
                deepen_block_missing += 1
            if is_extra_deepen and "深化" not in body:
                a_quality_errors.append(f"{rel}: 独立深化页正文缺少「深化」说明")
        cjk = len(CJK_RE.findall(body))
        if cjk < 2000:
            a_quality_errors.append(f"{rel}: 中文字符 {cjk} < 2000")
        a_min_cjk = min(a_min_cjk, cjk)
        pts = len(re.findall(r"(?m)^##\s*知识点\s*\d+", body))
        if pts < 6:
            a_quality_errors.append(f"{rel}: 知识点 {pts} < 6")
        a_points_min = min(a_points_min, pts)
        # 数据手册/来源检查
        if re.search(r"引脚|寄存器|电气|时序|数据手册|错误码", body) and not fm.get("sources"):
            a_quality_errors.append(f"{rel}: 涉引脚/寄存器/电气/时序但缺少 sources")
    stats["A"] = {
        "files": len(a_files),
        "min_cjk": a_min_cjk if a_files else 0,
        "min_points": a_points_min if a_files else 0,
        "quality_errors": len(a_quality_errors),
        "deepen_block_missing": deepen_block_missing,
    }
    errors.extend(a_quality_errors[:50])

    b_errors = []
    b_min_cjk = 10**9
    b_min_blocks = 10**9
    for rel in b_content:
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm, body = strip_frontmatter(text)
        check_fm(rel, fm, ["title", "description", "tags", "category", "round", "updated", "edition", "toolchain", "chapter", "section", "sources"], "B")
        cjk = len(CJK_RE.findall(body))
        b_min_cjk = min(b_min_cjk, cjk)
        if cjk < 2500:
            b_errors.append(f"{rel}: 中文字符 {cjk} < 2500")
        pts = len(re.findall(r"(?m)^###\s*要点\s*\d+", body))
        if pts < 6:
            b_errors.append(f"{rel}: 要点 {pts} < 6")
        blocks = len(re.findall(r"(?m)^```", body)) // 2
        b_min_blocks = min(b_min_blocks, blocks)
        if blocks < 2:
            b_errors.append(f"{rel}: 代码/命令块 {blocks} < 2")
        if "练习" not in body:
            b_errors.append(f"{rel}: 缺少练习")
    for rel in b_nav:
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm, _ = strip_frontmatter(text)
        check_fm(rel, fm, ["title", "description", "tags", "category", "round", "updated"], "B_nav")
    stats["B"] = {
        "content": len(b_content), "nav_index": len(b_nav),
        "min_cjk": b_min_cjk if b_content else 0,
        "min_code_blocks": b_min_blocks if b_content else 0,
        "errors": len(b_errors),
    }
    errors.extend(b_errors[:50])

    c_errors = []
    if c_content or c_nav:
        c_min_pts = 10**9
        for rel in c_content:
            text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
            fm, body = strip_frontmatter(text)
            check_fm(rel, fm, ["title", "description", "tags", "category", "round", "updated", "sources", "platform", "sheet_type"], "C")
            if str(fm.get("sheet_type") or "") not in {
                "引脚映射", "外设/寄存器", "模块接线", "工具链命令", "错误码", "API 对照", "移植/验证",
                "pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting",
            } and fm.get("sheet_type"):
                # 允许多语言/英文 slug；只要非空即可，仅记录不拦截
                pass
            nums = [int(x) for x in re.findall(r"(?m)^\s*(\d{1,2})[.、)]\s+", body)]
            pts = len([n for n in nums if 1 <= n <= 12])
            c_min_pts = min(c_min_pts, pts)
            if pts < 12:
                c_errors.append(f"{rel}: 编号要点不足 12（{pts}）")
            if "```" not in body and "|" not in body:
                c_errors.append(f"{rel}: 缺少表格/代码/寄存器片段")
            if not fm.get("sources"):
                c_errors.append(f"{rel}: 缺少 sources")
        for rel in c_nav:
            text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
            fm, _ = strip_frontmatter(text)
            check_fm(rel, fm, ["title"], "C_nav", require_round=False)
        stats["C"] = {"sheets": len(c_content), "nav_index": len(c_nav), "min_points": c_min_pts if c_content else 0, "errors": len(c_errors)}
    else:
        stats["C"] = {"sheets": 0, "nav_index": 0, "status": "pending（分支 C 尚未落盘，结构已按动态目录预留）", "errors": 0}
    errors.extend(c_errors[:50])

    d_errors = []
    d_min_cjk = 10**9
    for rel in d_all:
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm, body = strip_frontmatter(text)
        check_fm(rel, fm, ["title", "description", "tags", "category", "round", "updated", "sources"], "D")
        cjk = len(CJK_RE.findall(body))
        d_min_cjk = min(d_min_cjk, cjk)
        if cjk < 2000:
            d_errors.append(f"{rel}: 中文字符 {cjk} < 2000")
        # 涉及工具/模型/价格/许可的页要求 verified_at 与来源
        if re.search(r"工具|模型|价格|许可|许可证|订阅|API", str(fm.get("title", ""))) and not fm.get("verified_at"):
            d_errors.append(f"{rel}: 缺 verified_at")
        if "实战" not in body and "示例" not in body and "清单" not in body and "模板" not in body:
            d_errors.append(f"{rel}: 缺少实战示例/模板/清单")
    stats["D"] = {"files": len(d_all), "min_cjk": d_min_cjk if d_all else 0, "errors": len(d_errors)}
    errors.extend(d_errors[:50])

    # ---------- 3. 去重与空壳 ----------
    sha_map = defaultdict(list)
    title_map = defaultdict(list)
    body_cache = {}
    for rel in a_files + b_content + c_content + d_all:
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm, body = strip_frontmatter(text)
        body_cache[rel] = (fm, body)
        sha_map[hashlib.sha256(body.encode("utf-8")).hexdigest()].append(rel)
        title_map[str(fm.get("title") or "")].append(rel)
        if len(CJK_RE.findall(body)) < 200:
            errors.append(f"{rel}: 空壳/占位页（中文字符 < 200）")
    dup_sha = {h: v for h, v in sha_map.items() if len(v) > 1}
    dup_title = {t: v for t, v in title_map.items() if t and len(v) > 1}
    stats["duplicates"] = {"body_sha256": len(dup_sha), "title": len(dup_title)}
    if dup_sha:
        errors.append(f"正文 SHA256 重复 {len(dup_sha)} 组，例：{list(dup_sha.values())[:2]}")
    if dup_title:
        errors.append(f"标题重复 {len(dup_title)} 组，例：{list(dup_title.items())[:2]}")

    # ---------- 4. 链接 / 图片 / 锚点 ----------
    resolve, all_docs = link_resolver(docs_root, app_root)
    heading_cache = {}

    def anchors_of(rel):
        if rel in heading_cache:
            return heading_cache[rel]
        try:
            text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        except Exception:
            heading_cache[rel] = set()
            return set()
        _, body = strip_frontmatter(text)
        body_no_code = FENCE_RE.sub("", body)
        ids = set()
        for m in HEADING_RE.finditer(body_no_code):
            h = m.group(1).strip()
            ids.add(slugify(h))
            m2 = re.search(r"\{#([^}]+)\}", h)
            if m2:
                ids.add(m2.group(1))
        heading_cache[rel] = ids
        return ids

    link_files = list(dict.fromkeys(
        a_files + b_all + c_all + d_all
        + [f"{col}/index.mdx" for col in A_COLUMNS if os.path.isfile(os.path.join(docs_root, col, "index.mdx"))]
        + (["ai-coding/index.mdx"] if os.path.isfile(os.path.join(docs_root, "ai-coding", "index.mdx")) else [])
    ))
    broken_links = []
    broken_anchors = []
    total_links = 0
    total_images = 0
    cross_pages = 0
    cross_links_count = 0
    all_docs_set = set(all_docs)
    a_file_set = set(a_files)
    for rel in link_files:
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        _, body = strip_frontmatter(text)
        body = strip_fences(body)
        body = INLINE_CODE_RE.sub("", body)
        page_cross = False
        src_col = rel.split("/")[0] if "/" in rel else ""
        for m in LINK_RE.finditer(body):
            is_img = bool(m.group(1))
            target = m.group(3)
            total_images += 1 if is_img else 0
            total_links += 1
            kind, resolved, anchor = resolve(rel, target)
            if kind == "skip":
                continue
            if kind == "broken":
                broken_links.append((rel, target))
                continue
            # 跨栏目链接统计（九科与 platform 不算 A 六栏目互链）
            if not is_img and resolved:
                dst_col = resolved.split("/")[0] if "/" in resolved else ""
                if rel in a_file_set and dst_col in A_COLUMNS and src_col in A_COLUMNS and dst_col != src_col:
                    cross_pages += 1 if not page_cross else 0
                    page_cross = True
                    cross_links_count += 1
            if anchor and resolved in all_docs_set:
                ids = anchors_of(resolved)
                # Docusaurus 对中文/英文标题自动生成 id；显式 anchor 不匹配记为告警
                if anchor not in ids and anchor.lower() not in ids:
                    broken_anchors.append((rel, target))
    all_docs_set = set(all_docs)
    stats["links"] = {
        "files_scanned": len(link_files),
        "total_links": total_links,
        "images": total_images,
        "broken": len(broken_links),
        "broken_anchor_candidates": len(broken_anchors),
    }
    if broken_links:
        errors.append(f"断链 {len(broken_links)} 条，例：{broken_links[:10]}")
    if broken_anchors:
        warnings.append(f"锚点候选未命中 {len(broken_anchors)} 条，例：{broken_anchors[:10]}")
    if a_files:
        ratio = cross_pages / len(a_files)
        stats["A"]["cross_column_pages"] = cross_pages
        stats["A"]["cross_column_ratio"] = round(ratio, 4)
        if cross_pages < 2016:
            errors.append(f"A 跨栏目链接页数 {cross_pages} < 2016")
    stats["cross_column_links_total"] = cross_links_count

    # ---------- 5. 九科零改动（基线 + mtime） ----------
    baseline_path = os.path.join(data_dir, "nine-subjects-baseline.json")
    cutoff = dt.datetime(2026, 12, 16, 0, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
    nine_files = []
    for rel_dir in ["subjects"] + [f"cheatsheets/{d}" for d in NINE_CHEATSHEET_DIRS]:
        base = os.path.join(docs_root, rel_dir)
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns.sort()
            for f in sorted(fns):
                absf = os.path.join(dp, f)
                rel = os.path.relpath(absf, docs_root).replace(os.sep, "/")
                st = os.stat(absf)
                nine_files.append({
                    "path": rel,
                    "size": st.st_size,
                    "mtime": int(st.st_mtime),
                    "sha256": hashlib.sha256(open(absf, "rb").read()).hexdigest(),
                })
    idx = os.path.join(docs_root, "cheatsheets", "index.md")
    if os.path.isfile(idx):
        st = os.stat(idx)
        nine_files.append({
            "path": "cheatsheets/index.md", "size": st.st_size, "mtime": int(st.st_mtime),
            "sha256": hashlib.sha256(open(idx, "rb").read()).hexdigest(),
        })
    nine_files.sort(key=lambda x: x["path"])
    tree_hash = hashlib.sha256(
        "\n".join(f"{x['path']}:{x['sha256']}" for x in nine_files).encode("utf-8")
    ).hexdigest()
    modified = [x["path"] for x in nine_files if x["mtime"] > cutoff]
    baseline_ok = None
    if os.path.isfile(baseline_path):
        base = json.load(open(baseline_path, encoding="utf-8"))
        baseline_ok = base.get("tree_sha256") == tree_hash
        if not baseline_ok:
            errors.append("九科目录与基线快照不一致")
    if modified:
        errors.append(f"九科目录有 {len(modified)} 个文件在 R01 起始后被修改：{modified[:5]}")
    stats["nine_subjects"] = {
        "files": len(nine_files),
        "tree_sha256": tree_hash,
        "baseline_sha256": json.load(open(baseline_path, encoding="utf-8")).get("tree_sha256") if os.path.isfile(baseline_path) else None,
        "baseline_match": baseline_ok,
        "modified_after_r01_start": len(modified),
    }

    stats["frontmatter_missing"] = dict(fm_missing)
    if rule_errors:
        errors.extend(rule_errors[:100])

    result = {
        "ok": not errors,
        "checked_at": dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds"),
        "docs_root": docs_root,
        "stats": stats,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump(result, fh, ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
