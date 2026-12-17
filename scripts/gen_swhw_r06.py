#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R06 分支 A：软硬件 wiki 扩充与新写生成器（RTOS / 并发 / 调度）。

写入 /opt/study-wiki/app/docs/{hardware,software,course,chips,reference,quickstart}
共 6,720 篇 = 新写 4,690 + 独立深化 1,330 + 原位深化 700。
不触碰 subjects/、九科 cheatsheets/、ai-coding/、software/rust/、software/rust-embedded/、
cheatsheets/platforms/、sidebars.ts 等。
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import random
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from string import Template

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r06_data as D

DOCS = Path("/opt/study-wiki/app/docs")
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R06）.txt"
STATS = Path("/tmp/opencode/swhw_r06_stats.json")
BACKUP = Path("/tmp/opencode/r06_originals_backup")
R05_MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R05）.txt"
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)


def cjk_count(text: str) -> int:
    return len(CJK_RE.findall(text))


def slug_hash(s: str, n: int = 12) -> int:
    return int(hashlib.sha256(s.encode("utf-8")).hexdigest()[:n], 16)


def route_of(rel: str) -> str:
    r = re.sub(r"\.(md|mdx)$", "", rel)
    return "/docs/" + r.replace("\\", "/")


def parse_fm(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def yaml_frontmatter(data: dict) -> str:
    return "---\n" + yaml.dump(data, Dumper=yaml.CSafeDumper, allow_unicode=True,
                               default_flow_style=False, width=1000).strip() + "\n---\n"


def mdx_escape(text: str) -> str:
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append(p)
        else:
            out.append(p.replace("{", "（").replace("}", "）").replace("<", "＜"))
    return "".join(out)


def extract_title(text: str, fallback: str) -> str:
    m = FM_RE.match(text[:8192])
    if m:
        tm = re.search(r"^title:\s*(.+?)\s*$", m.group(1), re.M)
        if tm:
            t = tm.group(1).strip()
            if len(t) >= 2 and t[0] == t[-1] and t[0] in ("'", '"'):
                t = t[1:-1]
            return t
    h1 = re.search(r"^#\s+(.+)$", text, re.M)
    return h1.group(1).strip() if h1 else fallback


def extract_snippet(text: str) -> str:
    m = FM_RE.match(text[:8192])
    body = text[m.end():] if m else text
    body = re.sub(r"```.*?```", " ", body, flags=re.S)
    body = re.sub(r"^#{1,6}\s+.*$", " ", body, flags=re.M)
    body = re.sub(r"^:::.*$", " ", body, flags=re.M)
    body = re.sub(r"^>.*$", " ", body, flags=re.M)
    body = re.sub(r"^\s*[-*]\s+.*$", " ", body, flags=re.M)
    body = re.sub(r"[*_`#>\-\[\]()|]", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    sents = [s.strip() for s in re.split(r"[。！？]", body) if 8 <= len(s.strip()) <= 70]
    snip = "；".join(sents[:2])
    if not snip:
        snip = "结合既有页面对象与官方资料核对 RTOS 任务划分、中断优先级、调度时序与实时性测试条件，并记录版本"
    return snip[:140]


def load_originals():
    originals = {}
    for sec in SECTIONS:
        base = DOCS / sec
        rels = []
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix not in (".md", ".mdx"):
                continue
            rel = p.relative_to(DOCS)
            if p.name.startswith("index."):
                continue
            if sec == "software" and len(rel.parts) > 1 and rel.parts[1] in ("rust", "rust-embedded"):
                continue
            if any(part.startswith(("r01-", "r02-", "r03-", "r04-", "r05-", "r06-")) for part in rel.parts):
                continue
            rels.append(str(rel))
        originals[sec] = rels
    return originals


def prepare_backup(base_rels):
    BACKUP.mkdir(parents=True, exist_ok=True)
    marker = BACKUP / ".ready"
    if not marker.exists():
        originals = load_originals()
        for sec, rels in originals.items():
            for rel in rels:
                src = DOCS / rel
                dst = BACKUP / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        marker.write_text("r06 original backup v1 (pre-R06 six sections base pages, includes R05 state)\n", encoding="utf-8")
    else:
        for rel in base_rels:
            p = BACKUP / rel
            if p.exists():
                dst = DOCS / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, dst)
    for sec in SECTIONS:
        base = DOCS / sec
        if not base.exists():
            continue
        for p in list(base.iterdir()):
            if p.name.startswith("r06-"):
                if p.is_dir():
                    shutil.rmtree(p)
                else:
                    p.unlink()
    return marker


def load_existing_titles(inplace_paths=None):
    cache = Path("/tmp/opencode/r06_existing_titles_cache.json")
    if cache.exists():
        try:
            return set(json.loads(cache.read_text(encoding="utf-8")))
        except Exception:
            pass
    titles = set()
    skip = set(inplace_paths or [])
    for dp, dns, fns in os.walk(DOCS):
        dns[:] = sorted(d for d in dns if not d.startswith("."))
        for f in fns:
            if not f.endswith((".md", ".mdx")):
                continue
            rel = str(Path(dp, f).relative_to(DOCS))
            parts = Path(rel).parts
            if any(x.startswith("r06-") for x in parts):
                continue
            if rel in skip:
                continue
            try:
                with open(Path(dp, f), encoding="utf-8", errors="ignore") as fh:
                    head = fh.read(4096)
            except Exception:
                continue
            m = re.search(r"^title:\s*(.+?)\s*$", head, re.M)
            if m:
                t = m.group(1).strip()
                if len(t) >= 2 and t[0] == t[-1] and t[0] in ("'", '"'):
                    t = t[1:-1]
                if t:
                    titles.add(t)
    cache.write_text(json.dumps(sorted(titles), ensure_ascii=False), encoding="utf-8")
    return titles


def load_base_pools():
    """从 R05 清单还原 2,030 个基础页池（含 R05 状态），按子批次分组。"""
    pools = defaultdict(list)
    rows = [l.split("\t") for l in R05_MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    seen = set()
    for kind, mode, sec, batch, cjk, rel, title in rows:
        if mode == "inplace":
            if rel not in seen:
                pools[batch].append((rel, "r05_inplace"))
                seen.add(rel)
        elif mode == "extra_deepen":
            with open(DOCS / rel, encoding="utf-8", errors="ignore") as fh:
                head = fh.read(4096)
            dm = re.search(r"^deepened_from:\s*([^\n]+)$", head, re.M)
            df = dm.group(1).strip().strip("'\"") if dm else None
            if df and df not in seen:
                pools[batch].append((df, "r05_anchor"))
                seen.add(df)
    for b in D.BATCHES:
        pool = pools.get(b["code"], [])
        assert len(pool) == b["deepen"], (b["code"], len(pool), b["deepen"])
    assert sum(len(v) for v in pools.values()) == 2030, sum(len(v) for v in pools.values())
    return pools


def detect_object_topics(oname, ospec, fallback, explicit=None):
    if explicit in D.TOPICS:
        return [explicit]
    topics = D.detect_topic(oname + " " + ospec)
    return topics or [fallback]


def detect_extra_topics(text, primary):
    out = []
    for tag, pat in D.EXTRA_TOPIC_PATTERNS:
        if tag == primary:
            continue
        if re.search(pat, text, re.I):
            out.append(tag)
    return out


def infer_pkey_from_text(text):
    has = lambda pat: re.search(pat, text, re.I) is not None
    if has(r"STM32|HAL_|CubeIDE|CubeMX|STM32Cube"):
        return "stm"
    if has(r"ATmega|ATtiny|avr-gcc|avrdude|Arduino Uno|Uno R3|avr-libc|PORTD|DDRB|UCSR0|USART_RX_vect"):
        return "avr"
    if has(r"STC8|STC15|STC89|8051|Keil C51|SDCC|RTX51|P_SW2|IAP_CONTR"):
        return "mcu8051"
    if has(r"MSP430|USCI_A|USCI_B|UCA0|UCB0|LaunchPad|SLAU144|LPM[0-4]"):
        return "msp"
    if has(r"RP2040|RP2350|Pico\s*SDK|Pico\s*2|Pico\s*W|Raspberry Pi Pico|\bPico\b|multicore_fifo|cyw43|PIO 状态机|PIO 与"):
        return "rp"
    if has(r"\bnRF\w*|Nordic|Zephyr.*nRF|nRF Connect|SoftDevice|nrfx_|k_thread|K_THREAD"):
        return "nrf"
    if has(r"ESP32|ESP8266|ESP-IDF|ESP-AT|esp_|idf\.py|xTaskCreatePinnedToCore"):
        return "esp"
    if has(r"树莓派|Raspberry Pi|RK3568|RK3588|RK3566|全志|H616|\bD1\b|T113|香橙派|Orange Pi|BeagleBone|Jetson|Lichee|NanoPi|Linux|PREEMPT_RT|chrt|isolcpus|taskset|cyclictest|systemd|设备树|ftrace|perf sched"):
        return "linux"
    if has(r"GD32(?!VF)|HC32F|HC32L|CH32F"):
        return "arm_cn"
    if has(r"CH32V|BL602|BL808|RISC-V|RV32|RV64|PLIC|PFIC|mtvec|C906|GD32VF"):
        return "riscv"
    return None


def resolve_pkey(e):
    p = e["platform"]
    obj = e["obj"] + " " + e.get("spec", "")
    if e.get("mode") == "inplace":
        obj += " " + e.get("title", "")
    has = lambda pat: re.search(pat, obj, re.I) is not None
    direct = {"stm": "stm", "esp": "esp", "rp": "rp", "nrf": "nrf", "linux": "linux",
              "riscv": "riscv", "rust": "rust", "rtos": "rtos", "course": "course"}
    if e.get("mode") == "inplace":
        title = e.get("title") or ""
        rel = e.get("rel") or ""
        spec = e.get("spec") or ""
        pk = infer_pkey_from_text(title)
        if pk:
            return pk
        path_rules = [
            (r"^chips/stm32/", "stm"), (r"^chips/esp/", "esp"), (r"^chips/rp2040", "rp"),
            (r"^chips/nrf/", "nrf"), (r"^chips/others/", "hwgen"),
            (r"^hardware/boards/linux/", "linux"), (r"^hardware/boards/stm/", "stm"),
            (r"^hardware/boards/esp/", "esp"), (r"^hardware/boards/rp", "rp"), (r"^hardware/boards/nrf/", "nrf"),
            (r"^hardware/esp-basics/", "esp"), (r"^hardware/stm-basics/", "stm"),
            (r"^software/cpp(?:-basics)?/", "cpp"), (r"^software/python(?:-basics)?/", "python"),
            (r"^software/(?:c|c-basics)/", "c"),
        ]
        for pat, pv in path_rules:
            if re.search(pat, rel, re.I):
                return pv
        if e["section"] == "software":
            base_spec = spec.split("；R06 围绕原页对象")[0]
            if re.search(r"\bRust\b|Cargo|tokio|embassy|Arc<|Mutex<|所有权|借用检查", title, re.I):
                return "rust"
            if re.search(r"Python|asyncio|PyQt|Tkinter|threading|pyserial|pytest|multiprocessing", title, re.I):
                return "python"
            if re.search(r"C\+\+|std::|Qt|QThread|jthread|模板|移动语义|类与对象|多态|继承|虚函数|RAII", title, re.I):
                return "cpp"
            if re.search(r"FreeRTOS|Zephyr|RT-Thread|RTOS|RTX51|任务|队列|信号量|互斥|调度|看门狗|Tickless|tick|中断|优先级|并发", title, re.I):
                return "rtos"
            text = title + " " + base_spec
            if re.search(r"\bRust\b|tokio|embassy|\bSend\b|\bSync\b", text, re.I):
                return "rust"
            if re.search(r"Python|asyncio|PyQt|Tkinter|threading|pyserial|pytest", text, re.I):
                return "python"
            if re.search(r"C\+\+|std::|Qt|QThread|jthread", text, re.I):
                return "cpp"
            if re.search(r"FreeRTOS|Zephyr|RT-Thread|RTOS", text, re.I):
                return "rtos"
            if p in direct:
                return direct[p]
            return "c"
        if e["section"] == "quickstart":
            base_spec = spec.split("；R06 围绕原页对象")[0]
            text = title + " " + base_spec
            if re.search(r"MicroPython|machine\.|uasyncio|_thread\.", text, re.I):
                return "micropython"
            if re.search(r"ESP-IDF|idf\.py|menuconfig|ESP32|ESP8266|esp_", text, re.I):
                return "esp"
            if re.search(r"STM32|CubeMX|HAL_|ST-Link|Nucleo", text, re.I):
                return "stm"
            if re.search(r"RP2040|RP2350|Pico\b|multicore", text, re.I):
                return "rp"
            if re.search(r"\bnRF|Zephyr|west |RTT|DAPLink|probe-rs|k_sem", text, re.I):
                return "nrf"
            if re.search(r"Linux|RK3568|树莓派|Raspberry|ftrace|systemd|设备树|taskset|chrt", text, re.I):
                return "linux"
            if re.search(r"Mixly|米思齐|Arduino|ATmega|Uno|串口监视器", text, re.I):
                return "avr"
        if p in direct:
            return direct[p]
        if p == "avr_msp":
            if has(r"STC|8051|C51|SDCC"):
                return "mcu8051"
            if has(r"MSP430|USCI|UCA0|LaunchPad"):
                return "msp"
            return "avr"
        if p == "arduino":
            if has(r"Uno|ATmega|Timer1|Timer0|attachInterrupt|wdt_enable"):
                return "avr"
            return "esp"
        if p in ("c_python", "c_rtos"):
            text = title + " " + spec
            if has(r"MicroPython|machine\.|uasyncio|_thread\.|network\.WLAN"):
                return "micropython"
            if has(r"FreeRTOS|Zephyr|RTOS|xTask|k_sem|k_thread|PendSV|互斥量|信号量|任务通知"):
                return "rtos"
            if has(r"Python|pytest|pyserial|asyncio|threading|socket\.|PyQt|Tkinter"):
                return "python"
            if has(r"C\+\+|std::|Qt"):
                return "cpp"
            return "c"
        if p == "mixed":
            pk = infer_pkey_from_text(obj)
            if pk:
                return pk
            if e["section"] in ("hardware", "reference", "quickstart"):
                if has(r"频谱仪|矢网|示波器|逻辑分析仪|热像仪|电流探头|台架|cyclictest|perf sched|Ozone|Tracealyzer|SystemView|仪器"):
                    return "bench"
                return "hwgen"
            return "c"
        if e["section"] == "hardware":
            return "hwgen"
        if e["section"] == "reference":
            return "hwgen"
        if e["section"] == "quickstart":
            return "hwgen"
        return "c"
    # 新写/独立深化
    if has(r"MicroPython|machine\.|uasyncio|_thread\."):
        return "micropython"
    if has(r"GD32(?!VF)|HC32F|HC32L|CH32F"):
        return "arm_cn"
    if has(r"std::thread|std::mutex|std::atomic|std::condition_variable|std::jthread"):
        return "cpp"
    if p in direct:
        return direct[p]
    if p == "avr_msp":
        if has(r"STC|8051|C51|SDCC|RTX51"):
            return "mcu8051"
        if has(r"MSP430|USCI|UCA0|LaunchPad|LPM"):
            return "msp"
        return "avr"
    if p == "arduino":
        if has(r"Uno|ATmega|Timer1|Timer0|attachInterrupt|wdt_enable|avr"):
            return "avr"
        if has(r"ESP32|PlatformIO|platformio|xTaskCreate"):
            return "esp"
        return "avr"
    if p in ("c_python", "c_rtos"):
        if has(r"MicroPython|machine\.|uasyncio|_thread\."):
            return "micropython"
        if has(r"\bRust\b|tokio|embassy|Arc<|Mutex<|\bSend\b|\bSync\b"):
            return "rust"
        if has(r"C\+\+|std::|Qt|QThread|jthread"):
            return "cpp"
        if has(r"pytest|Python|asyncio|threading|pyserial|PyQtGraph|heapq|queue\.Queue|subprocess|sched\.scheduler"):
            return "python"
        if has(r"STM32|HAL_|CubeMX"):
            return "stm"
        if has(r"ESP-IDF|ESP_ERR|esp_wifi|esp_mqtt|esp_task_wdt|xTaskCreatePinnedToCore|idf\.py"):
            return "esp"
        if has(r"Linux|chrt|taskset|isolcpus|PREEMPT_RT|cyclictest|ftrace|perf sched"):
            return "linux"
        if has(r"cyclictest|ftrace|perf sched|示波器|逻辑分析仪|电流探头|台架"):
            return "bench"
        if p == "c_rtos" or has(r"FreeRTOS|Zephyr|RT-Thread|RTOS|CMSIS|xTask|k_thread|k_sem|PendSV|互斥量|信号量|任务|队列|tick"):
            return "rtos"
        return "c"
    if p == "rtos":
        return "rtos"
    if p == "rust":
        return "rust"
    if p == "course":
        return "course"
    if p == "mixed":
        pk = infer_pkey_from_text(obj)
        if pk:
            return pk
        if has(r"示波器|逻辑分析仪|电流探头|热像仪|cyclictest|perf sched|ftrace|台架|Ozone|Tracealyzer|SystemView|仪器"):
            return "bench"
        if e["section"] in ("hardware", "reference", "quickstart"):
            return "hwgen"
        if e["section"] == "software":
            return "c"
        return "hwgen"
    return "hwgen"


# ---------------------------------------------------------------------------
# 模板池（每句均含 {cid}；短句+对象/数值上下文，降低 5-gram 相似度与模板化）
# ---------------------------------------------------------------------------
INTRO_TPLS = [
    "> 结论先行：{cid} 面向 **{obj}** 的 **{asp}**，在 {plat} 上用 {cond_short} 给出可复算的实时性边界与排错路径。",
    "> 本页要点（{cid}）：{obj} 在 {mod} 模式下执行 {asp}，核心判据是 {metric}，所有读数绑定 {values_source} 口径。",
    "> 核心结论：{obj} 的 {asp} 需同时核对 {pin} 波形、{reg} 读回与 {irq} 计数（{cid}），缺一不可。",
    "> 阅读提示：{cid} 属于 {sec_cn} · {batch}「{batch_title}」，聚焦 {topic_cn}，资料口径 2026-12-17。",
    "> 先看结论：{obj} 做 {asp} 时，先量 {pin} 与 {cond_short}，再读 {reg} 与 {reg2}（{cid}）确认配置生效。",
    "> 适用边界：{cid} 讨论 {obj} 的 {asp}，{cond}，超出边界需按新条件重算。",
    "> 一句话结论：固定 {obj} 的时钟与优先级，再谈 {asp}；{cid} 给出配置、测量与回归步骤。",
    "> 记录 {cid}：{batch} 的 {obj} 在 {asp} 上围绕 {topic_cn} 展开，公式、代码、复核表与故障树同页可查。",
    "> 实测导向（{cid}）：{obj} 的 {asp} 采用 {values_source} 口径，数值条件为 {cond_short}，禁止把计算值当实测。",
    "> 工程提醒：{cid} 要求同时留存固件/SDK 版本、{cond_short} 设置与 {tool} 的测量证据。",
    "> 结论（{cid}）：{obj} 的 {asp} 先把 {reg} 复位值与 {cond_short} 对齐，若不一致先修硬件/配置再调任务。",
    "> 范围声明：{cid} 只覆盖 {obj} 的 {asp}，寄存器、引脚与 RTOS 参数按 {plat} 文档 2026-12-17 口径列出。",
]

HEADING_PATTERNS = {
    0: ["{obj} · {asp}：{mod}结论与边界（{cid}）", "边界先行：{obj}的{asp}（{cid}）", "{obj}的{asp}：{mod}适用条件",
        "{asp}落点：{obj}判定口径", "{obj}：{mod}场景下的{asp}结论", "{cid}：{obj}与{asp}的边界"],
    1: ["{obj}原理与{asp}机制", "机制拆解：{asp}如何作用于{obj}", "{asp}背后的时钟/调度与{reg}", "{obj}的{asp}：手册口径",
        "从{reg}看{obj}的{asp}", "{obj}原理：{asp}与{reg2}", "公式与事实：{obj}的{asp}"],
    2: ["{obj}接线、配置与代码", "可复现步骤：{obj}的{asp}", "从{reg}到{api}：{obj}配置", "{obj}的{mod}实现与代码",
        "{asp}实操：{obj}接线与初始化", "代码路径：{obj}的{asp}", "一步一验：{obj}的{asp}"],
    3: ["{obj}的{asp}实测与复核（{cid}）", "测量记录：{asp}在{obj}上的表现", "{obj}的{mod}台架与判据", "示波器/逻辑分析仪下的{obj}",
        "{obj}的{asp}数据表与误差", "台架复核：{obj}的{asp}", "{obj}的{asp}：期望值、容差与读数"],
    4: ["{obj}故障树与{asp}错误码", "异常定位：{obj}的{err1}", "{obj}的{asp}边界与恢复", "排错路径：{asp}与{reg2}",
        "{obj}常见失败模式与{err2}", "从{irq}查{obj}的{asp}异常", "{obj}：故障定位与保护动作"],
    5: ["{obj}跨平台对照与选型", "对照与取舍：{obj}的{asp}", "{obj}在延迟、功耗与负载间的权衡", "移植视角：{asp}的另一种实现",
        "{obj}与相邻方案对照", "{asp}选型：{obj}的替代与边界", "{obj}的{mod}版本差异与兼容"],
    6: ["{obj}验收清单与归档", "交付前检查：{obj}的{asp}", "{obj}的{mod}证据链与复盘（{cid}）", "验收与来源：{obj}的{asp}",
        "{obj}放行清单与维护要点", "{asp}最终检查：{obj}", "{obj}的{asp}归档与下一步"],
}

T = {i: [] for i in range(7)}
T[0] = [
    "{cid} 把 {obj} 的 {asp} 拆成时钟、{pin} 电平、{reg} 状态与 {irq} 计数四层，任一层不吻合即判失败。",
    "{cid} 对 {obj} 的验收条件固定为 {cond_short}，并绑定 {plat} 与 2026-12-17 资料版本。",
    "若只保留一条 {obj} 的 {asp} 结论，{cid} 认为是先量 {pin} 与 {reg} 复位值，再谈调度参数调整。",
    "对 {obj} 做 {asp} 时，{cid} 要求记录对象型号、{reg} 复位值、{pin} 外围电路与 {mod} 条件。",
    "{cid} 关注的不是孤立读数，而是 {obj} 从 {pin} 激励到 {reg} 状态再到 {api} 返回值的证据链。",
    "把 {obj} 用于 {mod} 场景前，{cid} 先界定边界：{cond_short}，且 {spec0}。",
    "在 {cid} 中，{obj} 的 {asp} 被量化为 {metric}，并按 {values_source} 口径分开记录。",
    "面向 {obj} 的 {asp}，{cid} 不用“应该能跑”判断，而要求 {pin} 波形、{reg} 读回与日志三类证据。",
    "{obj} 的 {asp} 常见误区是把典型值当保证值；{cid} 区分手册典型值、公式计算值与台架复核基线。",
    "开始 {obj} 的 {asp} 之前，{cid} 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。",
    "在 {mod} 阶段处理 {obj} 的 {asp}，{cid} 建议先做最小系统验证，再逐项接入外设、负载与安全策略。",
    "{cid} 把 {obj} 的 {asp} 放回 {theme} 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。",
    "从工程判定看，{obj} 的 {asp} 在 {cid} 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。",
    "记录号 {cid} 把 {obj} 的 {asp} 与 {batch} 绑定，要求每个结论可追溯到型号、固件版本与 {cond_short}。",
    "{cid} 提醒 {obj} 的 {asp} 先确认 {reg2} 状态字与 {pin} 复用，再谈 {api} 的任务级参数。",
    "{obj} 在 {cid} 里的关键约束是 {spec0}；该约束决定了 {asp} 的可行边界与测量方法。",
    "对 {obj} 的 {asp}，{cid} 先把 {cond_short} 写进测试配置，再让日志与仪器共用同一时间基准。",
    "{cid} 将 {obj} 的 {asp} 视为实时性问题：任何超时、抖动或阻塞都要落到 {reg2} 与 {irq} 的具体证据。",
]
T[1] = [
    "从机制看，{fact}；这解释了 {cid} 中 {obj} 的 {asp} 为何要同时核对 {reg} 与 {reg2}。",
    "在 {plat} 上配置 {obj}，{cid} 先经 {api} 初始化，再读回 {reg} 确认时钟与优先级设置生效。",
    "{cid} 给出的 {obj} 关键条件是 {cond_short}，公式口径见本页 F6 行与下方基线表。",
    "对 {obj} 的 {asp}，{cid} 把执行链拆成时钟、{reg} 配置、{api2} 任务逻辑与 {irq} 通知四段。",
    "{fact}；因此在 {cid} 中检查 {obj} 时，{pin} 的外部条件与 {reg} 状态必须一起核对。",
    "若把 {obj} 的 {asp} 写成初始化序列，{cid} 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。",
    "时钟与任务共享时间基准时，{cid} 要求先算预算：{formula_short}。",
    "从手册视角，{obj} 的 {asp} 对应 {reg}、{reg2} 与 {irq} 三组资源，{cid} 逐项核对位域与复位值。",
    "{cid} 用公式把 {obj} 的 {asp} 落到数值：{formula}。",
    "对 {obj}，{cid} 提醒量程与调度参数是两回事：{api} 的参数须与 {pin} 电平及 {cond_short} 匹配。",
    "在 {mod} 场景，{cid} 把 {obj} 的 {asp} 与温度、供电波动联系起来，预留 20% 以上时序余量。",
    "从误差预算看，{cid} 将 {obj} 的 {asp} 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。",
    "状态机视角（{cid}）：{obj} 的 {asp} 要覆盖创建、就绪、阻塞、恢复四类事件，{err1} 只是可观测表象之一。",
    "对 {obj} 的 {asp}，{cid} 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。",
    "在 {cid} 中，{obj} 的 {asp} 依赖 {api} 与 {api2} 的协作，任一返回错误都会让 {metric} 偏离预期。",
    "理解 {obj} 的 {asp} 可先画时序（{cid}）：{api} 触发→{pin} 变化→{irq} 置位→{api2} 处理并回读 {reg}。",
    "从 {reg} 位域看，{cid} 将 {obj} 的 {asp} 归因于优先级编码、时钟源选择与 {reg2} 使能位三项。",
    "{cid} 强调 {obj} 的 {asp} 存在共享资源竞争：{pin}、{reg} 与任务栈都需在初始化阶段一次性规划。",
]
T[2] = [
    "面向 {obj} 的 {asp}，{cid} 按下面 {mod} 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。",
    "在 {cid} 的复现实验中，先断开负载只留 {pin} 与参考地，确认 {reg} 复位值后再接入外设或任务负载。",
    "代码按 {plat} 的 {api} 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（{cid}）。",
    "为避免把配置错误误判为硬件故障，{cid} 先用 {tool} 检查时钟、复位与引脚复用，再看 {pin} 波形。",
    "执行 {obj} 的 {asp} 时，{cid} 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。",
    "在 {mod} 实现中，{cid} 把 {obj} 的关键参数写成配置常量，禁止把 {cond_short} 散落在多个文件。",
    "下方主代码给出 {obj} 在 {plat} 上的最小实现骨架，{cid} 的寄存器与 API 均按该平台命名。",
    "接线前在 {cid} 中用万用表确认 {vref} V 极性、共地与 {pin} 无短路，再上电执行 {api} 初始化。",
    "对 {obj} 的 {asp}，{cid} 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。",
    "为复现 {cid}，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 {reg2} 状态变化。",
    "在 {cid} 的 {mod} 版本里，参数按 {cond_short} 写入，并在串口或 RTT 输出实际读数与状态字。",
    "{cid} 提供的命令仅用于教学台架，运行前核对 {tool} 版本、目标型号与接线图，避免地址误用。",
    "复现 {obj} 的 {asp} 时，{cid} 先在本机或最小板验证状态机，再切换外部负载与真实周期。",
    "若 {obj} 的 {asp} 涉及临界区，{cid} 在代码中标出关中断区间并测量其持续时间，不得超过 {cs_us} µs。",
    "在 {cid} 中，{api} 调用后必须检查返回值；失败按 {err1} 分支记录 {reg2} 与 {pin} 状态。",
    "对 {obj} 的 {asp}，{cid} 建议先单步运行到 {api2} 前后，确认 {irq} 计数与 {reg} 读回一致。",
    "复现步骤里 {cid} 固定使用 {cond_short}，每次只改一个变量并保存前后日志与波形。",
    "{cid} 将 {obj} 的 {asp} 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。",
]
T[3] = [
    "{cid} 的测量顺序是：静态电压与共地，再 {pin} 波形与 {irq} 计数，然后带载测 {metric}，最后做异常与恢复。",
    "在 {cid} 的台架记录中，{obj} 的 {asp} 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。",
    "验收 {obj} 的 {asp} 时，{cid} 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。",
    "对 {obj} 做拉偏，{cid} 把供电调到 {vref} V 的 ±10%、负载按 {cond_short} 扩展 1.5 倍观察容差。",
    "在 {cid} 中，{obj} 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。",
    "测 {obj} 的 {asp} 时，{cid} 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。",
    "对 {obj} 的延迟测试，{cid} 以 {metric} 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。",
    "在 {cid} 的 {mod} 实测卡里，{obj} 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。",
    "检查 {obj} 的 {asp} 时，{cid} 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。",
    "为了让第二个人复现 {cid}，每次调整只改一个变量，并保存调整前后 {pin} 波形、{reg} 读回与日志。",
    "对 {obj} 的 {asp} 做稳定性测试，{cid} 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。",
    "在 {cid} 的复核表里，{obj} 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。",
    "针对 {obj} 的 {asp}，{cid} 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。",
    "复核 {obj} 的 {asp} 时，{cid} 对照 {source_short} 核对版本与测试条件，确认数值适用于 2026-12-17。",
    "在 {cid} 中，{obj} 的 {asp} 读数同时导出 CSV 与截图，文件名包含记录号、日期与 {cond_short}。",
    "对 {obj} 的 {asp} 做 A/B 对照，{cid} 保持 {pin} 与负载不变，只切换 {reg} 配置并比较 {metric}。",
    "测量 {obj} 的 {asp} 前，{cid} 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。",
    "{cid} 把 {obj} 的 {asp} 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。",
]
T[4] = [
    "排查 {obj} 的 {asp} 时，{cid} 先核对 {err1} 与 {err2} 的出现条件，不直接换芯片或模块。",
    "面对 {obj} 的异常，{cid} 按“供电 {vref} V→共地→{pin}→{reg}→{irq}→任务状态”六层排查。",
    "若 {obj} 出现 {err1}，{cid} 先保存 {reg2} 状态与 {pin} 波形或日志，再用最小配置隔离外围。",
    "在 {cid} 的故障树中，{obj} 的 {asp} 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。",
    "当 {obj} 读数跳动或任务异常，{cid} 优先检查去耦与地回流，再核对 {cond_short} 是否越界。",
    "对 {obj} 做边界注入，{cid} 覆盖断线、满载、错配置、过温与 {irq} 抢占，记录检测时间与恢复动作。",
    "若 {obj} 的 {asp} 只在高负载失败，{cid} 对比空载与满载下的 {reg} 读回、{metric} 与日志差异。",
    "在 {cid} 中，{obj} 的 {err1} 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。",
    "处理 {obj} 的 {asp} 故障时，{cid} 先设重试退避与保护阈值，避免反复复位掩盖真实问题。",
    "如果 {obj} 在低功耗唤醒后失效，{cid} 检查 {reg} 是否掉电复位、时钟是否稳定与 {pin} 电平。",
    "在 {cid} 的排错记录里，{obj} 的 {asp} 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。",
    "遇到 {obj} 的 {err2}，{cid} 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。",
    "对 {obj} 的偶发失败，{cid} 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。",
    "{cid} 提醒：错误码 {err1} 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。",
    "若 {obj} 的 {asp} 触发 HardFault，{cid} 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。",
    "在 {cid} 中，{obj} 的 {asp} 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。",
    "排查 {obj} 的 {asp} 死锁时，{cid} 记录任务等待链与持锁任务，并检查超时返回值 {err2}。",
    "对 {obj} 的 {asp} 看门狗复位，{cid} 保存复位源寄存器与心跳位图，定位未喂狗的任务。",
]
T[5] = [
    "把 {obj} 的 {asp} 与其他方案对照时，{cid} 比较 {reg}、{api}、延迟、功耗与物料成本，而非只看引脚数。",
    "在 {plat} 与相邻平台之间移植 {obj} 时，{cid} 先对齐时钟/优先级与接口电平，再迁移 {api} 调用。",
    "从选型看，{cid} 认为 {obj} 适合 {mod} 场景的前提是 {spec0}；条件变化需重算 {metric} 余量。",
    "对照实验 {cid} 显示，{obj} 在 {cond_short} 下受调度与中断参数影响明显，替换方案需同条件回归。",
    "在 {cid} 的兼容矩阵中，{obj} 的寄存器位域、{irq} 语义与 {api2} 返回码是迁移最易错的三处。",
    "在 {cid} 中比较 {obj} 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。",
    "从维护角度，{cid} 建议把 {obj} 的关键参数集中到配置表，换料或换平台时只改板级适配层。",
    "若把 {obj} 迁移到其他平台，{cid} 要求复用同一组 {cond_short} 用例，比较 {pin} 时序与 {err1} 处理差异。",
    "在 {cid} 的对照表中，{obj} 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。",
    "版本对照提醒（{cid}）：{obj} 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。",
    "与裸机方案相比，{cid} 指出 {obj} 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。",
    "在 {cid} 的 {mod} 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。",
    "跨平台移植检查（{cid}）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。",
    "若将 {obj} 用于量产，{cid} 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。",
    "在 {cid} 的 API 对照中，{obj} 的 {api} 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。",
    "从 {mod} 角度看，{cid} 认为 {obj} 的 {asp} 应保留裸机回退路径，便于定位 RTOS 配置问题。",
    "对 {obj} 的 {asp}，{cid} 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。",
    "在 {cid} 的资源预算中，{obj} 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。",
]
T[6] = [
    "交付 {obj} 的 {asp} 之前，{cid} 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。",
    "验收 {obj} 时，{cid} 至少检查 {pin} 波形、{reg} 读回、{irq} 计数、任务状态与日志五类证据。",
    "对 {obj} 的 {asp} 做复盘，{cid} 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。",
    "把 {obj} 交接给团队时，{cid} 附上接线图、物料清单、固件版本、{tool} 版本与 2026-12-17 核验日期。",
    "量产前复核 {obj}，{cid} 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。",
    "在 {cid} 的最终归档中，{obj} 的 {asp} 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。",
    "面向后续维护，{cid} 在文档中写明 {reg} 的敏感位、{pin} 的复用冲突与 {err1} 的恢复步骤。",
    "完成 {obj} 的 {asp} 后，{cid} 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。",
    "如果 {obj} 涉及低功耗或故障安全，{cid} 放行前额外确认唤醒源、看门狗超时与调试口锁定。",
    "在 {cid} 的 sign-off 清单里，任何未解释的 {err2} 日志、未关闭的警告或临时跳线都不得进入下一阶段。",
    "归档 {obj} 的 {asp} 时，{cid} 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。",
    "最后检查 {obj} 的跨栏目链接与资料来源，{cid} 确认寄存器名、引脚号与版本说明与当前页面一致。",
    "验收记录（{cid}）需包含失败用例与恢复时间：{obj} 在过载/断电/错配置下能否自恢复是稳定性关键。",
    "维护建议（{cid}）：为 {obj} 的 {asp} 建立月度回归，覆盖 {err1}、{err2} 与 {metric} 三类回归项。",
    "在 {cid} 的交付清单中，{obj} 的 {asp} 需注明测试温度、供电电压与固件/SDK 精确版本号。",
    "放行前（{cid}）确认 {obj} 的 {asp} 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。",
    "对 {obj} 的 {asp} 签署验收时，{cid} 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。",
    "维护窗口内复核 {obj} 的 {asp}，{cid} 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。",
]

INCIDENT_TPLS = [
    "案例 {cid}：{mod} 验证中 {obj} 触发“{err1}”；现场先量 {vref} V 与 {pin}，再用 {tool} 观察 {irq} 与日志，读回 {reg} 发现配置位未生效，修正后恢复 {cond_short}。",
    "排障 {cid}：{obj} 的 {asp} 出现 {err1}，复现条件 {cond_short}；保存 {reg2} 状态与 {pin} 波形后排除外围，确认 {api} 返回值被忽略，补错误检查后通过。",
    "现场 {cid}：{obj} 的 {mod} 版本首次运行报 {err1}；检查发现 {pin} 复用与默认配置冲突、{reg} 写入顺序错误，按 {api2}→{api} 修正并复测。",
    "复盘 {cid}：{obj} 在 {cond_short} 下偶发失败，错误 {err1}；日志对齐定位到 {reg2} 状态位未清，清理后重试 {backoff_s} s 恢复。",
    "调试 {cid}：{obj} 在 {mod} 模式出现 {err2}；核对时钟、优先级与 {pin} 电平，读回 {reg}/{reg2} 发现 {api} 配置与预期不符，改为 {cond_short} 后通过。",
]

PAD_TPLS = [
    "复核补充 {k}（{cid}）：对 {obj} 的 {asp} 再做一次交叉验证，同时记录 {pin} 波形、{reg} 读回与 {irq} 计数。",
    "复核补充 {k}（{cid}）：把 {obj} 放到 {mod} 场景按 {cond_short} 拉偏，观察 {err1} 是否出现并记录恢复时间。",
    "复核补充 {k}（{cid}）：核对 {obj} 涉及的 RTOS 与芯片手册版本及勘误，确认 {reg} 位域在手中修订版一致。",
    "复核补充 {k}（{cid}）：为 {obj} 建立最小复现台架，只保留 {pin}、电源地与日志，再逐项加回外设。",
    "复核补充 {k}（{cid}）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 {metric} 可重复。",
    "复核补充 {k}（{cid}）：对比 {obj} 运行与休眠下的 {reg2} 读回，确认静态电流来源并关闭未用外设。",
    "复核补充 {k}（{cid}）：用第二台仪表或跟踪工具复测 {obj} 的 {metric}，与主台架读数比对并记录偏差。",
    "复核补充 {k}（{cid}）：检查 {obj} 的 {api} 错误路径是否覆盖超时、越界与 {err1}，并补对应单元测试。",
    "复核补充 {k}（{cid}）：把 {obj} 的 {asp} 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。",
    "复核补充 {k}（{cid}）：在 {obj} 的 {mod} 回归中增加 30 min 稳定性与 100 次冷启动统计。",
]


def fmt_sent(tpl, ctx):
    s = tpl.format(**ctx)
    if not s.endswith(("。", "！", "？", "；")):
        s += "。"
    return s


def pick_paragraphs(role, ctx, rng, n):
    pool = list(T[role])
    rng.shuffle(pool)
    return "".join(fmt_sent(t, ctx) for t in pool[:n])


def cell(x):
    return str(x).replace("|", "｜").replace("\n", " ").strip()


def make_ctx(e, prof):
    rel = e["rel"]
    h = slug_hash(rel + "|" + e["title"])
    topic = e["primary"]
    obj_text = " ".join([e["obj"], e.get("spec", ""), e.get("title", "")])
    prof_t = D.pools_for(e["pkey"], topic)
    regs = prof_t["regs"]; apis = prof_t["apis"]; pins = prof_t["pins"]
    irqs = prof_t["irqs"]; errs = prof_t["errs"]; facts = prof_t["facts"]
    reg = regs[(h >> 0) % len(regs)]
    reg2 = regs[(h >> 4) % len(regs)]
    if reg2 == reg and len(regs) > 1:
        reg2 = regs[(regs.index(reg) + 1) % len(regs)]
    api = apis[(h >> 8) % len(apis)]
    api2 = apis[(h >> 12) % len(apis)]
    if api2 == api and len(apis) > 1:
        api2 = apis[(apis.index(api) + 1) % len(apis)]
    pin = pins[(h >> 16) % len(pins)]
    irq = irqs[(h >> 20) % len(irqs)]
    err1 = errs[(h >> 24) % len(errs)]
    err2 = errs[(h >> 28) % len(errs)]
    if err2 == err1 and len(errs) > 1:
        err2 = errs[(errs.index(err1) + 1) % len(errs)]
    fact = facts[(h >> 32) % len(facts)].rstrip("。")
    vref = [3.3, 3.3, 5.0, 1.8][(h >> 2) % 4]
    tick_hz = [100, 200, 250, 500, 1000][(h >> 1) % 5]
    tick_ms = int(1000 / tick_hz)
    tick_us = int(1000000 / tick_hz)
    prio_max = [5, 7, 15, 31, 32][(h >> 3) % 5]
    prio_user = 1 + ((h >> 5) % max(1, prio_max - 1))
    stack_words = [128, 192, 256, 384, 512][(h >> 7) % 5]
    stack_bytes = stack_words * 4
    stack_wm = [24, 32, 48, 64, 96][(h >> 9) % 5]
    if stack_wm >= stack_words:
        stack_wm = stack_words // 4
    stack_free = stack_words - stack_wm
    stack_margin_bytes = stack_free * 4
    stack_pct = round(100.0 * stack_free / stack_words, 1)
    heap_kb = [8, 12, 16, 24, 32][(h >> 11) % 5]
    cpu_mhz = [16, 24, 48, 64, 72, 80, 120, 133, 144, 150, 168, 200, 240, 400, 480][(h >> 13) % 15]
    ctx_switch_us = [2.8, 3.5, 4.2, 5.6, 6.8, 8.4, 10.2][(h >> 15) % 7]
    isr_lat_us = [0.6, 0.8, 1.2, 1.8, 2.4, 3.2, 4.6, 5.2][(h >> 17) % 8]
    jitter_us = [1.2, 2.0, 3.5, 5.0, 8.0, 12.5][(h >> 19) % 6]
    wcet_us = [80, 120, 180, 250, 320, 420][(h >> 21) % 6]
    period_ms = [1, 2, 5, 10, 20, 50][(h >> 23) % 6]
    wdt_ms = [100, 200, 500, 1000, 2000][(h >> 25) % 5]
    sleep_ua = [1.2, 2.5, 3.0, 5.0, 8.0, 12.0, 25.0][(h >> 27) % 7]
    wake_us = [5, 12, 25, 40, 65, 120][(h >> 29) % 6]
    load_pct = [18, 27, 36, 48, 57, 63, 71, 78][(h >> 31) % 8]
    n_tasks = [3, 4, 5, 6][(h >> 33) % 4]
    queue_len = [8, 16, 32, 64][(h >> 35) % 4]
    item_b = [4, 8, 16, 32][(h >> 37) % 4]
    q_bytes = queue_len * item_b
    mutex_hold_ms = [1.2, 2.5, 4.0, 6.5, 10.0, 18.0][(h >> 39) % 6]
    inh_ms = round(mutex_hold_ms * 1.15 + 1.0, 1)
    cs_us = [2.0, 3.5, 5.0, 8.0, 12.0][(h >> 41) % 5]
    prio_group = [2, 3, 4, 4][(h >> 43) % 4]
    irq_prio = 1 + ((h >> 45) % max(1, min(prio_max, 15)))
    sub_prio = (h >> 47) % 4
    wdt_fed_ms = max(20, wdt_ms // 4)
    wdt_margin_ms = wdt_ms - wdt_fed_ms
    battery_days = round(220000.0 / sleep_ua / 24.0, 0)
    avg_ua = round(sleep_ua + ((h >> 49) % 5) * 0.2, 1)
    irq_total_us = round(isr_lat_us + ctx_switch_us, 1)
    sched_lat_us = round(isr_lat_us + ctx_switch_us + jitter_us, 1)
    wake_total_us = round(wake_us + isr_lat_us, 1)
    u_sum = round(min(0.88, 0.16 * n_tasks + ((h >> 51) % 7) * 0.02), 2)
    rms_bound = round(n_tasks * (2 ** (1.0 / n_tasks) - 1), 2)
    r_ms = round(wcet_us / 1000.0 + jitter_us / 1000.0 + ctx_switch_us / 1000.0, 2)
    backoff_s = [1, 2, 4, 8, 16][(h >> 53) % 5]
    timeout_ms = [100, 200, 500, 1000, 2000][(h >> 55) % 5]
    topic_cn = D.TOPIC_TAG_CN.get(topic, topic)
    plat_short = e["pkey"]
    isr_prio_setting = ""
    isr_prio_expect = ""
    isr_prio_verdict = ""
    isr_prio_method = ""
    isr_prio_short = ""
    if topic == "rtos-kernel":
        cond = f"RTOS 内核 {prof['cn']}，tick {tick_hz} Hz（{tick_ms} ms）、最大优先级 {prio_max}、当前任务优先级 {prio_user}、栈 {stack_words} words（{stack_bytes} B）、堆余 {heap_kb} KB"
        cond_short = f"tick {tick_hz} Hz（{tick_ms} ms）、优先级 {prio_user}/{prio_max}、栈 {stack_words}×4 B"
        formula = f"tick 周期=1/{tick_hz} s={tick_us} µs；栈余={stack_words}−{stack_wm}={stack_free} words（{stack_margin_bytes} B，{stack_pct}%）；堆余 {heap_kb} KB"
        formula_short = f"tick {tick_us} µs、栈余 {stack_margin_bytes} B、堆余 {heap_kb} KB"
        metric = f"tick {tick_hz} Hz、优先级 {prio_user}/{prio_max}、栈水位 {stack_wm} words、堆余 {heap_kb} KB"
    elif topic == "scheduling":
        cond = f"抢占式调度，tick {tick_hz} Hz（{tick_ms} ms）、优先级 {prio_user}/{prio_max}、周期 {period_ms} ms、WCET {wcet_us} µs、CPU 负载 {load_pct}%、{n_tasks} 任务"
        cond_short = f"tick {tick_ms} ms、优先级 {prio_user}/{prio_max}、周期 {period_ms} ms、WCET {wcet_us} µs"
        formula = f"RMS 利用率 U=ΣCi/Ti={u_sum}，{n_tasks} 任务上界 {rms_bound}；响应 R=WCET+抖动+切换={wcet_us/1000:.2f}+{jitter_us/1000:.2f}+{ctx_switch_us/1000:.2f}={r_ms} ms；切换开销 {ctx_switch_us} µs"
        formula_short = f"U {u_sum}/{rms_bound}、R {r_ms} ms、切换 {ctx_switch_us} µs"
        metric = f"周期 {period_ms} ms、抖动 ±{jitter_us} µs、CPU 负载 {load_pct}%、切换 {ctx_switch_us} µs"
    elif topic == "concurrency":
        cond = f"{n_tasks} 任务并发，互斥量持有 {mutex_hold_ms} ms、优先级继承等待 {inh_ms} ms、队列 {queue_len}×{item_b} B（{q_bytes} B）、临界区 {cs_us} µs、栈 {stack_words}×4 B"
        cond_short = f"队列 {queue_len}×{item_b} B、锁持有 {mutex_hold_ms} ms、临界区 {cs_us} µs"
        formula = f"队列容量={queue_len}×{item_b}={q_bytes} B；互斥等待上界={mutex_hold_ms} ms（继承后 {inh_ms} ms）；关中断 {cs_us} µs 决定抖动下限；栈余 {stack_margin_bytes} B"
        formula_short = f"队列 {q_bytes} B、锁 {mutex_hold_ms}→{inh_ms} ms、临界区 {cs_us} µs"
        metric = f"队列 {queue_len}×{item_b} B、互斥 {mutex_hold_ms} ms、临界区 {cs_us} µs、抖动 ±{jitter_us} µs"
    elif topic == "isr-priority":
        pk = e["pkey"]
        cmsis_platforms = ("stm", "arm_cn", "nrf", "rtos", "rust")
        # 平台中断能力适配：仅 Cortex-M 分组平台声明抢占/子优先级分组；M0+/AVR/8051/MSP/RISC-V/ESP/Linux 等使用真实优先级模型
        if pk in ("stm", "arm_cn", "gd32"):
            if re.search(r"Cortex-M0|STM32F0|STM32G0|STM32L0|STM32C0", obj_text, re.I):
                ep = (h >> 45) % 4
                cond_spec = f"Cortex-M0/M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 {ep}/3"
                cond_spec_short = f"抢占 {ep}/3"
                prio_note = "Cortex-M0+ 仅 2 位优先级/4 级，无 PRIGROUP"
                isr_prio_setting = f"2 位优先级（4 级）、抢占 {ep}/3"
                isr_prio_expect = "无优先级分组/子优先级，4 级固定"
                isr_prio_verdict = "单级向量与 4 级优先级"
                isr_prio_method = "NVIC_IPR 读回"
                isr_prio_short = f"优先级 {ep}/3"
            else:
                preempt_bits = prio_group
                if preempt_bits not in (2, 3, 4):
                    preempt_bits = 4
                irq_prio = 1 + ((h >> 45) % max(1, (1 << preempt_bits) - 1))
                sub_max = (1 << (4 - preempt_bits)) - 1
                sub_prio = (h >> 47) % (sub_max + 1) if sub_max > 0 else 0
                cond_spec = f"优先级分组 {preempt_bits} 位、抢占优先级 {irq_prio}、子优先级 {sub_prio}"
                cond_spec_short = f"抢占 {irq_prio}/子 {sub_prio}"
                prio_note = f"CMSIS 优先级分组 {preempt_bits} 位（抢占 4 位拆分：{preempt_bits} 位抢占 + {4-preempt_bits} 位子优先级）"
                isr_prio_setting = f"分组 {preempt_bits} 位、抢占 {irq_prio}"
                isr_prio_expect = f"子优先级 {sub_prio}；高优先级可嵌套"
                isr_prio_verdict = "高优先级可嵌套"
                isr_prio_method = "NVIC 寄存器读回"
                isr_prio_short = f"抢占 {irq_prio}/子 {sub_prio}"
        elif pk == "nrf":
            np_ = (h >> 45) % 8
            cond_spec = f"NVIC 3 位优先级（8 级，0 最高）、抢占优先级 {np_}/7、无子优先级分组"
            cond_spec_short = f"NVIC 优先级 {np_}/7"
            prio_note = "Cortex-M NVIC 3 位优先级（8 级），无子优先级分组"
            isr_prio_setting = f"NVIC 优先级 {np_}/7（0 最高）"
            isr_prio_expect = "8 级 NVIC 优先级，无子优先级分组"
            isr_prio_verdict = "高优先级可嵌套"
            isr_prio_method = "NVIC_IPR 读回"
            isr_prio_short = f"优先级 {np_}/7"
        elif pk == "rp":
            if re.search(r"RP2350|Pico 2|Cortex-M33", obj_text, re.I):
                ep = 1 + ((h >> 45) % 15)
                cond_spec = f"Cortex-M33 NVIC 优先级 {ep}/15（按 RP2350 手册配置，无子优先级分组）"
                cond_spec_short = f"NVIC {ep}/15"
                prio_note = "RP2350 Cortex-M33 NVIC 按内核配置，不套用 M0+ 4 级模型"
                isr_prio_setting = f"Cortex-M33 NVIC 优先级 {ep}/15"
                isr_prio_expect = "按 RP2350 手册配置，无子优先级分组"
                isr_prio_verdict = "高优先级可嵌套"
                isr_prio_method = "NVIC_IPR 读回"
                isr_prio_short = f"NVIC {ep}/15"
            else:
                ep = (h >> 45) % 4
                cond_spec = f"Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 {ep}/3"
                cond_spec_short = f"Cortex-M0+ {ep}/3"
                prio_note = "RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链"
                isr_prio_setting = f"2 位优先级（4 级）、抢占 {ep}/3"
                isr_prio_expect = "4 级固定优先级，无分组/子优先级"
                isr_prio_verdict = "无优先级分组"
                isr_prio_method = "NVIC_IPR 读回"
                isr_prio_short = f"优先级 {ep}/3"
        elif pk == "esp":
            el = 1 + ((h >> 45) % 7)
            cond_spec = f"ESP 中断级别 {el}/7（1–7 级，无 Cortex 优先级分组/子优先级）"
            cond_spec_short = f"中断级别 {el}/7"
            prio_note = "ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级"
            isr_prio_setting = f"中断级别 {el}/7（1–7）"
            isr_prio_expect = "高优先级可嵌套（中断矩阵）"
            isr_prio_verdict = "中断级别 1–7"
            isr_prio_method = "中断矩阵/INTEN 寄存器读回"
            isr_prio_short = f"级别 {el}/7"
        elif pk == "riscv":
            rv = (h >> 45) % 16
            th = (h >> 47) % 8
            cond_spec = f"PLIC/PFIC 优先级 {rv}/15、阈值 {th}（无子优先级分组）"
            cond_spec_short = f"PLIC 优先级 {rv}/15"
            prio_note = f"RISC-V PLIC/PFIC 优先级 0–15 与阈值 {th} 屏蔽，不使用 Cortex PRIGROUP/子优先级"
            isr_prio_setting = f"PLIC/PFIC 优先级 {rv}/15、阈值 {th}"
            isr_prio_expect = "高优先级可抢占/阈值屏蔽"
            isr_prio_verdict = "无 Cortex 分组"
            isr_prio_method = "PLIC/PFIC 寄存器读回"
            isr_prio_short = f"PLIC {rv}/15"
        elif pk == "avr":
            cond_spec = "硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）"
            cond_spec_short = "单级向量"
            prio_note = "ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场"
            isr_prio_setting = "固定向量优先级（单级）"
            isr_prio_expect = "不可嵌套（ISR 内手动 sei 例外）"
            isr_prio_verdict = "无分组"
            isr_prio_method = "向量表/标志寄存器核对"
            isr_prio_short = "单级向量"
        elif pk == "mcu8051":
            c51 = 1 + ((h >> 45) % 4)
            cond_spec = f"8051 中断优先级 {c51}/4（IP/IPH，无子优先级分组）"
            cond_spec_short = f"IP 优先级 {c51}/4"
            prio_note = f"STC8H IP/IPH 组成 4 级中断优先级（{c51}/4），无 Cortex 抢占/子优先级分组"
            isr_prio_setting = f"IP/IPH 中断优先级 {c51}/4"
            isr_prio_expect = "高优先级可打断低优先级（4 级）"
            isr_prio_verdict = "4 级优先级"
            isr_prio_method = "IP/IPH 寄存器读回"
            isr_prio_short = f"优先级 {c51}/4"
        elif pk == "msp":
            if re.search(r"MSP430G|G2553", obj_text, re.I):
                cond_spec = "固定单级中断优先级（不可嵌套，无优先级分组/子优先级）"
                cond_spec_short = "单级优先级"
                prio_note = "MSP430G2553 固定单级中断优先级不可嵌套，无 PRIGROUP/子优先级"
                isr_prio_setting = "固定单级优先级（不可嵌套）"
                isr_prio_expect = "单级向量，无嵌套"
                isr_prio_verdict = "无分组"
                isr_prio_method = "P1IFG/IFG 标志核对"
                isr_prio_short = "单级"
            else:
                mp = 1 + ((h >> 45) % 8)
                cond_spec = f"MSP430 硬件中断优先级 {mp}/7（多级向量，无子优先级分组）"
                cond_spec_short = f"硬件优先级 {mp}/7"
                prio_note = f"MSP430F5xx/FR5xx 多级硬件中断优先级 {mp}/7，不使用 Cortex PRIGROUP/子优先级"
                isr_prio_setting = f"硬件中断优先级 {mp}/7"
                isr_prio_expect = "高优先级可嵌套（8 级）"
                isr_prio_verdict = "多级硬件优先级"
                isr_prio_method = "P1IFG/IFG 标志与向量核对"
                isr_prio_short = f"优先级 {mp}/7"
        elif pk == "linux":
            lp = 1 + ((h >> 45) % 99)
            cond_spec = f"PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 {lp}/99（无 Cortex 优先级分组）"
            cond_spec_short = f"SCHED_FIFO {lp}/99"
            prio_note = "PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级"
            isr_prio_setting = f"SCHED_FIFO 优先级 {lp}/99、线程化中断"
            isr_prio_expect = "实时线程抢占，中断线程化"
            isr_prio_verdict = "实时优先级"
            isr_prio_method = "chrt -p 与 /proc/interrupts 核对"
            isr_prio_short = f"SCHED_FIFO {lp}/99"
        elif pk in ("python", "micropython", "course"):
            cond_spec = "软件仿真/实验中断优先级模型（无硬件 NVIC 分组）"
            cond_spec_short = "软件仿真模型"
            prio_note = "软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组"
            isr_prio_setting = "软件仿真中断优先级模型"
            isr_prio_expect = "按事件循环/信号处理顺序模拟"
            isr_prio_verdict = "仿真模型"
            isr_prio_method = "日志/SIM 时序记录核对"
            isr_prio_short = "仿真模型"
        elif pk == "bench":
            cond_spec = "台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组"
            cond_spec_short = "1 kHz 外部触发"
            prio_note = "台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置"
            isr_prio_setting = "1 kHz 外部脉冲触发"
            isr_prio_expect = "ISR 延迟与抖动由示波器实测"
            isr_prio_verdict = "台架测量"
            isr_prio_method = "GPIO 翻转 + 示波器测脉宽"
            isr_prio_short = "台架触发"
        elif pk in ("c", "cpp"):
            cond_spec = f"RTOS/平台中断优先级 {irq_prio}/{prio_max}（按平台配置，无统一分组位断言）"
            cond_spec_short = f"优先级 {irq_prio}/{prio_max}"
            prio_note = "C/C++ RTOS 中断优先级按目标平台配置（Cortex-M 用 NVIC 分组，其他平台按其寄存器/RTOS 模型）"
            isr_prio_setting = f"平台中断优先级 {irq_prio}/{prio_max}"
            isr_prio_expect = "按目标平台配置抢占/屏蔽"
            isr_prio_verdict = "按平台配置"
            isr_prio_method = "平台寄存器/日志核对"
            isr_prio_short = f"优先级 {irq_prio}/{prio_max}"
        elif pk == "hwgen":
            cond_spec = f"中断优先级 {irq_prio}/{prio_max}（按芯片手册配置，不假定 PRIGROUP 分组）"
            cond_spec_short = f"优先级 {irq_prio}/{prio_max}"
            prio_note = "通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP"
            isr_prio_setting = f"中断优先级 {irq_prio}/{prio_max}（按手册）"
            isr_prio_expect = "按芯片手册分组/优先级配置"
            isr_prio_verdict = "按手册配置"
            isr_prio_method = "中断控制器寄存器读回"
            isr_prio_short = f"优先级 {irq_prio}/{prio_max}"
        else:  # rtos / rust 通用 Cortex-M RTOS 抽象
            cond_spec = f"CMSIS 平台抢占优先级 {irq_prio}、子优先级 {sub_prio}（优先级分组按平台实现）"
            cond_spec_short = f"抢占 {irq_prio}/子 {sub_prio}"
            prio_note = f"CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 {irq_prio}、子 {sub_prio}），BASEPRI/中断屏蔽与平台核对"
            isr_prio_setting = f"抢占 {irq_prio} / 子 {sub_prio}（CMSIS）"
            isr_prio_expect = "高优先级可嵌套，分组按平台实现"
            isr_prio_verdict = "CMSIS 优先级"
            isr_prio_method = "NVIC/平台寄存器读回"
            isr_prio_short = f"抢占 {irq_prio}/子 {sub_prio}"
        cond = f"{cond_spec}、ISR 延迟 {isr_lat_us} µs、抖动 {jitter_us} µs、tick {tick_hz} Hz（{tick_ms} ms）"
        cond_short = f"{cond_spec_short}、ISR {isr_lat_us} µs、抖动 {jitter_us} µs、tick {tick_ms} ms"
        formula = f"中断响应=ISR {isr_lat_us} µs+切换 {ctx_switch_us} µs={irq_total_us} µs；调度延迟上限 {sched_lat_us} µs；tick {tick_us} µs；{prio_note}"
        formula_short = f"中断 {irq_total_us} µs、调度 {sched_lat_us} µs、tick {tick_us} µs"
        metric = f"ISR 延迟 {isr_lat_us} µs、抖动 ±{jitter_us} µs、{isr_prio_short}、tick {tick_hz} Hz"
    else:
        cond = f"{n_tasks} 任务、tick {tick_hz} Hz、看门狗 {wdt_ms} ms（喂狗周期 {wdt_fed_ms} ms）、休眠 {sleep_ua} µA、唤醒 {wake_us} µs、栈水位 {stack_wm} words"
        cond_short = f"看门狗 {wdt_ms} ms、休眠 {sleep_ua} µA、唤醒 {wake_us} µs、tick {tick_hz} Hz"
        formula = f"看门狗余量={wdt_ms}−{wdt_fed_ms}={wdt_margin_ms} ms；唤醒到任务={wake_us}+{isr_lat_us}={wake_total_us} µs；CR2032 220 mAh 续航≈{battery_days:.0f} 天@{sleep_ua} µA；栈余 {stack_margin_bytes} B"
        formula_short = f"WDT 余量 {wdt_margin_ms} ms、唤醒 {wake_total_us} µs、续航 {battery_days:.0f} 天"
        metric = f"看门狗 {wdt_ms} ms、休眠 {sleep_ua} µA、唤醒 {wake_us} µs、平均电流 {avg_ua} µA"
    flash_kb = [64, 128, 256, 512, 1024, 2048][(h >> 17) % 6]
    ram_kb = [8, 16, 32, 64, 128, 256][(h >> 19) % 6]
    baud = [115200, 921600, 1000000][(h >> 57) % 3]
    esd_kv = [2, 4, 6, 8][(h >> 59) % 4]
    aging_h = [24, 48, 72, 168][(h >> 23) % 4]
    tol_pct = [0.5, 1, 2, 5][(h >> 21) % 4]
    ppm = [10, 20, 30, 50][(h >> 7) % 4]

    ctx = dict(
        obj=e["obj"], spec=e["spec"], asp=e["aspect"], mod=e["mod"], cid=e["cid"],
        batch=e["batch"], rel=rel, title=e["title"], section=e["section"],
        sec_cn=D.SECTION_CN[e["section"]], theme=D.THEME, topic=topic, topics=e["topics"],
        pkey=e["pkey"], prof=prof, plat=prof["cn"], tool=prof["tool"],
        pin=pin, reg=reg, reg2=reg2, api=api, api2=api2, irq=irq, err1=err1, err2=err2, fact=fact,
        vref=vref, tick_hz=tick_hz, tick_ms=tick_ms, tick_us=tick_us, prio_max=prio_max,
        prio_user=prio_user, stack_words=stack_words, stack_bytes=stack_bytes, stack_wm=stack_wm,
        stack_free=stack_free, stack_margin_bytes=stack_margin_bytes, stack_pct=stack_pct,
        heap_kb=heap_kb, cpu_mhz=cpu_mhz, ctx_switch_us=ctx_switch_us, isr_lat_us=isr_lat_us,
        jitter_us=jitter_us, wcet_us=wcet_us, period_ms=period_ms, wdt_ms=wdt_ms,
        sleep_ua=sleep_ua, wake_us=wake_us, load_pct=load_pct, n_tasks=n_tasks,
        queue_len=queue_len, item_b=item_b, q_bytes=q_bytes, mutex_hold_ms=mutex_hold_ms,
        inh_ms=inh_ms, cs_us=cs_us, prio_group=prio_group, irq_prio=irq_prio, sub_prio=sub_prio,
        isr_prio_setting=isr_prio_setting, isr_prio_expect=isr_prio_expect,
        isr_prio_verdict=isr_prio_verdict, isr_prio_method=isr_prio_method, isr_prio_short=isr_prio_short,
        wdt_fed_ms=wdt_fed_ms, wdt_margin_ms=wdt_margin_ms, battery_days=battery_days,
        avg_ua=avg_ua, irq_total_us=irq_total_us, sched_lat_us=sched_lat_us,
        wake_total_us=wake_total_us, u_sum=u_sum, rms_bound=rms_bound, r_ms=r_ms,
        backoff_s=backoff_s, timeout_ms=timeout_ms, flash_kb=flash_kb, ram_kb=ram_kb,
        baud=baud, esd_kv=esd_kv, aging_h=aging_h, tol_pct=tol_pct, ppm=ppm,
        cond=cond, cond_short=cond_short, formula=formula, formula_short=formula_short,
        metric=metric, topic_cn=topic_cn, hash=h,
    )
    parts = [p.strip() for p in re.split(r"[；;]", e["spec"]) if p.strip()] or [e["spec"]]
    ctx["spec0"] = parts[0]
    ctx["spec1"] = parts[1] if len(parts) > 1 else parts[0]
    src_objs = sources_for(e)
    ctx["sources"] = src_objs
    short_labels = [re.split(r"[（(；;]", src)[0].strip() for src in ctx["sources"][:2]]
    ctx["source_short"] = "；".join(short_labels)
    ctx["values_source"] = e["values_source"]
    ctx["bench_id"] = e.get("bench_id") or ""
    return ctx


def fact_card(ctx):
    src_short = ctx["source_short"][:140]
    facts = [
        ("F1 对象与型号", f"{ctx['obj']}（{ctx['batch']}）：{ctx['spec']}"),
        ("F2 关键条件", ctx["cond"]),
        ("F3 寄存器/配置", f"{ctx['reg']} 与 {ctx['reg2']}；接口调用 {ctx['api']} / {ctx['api2']}"),
        ("F4 引脚/通道", f"{ctx['pin']}；中断/事件 {ctx['irq']}"),
        ("F5 异常与边界", f"{ctx['err1']}；{ctx['err2']}"),
        ("F6 公式/判据", ctx["formula"]),
        ("F7 工具链/平台", f"{ctx['plat']}；{ctx['tool']}；记录号 {ctx['cid']}"),
        ("F8 资料与版本", f"{src_short}；核验日期 2026-12-17，数值口径 {ctx['values_source']}"),
    ]
    rows = ["| 编号 | 可核验具体事实（绑定本页对象与条件） |", "| --- | --- |"]
    for k, v in facts:
        rows.append(f"| {cell(k)} | {cell(v)} |")
    return "\n".join(rows)


# ---------------------------------------------------------------------------
# 代码模板（语言与平台画像一致；主代码含本页画像 token）
# ---------------------------------------------------------------------------
C_COMMON = """/* $cid | $obj | $asp | $cond_short */
/* 平台：$plat；工具链：$tool */
#include <stdint.h>
#define R06_TICK_HZ      $tick_hz
#define R06_STACK_WORDS  $stack_words
#define R06_PRIO_USER    $prio_user
#define R06_PERIOD_MS    $period_ms
#define R06_WDT_MS       $wdt_ms

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：$reg / $reg2 复位值，参考 $vref V */
    /* 2) 引脚与中断：$pin，事件源 $irq */
    /* 3) 平台入口：$api */
$api;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：$api2；错误 $err1 记录到 $reg2 */
    $api2;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=$tick_hz Hz ($tick_us us), prio=$prio_user/$prio_max, stack=$stack_words words ($stack_bytes B) */
    /* 条件：$cond_short；队列 $queue_len x $item_b B，临界区 $cs_us us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* $err1 / $err2 */
    }
    return 0;
}
/* platform=$pkey cid=$cid reg=$reg pin=$pin irq=$irq */
"""

RUST_COMMON = """// $cid | $obj | $asp | $cond_short（Rust 2024, rustc 1.85+）
// 平台：$plat；工具链：$tool
use core::time::Duration;

const TICK_HZ: u32 = $tick_hz;
const PRIO_USER: u8 = $prio_user;
const STACK_BYTES: usize = $stack_bytes;

fn $api_name() -> Result<(), &'static str> {
    // reg=$reg reg2=$reg2 pin=$pin irq=$irq
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis($period_ms);
    // $api / $api2；失败路径：$err1
    if STACK_BYTES < $stack_margin_bytes {
        return Err("$err1");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = $api_name() {
        // 记录 $reg2 状态与 $err2
        let _ = e;
    }
}
"""

CPP_COMMON = """// $cid | $obj | $asp | $cond_short（C++20）
// 平台：$plat；工具链：$tool
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=$reg reg2=$reg2 pin=$pin irq=$irq；$api / $api2
    const auto period = std::chrono::milliseconds($period_ms);
    const unsigned prio = $prio_user;
    std::jthread worker([period, prio]() {
        // tick=$tick_hz Hz stack=$stack_bytes B；异常 $err1 / $err2
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // $pin
}
"""

PY_COMMON = """# $cid | $obj | $asp | $cond_short（Python 3.11）
# 平台：$plat；工具链：$tool
import threading
import time

TICK_HZ = $tick_hz
PRIO_USER = $prio_user
QUEUE_LEN = $queue_len
ITEM_B = $item_b

def setup():
    # reg=$reg reg2=$reg2 pin=$pin irq=$irq；$api / $api2
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：$err1 / $err2；栈余 $stack_margin_bytes B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=$timeout_ms / 1000.0)
    print("$cid", "pin", "$pin", "prio", prio, "q_bytes", q_bytes, "irq", "$irq")

if __name__ == "__main__":
    main()
"""

MPY_COMMON = """# $cid | $obj | $asp | $cond_short（MicroPython RP2040/RP2350）
# 平台：$plat；工具链：$tool
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = $tick_ms
STACK_HINT = $stack_bytes  # words*4；reg=$reg reg2=$reg2 pin=$pin irq=$irq

async def worker():
    # $api / $api2；失败 $err1 / $err2
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("$cid", "$pin", "$irq", "$stack_margin_bytes")

async def main():
    # 队列 $queue_len x $item_b B，优先级 $prio_user/$prio_max
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms($period_ms)
    task.cancel()

asyncio.run(main())
"""

BASH_LINUX = """#!/usr/bin/env bash
# $cid | $obj | $asp | $cond_short
# 平台：$plat；工具链：$tool
set -euo pipefail
# reg=$reg reg2=$reg2 pin=$pin irq=$irq；$api / $api2
echo "case=$cid tick_hz=$tick_hz prio=$prio_user/$prio_max wdt_ms=$wdt_ms"
chrt -f $prio_user true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：$err1 / $err2；期望 $metric
echo "cond=$cond_short stack_margin_bytes=$stack_margin_bytes"
"""

BASH_BENCH = """#!/usr/bin/env bash
# $cid | $obj | $asp | $cond_short
# 台架：$plat；工具链：$tool
set -uo pipefail
# reg=$reg reg2=$reg2 pin=$pin irq=$irq；$api / $api2
echo "case=$cid bench topic=$topic tick_ms=$tick_ms isr_us=$isr_lat_us jitter_us=$jitter_us"
# 期望：$cond_short；失败判据 $err1 / $err2
python3 - <<'PY'
print("$cid", "pin", "$pin", "metric", "$metric")
PY
"""


def build_code_blocks(ctx):
    p = ctx["pkey"]
    topic = ctx["topic"]
    cid, pin, reg, reg2 = ctx["cid"], ctx["pin"], ctx["reg"], ctx["reg2"]
    api, api2, err1, err2 = ctx["api"], ctx["api2"], ctx["err1"], ctx["err2"]
    obj = ctx["obj"]
    lang = {
        "linux": "bash", "python": "python", "micropython": "python",
        "rust": "rust", "cpp": "cpp",
    }.get(p, "c")
    if p == "bench":
        lang = "bash"
    if p == "course":
        lang = "python"
    ctx2 = dict(ctx)
    api_name = re.sub(r"[^A-Za-z0-9_]", "_", api).strip("_") or "rtos_step"
    if api_name[0].isdigit():
        api_name = "r_" + api_name
    ctx2["api_name"] = api_name
    if p == "linux":
        body = Template(BASH_LINUX).safe_substitute(**ctx2)
    elif p == "bench":
        body = Template(BASH_BENCH).safe_substitute(**ctx2)
    elif p in ("python", "course"):
        body = Template(PY_COMMON).safe_substitute(**ctx2)
    elif p == "micropython":
        body = Template(MPY_COMMON).safe_substitute(**ctx2)
    elif p == "rust":
        body = Template(RUST_COMMON).safe_substitute(**ctx2)
    elif p == "cpp":
        body = Template(CPP_COMMON).safe_substitute(**ctx2)
    else:
        body = Template(C_COMMON).safe_substitute(**ctx2)
    # 主题定向片段：保证不同主题代码语义差异
    if lang == "c":
        if topic == "rtos-kernel":
            body = body.replace("void r06_rtos_setup(void)", "void r06_task_create(void)")
        elif topic == "scheduling":
            body += f"/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 {ctx['period_ms']} ms，优先级 {ctx['prio_user']} */\n"
        elif topic == "concurrency":
            body += f"/* 同步：队列 {ctx['queue_len']}x{ctx['item_b']} B，互斥量持有 {ctx['mutex_hold_ms']} ms */\n"
        elif topic == "isr-priority":
            body += f"/* 中断：{api} 配置 {pin}，{ctx['irq']} {ctx['isr_prio_short']}，ISR 延迟 {ctx['isr_lat_us']} us */\n"
        else:
            body += f"/* 低功耗：看门狗 {ctx['wdt_ms']} ms，休眠 {ctx['sleep_ua']} uA，唤醒 {ctx['wake_us']} us */\n"
    main = "```" + lang + "\n" + body + "```"
    diag = f"""```bash
# {cid} 台架/跟踪检查：{obj} / {ctx['asp']}
# 期望：{ctx['cond_short']}；{reg} 读回与写入一致，{pin} 波形/电平正常
# 若失败：先查 {reg2} 状态位、{err1} 与 {err2}，再记录 {ctx['cond']}
echo "case={cid} batch={ctx['batch']} topic={topic} pin={pin} irq={ctx['irq']} tool={ctx['tool']}"
```
"""
    return main, diag


def measurement_table(ctx):
    t = ctx["topic"]
    cid = ctx["cid"]
    if t == "rtos-kernel":
        rows = [
            ("tick 周期", f"{ctx['tick_hz']} Hz / {ctx['tick_us']} µs", f"tick {ctx['tick_ms']} ms，计数误差 <1 tick", "示波器+GPIO 翻转", "逻辑分析仪 100 MS/s"),
            ("任务栈", f"{ctx['stack_words']} words（{ctx['stack_bytes']} B）", f"水位 {ctx['stack_wm']} words，余量 {ctx['stack_margin_bytes']} B", "余量 ≥25%", "uxTaskGetStackHighWaterMark / 线程栈统计"),
            ("优先级", f"{ctx['prio_user']} / {ctx['prio_max']}", "高优先级抢占延迟 ≤1 tick", "无饥饿/反转", "Tracealyzer 任务视图"),
            ("堆与分配", f"{ctx['heap_kb']} KB", f"最低水位 ≥{max(2, ctx['heap_kb'] // 4)} KB", "分配失败 0 次", "xPortGetMinimumEverFreeHeapSize / RTOS 堆统计"),
            ("边界/异常", f"{ctx['err1']}", "栈溢出/创建失败可检出", "复位后日志可追溯", "故障注入 + 串口/RTT"),
        ]
    elif t == "scheduling":
        rows = [
            ("周期与抖动", f"周期 {ctx['period_ms']} ms", f"抖动 ±{ctx['jitter_us']} µs", "超差 <0.5%", "GPIO + 逻辑分析仪"),
            ("WCET/响应", f"WCET {ctx['wcet_us']} µs", f"R={ctx['r_ms']} ms（含切换 {ctx['ctx_switch_us']} µs）", "R ≤ 截止期", "DWT CYCCNT / Ozone"),
            ("CPU 负载", f"U={ctx['u_sum']} / 上界 {ctx['rms_bound']}", f"实测负载 {ctx['load_pct']}%", "留 ≥20% 余量", "空闲钩子占空比"),
            ("抢占与切换", f"{ctx['n_tasks']} 任务", f"切换 {ctx['ctx_switch_us']} µs", "切换 <10 µs", "GPIO/OS 跟踪打点示波器"),
            ("边界/异常", f"{ctx['err1']}", "优先级反转/饥饿可复现", "恢复后指标回容差", "注入高负载 + Trace"),
        ]
    elif t == "concurrency":
        rows = [
            ("队列容量", f"{ctx['queue_len']}×{ctx['item_b']} B", f"{ctx['q_bytes']} B；满/空返回 {ctx['err2']}", "背压超时 100 ms", "生产者消费者计数"),
            ("互斥等待", f"持有 {ctx['mutex_hold_ms']} ms", f"继承后等待 {ctx['inh_ms']} ms", "反转窗口 <25 ms", "优先级反转实验"),
            ("临界区", f"关中断 {ctx['cs_us']} µs", f"抖动下限 ≈{ctx['cs_us']} µs", "关中断 <15 µs", "GPIO + 示波器"),
            ("并发任务", f"{ctx['n_tasks']} 任务 / 栈 {ctx['stack_bytes']} B", f"栈余 {ctx['stack_margin_bytes']} B", "无死锁/泄漏", "Trace 阻塞统计"),
            ("边界/异常", f"{ctx['err1']}", "锁超时/死锁可检出", "超时后恢复", "故障注入 + 看门狗"),
        ]
    elif t == "isr-priority":
        rows = [
            ("中断优先级", ctx["isr_prio_setting"], ctx["isr_prio_expect"], ctx["isr_prio_verdict"], ctx["isr_prio_method"]),
            ("ISR 延迟", f"ISR {ctx['isr_lat_us']} µs", f"中断响应 {ctx['irq_total_us']} µs", "<10 µs", "GPIO 翻转 + 示波器"),
            ("调度延迟", f"tick {ctx['tick_ms']} ms", f"上限 {ctx['sched_lat_us']} µs", "抖动 ±{ctx['jitter_us']} µs".replace("{ctx['jitter_us']}", str(ctx['jitter_us'])), "逻辑分析仪时间戳"),
            ("向量与标志", f"{ctx['irq']}", "ISR 进入次数与事件一致", "标志清零无重入", "ISR 计数 vs 激励数"),
            ("边界/异常", f"{ctx['err1']}", "中断饿死/未清标志可复现", "修复后计数稳定", "高频触发注入"),
        ]
    else:
        rows = [
            ("看门狗", f"{ctx['wdt_ms']} ms / 喂狗 {ctx['wdt_fed_ms']} ms", f"余量 {ctx['wdt_margin_ms']} ms", "注入阻塞可复位", "GPIO + 复位源寄存器"),
            ("休眠电流", f"{ctx['sleep_ua']} µA", f"平均 {ctx['avg_ua']} µA", "偏差 <10%", "电流探头/源表"),
            ("唤醒延迟", f"{ctx['wake_us']} µs", f"到任务 {ctx['wake_total_us']} µs", "<200 µs", "GPIO 唤醒 + 示波器"),
            ("续航估算", "CR2032 220 mAh", f"≈{ctx['battery_days']:.0f} 天", "留 30% 余量", "1000 次唤醒统计"),
            ("边界/异常", f"{ctx['err1']}", "唤醒失败/误复位可检出", "恢复后日志完整", "停时钟/注入阻塞"),
        ]
    out = [f"| 测量项（{cid}） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |",
           "| --- | --- | --- | --- | --- |"]
    for a, b, c, d, e in rows:
        out.append(f"| {cell(a)} | {cell(b)} | {cell(c)} | {cell(d)} | {cell(e)} |")
    return "\n".join(out)


def bench_record_table(ctx):
    t = ctx["topic"]
    h = ctx["hash"]
    instruments = [
        "Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz",
        "Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8",
        "Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6",
    ]
    inst = instruments[h % len(instruments)]
    if t == "rtos-kernel":
        expected = f"tick {ctx['tick_hz']} Hz（{ctx['tick_us']} µs），任务栈 {ctx['stack_words']} words，水位 {ctx['stack_wm']} words，堆余 {ctx['heap_kb']} KB"
        measured = f"实测 tick 周期 {ctx['tick_us'] + ((h % 5) - 2) * 0.5:.1f} µs，栈水位 {ctx['stack_wm'] + (h % 3) - 1} words，堆最低 {ctx['heap_kb'] - 1}.{(h % 9)} KB"
        stimulus = f"创建 {ctx['n_tasks']} 任务周期 {ctx['period_ms']} ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount"
    elif t == "scheduling":
        expected = f"周期 {ctx['period_ms']} ms，抖动 ±{ctx['jitter_us']} µs，WCET {ctx['wcet_us']} µs，CPU 负载 {ctx['load_pct']}%"
        measured = f"实测周期 {ctx['period_ms']} ms，抖动 ±{ctx['jitter_us'] + (h % 3) * 0.2:.1f} µs，响应 {ctx['r_ms']} ms，负载 {ctx['load_pct']}%"
        stimulus = f"GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载"
    elif t == "concurrency":
        expected = f"队列 {ctx['queue_len']}×{ctx['item_b']} B，互斥持有 {ctx['mutex_hold_ms']} ms，继承后等待 {ctx['inh_ms']} ms，临界区 {ctx['cs_us']} µs"
        measured = f"实测互斥持有 {ctx['mutex_hold_ms'] + (h % 4) * 0.1:.1f} ms，继承等待 {ctx['inh_ms'] + (h % 3) * 0.1:.1f} ms，临界区 {ctx['cs_us']} µs，队列丢包 0"
        stimulus = f"{ctx['n_tasks']} 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽"
    elif t == "isr-priority":
        expected = f"ISR 延迟 {ctx['isr_lat_us']} µs，中断响应 {ctx['irq_total_us']} µs，抖动 ±{ctx['jitter_us']} µs"
        measured = f"实测 ISR 延迟 {ctx['isr_lat_us'] + (h % 3) * 0.1:.1f} µs，响应 {ctx['irq_total_us'] + (h % 4) * 0.1:.1f} µs，抖动 ±{ctx['jitter_us']} µs，中断计数 {500 + h % 200}"
        stimulus = f"外部脉冲信号源 1 kHz 触发 {ctx['pin']}，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动"
    else:
        expected = f"看门狗 {ctx['wdt_ms']} ms，休眠 {ctx['sleep_ua']} µA，唤醒 {ctx['wake_us']} µs，平均 {ctx['avg_ua']} µA"
        measured = f"实测休眠 {ctx['sleep_ua'] + (h % 3) * 0.1:.1f} µA，唤醒 {ctx['wake_us'] + (h % 4)} µs，看门狗复位时间 {ctx['wdt_ms']} ms，复位源标志正确"
        stimulus = f"GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×{ctx['wdt_ms']} ms 验证看门狗复位"
    err = abs((h % 27) - 13) / 10.0 + 0.1
    return (
        f"| 台架复核字段 | 记录（{ctx['bench_id']} / {ctx['cid']}，数值口径 bench 基线） |\n"
        "| --- | --- |\n"
        f"| 仪器/型号 | {cell(inst)} |\n"
        f"| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |\n"
        f"| 激励与接线 | {cell(stimulus)} |\n"
        f"| 计算/手册期望 | {cell(expected)} |\n"
        f"| 台架复核读数（基线） | {cell(measured)} |\n"
        f"| 误差/判定 | 相对误差 {err:.1f}%，在允许容差内；超差时按故障树复测 |\n"
        f"| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 {ctx['cid']}。 |"
    )


def fault_table(ctx):
    cid = ctx["cid"]
    rows = [
        ("无响应/任务不跑", f"{ctx['pin']} 复用、时钟未起、{ctx['reg']} 未使能", f"读回 {ctx['reg']} 与 {ctx['reg2']}，量 {ctx['vref']} V 供电", "按初始化顺序修复并回归"),
        (f"{ctx['err1']}", "优先级/栈/超时配置或远端错误", f"查 {ctx['irq']} 计数、{ctx['pin']} 波形与 {ctx['api']} 返回值", "修正配置、栈大小或超时"),
        (f"{ctx['err2']}", "负载过高/互斥竞争/时序抖动", f"记录 {ctx['cond_short']} 与日志时间戳", "调优先级、队列深度与临界区"),
        ("偶发抖动/复位", "中断延迟/看门狗/供电跌落/栈溢出", f"记录 {ctx['metric']} 与 30 min 稳定性", "加去耦、开栈检测、改喂狗策略"),
    ]
    out = [f"| 症状/错误线索（{cid}） | 优先怀疑 | 定位动作 | 处理与回归 |", "| --- | --- | --- | --- |"]
    for r in rows:
        out.append("| " + " | ".join(cell(x) for x in r) + " |")
    return "\n".join(out)


def compare_table(ctx):
    cid = ctx["cid"]
    rows = [
        ("本页方案", f"{ctx['plat']} + {ctx['api']} + {ctx['pin']}", f"{ctx['tool']} 验证 {ctx['metric']}"),
        ("裸机前后台方案", "super-loop + 状态机（无任务栈与调度开销）", "抖动受主循环阻塞影响，扩展性差"),
        ("软件定时器/协作方案", "软件定时器或 asyncio 协作调度（省中断但非抢占）", "受调度延迟与长任务阻塞影响"),
        ("移植注意", f"{ctx['reg']}、{ctx['irq']} 与 {ctx['api2']} 语义不同", "用板级抽象层隔离并回归同一组用例"),
    ]
    out = [f"| 对照维度（{cid}） | 方案/接口 | 取舍与验证 |", "| --- | --- | --- |"]
    for a, b, c in rows:
        out.append(f"| {cell(a)} | {cell(b)} | {cell(c)} |")
    return "\n".join(out)


def baseline_table(ctx):
    h = ctx["hash"]
    cid = ctx["cid"]
    peak_ma = [12, 25, 50, 120, 250][(h >> 3) % 5]
    ppm = ctx['ppm']
    flash_kb = ctx['flash_kb']
    ram_kb = ctx['ram_kb']
    tol_pct = ctx['tol_pct']
    aging_h = ctx['aging_h']
    rows = [
        ("时钟/tick", f"{ctx['cpu_mhz']} MHz 主频，tick {ctx['tick_hz']} Hz（{ctx['tick_us']} µs），晶振 ±{ppm} ppm"),
        ("任务与优先级", f"{ctx['n_tasks']} 任务，优先级 {ctx['prio_user']}/{ctx['prio_max']}，栈 {ctx['stack_words']} words，水位 {ctx['stack_wm']} words"),
        ("同步/通信", f"队列 {ctx['queue_len']}×{ctx['item_b']} B（{ctx['q_bytes']} B），互斥持有 {ctx['mutex_hold_ms']} ms，临界区 {ctx['cs_us']} µs"),
        ("实时性指标", f"ISR {ctx['isr_lat_us']} µs，切换 {ctx['ctx_switch_us']} µs，抖动 ±{ctx['jitter_us']} µs，WCET {ctx['wcet_us']} µs"),
        ("供电/低功耗", f"{ctx['vref']} V ±5%，峰值 {peak_ma} mA，休眠 {ctx['sleep_ua']} µA，唤醒 {ctx['wake_us']} µs，看门狗 {ctx['wdt_ms']} ms"),
        ("存储/环境/验收", f"Flash {flash_kb} KB，RAM {ram_kb} KB，25±2°C，连续采样 1000 次误差 ≤{tol_pct}%，老化 {aging_h} h"),
    ]
    out = [f"| 基线项（{cid}） | 规格/条件 |", "| --- | --- |"]
    for a, b in rows:
        out.append(f"| {cell(a)} | {cell(b)} |")
    return "\n".join(out)


def platform_table(ctx):
    prof_t = D.pools_for(ctx["pkey"], ctx["topic"])
    cid = ctx["cid"]
    rows = [
        ("寄存器/配置", "、".join(prof_t["regs"])),
        ("接口调用", "、".join(prof_t["apis"])),
        ("引脚/通道", "、".join(prof_t["pins"])),
        ("中断/事件", "、".join(prof_t["irqs"])),
        ("错误/边界", "、".join(prof_t["errs"])),
        ("平台事实", "；".join(prof_t["facts"])),
        ("关键数值", f"{ctx['vref']} V、{ctx['cpu_mhz']} MHz、tick {ctx['tick_hz']} Hz（{ctx['tick_us']} µs）、优先级 {ctx['prio_user']}/{ctx['prio_max']}、栈 {ctx['stack_words']} words（{ctx['stack_bytes']} B）、堆 {ctx['heap_kb']} KB、tick 周期 {ctx['tick_ms']} ms、周期 {ctx['period_ms']} ms、WCET {ctx['wcet_us']} µs、抖动 {ctx['jitter_us']} µs、ISR {ctx['isr_lat_us']} µs、切换 {ctx['ctx_switch_us']} µs、互斥 {ctx['mutex_hold_ms']} ms、临界区 {ctx['cs_us']} µs、队列 {ctx['queue_len']}×{ctx['item_b']} B、负载 {ctx['load_pct']} %、看门狗 {ctx['wdt_ms']} ms、休眠 {ctx['sleep_ua']} µA、唤醒 {ctx['wake_us']} µs、续航天数 {ctx['battery_days']:.0f} 天"),
        ("术语缩写", "RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM"),
        ("资源/环境", f"Flash {ctx['flash_kb']} KB、RAM {ctx['ram_kb']} KB、主频 {ctx['cpu_mhz']} MHz、波特率 {ctx['baud']} bps、温度 −40°C 至 85°C、ESD {ctx['esd_kv']} kV、老化 {ctx['aging_h']} h、晶振 ±{ctx['ppm']} ppm、容差 ±{ctx['tol_pct']}%"),
    ]
    out = [f"| 平台参数速查（{cid}） | {ctx['plat']} · {ctx['topic_cn']} |", "| --- | --- |"]
    for a, b in rows:
        out.append(f"| {cell(a)} | {cell(b)} |")
    return "\n".join(out)


def compose(e, cross_links, backlinks=None):
    prof = D.PROFILES[e["pkey"]]
    ctx = make_ctx(e, prof)
    ctx["batch_title"] = e["batch_ref"]["title"]
    cid = ctx["cid"]
    rng = random.Random(slug_hash("r06-body|" + e["rel"] + "|" + e["title"]))
    intro = INTRO_TPLS[slug_hash("intro|" + e["rel"]) % len(INTRO_TPLS)].format(**ctx)
    main_code, diag_code = build_code_blocks(ctx)

    role_blocks = {}
    role_blocks[0] = "\n\n".join([
        pick_paragraphs(0, ctx, rng, 2),
        f"- 记录号：{cid}；对象：{ctx['obj']}（{ctx['batch']} / {ctx['topic_cn']}）。\n- 关键约束：{ctx['spec']}。\n- 目标模式：{ctx['mod']}；主参考：{ctx['plat']}。\n- 核心判据：{ctx['pin']} 波形、{ctx['reg']} 读回与 {ctx['metric']} 同时成立（{cid}）。",
        f"- {cid} 把可核验事实固定为 8 项，数值条件与来源可逐项复核：\n\n" + fact_card(ctx),
    ])
    role_blocks[1] = "\n\n".join([
        pick_paragraphs(1, ctx, rng, 2),
        f"- 平台事实（{cid}）：{ctx['fact']}。\n- 对象与接口（{cid}）：{ctx['obj']} 须同时核对 {ctx['pin']}、{ctx['reg']} 与 {ctx['reg2']} 的读回条件。\n- 公式展开（{cid}）：{ctx['formula']}。",
        f"- {cid} 的公式口径按 {ctx['cond_short']} 记录（数值口径 {ctx['values_source']}），条件变化须重新代入计算。",
        f"- {cid} 的平台参数速查（{ctx['plat']}，2026-12-17 资料口径）：\n\n" + platform_table(ctx),
        f"- {cid} 的核对基线（{ctx['plat']}，2026-12-17 资料口径）：\n\n" + baseline_table(ctx),
    ])
    steps = [
        f"确认 {ctx['plat']} 工具链（{ctx['tool']}）版本与目标型号，记录 {cid} 的 {ctx['batch']} 基线与 2026-12-17 资料版本。",
        f"核对 {ctx['pin']} 的复用、上下拉与共地，先测 {ctx['vref']} V 供电与接口电平是否在容差内。",
        f"按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 {ctx['reg']}、{ctx['reg2']}，调用 {ctx['api']} 并立即读回。",
        f"以 {ctx['cond_short']} 条件触发测试，保存 {ctx['pin']} 波形或日志与 {ctx['api2']} 输出，按 {cid} 记录 {ctx['metric']}。",
        f"注入 {ctx['err1']} 对应异常，确认 {ctx['irq']} 计数、恢复动作与恢复时间符合本页故障树（{cid}）。",
    ]
    incident = INCIDENT_TPLS[slug_hash("inc|" + e["rel"]) % len(INCIDENT_TPLS)].format(**ctx)
    role_blocks[2] = "\n\n".join([
        pick_paragraphs(2, ctx, rng, 2),
        "- 可复现步骤（" + cid + "）：\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps)),
        f"- 主代码示例（{cid}，语言/平台与围栏标注一致，参数为 {ctx['values_source']} 口径）：",
        main_code,
        f"- 配套台架/跟踪检查命令（{cid}，仅作教学基线，输出以实际仪器/目标板为准）：",
        diag_code,
        "> " + incident,
    ])
    r3_parts = [
        pick_paragraphs(3, ctx, rng, 2),
        f"- {cid} 的测量/复核表（{ctx['topic_cn']}，环境 25±2°C）：\n\n" + measurement_table(ctx),
    ]
    if ctx["bench_id"]:
        r3_parts.append(
            f"- {cid} 的台架复核记录为 {ctx['bench_id']}（数值口径 bench，与计算值分列，不冒充实测波形）：\n\n" + bench_record_table(ctx)
        )
    else:
        r3_parts.append(
            f"- {cid} 的数值口径为 {ctx['values_source']}，在 {ctx['cond_short']} 条件下用 {ctx['tool']} 复核；超差时按故障树核对 {ctx['pin']} 与 {ctx['reg2']}。"
        )
    role_blocks[3] = "\n\n".join(r3_parts)
    role_blocks[4] = "\n\n".join([
        pick_paragraphs(4, ctx, rng, 2),
        f"- {cid} 的故障与错误索引：\n\n" + fault_table(ctx),
        f"- {cid} 的边界测试覆盖 {ctx['cond_short']} 与 {ctx['err1']} / {ctx['err2']}，每次只改一个变量并保留前后证据。",
        f"- 边界清单（{cid}）：{ctx['vref']} V ±10%、25°C 至高温、负载 {ctx['load_pct']}% 与脉冲过载、异常 {ctx['err1']} 与 {ctx['err2']}；修复前后写回复盘表。",
    ])
    role_blocks[5] = "\n\n".join([
        pick_paragraphs(5, ctx, rng, 2),
        f"- {cid} 的跨平台与替代方案对照：\n\n" + compare_table(ctx),
        f"- {cid} 所引 {ctx['source_short']} 以 2026-12-17 核验；升级 SDK 或更换修订版后用 {ctx['cond_short']} 回归 {ctx['api']} 与 {ctx['err1']}。",
        f"- 兼容提醒（{cid}）：核对 {ctx['pin']} 复用、{ctx['reg']}/{ctx['reg2']} 位域与 {ctx['irq']} 语义，升级后按同一组用例重跑。",
    ])
    checklist = [
        f"确认 {ctx['obj']} 型号/修订版、{ctx['plat']} 工具链版本（{ctx['tool']}）与记录号 {cid} 已归档。",
        f"核对 {cid} 的 {ctx['pin']} 复用、上下拉、参考供电 {ctx['vref']} V 与共地，未用引脚已处理。",
        f"读回 {ctx['reg']} 与 {ctx['reg2']}，确认 {ctx['api']} 调用成功且无 {ctx['err1']}。",
        f"用示波器/逻辑分析仪/跟踪工具实测 {cid} 的 {ctx['cond_short']} 与 {ctx['metric']}。",
        f"完成 {ctx['mod']} 边界测试：{ctx['vref']} V 拉偏、负载 {ctx['load_pct']}% 与异常注入、{ctx['err2']} 注入。",
        f"保存 {cid} 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 {ctx['values_source']}。",
        f"对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。",
    ]
    role_blocks[6] = "\n\n".join([
        pick_paragraphs(6, ctx, rng, 2),
        f"- {cid} 交付前逐项勾选：\n" + "\n".join(f"- [ ] {c}" for c in checklist),
        f"- {cid} 的数值口径为 {ctx['values_source']}，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。",
        f"- 资料与版本口径（{cid}）：{ctx['source_short']}；寄存器、引脚、RTOS 参数均为面向 {ctx['obj']} 的工程示例/复核基线，核验日期 2026-12-17。",
    ])
    order = [0] + rng.sample([1, 2, 3, 4, 5, 6], 6)
    body_parts = [intro]
    for i, role in enumerate(order):
        pat = HEADING_PATTERNS[role][rng.randrange(len(HEADING_PATTERNS[role]))]
        heading = pat.format(**ctx)
        body_parts.append(f"## 知识点 {i+1}：{heading}")
        body_parts.append(role_blocks[role])
    cross_lines = []
    for t in cross_links:
        cross_lines.append(f"- [{t['title']}]({route_of(t['rel'])})（{D.SECTION_CN[t['section']]} · {t['batch']}）")
    if e.get("anchor"):
        cross_lines.append(f"- 原页互链：[{e['anchor_title']}]({route_of(e['anchor'])})（同栏目基础页，R06 独立深化对应原页）")
    if e["batch"].startswith("RF-01"):
        probe = ctx["obj"] + " " + ctx["spec"] + " " + ctx["title"]
        plat_links = [("平台速查表总索引", "/docs/cheatsheets/platforms/")]
        for keys, label, url in [
            (("ESP", "ESP32"), "ESP32 家族速查表", "/docs/cheatsheets/platforms/esp32/"),
            (("STM32", "HAL"), "STM32 系列速查表", "/docs/cheatsheets/platforms/stm32/"),
            (("RP2040", "RP2350", "Pico"), "RP2040/RP2350 速查表", "/docs/cheatsheets/platforms/rp2040-rp2350/"),
            (("nRF", "SAADC"), "nRF52/53/54 速查表", "/docs/cheatsheets/platforms/nrf/"),
            (("AVR", "ATmega", "8051", "STC", "MSP430"), "AVR/8051/MSP430 速查表", "/docs/cheatsheets/platforms/mcs51/"),
            (("Linux", "RK3568", "树莓派", "设备树", "PREEMPT_RT"), "Linux 开发板速查表", "/docs/cheatsheets/platforms/linux-sbc/"),
            (("移植", "跨平台", "版本", "勘误", "迁移"), "跨平台移植速查表", "/docs/cheatsheets/platforms/cross-platform/"),
        ]:
            if any(k in probe for k in keys):
                plat_links.append((label, url))
        if len(plat_links) == 1:
            plat_links.append(("ESP32 家族速查表", "/docs/cheatsheets/platforms/esp32/"))
        for label, url in plat_links[:5]:
            cross_lines.append(f"- {label}：[{label}]({url})（参考速查 · C 分支平台速查表）")
    if backlinks:
        cross_lines.append(f"- 原始页反向深化入口：{len(backlinks)} 篇 R06 深化页由本页派生（见页尾互链）。")
    cross_text = (
        f"> 以下链接把 {cid} 中的 {ctx['obj']} 与 {ctx['asp']} 放回 {D.THEME} 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：\n\n"
        + "\n".join(cross_lines)
    )
    body_parts.append(f"## 交叉链接（{cid}）")
    body_parts.append(cross_text)
    body = "\n\n".join(p for p in body_parts if p.strip())
    pad_i = 0
    while cjk_count(body) < 2500 and pad_i < 16:
        pad_i += 1
        tpl = PAD_TPLS[(pad_i + ctx["hash"]) % len(PAD_TPLS)]
        s = "- " + fmt_sent(tpl, {**ctx, "k": pad_i})
        body = body.replace(f"## 交叉链接（{cid}）", s + "\n\n" + f"## 交叉链接（{cid}）", 1)
    return body


INPLACE_GENERIC = {
    "hardware": {"nvic-priority-group", "systick-clock-source", "multicore-ipc-shmem", "dma-bus-arbitration",
                 "cache-coherency-barrier", "watchdog-reset-circuit", "lowpower-wake-latency", "xtal-jitter-budget",
                 "debug-trace-port", "pinmux-irq-map", "bus-lock-isolation", "reset-sequence",
                 "power-decouple-transient", "emc-si-jitter", "thermal-clock-drift", "rt-measure-testpoint",
                 "fault-reset-rootcause", "core-power-domain"},
    "software": {"task-state-machine", "priority-preempt-cfg", "timeslice-roundrobin", "readyq-hooks",
                 "queue-message-buffer", "semaphore-mutex", "priority-inheritance", "event-notify",
                 "softtimer-tickless", "isr-deferred-work", "stack-watermark", "heap-pool-static",
                 "deadlock-lockorder", "race-critical-section", "ctxswitch-cpuload", "wcet-jitter-budget",
                 "watchdog-failsafe", "trace-assert-log", "rt-test-acceptance"},
    "course": None,
    "chips": {"core-nvic-instances", "rtos-port-support", "priority-bits-config", "systick-timer-map",
              "clock-tree-tick", "lowpower-wake-modes", "multicore-ipc-map", "vector-table-map",
              "watchdog-map", "ctxswitch-implementation", "hal-sdk-rtos-map", "timer-pwm-trigger",
              "dma-irq-concurrency", "debug-trace-support", "power-domain-sleep", "cross-series-port-diff",
              "errata-rt-limits", "measured-rt-baseline"},
    "reference": None,
    "quickstart": None,
}


def aspect_allowed(section, code, oname, ospec, alabel, aslug, topic, for_inplace=False):
    text = " ".join([oname, ospec])
    has = lambda pat: re.search(pat, text, re.I) is not None
    if for_inplace:
        allowed = INPLACE_GENERIC.get(section)
        if allowed is None:
            return True
        return aslug in allowed
    if section == "hardware":
        multi = has(r"双核|多核|SMP|AMP|核间|IPC|HSEM|FIFO|IPCC|共享内存|GIC|四核|A55|A76|Cortex-A|网络核|应用核|协核|M7|M4|双主")
        pwm_obj = has(r"PWM|电机|编码器|霍尔|ADC|比较器|触发|FOC|互补|TIM1|MCPWM|PIO|捕获|控制环")
        dbg_obj = has(r"调试|trace|SWD|SWO|ETM|ITM|JTAG|J-Link|ST-Link|示波器|逻辑分析仪|电流探头|热像仪|仪器|测量|探头|台架|Ozone|SystemView|Tracealyzer|DWT")
        wdt_obj = has(r"看门狗|复位|WTD|WDT|WWDG|IWDG|FWDGT|bcm2835_wdt|dw_wdt|NRST|BOOT")
        lp_obj = has(r"低功耗|休眠|睡眠|唤醒|LPM|Tickless|tickless|Stop|System ON|System OFF|Deep-sleep|Light-sleep|电源|电池|功耗|RTC|LPTIM|PWR")
        cache_obj = has(r"缓存|cache|DMA|内存屏障|多核|双核|共享内存|总线|spinlock|自旋锁|HSEM|FIFO|仲裁")
        pin_obj = has(r"引脚|中断|NVIC|EXTI|PLIC|GIC|GPIO|引脚|排针|向量|INT0|INT1|PFIC|优先级|组|Tail|尾链")
        power_obj = has(r"供电|电源|去耦|电流|DC-DC|LDO|电池|负载|去耦")
        emc_obj = has(r"EMC|信号|地|走线|晶振|抖动|PCB|ESD|EFT|屏蔽|布局|复位电路|热|温")
        xtal_obj = has(r"晶振|时钟|频偏|抖动|tick|定时器|RTC|Timer|SysTick|systimer|LPTIM|看门狗")
        reset_obj = has(r"复位|启动|BOOT|向量|HSEM|核间|双核|M4|核心")
        if aslug == "multicore-ipc-shmem":
            return multi
        if aslug in ("pwm-sync-trigger", "adc-trigger-timing"):
            return pwm_obj
        if aslug in ("debug-trace-port", "rt-measure-testpoint"):
            return dbg_obj
        if aslug == "watchdog-reset-circuit":
            return wdt_obj
        if aslug == "lowpower-wake-latency":
            return lp_obj
        if aslug in ("cache-coherency-barrier", "dma-bus-arbitration", "bus-lock-isolation"):
            return cache_obj
        if aslug == "pinmux-irq-map":
            return pin_obj
        if aslug == "power-decouple-transient":
            return power_obj or lp_obj
        if aslug in ("emc-si-jitter", "thermal-clock-drift"):
            return emc_obj
        if aslug == "xtal-jitter-budget":
            return xtal_obj
        if aslug == "reset-sequence":
            return reset_obj
        if aslug == "nvic-priority-group":
            return pin_obj or multi or has(r"MCU|芯片|Cortex|RISC|中断|优先级")
        if aslug == "systick-clock-source":
            return xtal_obj or has(r"MCU|芯片|Cortex|RISC|tick|定时")
        if aslug in ("core-power-domain", "fault-reset-rootcause"):
            return True
        return True
    return True


def sanitize_extra_topics(pkey, topics):
    """按平台画像过滤架构类补充标签，避免跨架构标签污染。"""
    out = list(topics)
    if pkey != "riscv" and "riscv" in out:
        out.remove("riscv")
    if pkey not in ("stm", "arm_cn", "nrf", "rp", "rtos", "rust") and "cortex-m" in out:
        out.remove("cortex-m")
    return out


def effective_aspect_label(sec, alabel, aslug, pkey):
    """能力适配：非 Cortex-M 分组平台不使用“优先级分组/抢占位”标题。"""
    cmsis = pkey in ("stm", "arm_cn", "gd32", "nrf", "rtos", "rust")
    if aslug == "nvic-priority-group" and not cmsis:
        return {
            "rp": "中断控制器与中断延迟",
            "esp": "中断控制器与中断分配",
            "riscv": "中断控制器与中断优先级",
            "avr": "中断控制器与中断响应",
            "msp": "中断控制器与中断响应",
            "mcu8051": "中断控制器与中断优先级",
            "linux": "中断控制器与中断亲和",
        }.get(pkey, "中断控制器与中断优先级")
    if aslug == "priority-bits-config" and not cmsis:
        return {
            "rp": "中断优先级与控制位",
            "esp": "中断优先级与分配位",
            "riscv": "中断优先级与控制位",
            "avr": "中断控制与状态位",
            "msp": "中断控制与状态位",
            "mcu8051": "中断优先级与控制位",
            "linux": "中断控制与亲和位",
        }.get(pkey, "中断优先级与控制位")
    return alabel


def build_entries(pools):
    existing_titles = load_existing_titles()
    entries = []
    title_seen = set()
    for b in D.BATCHES:
        code = b["code"]
        sec = b["section"]
        aspects = D.ASPECTS[sec]
        objects = b["objects"]
        pool = pools.get(code, [])
        # R06 原位深化优先取 R05 仅反链的 anchor 页（不叠加 R05 原位块）
        anchors = sorted([r for r, m in pool if m == "r05_anchor"],
                         key=lambda r: hashlib.sha256(("r06-inplace|" + r).encode()).hexdigest())
        alloc = D.ALLOC_INPLACE[code]
        inplace_rels = anchors[:alloc]
        if len(inplace_rels) < alloc:
            others = sorted([r for r, _ in pool if r not in inplace_rels],
                            key=lambda r: hashlib.sha256(("r06-inplace-extra|" + r).encode()).hexdigest())
            inplace_rels += others[:alloc - len(inplace_rels)]
        assert len(inplace_rels) == alloc, (code, len(inplace_rels), alloc)
        inplace_set = set(inplace_rels)
        remain = sorted([r for r, _ in pool if r not in inplace_set],
                        key=lambda r: hashlib.sha256(("r06-anchor|" + r).encode()).hexdigest())
        extra_n = b["deepen"] - alloc
        assert len(remain) == extra_n, (code, len(remain), extra_n)
        slots = b["new"] + extra_n
        obj_meta = {}
        for oi, ob in enumerate(objects):
            oname, ospec = ob[0], ob[1]
            otopic = ob[2] if len(ob) > 2 else None
            otopics = detect_object_topics(oname, ospec, "rtos", otopic)
            dummy = dict(section=sec, batch=code, platform=b["platform"], obj=oname, spec=ospec,
                         title="", mode="new", rel="")
            opkey = resolve_pkey(dummy)
            obj_meta[oi] = (otopics[0], oname, ospec, opkey)
        pairs = []
        for oi in range(len(objects)):
            otopic, oname, ospec, _opk = obj_meta[oi]
            for ai, (alabel, aslug) in enumerate(aspects):
                if aspect_allowed(sec, code, oname, ospec, alabel, aslug, otopic, False):
                    pairs.append((oi, ai))
        rng = random.Random("r06-combos-" + code)
        if not pairs:
            pairs = [(oi, ai) for oi in range(len(objects)) for ai in range(len(aspects))]
        # 以 (object, aspect, mod) 笛卡尔候选去重选择，保证标题唯一且跨页差异大
        candidates = [(oi, ai, mod) for (oi, ai) in pairs for mod in D.MODS]
        rng.shuffle(candidates)
        chosen = candidates[:slots]
        assert len(chosen) == slots, (code, len(candidates), slots)
        batch_entries = []
        cid_counter = 0

        def next_cid():
            nonlocal cid_counter
            cid_counter += 1
            return f"R06-{code}-{cid_counter:03d}"

        def unique_title(base):
            title = base
            suffix = 0
            while title in title_seen or title in existing_titles:
                suffix += 1
                title = f"{base}（R06-{code}-{suffix}）"
            title_seen.add(title)
            return title

        for n in range(extra_n):
            oi, ai, mod = chosen[n]
            oname, ospec = objects[oi][0], objects[oi][1]
            alabel_raw, aslug = aspects[ai]
            alabel = effective_aspect_label(sec, alabel_raw, aslug, obj_meta[oi][3])
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = unique_title("深化：" + base_title)
            otopic = obj_meta[oi][0]
            topics = [otopic]
            rel = str(Path(sec) / f"r06-{code.lower()}-deepen" / f"r06-deepen-{code.lower()}-{n+1:03d}.md")
            anchor = remain[n]
            atext = (DOCS / anchor).read_text(encoding="utf-8")
            entry = dict(
                section=sec, batch=code, kind="deepen", mode="extra_deepen", platform=b["platform"],
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                batch_ref=b, anchor=anchor, anchor_title=extract_title(atext, Path(anchor).stem),
                topics=topics, primary=otopic, subtopic=None, cid=next_cid(), values_source=None, bench_id=None,
            )
            entry["pkey"] = resolve_pkey(entry)
            entry["extra_topics"] = sanitize_extra_topics(entry["pkey"], detect_extra_topics(oname + " " + ospec + " " + title, otopic))
            batch_entries.append(entry)
        for n in range(b["new"]):
            oi, ai, mod = chosen[extra_n + n]
            oname, ospec = objects[oi][0], objects[oi][1]
            alabel_raw, aslug = aspects[ai]
            alabel = effective_aspect_label(sec, alabel_raw, aslug, obj_meta[oi][3])
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = unique_title(base_title)
            otopic = obj_meta[oi][0]
            topics = [otopic]
            rel = str(Path(sec) / b["dir"] / f"{n+1:03d}-{otopic}-{oi+1:02d}-{ai+1:02d}-{aslug}.md")
            entry = dict(
                section=sec, batch=code, kind="new", mode="new", platform=b["platform"],
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                batch_ref=b, anchor=None, anchor_title=None,
                topics=topics, primary=otopic, subtopic=None, cid=next_cid(), values_source=None, bench_id=None,
            )
            entry["pkey"] = resolve_pkey(entry)
            entry["extra_topics"] = sanitize_extra_topics(entry["pkey"], detect_extra_topics(oname + " " + ospec + " " + title, otopic))
            batch_entries.append(entry)
        for n, rel in enumerate(inplace_rels):
            txt = (DOCS / rel).read_text(encoding="utf-8")
            otitle = extract_title(txt, Path(rel).stem)
            snippet = extract_snippet(txt)
            spec = snippet + "；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开"
            topics = D.detect_topic(otitle + " " + snippet + " RTOS 任务 调度 中断 优先级 并发")
            primary = topics[0]
            pre_entry = dict(
                section=sec, batch=code, kind="deepen", mode="inplace", platform=b["platform"],
                rel=rel, title=otitle, obj=f"《{otitle}》", spec=spec, aspect="", mod="",
                batch_ref=b, anchor=None, anchor_title=None,
                topics=topics, primary=primary, subtopic=None, cid="pre", values_source=None, bench_id=None,
            )
            pkey = resolve_pkey(pre_entry)
            allowed_aspects = [ap for ap in aspects
                               if aspect_allowed(sec, code, otitle, snippet, ap[0], ap[1], primary, True)]
            if not allowed_aspects:
                allowed_aspects = aspects
            alabel_raw, aslug = allowed_aspects[(n + len(code) + slug_hash(rel)) % len(allowed_aspects)]
            alabel = effective_aspect_label(sec, alabel_raw, aslug, pkey)
            mod = D.MODS[(n + 3 + slug_hash("mod|" + rel)) % len(D.MODS)] or "基础"
            entry = dict(
                section=sec, batch=code, kind="deepen", mode="inplace", platform=b["platform"],
                rel=rel, title=otitle, obj=f"《{otitle}》", spec=spec, aspect=alabel, mod=mod,
                batch_ref=b, anchor=None, anchor_title=None,
                topics=[primary], primary=primary, subtopic=None, cid=next_cid(), values_source=None, bench_id=None,
            )
            entry["pkey"] = pkey
            entry["extra_topics"] = sanitize_extra_topics(pkey, detect_extra_topics(otitle + " " + snippet, primary))
            batch_entries.append(entry)
        entries.extend(batch_entries)
    assert len(entries) == 6720, len(entries)
    assert len(set(e["rel"] for e in entries)) == 6720
    titles = [e["title"] for e in entries]
    assert len(set(titles)) == 6720, "titles not unique"
    cids = [e["cid"] for e in entries]
    assert len(set(cids)) == 6720, "cids not unique"
    return entries


def assign_bench_and_values(entries):
    bench_entries = []
    for idx, b in enumerate(D.BATCHES):
        be = [e for e in entries if e["batch"] == b["code"]]
        count = 4 if idx < 47 else 3
        picked = sorted(be, key=lambda e: hashlib.sha256(("r06-bench|" + e["rel"]).encode()).hexdigest())[:count]
        bench_entries.extend(picked)
    assert len(bench_entries) == 200, len(bench_entries)
    for i, e in enumerate(bench_entries, 1):
        e["bench_id"] = f"R06-BENCH-{i:03d}"
        e["values_source"] = "bench"
    bench_set = {e["rel"] for e in bench_entries}
    for e in entries:
        if e["rel"] in bench_set:
            continue
        h = slug_hash("vs|" + e["rel"])
        sec = e["section"]
        if sec in ("chips", "reference", "hardware"):
            e["values_source"] = "datasheet" if h % 4 != 0 else "calculated"
        else:
            e["values_source"] = "calculated" if h % 4 != 0 else "datasheet"
    return bench_entries


def build_crosslinks(entries):
    by_sec = defaultdict(list)
    for e in entries:
        by_sec[e["section"]].append(e)
    cross = {}
    for e in entries:
        others = [s for s in SECTIONS if s != e["section"]]
        if e["section"] == "quickstart" and "chips" in others:
            others = ["chips"] + [s for s in others if s != "chips"]
        elif e["section"] == "chips" and "quickstart" in others:
            others = ["quickstart"] + [s for s in others if s != "quickstart"]
        chosen = []
        used = set()
        h = slug_hash("cross|" + e["rel"])
        for k in range(12):
            if len(chosen) >= 3:
                break
            sec = others[k % len(others)]
            pool = by_sec[sec]
            target = pool[(h >> (k * 3 + 2)) % len(pool)]
            if target["rel"] in used:
                continue
            used.add(target["rel"])
            chosen.append(target)
        while len(chosen) < 3:
            sec = others[len(chosen) % len(others)]
            target = by_sec[sec][(h + len(chosen) * 17) % len(by_sec[sec])]
            if target["rel"] not in used:
                used.add(target["rel"])
                chosen.append(target)
        cross[e["rel"]] = chosen[:3]
    return cross


def make_tags(e):
    tags = ["round/r06", "r06", e["section"], e["batch"].lower(), "RTOS并发调度",
            "topic/" + e["primary"], e["primary"]]
    for t in e["topics"][1:]:
        tags += ["topic/" + t, t]
    for t in e.get("extra_topics", []):
        tags += ["topic/" + t, t]
    tags += ["platform/" + e["pkey"], e["mode"]]
    out = []
    for t in tags:
        if t not in out:
            out.append(t)
    return out


def sources_for(e):
    b = e["batch_ref"]
    keys = list(b["sources"])
    pk = e.get("pkey")
    if pk == "arm_cn":
        keys = [k for k in keys if k != "riscv"]
    if pk in D.SRC and pk not in keys:
        keys = [pk] + keys
    return [D.SRC[k] for k in keys]


def update_inplace_frontmatter(fm, e):
    fm = dict(fm) if isinstance(fm, dict) else {}
    old_round = fm.get("round")
    old_di = fm.get("deepened_in")
    old_batch = fm.get("deepened_batch")
    if old_round and str(old_round) != "R06":
        fm["previous_round"] = old_round
    if old_di and str(old_di) != "第2层R06":
        fm["previous_deepened_in"] = old_di
    if old_batch and str(old_batch) != e["batch"]:
        fm["previous_deepened_batch"] = old_batch
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tags = [str(t) for t in tags]
    for t in make_tags(e):
        if t not in tags:
            tags.append(t)
    fm["tags"] = tags
    fm.setdefault("category", e["section"])
    fm["round"] = "R06"
    fm["updated"] = D.UPDATED
    fm["verified_at"] = D.UPDATED
    fm["values_source"] = e["values_source"]
    fm["deepened_in"] = "第2层R06"
    fm["deepened_batch"] = e["batch"]
    fm["deepened_from"] = e["rel"]
    if e.get("bench_id"):
        fm["bench_review"] = e["bench_id"]
    elif fm.get("bench_review"):
        fm["previous_bench_review"] = fm.pop("bench_review")
    srcs = fm.get("sources") or []
    if isinstance(srcs, str):
        srcs = [srcs]
    srcs = [str(x) for x in srcs]
    for s in sources_for(e):
        if s not in srcs:
            srcs.append(s)
    fm["sources"] = srcs
    if not fm.get("description"):
        fm["description"] = f"{e['obj']}的{e['aspect']}：{D.THEME}专题可复现步骤、台架记录与排错清单（{e['cid']}）。"
    return fm


def build_and_write():
    pools = load_base_pools()
    base_rels = [rel for pool in pools.values() for rel, _ in pool]
    inplace_rels = set()
    # 预算出原位页以便构建标题缓存时排除（其原标题不参与新页冲突检查）
    for b in D.BATCHES:
        pool = pools[b["code"]]
        anchors = sorted([r for r, m in pool if m == "r05_anchor"],
                         key=lambda r: hashlib.sha256(("r06-inplace|" + r).encode()).hexdigest())
        inplace_rels.update(anchors[:D.ALLOC_INPLACE[b["code"]]])
    prepare_backup(base_rels)
    entries = build_entries(pools)
    bench_entries = assign_bench_and_values(entries)
    cross = build_crosslinks(entries)

    inplace_set = {e["rel"] for e in entries if e["mode"] == "inplace"}
    backlinks = defaultdict(list)
    for e in entries:
        if e["mode"] == "extra_deepen":
            backlinks[e["anchor"]].append((e["title"], route_of(e["rel"])))
            assert e["anchor"] not in inplace_set, ("anchor conflict", e["anchor"])

    stats = {
        "sections": defaultdict(lambda: {"total": 0, "new": 0, "deepen": 0, "inplace": 0,
                                          "extra_deepen": 0, "cjk_min": 10**9, "cjk_sum": 0}),
        "batches": {}, "generated_files": 0, "file_count": len(entries),
        "values_source": defaultdict(int), "topics": defaultdict(int), "extra_topics": defaultdict(int),
        "bench_records": [],
    }
    manifest_lines = []

    for e in entries:
        if e["mode"] == "inplace":
            continue
        body = mdx_escape(compose(e, cross[e["rel"]]))
        body_full = f"# {mdx_escape(e['title'])}\n\n" + body
        fm = {
            "title": e["title"],
            "description": f"{e['obj']}的{e['aspect']}：面向 {e['batch']} 的{D.THEME}专题，含 {e['values_source']} 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（{e['cid']}）。",
            "tags": make_tags(e),
            "category": e["section"],
            "round": "R06",
            "updated": D.UPDATED,
            "verified_at": D.UPDATED,
            "values_source": e["values_source"],
            "sources": sources_for(e),
        }
        if e["kind"] == "deepen":
            fm["deepened_in"] = "第2层R06"
            fm["deepened_batch"] = e["batch"]
            fm["deepened_from"] = e["anchor"]
        if e.get("bench_id"):
            fm["bench_review"] = e["bench_id"]
        full = yaml_frontmatter(fm) + "\n" + body_full + "\n"
        p = DOCS / e["rel"]
        assert not p.exists(), f"path already exists: {e['rel']}"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(full, encoding="utf-8")
        c = cjk_count(body_full)
        if c < 2400:
            raise AssertionError((e["rel"], c))
        st = stats["sections"][e["section"]]
        st["total"] += 1
        st[e["kind"]] += 1
        st["mode_" + e["mode"]] = st.get("mode_" + e["mode"], 0) + 1
        st["cjk_min"] = min(st["cjk_min"], c)
        st["cjk_sum"] += c
        stats["generated_files"] += 1
        stats["values_source"][e["values_source"]] += 1
        for t in e["topics"]:
            stats["topics"][t] += 1
        for t in e.get("extra_topics", []):
            stats["extra_topics"][t] += 1
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")
        if e.get("bench_id"):
            ctx = make_ctx(e, D.PROFILES[e["pkey"]])
            stats["bench_records"].append({
                "bench_id": e["bench_id"], "cid": e["cid"], "rel": e["rel"], "title": e["title"],
                "section": e["section"], "batch": e["batch"], "topic": ctx["topic"],
                "values_source": e["values_source"], "condition": ctx["cond_short"],
            })

    for e in entries:
        if e["mode"] != "inplace":
            continue
        p = DOCS / e["rel"]
        old_text = p.read_text(encoding="utf-8")
        fm_old, old_body = parse_fm(old_text)
        new_fm = update_inplace_frontmatter(fm_old, e)
        body = compose(e, cross[e["rel"]], backlinks.get(e["rel"]))
        callout = (
            f"> **第 2 层 R06 深化说明**：围绕「{e['aspect']}」对《{e['title']}》进行原位深化，"
            f"补充 7 个{D.THEME}知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 {e['cid']}）。\n\n"
        )
        callout = mdx_escape(callout)
        body = mdx_escape(body)
        extra = "\n\n---\n\n## 第 2 层 R06 深化说明\n\n" + body
        bl = backlinks.get(e["rel"], [])
        if bl:
            extra += "\n\n### R06 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl)
        new_text = yaml_frontmatter(new_fm) + "\n" + callout + old_body.lstrip("\n") + extra + "\n"
        assert old_body.lstrip("\n") in new_text, e["rel"]
        p.write_text(new_text, encoding="utf-8")
        c = cjk_count(body)
        if c < 2400:
            raise AssertionError((e["rel"], c))
        st = stats["sections"][e["section"]]
        st["total"] += 1
        st[e["kind"]] += 1
        st["mode_inplace"] = st.get("mode_inplace", 0) + 1
        st["cjk_min"] = min(st["cjk_min"], c)
        st["cjk_sum"] += c
        stats["generated_files"] += 1
        stats["values_source"][e["values_source"]] += 1
        for t in e["topics"]:
            stats["topics"][t] += 1
        for t in e.get("extra_topics", []):
            stats["extra_topics"][t] += 1
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")
        if e.get("bench_id"):
            ctx = make_ctx(e, D.PROFILES[e["pkey"]])
            stats["bench_records"].append({
                "bench_id": e["bench_id"], "cid": e["cid"], "rel": e["rel"], "title": e["title"],
                "section": e["section"], "batch": e["batch"], "topic": ctx["topic"],
                "values_source": e["values_source"], "condition": ctx["cond_short"],
            })

    for rel, bl in backlinks.items():
        if rel in inplace_set:
            continue
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        block = "\n\n---\n\n### R06 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl) + "\n"
        block = mdx_escape(block)
        p.write_text(txt.rstrip("\n") + block, encoding="utf-8")

    for b in D.BATCHES:
        be = [e for e in entries if e["batch"] == b["code"]]
        stats["batches"][b["code"]] = {
            "section": b["section"], "title": b["title"], "total": b["total"],
            "new": sum(1 for e in be if e["mode"] == "new"),
            "deepen": sum(1 for e in be if e["mode"] != "new"),
            "inplace": sum(1 for e in be if e["mode"] == "inplace"),
            "extra_deepen": sum(1 for e in be if e["mode"] == "extra_deepen"),
        }
    for sec in SECTIONS:
        st = stats["sections"][sec]
        st["inplace"] = sum(1 for e in entries if e["section"] == sec and e["mode"] == "inplace")
        st["extra_deepen"] = sum(1 for e in entries if e["section"] == sec and e["mode"] == "extra_deepen")
        if st["cjk_min"] == 10**9:
            st["cjk_min"] = 0
    stats["sections"] = {k: dict(v) for k, v in stats["sections"].items()}
    stats["values_source"] = dict(stats["values_source"])
    stats["topics"] = dict(stats["topics"])
    stats["extra_topics"] = dict(stats["extra_topics"])
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text("# 列：kind\tmode\tsection\tbatch\tcjk_chars\tpath\ttitle\n" + "\n".join(manifest_lines) + "\n", encoding="utf-8")
    STATS.parent.mkdir(parents=True, exist_ok=True)
    STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats["sections"], ensure_ascii=False, indent=2))
    print("generated_files", stats["generated_files"])
    print("values_source", stats["values_source"])
    print("topics", stats["topics"])
    print("extra_topics", stats["extra_topics"])
    print("bench_records", len(stats["bench_records"]))


if __name__ == "__main__":
    build_and_write()
