#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R06 分支 A 全量校验：配额、frontmatter、字数、事实密度、链接、双向互链、反模板、数值口径与改动边界。"""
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
import r06_data as D

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R06）.txt"
R05_MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R05）.txt"
BACKUP = Path("/tmp/opencode/r06_originals_backup")
STATS = Path("/tmp/opencode/swhw_r06_stats.json")
OUT = Path("/tmp/opencode/check_swhw_r06.json")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
ALLOWED_VS = {"datasheet", "bench", "calculated"}
TOPIC_TAGS = set(D.TOPICS) | {t for t, _ in D.EXTRA_TOPIC_PATTERNS}

FACT_PATTERNS = [
    re.compile(r"\d+(?:\.\d+)?\s*(?:V|mV|µV|A|mA|µA|uA|W|mW|kW|Ω|kΩ|MΩ|Hz|kHz|MHz|GHz|s|ms|µs|us|ns|°C|%|mAh|Ah|Wh|mm|cm|m\b|km|pF|nF|µF|uF|mF|H|µH|uH|dBm|dBi|dB|bit|bps|Mbps|kbps|fps|ppm|B|KB|MB|字节)", re.I),
    re.compile(r"\b(?:ESP_ERR_[A-Z_]+|HAL_[A-Z0-9_]+|PICO_ERROR_[A-Z_]+|NRFX_ERROR_[A-Z_]+|BLE_ERR_[A-Z_]+|MQTT_ERR_[A-Z_]+|0x[0-9A-Fa-f]{2,}|std::[A-Za-z_:]+)\b"),
    re.compile(r"\b(?:STM32[A-Z0-9]*|ESP32[A-Z0-9-]*|ESP8266|RP2040|RP2350|nRF52[0-9]*|nRF53[0-9]*|nRF54[0-9A-Z]*|ATmega[0-9]*|STC8[A-Z0-9]*|MSP430[A-Z0-9]*|CH32V[0-9]+|GD32[A-Z0-9]*|BL602|BL808|HC32[A-Z0-9]*|Cortex-M[0-9+]*|FreeRTOS|Zephyr|RT-Thread|RTIC|Embassy|NVIC|SysTick|PendSV|HardFault|PLIC|GIC|IWDG|WWDG|LPTIM|Tickless|HSEM|IPC|DMA|MPU|DWT|SWO|ETM|ITM|SMP|RMS|EDF|WCET)\b", re.I),
    re.compile(r"\b[A-Z][A-Z0-9_]{2,}\b"),
]


def parse_fm(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        return yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}, text[m.end():]
    except Exception:
        return {}, text[m.end():]


def route_of(rel):
    return "/docs/" + re.sub(r"\.(md|mdx)$", "", rel).replace("\\", "/")


def cjk(s):
    return len(CJK_RE.findall(s))


def fact_tokens(text):
    toks = set()
    for pat in FACT_PATTERNS:
        for m in pat.finditer(text):
            t = m.group(0).strip()
            if len(t) >= 2:
                toks.add(t)
    return toks


def clean_for_dups(body):
    b = re.sub(r"```.*?```", "", body, flags=re.S)
    b = re.sub(r"^\|.*$", "", b, flags=re.M)
    b = re.sub(r"^#{1,6}\s+.*$", "", b, flags=re.M)
    b = re.sub(r"^- \[ \].*$", "", b, flags=re.M)
    b = re.sub(r"^\d+\. .*$", "", b, flags=re.M)
    b = re.sub(r"^[-*+] .*$", "", b, flags=re.M)
    b = re.sub(r"^>.*$", "", b, flags=re.M)
    return b


