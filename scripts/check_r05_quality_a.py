#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R05 分支 A 质量自检：反模板重复句/段、标题骨架、5-gram 相似度、事实密度，并与 R04 基线对比。"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
OUT = Path("/tmp/opencode/r05_quality_a.json")
R04_QUALITY = Path("/tmp/opencode/r04_quality_a.json")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
SENT_SPLIT_RE = re.compile(r"[。！？!?]+")
WS_RE = re.compile(r"\s+")
FACT_PATTERNS = [
    re.compile(r"\d+(?:\.\d+)?\s*(?:V|mV|µV|A|mA|µA|uA|W|mW|kW|Ω|kΩ|MΩ|Hz|kHz|MHz|GHz|s|ms|µs|us|ns|°C|%|mAh|Ah|Wh|mm|cm|m\b|pF|nF|µF|uF|mF|H|µH|uH|CPR|rpm|bit|位|通道|LSB|dB|ppm)", re.I),
    re.compile(r"\b(?:ESP_ERR_[A-Z_]+|HAL_[A-Z0-9_]+|PICO_ERROR_[A-Z_]+|NRFX_ERROR_[A-Z_]+|0x[0-9A-Fa-f]{2,})\b"),
    re.compile(r"\b(?:STM32[A-Z0-9]*|ESP32[A-Z0-9-]*|RP2040|RP2350|nRF52[0-9]*|ATmega[0-9]*|STC8[A-Z0-9]*|MSP430[A-Z0-9]*|BQ[0-9]+[A-Z0-9]*|TP4056|DW01A|DRV[0-9]+[A-Z0-9]*|TB6612[A-Z0-9]*|A4988|TMC2209|ADS1115|MCP4725|INA[0-9]+[A-Z0-9]*|MAX[0-9]+[A-Z0-9]*|HX711|ACS712|AMS1117|LM2596|MP1584|MT3608|TPS[0-9]+[A-Z0-9]*|L298N)\b", re.I),
    re.compile(r"\b[A-Z][A-Z0-9_]{2,}\b"),
]
FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_RE = re.compile(r"`[^`\n]*`")


def strip_fm(text):
    m = FM_RE.match(text)
    return (text[m.end():], m.group(1)) if m else (text, "")


def clean_lines(text):
    text = FENCE_RE.sub("\n", text)
    text = INLINE_RE.sub("", text)
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            out.append("")
            continue
        if s.startswith("|") or s.startswith("#"):
            continue
        if re.match(r"^([-*+]\s|\d+[.、)]\s|>\s?)", s):
            continue
        out.append(s)
    return "\n".join(out)


def extract_units(body):
    paras, sents = [], []
    for block in re.split(r"\n\s*\n", body):
        block = WS_RE.sub(" ", block).strip()
        if not block:
            continue
        if len(block) >= 80:
            paras.append(block)
        for s in SENT_SPLIT_RE.split(block):
            s = s.strip()
            if len(s) >= 18:
                sents.append(s)
    return paras, sents


def fact_tokens(text):
    toks = set()
    for pat in FACT_PATTERNS:
        for m in pat.finditer(text):
            t = m.group(0).strip()
            if len(t) >= 2:
                toks.add(t)
    return toks


def load_rows(manifest):
    return [l.split("\t") for l in manifest.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]


def effective_body(rel, body, round_tag):
    if not any(part.startswith(("r0" + round_tag[-1] + "-")) for part in Path(rel).parts):
        marker = f"## 第 2 层 {round_tag} 深化说明"
        idx = body.rfind(marker)
        if idx >= 0:
            body = body[idx:].split("\n", 1)[1].lstrip("\n")
    return body


