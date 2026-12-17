#!/usr/bin/env python3
"""E33 独立复核抽样：按 ≥10% 比例生成确定性分层抽样清单（A/B/C/D ≥1170，高风险 ≥200）。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys

PATHS = {
    "A": ["hardware", "software", "course", "chips", "reference", "quickstart"],
    "B": ["software/rust"],
    "C": ["cheatsheets/platforms"],
    "D": ["ai-coding"],
}
RISK_RE = re.compile(r"引脚|寄存器|电气|时序|错误码|数据手册|时钟树|熔断|烧录")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
EXT_RE = re.compile(r"\.(md|mdx)$", re.I)


def stable_key(path: str) -> str:
    return hashlib.sha256(path.encode("utf-8")).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--json-out", required=True)
    ap.add_argument("--ratio", type=float, default=0.10)
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    by_branch = {"A": [], "B": [], "C": [], "D": []}
    # A：六栏目 r01-* / *-deepen / 原位深化页（含下划线既有深化页以对齐 6720 清单）
    for d in PATHS["A"]:
        base = os.path.join(docs, d)
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns[:] = sorted(x for x in dns if not x.startswith("."))
            for f in sorted(fns):
                if not EXT_RE.search(f) or f.startswith("."):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/", "ai-coding/")):
                    continue
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                txt = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1000)
                if top.startswith("r01-") or top.endswith("-deepen") or "deepened_in: 第2层R01" in txt or f.startswith("_"):
                    by_branch["A"].append(rel)
    # B：Rust 正文页（排除 30 个索引页）
    for rel in sorted(
        os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
        for dp, dns, fns in os.walk(os.path.join(docs, "software/rust"))
        for f in fns
        if EXT_RE.search(f) and not f.startswith("index.") and os.path.isfile(os.path.join(dp, f))
    ):
        by_branch["B"].append(rel)
    # C：平台速查表（排除平台 index 页）
    pbase = os.path.join(docs, "cheatsheets/platforms")
    if os.path.isdir(pbase):
        for dp, dns, fns in os.walk(pbase):
            for f in fns:
                if EXT_RE.search(f) and not f.startswith("index.") and not f.startswith("."):
                    by_branch["C"].append(os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/"))
    # D：AI 辅助开发全部 820 页（含既有 4 页）
    dbase = os.path.join(docs, "ai-coding")
    if os.path.isdir(dbase):
        for dp, dns, fns in os.walk(dbase):
            dns[:] = sorted(x for x in dns if not x.startswith((".", "_")))
            for f in sorted(fns):
                if EXT_RE.search(f) and not f.startswith((".", "_")):
                    by_branch["D"].append(os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/"))
    for b in by_branch:
        by_branch[b] = sorted(set(by_branch[b]))
    total_content = sum(len(v) for v in by_branch.values())
    target_total = max(1170, int(-(-total_content * args.ratio // 1)))
    sample = []
    # 按分支人口比例分配目标数，分层抽高风险（60%）+ 普通
    allocated = 0
    for b, files in by_branch.items():
        target = int(round(len(files) / total_content * target_total)) if total_content else 0
        if b == "D":
            target = max(target, target_total - allocated)
        allocated += target
        risk = []
        normal = []
        for rel in files:
            txt = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read(4000)
            (risk if RISK_RE.search(txt) else normal).append(rel)
        n_risk = min(len(risk), max(0, int(round(target * 0.6))))
        n_normal = min(len(normal), max(0, target - n_risk))
        # 若普通页不足，用高风险页补足
        if n_risk + n_normal < target:
            n_risk = min(len(risk), target - n_normal)
        risk_sorted = sorted(risk, key=stable_key)
        normal_sorted = sorted(normal, key=stable_key)
        for rel in risk_sorted[:n_risk]:
            sample.append({"branch": b, "path": f"docs/{rel}", "risk": True})
        for rel in normal_sorted[:n_normal]:
            sample.append({"branch": b, "path": f"docs/{rel}", "risk": False})
    sample.sort(key=lambda x: x["path"])
    total_content = sum(len(v) for v in by_branch.values())
    high_risk = sum(1 for x in sample if x["risk"])
    out = {
        "generated_by": "tools/review_sample_r01.py",
        "ratio": args.ratio,
        "population": {b: len(v) for b, v in by_branch.items()},
        "population_total": total_content,
        "sample_total": len(sample),
        "high_risk_total": high_risk,
        "meets_ratio": len(sample) >= 1170 and high_risk >= 200,
        "sample": sample,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
    json.dump(out, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "sample"}, ensure_ascii=False, indent=2))
    sys.exit(0 if out["meets_ratio"] else 1)


if __name__ == "__main__":
    main()
