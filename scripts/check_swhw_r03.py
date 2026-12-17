#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R03 分支 A 全量校验：配额、frontmatter、字数、链接、双向互链、反模板、原文保留与 R02 355 篇整改。"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r03_data as D

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R03）.txt"
R02_MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R02）.txt"
BACKUP = Path("/tmp/opencode/r03_originals_backup")
CLEANUP_BEFORE = Path("/tmp/opencode/r02_cleanup_before")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
BATCH_TAG_RE = re.compile(r"^(hw|sw|cr|ch|rf|qs)-\d+$", re.I)
PATH_BATCH_RE = re.compile(r"(?:^|/)(hw|sw|cr|ch|rf|qs)-(\d+)(?:[/-]|$)", re.I)
MARKER_R02 = "### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）"


def cjk(s):
    return len(CJK_RE.findall(s))


def main():
    errors = []
    warnings = []
    rows = [l.split("\t") for l in MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    if len(rows) != 6720:
        errors.append(f"manifest rows {len(rows)} != 6720")
    sec_counts = collections.Counter(r[2] for r in rows)
    batch_counts = collections.Counter(r[3] for r in rows)
    kind_counts = collections.Counter(r[0] for r in rows)
    mode_counts = collections.Counter(r[1] for r in rows)
    sec_mode = collections.Counter((r[2], r[1]) for r in rows)
    for sec, (total, deepen, new) in {
        "hardware": (2140, 650, 1490), "software": (1930, 585, 1345),
        "course": (915, 285, 630), "chips": (510, 162, 348),
        "reference": (610, 184, 426), "quickstart": (615, 164, 451),
    }.items():
        if sec_counts[sec] != total:
            errors.append(f"section {sec} count {sec_counts[sec]} != {total}")
    bm = collections.Counter((r[3], r[1]) for r in rows)
    for b in D.BATCHES:
        code = b["code"]
        if batch_counts[code] != b["total"]:
            errors.append(f"batch {code} total {batch_counts[code]} != {b['total']}")
        if bm[(code, "new")] != b["new"]:
            errors.append(f"batch {code} new {bm[(code, 'new')]} != {b['new']}")
        if bm[(code, "extra_deepen")] + bm[(code, "inplace")] != b["deepen"]:
            errors.append(f"batch {code} deepen {bm[(code, 'extra_deepen')] + bm[(code, 'inplace')]} != {b['deepen']}")
    for sec, n in D.SECTION_INPLACE.items():
        if sec_mode[(sec, "inplace")] != n:
            errors.append(f"section {sec} inplace {sec_mode[(sec, 'inplace')]} != {n}")
    if mode_counts["new"] != 4690 or mode_counts["extra_deepen"] != 1330 or mode_counts["inplace"] != 700:
        errors.append(f"mode counts {dict(mode_counts)}")

    paths = [r[5] for r in rows]
    titles = [r[6] for r in rows]
    if len(set(paths)) != len(paths):
        errors.append("duplicate paths in manifest")
    if len(set(titles)) != len(titles):
        errors.append("duplicate titles in manifest")
    for p in paths:
        if not p.startswith(tuple(s + "/" for s in SECTIONS)):
            errors.append(f"path outside six sections: {p}")
    for r in rows:
        kind, mode, sec, batch, _, rel, title = r
        if mode in ("new", "extra_deepen") and not any(part.startswith("r03-") for part in Path(rel).parts[1:]):
            errors.append(f"new page missing r03 dir: {rel}")
        if mode == "extra_deepen" and "r03-deepen-" not in rel:
            errors.append(f"extra deepen missing r03-deepen: {rel}")

    all_docs = []
    for dp, dns, fns in os.walk(DOCS):
        for f in fns:
            if f.endswith((".md", ".mdx")):
                all_docs.append(str(Path(dp, f).relative_to(DOCS)))
    all_docs_set = set(all_docs)
    for p in paths:
        if p not in all_docs_set:
            errors.append(f"missing file {p}")

    route_map = {}
    for p in all_docs:
        noext = p[:-3] if p.endswith(".md") else p[:-4]
        if noext.endswith("/index"):
            route_map["/docs/" + noext[:-6]] = p
            route_map["/docs/" + noext[:-6] + "/"] = p
        else:
            route_map["/docs/" + noext] = p

    # 全站既有标题与 R03 标题冲突检查（排除 r03- 路径）
    existing_titles = set()
    inplace_paths = set(r[5] for r in rows if r[1] == "inplace")
    for p in all_docs:
        parts = Path(p).parts
        if any(x.startswith("r03-") for x in parts):
            continue
        if p in inplace_paths:
            continue
        try:
            t = (DOCS / p).read_text(encoding="utf-8", errors="ignore")
            m = FM_RE.match(t)
            if m:
                fm = yaml.safe_load(m.group(1)) or {}
                if isinstance(fm, dict) and fm.get("title"):
                    existing_titles.add(str(fm["title"]))
        except Exception:
            pass
    non_inplace_titles = set(r[6] for r in rows if r[1] != "inplace")
    inter = non_inplace_titles & existing_titles
    if inter:
        errors.append(f"title conflicts with existing docs: {len(inter)} sample {list(inter)[:5]}")

    cjk_min = 10**9
    cjk_sum = 0
    body_hashes = set()
    sent = collections.Counter()
    para = collections.Counter()
    heading_patterns = collections.Counter()
    cross_ok = 0
    link_count = 0
    broken = []
    r03_by_rel = {}
    backlinks_found = collections.Counter()
    bus_tag_counts = collections.Counter()
    r03_reldata = {}
    rf01_c_links = 0
    qs_chips = 0
    chips_qs = 0
    for r in rows:
        kind, mode, sec, batch, cjk_manifest, rel, title = r
        p = DOCS / rel
        text = p.read_text(encoding="utf-8")
        m = FM_RE.match(text)
        if not m:
            errors.append(f"{rel}: missing frontmatter")
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except Exception as ex:
            errors.append(f"{rel}: yaml error {ex}")
            continue
        body = text[m.end():]
        if mode == "inplace":
            idx = body.rfind("## 第 2 层 R03 深化说明")
            if idx < 0:
                errors.append(f"{rel}: missing R03 deepen block")
                r03body = ""
            else:
                r03body = body[idx:]
            bfile = BACKUP / rel
            if not bfile.exists():
                errors.append(f"{rel}: backup missing")
            else:
                old = bfile.read_text(encoding="utf-8")
                om = FM_RE.match(old)
                old_body = old[om.end():] if om else old
                if old_body.lstrip("\n") not in body:
                    errors.append(f"{rel}: old body not preserved")
                if "第 2 层 R02 深化说明" in old and "第 2 层 R02 深化说明" not in body:
                    errors.append(f"{rel}: R02 deepen block lost")
                if MARKER_R02 in old and MARKER_R02 not in body:
                    errors.append(f"{rel}: R02 cleanup marker lost")
        else:
            r03body = body
        r03_reldata[rel] = (mode, r03body, fm, text)
        if fm.get("round") != "R03":
            errors.append(f"{rel}: round != R03 ({fm.get('round')})")
        if str(fm.get("verified_at")) != D.UPDATED:
            errors.append(f"{rel}: verified_at {fm.get('verified_at')}")
        if fm.get("category") is None:
            errors.append(f"{rel}: missing category")
        tags = fm.get("tags") or []
        if "round/r03" not in tags:
            errors.append(f"{rel}: missing tag round/r03")
        if sec not in tags:
            errors.append(f"{rel}: missing section tag {sec}")
        if batch.lower() not in [str(x).lower() for x in tags]:
            errors.append(f"{rel}: missing batch tag {batch.lower()}")
        if "bus" not in [str(x).lower() for x in tags]:
            errors.append(f"{rel}: missing bus tag")
        bustags = [x for x in ("i2c", "spi", "uart", "can") if x in [str(y).lower() for y in tags]]
        if not bustags:
            errors.append(f"{rel}: missing i2c/spi/uart/can tag")
        for x in bustags:
            bus_tag_counts[x] += 1
        if not fm.get("sources"):
            errors.append(f"{rel}: missing sources")
        if kind == "deepen":
            if fm.get("deepened_in") != "第2层R03":
                errors.append(f"{rel}: deepened_in != 第2层R03 ({fm.get('deepened_in')})")
            if str(fm.get("deepened_batch")) != batch:
                errors.append(f"{rel}: deepened_batch {fm.get('deepened_batch')} != {batch}")
            if not fm.get("deepened_from"):
                errors.append(f"{rel}: missing deepened_from")
            if mode == "inplace":
                bf = BACKUP / rel
                if bf.exists():
                    ofm = yaml.safe_load((FM_RE.match(bf.read_text(encoding="utf-8")) or [None, "{}"])[1]) or {}
                    pm = PATH_BATCH_RE.search(rel)
                    ob = f"{pm.group(1).upper()}-{pm.group(2)}" if pm else None
                    if not ob:
                        ot = [str(x).strip().lower() for x in (ofm.get("tags") or []) if BATCH_TAG_RE.match(str(x).strip())]
                        ob = ot[0].upper() if ot else None
                    if ob and ob != batch:
                        errors.append(f"{rel}: inplace batch {batch} != original {ob}")
                # 反向检查本页是否作为独立深化的 deepened_from
        if fm.get("title") != title:
            errors.append(f"{rel}: title mismatch {fm.get('title')} vs {title}")
        c = cjk(r03body)
        if c < 2000:
            errors.append(f"{rel}: cjk {c} < 2000")
        cjk_min = min(cjk_min, c)
        cjk_sum += c
        if int(cjk_manifest) < 2000:
            errors.append(f"{rel}: manifest cjk {cjk_manifest} < 2000")
        pts = re.findall(r"^##\s+知识点\s+(\d+)：", r03body, flags=re.M)
        if len(pts) < 6:
            errors.append(f"{rel}: numbered points {len(pts)} < 6")
        elif [int(x) for x in pts[:7]] != list(range(1, 8)):
            errors.append(f"{rel}: numbered points not 1..7 in R03 body: {pts[:9]}")
        fences = re.findall(r"^```([^\n]*)", r03body, flags=re.M)
        if len(fences) < 2 or any(not f.strip() for f in fences[::2]):
            errors.append(f"{rel}: code fence language missing/open count {fences[:6]}")
        if "| " not in r03body or "| --- |" not in r03body:
            errors.append(f"{rel}: missing markdown table")
        if "- [ ]" not in r03body:
            errors.append(f"{rel}: missing checklist")
        heads = re.findall(r"^##\s+知识点\s+\d+：(.*)$", r03body, flags=re.M)
        if heads:
            heading_patterns["|".join(heads)] += 1
        h = hashlib.sha256(r03body.encode()).hexdigest()
        if h in body_hashes:
            errors.append(f"{rel}: duplicate R03 body hash")
        body_hashes.add(h)
        cross_sec_count = 0
        rf_c = False
        to_chips = False
        to_qs = False
        for mm in LINK_RE.finditer(r03body):
            target = mm.group(3)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_count += 1
            tpath = target.split("#")[0]
            if tpath in route_map:
                resolved = route_map[tpath]
                target_sec = resolved.split("/")[0]
                if target_sec in SECTIONS and target_sec != sec:
                    cross_sec_count += 1
                    if resolved.startswith("cheatsheets/platforms/"):
                        rf_c = True
                    if target_sec == "chips":
                        to_chips = True
                    if target_sec == "quickstart":
                        to_qs = True
                if mode == "extra_deepen" and target.startswith("/docs/"):
                    pass
            else:
                broken.append((rel, target))
        if cross_sec_count < 1:
            errors.append(f"{rel}: no cross-section link")
        else:
            cross_ok += 1
        if batch == "RF-01":
            if "/docs/cheatsheets/platforms/" not in r03body:
                errors.append(f"{rel}: RF-01 missing C branch platform cheatsheet link")
            else:
                rf01_c_links += 1
        if sec == "quickstart" and "chips/" in r03body:
            qs_chips += 1
        if sec == "chips" and "quickstart/" in r03body:
            chips_qs += 1
        for mm in LINK_RE.finditer(r03body):
            target = mm.group(3)
            if target.startswith("/docs/"):
                resolved = route_map.get(target.split("#")[0])
                if resolved:
                    backlinks_found[(rel, resolved)] += 1
        b2 = re.sub(r"```.*?```", "", r03body, flags=re.S)
        b2 = re.sub(r"^\|.*$", "", b2, flags=re.M)
        b2 = re.sub(r"^#{1,6}\s+.*$", "", b2, flags=re.M)
        b2 = re.sub(r"^- \[ \].*$", "", b2, flags=re.M)
        b2 = re.sub(r"^\d+\. .*$", "", b2, flags=re.M)
        for s in re.split(r"(?<=[。！？])", b2):
            s = re.sub(r"\s+", "", s).strip()
            if len(s) >= 18:
                sent[s] += 1
        for pp in re.split(r"\n\s*\n", b2):
            pp = re.sub(r"\s+", "", pp)
            if len(pp) >= 50:
                para[pp] += 1

    two_way_ok = 0
    for r in rows:
        kind, mode, sec, batch, _, rel, title = r
        if mode != "extra_deepen":
            continue
        _, body, fm, _ = r03_reldata.get(rel, (None, "", {}, ""))
        anchor_rel = fm.get("deepened_from")
        if not anchor_rel:
            errors.append(f"{rel}: missing deepened_from anchor")
            continue
        if anchor_rel in r03_reldata and r03_reldata[anchor_rel][0] == "new":
            errors.append(f"{rel}: anchor {anchor_rel} is not an original page")
        if not (DOCS / anchor_rel).exists():
            errors.append(f"{rel}: anchor missing on disk {anchor_rel}")
            continue
        anchor_text = (DOCS / anchor_rel).read_text(encoding="utf-8")
        route = "/docs/" + re.sub(r"\.(md|mdx)$", "", rel)
        if route not in anchor_text:
            errors.append(f"{rel}: anchor {anchor_rel} missing backlink {route}")
            continue
        two_way_ok += 1

    dup_sent = {k: v for k, v in sent.items() if v > 1}
    dup_para = {k: v for k, v in para.items() if v > 1}
    if dup_sent:
        errors.append(f"duplicate sentences: {len(dup_sent)} values, extra {sum(v - 1 for v in dup_sent.values())}")
    if dup_para:
        errors.append(f"duplicate paragraphs: {len(dup_para)} values")
    dup_heads = {k: v for k, v in heading_patterns.items() if v > 1}
    if dup_heads:
        errors.append(f"duplicate heading patterns: {len(dup_heads)}")

    # 原稿改动边界：备份中的原有页面仅 700 原位 + 独立深化锚点允许修改
    allowed_modified = set(r[5] for r in rows if r[1] == "inplace")
    for rel, (mode, body, fm, _) in r03_reldata.items():
        if mode == "extra_deepen" and fm.get("deepened_from"):
            allowed_modified.add(fm["deepened_from"])
    modified_originals = []
    if BACKUP.exists():
        for dp, dns, fns in os.walk(BACKUP):
            for f in fns:
                if f == ".ready":
                    continue
                b = Path(dp, f)
                rel = str(b.relative_to(BACKUP))
                orig = DOCS / rel
                if not orig.exists() or orig.read_text(encoding="utf-8") != b.read_text(encoding="utf-8"):
                    modified_originals.append(rel)
    unexpected = [x for x in modified_originals if x not in allowed_modified]
    if unexpected:
        errors.append(f"unexpected original modifications: {unexpected[:5]} ({len(unexpected)})")

    # MDX 敏感字符
    mdx_bad = []
    for rel, (mode, body, fm, _) in r03_reldata.items():
        if rel.endswith(".mdx"):
            outside = re.sub(r"```.*?```", "", body, flags=re.S)
            if any(ch in outside for ch in "<{}"):
                mdx_bad.append(rel)
    if mdx_bad:
        errors.append(f"MDX sensitive chars in {len(mdx_bad)} .mdx R03 blocks: {mdx_bad[:5]}")

    # R02 原位深化 355 篇（以及同类 182 篇）整改校验
    r02_rows = [l.split("\t") for l in R02_MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    r02_inplace = [r for r in r02_rows if len(r) >= 7 and r[1] == "inplace"]
    cleanup_report = Path("/tmp/opencode/r02_cleanup_report.json")
    cleanup_fixed = set()
    if cleanup_report.exists():
        cleanup_fixed = set(x["rel"] for x in json.loads(cleanup_report.read_text(encoding="utf-8")).get("rows", []))
    r02_explicit_bad = 0
    r02_fixed_ok = 0
    r02_bad_tag = 0
    r02_no_theme = 0
    r02_theme_dups = collections.Counter()
    for r in r02_inplace:
        rel, wrong = r[5], r[3].lower()
        pm = PATH_BATCH_RE.search(rel)
        explicit_diff = bool(pm) and f"{pm.group(1).lower()}-{pm.group(2)}" != wrong
        if explicit_diff:
            r02_explicit_bad += 1
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        m = FM_RE.match(txt)
        fm = yaml.safe_load(m.group(1)) if m else {}
        tags = [str(x).strip().lower() for x in (fm.get("tags") or [])]
        batch_tags = [x for x in tags if BATCH_TAG_RE.match(x)]
        should_fix = rel in cleanup_fixed
        has_marker = MARKER_R02 in txt
        if should_fix:
            if not has_marker:
                r02_no_theme += 1
                continue
            idx = txt.find(MARKER_R02)
            block = txt[idx:]
            if not any(k in block for k in ("I2C", "SPI", "UART", "CAN", "USB", "RS485", "RS-485")):
                r02_no_theme += 1
            if "R02FIX-" not in block:
                r02_no_theme += 1
            para_key = re.sub(r"\s+", "", block.split("本页对象", 1)[1][:250]) if "本页对象" in block else block[:200]
            r02_theme_dups[para_key] += 1
            cb = CLEANUP_BEFORE / rel
            if cb.exists() and MARKER_R02 not in cb.read_text(encoding="utf-8"):
                old_txt = cb.read_text(encoding="utf-8")
                om = FM_RE.match(old_txt)
                old_body = old_txt[om.end():] if om else old_txt
                if old_body.lstrip("\n") not in txt:
                    errors.append(f"R02 cleanup lost old body: {rel}")
            pm2 = PATH_BATCH_RE.search(rel)
            if pm2:
                orig = f"{pm2.group(1).lower()}-{pm2.group(2)}"
                if orig == wrong:
                    errors.append(f"same-batch R02 page erroneously got cleanup marker: {rel}")
                elif batch_tags != [orig] or str(fm.get("deepened_batch", "")).lower() != orig or orig not in tags:
                    r02_bad_tag += 1
            else:
                db = str(fm.get("deepened_batch", "")).lower()
                if not db or batch_tags != [db]:
                    r02_bad_tag += 1
            r02_fixed_ok += 1
        else:
            if has_marker:
                errors.append(f"unexpected R02 cleanup marker: {rel}")
            pm2 = PATH_BATCH_RE.search(rel)
            if pm2:
                orig = f"{pm2.group(1).lower()}-{pm2.group(2)}"
                if batch_tags != [orig] and batch_tags != []:
                    # R02 同批次页面应保留原批次标签；若含多个标签视为不一致
                    if len(batch_tags) != 1 or batch_tags[0] != wrong:
                        r02_bad_tag += 1
    if r02_explicit_bad != 355:
        errors.append(f"R02 explicit path mismatch count {r02_explicit_bad} != 355")
    if r02_fixed_ok != 537:
        errors.append(f"R02 cleanup marker pages {r02_fixed_ok} != 537 (355 explicit + 182 generic)")
    if r02_bad_tag:
        errors.append(f"R02 cleanup tag mismatch pages: {r02_bad_tag}")
    if r02_no_theme:
        errors.append(f"R02 cleanup missing theme adaptation pages: {r02_no_theme}")
    r02_theme_dup_values = sum(1 for v in r02_theme_dups.values() if v > 1)
    if r02_theme_dup_values:
        errors.append(f"R02 cleanup theme paragraphs duplicated: {r02_theme_dup_values}")

    # 新增/改动文件边界：六栏目之外的 r03-* 文件数量应为 0（他分支自己也有 r03-，这里只检查非六栏目不在本清单且不应由 A 修改）
    summary = {
        "rows": len(rows),
        "sections": dict(sec_counts),
        "kinds": dict(kind_counts),
        "modes": dict(mode_counts),
        "section_inplace": {s: sec_mode[(s, "inplace")] for s in SECTIONS},
        "cjk_min": cjk_min,
        "cjk_sum": cjk_sum,
        "cjk_avg": round(cjk_sum / len(rows), 1),
        "unique_paths": len(set(paths)),
        "unique_titles": len(set(titles)),
        "existing_title_conflicts": len(inter),
        "unique_body_hashes": len(body_hashes),
        "links_total": link_count,
        "broken_links": len(broken),
        "cross_section_pages": cross_ok,
        "two_way_deepen": two_way_ok,
        "bus_tag_counts": dict(bus_tag_counts),
        "rf01_c_branch_links": rf01_c_links,
        "quickstart_to_chips": qs_chips,
        "chips_to_quickstart": chips_qs,
        "duplicate_sentence_values": len(dup_sent),
        "duplicate_sentence_extra": sum(v - 1 for v in dup_sent.values()),
        "duplicate_paragraph_values": len(dup_para),
        "unique_heading_patterns": len(heading_patterns),
        "modified_originals": len(modified_originals),
        "allowed_modified_originals": len(allowed_modified),
        "r02_explicit_path_mismatch": r02_explicit_bad,
        "r02_cleanup_marker_pages": r02_fixed_ok,
        "r02_cleanup_bad_tag_pages": r02_bad_tag,
        "r02_cleanup_no_theme_pages": r02_no_theme,
        "r02_cleanup_duplicate_theme_values": r02_theme_dup_values,
        "errors": errors[:80],
        "error_count": len(errors),
        "warnings": warnings,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if broken:
        print("BROKEN SAMPLE", broken[:10])
    if dup_sent:
        print("DUP SENT SAMPLE", list(dup_sent.items())[:5])
    if dup_para:
        print("DUP PARA SAMPLE", list(dup_para.items())[:3])
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
