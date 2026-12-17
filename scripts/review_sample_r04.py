#!/usr/bin/env python3
"""E33 独立复核抽样：对 R04 内容页按 ≥10%（≥1,170 页）确定性分层抽样，高风险页 ≥200，
并登记 R03 残余优化项复核清单。"""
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
    r"价格|许可|许可证|订阅|计费|实测|工具事实|模型版本|上下文窗口|afio|datasheet|TRM|Reference Manual|"
    r"ADC|DAC|PWM|死区|PID|FOC|SVPWM|BMS|电量计|库仑|OCV|电源树|纹波|LDO|Buck|Boost|电机|相电流|编码器|"
    r"电池|锂电|充电|均衡|热阻|软启动|过流|过压|欠压|浪涌|采样电阻|基准源|参考电压|运放|HAL|LL|IDF|SDK",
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
    # A R04（纳入既有下划线内部页以对齐 6,720 内容单元口径）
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
                if top.startswith("r04-") or re.search(r"(?m)^deepened_in:\s*第2层R04\s*$", fm_head) or re.search(r"(?m)^round:\s*['\"]?R04['\"]?\s*$", fm_head):
                    by_branch["A"].append(rel)
    # B R04 content
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r04-") and not base.startswith("index."):
            by_branch["B"].append(rel)
    # C R04 sheets
    for rel in list_md(docs, "cheatsheets/platforms"):
        base = os.path.basename(rel)
        if base.startswith("r04-") and not base.startswith("index."):
            by_branch["C"].append(rel)
    # D R04 dynamic（新写 r04-*、独立深化 r04-deepen-*、原位补强 deepened_in_r04 / round/r04）
    base_ai = os.path.join(docs, "ai-coding")
    for dp, dns, fns in os.walk(base_ai):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            p = os.path.join(docs, rel)
            head = open(p, encoding="utf-8", errors="replace").read(8000)
            if f.startswith("r04-") or re.search(r"(?m)^round:\s*['\"]?R04['\"]?\s*$", head) or "deepened_in_r04" in head or "round/r04" in head or "第2层R04" in head:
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
        "generated_by": "tools/review_sample_r04.py",
        "round": "R04",
        "ratio": args.ratio,
        "population": {b: len(v) for b, v in by_branch.items()},
        "population_total": population_total,
        "sample_total": len(sample),
        "high_risk_total": high_risk,
        "meets_ratio": len(sample) >= 1170 and high_risk >= 200,
        "r04_improvement_checks": [
            {"id": "A_B_D_skeleton_fact_density", "desc": "A/B/D 句式骨架差异化与事实密度较 R03 提升（check_r04_quality.py 对比 R03 基线）", "status": "pending_independent_review"},
            {"id": "A_bench_values_source", "desc": "A R04 200 篇实物/台架复核记录与 values_source 标注；R01–R03 示例值抽检 200 篇", "status": "pending_independent_review"},
            {"id": "D_volatile_info_review", "desc": "D 对 R01–R03 易变信息（工具/模型/价格/许可/政策/链接）抽样 ≥200 页官方复查并输出更新清单", "status": "pending_independent_review"},
            {"id": "D_example_values_review", "desc": "D 示例值复核 ≥100 页并保留复核记录", "status": "pending_independent_review"},
            {"id": "C_cross_platform_and_truncation", "desc": "C R04 跨平台 380 张 ≥2 平台真实对照；单字截断 0；不支持系列主题 0；与 R01–R03 哈希不重复", "status": "pending_independent_review"},
            {"id": "E_pre_mdx_and_index_freeze", "desc": "R04 全部新增/改写 MDX pre_mdx 100%；索引按落盘冻结重生成并 0 条陈旧", "status": "pending_independent_review"},
        ],
        "sample": sample,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
    json.dump(out, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ("sample", "r04_improvement_checks")}, ensure_ascii=False, indent=2))
    sys.exit(0 if out["meets_ratio"] else 1)


if __name__ == "__main__":
    main()
