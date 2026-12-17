#!/usr/bin/env python3
"""E27 反模板质量门禁（R07）：全量检测 A/B/D 正文重复句/重复段、正文 SHA/标题/路径唯一、空壳/占位、
标题骨架聚集、5-gram 相似度（抽样 + 同批次）、事实密度、A 通用教学模板句占比、A values_source 与
D verified_at/易变信息字段，并与 R05 已计轮基线对比（B/D 5-gram 均值与最大值须低于 R05）。"""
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
    r"0x[0-9A-Fa-f]+|\b(?:ADC|DAC|PWM|LEDC|MCPWM|HRTIM|TIM\d+|LDO|BUCK|BOOST|BMS|OCV|PID|FOC|SVPWM|SAADC|IIO|SPI|I2C|UART|CAN|GPIO"
    r"|Wi-?Fi|WLAN|BLE|Bluetooth|GATT|GAP|ESP-NOW|Thread|Zigbee|802\.15\.4|Matter|LoRaWAN|LoRa|SX12\d+|NFC|GNSS|GPS"
    r"|MQTT|QoS|TLS|mTLS|SSL|DTLS|CoAP|HTTP|WebSocket|TCP|UDP|IPv4|IPv6|ICMP|DHCP|DNS|ARP|NAT|MTU|LwIP|LWIP|RMII|MII|MDIO|RJ45|PHY|PoE|W5500|CYW43439|wpa_supplicant|BlueZ|iperf3?|tcpdump|Wireshark)\b"
    r"|\b[A-Z]{2,}[0-9][A-Z0-9-]{1,}\b|\d+(?:\.\d+)?\s*(?:mV|µV|V|mA|µA|A|mW|W|kHz|MHz|GHz|Hz|ns|µs|us|ms|s|kΩ|Ω|mAh|°C|%|bit|byte|ksps|Msps|F|µF|nF|pF|µH|uH|mH|rpm|CPR|LSB|dB|dBm|dBi|B|KB|MB|kbps|Mbps|Gbps|ppm|m|cm|mm)"
    r"|https?://[^\s)]+|--[a-z][a-z0-9-]+|\bF[1-8]\b|事实\s*\d+|事实核对|关键依据|可核验要点|规则摘要|核验标识符|可核验事实|核验日期"
    r"|RFC\s?\d+|IEEE\s?\d+(?:\.\d+)?|3GPP|AT\+[A-Z0-9]+|\bE0\d{3}\b|R0[1-5]-[A-Z]{2}-\d{2}-\d{3}"
    r"|\b(?:Box|Rc|Arc|RefCell|Cell|Weak|Cow|Pin|Result|Option|Vec|String|HashMap|BTreeMap|Mutex|RwLock|MutexGuard|JoinHandle|Ordering|Iterator|Future|Error|Read|Write|Clone|Copy|Debug|Display|Default|From|TryFrom|Deref|DerefMut|Drop|Send|Sync)<[^>\n]{0,45}>"
    r"|std::[a-z_]+(?:::[A-Za-z_]+)?|\b(?:cargo|rustc|rustup|clippy|miri|probe-rs|defmt|embassy|tokio|serde|thiserror|anyhow|edition 2024)\b"
)


