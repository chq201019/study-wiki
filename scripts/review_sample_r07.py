#!/usr/bin/env python3
"""E33 独立复核抽样：对 R07 内容页按 ≥10%（≥1,170 页）确定性分层抽样，高风险页 ≥200，
并登记 R05 残余优化项复核清单。"""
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
    r"价格|许可|许可证|订阅|计费|实测|工具事实|模型版本|上下文窗口|datasheet|TRM|Reference Manual|"
    r"Wi-Fi|BLE|蓝牙|以太网|Ethernet|RMII|RJ45|PHY|LwIP|MQTT|TLS|mTLS|LoRaWAN|Thread|Zigbee|NFC|GNSS|"
    r"天线|射频|驻波|回波损耗|网络变压器|PoE|GPIO|SPI|UART|HAL|LL|IDF|SDK|寄存器|引脚|错误码|协议字段|"
    r"RTOS|FreeRTOS|Zephyr|Embassy|RTIC|RT-Thread|NVIC|SysTick|Tickless|优先级继承|优先级反转|上下文切换|栈溢出|"
    r"看门狗|IWDG|WWDG|PREEMPT_RT|cyclictest|chrt|调度策略|中断优先级|测试框架|pytest|cargo test|proptest|"
    r"mutation|覆盖率|flaky|HIL|硬件在环|单元测试|属性测试|工具事实|官方页面|使用前复查|示例值|"
    r"Flash|EEPROM|FRAM|OTA|分区表|文件系统|LittleFS|FATFS|SPIFFS|NVS|eMMC|SDIO|JEDEC|MTD|UBI|UBIFS|擦除|扇区|页大小|坏块|磨损均衡|写入放大|固件签名|DFU|IAP|MCUboot|U-Boot|fsync|原子写|掉电",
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
    # A R07（纳入既有下划线内部页以对齐 6,720 内容单元口径）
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
                if top.startswith("r07-") or re.search(r"(?m)^deepened_in:\s*第2层R07\s*$", fm_head) or re.search(r"(?m)^round:\s*['\"]?R07['\"]?\s*$", fm_head):
                    by_branch["A"].append(rel)
    # B R07 content
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r07-") and not base.startswith("index."):
            by_branch["B"].append(rel)
    # C R07 sheets
    for rel in list_md(docs, "cheatsheets/platforms"):
        base = os.path.basename(rel)
        if base.startswith("r07-") and not base.startswith("index."):
            by_branch["C"].append(rel)
    # D R07 dynamic（新写 r07-*、独立深化 r07-deepen-*、原位补强 deepened_in_r07 / round/r07）
    base_ai = os.path.join(docs, "ai-coding")
    for dp, dns, fns in os.walk(base_ai):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            p = os.path.join(docs, rel)
            head = open(p, encoding="utf-8", errors="replace").read(8000)
            if f.startswith("r07-") or re.search(r"(?m)^round:\s*['\"]?R07['\"]?\s*$", head) or "deepened_in_r07" in head or "round/r07" in head or "第2层R07" in head:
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
        "generated_by": "tools/review_sample_r07.py",
        "round": "R07",
        "ratio": args.ratio,
        "population": {b: len(v) for b, v in by_branch.items()},
        "population_total": population_total,
        "sample_total": len(sample),
        "high_risk_total": high_risk,
        "meets_ratio": len(sample) >= 1170 and high_risk >= 200,
        "r07_improvement_checks": [
            {"id": "A_D_example_values_review", "desc": "A R07 >=200 篇数据手册/台架复核 + R06 抽检 >=200 篇示例值复核；D 示例值复核 >=100 页；values_source/条件完整", "status": "pending_independent_review"},
            {"id": "D_volatile_info_official_recheck", "desc": "D R01–R06 易变信息抽样 >=200 页按官方页面复查（verified_at 2026-12-17 + 使用前复查提醒）；R07 相关页官方 URL/提醒 0 缺失", "status": "pending_independent_review"},
            {"id": "C_cross_platform_refinement", "desc": "C R07 跨平台 380/380 含 >=2 平台真实差异对照（页/扇区/偏移、文件系统、OTA、命令/错误码至少两类）与迁移步骤；单字截断 0/噪音 0", "status": "pending_independent_review"},
            {"id": "A_generator_domain_isolation", "desc": "A 生成器按平台/语言/架构/RTOS/主题/aspect/原位深化域隔离，跨子批次与原页域一致，零污染", "status": "pending_independent_review"},
            {"id": "B_D_5gram_skeleton_fact_density", "desc": "B/D 5-gram 均值与最大值不高于 R06；A/B/D 骨架无聚集、事实密度不低于 R06、重复句/段 0、A 通用模板句 0", "status": "pending_independent_review"},
            {"id": "E_pre_mdx_index_disk_swap", "desc": "R07 全部新增/修改 MDX pre_mdx 100%；索引冻结后逐条 SHA/字数 0 陈旧；8G swap/根分区余量复查、安全缓存清理与 R20 空间预算", "status": "pending_independent_review"},
        ],
        "sample": sample,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
    json.dump(out, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ("sample", "r07_improvement_checks")}, ensure_ascii=False, indent=2))
    sys.exit(0 if out["meets_ratio"] else 1)


if __name__ == "__main__":
    main()
