#!/usr/bin/env python3
"""E27 反模板质量门禁：全量检测 R04 正文重复句 / 重复段（≥120 字段落跨 ≥3 页失败）、
正文 SHA/标题/路径唯一、空壳/占位检测、同骨架比例与相似度抽样，并输出与 R01 抽样基线对比。
覆盖 A（6,720，原位深化仅取 R04 新增块）、B（820）、D（存在时）；C 速查表另行统计重复要点/骨架。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_r01_content import strip_frontmatter, strip_fences

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_RE = re.compile(r"`[^`\n]*`")
SENT_SPLIT_RE = re.compile(r"[。！？!?]+")
WS_RE = re.compile(r"\s+")
FACT_RE = re.compile(
    r"0x[0-9A-Fa-f]+|\b(?:ADC|DAC|PWM|LEDC|MCPWM|HRTIM|TIM\d+|LDO|BUCK|BOOST|BMS|OCV|PID|FOC|SVPWM|SAADC|IIO|SPI|I2C|UART|CAN|GPIO)"
    r"|\b[A-Z]{2,}[0-9][A-Z0-9-]{1,}\b|\d+(?:\.\d+)?\s*(?:mV|µV|V|mA|µA|A|mW|W|kHz|MHz|Hz|ns|µs|us|ms|s|kΩ|Ω|mAh|°C|%|bit|ksps|Msps|F|µF|nF|pF|µH|uH|mH|rpm|CPR|LSB|dB)"
    r"|https?://[^\s)]+|--[a-z][a-z0-9-]+|\bF[1-8]\b|事实\s*\d+|事实核对|关键依据|可核验要点|规则摘要"
)


def list_md(root, rel):
    base = os.path.join(root, rel)
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and not d.startswith("_"))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            out.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    return sorted(out)


def collect_r04_a(docs):
    files = []
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        base = os.path.join(docs, col)
        for dp, dns, fns in os.walk(base):
            dns[:] = sorted(d for d in dns if not d.startswith("."))
            for f in sorted(fns):
                if not EXT_RE.search(f) or f.startswith("."):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                text = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read()
                fm, body = strip_frontmatter(text)
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                if top.startswith("r04-") or str(fm.get("deepened_in") or "") == "第2层R04" or str(fm.get("round") or "").upper() == "R04":
                    files.append(rel)
    return files


def collect_r04_b(docs):
    out = []
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r04-") and not base.startswith("index."):
            out.append(rel)
    return out


def collect_r04_d(docs):
    out = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r04-") or re.search(r"(?m)^round:\s*['\"]?R04['\"]?\s*$", head) or "deepened_in_r04" in head or "round/r04" in head or "第2层R04" in head:
                out.append(rel)
    return out


def effective_body(rel, body, branch):
    if branch == "A":
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        if not top.startswith("r04-"):
            m = re.search(r"(?m)^##\s*第 2 层 R04 深化说明\s*$", body)
            if m:
                body = body[m.start():]
    elif branch == "D":
        if not os.path.basename(rel).startswith("r04-"):
            m = re.search(r"(?m)^##\s*第\s*2\s*层\s*R04", body)
            if m:
                body = body[m.start():]
    return body


def clean_lines(text, keep_quotes=False):
    """去掉代码围栏、表格、标题、列表/步骤/清单行，返回正文段落文本。"""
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
        if re.match(r"^([-*+]\s|\d+[.、)]\s|>\s?)", s) and not (keep_quotes and s.startswith(">")):
            continue
        out.append(s)
    return "\n".join(out)


def extract_units(body):
    paras = []
    sents = []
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


def analyze(files, docs, branch, label):
    sha_map, title_map = defaultdict(list), defaultdict(list)
    para_map = defaultdict(lambda: [0, ""])
    sent_map = defaultdict(lambda: [0, ""])
    skeletons = defaultdict(list)
    total_cjk = 0
    min_cjk = 10**9
    fact_counts = []
    values_sources = Counter()
    empty = []
    placeholder = []
    skeletons_paths = []
    body_cache = {}
    for rel in files:
        text = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read()
        fm, body = strip_frontmatter(text)
        body = effective_body(rel, body, branch)
        total_cjk += len(CJK_RE.findall(body))
        min_cjk = min(min_cjk, len(CJK_RE.findall(body)))
        sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
        sha_map[sha].append(rel)
        title = str(fm.get("title") or "")
        title_map[title].append(rel)
        fact_counts.append(len(FACT_RE.findall(body)))
        vs = str(fm.get("values_source") or "").strip().lower()
        if vs:
            values_sources[vs] += 1
        if len(CJK_RE.findall(body)) < 200:
            empty.append(rel)
        if re.search(r"\bTODO\b|待补充|待填写|占位页|placeholder\s+page", title, re.I):
            placeholder.append(rel)
        cleaned = clean_lines(body)
        paras, sents = extract_units(cleaned)
        seen_p, seen_s = set(), set()
        for p in paras:
            if p in seen_p:
                continue
            seen_p.add(p)
            if len(p) >= 80:
                para_map[p][0] += 1
                if not para_map[p][1]:
                    para_map[p][1] = rel
        for s in sents:
            if s in seen_s:
                continue
            seen_s.add(s)
            sent_map[s][0] += 1
            if not sent_map[s][1]:
                sent_map[s][1] = rel
        headings = tuple(re.sub(r"\d+", "N", h.strip()) for h in re.findall(r"(?m)^#{2,4}\s+(.+?)\s*$", body))
        skeletons[headings].append(rel)
        body_cache[rel] = cleaned
    dup_para_3 = {p: v for p, v in para_map.items() if v[0] >= 3}
    dup_para_2 = {p: v for p, v in para_map.items() if v[0] == 2}
    dup_para_80_2 = {p: v for p, v in para_map.items() if len(p) >= 80 and v[0] >= 2}
    dup_para_120_3 = {p: v for p, v in para_map.items() if len(p) >= 120 and v[0] >= 3}
    dup_sent_2 = {s: v for s, v in sent_map.items() if v[0] >= 2}
    dup_sent_3 = {s: v for s, v in sent_map.items() if v[0] >= 3}
    total_sents = len(sent_map)
    total_paras = len(para_map)
    max_skel = max(skeletons.items(), key=lambda kv: len(kv[1])) if skeletons else ((), [])
    # 5-gram Jaccard 抽样（60 页，确定性）
    sample_files = sorted(body_cache)[::max(1, len(body_cache) // 60)][:60]
    grams = {}
    for rel in sample_files:
        txt = WS_RE.sub(" ", re.sub(r"R0[123][-A-Z0-9_]*|《[^》]*》", "", body_cache[rel]))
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
    sim = {"pairs": len(sims), "mean": round(sum(sims) / len(sims), 4) if sims else 0,
           "median": round(sims[len(sims) // 2], 4) if sims else 0,
           "max": round(sims[-1], 4) if sims else 0}
    return {
        "label": label,
        "files": len(files),
        "total_cjk": total_cjk,
        "min_cjk": min_cjk if files else 0,
        "path_unique": len(set(files)) == len(files),
        "sha_duplicates": len([v for v in sha_map.values() if len(v) > 1]),
        "title_duplicates": len([v for v in title_map.values() if len(v) > 1]),
        "empty_shell": len(empty),
        "placeholder": len(placeholder),
        "unique_sentences": total_sents,
        "unique_paragraphs": total_paras,
        "duplicate_sentences_2plus": len(dup_sent_2),
        "duplicate_sentences_3plus": len(dup_sent_3),
        "duplicate_sentence_ratio": round(len(dup_sent_2) / max(1, total_sents), 6),
        "duplicate_paragraphs_2plus": len(dup_para_2),
        "duplicate_paragraphs_3plus": len(dup_para_3),
        "duplicate_paragraphs_80_2plus": len(dup_para_80_2),
        "duplicate_paragraphs_120_3plus": len(dup_para_120_3),
        "duplicate_paragraphs_80_samples": [{"text": p[:160], "pages": v[0], "first": v[1]} for p, v in sorted(dup_para_80_2.items(), key=lambda kv: -kv[1][0])[:5]],
        "duplicate_paragraph_samples": [{"text": p[:160], "pages": v[0], "first": v[1]} for p, v in sorted(dup_para_3.items(), key=lambda kv: -kv[1][0])[:5]],
        "duplicate_sentence_samples": [{"text": s[:180], "pages": v[0], "first": v[1]} for s, v in sorted(dup_sent_2.items(), key=lambda kv: -kv[1][0])[:5]],
        "skeleton_distinct": len(skeletons),
        "skeleton_top_share": round(len(max_skel[1]) / max(1, len(files)), 4),
        "skeleton_top_count": len(max_skel[1]),
        "similarity_sample": sim,
        "fact_density": {
            "avg": round(sum(fact_counts) / max(1, len(fact_counts)), 2) if fact_counts else 0,
            "min": min(fact_counts) if fact_counts else 0,
            "max": max(fact_counts) if fact_counts else 0,
            "total": sum(fact_counts),
            "per_1k_cjk": round(sum(fact_counts) / max(1, total_cjk) * 1000, 2),
        },
        "values_source": dict(values_sources),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    a_r04 = collect_r04_a(docs)
    b_r04 = collect_r04_b(docs)
    d_r04 = collect_r04_d(docs)
    # R02 baseline collectors
    a_r02 = []
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        for rel in list_md(docs, col):
            if rel.startswith(("software/rust/", "software/rust-embedded/")):
                continue
            parts = rel.split("/")
            top = parts[1] if len(parts) > 2 else ""
            if top.startswith("r02-"):
                a_r02.append(rel)
            else:
                head = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read(2000)
                if "deepened_in: 第2层R02" in head or "round: R02" in head:
                    a_r02.append(rel)
    b_r02 = [r for r in list_md(docs, "software/rust") if os.path.basename(r).startswith("r02-") and not os.path.basename(r).startswith("index.")]
    d_r02 = collect_r04_d(docs)  # placeholder overridden below
    d_r02 = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r02-") or "deepened_in_r02" in head or re.search(r"(?m)^round:\s*['\"]?R02['\"]?\s*$", head) or "round/r02" in head:
                d_r02.append(rel)
    reports = {
        "A_R04": analyze(a_r04, docs, "A", "A 软硬件 wiki R04"),
        "B_R04": analyze(b_r04, docs, "B", "B Rust 教程 R04"),
        "D_R04": analyze(d_r04, docs, "D", "D AI 辅助开发 R04"),
    }
    # R03 baseline collectors (for comparison)
    a_r03 = []
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        base = os.path.join(docs, col)
        for dp, dns, fns in os.walk(base):
            dns[:] = sorted(d for d in dns if not d.startswith("."))
            for f in sorted(fns):
                if not EXT_RE.search(f) or f.startswith("."):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(2500)
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                if top.startswith("r03-") or "deepened_in: 第2层R03" in head or re.search(r"(?m)^round:\s*['\"]?R03['\"]?\s*$", head):
                    a_r03.append(rel)
    b_r03 = [r for r in list_md(docs, "software/rust") if os.path.basename(r).startswith("r03-") and not os.path.basename(r).startswith("index.")]
    d_r03 = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r03-") or "deepened_in_r03" in head or re.search(r"(?m)^round:\s*['\"]?R03['\"]?\s*$", head) or "round/r03" in head:
                d_r03.append(rel)
    baseline = {
        "A_R03": analyze(a_r03, docs, "A", "A R03 基线"),
        "B_R03": analyze(b_r03, docs, "B", "B R03 基线"),
        "D_R03": analyze(d_r03, docs, "D", "D R03 基线"),
    }
    errors = []
    warnings = []
    for key, rep in reports.items():
        if not rep["files"]:
            if key == "D_R04":
                warnings.append("D R04 页面尚未落盘，反模板报告为空；D 落盘后须重跑")
                continue
            errors.append(f"{key} 未找到 R04 文件")
            continue
        if rep["path_unique"] is False:
            errors.append(f"{key} 存在重复路径")
        if rep["sha_duplicates"] or rep["title_duplicates"]:
            errors.append(f"{key} 正文 SHA 重复 {rep['sha_duplicates']} / 标题重复 {rep['title_duplicates']}")
        if rep["empty_shell"] or rep["placeholder"]:
            errors.append(f"{key} 空壳 {rep['empty_shell']} / 占位 {rep['placeholder']}")
        if rep["duplicate_paragraphs_120_3plus"] > 0:
            errors.append(f"{key} 存在跨 ≥3 页重复的 ≥120 字段落 {rep['duplicate_paragraphs_120_3plus']} 个")
        if rep["duplicate_paragraphs_80_2plus"] > 0:
            errors.append(f"{key} 存在跨 ≥2 页重复的 ≥80 字段落 {rep['duplicate_paragraphs_80_2plus']} 个")
        if rep["similarity_sample"]["mean"] >= 0.5 or rep["similarity_sample"]["max"] >= 0.85:
            errors.append(f"{key} 抽样 5-gram 相似度偏高: {rep['similarity_sample']}")
        if rep["duplicate_sentences_2plus"] > 0:
            errors.append(f"{key} 存在重复句（≥18 字跨 ≥2 页）{rep['duplicate_sentences_2plus']} 句")
        base = baseline.get(key.replace("R04", "R03"))
        if base and base["files"]:
            if rep["skeleton_top_share"] > base["skeleton_top_share"]:
                errors.append(f"{key} 标题骨架最高簇占比 {rep['skeleton_top_share']} 高于 R03 {base['skeleton_top_share']}")
            if rep["fact_density"]["avg"] < base["fact_density"]["avg"]:
                errors.append(f"{key} 事实密度均值 {rep['fact_density']['avg']} 低于 R03 {base['fact_density']['avg']}")
            if rep["similarity_sample"]["mean"] > base["similarity_sample"]["mean"]:
                warnings.append(f"{key} 5-gram 相似度均值 {rep['similarity_sample']['mean']} 高于 R03 {base['similarity_sample']['mean']}")
        if key.startswith("D_"):
            if rep["files"] != 820:
                errors.append(f"{key} 页数 {rep['files']} != 820")
    result = {"ok": not errors, "generated_by": "tools/check_r04_quality.py",
              "reports": reports, "r03_baseline_compare": baseline, "errors": errors, "warnings": warnings}
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