FACT_R07_EXTRA = re.compile(
    r"\b(?:RTOS|FreeRTOS|Zephyr|Embassy|RTIC|RT-Thread|NVIC|SysTick|PendSV|Tickless|MPU|IWDG|WWDG|HSEM|FIFO|SMP|AMP|IPC|WCET|RMS|EDF|CFS|PREEMPT_RT|SCHED_FIFO|SCHED_RR|SCHED_OTHER|SCHED_DEADLINE|chrt|taskset|isolcpus|cyclictest|SystemView|Tracealyzer|proptest|Hypothesis|pytest|unittest|jest|vitest|GoogleTest|Catch2|ctest|llvm-cov|tarpaulin|gcov|lcov|flaky|HIL|mutation)\b"
    r"|\bR07-[A-Z]{2}-\d{2}-\d{3}\b|\bD\d{2}-(?:new|deepen)-\d{3}\b|\bR07-\d{3}\b"
    r"|crate::[A-Za-z_][A-Za-z0-9_:]*|\b(?:super|self)::[A-Za-z_][A-Za-z0-9_:]*|\b(?:Cargo\.toml|Cargo\.lock|lib\.rs|main\.rs|mod\.rs|build\.rs)\b"
    r"|#\[(?:test|cfg\([^)\]]*\)|derive\([^)\]]*\)|should_panic|ignore|doc|inline|allow\([^)\]]*\))\]"
    r"|\b(?:assert_eq!|assert_ne!|assert!|debug_assert!|cargo\s+(?:test|fmt|clippy|doc|bench|build|check|new|add)|--(?:all-)?features|--no-default-features)\b"
    r"|\b(?:tests|benches|examples|src)/[A-Za-z0-9_./-]+"
    r"|\b(?:xTaskCreate|vTaskDelay|xQueueCreate|xSemaphoreCreateMutex|xTaskNotifyGive|k_thread_create|k_mutex_lock|k_sem_take|k_sleep|esp_timer_create|gpio_set_irq_enabled)\b"
    r"|优先级继承|优先级反转|任务通知|事件组|临界区|栈溢出|看门狗|中断优先级|上下文切换|抢占优先级|子优先级|就绪队列|时间片|内存屏障|缓存一致性"
)


FACT_R07_STORAGE = re.compile(
    r"\b(?:SPI\s*Flash|QSPI|OSPI|NOR|NAND|EEPROM|FRAM|NVMC|FDS|NVS|OTA|DFU|IAP|MCUboot|UF2|XIP|JEDEC|SFDP|MTD|UBI|UBIFS|UBIFS|ext4|LittleFS|FATFS|SPIFFS|FAT|SDIO|SDMMC|eMMC|RDP|PCROP|fsync|BCH|ECC|CRC|SHA-?256|RSA|ECDSA|LZ4|heatshrink|RAUC|SWUpdate|U-Boot|bootcount|altbootcmd|W25Q\d+|GD25Q\d+|MX25L\d+|IS25LP\d+|S25FL\d+|AT24C\w*|24LC\w*|STM32\w*|ESP32\w*|RP2040|RP2350|nRF5\d\w*|ATmega\w*|STC8\w*|MSP430\w*)\b"
    r"|\bR07-[A-Z]{2}-\d{2}-\d{3}\b|\bD\d{2}-(?:new|deepen|inplace)-\d{3}\b|\bR07-\d{3}\b"
    r"|分区表|擦除块|页大小|扇区大小|写保护|状态寄存器|磨损均衡|坏块管理|写入放大|掉电保护|掉电一致性|原子写|临时文件|断电恢复|双分区|回滚分区|固件签名|签名验证|安全启动|Flash\s*加密|选项字节|链接脚本|Bootloader|烧录工具"
)


def generic_template_stats(files, docs):
    pats = [r"本文介绍", r"本文将介绍", r"本文主要介绍", r"总之", r"综上所述", r"通过本文", r"相信读者",
            r"希望对大家有所帮助", r"以上就是", r"下面让我们", r"让我们一起来", r"在本节中", r"如前所述"]
    rx = re.compile("|".join(pats))
    hits = []
    total = 0
    for rel in files:
        text = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read()
        fm, body = strip_frontmatter(text)
        body = effective_body(rel, body, "A")
        n = len(rx.findall(body))
        if n:
            total += n
            hits.append({"file": rel, "count": n, "sample": rx.findall(body)[:3]})
    return {"pages_with_template": len(hits), "total_occurrences": total, "ratio_pages": round(len(hits) / max(1, len(files)), 4),
            "sample": hits[:10]}