def analyze(rows, round_tag):
    files = []
    sent = Counter()
    para = Counter()
    skel = Counter()
    facts = []
    body_cache = {}
    for r in rows:
        rel = r[5]
        p = DOCS / rel
        if not p.exists():
            continue
        body, _ = strip_fm(p.read_text(encoding="utf-8", errors="replace"))
        body = effective_body(rel, body, round_tag)
        files.append(rel)
        cleaned = clean_lines(body)
        ps, ss = extract_units(cleaned)
        seen_p, seen_s = set(), set()
        for x in ps:
            if x not in seen_p:
                seen_p.add(x)
                if len(x) >= 80:
                    para[x] += 1
        for x in ss:
            if x not in seen_s:
                seen_s.add(x)
                sent[x] += 1
        headings = tuple(re.sub(r"\d+", "N", h.strip()) for h in re.findall(r"(?m)^#{2,4}\s+(.+?)\s*$", body))
        skel[headings] += 1
        facts.append(len(fact_tokens(body)))
        body_cache[rel] = cleaned
    sample_files = sorted(body_cache)[::max(1, len(body_cache) // 60)][:60]
    grams = {}
    for rel in sample_files:
        txt = WS_RE.sub(" ", re.sub(r"R0[1-5][-A-Z0-9_]*|《[^》]*》", "", body_cache[rel]))
        grams[rel] = {txt[i:i + 5] for i in range(max(0, len(txt) - 4))}
    sims = []
    for i in range(len(sample_files)):
        a = grams[sample_files[i]]
        if not a:
            continue
        for j in range(i + 1, len(sample_files)):
            b = grams[sample_files[j]]
            if not b:
                continue
            sims.append(len(a & b) / len(a | b))
    sims.sort()
    top = max(skel.items(), key=lambda kv: kv[1]) if skel else ((), [])
    total_cjk = 0
    for r in rows:
        p = DOCS / r[5]
        if p.exists():
            b, _ = strip_fm(p.read_text(encoding="utf-8", errors="replace"))
            total_cjk += len(CJK_RE.findall(effective_body(r[5], b, round_tag)))
    return {
        "files": len(files),
        "total_cjk": total_cjk,
        "fact_density_min": min(facts) if facts else 0,
        "fact_density_avg": round(sum(facts) / len(facts), 2) if facts else 0,
        "fact_density_median": sorted(facts)[len(facts) // 2] if facts else 0,
        "duplicate_sentences_2plus": sum(1 for v in sent.values() if v >= 2),
        "duplicate_paragraphs_80_2plus": sum(1 for v in para.values() if v >= 2),
        "duplicate_paragraphs_2plus": sum(1 for v in para.values() if v >= 2),
        "skeleton_distinct": len(skel),
        "skeleton_top_share": round(top[1] / max(1, len(files)), 4),
        "similarity_sample_pairs": len(sims),
        "similarity_mean": round(sum(sims) / len(sims), 4) if sims else 0,
        "similarity_median": round(sims[len(sims) // 2], 4) if sims else 0,
        "similarity_max": round(sims[-1], 4) if sims else 0,
    }


def main():
    r05_rows = load_rows(ROOT / "docs/分支A-软硬件wiki路径清单（第2层·R05）.txt")
    r04_rows = load_rows(ROOT / "docs/分支A-软硬件wiki路径清单（第2层·R04）.txt")
    r05 = analyze(r05_rows, "R05")
    if R04_QUALITY.exists():
        base = json.loads(R04_QUALITY.read_text(encoding="utf-8"))
        r04 = base["reports"]["R04_A"]
        r04_source = "r04_quality_a.json"
    else:
        r04 = analyze(r04_rows, "R04")
        r04_source = "recomputed"
    rep = {"R05_A": r05, "R04_A_baseline": r04, "r04_source": r04_source}
    errors = []
    if r05["duplicate_sentences_2plus"]:
        errors.append(f"R05 duplicate sentences {r05['duplicate_sentences_2plus']}")
    if r05["duplicate_paragraphs_80_2plus"]:
        errors.append(f"R05 duplicate paragraphs {r05['duplicate_paragraphs_80_2plus']}")
    if r05["fact_density_min"] < 8:
        errors.append(f"R05 fact density min {r05['fact_density_min']}")
    if r05["fact_density_avg"] < r04["fact_density_avg"]:
        errors.append(f"R05 fact density avg {r05['fact_density_avg']} < R04 {r04['fact_density_avg']}")
    if r05["fact_density_min"] < r04["fact_density_min"]:
        errors.append(f"R05 fact density min {r05['fact_density_min']} < R04 {r04['fact_density_min']}")
    if r05["similarity_mean"] >= r04["similarity_mean"]:
        errors.append(f"R05 similarity mean {r05['similarity_mean']} >= R04 {r04['similarity_mean']}")
    if r05["similarity_max"] >= r04["similarity_max"]:
        errors.append(f"R05 similarity max {r05['similarity_max']} >= R04 {r04['similarity_max']}")
    if r05["similarity_max"] >= 0.85:
        errors.append(f"R05 similarity max too high {r05['similarity_max']}")
    if r05["skeleton_top_share"] > r04["skeleton_top_share"] + 0.001:
        errors.append(f"R05 skeleton top share {r05['skeleton_top_share']} > R04 {r04['skeleton_top_share']}")
    out = {"ok": not errors, "reports": rep, "errors": errors}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
