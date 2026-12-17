#!/usr/bin/env python3
"""第 2 层 R05 内容 / 链接 / 来源 / 九科零改动校验器（E22–E33）。

覆盖 R05 全部新增/独立深化/原位深化页面：
  A 6,720（六栏目 51 子批次，新写 4,690 + 独立深化 1,330 + 原位深化 700）
  B 820（C05/C06 整章各 40 + C07–C24 支撑页 450 + 专题 290）
  C 3,330（9 平台组 61 细分 7 表型）
  D 动态扫描（r05 页存在时校验；未落盘记 warning，不替代内容步骤）
同时校验相对链接/锚点/图片、跨栏目比例、来源字段、去重、独立深化双向互链、
A 原位 deepened_batch 一致性与 R02 355 篇清理复核、九科基线 7,852 文件零改动与静态数据资源存在性。
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_r01_content import (
    strip_frontmatter, strip_fences, slugify, link_resolver,
    FENCE_RE, INLINE_CODE_RE, HEADING_RE, LINK_RE,
)

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
A_COLUMNS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
A_PREFIX = {"hardware": "HW", "software": "SW", "course": "CR", "chips": "CH", "reference": "RF", "quickstart": "QS"}
A_PLAN = {"hardware": 2140, "software": 1930, "course": 915, "chips": 510, "reference": 610, "quickstart": 615}
A_MODE_PLAN = {"hardware": (1490, 220, 430), "software": (1345, 200, 385), "course": (630, 100, 185),
               "chips": (348, 50, 112), "reference": (426, 60, 124), "quickstart": (451, 70, 94)}
PLATFORM_PLAN = {"esp32": 450, "stm32": 700, "rp2040-rp2350": 250, "nrf": 250, "avr": 300,
                 "mcs51": 250, "msp430": 250, "linux-sbc": 500, "cross-platform": 380}
RUST_CHAPTERS = ["c01-install-cargo", "c02-syntax", "c03-ownership-move", "c04-borrowing-references",
                 "c05-lifetimes", "c06-structs-enums-patterns", "c07-traits-generics", "c08-collections-iterators",
                 "c09-smart-pointers", "c10-error-handling", "c11-modules-crates", "c12-testing-quality",
                 "c13-concurrency", "c14-async", "c15-macros-metaprogramming", "c16-unsafe-ffi",
                 "c17-no-std-embedded", "c18-embassy-async-embedded", "c19-embedded-drivers-hal",
                 "c20-network-systems", "c21-testing-debug-perf", "c22-projects", "c23-cross-platform-deploy",
                 "c24-review-migration"]
RUST_TOPICS_PLAN = {"r05-labs": 120, "r05-errors": 90, "r05-api": 70, "r05-exercises": 60, "r05-toolchain": 50}
NINE_CHEATSHEET_DIRS = ["chinese", "math", "english", "physics", "chemistry", "biology", "history", "geography", "politics", "topics"]


def list_md(root, rel="", include_underscore=False):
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


def read_text(path):
    return open(path, encoding="utf-8", errors="replace").read()


def check_sources(fm, body, rel, errors):
    src = fm.get("sources")
    if not src:
        errors.append(f"{rel}: sources 缺失")
        return False
    st = src if isinstance(src, str) else " ".join(str(x) for x in src)
    if len(st.strip()) < 4:
        errors.append(f"{rel}: sources 内容过短")
        return False
    if re.search(r"引脚|寄存器|电气|时序|中断|定时器|PWM|时钟|看门狗|I2C|SPI|UART|CAN|Wi-?Fi|BLE|蓝牙|以太网|Ethernet|RMII|\bMII\b|RJ45|\bPHY\b|LwIP|MQTT|TLS|mTLS|LoRaWAN|LoRa|Thread|Zigbee|NFC|GNSS|天线|射频|驻波|回波损耗|网络变压器|PoE|协议栈|TCP|UDP|CoAP|WebSocket|DHCP|DNS|ARP|NAT|socket", body) and not re.search(
            r"手册|Manual|Datasheet|Reference|RM\d|TRM|SDK|文档|docs|spec|规范|Wiki|数据手册|参考手册|资料|课程|教学|教材|讲义|官方|公开|datasheet|勘误|Errata|应用笔记|RFC|IEEE|IANA|标准|https?://|协议", st, re.I):
        errors.append(f"{rel}: 涉及硬件/总线参数但 sources 未含数据手册/参考手册/SDK 文档来源")
        return False
    return True


def max_numbered_run(text):
    seq = 0
    expected = 1
    best = 0
    for line in text.splitlines():
        m = re.match(r"^\s*(\d+)[.、)]\s+", line)
        if m:
            n = int(m.group(1))
            if n == expected:
                seq += 1
                expected += 1
            elif n == 1:
                seq = 1
                expected = 2
            else:
                seq = 0
                expected = 1
            best = max(best, seq)
        elif seq and line.lstrip().startswith(("#", "|", "```", "-", "*")):
            seq = 0
            expected = 1
    return best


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
    errors, warnings = [], []
    stats = {}

    # ================= 1. 收集 R05 文件 =================
    a_files, a_modes, a_fms = [], {}, {}
    for col in A_COLUMNS:
        for rel in list_md(docs_root, col, include_underscore=True):
            if rel.startswith(("software/rust/", "software/rust-embedded/")):
                continue
            text = read_text(os.path.join(docs_root, rel))
            fm, body = strip_frontmatter(text)
            parts = rel.split("/")
            top = parts[1] if len(parts) > 2 else ""
            di = str(fm.get("deepened_in") or "")
            if top.startswith("r05-"):
                mode = "extra_deepen" if top.endswith("-deepen") else "new"
            elif di == "第2层R05" or str(fm.get("round") or "").upper() == "R05":
                mode = "inplace"
            else:
                continue
            a_files.append(rel)
            a_modes[rel] = mode
            a_fms[rel] = (fm, body, text)
    a_count = Counter(a_modes.values())
    stats["A"] = {"total": len(a_files), "new": a_count["new"], "extra_deepen": a_count["extra_deepen"],
                  "inplace": a_count["inplace"], "by_column": dict(Counter(r.split("/")[0] for r in a_files))}
    if len(a_files) != 6720:
        errors.append(f"A R05 总篇数 {len(a_files)} != 6720")
    if (a_count["new"], a_count["inplace"], a_count["extra_deepen"]) != (4690, 700, 1330):
        errors.append(f"A R05 模式计数异常: new={a_count['new']} inplace={a_count['inplace']} extra={a_count['extra_deepen']}")
    for col, plan in A_PLAN.items():
        actual = stats["A"]["by_column"].get(col, 0)
        if actual != plan:
            errors.append(f"A {col} 篇数 {actual} != {plan}")
        n_plan, i_plan, e_plan = A_MODE_PLAN[col]
        n_act = sum(1 for r in a_files if r.startswith(col + "/") and a_modes[r] == "new")
        i_act = sum(1 for r in a_files if r.startswith(col + "/") and a_modes[r] == "inplace")
        e_act = sum(1 for r in a_files if r.startswith(col + "/") and a_modes[r] == "extra_deepen")
        if (n_act, i_act, e_act) != (n_plan, i_plan, e_plan):
            errors.append(f"A {col} 新写/原位/独立 {n_act}/{i_act}/{e_act} != {n_plan}/{i_plan}/{e_plan}")

    b_files, b_nav = [], []
    b_all = list_md(docs_root, "software/rust")
    for rel in b_all:
        base = os.path.basename(rel)
        if base.startswith("index."):
            if "r05" in rel.lower() or base.startswith("index."):
                pass
            if rel.split("/")[2].startswith("r05-") if len(rel.split("/")) > 3 else False:
                b_nav.append(rel)
        elif base.startswith("r05-"):
            b_files.append(rel)
    # 5 个 R05 专题索引页
    b_nav = [rel for rel in b_all if len(rel.split("/")) > 3 and rel.split("/")[2].startswith("r05-") and os.path.basename(rel).startswith("index.")]
    stats["B"] = {"content": len(b_files), "nav_index": len(b_nav)}
    if len(b_files) != 820:
        errors.append(f"B R05 正文节数 {len(b_files)} != 820")
    b_by_ch = Counter(r.split("/")[2] for r in b_files)
    for ch in RUST_CHAPTERS:
        if ch in ("c09-smart-pointers", "c10-error-handling"):
            exp = 40
        elif ch >= "c11":
            exp = 25
        else:
            exp = 0
        if b_by_ch.get(ch, 0) != exp:
            errors.append(f"B R05 {ch} 节数 {b_by_ch.get(ch, 0)} != {exp}")
    for slug, exp in RUST_TOPICS_PLAN.items():
        if b_by_ch.get(slug, 0) != exp:
            errors.append(f"B R05 专题 {slug} 节数 {b_by_ch.get(slug, 0)} != {exp}")

    c_files = []
    for rel in list_md(docs_root, "cheatsheets/platforms"):
        base = os.path.basename(rel)
        if base.startswith("r05-") and not base.startswith("index."):
            c_files.append(rel)
    stats["C"] = {"sheets": len(c_files)}
    if len(c_files) != 3330:
        errors.append(f"C R05 速查表 {len(c_files)} != 3330")
    c_groups = Counter(r.split("/")[2] for r in c_files)
    for g, plan in PLATFORM_PLAN.items():
        if c_groups.get(g, 0) != plan:
            errors.append(f"C R05 平台组 {g} 张数 {c_groups.get(g, 0)} != {plan}")

    d_files, d_fms = [], {}
    for rel in list_md(docs_root, "ai-coding"):
        base = os.path.basename(rel)
        text = read_text(os.path.join(docs_root, rel))
        fm, body = strip_frontmatter(text)
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags_l = [str(t).lower() for t in tags]
        if (base.startswith("r05-") or str(fm.get("round") or "").upper() == "R05"
                or "R05" in str(fm.get("deepened_in_r05") or "") or "round/r05" in tags_l
                or "第2层R05" in str(fm.get("deepened_in") or "")):
            d_files.append(rel)
            d_fms[rel] = (fm, body, text)
    d_modes = Counter(
        "new_file" if os.path.basename(r).startswith("r05-") and not os.path.basename(r).startswith("r05-deepen-")
        else "extra_deepen" if os.path.basename(r).startswith("r05-deepen-") else "inplace"
        for r in d_files
    )
    stats["D"] = {"files": len(d_files), "new": d_modes["new_file"], "extra_deepen": d_modes["extra_deepen"], "inplace": d_modes["inplace"]}
    if not d_files:
        warnings.append("D 分支 R05 页面当前未在 docs/ai-coding/ 落盘；E 结构/索引已按动态目录支持，待 D 落盘后重跑 gen_r05_index.py 与校验")
    elif len(d_files) != 820 or (d_modes["new_file"], d_modes["extra_deepen"], d_modes["inplace"]) != (410, 360, 50):
        errors.append(f"D R05 页面计数异常: total={len(d_files)} new={d_modes['new_file']} extra={d_modes['extra_deepen']} inplace={d_modes['inplace']}（应为 820=410/360/50）")

    # ================= 2. 去重 / 唯一性 =================
    sha_map, title_map, path_set = defaultdict(list), defaultdict(list), set()
    for rel in a_files + b_files + c_files + d_files:
        if rel in path_set:
            errors.append(f"路径重复: {rel}")
        path_set.add(rel)
        if rel in a_fms:
            fm, body, _ = a_fms[rel]
        elif rel in d_fms:
            fm, body, _ = d_fms[rel]
        else:
            fm, body = strip_frontmatter(read_text(os.path.join(docs_root, rel)))
        sha_map[hashlib.sha256(body.encode("utf-8")).hexdigest()].append(rel)
        title_map[str(fm.get("title") or "")].append(rel)
        if len(CJK_RE.findall(body)) < 200:
            errors.append(f"{rel}: 空壳/占位页（<200 中文字符）")
    dup_sha = {h: v for h, v in sha_map.items() if len(v) > 1}
    dup_title = {t: v for t, v in title_map.items() if t and len(v) > 1}
    stats["duplicates"] = {"body_sha256": len(dup_sha), "title": len(dup_title), "paths": len(path_set)}
    if dup_sha:
        errors.append(f"R05 正文 SHA256 重复 {len(dup_sha)} 组，例：{list(dup_sha.values())[:2]}")
    if dup_title:
        errors.append(f"R05 标题重复 {len(dup_title)} 组，例：{list(dup_title.items())[:2]}")

    # ================= 3. A 内容校验 =================
    a_errors_before = len(errors)
    a_min_cjk, a_min_points, a_min_fences = 10**9, 10**9, 10**9
    a_old_preserved = 0
    a_rf01_platform_links = 0
    a_rf01_total = 0
    a_batch_mismatch = []
    for rel in a_files:
        fm, body, text = a_fms[rel]
        col = rel.split("/")[0]
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        mode = a_modes[rel]
        for k in ("title", "description", "tags", "category", "round", "updated", "verified_at", "sources"):
            if fm.get(k) in (None, "", []):
                errors.append(f"{rel}: 缺少 frontmatter 字段 {k}")
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags_l = [str(t).lower() for t in tags]
        if "round/r05" not in tags_l:
            errors.append(f"{rel}: tags 缺少 round/r05")
        if str(fm.get("round") or "").upper() != "R05":
            errors.append(f"{rel}: round 不是 R05")
        if str(fm.get("verified_at") or "")[:10] != "2026-12-16":
            errors.append(f"{rel}: verified_at 不是 2026-12-16")
        if not any(re.match(r"^(i2c|spi|uart|can)$", t) or re.match(r"^bus/(i2c|spi|uart|can)$", t) or t.startswith("topic/") for t in tags_l):
            errors.append(f"{rel}: tags 缺少总线主题标签（i2c/spi/uart/can/bus/…）")
        check_sources(fm, body, rel, errors)
        vs = str(fm.get("values_source") or "").strip().lower()
        if vs and vs not in ("datasheet", "bench", "calculated"):
            errors.append(f"{rel}: values_source 非法值 {vs}")
        # 子批次标签一致性
        tag_batches = [t.upper() for t in tags_l if re.match(r"^(hw|sw|cr|ch|rf|qs)-\d+$", t)]
        if mode == "inplace":
            if str(fm.get("deepened_in") or "") != "第2层R05":
                errors.append(f"{rel}: 原位深化缺少 deepened_in: 第2层R05")
            db = str(fm.get("deepened_batch") or "").upper()
            if not db:
                errors.append(f"{rel}: 原位深化缺少 deepened_batch")
            elif tag_batches and db not in tag_batches:
                a_batch_mismatch.append((rel, db, tag_batches))
            prev_round = str(fm.get("previous_round") or "").upper()
            prev_di = str(fm.get("previous_deepened_in") or "")
            if prev_round not in ("R01", "R02", "R03", "R04") or prev_di != f"第2层{prev_round}":
                errors.append(f"{rel}: 原位深化未保留 previous_round/previous_deepened_in 历史")
            elif re.search(rf"(?m)^##\s*第\s*2\s*层\s*{prev_round}\s*深化说明\s*$", body) or prev_round in body:
                a_old_preserved += 1
            else:
                errors.append(f"{rel}: 原位深化未保留 {prev_round} 深化块或正文")
            m2 = re.search(r"(?m)^##\s*第 2 层 R05 深化说明\s*$", body)
            if not m2:
                errors.append(f"{rel}: 原位深化缺少「## 第 2 层 R05 深化说明」")
                seg = body
            else:
                seg = body[m2.start():]
            cjk_val = len(CJK_RE.findall(seg))
            pts = len(re.findall(r"(?m)^##\s*知识点\s*\d+", seg))
            fences = len(re.findall(r"(?m)^```", seg)) // 2
        else:
            bdir = re.match(r"^r05-(hw|sw|cr|ch|rf|qs)-?(\d+)", top)
            if bdir:
                expect_b = f"{bdir.group(1).upper()}-{int(bdir.group(2)):02d}"
                if expect_b not in tag_batches:
                    a_batch_mismatch.append((rel, expect_b, tag_batches))
                if mode == "extra_deepen":
                    if str(fm.get("deepened_batch") or "").upper() != expect_b:
                        errors.append(f"{rel}: 独立深化 deepened_batch != {expect_b}")
            if mode == "extra_deepen":
                if str(fm.get("deepened_in") or "") != "第2层R05":
                    errors.append(f"{rel}: 独立深化页缺少 deepened_in: 第2层R05")
                if "深化" not in body:
                    errors.append(f"{rel}: 独立深化页正文缺少「深化」说明")
                dfrm = str(fm.get("deepened_from") or "")
                if not dfrm or not os.path.isfile(os.path.join(docs_root, dfrm)):
                    errors.append(f"{rel}: deepened_from 缺失或目标不存在: {dfrm}")
            cjk_val = len(CJK_RE.findall(body))
            pts = len(re.findall(r"(?m)^##\s*知识点\s*\d+", body))
            fences = len(re.findall(r"(?m)^```", body)) // 2
            if "- [ ]" not in body:
                errors.append(f"{rel}: 缺少验收清单 `- [ ]`")
        if cjk_val < 2000:
            errors.append(f"{rel}: 中文字符 {cjk_val} < 2000")
        if pts < 6:
            errors.append(f"{rel}: 知识点 {pts} < 6")
        if fences < 2:
            errors.append(f"{rel}: 代码/命令块 {fences} < 2")
        if "|" not in body or not re.search(r"(?m)^\|.*\|.*\|", body):
            errors.append(f"{rel}: 缺少 Markdown 表格")
        a_min_cjk = min(a_min_cjk, cjk_val)
        a_min_points = min(a_min_points, pts)
        a_min_fences = min(a_min_fences, fences)
        if rel.startswith("reference/r05-rf01-wireless-index/"):
            a_rf01_total += 1
            if "cheatsheets/platforms" in body:
                a_rf01_platform_links += 1
    if a_batch_mismatch:
        errors.append(f"A R05 子批次标签不一致 {len(a_batch_mismatch)} 条，例：{a_batch_mismatch[:5]}")
    if a_rf01_total and a_rf01_platform_links < a_rf01_total:
        errors.append(f"A R05 RF-01 链接平台速查表 {a_rf01_platform_links}/{a_rf01_total} 不完整")

    # 独立深化双向互链
    ind_total, ind_ok = 0, 0
    ind_bad = []
    for rel in a_files:
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        if not (top.startswith("r05-") and top.endswith("-deepen") and os.path.basename(rel).startswith("r05-deepen-")):
            continue
        ind_total += 1
        fm, body, text = a_fms[rel]
        m = re.search(r"原页互链[^\n]*?\]\(([^)]+)\)", text)
        if not m:
            ind_bad.append((rel, "no 原页互链"))
            continue
        tgt = m.group(1).split("#")[0]
        if tgt.startswith("/docs/"):
            cand = tgt[len("/docs/"):]
            p = os.path.join(docs_root, cand)
            if not os.path.isfile(p):
                found = False
                for suf in (".md", ".mdx"):
                    if os.path.isfile(p + suf):
                        p += suf
                        found = True
                        break
                if not found:
                    ind_bad.append((rel, f"target missing {tgt}"))
                    continue
        else:
            p = os.path.normpath(os.path.join(os.path.dirname(os.path.join(docs_root, rel)), tgt))
        if not os.path.isfile(p):
            ind_bad.append((rel, f"target missing {tgt}"))
            continue
        stem = os.path.splitext(os.path.basename(rel))[0]
        if stem in read_text(p):
            ind_ok += 1
        else:
            ind_bad.append((rel, f"backlink missing in {tgt}"))
    if ind_total != 1330:
        errors.append(f"A R05 独立深化页数量 {ind_total} != 1330")
    if ind_bad:
        errors.append(f"A R05 独立深化双向互链失败 {len(ind_bad)} 条，例：{ind_bad[:3]}")

    # R05 原位深化统计（保留原 URL/正文与 R01–R03 深化块；批次标签一致）
    r05_inplace_rel = [r for r in a_files if a_modes[r] == "inplace"]
    if len(r05_inplace_rel) != 700:
        warnings.append(f"R05 原位深化页扫描数 {len(r05_inplace_rel)} != 700")
    stats["A"]["r05_inplace"] = len(r05_inplace_rel)
    # R05 示例值复核统计（bench_review / values_source=bench）
    bench_pages = 0
    values_source_counter = Counter()
    for rel in a_files:
        fm, body, _ = a_fms[rel]
        vs = str(fm.get("values_source") or "").strip().lower()
        if vs:
            values_source_counter[vs] += 1
        if fm.get("bench_review") or vs == "bench":
            bench_pages += 1
    stats["A"]["values_source"] = dict(values_source_counter)
    stats["A"]["bench_review_pages"] = bench_pages
    if bench_pages < 200:
        errors.append(f"A R05 实物/台架复核页 {bench_pages} < 200")
    stats["A"].update({
        "min_cjk": a_min_cjk if a_files else 0,
        "min_points": a_min_points if a_files else 0,
        "min_code_blocks": a_min_fences if a_files else 0,
        "previous_round_preserved_pages": a_old_preserved,
        "independent_deepen_bidirectional": f"{ind_ok}/{ind_total}",
        "rf01_platform_links": f"{a_rf01_platform_links}/{a_rf01_total}",
        "errors": len(errors) - a_errors_before,
    })

    # ================= 4. B 内容校验 =================
    b_errors_before = len(errors)
    b_min_cjk, b_min_points, b_min_fences = 10**9, 10**9, 10**9
    b_ch_cjk = defaultdict(int)
    for rel in b_files:
        fm, body = strip_frontmatter(read_text(os.path.join(docs_root, rel)))
        for k in ("title", "description", "tags", "category", "round", "updated", "verified_at", "edition", "toolchain", "chapter", "section", "sources"):
            if fm.get(k) in (None, "", []):
                errors.append(f"{rel}: 缺少 frontmatter 字段 {k}")
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        if "round/r05" not in [str(t).lower() for t in tags]:
            errors.append(f"{rel}: tags 缺少 round/r05")
        if str(fm.get("round") or "").upper() != "R05":
            errors.append(f"{rel}: round 不是 R05")
        if str(fm.get("updated") or "")[:10] != "2026-12-16" or str(fm.get("verified_at") or "")[:10] != "2026-12-16":
            errors.append(f"{rel}: updated/verified_at 不是 2026-12-16")
        if str(fm.get("edition")) != "2024":
            errors.append(f"{rel}: edition 不是 2024")
        check_sources(fm, body, rel, errors)
        cjk = len(CJK_RE.findall(body))
        b_ch_cjk[rel.split("/")[2]] += cjk
        if cjk < 2500:
            errors.append(f"{rel}: 中文字符 {cjk} < 2500")
        pts = len(re.findall(r"(?m)^###\s*要点\s*\d+", body))
        if pts < 6:
            errors.append(f"{rel}: 要点 {pts} < 6")
        fences = len(re.findall(r"(?m)^```", body)) // 2
        if fences < 2:
            errors.append(f"{rel}: 代码/命令块 {fences} < 2")
        if "练习" not in body:
            errors.append(f"{rel}: 缺少练习")
        b_min_cjk = min(b_min_cjk, cjk)
        b_min_points = min(b_min_points, pts)
        b_min_fences = min(b_min_fences, fences)
    for ch in ("c09-smart-pointers", "c10-error-handling"):
        if b_ch_cjk[ch] < 75000:
            errors.append(f"B {ch} 合计中文字符 {b_ch_cjk[ch]} < 75,000")
    b_sha_set = {hashlib.sha256(strip_frontmatter(read_text(os.path.join(docs_root, r)))[1].encode("utf-8")).hexdigest() for r in b_files}
    r01_r02_b_shas = set()
    for rel in b_all:
        base = os.path.basename(rel)
        if base.startswith("index."):
            continue
        if base.startswith("r05-"):
            continue
        r01_r02_b_shas.add(hashlib.sha256(strip_frontmatter(read_text(os.path.join(docs_root, rel)))[1].encode("utf-8")).hexdigest())
    b_overlap = b_sha_set & r01_r02_b_shas
    if b_overlap:
        errors.append(f"B R05 与 R01/R02/R03/R04 正文 SHA 重复 {len(b_overlap)} 个")
    b_total_content = 0
    for rel in b_all:
        base = os.path.basename(rel)
        if base.startswith("index."):
            continue
        top = rel.split("/")[2] if len(rel.split("/")) > 3 else ""
        if top.startswith("c") or top.startswith(("r01-", "r02-", "r03-", "r04-", "r05-")):
            b_total_content += 1
    stats["B"]["cumulative_content"] = b_total_content
    if b_total_content != 4100:
        errors.append(f"B Rust 累计正文节数 {b_total_content} != 4100")
    stats["B"].update({
        "min_cjk": b_min_cjk if b_files else 0, "min_points": b_min_points if b_files else 0,
        "min_code_blocks": b_min_fences if b_files else 0,
        "c09_cjk": b_ch_cjk["c09-smart-pointers"], "c10_cjk": b_ch_cjk["c10-error-handling"],
        "r01_r02_overlap_sha": len(b_overlap), "errors": len(errors) - b_errors_before,
    })

    # ================= 5. C 内容校验 =================
    c_errors_before = len(errors)
    c_min_points = 10**9
    c_series = Counter()
    c_noise_hits = []
    c_point_fail = 0
    for rel in c_files:
        fm, body = strip_frontmatter(read_text(os.path.join(docs_root, rel)))
        for k in ("title", "description", "tags", "category", "round", "updated", "verified_at", "sources", "platform", "sheet_type"):
            if fm.get(k) in (None, "", []):
                errors.append(f"{rel}: 缺少 frontmatter 字段 {k}")
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        if "round/r05" not in [str(t).lower() for t in tags]:
            errors.append(f"{rel}: tags 缺少 round/r05")
        if str(fm.get("round") or "").upper() != "R05":
            errors.append(f"{rel}: round 不是 R05")
        if str(fm.get("verified_at") or "")[:10] != "2026-12-16":
            errors.append(f"{rel}: verified_at 不是 2026-12-16")
        check_sources(fm, body, rel, errors)
        m = re.search(r"(?ms)^##\s*(?:核心要点|12\s*个?核心要点|12\s*个?要点)[^\n]*\n(.*?)(?=^##\s|\Z)", body)
        seg = m.group(1) if m else body
        nums = [int(x) for x in re.findall(r"(?m)^\s*(\d+)[.、)]\s+", seg)]
        pts = len([n for n in nums if 1 <= n <= 12])
        c_min_points = min(c_min_points, pts)
        if pts < 12:
            c_point_fail += 1
            if c_point_fail <= 10:
                errors.append(f"{rel}: 编号要点不足 12（{pts}）")
        if "```" not in body and "|" not in body:
            errors.append(f"{rel}: 缺少表格/代码/寄存器片段")
        if not re.search(r"易错|边界|注意|禁止|误配|风险", body):
            errors.append(f"{rel}: 缺少易错/边界说明")
        series = str(fm.get("series") or "")
        c_series[series] += 1
        if series.startswith("stm32-") and series != "stm32-cross":
            exp = series.split("-")[1].upper()
            allowed = {exp}
            if series == "stm32-u0-u5":
                allowed = {"U0", "U5"}
            elif series == "stm32-wb-wl":
                allowed = {"WB", "WL"}
            else:
                for part in series.split("-")[1:]:
                    allowed.add(part.upper())
            cf = re.search(r"```[^\n]*\n(.*?)```", body, re.S)
            if cf:
                hm = re.search(r"STM32Cube\s+STM32([A-Z0-9]+)", cf.group(1))
                if hm and hm.group(1) not in allowed:
                    c_noise_hits.append((rel, f"series={series} 首代码块头为 STM32{hm.group(1)}"))
            sheet_type = str(fm.get("sheet_type") or "")
            if "AFIO" in body and series != "stm32-f1" and sheet_type != "移植/验证" and "STM32F1" not in str(fm.get("title") or "") and "从 STM32F1" not in body:
                c_noise_hits.append((rel, f"series={series} 出现仅 F1 使用的 AFIO"))
    if len(c_series) != 61:
        errors.append(f"C R05 细分 series 数 {len(c_series)} != 61")
    if c_noise_hits:
        errors.append(f"C 跨系列噪音命中 {len(c_noise_hits)} 条，例：{c_noise_hits[:5]}")
    # C R05 manifest 与跨平台双平台真实对照/表格截断检查
    cp_total, cp_ok = 0, 0
    for rel in c_files:
        if not rel.startswith("cheatsheets/platforms/cross-platform/"):
            continue
        cp_total += 1
        text = read_text(os.path.join(docs_root, rel))
        if "↔" in text and len(re.findall(r"↔", text)) >= 2:
            cp_ok += 1
    stats["C"]["cross_platform_total"] = cp_total
    stats["C"]["cross_platform_dual"] = cp_ok
    if cp_total != 380:
        errors.append(f"C R05 跨平台组张数 {cp_total} != 380")
    if cp_ok != cp_total:
        errors.append(f"C R05 跨平台组双平台真实对照 {cp_ok}/{cp_total} 不完整")
    manifest_path = os.path.join(docs_root, "cheatsheets", "platforms", "r05-manifest.json")
    if not os.path.isfile(manifest_path):
        errors.append("缺少 docs/cheatsheets/platforms/r05-manifest.json")
    else:
        mf = json.load(open(manifest_path, encoding="utf-8"))
        if mf.get("total_sheets") != 3330 or mf.get("total_points") != 39960 or mf.get("round") != "R05":
            errors.append(f"C R05 manifest 汇总异常: {mf.get('total_sheets')}/{mf.get('total_points')}/{mf.get('round')}")
        stats["C"]["manifest"] = {"total_sheets": mf.get("total_sheets"), "total_points": mf.get("total_points")}
    stats["C"].update({
        "min_points": c_min_points if c_files else 0, "series_distinct": len(c_series),
        "groups": dict(c_groups), "noise_hits": len(c_noise_hits), "noise_sample": c_noise_hits[:5],
        "errors": len(errors) - c_errors_before,
    })

    # ================= 6. D 内容校验 =================
    d_errors_before = len(errors)
    d_min_cjk = 10**9
    d_inplace_count = 0
    for rel in d_files:
        fm, body, text = d_fms[rel]
        base = os.path.basename(rel)
        is_new_file = base.startswith("r05-") and not base.startswith("r05-deepen-")
        is_extra = base.startswith("r05-deepen-")
        for k in ("title", "description", "tags", "category", "updated", "sources", "verified_at"):
            if fm.get(k) in (None, "", []):
                errors.append(f"{rel}: 缺少 frontmatter 字段 {k}")
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags_l = [str(t).lower() for t in tags]
        if "round/r05" not in tags_l:
            errors.append(f"{rel}: tags 缺少 round/r05")
        if is_new_file or is_extra:
            if str(fm.get("round") or "").upper() != "R05":
                errors.append(f"{rel}: round 不是 R05")
            if is_extra and str(fm.get("deepened_in") or "") != "第2层R05":
                errors.append(f"{rel}: 独立深化页缺少 deepened_in: 第2层R05")
            cjk = len(CJK_RE.findall(body))
            d_min_cjk = min(d_min_cjk, cjk)
            if cjk < 2000:
                errors.append(f"{rel}: 中文字符 {cjk} < 2000")
            pts = max_numbered_run(body)
            if pts < 6:
                errors.append(f"{rel}: 编号核心要点 {pts} < 6")
            if not re.search(r"实战|示例|清单|模板", body):
                errors.append(f"{rel}: 缺少实战示例/模板/清单")
        else:
            d_inplace_count += 1
            pr = str(fm.get("round") or "").upper()
            if pr not in ("R01", "R02", "R03", "R04"):
                errors.append(f"{rel}: 原位补强页应保留 round R01/R02/R03（实际 {fm.get('round')}）")
            if str(fm.get("deepened_in_r05") or "") != "第2层R05" and str(fm.get("deepened_in") or "") != "第2层R05":
                errors.append(f"{rel}: 原位补强页缺少 deepened_in_r05: 第2层R05")
            if not any(x in body for x in ("R01", "R02", "R03", "R04")):
                errors.append(f"{rel}: 原位补强页未见 R01/R02/R03 保留说明")
            m = re.search(r"(?m)^##\s*第\s*2\s*层\s*R05[^\n]*$", body)
            if not m:
                errors.append(f"{rel}: 原位补强页缺少「## 第 2 层 R05 …」区块")
                seg = body
            else:
                seg = body[m.start():]
            cjk = len(CJK_RE.findall(seg))
            d_min_cjk = min(d_min_cjk, cjk)
            if cjk < 2000:
                errors.append(f"{rel}: R05 原位补强块中文字符 {cjk} < 2000")
            pts = max_numbered_run(seg)
            if pts < 6:
                errors.append(f"{rel}: R05 原位补强块编号要点 {pts} < 6")
        if "d17-" in rel:
            if not fm.get("case_env") or not fm.get("measured_at"):
                errors.append(f"{rel}: D17 实测页缺少 case_env/measured_at")
            if "host-model" not in str(fm.get("measurement_kind") or "") and "主机模型" not in text:
                errors.append(f"{rel}: D17 R05 实测页未标注主机模型/measurement_kind")
            if not re.search(r"耗时|token|费用|diff|测试|编译|ms|Token", body):
                errors.append(f"{rel}: D17 实测页缺少可复现实测数据字段")
        if "d03-" in rel:
            src = fm.get("sources") or []
            src_txt = " ".join(str(x) for x in src) if isinstance(src, list) else str(src)
            if is_new_file or is_extra:
                scope_body = body
            else:
                mm = re.search(r"(?m)^##\s*第\s*2\s*层\s*R05", body)
                scope_body = body[mm.start():] if mm else body
            all_src = src_txt + " " + scope_body
            if re.search(r"寄存器|地址|TRM|Reference Manual|技术参考手册|章节", scope_body) and not re.search(r"TRM|Reference Manual|技术参考手册|数据手册|手册|Datasheet|RM0\d+|章节|v\d", all_src, re.I):
                errors.append(f"{rel}: D03 寄存器/地址页 sources 缺少官方手册/章节/版本")
        if "d01-" in rel or "d02-" in rel or "d04-" in rel or rel in ("index.mdx", "prompting.mdx", "workflow.mdx", "pitfalls.mdx"):
            src = fm.get("sources") or []
            src_txt = " ".join(str(x) for x in src) if isinstance(src, list) else str(src)
            if "http" not in src_txt:
                errors.append(f"{rel}: D01/D02/D04 工具事实页 sources 缺少官方 URL")
            if not re.search(r"核验|事实|价格|许可|订阅|命令|CLI|限制|上下文|权限|沙箱", body):
                errors.append(f"{rel}: D01/D02/D04 工具事实页缺少具体核验事实字段")
            if "d04-" in rel and not re.search(r"```|--[a-z]|/config|settings\.json|权限|沙箱", body):
                errors.append(f"{rel}: D04 配置/权限页缺少具体版本、命令/配置片段")
        check_sources(fm, body, rel, errors)
    if d_files:
        d_mod_counts = Counter()
        for rel in d_files:
            segs = rel.split("/")
            if len(segs) > 2:
                mm = re.match(r"d(\d{2})", segs[1])
                mod = f"D{mm.group(1)}" if mm else "D00"
            else:
                docid = os.path.splitext(segs[-1])[0]
                mod = {"index": "D01", "prompting": "D02", "workflow": "D04", "pitfalls": "D20"}.get(docid, "D02")
            d_mod_counts[mod] += 1
        stats["D"]["modules"] = dict(sorted(d_mod_counts.items()))
        d_plan = {"D01": 60, "D02": 60, "D03": 50, "D04": 50, "D05": 220, "D06": 50,
                  "D07": 25, "D08": 20, "D09": 25, "D10": 25, "D11": 20, "D12": 25, "D13": 25,
                  "D14": 25, "D15": 25, "D16": 20, "D17": 25, "D18": 25, "D19": 25, "D20": 20}
        for mod, exp in d_plan.items():
            if d_mod_counts.get(mod, 0) != exp:
                errors.append(f"D R05 {mod} 页数 {d_mod_counts.get(mod, 0)} != {exp}")
        if set(d_mod_counts) - set(d_plan):
            errors.append(f"D R05 出现未知模块: {sorted(set(d_mod_counts) - set(d_plan))}")
    if d_files and d_inplace_count != 50:
        errors.append(f"D R05 原位补强计数 {d_inplace_count} != 50")
    if d_files and d_modes["new_file"] != 410:
        errors.append(f"D R05 新写文件数 {d_modes['new_file']} != 410")
    if d_files and d_modes["extra_deepen"] != 360:
        errors.append(f"D R05 独立深化文件数 {d_modes['extra_deepen']} != 360")
    # R02 残留复核统计（D03 寄存器地址 / D17 实测字段，若 R02 D 页面存在则检查关键字段）
    r02_d03 = list_md(docs_root, "ai-coding/d03-spec-driven")
    r02_d17 = list_md(docs_root, "ai-coding/d17-case-studies")
    r02_d17_measured = 0
    for rel in r02_d17:
        if "/r02-" not in rel:
            continue
        fm = strip_frontmatter(read_text(os.path.join(docs_root, rel)))[0]
        if fm.get("case_env") and fm.get("measured_at"):
            r02_d17_measured += 1
    stats["D"].update({"min_cjk": d_min_cjk if d_files else 0, "inplace_counted": d_inplace_count,
                       "r02_d03_pages": len(r02_d03), "r02_d17_r02_measured": r02_d17_measured,
                       "errors": len(errors) - d_errors_before})

    # ================= 7. 链接 / 图片 / 锚点 / 跨栏目 =================
    resolve, all_docs = link_resolver(docs_root, app_root)
    all_docs_set = set(all_docs)
    heading_cache = {}

    def anchors_of(rel):
        if rel in heading_cache:
            return heading_cache[rel]
        try:
            txt = read_text(os.path.join(docs_root, rel))
        except Exception:
            heading_cache[rel] = set()
            return set()
        _, body = strip_frontmatter(txt)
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
        a_files + b_files + b_nav + c_files + d_files
        + [f"{col}/index.mdx" for col in A_COLUMNS if os.path.isfile(os.path.join(docs_root, col, "index.mdx"))]
        + ["cheatsheets/platforms/index.md"] + [f"cheatsheets/platforms/{g}/index.md" for g in PLATFORM_PLAN]
        + ["software/rust/index.mdx"] + [f"software/rust/{ch}/index.mdx" for ch in RUST_CHAPTERS]
        + [f"software/rust/r05-{x}/index.mdx" for x in ("labs", "errors", "api", "exercises", "toolchain")]
        + ["software/rust-embedded/index.mdx"]
    ))
    broken_links, broken_anchors = [], []
    total_links = total_images = broken_images = 0
    a_cross_pages = 0
    cross_links_count = 0
    a_file_set = set(a_files)
    for rel in link_files:
        if not os.path.isfile(os.path.join(docs_root, rel)):
            continue
        text = read_text(os.path.join(docs_root, rel))
        _, body = strip_frontmatter(text)
        body = strip_fences(body)
        body = INLINE_CODE_RE.sub("", body)
        page_cross = False
        src_col = rel.split("/")[0] if "/" in rel else ""
        for m in LINK_RE.finditer(body):
            is_img = bool(m.group(1))
            target = m.group(3)
            total_links += 1
            if is_img:
                total_images += 1
            kind, resolved, anchor = resolve(rel, target)
            if kind == "skip":
                continue
            if kind == "broken":
                if is_img:
                    broken_images += 1
                broken_links.append((rel, target))
                continue
            if not is_img and resolved:
                dst_col = resolved.split("/")[0] if "/" in resolved else ""
                if rel in a_file_set and dst_col in A_COLUMNS and src_col in A_COLUMNS and dst_col != src_col:
                    if not page_cross:
                        a_cross_pages += 1
                        page_cross = True
                    cross_links_count += 1
            if anchor and resolved in all_docs_set:
                ids = anchors_of(resolved)
                if anchor not in ids and anchor.lower() not in ids:
                    broken_anchors.append((rel, target))
    if broken_links:
        errors.append(f"R05 断链 {len(broken_links)} 条，例：{broken_links[:10]}")
    if broken_images:
        errors.append(f"R05 图片/附件断链 {broken_images} 条")
    if broken_anchors:
        warnings.append(f"R05 锚点候选未命中 {len(broken_anchors)} 条，例：{broken_anchors[:10]}")
    if a_files:
        ratio = a_cross_pages / len(a_files)
        stats["A"]["cross_column_pages"] = a_cross_pages
        stats["A"]["cross_column_ratio"] = round(ratio, 4)
        if ratio < 0.30:
            errors.append(f"A R05 跨栏目互链比例 {ratio:.2%} < 30%")
    stats["links"] = {
        "files_scanned": len(link_files), "total_links": total_links, "images": total_images,
        "broken": len(broken_links), "broken_images": broken_images,
        "broken_anchor_candidates": len(broken_anchors), "a_cross_links_total": cross_links_count,
    }

    # ================= 8. 九科零改动 =================
    baseline_path = os.path.join(data_dir, "nine-subjects-baseline.json")
    files = []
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
                files.append({"path": rel, "size": st.st_size, "mtime": int(st.st_mtime),
                              "sha256": hashlib.sha256(open(absf, "rb").read()).hexdigest()})
    idx = os.path.join(docs_root, "cheatsheets", "index.md")
    if os.path.isfile(idx):
        st = os.stat(idx)
        files.append({"path": "cheatsheets/index.md", "size": st.st_size, "mtime": int(st.st_mtime),
                      "sha256": hashlib.sha256(open(idx, "rb").read()).hexdigest()})
    files.sort(key=lambda x: x["path"])
    tree_hash = hashlib.sha256("\n".join(f"{x['path']}:{x['sha256']}" for x in files).encode("utf-8")).hexdigest()
    cutoff = dt.datetime(2026, 12, 16, 0, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
    modified = [x["path"] for x in files if x["mtime"] > cutoff]
    baseline = json.load(open(baseline_path, encoding="utf-8")) if os.path.isfile(baseline_path) else None
    baseline_ok = bool(baseline) and baseline.get("tree_sha256") == tree_hash
    base_files = {x["path"]: x["sha256"] for x in (baseline or {}).get("files", [])}
    cur_files = {x["path"]: x["sha256"] for x in files}
    changed = sorted(p for p in set(base_files) | set(cur_files) if base_files.get(p) != cur_files.get(p))
    if not baseline_ok:
        errors.append(f"九科目录与基线不一致：changed={len(changed)} 例 {changed[:5]}")
    if modified:
        errors.append(f"九科目录有 {len(modified)} 个文件在 R01 起始后被修改: {modified[:5]}")
    stats["nine_subjects"] = {
        "files": len(files), "tree_sha256": tree_hash,
        "baseline_sha256": (baseline or {}).get("tree_sha256"),
        "baseline_match": baseline_ok, "changed_files": len(changed), "modified_after_r01_start": len(modified),
    }

    # ================= 9. 静态数据/资源 =================
    static_data = os.path.join(app_root, "static", "data")
    artifacts = {}
    for name in ("index.json", "nav.json", "manifest.json", "zh-user-dict.txt"):
        p = os.path.join(static_data, name)
        ok = os.path.isfile(p) and os.path.getsize(p) > 0
        artifacts[name] = {"exists": ok, "bytes": os.path.getsize(p) if os.path.isfile(p) else 0}
        if not ok:
            errors.append(f"静态数据资源缺失: {p}")
    for name in ("index.json", "nav.json", "manifest.json"):
        p = os.path.join(static_data, name)
        if os.path.isfile(p):
            try:
                json.load(open(p, encoding="utf-8"))
            except Exception as e:
                errors.append(f"{p} JSON 解析失败: {e}")
    entries_dir = os.path.join(static_data, "entries")
    entry_files = sorted(os.listdir(entries_dir)) if os.path.isdir(entries_dir) else []
    artifacts["entries"] = {"count": len(entry_files), "files": entry_files}
    if len(entry_files) != 9:
        errors.append(f"static/data/entries 分片数 {len(entry_files)} != 9")
    stats["artifacts"] = artifacts

    result = {
        "ok": not errors,
        "checked_at": dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds"),
        "docs_root": docs_root, "round": "R05", "stats": stats,
        "errors": errors[:300], "warnings": warnings,
    }
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