def main():
    errors, warnings = [], []
    rows = [l.split("\t") for l in MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    if len(rows) != 6720:
        errors.append(f"manifest rows {len(rows)} != 6720")
    sections = collections.Counter(r[2] for r in rows)
    batches = collections.Counter(r[3] for r in rows)
    modes = collections.Counter(r[1] for r in rows)
    kinds = collections.Counter(r[0] for r in rows)
    sec_mode = collections.Counter((r[2], r[1]) for r in rows)
    for sec, (total, deepen, new) in {
        "hardware": (2140, 650, 1490), "software": (1930, 585, 1345),
        "course": (915, 285, 630), "chips": (510, 162, 348),
        "reference": (610, 184, 426), "quickstart": (615, 164, 451),
    }.items():
        if sections[sec] != total:
            errors.append(f"section {sec} count {sections[sec]} != {total}")
        if sec_mode[(sec, "new")] != new:
            errors.append(f"section {sec} new {sec_mode[(sec, 'new')]} != {new}")
        if sec_mode[(sec, "inplace")] + sec_mode[(sec, "extra_deepen")] != deepen:
            errors.append(f"section {sec} deepen mismatch")
        if sec_mode[(sec, "inplace")] != D.SECTION_INPLACE[sec]:
            errors.append(f"section {sec} inplace {sec_mode[(sec, 'inplace')]} != {D.SECTION_INPLACE[sec]}")
    for b in D.BATCHES:
        code = b["code"]
        if batches[code] != b["total"]:
            errors.append(f"batch {code} total {batches[code]} != {b['total']}")
        bm = collections.Counter(r[1] for r in rows if r[3] == code)
        if bm["new"] != b["new"]:
            errors.append(f"batch {code} new {bm['new']} != {b['new']}")
        if bm["inplace"] + bm["extra_deepen"] != b["deepen"]:
            errors.append(f"batch {code} deepen {bm['inplace'] + bm['extra_deepen']} != {b['deepen']}")
        if bm["inplace"] != D.ALLOC_INPLACE[code]:
            errors.append(f"batch {code} inplace {bm['inplace']} != {D.ALLOC_INPLACE[code]}")
    if modes["new"] != 4690 or modes["extra_deepen"] != 1330 or modes["inplace"] != 700:
        errors.append(f"mode counts {dict(modes)}")
    if kinds["new"] != 4690 or kinds["deepen"] != 2030:
        errors.append(f"kind counts {dict(kinds)}")

    paths = [r[5] for r in rows]
    titles = [r[6] for r in rows]
    if len(set(paths)) != len(paths):
        errors.append("duplicate paths in manifest")
    if len(set(titles)) != len(titles):
        errors.append("duplicate titles in manifest")
    for r in rows:
        rel = r[5]
        if not rel.startswith(tuple(s + "/" for s in SECTIONS)):
            errors.append(f"path outside six sections: {rel}")
        if rel.startswith(("software/rust/", "software/rust-embedded/")):
            errors.append(f"A branch path inside B range: {rel}")
        if r[1] in ("new", "extra_deepen") and not any(part.startswith("r06-") for part in Path(rel).parts[1:]):
            errors.append(f"new page missing r06 dir: {rel}")
        if r[1] == "extra_deepen" and "r06-deepen-" not in rel:
            errors.append(f"extra deepen missing r06-deepen: {rel}")

    all_docs = []
    for dp, dns, fns in os.walk(DOCS):
        dns[:] = sorted(d for d in dns if not d.startswith("."))
        for f in fns:
            if f.endswith((".md", ".mdx")):
                all_docs.append(str(Path(dp, f).relative_to(DOCS)))
    route_map = {}
    for p in all_docs:
        noext = p[:-3] if p.endswith(".md") else p[:-4]
        if noext.endswith("/index"):
            route_map["/docs/" + noext[:-6]] = p
            route_map["/docs/" + noext[:-6] + "/"] = p
        else:
            route_map["/docs/" + noext] = p
    docs_set = set(all_docs)
    inplace_paths = {r[5] for r in rows if r[1] == "inplace"}

    existing_titles = set()
    for p in all_docs:
        parts = Path(p).parts
        if any(x.startswith("r06-") for x in parts):
            continue
        if p in inplace_paths:
            continue
        try:
            with open(DOCS / p, encoding="utf-8", errors="ignore") as fh:
                head = fh.read(4096)
            m = re.search(r"^title:\s*(.+?)\s*$", head, re.M)
            if m:
                t = m.group(1).strip()
                if len(t) >= 2 and t[0] == t[-1] and t[0] in ("'", '"'):
                    t = t[1:-1]
                if t:
                    existing_titles.add(t)
        except Exception:
            pass
    non_inplace_titles = {r[6] for r in rows if r[1] != "inplace"}
    inter = non_inplace_titles & existing_titles
    if inter:
        errors.append(f"title conflicts with existing docs: {len(inter)} sample {list(inter)[:5]}")

    base_batch = {}
    r05_rows = [l.split("\t") for l in R05_MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    for kind, mode, sec, batch, c, rel, title in r05_rows:
        if mode == "inplace":
            base_batch[rel] = batch
        elif mode == "extra_deepen":
            txt = (DOCS / rel).read_text(encoding="utf-8")
            fm, _ = parse_fm(txt)
            df = fm.get("deepened_from")
            if df:
                base_batch[df] = batch

    body_hashes = set()
    sent = collections.Counter()
    para = collections.Counter()
    heading_patterns = collections.Counter()
    fact_min = 10**9
    fact_sum = 0
    fact_hist = []
    cjk_min = 10**9
    cjk_sum = 0
    link_count = 0
    broken = []
    cross_ok = 0
    rf01_c = 0
    qs_chips = 0
    chips_qs = 0
    vs_counts = collections.Counter()
    topic_counts = collections.Counter()
    bench_ids = {}
    bench_pages_ok = 0
    two_way = set()
    modified_expected = set(inplace_paths)
    links_to_platforms = 0
    code_missing_token = 0
    pkey_counts = collections.Counter()

    for r in rows:
        kind, mode, sec, batch, cjk_manifest, rel, title = r
        p = DOCS / rel
        if rel not in docs_set:
            errors.append(f"missing file {rel}")
            continue
        text = p.read_text(encoding="utf-8")
        m = FM_RE.match(text)
        if not m:
            errors.append(f"{rel}: missing frontmatter")
            continue
        try:
            fm = yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}
        except Exception as ex:
            errors.append(f"{rel}: yaml error {ex}")
            continue
        body = text[m.end():]
        if mode == "inplace":
            idx = body.rfind("## 第 2 层 R06 深化说明")
            if idx < 0:
                errors.append(f"{rel}: missing R06 deepen block")
                r06body = ""
            else:
                r06body = body[idx:]
                r06body = r06body.split("\n", 1)[1].lstrip("\n")
            bf = BACKUP / rel
            if not bf.exists():
                errors.append(f"{rel}: backup missing")
            else:
                old = bf.read_text(encoding="utf-8")
                om = FM_RE.match(old)
                old_body = old[om.end():] if om else old
                if old_body.lstrip("\n") not in body:
                    errors.append(f"{rel}: old body not preserved")
                if "第 2 层 R05 深化说明" in old and "第 2 层 R05 深化说明" not in body:
                    errors.append(f"{rel}: R05 block lost")
                if "R05 独立深化页互链" in old and "R05 独立深化页互链" not in body:
                    errors.append(f"{rel}: R05 backlink lost")
                ofm = yaml.load((FM_RE.match(old).group(1) if FM_RE.match(old) else "{}"), Loader=yaml.CSafeLoader) or {}
                if ofm.get("title") and str(ofm["title"]) != title:
                    errors.append(f"{rel}: inplace title changed")
            if base_batch.get(rel) != batch:
                errors.append(f"{rel}: batch {batch} != base batch {base_batch.get(rel)}")
        else:
            r06body = body
            if mode == "extra_deepen":
                anchor = fm.get("deepened_from")
                if not anchor:
                    errors.append(f"{rel}: missing deepened_from")
                else:
                    if base_batch.get(anchor) != batch:
                        errors.append(f"{rel}: anchor {anchor} batch {base_batch.get(anchor)} != {batch}")
                    ap = DOCS / anchor
                    if not ap.exists():
                        errors.append(f"{rel}: anchor missing {anchor}")
                    else:
                        modified_expected.add(anchor)
                        if route_of(rel) in ap.read_text(encoding="utf-8"):
                            two_way.add(rel)
                        else:
                            errors.append(f"{rel}: anchor {anchor} missing backlink")

        if fm.get("round") != "R06":
            errors.append(f"{rel}: round != R06 ({fm.get('round')})")
        if str(fm.get("verified_at")) != D.UPDATED:
            errors.append(f"{rel}: verified_at {fm.get('verified_at')}")
        if fm.get("category") is None:
            errors.append(f"{rel}: missing category")
        if not fm.get("sources"):
            errors.append(f"{rel}: missing sources")
        vs = fm.get("values_source")
        vs_counts[vs] += 1
        if vs not in ALLOWED_VS:
            errors.append(f"{rel}: values_source invalid {vs}")
        tags = [str(x) for x in (fm.get("tags") or [])]
        tags_l = [t.lower() for t in tags]
        if "round/r06" not in tags_l:
            errors.append(f"{rel}: missing tag round/r06")
        if sec not in tags_l:
            errors.append(f"{rel}: missing section tag {sec}")
        if batch.lower() not in tags_l:
            errors.append(f"{rel}: missing batch tag {batch.lower()}")
        if not any(t.startswith("topic/") for t in tags_l):
            errors.append(f"{rel}: missing topic tag")
        if not any(t.startswith("platform/") for t in tags_l):
            errors.append(f"{rel}: missing platform tag")
        for t in TOPIC_TAGS:
            if ("topic/" + t) in tags_l:
                topic_counts[t] += 1
        if kind == "deepen":
            if fm.get("deepened_in") != "第2层R06":
                errors.append(f"{rel}: deepened_in != 第2层R06 ({fm.get('deepened_in')})")
            if str(fm.get("deepened_batch")) != batch:
                errors.append(f"{rel}: deepened_batch {fm.get('deepened_batch')} != {batch}")
            if not fm.get("deepened_from"):
                errors.append(f"{rel}: missing deepened_from")
        if fm.get("title") != title:
            errors.append(f"{rel}: title mismatch {fm.get('title')} vs {title}")
        c = cjk(r06body)
        if c < 2000:
            errors.append(f"{rel}: cjk {c} < 2000")
        if int(cjk_manifest) != c:
            errors.append(f"{rel}: manifest cjk {cjk_manifest} != computed {c}")
        cjk_min = min(cjk_min, c)
        cjk_sum += c
        pts = re.findall(r"^##\s+知识点\s+(\d+)：", r06body, flags=re.M)
        if [int(x) for x in pts] != list(range(1, 8)):
            errors.append(f"{rel}: numbered points {pts[:9]} != 1..7")
        fences = re.findall(r"^```([^\n]*)", r06body, flags=re.M)
        if len(fences) < 4 or len(fences) % 2 != 0 or any(not f.strip() for f in fences[::2]):
            errors.append(f"{rel}: code fences bad {fences[:6]}")
        if "| --- |" not in r06body:
            errors.append(f"{rel}: missing markdown table")
        tbl_block = []
        for _line in r06body.splitlines() + [""]:
            if _line.startswith("|"):
                tbl_block.append(_line)
            else:
                if len(tbl_block) >= 2:
                    _cols = [_ln.count("|") for _ln in tbl_block]
                    if len(set(_cols)) != 1:
                        errors.append(f"{rel}: table column mismatch {_cols[:6]}")
                tbl_block = []
        if "- [ ]" not in r06body:
            errors.append(f"{rel}: missing checklist")
        for fi in range(1, 9):
            if f"| F{fi} " not in r06body:
                errors.append(f"{rel}: missing fact row F{fi}")
                break
        ftoks = fact_tokens(r06body)
        fact_min = min(fact_min, len(ftoks))
        fact_sum += len(ftoks)
        fact_hist.append(len(ftoks))
        if len(ftoks) < 8:
            errors.append(f"{rel}: fact density {len(ftoks)} < 8")
        if vs not in r06body:
            errors.append(f"{rel}: values_source not explained in body")
        heads = re.findall(r"^##\s+知识点\s+\d+：(.*)$", r06body, flags=re.M)
        heading_patterns["|".join(heads)] += 1
        h = hashlib.sha256(r06body.encode()).hexdigest()
        if h in body_hashes:
            errors.append(f"{rel}: duplicate R06 body hash")
        body_hashes.add(h)
        if fm.get("bench_review"):
            bid = str(fm["bench_review"])
            if bid in bench_ids:
                errors.append(f"{rel}: duplicate bench_review {bid}")
            bench_ids[bid] = rel
            required = ["仪器/型号", "环境条件", "激励与接线", "计算/手册期望", "台架复核读数", "误差/判定", "口径说明"]
            if any(k not in r06body for k in required) or bid not in r06body:
                errors.append(f"{rel}: bench record incomplete {bid}")
            else:
                bench_pages_ok += 1
        pkey_tags = [t.split("/", 1)[1] for t in tags if t.startswith("platform/")]
        pkey = pkey_tags[-1] if pkey_tags else ""
        pkey_counts[pkey] += 1
        code_blocks = re.findall(r"```[^\n]*\n(.*?)```", r06body, flags=re.S)
        code_txt = "\n".join(code_blocks)
        if pkey in D.PROFILES:
            toks = []
            for t in D.PROFILES[pkey]["topics"].values():
                toks += t["regs"] + t["apis"] + t["pins"]
            if not any(tok in code_txt for tok in toks):
                code_missing_token += 1
                errors.append(f"{rel}: code block lacks profile token for {pkey}")
        else:
            errors.append(f"{rel}: unknown pkey {pkey}")
        cross_sec = 0
        for mm in LINK_RE.finditer(r06body):
            target = mm.group(3)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_count += 1
            tpath = target.split("#")[0]
            resolved = route_map.get(tpath)
            if not resolved:
                broken.append((rel, target))
                continue
            target_sec = resolved.split("/")[0]
            if target_sec in SECTIONS and target_sec != sec:
                cross_sec += 1
            if resolved.startswith("cheatsheets/platforms/") or tpath.startswith("/docs/cheatsheets/platforms/"):
                links_to_platforms += 1
        if cross_sec < 1:
            errors.append(f"{rel}: no cross-section link")
        else:
            cross_ok += 1
        if batch == "RF-01":
            if "/docs/cheatsheets/platforms/" not in r06body:
                errors.append(f"{rel}: RF-01 missing C branch platform link")
            else:
                rf01_c += 1
        if sec == "quickstart" and "chips/" in r06body:
            qs_chips += 1
        elif sec == "quickstart":
            errors.append(f"{rel}: quickstart missing chips link")
        if sec == "chips" and "quickstart/" in r06body:
            chips_qs += 1
        elif sec == "chips":
            errors.append(f"{rel}: chips missing quickstart link")
        b2 = clean_for_dups(r06body)
        for s in re.split(r"(?<=[。！？])", b2):
            s = re.sub(r"\s+", "", s).strip()
            if len(s) >= 18:
                sent[s] += 1
        for pp in re.split(r"\n\s*\n", b2):
            pp = re.sub(r"\s+", "", pp)
            if len(pp) >= 50:
                para[pp] += 1
        if rel.endswith(".mdx"):
            outside = re.sub(r"```.*?```", "", r06body, flags=re.S)
            if any(ch in outside for ch in "<{}"):
                errors.append(f"{rel}: MDX sensitive char in R06 block")

    dup_sent = {k: v for k, v in sent.items() if v > 1}
    dup_para = {k: v for k, v in para.items() if v > 1}
    if dup_sent:
        errors.append(f"duplicate sentences: {len(dup_sent)} values extra {sum(v-1 for v in dup_sent.values())}")
    if dup_para:
        errors.append(f"duplicate paragraphs: {len(dup_para)} values")
    dup_heads = {k: v for k, v in heading_patterns.items() if v > 1}
    if dup_heads:
        errors.append(f"duplicate heading patterns: {len(dup_heads)}")
    if len(bench_ids) != 200 or bench_pages_ok != 200:
        errors.append(f"bench records {len(bench_ids)} / ok {bench_pages_ok} != 200")
    if len(two_way) != 1330:
        errors.append(f"two-way deepen {len(two_way)} != 1330")

    modified_originals = []
    if not BACKUP.exists():
        errors.append("backup missing")
    else:
        for dp, dns, fns in os.walk(BACKUP):
            for f in fns:
                if f == ".ready":
                    continue
                b = Path(dp, f)
                rel = str(b.relative_to(BACKUP))
                orig = DOCS / rel
                if not orig.exists():
                    errors.append(f"original deleted: {rel}")
                    continue
                if orig.read_text(encoding="utf-8") != b.read_text(encoding="utf-8"):
                    modified_originals.append(rel)
        unexpected = [x for x in modified_originals if x not in modified_expected]
        if unexpected:
            errors.append(f"unexpected modified originals: {unexpected[:5]} ({len(unexpected)})")
        missing_mod = [x for x in modified_expected if x not in modified_originals]
        if missing_mod:
            errors.append(f"expected modified originals not modified: {missing_mod[:5]} ({len(missing_mod)})")
    if len(modified_originals) != 2030:
        errors.append(f"modified originals {len(modified_originals)} != 2030")
    r06_files = []
    for sec in SECTIONS:
        base = DOCS / sec
        for p in base.rglob("*"):
            if not p.is_file() or p.suffix not in (".md", ".mdx") or p.name.startswith("index."):
                continue
            relp = p.relative_to(DOCS)
            if relp.parts[0] == "software" and len(relp.parts) > 1 and relp.parts[1] in ("rust", "rust-embedded"):
                continue
            if any(part.startswith("r06-") for part in relp.parts[1:]):
                r06_files.append(str(relp))
    if len(r06_files) != 6020:
        errors.append(f"r06 new files {len(r06_files)} != 6020")
    manifest_new = {r[5] for r in rows if r[1] in ("new", "extra_deepen")}
    extra_r06 = set(r06_files) - manifest_new
    if extra_r06:
        errors.append(f"unexpected extra r06 files outside manifest: {len(extra_r06)} sample {list(extra_r06)[:5]}")
    missing_new = manifest_new - set(r06_files)
    if missing_new:
        errors.append(f"manifest new files missing on disk: {len(missing_new)}")

    # 边界：A 分支 r06 文件仅允许位于六栏目内；B/C/D 分支合法路径单独统计
    branch_b_r06 = branch_c_r06 = branch_d_r06 = 0
    for dp, dns, fns in os.walk(DOCS):
        for f in fns:
            if not f.endswith((".md", ".mdx")):
                continue
            rel = Path(dp, f).relative_to(DOCS).as_posix()
            top = rel.split("/")[0]
            if not ("/r06-" in "/" + rel or rel.split("/")[-1].startswith("r06-")):
                continue
            if top in SECTIONS:
                if top == "software" and rel.startswith(("software/rust/", "software/rust-embedded/")):
                    branch_b_r06 += 1
                continue
            if top == "cheatsheets" and rel.startswith("cheatsheets/platforms/"):
                branch_c_r06 += 1
                continue
            if top == "ai-coding":
                branch_d_r06 += 1
                continue
            errors.append(f"r06 file outside six sections: {rel}")
    subject_r06 = 0
    for dp, dns, fns in os.walk(DOCS / "subjects"):
        for f in fns:
            if f.endswith((".md", ".mdx")) and "r06-" in Path(dp, f).name:
                subject_r06 += 1
    if subject_r06:
        errors.append(f"r06 files in subjects: {subject_r06}")

    summary = {
        "rows": len(rows),
        "sections": dict(sections),
        "kinds": dict(kinds),
        "modes": dict(modes),
        "section_inplace": {s: sec_mode[(s, "inplace")] for s in SECTIONS},
        "cjk_min": cjk_min,
        "cjk_sum": cjk_sum,
        "cjk_avg": round(cjk_sum / max(1, len(rows)), 1),
        "fact_density_min": fact_min,
        "fact_density_avg": round(fact_sum / max(1, len(rows)), 1),
        "fact_density_median": sorted(fact_hist)[len(fact_hist)//2] if fact_hist else 0,
        "unique_paths": len(set(paths)),
        "unique_titles": len(set(titles)),
        "unique_body_hashes": len(body_hashes),
        "existing_title_conflicts": len(inter),
        "values_source": dict(vs_counts),
        "topic_tags": dict(topic_counts),
        "pkey_distribution": dict(pkey_counts),
        "links_total": link_count,
        "broken_links": len(broken),
        "cross_section_pages": cross_ok,
        "two_way_deepen": len(two_way),
        "rf01_c_branch_links": rf01_c,
        "quickstart_to_chips": qs_chips,
        "chips_to_quickstart": chips_qs,
        "duplicate_sentence_values": len(dup_sent),
        "duplicate_sentence_extra": sum(v - 1 for v in dup_sent.values()),
        "duplicate_paragraph_values": len(dup_para),
        "unique_heading_patterns": len(heading_patterns),
        "heading_top_share": round(max(heading_patterns.values()) / max(1, len(rows)), 4) if heading_patterns else 0,
        "bench_records": len(bench_ids),
        "bench_pages_ok": bench_pages_ok,
        "modified_originals": len(modified_originals),
        "expected_modified_originals": len(modified_expected),
        "r06_new_files": len(r06_files),
        "code_missing_profile_token": code_missing_token,
        "branch_b_r06_files": branch_b_r06,
        "branch_c_r06_files": branch_c_r06,
        "branch_d_r06_files": branch_d_r06,
        "subject_r06_files": subject_r06,
        "errors": errors[:120],
        "error_count": len(errors),
        "warnings": warnings,
    }
    OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if broken:
        print("BROKEN SAMPLE", broken[:10])
    if dup_sent:
        print("DUP SENT SAMPLE", list(dup_sent.items())[:3])
    if dup_para:
        print("DUP PARA SAMPLE", list(dup_para.items())[:2])
    if dup_heads:
        print("DUP HEAD SAMPLE", list(dup_heads.items())[:3])
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
