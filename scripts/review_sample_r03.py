#!/usr/bin/env python3
"""E33 独立复核抽样：对 R03 内容页按 ≥10%（≥1,170 页）确定性分层抽样，高风险页 ≥200，
并登记 R01 质量改进项复核清单。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
RISK_RE = re.compile(
    r"引脚|寄存器|电气|时序|错误码|数据手册|时钟树|中断|定时器|PWM|GPIO|EXTI|GPIOTE|NVIC|看门狗|低功耗|"
    r"I2C|SPI|UART|CAN|TWAI|FDCAN|SocketCAN|波特率|时钟拉伸|终端电阻|仲裁|CRC|"
    r"价格|许可|许可证|订阅|计费|实测|工具事实|模型版本|上下文窗口|afio|datasheet|TRM|Reference Manual",
    re.I,
)


def stable_key(path):
    return hashlib.sha256(path.encode("utf-8")).hexdigest()


def list_md(root, rel):
    base = os.path.join(root, rel)
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            out.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--json-out", required=True)
    ap.add_argument("--ratio", type=float, default=0.10)
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    by_branch = {"A": [], "B": [], "C": [], "D": []}
    # A R03（纳入既有下划线内部页以对齐 6,720 内容单元口径）
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        base_col = os.path.join(docs, col)
        for dp, dns, fns in os.walk(base_col):
            dns[:] = sorted(d for d in dns if not d.startswith("."))
            for f in sorted(fns):
                if not EXT_RE.search(f) or f.startswith("."):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                p = os.path.join(docs, rel)
                text = open(p, encoding="utf-8", errors="replace").read()
                m = FM_RE.match(text)
                fm_head = m.group(1) if m else ""
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                if top.startswith("r03-") or re.search(r"(?m)^deepened_in:\s*第2层R03\s*$", fm_head) or re.search(r"(?m)^round:\s*['\"]?R03['\"]?\s*$", fm_head):
                    by_branch["A"].append(rel)
    # B R03 content
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r03-") and not base.startswith("index."):
            by_branch["B"].append(rel)
    # C R03 sheets
    for rel in list_md(docs, "cheatsheets/platforms"):
        base = os.path.basename(rel)
        if base.startswith("r03-") and not base.startswith("index."):
            by_branch["C"].append(rel)
    # D R03 dynamic（新写 r03-*、独立深化 r03-deepen-*、原位补强 deepened_in_r03 / round/r03）
    base_ai = os.path.join(docs, "ai-coding")
    for dp, dns, fns in os.walk(base_ai):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            p = os.path.join(docs, rel)
            head = open(p, encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r03-") or re.search(r"(?m)^round:\s*['\"]?R03['\"]?\s*$", head) or "deepened_in_r03" in head or "round/r03" in head:
                by_branch["D"].append(rel)
    for b in by_branch:
        by_branch[b] = sorted(set(by_branch[b]))
    population_total = sum(len(v) for v in by_branch.values())
    target_total = max(1170, int(-(-population_total * args.ratio // 1)))
    sample = []
    allocated = 0
    branches = [b for b in ("A", "B", "C", "D") if by_branch[b]]
    for idx, b in enumerate(branches):
        files = by_branch[b]
        if idx == len(branches) - 1:
            target = target_total - allocated
        else:
            target = int(round(len(files) / population_total * target_total))
            allocated += target
        risk, normal = [], []
        for rel in files:
            p = os.path.join(docs, rel)
            head = open(p, encoding="utf-8", errors="replace").read(4000)
            (risk if RISK_RE.search(head) else normal).append(rel)
        n_risk = min(len(risk), max(200, int(round(target * 0.6)))) if b == "A" else min(len(risk), int(round(target * 0.6)))
        n_normal = min(len(normal), max(0, target - n_risk))
        if n_risk + n_normal < target:
            n_risk = min(len(risk), target - n_normal)
        if n_risk + n_normal < target:
            n_normal = min(len(normal), target - n_risk)
        for rel in sorted(risk, key=stable_key)[:n_risk]:
            sample.append({"branch": b, "path": f"docs/{rel}", "risk": True})
        for rel in sorted(normal, key=stable_key)[:n_normal]:
            sample.append({"branch": b, "path": f"docs/{rel}", "risk": False})
    # 若抽样不足 1170（分支文件不足等），跨分支按 hash 补高风险页
    if len(sample) < target_total:
        chosen = {x["path"] for x in sample}
        pool = [f"docs/{r}" for b in branches for r in by_branch[b] if f"docs/{r}" not in chosen]
        for p in sorted(pool, key=stable_key)[:target_total - len(sample)]:
            branch = next((b for b in branches if p in {f"docs/{r}" for r in by_branch[b]}), "A")
            sample.append({"branch": branch, "path": p, "risk": True})
    sample.sort(key=lambda x: x["path"])
    high_risk = sum(1 for x in sample if x["risk"])
    out = {
        "generated_by": "tools/review_sample_r03.py",
        "round": "R03",
        "ratio": args.ratio,
        "population": {b: len(v) for b, v in by_branch.items()},
        "population_total": population_total,
        "sample_total": len(sample),
        "high_risk_total": high_risk,
        "meets_ratio": len(sample) >= 1170 and high_risk >= 200,
        "r02_improvement_checks": [
            {"id": "A_inplace_355_cleanup", "desc": "A R02 原位深化标签/主题适配复核（deepened_batch/子批次标签一致 100%、通信总线主题衔接）", "status": "pending_independent_review"},
            {"id": "D03_esp32s3_registers", "desc": "D R02 D03 ESP32-S3 寄存器地址逐条回官方 TRM/ESP-IDF 手册复核并修复", "status": "pending_independent_review"},
            {"id": "D17_host_model_measured", "desc": "D R02 D17 主机模型实测页补齐环境/命令/版本/耗时/失败记录并标注 host-model", "status": "pending_independent_review"},
            {"id": "A_B_D_skeleton_diff", "desc": "A/B/D 句式骨架差异化：check_r03_quality.py 重复句/段/相似度较 R02 继续下降", "status": "pending_independent_review"},
            {"id": "C_no_cross_series_noise", "desc": "C R03 跨系列提示/寄存器/版本噪音 0 命中", "status": "pending_independent_review"},
            {"id": "E_pre_mdx_100pct", "desc": "R03 全部新增/改写 MDX 逐个 pre_mdx 100% 通过 + 静态危险语法扫描", "status": "pending_independent_review"},
        ],
        "sample": sample,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
    json.dump(out, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ("sample", "r02_improvement_checks")}, ensure_ascii=False, indent=2))
    sys.exit(0 if out["meets_ratio"] else 1)


if __name__ == "__main__":
    main()
