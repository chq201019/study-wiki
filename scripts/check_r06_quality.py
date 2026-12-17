#!/usr/bin/env python3
"""E27 反模板质量门禁（R06）：全量检测 A/B/D 正文重复句/重复段、正文 SHA/标题/路径唯一、空壳/占位、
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


FACT_R06_EXTRA = re.compile(
    r"\b(?:RTOS|FreeRTOS|Zephyr|Embassy|RTIC|RT-Thread|NVIC|SysTick|PendSV|Tickless|MPU|IWDG|WWDG|HSEM|FIFO|SMP|AMP|IPC|WCET|RMS|EDF|CFS|PREEMPT_RT|SCHED_FIFO|SCHED_RR|SCHED_OTHER|SCHED_DEADLINE|chrt|taskset|isolcpus|cyclictest|SystemView|Tracealyzer|proptest|Hypothesis|pytest|unittest|jest|vitest|GoogleTest|Catch2|ctest|llvm-cov|tarpaulin|gcov|lcov|flaky|HIL|mutation)\b"
    r"|\bR06-[A-Z]{2}-\d{2}-\d{3}\b|\bD\d{2}-(?:new|deepen)-\d{3}\b|\bR06-\d{3}\b"
    r"|crate::[A-Za-z_][A-Za-z0-9_:]*|\b(?:super|self)::[A-Za-z_][A-Za-z0-9_:]*|\b(?:Cargo\.toml|Cargo\.lock|lib\.rs|main\.rs|mod\.rs|build\.rs)\b"
    r"|#\[(?:test|cfg\([^)\]]*\)|derive\([^)\]]*\)|should_panic|ignore|doc|inline|allow\([^)\]]*\))\]"
    r"|\b(?:assert_eq!|assert_ne!|assert!|debug_assert!|cargo\s+(?:test|fmt|clippy|doc|bench|build|check|new|add)|--(?:all-)?features|--no-default-features)\b"
    r"|\b(?:tests|benches|examples|src)/[A-Za-z0-9_./-]+"
    r"|\b(?:xTaskCreate|vTaskDelay|xQueueCreate|xSemaphoreCreateMutex|xTaskNotifyGive|k_thread_create|k_mutex_lock|k_sem_take|k_sleep|esp_timer_create|gpio_set_irq_enabled)\b"
    r"|优先级继承|优先级反转|任务通知|事件组|临界区|栈溢出|看门狗|中断优先级|上下文切换|抢占优先级|子优先级|就绪队列|时间片|内存屏障|缓存一致性"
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
            txt = WS_RE.sub(" ", re.sub(r"R0[1-6][-A-Z0-9_]*|《[^》]*》", "", body_cache[rel]))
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


def collect_r06_a(docs):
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
                if top.startswith("r06-") or str(fm.get("deepened_in") or "") == "第2层R06" or str(fm.get("round") or "").upper() == "R06":
                    files.append(rel)
    return files


def collect_r06_b(docs):
    out = []
    for rel in list_md(docs, "software/rust"):
        base = os.path.basename(rel)
        if base.startswith("r06-") and not base.startswith("index."):
            out.append(rel)
    return out


def collect_r06_d(docs):
    out = []
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = sorted(d for d in dns if not d.startswith((".", "_")))
        for f in sorted(fns):
            if f.startswith((".", "_")) or not EXT_RE.search(f):
                continue
            rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if f.startswith("r06-") or re.search(r"(?m)^round:\s*['\"]?R06['\"]?\s*$", head) or "deepened_in_r06" in head or "round/r06" in head or "第2层R06" in head:
                out.append(rel)
    return out


def effective_body(rel, body, branch):
    if branch == "A":
        parts = rel.split("/")
        top = parts[1] if len(parts) > 2 else ""
        if not top.startswith("r06-"):
            m = re.search(r"(?m)^##\s*第 2 层 R06 深化说明\s*$", body)
            if m:
                body = body[m.start():]
    elif branch == "D":
        if not os.path.basename(rel).startswith("r06-"):
            m = re.search(r"(?m)^##\s*第\s*2\s*层\s*R06", body)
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
        fact_counts.append(len(FACT_RE.findall(body)) + len(FACT_R06_EXTRA.findall(body)))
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
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    a_r06 = collect_r06_a(docs)
    b_r06 = collect_r06_b(docs)
    d_r06 = collect_r06_d(docs)
    reports = {
        "A_R06": analyze(a_r06, docs, "A", "A 软硬件 wiki R06"),
        "B_R06": analyze(b_r06, docs, "B", "B Rust 教程 R06"),
        "D_R06": analyze(d_r06, docs, "D", "D AI 辅助开发 R06"),
    }
    # R05 已计轮基线（docs/结构与工具链说明（第2层·R05）.md 与 R05 汇总复核报告实测）
    baseline = {
        "A_R05": {"files": 6720, "skeleton_top_share": round(1/6720, 4), "similarity_sample": {"mean": 0.1643, "max": 0.3787},
                  "fact_density": {"avg": 276.36, "per_1k_cjk": 99.16, "min": 190}},
        "B_R05": {"files": 820, "skeleton_top_share": round(1/820, 4), "similarity_sample": {"mean": 0.1393, "max": 0.2824},
                  "fact_density": {"avg": 122.18, "per_1k_cjk": 27.67, "min": 58}},
        "D_R05": {"files": 820, "skeleton_top_share": 0.0012, "similarity_sample": {"mean": 0.1186, "max": 0.3677},
                  "fact_density": {"avg": 272.24, "per_1k_cjk": 75.30, "min": 125}},
        "method_note": "5-gram 抽样沿用 R05 确定性 60 页切片算法（1,770 对）；事实密度在本脚本统一 FACT_RE + R06 扩展词口径下重算，与 R05 记录口径可能略有差异，但门禁仍要求不低于 R05 已记录值且 min≥8",
    }
    errors = []
    warnings = []
    for key, rep in reports.items():
        base = baseline.get(key.replace("R06", "R05"))
        if not rep["files"]:
            errors.append(f"{key} 未找到 R06 文件")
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
                errors.append(f"{key} 标题骨架最高簇占比 {rep['skeleton_top_share']} 高于 R05 {base['skeleton_top_share']}")
            if rep["skeleton_top_share"] > 0.05:
                errors.append(f"{key} 标题骨架聚集 {rep['skeleton_top_share']} > 5%")
            if rep["fact_density"]["avg"] < base["fact_density"]["avg"]:
                errors.append(f"{key} 事实密度均值 {rep['fact_density']['avg']} 低于 R05 {base['fact_density']['avg']}")
            if rep["fact_density"]["per_1k_cjk"] < base["fact_density"]["per_1k_cjk"]:
                errors.append(f"{key} 每千字事实密度 {rep['fact_density']['per_1k_cjk']} 低于 R05 {base['fact_density']['per_1k_cjk']}")
            # B/D 5-gram 均值与最大值必须严格低于 R05；A 不得超过 R05
            mean_cmp = rep["similarity_sample"]["mean"] >= base["similarity_sample"]["mean"] if key.startswith(("B_", "D_")) else rep["similarity_sample"]["mean"] > base["similarity_sample"]["mean"]
            max_cmp = rep["similarity_sample"]["max"] >= base["similarity_sample"]["max"] if key.startswith(("B_", "D_")) else rep["similarity_sample"]["max"] > base["similarity_sample"]["max"]
            if mean_cmp:
                errors.append(f"{key} 5-gram 均值 {rep['similarity_sample']['mean']} 未低于 R05 {base['similarity_sample']['mean']}（微升退回）")
            if max_cmp:
                errors.append(f"{key} 5-gram 最大值 {rep['similarity_sample']['max']} 未低于 R05 {base['similarity_sample']['max']}（微升退回）")
        if key.startswith("D_"):
            if rep["files"] != 820:
                errors.append(f"{key} 页数 {rep['files']} != 820")
            if not rep["values_source"]:
                pass
        if key.startswith("A_"):
            if rep["files"] != 6720:
                errors.append(f"{key} 页数 {rep['files']} != 6720")
            if rep["values_source"]:
                total_vs = sum(rep["values_source"].values())
                if total_vs < 6720:
                    errors.append(f"{key} values_source 标注 {total_vs} < 6720")
        if key.startswith("B_"):
            if rep["files"] != 820:
                errors.append(f"{key} 页数 {rep['files']} != 820")
    generic = generic_template_stats(a_r06, docs)
    if generic["pages_with_template"] > max(5, int(0.005 * max(1, len(a_r06)))):
        errors.append(f"A 通用教学模板句命中 {generic['pages_with_template']} 页 / {generic['total_occurrences']} 次，超过 0.5% 页面上限")
    for key, rep in reports.items():
        if not rep["files"]:
            continue
        docs_checked = {"A": a_r06, "B": b_r06, "D": d_r06}[key[0]]
        vt = 0
        vs = 0
        for rel in docs_checked:
            head = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read(12000)
            if re.search(r"(?m)^verified_at:\s*['\"]?2026-12-17['\"]?\s*$", head):
                vt += 1
            if re.search(r"(?m)^values_source:\s*\S+", head):
                vs += 1
        rep["verified_at_2026_12_17"] = vt
        rep["values_source_count"] = vs
        if key.startswith("D_") and vt != rep["files"]:
            errors.append(f"{key} verified_at=2026-12-17 覆盖 {vt}/{rep['files']}")
        if key.startswith("A_") and vs != rep["files"]:
            errors.append(f"{key} values_source 覆盖 {vs}/{rep['files']}")
    result = {"ok": not errors, "generated_by": "tools/check_r06_quality.py",
              "reports": reports, "r05_baseline_compare": baseline, "a_generic_template": generic,
              "errors": errors, "warnings": warnings}
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
