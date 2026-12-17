#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R02 分支 A 全量校验：配额、frontmatter、字数、链接、双向互链、反模板与原文保留。"""
from __future__ import annotations

import collections
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_data as D

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R02）.txt"
BACKUP = Path("/tmp/opencode/r02_originals_backup")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]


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
        if sum(sec_mode[(sec, m)] for m in ("new", "extra_deepen", "inplace") if m == "new") != 0:
            pass
    # batch counts / splits from manifest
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
    # global path conflicts with existing docs (outside r02)
    all_docs = []
    for dp, dns, fns in __import__("os").walk(DOCS):
        for f in fns:
            if f.endswith((".md", ".mdx")):
                all_docs.append(str(Path(dp, f).relative_to(DOCS)))
    all_docs_set = set(all_docs)
    for p in paths:
        if p not in all_docs_set:
            errors.append(f"missing file {p}")
    # all internal links
    route_map = {}
    for p in all_docs:
        noext = p[:-3] if p.endswith(".md") else p[:-4]
        if noext.endswith("/index"):
            route_map["/docs/" + noext[:-6]] = p
            route_map["/docs/" + noext[:-6] + "/"] = p
        else:
            route_map["/docs/" + noext] = p

    cjk_min = 10**9
    cjk_sum = 0
    body_hashes = set()
    title_seen = set()
    sent = collections.Counter()
    para = collections.Counter()
    heading_patterns = collections.Counter()
    cross_ok = 0
    link_count = 0
    broken = []
    r02_by_rel = {}
    anchor_links = {}
    backlinks_found = collections.Counter()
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
            idx = body.rfind("## 第 2 层 R02 深化说明")
            if idx < 0:
                errors.append(f"{rel}: missing R02 deepen block")
                r02body = ""
            else:
                r02body = body[idx:]
            # old body preservation check against backup
            bfile = BACKUP / rel
            if not bfile.exists():
                errors.append(f"{rel}: backup missing")
            else:
                old = bfile.read_text(encoding="utf-8")
                om = FM_RE.match(old)
                old_body = old[om.end():] if om else old
                if old_body.lstrip("\n") not in body:
                    errors.append(f"{rel}: old body not preserved")
            if "第 2 层 R01 深化说明" in (BACKUP / rel).read_text(encoding="utf-8") and "第 2 层 R01 深化说明" not in body:
                errors.append(f"{rel}: R01 deepen block lost")
        else:
            r02body = body
        if fm.get("round") != "R02":
            errors.append(f"{rel}: round != R02 ({fm.get('round')})")
        if str(fm.get("verified_at")) != D.UPDATED:
            errors.append(f"{rel}: verified_at {fm.get('verified_at')}")
        if fm.get("category") is None:
            errors.append(f"{rel}: missing category")
        tags = fm.get("tags") or []
        if "round/r02" not in tags:
            errors.append(f"{rel}: missing tag round/r02")
        if not fm.get("sources"):
            errors.append(f"{rel}: missing sources")
        if kind == "deepen" and fm.get("deepened_in") != "第2层R02":
            errors.append(f"{rel}: deepened_in != 第2层R02 ({fm.get('deepened_in')})")
        if fm.get("title") != title:
            errors.append(f"{rel}: title mismatch {fm.get('title')} vs {title}")
        c = cjk(r02body)
        if c < 2000:
            errors.append(f"{rel}: cjk {c} < 2000")
        cjk_min = min(cjk_min, c)
        cjk_sum += c
        if int(cjk_manifest) < 2000:
            errors.append(f"{rel}: manifest cjk {cjk_manifest} < 2000")
        # numbered points
        pts = re.findall(r"^##\s+知识点\s+(\d+)：", r02body, flags=re.M)
        if len(pts) < 6:
            errors.append(f"{rel}: numbered points {len(pts)} < 6")
        elif [int(x) for x in pts[:7]] != list(range(1, 8)):
            errors.append(f"{rel}: numbered points not 1..7 in R02 body: {pts[:9]}")
        # code block language tag
        fences = re.findall(r"^```([^\n]*)", r02body, flags=re.M)
        if len(fences) < 2 or any(not f.strip() for f in fences[::2]):
            errors.append(f"{rel}: code fence language missing/open count {fences[:6]}")
        if "| " not in r02body or "| --- |" not in r02body:
            errors.append(f"{rel}: missing markdown table")
        # headings unique pattern
        heads = re.findall(r"^##\s+知识点\s+\d+：(.*)$", r02body, flags=re.M)
        if heads:
            heading_patterns["|".join(heads)] += 1
        # body hash: use r02body (for inplace only new block)
        h = hashlib.sha256(r02body.encode()).hexdigest()
        if h in body_hashes:
            errors.append(f"{rel}: duplicate R02 body hash")
        body_hashes.add(h)
        # links
        cross_sec_count = 0
        for mm in LINK_RE.finditer(r02body):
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
                if rel in paths and target.startswith("/docs/"):
                    pass
                if mode == "extra_deepen" and target.startswith("/docs/"):
                    # record anchor links from this page
                    pass
            else:
                broken.append((rel, target))
        if cross_sec_count < 1:
            errors.append(f"{rel}: no cross-section link")
        else:
            cross_ok += 1
        # backlinks target check
        for mm in LINK_RE.finditer(r02body):
            target = mm.group(3)
            if target.startswith("/docs/"):
                resolved = route_map.get(target.split("#")[0])
                if resolved:
                    backlinks_found[(rel, resolved)] += 1
        # sentences / paragraphs for anti-template
        b2 = re.sub(r"```.*?```", "", r02body, flags=re.S)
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
        r02_by_rel[rel] = (mode, r02body, fm)

    # two-way deepen links
    two_way_ok = 0
    for r in rows:
        kind, mode, sec, batch, _, rel, title = r
        if mode != "extra_deepen":
            continue
        _, body, fm = r02_by_rel.get(rel, (None, "", {}))
        # anchor link is under 原页互链
        ma = re.search(r"原页互链：\[[^\]]+\]\((/docs/[^)]+)\)", body)
        if not ma:
            errors.append(f"{rel}: missing anchor link")
            continue
        anchor_rel = route_map.get(ma.group(1))
        if not anchor_rel:
            errors.append(f"{rel}: anchor route unresolved {ma.group(1)}")
            continue
        anchor_text = (DOCS / anchor_rel).read_text(encoding="utf-8")
        route = "/docs/" + re.sub(r"\.(md|mdx)$", "", rel)
        if route not in anchor_text:
            errors.append(f"{rel}: anchor {anchor_rel} missing backlink {route}")
            continue
        two_way_ok += 1

    # duplicates
    dup_sent = {k: v for k, v in sent.items() if v > 1}
    dup_para = {k: v for k, v in para.items() if v > 1}
    if dup_sent:
        errors.append(f"duplicate sentences: {len(dup_sent)} values, extra {sum(v - 1 for v in dup_sent.values())}")
    if dup_para:
        errors.append(f"duplicate paragraphs: {len(dup_para)} values")
    # heading skeleton exact duplicates (same obj-specific headings shouldn't collide)
    dup_heads = {k: v for k, v in heading_patterns.items() if v > 1}
    if dup_heads:
        errors.append(f"duplicate heading patterns: {len(dup_heads)}")
    # backup originals changed unexpectedly?
    modified_originals = []
    if BACKUP.exists():
        for dp, dns, fns in __import__("os").walk(BACKUP):
            for f in fns:
                if f == ".ready":
                    continue
                b = Path(dp, f)
                rel = str(b.relative_to(BACKUP))
                orig = DOCS / rel
                if not orig.exists() or orig.read_text(encoding="utf-8") != b.read_text(encoding="utf-8"):
                    modified_originals.append(rel)
    allowed_modified = set(r[5] for r in rows if r[1] == "inplace")
    # plus original anchors with backlinks
    for rel, (mode, body, fm) in r02_by_rel.items():
        if mode == "extra_deepen":
            ma = re.search(r"原页互链：\[[^\]]+\]\((/docs/[^)]+)\)", body)
            if ma and ma.group(1) in route_map:
                allowed_modified.add(route_map[ma.group(1)])
    unexpected = [x for x in modified_originals if x not in allowed_modified]
    if unexpected:
        errors.append(f"unexpected original modifications: {unexpected[:5]} ({len(unexpected)})")
    # MDX-sensitive characters in R02 new block (outside code fences)
    mdx_bad = []
    for rel, (mode, body, fm) in r02_by_rel.items():
        if rel.endswith(".mdx"):
            outside = re.sub(r"```.*?```", "", body, flags=re.S)
            # ignore markdown links? they don't contain < or {; frontmatter excluded
            if any(ch in outside for ch in "<{}"):
                mdx_bad.append(rel)
    if mdx_bad:
        errors.append(f"MDX sensitive chars in {len(mdx_bad)} .mdx R02 blocks: {mdx_bad[:5]}")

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
        "unique_body_hashes": len(body_hashes),
        "links_total": link_count,
        "broken_links": len(broken),
        "cross_section_pages": cross_ok,
        "two_way_deepen": two_way_ok,
        "duplicate_sentence_values": len(dup_sent),
        "duplicate_sentence_extra": sum(v - 1 for v in dup_sent.values()),
        "duplicate_paragraph_values": len(dup_para),
        "unique_heading_patterns": len(heading_patterns),
        "modified_originals": len(modified_originals),
        "errors": errors[:80],
        "error_count": len(errors),
        "warnings": warnings,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if broken:
        print("BROKEN SAMPLE", broken[:10])
    if dup_sent:
        print("DUP SENT SAMPLE", list(dup_sent.items())[:5])
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
