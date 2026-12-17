#!/usr/bin/env python3
"""E27 反模板质量门禁：全量检测 R02 正文重复句 / 重复段（≥120 字段落跨 ≥3 页失败）、
正文 SHA/标题/路径唯一、空壳/占位检测、同骨架比例与相似度抽样，并输出与 R01 抽样基线对比。
覆盖 A（6,720，原位深化仅取 R02 新增块）、B（820）、D（存在时）；C 速查表另行统计重复要点/骨架。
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


def collect_r02_a(docs):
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
                if top.startswith("r02-") or str(fm.get("deepened_in") or "") == "第2层R02" or str(fm.get("round") or "").upper() == "R02":
                    files.append(rel)
    return files


def collect_r02_b(docs):
    out = []
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r02-") and not base.startswith("index."):
            out.append(rel)
    return out


def collect_r02_d(docs):
    out = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r02-") or re.search(r"(?m)^round:\s*['\"]?R02['\"]?\s*$", head) or "deepened_in_r02" in head or "round/r02" in head:
                out.append(rel)
    return out


def effective_body(rel, body, branch):
    if branch == "A":
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        if not top.startswith("r02-"):
            m = re.search(r"(?m)^##\s*第 2 层 R02 深化说明\s*$", body)
            if m:
                body = body[m.start():]
    elif branch == "D":
        if not os.path.basename(rel).startswith("r02-"):
            m = re.search(r"(?m)^##\s*第\s*2\s*层\s*R02", body)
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
        if len(block) >= 60:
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
            if len(p) >= 120:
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
    dup_sent_2 = {s: v for s, v in sent_map.items() if v[0] >= 2}
    dup_sent_3 = {s: v for s, v in sent_map.items() if v[0] >= 3}
    total_sents = len(sent_map)
    total_paras = len(para_map)
    max_skel = max(skeletons.items(), key=lambda kv: len(kv[1])) if skeletons else ((), [])
    # 5-gram Jaccard 抽样（60 页，确定性）
    sample_files = sorted(body_cache)[::max(1, len(body_cache) // 60)][:60]
    grams = {}
    for rel in sample_files:
        txt = WS_RE.sub(" ", re.sub(r"R0[12][-A-Z0-9_]*|《[^》]*》", "", body_cache[rel]))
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
        "duplicate_paragraph_samples": [{"text": p[:160], "pages": v[0], "first": v[1]} for p, v in sorted(dup_para_3.items(), key=lambda kv: -kv[1][0])[:5]],
        "duplicate_sentence_samples": [{"text": s[:180], "pages": v[0], "first": v[1]} for s, v in sorted(dup_sent_2.items(), key=lambda kv: -kv[1][0])[:5]],
        "skeleton_distinct": len(skeletons),
        "skeleton_top_share": round(len(max_skel[1]) / max(1, len(files)), 4),
        "skeleton_top_count": len(max_skel[1]),
        "similarity_sample": sim,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    a_r02 = collect_r02_a(docs)
    b_r02 = collect_r02_b(docs)
    d_r02 = collect_r02_d(docs)
    reports = {
        "A_R02": analyze(a_r02, docs, "A", "A 软硬件 wiki R02"),
        "B_R02": analyze(b_r02, docs, "B", "B Rust 教程 R02"),
        "D_R02": analyze(d_r02, docs, "D", "D AI 辅助开发 R02"),
    }
    # R01 抽样基线（A 200 / B 100 / D 200 固定排序样本）用于对比模板重复下降
    a_r01 = []
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        for rel in list_md(docs, col):
            if rel.startswith(("software/rust/", "software/rust-embedded/")):
                continue
            text = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read(1200)
            if re.search(r"(?m)^round:\s*R02\s*$", text) or re.search(r"(?m)^deepened_in:\s*第2层R02", text):
                continue
            if "/r02-" in rel:
                continue
            if "/r01-" in rel or "-deepen/" in rel or "deepened_in: 第2层R01" in text or "round: R01" in text:
                a_r01.append(rel)
    b_r01 = [r for r in list_md(docs, "software/rust") if not os.path.basename(r).startswith(("r02-", "index."))]
    d_r01 = [r for r in list_md(docs, "ai-coding") if not os.path.basename(r).startswith("r02-")]
    baseline = {
        "A_R01_sample": analyze(sorted(set(a_r01))[::max(1, len(set(a_r01)) // 200)][:200], docs, "A", "A R01 200 抽样基线"),
        "B_R01_sample": analyze(b_r01[:100], docs, "B", "B R01 100 抽样基线"),
        "D_R01_all": analyze(d_r01, docs, "D", "D R01 全部 820 页基线"),
    }
    errors = []
    for key, rep in reports.items():
        if not rep["files"]:
            if key == "D_R02":
                continue
            errors.append(f"{key} 未找到 R02 文件")
            continue
        if rep["path_unique"] is False:
            errors.append(f"{key} 存在重复路径")
        if rep["sha_duplicates"] or rep["title_duplicates"]:
            errors.append(f"{key} 正文 SHA 重复 {rep['sha_duplicates']} / 标题重复 {rep['title_duplicates']}")
        if rep["empty_shell"] or rep["placeholder"]:
            errors.append(f"{key} 空壳 {rep['empty_shell']} / 占位 {rep['placeholder']}")
        if rep["duplicate_paragraphs_3plus"] > 0:
            errors.append(f"{key} 存在跨 ≥3 页重复的 ≥120 字段落 {rep['duplicate_paragraphs_3plus']} 个")
        if rep["similarity_sample"]["mean"] >= 0.5 or rep["similarity_sample"]["max"] >= 0.85:
            errors.append(f"{key} 抽样 5-gram 相似度偏高: {rep['similarity_sample']}")
    result = {"ok": not errors, "generated_by": "tools/check_r02_quality.py",
              "reports": reports, "r01_baseline_compare": baseline, "errors": errors}
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
