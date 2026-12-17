#!/usr/bin/env python3
"""E22–E31 R07 内容 / frontmatter / 链接 / 深化互链 / 跨栏目 / 九科零改动 / 生成器域隔离校验。

独立扫描真实落盘文件（不依赖各分支自检脚本），覆盖：
  A 软硬件 wiki 6,720 篇（新写 4,690 + 独立深化 1,330 + 原位深化 700，51 子批次）
  B Rust 教程 820 节（C11/C12 各 40 + C13–C24 各 25 + 专题 440）
  C 多平台速查表 3,330 张（9 平台组 / 61 细分 / 7 表型）
  D AI 辅助开发 820 页（新写 410 + 独立深化 360 + 原位补强 50；D06 220 页）
输出 JSON，任何必需项失败即非零退出。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import unquote

try:
    import yaml
except Exception:
    yaml = None

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
LINK_RE = re.compile(r"(!?)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")

A_COLUMNS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
A_PLAN = {"hardware": 2140, "software": 1930, "course": 915, "chips": 510, "reference": 610, "quickstart": 615}
A_INPLACE_PLAN = {"hardware": 220, "software": 200, "course": 100, "chips": 50, "reference": 60, "quickstart": 70}
A_EXTRA_PLAN = {"hardware": 430, "software": 385, "course": 185, "chips": 112, "reference": 124, "quickstart": 94}
A_NEW_PLAN = {c: A_PLAN[c] - A_INPLACE_PLAN[c] - A_EXTRA_PLAN[c] for c in A_COLUMNS}
PLATFORM_PLAN = {"esp32": 450, "stm32": 700, "rp2040-rp2350": 250, "nrf": 250, "avr": 300,
                 "mcs51": 250, "msp430": 250, "linux-sbc": 500, "cross-platform": 380}
AI_PLAN_R07 = {"D01": 50, "D02": 50, "D03": 50, "D04": 50, "D05": 50, "D06": 80, "D07": 220,
               "D08": 50, "D09": 25, "D10": 15, "D11": 15, "D12": 15, "D13": 15, "D14": 25,
               "D15": 25, "D16": 15, "D17": 15, "D18": 25, "D19": 15, "D20": 15}
SHEET_TYPES = ["引脚映射", "外设/寄存器", "模块接线", "工具链命令", "错误码", "API 对照", "移植/验证"]
ROUNDS = ["R01", "R02", "R03", "R04", "R05", "R07"]
NINE_DIRS = ["subjects"] + [f"cheatsheets/{d}" for d in ["chinese", "math", "english", "physics", "chemistry", "biology", "history", "geography", "politics", "topics"]]


def read_text(path):
    return open(path, encoding="utf-8", errors="replace").read()


def parse_fm(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text, ""
    raw = m.group(1)
    fm = {}
    if yaml is not None:
        try:
            fm = yaml.safe_load(raw) or {}
            if not isinstance(fm, dict):
                fm = {"_yaml_type_error": str(type(fm))}
        except Exception as e:
            fm = {"_yaml_error": str(e)}
    body = text[m.end():]
    return fm, body, raw


def sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def cjk_len(s):
    return len(CJK_RE.findall(s))


def walk_docs(docs, rel, skip_underscore=True):
    base = os.path.join(docs, rel)
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and not (skip_underscore and d.startswith("_")))
        for f in sorted(fns):
            if f.startswith(".") or (skip_underscore and f.startswith("_")) or not EXT_RE.search(f):
                continue
            out.append(os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/"))
    return sorted(out)


def strip_code(text):
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))


class LinkChecker:
    def __init__(self, docs, app):
        self.docs = docs
        self.app = app
        self.cache = {}
        self.checked = 0
        self.broken = []

    def resolve(self, src_rel, target):
        if not target:
            return None
        t = target.split("#", 1)[0].strip()
        if not t:
            return None
        if re.match(r"^(https?:|mailto:|tel:|data:|javascript:)", t, re.I):
            return None
        t = unquote(t)
        if t.startswith("/docs/"):
            cand = t[len("/docs/"):].lstrip("/")
            path = os.path.normpath(os.path.join(self.docs, cand))
        elif t.startswith("/"):
            # static asset or site route
            if t.startswith("/img/"):
                path = os.path.normpath(os.path.join(self.app, "static", t.lstrip("/")))
                return path if os.path.exists(path) else False
            return None
        else:
            base_dir = os.path.dirname(os.path.join(self.docs, src_rel))
            path = os.path.normpath(os.path.join(base_dir, t))
        if not path.startswith(self.docs):
            return False
        if os.path.isfile(path):
            return path
        for ext in (".md", ".mdx"):
            if os.path.isfile(path + ext):
                return path + ext
        for idx in ("index.md", "index.mdx"):
            p = os.path.join(path, idx)
            if os.path.isfile(p):
                return p
        return False

    def check(self, rel, body, branch):
        text = strip_code(body)
        links = LINK_RE.findall(text)
        ok = 0
        for bang, target in links:
            if target.startswith(("http://", "https://", "#", "mailto:", "tel:", "data:")):
                continue
            res = self.resolve(rel, target)
            if res is None:
                continue
            self.checked += 1
            if res is False:
                self.broken.append({"branch": branch, "file": rel, "target": target[:200]})
            else:
                ok += 1
        return ok

    def targets_in_other_column(self, rel, body):
        col = rel.split("/")[0]
        text = strip_code(body)
        out = set()
        for bang, target in LINK_RE.findall(text):
            res = self.resolve(rel, target)
            if not res or res is False:
                continue
            r = os.path.relpath(res, self.docs).replace(os.sep, "/")
            top = r.split("/")[0]
            if r.startswith("cheatsheets/platforms/"):
                out.add("cheatsheets/platforms")
            elif top in A_COLUMNS and top != col:
                out.add(top)
            elif top == "software" and col != "software":
                out.add("software")
        return out


def is_r07_inplace(fm, raw, head):
    fr = str(fm.get("round") or "").upper()
    di = str(fm.get("deepened_in") or "")
    return fr == "R07" or "第2层R07" in di or "R07" in di or "round/r07" in head or "deepened_in_r07" in head


def collect_a(docs):
    items = []
    for col in A_COLUMNS:
        for rel in walk_docs(docs, col, skip_underscore=False):
            if rel.startswith(("software/rust/", "software/rust-embedded/")):
                continue
            parts = rel.split("/")
            top = parts[1] if len(parts) > 2 else ""
            p = os.path.join(docs, rel)
            in_dir = top.startswith("r07-")
            if not in_dir:
                with open(p, encoding="utf-8", errors="replace") as fh:
                    head = fh.read(4000)
                if "R07" not in head and "r07" not in head.lower():
                    continue
            text = read_text(p)
            head = text[:8000]
            fm, body, raw = parse_fm(text)
            if not in_dir and not is_r07_inplace(fm, raw, head):
                continue
            m = re.match(r"r07-(hw|sw|cr|ch|rf|qs)-?(\d+)", top)
            batch = f"{m.group(1).upper()}-{int(m.group(2)):02d}" if m else None
            if in_dir and top.endswith("-deepen"):
                mode = "extra_deepen"
            elif in_dir:
                mode = "new"
            else:
                mode = "inplace"
            if not batch:
                db = str(fm.get("deepened_batch") or "").upper()
                if re.match(r"^(HW|SW|CR|CH|RF|QS)-\d{2}$", db):
                    batch = db
                else:
                    for t in fm.get("tags") or []:
                        mt = re.search(r"(hw|sw|cr|ch|rf|qs)-?(\d+)", str(t).lower())
                        if mt:
                            batch = f"{mt.group(1).upper()}-{int(mt.group(2)):02d}"
                            break
            items.append({"rel": rel, "col": col, "top": top, "in_dir": in_dir, "mode": mode, "batch": batch,
                          "fm": fm, "body": body, "raw": raw, "text": text})
    return items


def check_a(docs, items, lc, errors, warnings, report):
    col_stats = {c: Counter() for c in A_COLUMNS}
    batches = Counter()
    values_sources = Counter()
    bench_pages = []
    cjk_min = 10**9
    cjk_total = 0
    cross_ok = 0
    cross_missing = []
    point_errors = []
    fm_errors = []
    deepen_links = {"extra": 0, "extra_back": 0, "extra_missing": [], "inplace": 0, "inplace_noheading": [], "inplace_missing_batch": []}
    titles, shas = defaultdict(list), defaultdict(list)
    tgts = {}
    for it in items:
        rel, col, mode, fm, body = it["rel"], it["col"], it["mode"], it["fm"], it["body"]
        col_stats[col][mode] += 1
        batches[it["batch"] or "UNKNOWN"] += 1
        if "_yaml_error" in fm or "_yaml_type_error" in fm:
            fm_errors.append((rel, "yaml"))
        # frontmatter required
        for k in ("title", "description", "tags", "category", "round", "updated", "sources"):
            if k not in fm or fm.get(k) in (None, "", []):
                fm_errors.append((rel, f"missing:{k}"))
        if mode != "inplace":
            if str(fm.get("round") or "").upper() != "R07":
                fm_errors.append((rel, f"round={fm.get('round')}"))
        if not fm.get("sources"):
            fm_errors.append((rel, "missing:sources"))
        vs = str(fm.get("values_source") or "").strip()
        if vs:
            values_sources[vs] += 1
        elif mode != "inplace":
            fm_errors.append((rel, "missing:values_source"))
        if fm.get("bench_review") or str(fm.get("values_source") or "").lower() == "bench":
            bench_pages.append(rel)
        if mode == "inplace":
            sec_start = body.find("## 第 2 层 R07 深化说明")
            if sec_start < 0:
                deepen_links["inplace_noheading"].append(rel)
                seg = body
            else:
                seg = body[sec_start:]
            deepen_links["inplace"] += 1
            if not it["batch"]:
                deepen_links["inplace_missing_batch"].append(rel)
            c = cjk_len(seg)
        else:
            seg = body
            c = cjk_len(body)
        cjk_min = min(cjk_min, c)
        cjk_total += c
        if c < 2000:
            warnings.append(f"A 字数不足 {rel}: {c}")
        pts = len(re.findall(r"(?m)^##\s*知识点\s*\d+", seg))
        if pts < 6:
            point_errors.append((rel, pts))
        if not FENCE_RE.search(body):
            warnings.append(f"A 缺代码块 {rel}")
        titles[fm.get("title")].append(rel)
        shas[sha256(body)].append(rel)
        lc.check(rel, body, "A")
        other = lc.targets_in_other_column(rel, body)
        tgts[rel] = sorted(other)
        if other:
            cross_ok += 1
        else:
            cross_missing.append(rel)
        if mode == "extra_deepen":
            deepen_links["extra"] += 1
            df = str(fm.get("deepened_from") or "").strip()
            base_abs = os.path.join(docs, df)
            if not df or not os.path.isfile(base_abs):
                deepen_links["extra_missing"].append({"file": rel, "deepened_from": df})
            else:
                btext = read_text(base_abs)
                did = rel[:-len(os.path.splitext(rel)[1])]
                if f"/docs/{did}" in btext or did in btext or os.path.basename(rel) in btext:
                    deepen_links["extra_back"] += 1
                else:
                    deepen_links["extra_missing"].append({"file": rel, "base": df, "reason": "no_backlink"})
                # 域隔离：深化页与原页必须同栏目、同子批次
                braw = btext[:6000]
                bm = re.search(r"(?m)^deepened_batch:\s*['\"]?([A-Z]{2}-\d{2})", braw)
                btop = df.split("/")[1] if len(df.split("/")) > 2 else ""
                if bm and it["batch"] and bm.group(1) != it["batch"]:
                    warnings.append(f"A 独立深化子批次不一致 {rel} batch={it['batch']} base={bm.group(1)}")
                if btop:

                    mb = re.match(r"r0[1-7]-(hw|sw|cr|ch|rf|qs)-?(\d+)", btop)
                    if mb:
                        bb = f"{mb.group(1).upper()}-{int(mb.group(2)):02d}"
                        if it["batch"] and bb != it["batch"]:
                            warnings.append(f"A 独立深化跨子批次原页 {rel} batch={it['batch']} base_dir={bb}")
    total = len(items)
    mode_tot = Counter(it["mode"] for it in items)
    for c in A_COLUMNS:
        got = sum(col_stats[c].values())
        if got != A_PLAN[c]:
            errors.append(f"A {c} 篇数 {got} != {A_PLAN[c]}")
        for m, exp in (("new", A_NEW_PLAN[c]), ("extra_deepen", A_EXTRA_PLAN[c]), ("inplace", A_INPLACE_PLAN[c])):
            if col_stats[c][m] != exp:
                errors.append(f"A {c} {m}={col_stats[c][m]} != {exp}")
    if total != 6720:
        errors.append(f"A 总数 {total} != 6720")
    if mode_tot["new"] != 4690 or mode_tot["extra_deepen"] != 1330 or mode_tot["inplace"] != 700:
        errors.append(f"A 模式计数异常: {dict(mode_tot)}")
    if len(batches) != 51:
        errors.append(f"A 子批次种类 {len(batches)} != 51")
    if fm_errors:
        errors.append(f"A frontmatter 错误 {len(fm_errors)}: {fm_errors[:8]}")
    if point_errors:
        errors.append(f"A 知识点 <6 的页面 {len(point_errors)}: {point_errors[:8]}")
    if deepen_links["extra_missing"]:
        errors.append(f"A 独立深化双向互链异常 {len(deepen_links['extra_missing'])}: {deepen_links['extra_missing'][:5]}")
    if deepen_links["inplace_noheading"]:
        errors.append(f"A 原位深化缺少 R07 深化说明 {len(deepen_links['inplace_noheading'])}: {deepen_links['inplace_noheading'][:5]}")
    if deepen_links["inplace_missing_batch"]:
        warnings.append(f"A 原位深化未标 deepened_batch {len(deepen_links['inplace_missing_batch'])}")
    ratio = cross_ok / max(1, total)
    if ratio < 0.30:
        errors.append(f"A 跨栏目链接比例 {ratio:.3f} < 0.30")
    dup_titles = {t: v[:3] for t, v in titles.items() if len(v) > 1}
    dup_shas = {h: v[:3] for h, v in shas.items() if len(v) > 1}
    if dup_titles:
        errors.append(f"A 标题重复 {len(dup_titles)}: {list(dup_titles.items())[:3]}")
    if dup_shas:
        errors.append(f"A 正文 SHA 重复 {len(dup_shas)}")
    if len(bench_pages) < 200:
        errors.append(f"A 台架复核页 {len(bench_pages)} < 200")
    report["A"] = {
        "total": total, "modes": dict(mode_tot), "columns": {c: dict(col_stats[c]) for c in A_COLUMNS},
        "subbatches": len(batches), "subbatch_counts": dict(sorted(batches.items())),
        "cjk_min": cjk_min, "cjk_total": cjk_total, "cjk_avg": round(cjk_total / max(1, total), 1),
        "values_source": dict(values_sources), "bench_pages": len(bench_pages),
        "cross_column_pages": cross_ok, "cross_column_ratio": round(ratio, 4), "cross_missing_sample": cross_missing[:10],
        "deepen": {"extra": deepen_links["extra"], "extra_backlinked": deepen_links["extra_back"],
                   "extra_issues": deepen_links["extra_missing"][:10], "inplace": deepen_links["inplace"],
                   "inplace_noheading": len(deepen_links["inplace_noheading"])},
    }


def check_b(docs, lc, errors, warnings, report):
    root = os.path.join(docs, "software", "rust")
    items = []
    for rel in walk_docs(docs, "software/rust", skip_underscore=False):
        base = os.path.basename(rel)
        if base.startswith("r07-") and not base.startswith("index."):
            items.append(rel)
    chapter_counts = Counter()
    topic_counts = Counter()
    fm_errors, point_errors, cjk_short, no_code, no_ex = [], [], [], [], []
    cjk_min = 10**9
    cjk_total = 0
    ch_cjk = Counter()
    ch_points = Counter()
    ch_ex = Counter()
    ch_projects = Counter()
    ch_debug = Counter()
    titles, shas = defaultdict(list), defaultdict(list)
    for rel in items:
        parts = rel.split("/")
        sub = parts[2:]
        top = sub[0]
        text = read_text(os.path.join(docs, rel))
        fm, body, raw = parse_fm(text)
        for k in ("title", "description", "tags", "category", "round", "updated", "edition", "toolchain", "chapter", "section", "sources", "verified_at"):
            if k not in fm or fm.get(k) in (None, "", []):
                fm_errors.append((rel, f"missing:{k}"))
        if str(fm.get("round") or "").upper() != "R07":
            fm_errors.append((rel, f"round={fm.get('round')}"))
        c = cjk_len(body)
        cjk_min = min(cjk_min, c)
        cjk_total += c
        if c < 2500:
            cjk_short.append((rel, c))
        pts = len(re.findall(r"(?m)^###\s*要点\s*\d+", body))
        if pts < 6:
            point_errors.append((rel, pts))
        if len(re.findall(r"(?m)^```", body)) // 2 < 2:
            no_code.append(rel)
        if len(re.findall(r"(?m)^###\s*练习\s*\d+", body)) < 1:
            no_ex.append(rel)
        if top.startswith("c") and re.match(r"c\d{2}-", top):
            ch = fm.get("chapter") or top[:3].upper()
            ch_cjk[ch] += c
            ch_points[ch] += pts
            ch_ex[ch] += len(re.findall(r"(?m)^###\s*练习\s*\d+", body))
            if re.search(r"项目|project|综合实战|章末", fm.get("title", "") + body[:3000], re.I):
                ch_projects[ch] += 1
            if re.search(r"调试|错误|故障|panic|deadlock|race|竞态|数据竞争", fm.get("title", "") + body[:3000], re.I):
                ch_debug[ch] += 1
            chapter_counts[ch] += 1
        if top.startswith("r07-"):
            topic_counts[top] += 1
        titles[fm.get("title")].append(rel)
        shas[sha256(body)].append(rel)
        lc.check(rel, body, "B")
    if len(items) != 820:
        errors.append(f"B 内容页 {len(items)} != 820")
    exp_ch = {"C13": 40, "C14": 40}
    for i in range(15, 25):
        exp_ch[f"C{i:02d}"] = 25
    exp_topic = {"r07-labs": 140, "r07-errors": 110, "r07-api": 90, "r07-exercises": 80, "r07-toolchain": 70}
    for ch, exp in exp_ch.items():
        if chapter_counts[ch] != exp:
            errors.append(f"B {ch} 节数 {chapter_counts[ch]} != {exp}")
    for top, exp in exp_topic.items():
        if topic_counts[top] != exp:
            errors.append(f"B 专题 {top} 节数 {topic_counts[top]} != {exp}")
    if fm_errors:
        errors.append(f"B frontmatter 错误 {len(fm_errors)}: {fm_errors[:8]}")
    if point_errors:
        errors.append(f"B 要点 <6 的页面 {len(point_errors)}: {point_errors[:8]}")
    if cjk_short:
        errors.append(f"B 字数 <2500 的页面 {len(cjk_short)}: {cjk_short[:8]}")
    if no_code:
        errors.append(f"B 代码块 <2 的页面 {len(no_code)}: {no_code[:8]}")
    if no_ex:
        errors.append(f"B 缺练习的页面 {len(no_ex)}: {no_ex[:8]}")
    for ch in ("C13", "C14"):
        if ch_cjk[ch] < 75000:
            errors.append(f"B {ch} 整章字数 {ch_cjk[ch]} < 75000")
        if ch_points[ch] < exp_ch[ch] * 6:
            errors.append(f"B {ch} 要点合计 {ch_points[ch]} < {exp_ch[ch] * 6}")
        if ch_ex[ch] < 60:
            errors.append(f"B {ch} 练习组数 {ch_ex[ch]} < 60")
        if ch_projects.get(ch, 0) < 1:
            errors.append(f"B {ch} 缺章末项目页")
        if ch_debug.get(ch, 0) < 3:
            errors.append(f"B {ch} 调试/错误案例相关页 {ch_debug.get(ch, 0)} < 3")
    dup_titles = {t: v[:3] for t, v in titles.items() if len(v) > 1}
    dup_shas = {h: v[:3] for h, v in shas.items() if len(v) > 1}
    if dup_titles:
        errors.append(f"B 标题重复 {len(dup_titles)}: {list(dup_titles.items())[:3]}")
    if dup_shas:
        errors.append(f"B 正文 SHA 重复 {len(dup_shas)}")
    # 累计入口与章节文件数一致
    cum_content = 0
    for dp, dns, fns in os.walk(root):
        for f in fns:
            if EXT_RE.search(f) and not f.startswith("index.") and f != "index.mdx":
                if os.path.relpath(os.path.join(dp, f), root).split(os.sep)[0].startswith(("c0", "c1", "c2", "r0")):
                    cum_content += 1
    if cum_content != 5740:
        errors.append(f"B Rust 累计内容页 {cum_content} != 5740（R01–R06 4920 + R07 820）")
    idx_text = read_text(os.path.join(root, "index.mdx")) if os.path.isfile(os.path.join(root, "index.mdx")) else ""
    if not re.search(r"5,740|5740", idx_text):
        errors.append("B rust/index.mdx 未出现累计 5,740 节")
    report["B"] = {
        "total": len(items), "chapters": dict(sorted(chapter_counts.items())), "topics": dict(sorted(topic_counts.items())),
        "r07_chapter_cjk": {k: ch_cjk[k] for k in ("C13", "C14")},
        "cjk_min": cjk_min, "cjk_total": cjk_total, "cjk_avg": round(cjk_total / max(1, len(items)), 1),
        "cumulative_rust_content": cum_content, "root_index_has_5740": bool(re.search(r"5,740|5740", idx_text)),
        "c13_c14_projects": {k: ch_projects.get(k, 0) for k in ("C13", "C14")},
        "c13_c14_debug_pages": {k: ch_debug.get(k, 0) for k in ("C13", "C14")},
        "c13_c14_exercises": {k: ch_ex.get(k, 0) for k in ("C13", "C14")},
    }


def check_c(docs, lc, errors, warnings, report):
    root = os.path.join(docs, "cheatsheets", "platforms")
    items = []
    for rel in walk_docs(docs, "cheatsheets/platforms", skip_underscore=False):
        base = os.path.basename(rel)
        if base.startswith("r07-") and base.endswith((".md", ".mdx")):
            items.append(rel)
    platform_counts = Counter()
    sheet_type_counts = Counter()
    fm_errors, point_errors, table_missing, code_missing, err_missing, sources_missing = [], [], [], [], [], []
    cross_issues, migration_issues, single_char = [], [], []
    titles, shas = defaultdict(list), defaultdict(list)
    cjk_total = 0
    cjk_min = 10**9
    for rel in items:
        parts = rel.split("/")
        platform = parts[2] if len(parts) > 3 else "root"
        platform_counts[platform] += 1
        text = read_text(os.path.join(docs, rel))
        fm, body, raw = parse_fm(text)
        for k in ("title", "description", "tags", "category", "platform", "sheet_type", "round", "updated", "verified_at", "sources", "applies_to"):
            if k not in fm or fm.get(k) in (None, "", []):
                fm_errors.append((rel, f"missing:{k}"))
        if str(fm.get("platform") or "") != platform:
            fm_errors.append((rel, f"platform path={platform} fm={fm.get('platform')}"))
        if str(fm.get("round") or "").upper() != "R07":
            fm_errors.append((rel, f"round={fm.get('round')}"))
        if str(fm.get("verified_at")) != "2026-12-17":
            fm_errors.append((rel, f"verified_at={fm.get('verified_at')}"))
        st = str(fm.get("sheet_type") or "")
        sheet_type_counts[st] += 1
        if st not in SHEET_TYPES:
            fm_errors.append((rel, f"sheet_type={st}"))
        sec = re.search(r"(?ms)^##\s*12\s*个?核心要点[^\n]*\n(.*?)(?=^##\s|\Z)", body)
        seg = sec.group(1) if sec else body
        nums = [int(x) for x in re.findall(r"(?m)^\s*(\d+)[.、)]\s+", seg)]
        if nums[:12] != list(range(1, 13)):
            point_errors.append((rel, nums[:14]))
        if not re.search(r"(?m)^\|.+\|\s*$", body):
            table_missing.append(rel)
        if len(re.findall(r"(?m)^```", body)) // 2 < 1:
            code_missing.append(rel)
        if not re.search(r"易错点|易错|边界条件", body):
            err_missing.append(rel)
        src = fm.get("sources") or []
        if isinstance(src, str):
            src = [src]
        if len(src) < 1:
            sources_missing.append(rel)
        if platform == "cross-platform":
            if "↔" not in body and "→" not in body and "vs" not in body.lower():
                cross_issues.append(rel)
            if not re.search(r"迁[到移]|迁移|移植", body):
                cross_issues.append(rel)
            cats = 0
            if re.search(r"页大小|扇区|偏移|地址|擦除块|页写", body):
                cats += 1
            if re.search(r"文件系统|LittleFS|FATFS|SPIFFS|UBIFS|ext4", body, re.I):
                cats += 1
            if re.search(r"\bOTA\b|DFU|IAP|MCUboot|回滚|A/B|双分区", body, re.I):
                cats += 1
            if re.search(r"命令|错误码|errno|返回值|IDF|SDK|工具链", body):
                cats += 1
            if cats < 2:
                cross_issues.append(rel + ":diff_categories<2")
        if st == "移植/验证":
            if not re.search(r"迁[到移]|迁移|5\s*步|五步", body):
                migration_issues.append(rel)
        # 单字截断单元格（表格分隔行之外的单字符单元格）
        for line in body.splitlines():
            if line.startswith("|") and not re.match(r"^\|\s*:?-{2,}", line):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if any(len(c) == 1 for c in cells):
                    single_char.append((rel, line[:120]))
                    break
        titles[fm.get("title")].append(rel)
        shas[sha256(body)].append(rel)
        c = cjk_len(body)
        cjk_total += c
        cjk_min = min(cjk_min, c)
        lc.check(rel, body, "C")
    if len(items) != 3330:
        errors.append(f"C 速查表总数 {len(items)} != 3330")
    for p, exp in PLATFORM_PLAN.items():
        if platform_counts[p] != exp:
            errors.append(f"C 平台 {p} 张数 {platform_counts[p]} != {exp}")
    for st in SHEET_TYPES:
        if sheet_type_counts[st] <= 0:
            errors.append(f"C 表型缺失 {st}")
    if fm_errors:
        errors.append(f"C frontmatter 错误 {len(fm_errors)}: {fm_errors[:8]}")
    if point_errors:
        errors.append(f"C 12 要点不连续 {len(point_errors)}: {point_errors[:6]}")
    if table_missing or code_missing or err_missing or sources_missing:
        errors.append(f"C 缺表 {len(table_missing)} / 缺代码 {len(code_missing)} / 缺易错 {len(err_missing)} / 缺来源 {len(sources_missing)}")
    if cross_issues:
        errors.append(f"C 跨平台对照问题 {len(cross_issues)}: {cross_issues[:5]}")
    if migration_issues:
        errors.append(f"C 移植/验证表迁移步骤缺失 {len(migration_issues)}: {migration_issues[:5]}")
    if single_char:
        errors.append(f"C 表格单字截断单元格 {len(single_char)}: {single_char[:5]}")
    dup_titles = {t: v[:3] for t, v in titles.items() if len(v) > 1}
    dup_shas = {h: v[:3] for h, v in shas.items() if len(v) > 1}
    if dup_titles:
        errors.append(f"C 标题重复 {len(dup_titles)}: {list(dup_titles.items())[:3]}")
    if dup_shas:
        errors.append(f"C 正文 SHA 重复 {len(dup_shas)}")
    mf_path = os.path.join(root, "r07-manifest.json")
    mf_ok = False
    if not os.path.isfile(mf_path):
        errors.append("C 缺少 r07-manifest.json")
    else:
        try:
            mf = json.load(open(mf_path, encoding="utf-8"))
            mf_ok = mf.get("total_sheets") == 3330 and mf.get("total_points") == 39960 and str(mf.get("round")) == "R07" and mf.get("navigation_index_pages") == 10
            if not mf_ok:
                errors.append(f"C manifest 计数异常: total_sheets={mf.get('total_sheets')} total_points={mf.get('total_points')} round={mf.get('round')}")
        except Exception as e:
            errors.append(f"C manifest 解析失败: {e}")
    report["C"] = {
        "total": len(items), "platforms": dict(platform_counts), "sheet_types": dict(sheet_type_counts),
        "cjk_min": cjk_min, "cjk_total": cjk_total, "cjk_avg": round(cjk_total / max(1, len(items)), 1),
        "manifest_ok": mf_ok,
        "errors_summary": {"fm": len(fm_errors), "points": len(point_errors), "tables_missing": len(table_missing),
                            "code_missing": len(code_missing), "err_missing": len(err_missing),
                            "cross_issues": len(cross_issues), "migration_issues": len(migration_issues),
                            "single_char_cells": len(single_char)},
    }


def check_d(docs, lc, errors, warnings, report):
    root = os.path.join(docs, "ai-coding")
    if not os.path.isdir(root):
        errors.append("D 缺失 ai-coding 目录")
        return
    items = []
    for rel in walk_docs(docs, "ai-coding", skip_underscore=False):
        base = os.path.basename(rel)
        p = os.path.join(docs, rel)
        is_new = base.startswith("r07-") and not base.startswith("r07-deepen-")
        is_extra = base.startswith("r07-deepen-")
        if not is_new and not is_extra:
            with open(p, encoding="utf-8", errors="replace") as fh:
                head = fh.read(4000)
            if "R07" not in head and "deepened_in_r07" not in head and "round/r07" not in head:
                continue
            text = read_text(p)
            fm, body, raw = parse_fm(text)
            fr = str(fm.get("round") or "").upper()
            di = str(fm.get("deepened_in") or "")
            if not (fr == "R07" or "第2层R07" in di or "deepened_in_r07" in head or "round/r07" in head):
                continue
            mode = "inplace"
        else:
            text = read_text(p)
            fm, body, raw = parse_fm(text)
            mode = "extra_deepen" if is_extra else "new"
        m = re.search(r"/(d\d{2})-", "/" + rel)
        if m:
            module = f"D{int(m.group(1)[1:]):02d}"
        else:
            stem = base.split(".")[0]
            module = {"index": "D01", "prompting": "D02", "workflow": "D04", "pitfalls": "D20"}.get(stem, "D00")
        items.append({"rel": rel, "mode": mode, "module": module, "fm": fm, "body": body, "text": text})
    if len(items) != 820:
        errors.append(f"D 单元数 {len(items)} != 820")
    modes = Counter(it["mode"] for it in items)
    if modes["new"] != 410 or modes["extra_deepen"] != 360 or modes["inplace"] != 50:
        errors.append(f"D 模式计数 {dict(modes)} != new410/extra360/inplace50")
    mod_counts = Counter()
    mod_new = Counter()
    mod_deep = Counter()
    fm_errors, point_errors, cjk_short, code_missing = [], [], [], []
    d06_issues, d07_issues, d17_issues, volatile_issues = [], [], [], []
    deepen_issues = []
    titles, shas = defaultdict(list), defaultdict(list)
    cjk_min = 10**9
    cjk_total = 0
    for it in items:
        rel, mode, mod, fm, body, text = it["rel"], it["mode"], it["module"], it["fm"], it["body"], it["text"]
        mod_counts[mod] += 1
        if mode == "new":
            mod_new[mod] += 1
        else:
            mod_deep[mod] += 1
        for k in ("title", "description", "tags", "category", "round", "updated", "sources", "verified_at"):
            if k not in fm or fm.get(k) in (None, "", []):
                fm_errors.append((rel, f"missing:{k}"))
        if mode == "inplace":
            if not ("第2层R07" in text[:6000] or "deepened_in_r07" in text[:6000] or "round/r07" in text[:6000] or str(fm.get("round") or "").upper() == "R07"):
                fm_errors.append((rel, "missing R07 deepening markers"))
        elif str(fm.get("round") or "").upper() != "R07":
            fm_errors.append((rel, f"round={fm.get('round')}"))
        if str(fm.get("verified_at")) != "2026-12-17":
            fm_errors.append((rel, f"verified_at={fm.get('verified_at')}"))
        if mode == "inplace":
            m2 = re.search(r"(?m)^##\s*第\s*2\s*层\s*R07", body)
            seg = body[m2.start():] if m2 else body
            if not m2:
                warnings.append(f"D 原位页未见 R07 深化标题: {rel}")
        else:
            seg = body
        c = cjk_len(seg)
        cjk_min = min(cjk_min, c)
        cjk_total += c
        mpts = re.search(r"(?ms)^##\s*(?:核心要点|操作要点|关键结论与口径|R07[^\n]*要点)[^\n]*\n(.*?)(?=^##\s|\Z)", seg)
        segp = mpts.group(1) if mpts else seg
        num = [int(x) for x in re.findall(r"(?m)^\s*(\d+)[.、)]\s+", segp)]
        best, cur = 0, 0
        for n in num:
            if n == 1:
                cur = 1
            elif n == cur + 1:
                cur += 1
            else:
                cur = 0
            best = max(best, cur)
        if mode == "inplace":
            if c < 2000 and best < 6:
                cjk_short.append((rel, c))
        elif c < 2000:
            cjk_short.append((rel, c))
        if best < 6:
            point_errors.append((rel, best))
        if len(re.findall(r"(?m)^```", body)) // 2 < 1:
            code_missing.append(rel)
        if mod == "D06":
            if not re.search(r"pytest|cargo test|unittest|jest|vitest|GoogleTest|gtest|Catch2|Unity|ctest|proptest|Hypothesis|mutation|llvm-cov|tarpaulin|gcov|lcov|HIL|断言|assert", body, re.I):
                d06_issues.append((rel, "no-test-tool"))
            if not re.search(r"```", body):
                d06_issues.append((rel, "no-code"))
        if mod == "D17":
            for k in ("case_env", "measured_at", "measurement_kind"):
                if k not in fm or fm.get(k) in (None, ""):
                    d17_issues.append((rel, f"missing:{k}"))
            if str(fm.get("measurement_kind") or "") not in ("host-model", "board", "datasheet", "host_model", "bench"):
                d17_issues.append((rel, f"measurement_kind={fm.get('measurement_kind')}"))
        if mod == "D07":
            if not re.search(r"diff", body, re.I):
                d07_issues.append((rel, "no-diff"))
            if not re.search(r"严重度|严重级别|严重性|P0|P1|阻断|高危|高风险", body):
                d07_issues.append((rel, "no-severity"))
            if not re.search(r"误报", body):
                d07_issues.append((rel, "no-false-positive"))
            if not re.search(r"清单|checklist|检查表|核对", body, re.I):
                d07_issues.append((rel, "no-checklist"))
        # 易变信息页（工具/模型/价格/许可/官方链接）须含官方页面 URL 与使用前复查提醒
        if re.search(r"价格|定价|计费|许可|许可证|订阅|模型版本|上下文窗口|工具版本|官方页面|pricing|license", body, re.I) and mod in ("D01", "D04", "D06", "D07", "D11", "D12", "D13", "D20"):
            has_url = bool(re.search(r"https?://", body))
            has_remind = bool(re.search(r"使用前复查|使用前核对|复查官方|以官方页面为准|核验日期", body))
            if not (has_url and has_remind):
                volatile_issues.append((rel, f"url={has_url} remind={has_remind}"))
        if mode == "extra_deepen":
            bp = str(fm.get("base_page") or "").strip()
            if bp:
                cand = os.path.join(root, bp)
                if not os.path.isfile(cand):
                    # 尝试相对当前目录
                    cand2 = os.path.join(os.path.dirname(os.path.join(docs, rel)), bp)
                    if not os.path.isfile(cand2):
                        deepen_issues.append({"file": rel, "base_page": bp, "reason": "base_missing"})
            else:
                deepen_issues.append({"file": rel, "reason": "no_base_page"})
        titles[fm.get("title")].append(rel)
        shas[sha256(body)].append(rel)
        lc.check(rel, body, "D")
    for mod, exp in AI_PLAN_R07.items():
        if mod_counts[mod] != exp:
            errors.append(f"D {mod} 页数 {mod_counts[mod]} != {exp}")
    if fm_errors:
        errors.append(f"D frontmatter 错误 {len(fm_errors)}: {fm_errors[:8]}")
    if point_errors:
        errors.append(f"D 要点 <6 的页面 {len(point_errors)}: {point_errors[:8]}")
    if cjk_short:
        errors.append(f"D 字数 <2000 的页面 {len(cjk_short)}: {cjk_short[:8]}")
    if code_missing:
        warnings.append(f"D 无代码块页面 {len(code_missing)}: {code_missing[:5]}")
    if d06_issues:
        errors.append(f"D D06 测试字段问题 {len(d06_issues)}: {d06_issues[:5]}")
    if d07_issues:
        errors.append(f"D D07 审查字段问题 {len(d07_issues)}: {d07_issues[:5]}")
    if d17_issues:
        errors.append(f"D D17 实测字段问题 {len(d17_issues)}: {d17_issues[:5]}")
    if volatile_issues:
        errors.append(f"D 易变信息页缺官方 URL/复查提醒 {len(volatile_issues)}: {volatile_issues[:5]}")
    if deepen_issues:
        errors.append(f"D 独立深化 base_page 问题 {len(deepen_issues)}: {deepen_issues[:5]}")
    dup_titles = {t: v[:3] for t, v in titles.items() if len(v) > 1}
    dup_shas = {h: v[:3] for h, v in shas.items() if len(v) > 1}
    if dup_titles:
        errors.append(f"D 标题重复 {len(dup_titles)}: {list(dup_titles.items())[:3]}")
    if dup_shas:
        errors.append(f"D 正文 SHA 重复 {len(dup_shas)}")
    report["D"] = {
        "units": len(items), "modes": dict(modes), "modules": {k: mod_counts[k] for k in sorted(AI_PLAN_R07)},
        "module_new": {k: mod_new[k] for k in sorted(AI_PLAN_R07)},
        "module_deepen": {k: mod_deep[k] for k in sorted(AI_PLAN_R07)},
        "cjk_min": cjk_min, "cjk_total": cjk_total, "cjk_avg": round(cjk_total / max(1, len(items)), 1),
        "d06_issues": len(d06_issues), "d07_issues": len(d07_issues), "d17_issues": len(d17_issues), "volatile_issues": len(volatile_issues),
    }


def check_nine(docs, baseline_path, errors, report):
    files = []
    for rel_dir in NINE_DIRS:
        base = os.path.join(docs, rel_dir)
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns.sort()
            for f in sorted(fns):
                p = os.path.join(dp, f)
                rel = os.path.relpath(p, docs).replace(os.sep, "/")
                files.append((rel, hashlib.sha256(open(p, "rb").read()).hexdigest()))
    idx = os.path.join(docs, "cheatsheets", "index.md")
    if os.path.isfile(idx):
        files.append(("cheatsheets/index.md", hashlib.sha256(open(idx, "rb").read()).hexdigest()))
    files.sort()
    tree = hashlib.sha256("\n".join(f"{r}:{h}" for r, h in files).encode("utf-8")).hexdigest()
    base = None
    if os.path.isfile(baseline_path):
        base = json.load(open(baseline_path, encoding="utf-8"))
    match = bool(base and base.get("tree_sha256") == tree and base.get("file_count") == len(files))
    if not match:
        errors.append(f"九科基线不一致: files={len(files)} tree={tree[:16]} baseline={None if not base else (base.get('file_count'), base.get('tree_sha256','')[:16])}")
    report["nine_subjects"] = {"file_count": len(files), "tree_sha256": tree, "baseline_match": match}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--app", default="/opt/study-wiki/app")
    ap.add_argument("--data", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    app = os.path.abspath(args.app)
    data_dir = os.path.abspath(args.data)
    errors, warnings = [], []
    report = {}
    lc = LinkChecker(docs, app)

    a_items = collect_a(docs)
    check_a(docs, a_items, lc, errors, warnings, report)
    check_b(docs, lc, errors, warnings, report)
    check_c(docs, lc, errors, warnings, report)
    check_d(docs, lc, errors, warnings, report)
    baseline = os.path.join(data_dir, "nine-subjects-baseline.json")
    if not os.path.isfile(baseline):
        baseline = os.path.join(app, "static", "data", "nine-subjects-baseline.json")
    check_nine(docs, baseline, errors, report)

    # R07 内容页标题/正文 SHA 全局唯一（A/B/C/D 合并；索引页与九科不计）
    seen_title, seen_sha = defaultdict(list), defaultdict(list)
    content_count = 0
    for it in a_items:
        seen_title[it["fm"].get("title")].append(it["rel"])
        seen_sha[sha256(it["body"])].append(it["rel"])
        content_count += 1
    for rel in walk_docs(docs, "software/rust", skip_underscore=False):
        base = os.path.basename(rel)
        if not (base.startswith("r07-") and not base.startswith("index.")):
            continue
        text = read_text(os.path.join(docs, rel))
        fm, body, raw = parse_fm(text)
        seen_title[fm.get("title")].append(rel)
        seen_sha[sha256(body)].append(rel)
        content_count += 1
    for rel in walk_docs(docs, "cheatsheets/platforms", skip_underscore=False):
        base = os.path.basename(rel)
        if not (base.startswith("r07-") and base.endswith(".md")):
            continue
        text = read_text(os.path.join(docs, rel))
        fm, body, raw = parse_fm(text)
        seen_title[fm.get("title")].append(rel)
        seen_sha[sha256(body)].append(rel)
        content_count += 1
    for rel in walk_docs(docs, "ai-coding", skip_underscore=False):
        base = os.path.basename(rel)
        p = os.path.join(docs, rel)
        is_r07_file = base.startswith("r07-")
        if not is_r07_file:
            with open(p, encoding="utf-8", errors="replace") as fh:
                head = fh.read(4000)
            if "R07" not in head and "deepened_in_r07" not in head and "round/r07" not in head:
                continue
        text = read_text(p)
        fm, body, raw = parse_fm(text)
        head6 = text[:6000]
        if not is_r07_file and not (str(fm.get("round") or "").upper() == "R07" or "第2层R07" in str(fm.get("deepened_in") or "")
                                     or "第2层R07" in head6 or "deepened_in_r07" in head6 or "round/r07" in head6):
            continue
        seen_title[fm.get("title")].append(rel)
        seen_sha[sha256(body)].append(rel)
        content_count += 1
    dup_t = {t: v for t, v in seen_title.items() if t and len(v) > 1}
    dup_s = {h: v for h, v in seen_sha.items() if len(v) > 1}
    if dup_t:
        errors.append(f"全站内容标题重复 {len(dup_t)}: {list(dup_t.items())[:5]}")
    if dup_s:
        errors.append(f"全站内容正文 SHA 重复 {len(dup_s)}: {list(dup_s.values())[:3]}")
    report["global_uniqueness"] = {"checked_pages": content_count, "dup_titles": len(dup_t), "dup_body_sha": len(dup_s),
                                   "dup_title_sample": [{"title": t, "files": v[:3]} for t, v in list(dup_t.items())[:5]],
                                   "dup_sha_sample": [v[:3] for v in list(dup_s.values())[:5]]}
    report["links"] = {"checked": lc.checked, "broken": len(lc.broken), "broken_sample": lc.broken[:20]}
    if lc.broken:
        errors.append(f"断链 {len(lc.broken)} 条: {lc.broken[:8]}")

    result = {"ok": not errors, "checked_by": "tools/check_r07_content.py", "docs": docs,
              "summary": {k: (report[k].get("total") or report[k].get("units")) for k in ("A", "B", "C", "D") if k in report},
              "report": report, "errors": errors, "warnings": warnings[:80], "warning_count": len(warnings)}
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