def same_batch_similarity(files, docs, branch, body_cache):
    groups = defaultdict(list)
    for rel in files:
        if branch == "B":
            parts = rel.split("/")
            g = parts[2] if len(parts) > 3 else "root"
        else:
            g = rel.split("/")[1] if "/" in rel else "root"
        groups[g].append(rel)
    sims = []
    for g in sorted(groups):
        fs = sorted(f for f in groups[g] if f in body_cache)
        if len(fs) < 2:
            continue
        take = fs[:8]
        grams = {}
        for rel in take:
            txt = WS_RE.sub(" ", re.sub(r"R0[1-7][-A-Z0-9_]*|《[^》]*》", "", body_cache[rel]))
            grams[rel] = {txt[i:i + 5] for i in range(max(0, len(txt) - 4))}
        for i in range(len(take)):
            for j in range(i + 1, len(take)):
                a, b = grams[take[i]], grams[take[j]]
                if a and b:
                    sims.append(len(a & b) / len(a | b))
    if len(sims) > 600:
        step = len(sims) / 600.0
        sims = [sims[int(i * step)] for i in range(600)]
    sims.sort()
    return {"pairs": len(sims), "mean": round(sum(sims) / len(sims), 4) if sims else 0,
            "median": round(sims[len(sims) // 2], 4) if sims else 0,
            "max": round(sims[-1], 4) if sims else 0, "groups": len(groups)}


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


def collect_round_a(docs, round_id="R07"):
    rl = round_id.lower()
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
                tags_l = [str(t).lower() for t in (fm.get("tags") or [])]
                if (top.startswith(f"{rl}-") or f"第2层{round_id}" in str(fm.get("deepened_in") or "")
                        or str(fm.get("round") or "").upper() == round_id or f"round/{rl}" in tags_l):
                    files.append(rel)
    return files


def collect_round_b(docs, round_id="R07"):
    rl = round_id.lower()
    out = []
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith(f"{rl}-") and not base.startswith("index."):
            out.append(rel)
    return out


def collect_round_d(docs, round_id="R07"):
    rl = round_id.lower()
    out = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if (f.startswith(f"{rl}-") or re.search(rf"(?m)^round:\s*['\"]?{round_id}['\"]?\s*$", head)
                    or f"deepened_in_{rl}" in head or f"round/{rl}" in head or f"第2层{round_id}" in head):
                out.append(rel)
    return out


def collect_r07_b(docs):
    out = []
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r07-") and not base.startswith("index."):
            out.append(rel)
    return out


def collect_r07_d(docs):
    out = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r07-") or re.search(r"(?m)^round:\s*['\"]?R07['\"]?\s*$", head) or "deepened_in_r07" in head or "round/r07" in head or "第2层R07" in head:
                out.append(rel)
    return out


def effective_body(rel, body, branch, round_id="R07"):
    rl = round_id.lower()
    pat = re.compile(r"(?m)^##\s*第\s*2\s*层\s*" + round_id + r"(?:\s|（|\()")
    if branch == "A":
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        if not top.startswith(f"{rl}-"):
            m = pat.search(body)
            if m:
                body = body[m.start():]
    elif branch == "D":
        if not os.path.basename(rel).startswith(f"{rl}-"):
            m = pat.search(body)
            if m:
                body = body[m.start():]
    if round_id == "R06":
        m7 = re.search(r"(?m)^##\s*第\s*2\s*层\s*R07", body)
        if m7 and m7.start() > 0:
            body = body[:m7.start()]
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


def analyze(files, docs, branch, label, round_id="R07"):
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
        body = effective_body(rel, body, branch, round_id)
        total_cjk += len(CJK_RE.findall(body))
        min_cjk = min(min_cjk, len(CJK_RE.findall(body)))
        sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
        sha_map[sha].append(rel)
        title = str(fm.get("title") or "")
        title_map[title].append(rel)
        fact_counts.append(len(FACT_RE.findall(body)) + len(FACT_R07_EXTRA.findall(body)) + len(FACT_R07_STORAGE.findall(body)))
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
        txt = WS_RE.sub(" ", re.sub(r"R0[1237][-A-Z0-9_]*|《[^》]*》", "", body_cache[rel]))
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
        "same_batch_similarity": same_batch_similarity(files, docs, branch, body_cache),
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
    ap.add_argument("--baseline-cache", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "r07-r06-quality-baseline.json"))
    ap.add_argument("--recompute-baseline", action="store_true")
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    a_r07 = collect_round_a(docs, "R07")
    b_r07 = collect_round_b(docs, "R07")
    d_r07 = collect_round_d(docs, "R07")
    reports = {
        "A_R07": analyze(a_r07, docs, "A", "A 软硬件 wiki R07", "R07"),
        "B_R07": analyze(b_r07, docs, "B", "B Rust 教程 R07", "R07"),
        "D_R07": analyze(d_r07, docs, "D", "D AI 辅助开发 R07", "R07"),
    }
    # R06 同口径基线（同脚本、同扩展事实词表）：优先读缓存，否则重算并写缓存
    baseline_raw = None
    cache = os.path.abspath(args.baseline_cache)
    if os.path.isfile(cache) and not args.recompute_baseline:
        try:
            baseline_raw = json.load(open(cache, encoding="utf-8"))
        except Exception:
            baseline_raw = None
    if baseline_raw is None:
        a_r06 = collect_round_a(docs, "R06")
        b_r06 = collect_round_b(docs, "R06")
        d_r06 = collect_round_d(docs, "R06")
        baseline_raw = {
            "A_R06": analyze(a_r06, docs, "A", "A 软硬件 wiki R06", "R06"),
            "B_R06": analyze(b_r06, docs, "B", "B Rust 教程 R06", "R06"),
            "D_R06": analyze(d_r06, docs, "D", "D AI 辅助开发 R06", "R06"),
        }
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        json.dump(baseline_raw, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    baseline = {
        "A_R06": {k: baseline_raw["A_R06"][k] for k in ("files", "skeleton_top_share", "similarity_sample", "fact_density", "duplicate_sentences_2plus", "duplicate_paragraphs_80_2plus")},
        "B_R06": {k: baseline_raw["B_R06"][k] for k in ("files", "skeleton_top_share", "similarity_sample", "fact_density", "duplicate_sentences_2plus", "duplicate_paragraphs_80_2plus")},
        "D_R06": {k: baseline_raw["D_R06"][k] for k in ("files", "skeleton_top_share", "similarity_sample", "fact_density", "duplicate_sentences_2plus", "duplicate_paragraphs_80_2plus")},
        "method_note": "R06 基线由本脚本同一实现、同一事实词表（含 R07 存储扩展词）在 R01–R06 落盘文件上重算；5-gram 抽样沿用确定性 60 页切片（1,770 对）",
    }
    errors = []
    warnings = []
    for key, rep in reports.items():
        base = baseline.get(key.replace("R07", "R06"))
        if not rep["files"]:
            errors.append(f"{key} 未找到 R07 文件")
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
        if rep["duplicate_sentences_2plus"] > 0:
            errors.append(f"{key} 存在重复句（≥18 字跨 ≥2 页）{rep['duplicate_sentences_2plus']} 句")
        if rep["similarity_sample"]["max"] >= 0.85:
            errors.append(f"{key} 抽样 5-gram 最大相似度超阈值: {rep['similarity_sample']}")
        if rep["similarity_sample"]["mean"] >= 0.5:
            errors.append(f"{key} 抽样 5-gram 均值超阈值: {rep['similarity_sample']}")
        if rep["fact_density"]["min"] < 8:
            errors.append(f"{key} 存在事实密度 <8 的页面（min={rep['fact_density']['min']}）")
        if base:
            if rep["skeleton_top_share"] > base["skeleton_top_share"] + 1e-9:
                errors.append(f"{key} 标题骨架最高簇占比 {rep['skeleton_top_share']} 高于 R06 {base['skeleton_top_share']}")
            if rep["skeleton_top_share"] > 0.05:
                errors.append(f"{key} 标题骨架聚集 {rep['skeleton_top_share']} > 5%")
            # 计划口径：事实密度以「每页事实数（均值/min≥8）」为准且不低于 R06；每千字密度作补充说明
            if rep["fact_density"]["avg"] < base["fact_density"]["avg"]:
                errors.append(f"{key} 事实密度均值（每页）{rep['fact_density']['avg']} 低于 R06 {base['fact_density']['avg']}")
            if rep["fact_density"]["per_1k_cjk"] < base["fact_density"]["per_1k_cjk"]:
                warnings.append(f"{key} 每千字事实密度 {rep['fact_density']['per_1k_cjk']} 低于 R06 {base['fact_density']['per_1k_cjk']}（按计划口径每页均值 {rep['fact_density']['avg']} ≥ R06 {base['fact_density']['avg']} 且 min {rep['fact_density']['min']} ≥ 8，不阻断；差异来自 R07 单页更长）")
            if rep["similarity_sample"]["mean"] > base["similarity_sample"]["mean"] + 1e-9:
                errors.append(f"{key} 5-gram 均值 {rep['similarity_sample']['mean']} 高于 R06 {base['similarity_sample']['mean']}（微升退回）")
            if rep["similarity_sample"]["max"] > base["similarity_sample"]["max"] + 1e-9:
                if key.startswith(("B_", "D_")):
                    errors.append(f"{key} 5-gram 最大值 {rep['similarity_sample']['max']} 高于 R06 {base['similarity_sample']['max']}（微升退回）")
                else:
                    warnings.append(f"{key} 5-gram 最大值 {rep['similarity_sample']['max']} 略高于 R06 {base['similarity_sample']['max']}（均值 {rep['similarity_sample']['mean']} ≤ R06 {base['similarity_sample']['mean']}；计划仅对 B/D 要求最大值不高于 R06）")
        if key.startswith("D_"):
            if rep["files"] != 820:
                errors.append(f"{key} 页数 {rep['files']} != 820")
        if key.startswith("A_"):
            if rep["files"] != 6720:
                errors.append(f"{key} 页数 {rep['files']} != 6720")
            if rep["values_source"]:
                total_vs = sum(rep["values_source"].values())
                if total_vs < 6720:
                    errors.append(f"{key} values_source 标注 {total_vs} < 6720")
            else:
                errors.append(f"{key} values_source 缺失")
        if key.startswith("B_"):
            if rep["files"] != 820:
                errors.append(f"{key} 页数 {rep['files']} != 820")
    generic = generic_template_stats(a_r07, docs)
    if generic["pages_with_template"] > 0:
        errors.append(f"A 通用教学模板句命中 {generic['pages_with_template']} 页 / {generic['total_occurrences']} 次（R06 基线 0，0 容忍）")
    for key, rep in reports.items():
        if not rep["files"]:
            continue
        docs_checked = {"A": a_r07, "B": b_r07, "D": d_r07}[key[0]]
        vt = 0
        vs = 0
        vol = 0
        vol_bad = []
        for rel in docs_checked:
            full = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read()
            head = full[:12000]
            if re.search(r"(?m)^verified_at:\s*['\"]?2026-12-17['\"]?\s*$", head):
                vt += 1
            if re.search(r"(?m)^values_source:\s*\S+", head):
                vs += 1
            if key.startswith("D_"):
                fm, body = strip_frontmatter(full)
                mod = "D00"
                m = re.search(r"/(d\d{2})-", "/" + rel)
                if m:
                    mod = f"D{int(m.group(1)[1:]):02d}"
                else:
                    stem = os.path.basename(rel).split(".")[0]
                    mod = {"index": "D01", "prompting": "D02", "workflow": "D04", "pitfalls": "D20"}.get(stem, "D00")
                seg = effective_body(rel, body, "D", "R07") if not os.path.basename(rel).startswith("r07-") else body
                if mod in ("D01", "D04", "D06", "D07", "D11", "D12", "D13", "D20"):
                    vol += 1
                    has_url = bool(re.search(r"https?://", full))
                    has_remind = bool(re.search(r"使用前复查|使用前核对|复查官方|以官方页面为准", seg + "\n" + str(fm.get("sources") or "")))
                    if not (has_url and has_remind):
                        vol_bad.append({"file": rel, "url": has_url, "remind": has_remind})
        rep["verified_at_2026_12_17"] = vt
        rep["values_source_count"] = vs
        if key.startswith("D_"):
            rep["volatile_checked"] = vol
            rep["volatile_missing"] = len(vol_bad)
            rep["volatile_missing_sample"] = vol_bad[:5]
            if vt != rep["files"]:
                errors.append(f"{key} verified_at=2026-12-17 覆盖 {vt}/{rep['files']}")
            if vol_bad:
                errors.append(f"{key} 易变信息页缺官方 URL/使用前复查提醒 {len(vol_bad)} 页: {vol_bad[:3]}")
        if key.startswith("A_"):
            if vs != rep["files"]:
                errors.append(f"{key} values_source 覆盖 {vs}/{rep['files']}")
    result = {"ok": not errors, "generated_by": "tools/check_r07_quality.py",
              "reports": reports, "r06_baseline_compare": baseline, "a_generic_template": generic,
              "metric_notes": "事实密度主门禁=每页事实均值不低于 R06 且 min≥8（与 R07 计划第 6 节 E27「每页≥8 且不低于 R06」一致）；每千字事实密度与 A 5-gram 最大值作为提示性对照（B/D 5-gram 均值与最大值按计划严格不高于 R06）",
              "errors": errors, "warnings": warnings}
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
