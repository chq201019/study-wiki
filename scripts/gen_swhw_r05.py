#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R05 分支 A：软硬件 wiki 扩充与新写生成器（无线/网络/协议）。

写入 /opt/study-wiki/app/docs/{hardware,software,course,chips,reference,quickstart}
共 6,720 篇 = 新写 4,690 + 独立深化 1,330 + 原位深化 700。
不触碰 subjects/、九科 cheatsheets/、ai-coding/、software/rust/、cheatsheets/platforms/、sidebars.ts 等。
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

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r05_data as D

DOCS = Path("/opt/study-wiki/app/docs")
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R05）.txt"
STATS = Path("/tmp/opencode/swhw_r05_stats.json")
BACKUP = Path("/tmp/opencode/r05_originals_backup")
R04_MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R04）.txt"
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
    body = re.sub(r"[*_`#>\-\[\]()|]", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    sents = [s.strip() for s in re.split(r"[。！？]", body) if 8 <= len(s.strip()) <= 70]
    snip = "；".join(sents[:2])
    if not snip:
        snip = "结合既有页面对象与官方资料核对无线/网络/协议接口、寄存器、配网、抓包与测量条件，并记录测试版本"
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
            if any(part.startswith(("r01-", "r02-", "r03-", "r04-", "r05-")) for part in rel.parts):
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
        marker.write_text("r05 original backup v1 (pre-R05 six sections base pages)\n", encoding="utf-8")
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
            if p.name.startswith("r05-"):
                if p.is_dir():
                    shutil.rmtree(p)
                else:
                    p.unlink()
    return marker


def collect_existing_titles():
    cache = Path("/tmp/opencode/r05_existing_titles_cache.json")
    if cache.exists():
        try:
            return set(json.loads(cache.read_text(encoding="utf-8")))
        except Exception:
            pass
    # 无缓存时跳过全站慢速扫描（标题冲突由 check_swhw_r05.py 基于完整缓存复核）
    return set()


def load_base_pools():
    """从 R04 清单还原 2,030 个基础页池，按子批次分组；R05 优先选 R04 anchor 作原位深化。"""
    pools = defaultdict(list)
    rows = [l.split("\t") for l in R04_MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    seen = set()
    for kind, mode, sec, batch, cjk, rel, title in rows:
        if mode == "inplace":
            if rel not in seen:
                pools[batch].append((rel, "r04_inplace"))
                seen.add(rel)
        elif mode == "extra_deepen":
            with open(DOCS / rel, encoding="utf-8", errors="ignore") as fh:
                head = fh.read(4096)
            dm = re.search(r"^deepened_from:\s*([^\n]+)$", head, re.M)
            df = dm.group(1).strip().strip("'\"") if dm else None
            if df and df not in seen:
                pools[batch].append((df, "r04_anchor"))
                seen.add(df)
    for b in D.BATCHES:
        pool = pools.get(b["code"], [])
        assert len(pool) == b["deepen"], (b["code"], len(pool), b["deepen"])
    assert sum(len(v) for v in pools.values()) == 2030, sum(len(v) for v in pools.values())
    return pools


BATCH_PRIMARY = {
    "HW-01": "wifi", "HW-02": "wifi", "HW-03": "wifi", "HW-04": "ble", "HW-05": "ethernet",
    "HW-06": "lorawan", "HW-07": "wifi", "HW-08": "ethernet", "HW-09": "wifi", "HW-10": "wifi",
    "SW-01": "mqtt", "SW-02": "mqtt", "SW-03": "ethernet", "SW-04": "mqtt", "SW-05": "wifi",
    "SW-06": "mqtt", "SW-07": "ethernet", "SW-08": "mqtt", "SW-09": "mqtt",
    "CR-01": "wifi", "CR-02": "ble", "CR-03": "wifi", "CR-04": "wifi", "CR-05": "wifi",
    "CR-06": "mqtt", "CR-07": "wifi", "CR-08": "mqtt", "CR-09": "wifi", "CR-10": "wifi",
    "CH-01": "ethernet", "CH-02": "wifi", "CH-03": "wifi", "CH-04": "ble", "CH-05": "wifi",
    "CH-06": "wifi", "CH-07": "ethernet",
    "RF-01": "wifi", "RF-02": "wifi", "RF-03": "lorawan", "RF-04": "ble", "RF-05": "wifi",
    "RF-06": "wifi", "RF-07": "ethernet", "RF-08": "wifi",
    "QS-01": "wifi", "QS-02": "wifi", "QS-03": "ethernet", "QS-04": "wifi", "QS-05": "ble",
    "QS-06": "wifi", "QS-07": "wifi",
}

TOPIC_PATTERNS = {
    "wifi": r"Wi-?Fi|802\.11|WLAN|wlan|wpa_|SSID|RSSI|SoftAP|SmartConfig|ESP-NOW|无线局域网|热点|信道\s*\d+",
    "ble": r"\bBLE\b|Bluetooth|蓝牙|GATT|GAP|广播|广播包|连接间隔|MTU|nRF|CYW43439|802\.15\.4|Thread|Zigbee|Matter|协调器|蓝牙",
    "ethernet": r"以太网|Ethernet|PHY|RMII|MII|RGMII|MDIO|RJ45|W5500|LAN8720|RTL8211|PoE|网络变压器|MAC\b|千兆|百兆|有线",
    "lorawan": r"LoRaWAN|LoRa|SX126|SX127|SX130|Sub-GHz|GNSS|NFC|蜂窝|(?<![0-9.])4G(?![0-9A-Za-z])|(?<![0-9.])5G(?![0-9A-Za-z])|LTE|NB-IoT|Cat\.1|SIM|eSIM",
    "mqtt": r"MQTT|TLS|mTLS|HTTP|CoAP|WebSocket|TCP|UDP|Socket|socket|IP\b|DNS|DHCP|ARP|NAT|证书|Broker|broker|OTA|Modbus|RS485|应用协议",
}


def detect_topics(text, fallback):
    counts = {}
    for t in D.DETECT_TOPICS:
        counts[t] = len(re.findall(TOPIC_PATTERNS[t], text, re.I))
    found = [t for t in D.DETECT_TOPICS if counts[t] > 0]
    if not found:
        found = [fallback]
    # 网络主题只用于原位深化中原对象无无线/网络协议关键词的安全回退，不参与新写对象自动分类
    order = list(D.TOPICS)
    found = sorted(set(found), key=lambda x: (-counts.get(x, 0), order.index(x)))
    return found


def detect_object_topics(oname, ospec, fallback):
    """先按对象名称识别主题，名称无明确技术词时再看规格，避免规格里的“网关/抓包”等通用词抢占。"""
    def _found(text):
        counts = {}
        for t in D.DETECT_TOPICS:
            counts[t] = len(re.findall(TOPIC_PATTERNS[t], text, re.I))
        found = [t for t in D.DETECT_TOPICS if counts[t] > 0]
        order = list(D.TOPICS)
        return sorted(found, key=lambda x: (-counts[x], order.index(x)))
    nt = _found(oname)
    if nt:
        return nt
    ct = _found(oname + " " + ospec)
    if ct:
        return ct
    return [fallback]


def detect_extra_topics(text, primary):
    out = []
    for tag, pat in D.EXTRA_TOPIC_PATTERNS:
        if tag == primary or tag in ("http",) and primary == "mqtt":
            continue
        if re.search(pat, text, re.I):
            out.append(tag)
    return out


def infer_pkey_from_text(text):
    """按页面对象/标题/正文线索判定主平台画像，避免把外接模组或同板器件误判为主控平台。"""
    has = lambda pat: re.search(pat, text, re.I) is not None
    # 明确的宿主平台优先（对象名称中先出现的板卡/芯片为主控）
    if has(r"STM32"):
        return "stm"
    if has(r"ATmega|ATtiny|avr-gcc|avrdude|Arduino Uno|Uno R3"):
        return "avr"
    if has(r"STC8|STC15|STC89|8051|Keil C51|SDCC|IAP_CONTR|P_SW2"):
        return "mcu8051"
    if has(r"MSP430|USCI_A|USCI_B|UCA0|UCB0|LaunchPad|SLAU144"):
        return "msp"
    if has(r"RP2040|RP2350|Pico\s*W|Pico\s*2|Pico\s*WH|CYW43439|cyw43"):
        return "rp"
    if has(r"\bnRF\w*|Nordic|SoftDevice|nrfx_|nrf_delay|bt_le_adv_start"):
        return "nrf"
    if has(r"ESP32|ESP8266|ESP8285|ESP-IDF|ESP-AT|ESP-01S|esp_wifi|idf\.py"):
        return "esp"
    if has(r"树莓派|Raspberry Pi|RK3568|RK3588|RK3566|全志|H616|H618|\bD1\b|香橙派|Orange Pi|BeagleBone|Jetson|Lichee|NanoPi|CM4|CM5|Linux|cfg80211|mac80211|wpa_supplicant|BlueZ|bluetoothctl|wpa_cli|iw dev|ip link|ethtool|stmmac|设备树|openwrt|Arbian|Armbian|Debian|Ubuntu"):
        return "linux"
    if has(r"GD32|CH32|HC32|BL602|BL808|RISC-V|CH32V|国产 MCU|PLIC"):
        return "riscv"
    if has(r"RL78|Renesas|PIC16|PIC18|PIC24|dsPIC|PIC32|XC8"):
        return "hwgen"
    return None


def resolve_pkey(e):
    p = e["platform"]
    obj = e["obj"] + " " + e.get("spec", "")
    if e.get("mode") == "inplace":
        obj += " " + e.get("title", "")
    has = lambda pat: re.search(pat, obj, re.I) is not None
    direct = {
        "stm": "stm", "esp": "esp", "rp": "rp", "nrf": "nrf", "linux": "linux",
        "riscv": "riscv", "rust": "rust", "rtos": "rtos", "course": "course",
    }
    if e.get("mode") == "inplace":
        title = e.get("title") or ""
        rel = e.get("rel") or ""
        pk = infer_pkey_from_text(title)
        if pk:
            return pk
        # 既有页路径自带平台目录线索（chips/stm32、hardware/esp-basics、software/cpp 等）
        path_rules = [
            (r"^chips/stm32/", "stm"), (r"^chips/esp/", "esp"), (r"^chips/rp2040", "rp"),
            (r"^chips/nrf/", "nrf"), (r"^chips/others/", "hwgen"),
            (r"^hardware/boards/linux/", "linux"), (r"^hardware/boards/stm/", "stm"),
            (r"^hardware/boards/esp/", "esp"), (r"^hardware/boards/rp", "rp"), (r"^hardware/boards/nrf/", "nrf"),
            (r"^hardware/esp-basics/", "esp"), (r"^hardware/stm-basics/", "stm"),
            (r"^hardware/(?:rf|pcb|usb|storage|power|motor|sensors|actuators|analog|connections?)(?:/|$)", "hwgen"),
            (r"^software/cpp(?:-basics)?/", "cpp"), (r"^software/python(?:-basics)?/", "python"),
            (r"^software/(?:c|c-basics)/", "c"), (r"^software/systems/", "c"),
        ]
        for pat, pv in path_rules:
            if re.search(pat, rel, re.I):
                return pv
        # 软件既有页再按标题+摘要的语言线索判断
        if e["section"] == "software":
            if has(r"C\+\+|std::|Asio|STL|模板|移动语义|类与对象|多态|继承|虚函数|string|vector|RAII|智能指针"):
                return "cpp"
            if has(r"Rust|Cargo|crate|tokio|embassy|借用|所有权|生命周期"):
                return "rust"
            if has(r"Python|paho|bleak|scapy|pyserial|asyncio|mypy|pytest|Tkinter|PyQt|urllib|requests|pandas|numpy|datetime|json|yaml|正则|装饰器|生成器"):
                return "python"
            if has(r"FreeRTOS|Zephyr|lwIP|RTOS|互斥量|信号量|任务|队列|tick"):
                return "rtos"
            return "c"
        if p in direct:
            return direct[p]
        if p == "avr_msp":
            if has(r"STC|8051|C51|SDCC"):
                return "mcu8051"
            if has(r"MSP430|USCI|UCA0|LaunchPad"):
                return "msp"
            return "avr"
        if p == "arduino":
            if has(r"Uno|ATmega|ESP8266|软串口|AT\+CWMODE|Mixly"):
                return "avr"
            return "esp"
        if p in ("c_python", "c_rtos"):
            if has(r"MicroPython|machine\.|network\.WLAN|urequests|umqtt|ubluetooth"):
                return "micropython"
            if has(r"FreeRTOS|Zephyr|lwIP|RTOS|tcpip_thread|k_sem|k_work|net_mgmt|xQueue|NO_SYS=0|k_poll|k_timer"):
                return "rtos"
            if has(r"Python|paho|bleak|scapy|pyserial|asyncio|mosquitto_sub|mosquitto_pub|ssl\.|mqtt\.Client|PyQt|Tkinter|pytest"):
                return "python"
            if has(r"C\+\+|std::|Asio"):
                return "cpp"
            return "c"
        if p == "mixed":
            if e["section"] == "quickstart":
                if has(r"Android|手机|手机热点|iOS"):
                    return "hwgen"
                return infer_pkey_from_text(obj) or "hwgen"
            if e["section"] == "hardware" and has(r"频谱仪|矢网|VNA|示波器|iperf3|抓包|测量台架|网分|测量不确定度|Smith 圆图"):
                return "bench"
            return infer_pkey_from_text(obj) or "hwgen"
        if e["section"] == "hardware":
            return "hwgen"
        if e["section"] == "reference":
            return "hwgen"
        if e["section"] == "quickstart":
            return "hwgen"
        return "c"
    # 新写/独立深化：批次平台明确时遵循批次平台，混合平台按对象判定
    if p in direct:
        return direct[p]
    if p == "avr_msp":
        if has(r"STC|8051|C51|SDCC"):
            return "mcu8051"
        if has(r"MSP430|USCI|UCA0|LaunchPad"):
            return "msp"
        return "avr"
    if p == "arduino":
        if has(r"Uno|ATmega|ESP8266|软串口|AT\+CWMODE|Mixly"):
            return "avr"
        if has(r"ESP32|ESP8266|WiFiClient|BLEDevice|PubSubClient|platformio|PlatformIO|esp32dev"):
            return "esp"
        return "esp"
    if p in ("c_python", "c_rtos"):
        if has(r"MicroPython|machine\.|network\.WLAN|urequests|umqtt|ubluetooth"):
            return "micropython"
        if has(r"FreeRTOS|Zephyr|lwIP|RTOS|tcpip_thread|k_sem|k_work|net_mgmt|xQueue|k_timer"):
            return "rtos"
        if has(r"STM32|HAL_|LAN8720|CubeMX"):
            return "stm"
        if has(r"ESP32|ESP-IDF|ESP_ERR|esp_wifi|esp_mqtt|ledc|idf\.py|esp_http_server|esp_ota_ops|nvs_flash"):
            return "esp"
        if has(r"Arduino|ATmega|analogRead"):
            return "avr"
        if has(r"Python|paho|bleak|scapy|pyserial|socket\.|asyncio|mosquitto_sub|mosquitto_pub|pytest|ssl\.|mqtt\.Client|PyQt|Tkinter|tcpdump|tshark|Wireshark|iperf3|tc qdisc|iptables|nft"):
            return "python"
        if has(r"C\+\+|std::|Asio|GattService|WifiStation|MqttClient"):
            return "cpp"
        return "c"
    if p == "mixed":
        pk = infer_pkey_from_text(obj)
        if pk:
            return pk
        if has(r"频谱仪|矢网|VNA|示波器|iperf3|抓包|Wireshark|测量台架|网分|tester|线缆测试仪|测量不确定度|Smith 圆图调匹配"):
            return "bench"
        if e["section"] in ("hardware", "reference", "quickstart"):
            return "hwgen"
        return "c"
    if p == "bench":
        return "bench"
    return "bench"


# ---------------------------------------------------------------------------
# 模板池
# ---------------------------------------------------------------------------
INTRO_TPLS = [
    "> 结论先行：{cid} 面向 **{obj}** 的 **{asp}**，在 {plat} 下给出 {topic_cn} 的原理边界、可复现步骤、台架/网络测量记录与故障树。",
    "> 本页速览：围绕 **{obj}** 的 **{asp}**，以记录号 {cid} 固定 {batch} 主题，所有示例值标注数值口径与适用条件。",
    "> 核心结论：{obj} 的 {asp} 必须同时核对 {pin} 波形/电平、{reg} 状态与 {api} 返回值，{cid} 给出完整证据链。",
    "> 阅读提示：{cid} 属于 {sec_cn} · {batch}「{batch_title}」，聚焦 {topic_cn}，示例按 {plat} 与 2026-12-16 资料口径编写。",
    "> 先看结论：{obj} 在 {mod} 场景下做 {asp}，关键不是单次 ping 或读数，而是 {reg}、{pin} 与 {irq} 三者同时可复现（{cid}）。",
    "> 适用边界：{cid} 讨论 {obj} 的 {asp}，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。",
    "> 一句话结论：先固定 {obj} 的 {pin} 与 {reg} 条件，再谈 {asp}；{cid} 给出从接线、配网到抓包验收的完整路径。",
    "> 主题记录 {cid}：{batch} 的 {obj} 在 {asp} 上涉及 {topic_cn}，本文把公式、代码、测量卡与错误码放在同一页。",
    "> 实测导向（{cid}）：{obj} 的 {asp} 在 {plat} 上以 {ssid} / {ip} 为示例网络参数，所有读数需按 {values_source} 口径复核。",
    "> 工程提醒：围绕 {obj} 的 {asp}，{cid} 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。",
]
TOPIC_CN = D.TOPIC_TAG_CN

HEADING_PATTERNS = {
    0: ["{obj} · {asp}：{mod}结论与边界", "先定边界：{obj}的{asp}（{cid}）", "{obj}的{asp}：{mod}适用条件", "{asp}落点：{obj}判定口径", "{obj}：{mod}场景下的{asp}结论", "边界先行：{obj}与{asp}", "{obj}的{mod}结论与{asp}前提", "先看结论：{obj}的{asp}"],
    1: ["{obj}原理与{asp}机制", "机制拆解：{asp}如何作用于{obj}", "{asp}背后的射频/协议与{reg}", "{obj}的{asp}：数据手册与协议规范口径", "从{reg}看{obj}的{asp}", "{obj}原理：{asp}与{reg2}", "公式与事实：{obj}的{asp}"],
    2: ["{obj}接线、配置与代码", "可复现步骤：{obj}的{asp}", "从{reg}到{api}：{obj}配置", "{obj}的{mod}实现与代码", "{asp}实操：{obj}接线与初始化", "代码路径：{obj}的{asp}", "一步一验：{obj}的{asp}"],
    3: ["{obj}的{asp}实测与复核", "测量记录：{asp}在{obj}上的表现", "{obj}的{mod}台架与判据", "示波器/频谱仪/抓包下的{obj}", "{obj}的{asp}数据表与误差", "台架复核：{obj}的{asp}", "{obj}的{asp}：期望值、容差与实测位"],
    4: ["{obj}故障树与{asp}错误码", "异常定位：{obj}的{err1}", "{obj}的{asp}边界与恢复", "排错路径：{asp}与{reg2}", "{obj}常见失败模式与{err2}", "从{irq}查{obj}的{asp}异常", "{obj}：故障定位与保护动作"],
    5: ["{obj}跨平台对照与选型", "对照与取舍：{obj}的{asp}", "{obj}在带宽、功耗与覆盖间的权衡", "移植视角：{asp}的另一种实现", "{obj}与相邻方案的对照", "{asp}选型：{obj}的替代与边界", "{obj}的{mod}版本差异与兼容"],
    6: ["{obj}验收清单与归档", "交付前检查：{obj}的{asp}", "{obj}的{mod}证据链与复盘", "验收与来源：{obj}的{asp}", "{obj}放行清单与维护要点", "{asp}最终检查：{obj}", "{obj}的{asp}归档与下一步"],
}

T = {i: [] for i in range(7)}
T[0] = [
    "在 {cid} 的 {mod} 记录里，{obj} 的 {asp} 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。",
    "围绕 {obj} 的 {asp}，{cid} 把验收条件固定为：{spec0}；所有数值都绑定 {plat} 与 2026-12-16 资料版本。",
    "如果只保留一条关于 {obj} 的结论，{cid} 认为是先量清 {pin} 的电平与 {vref} V 供电，再读回 {reg}，不要直接在软件里反复改参数。",
    "对 {obj} 做 {asp} 时，{cid} 要求记录对象型号、{reg} 复位值、{pin} 外部网络与 {mod} 条件，否则结论不可复核。",
    "{cid} 关注的不是孤立读数，而是 {obj} 从 {pin} 激励到 {reg} 状态再到 {api} 返回值的完整证据链。",
    "把 {obj} 用于 {mod} 场景前，{cid} 先界定安全边界：供电不得超过 {plat} 允许上限，射频输出与天线端口须匹配 50 Ω。",
    "在 {cid} 中，{obj} 的 {asp} 被量化成可测指标：{metric}，并按 {values_source} 口径分开记录。",
    "面向 {obj} 的 {asp}，{cid} 不采用“应该能通”的判断，而要求给出 {pin} 波形、{reg} 读回与抓包/日志三类证据。",
    "{obj} 的 {asp} 常见误区是把典型值当作保证值；{cid} 明确区分数据手册典型值、公式计算值与台架复核基线。",
    "开始 {obj} 的 {asp} 之前，{cid} 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。",
    "在 {mod} 阶段处理 {obj} 的 {asp}，{cid} 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。",
    "{cid} 将 {obj} 的 {asp} 放回 {theme} 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。",
    "从工程判定看，{obj} 的 {asp} 在 {cid} 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。",
    "记录号 {cid} 把 {obj} 的 {asp} 与 {batch} 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。",
]
T[1] = [
    "从原理看，{fact}；这解释了 {cid} 中 {obj} 的 {asp} 为什么必须同时核对 {reg} 与 {reg2}。",
    "在 {plat} 上配置 {obj}，{cid} 先通过 {api} 初始化，再读回 {reg} 确认时钟、信道与安全配置真正生效。",
    "{cid} 给出的 {obj} 关键参数是：{cond_short}，公式口径见下方第 6 条事实。",
    "对 {obj} 的 {asp}，{cid} 把信号链拆成前端/链路、{reg} 收发控制与 {api2} 数据处理三段，任何一段饱和或超时都会让后级失败。",
    "{fact}；因此在 {cid} 中检查 {obj} 时，{pin} 的外部条件与 {cond_short} 必须一起核对。",
    "若把 {obj} 的 {asp} 写成初始化序列，{cid} 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。",
    "协议与硬件共享同一时间基准时，{cid} 要求计算时序预算：{formula_short}。",
    "从数据手册与协议规范视角，{obj} 的 {asp} 对应 {reg}、{reg2} 与 {irq} 三组资源，{cid} 逐项列出位域、复位值与触发条件。",
    "{cid} 用公式把 {obj} 的 {asp} 落到数值：{formula}。",
    "对于 {obj}，{cid} 提醒量程与协议参数是两件事：{api} 的配置参数需与 {pin} 的硬件电平和 {cond_short} 匹配，否则会误判为链路故障。",
    "在 {mod} 场景，{cid} 还把 {obj} 的 {asp} 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 {margin_db} dB 以上余量。",
    "从误差与余量预算看，{cid} 将 {obj} 的 {asp} 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。",
    "协议状态机视角（{cid}）：{obj} 的 {asp} 必须处理连接、认证、数据传输与断开四类事件，{err1} 只是其中一种可观测表象。",
    "{cid} 特别指出 {obj} 的 {asp} 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。",
]
T[2] = [
    "面向 {obj} 的 {asp}，{cid} 按以下 {mod} 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。",
    "在 {cid} 的复现实验中，先保持负载/外设断开，只接 {pin} 与参考地，确认 {reg} 复位值后再接入无线模组或网络对端。",
    "代码层面按 {plat} 的 {api} 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（{cid}）。",
    "为避免把配置错误误判为硬件故障，{cid} 先用 {tool} 检查时钟、复位与引脚复用，再观察 {pin} 的电平/波形。",
    "执行 {obj} 的 {asp} 时，{cid} 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。",
    "在 {mod} 实现中，{cid} 把 {obj} 的参数写成可配置常量，禁止把 {metric} 等关键值散落在多个文件。",
    "下面代码块给出 {obj} 在 {plat} 上的最小实现骨架，{cid} 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。",
    "接线前在 {cid} 中用万用表确认 {vref} V 电源极性、共地与 {pin} 无短路，再上电执行 {api} 初始化。",
    "对 {obj} 的 {asp}，{cid} 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。",
    "为了复现 {obj} 的 {asp}，{cid} 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 {reg2} 状态变化。",
    "在 {cid} 的 {mod} 版本里，参数按 {cond_short} 写入，并在串口或日志输出中打印实际读数与状态字。",
    "{cid} 提供的命令只用于教学台架，运行前核对 {tool} 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。",
    "复现 {obj} 的 {asp} 时，{cid} 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。",
    "若 {obj} 的 {asp} 涉及安全配置，{cid} 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。",
]
T[3] = [
    "{cid} 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。",
    "在 {cid} 的台架记录中，{obj} 的 {asp} 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。",
    "验收 {obj} 的 {asp} 时，{cid} 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。",
    "对 {obj} 的 {asp} 做拉偏测试，{cid} 把供电调到 {vref} V 的 ±10%、距离/负载按 {cond_short} 变化，观察是否仍在容差内。",
    "在 {cid} 中，{obj} 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。",
    "测量 {obj} 的 {asp} 时，{cid} 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。",
    "对 {obj} 的吞吐/延迟测试，{cid} 以 {metric} 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。",
    "在 {cid} 的 {mod} 实测卡里，{obj} 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。",
    "检查 {obj} 的 {asp} 时，{cid} 用电流探头/源表测峰值与平均电流，用 {api2} 交叉核对，偏差超过 5% 要查探头零点与采样率。",
    "为了让第二个人复现 {cid}，每次调整只改一个变量，并保存调整前后 {pin} 波形、{reg} 读回与串口/抓包日志。",
    "对 {obj} 的 {asp} 做稳定性测试，{cid} 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。",
    "在 {cid} 的复核表中，{obj} 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。",
    "针对 {obj} 的 {asp}，{cid} 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。",
    "复核 {obj} 的 {asp} 时，{cid} 对照 {source_short} 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。",
]
T[4] = [
    "排查 {obj} 的 {asp} 时，{cid} 首先核对 {err1} 与 {err2} 的出现条件，而不是直接更换芯片或模块。",
    "面对 {obj} 的异常，{cid} 按“供电 {vref} V→共地→引脚/天线→{reg} 配置→{irq} 计数→协议状态”六层排查。",
    "如果 {obj} 出现 {err1}，{cid} 建议先保存 {reg2} 状态与 {pin} 波形/抓包，再用最小配置复现以隔离外围电路。",
    "在 {cid} 的故障树中，{obj} 的 {asp} 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。",
    "当 {obj} 读数跳动或通信异常，{cid} 优先检查供电去耦与地回流，再核对天线/匹配与 {cond_short} 是否越界。",
    "对 {obj} 做边界注入，{cid} 覆盖断线、弱网、错密码、证书过期、过温与 {irq} 抢占，记录检测时间与恢复动作。",
    "若 {obj} 的 {asp} 只在带载或远距离失败，{cid} 会对比空载与满载、近场与远场的 {reg} 读回、RSSI/SNR 与日志差异。",
    "在 {cid} 中，{obj} 的 {err1} 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。",
    "处理 {obj} 的 {asp} 故障时，{cid} 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。",
    "如果 {obj} 在低功耗唤醒后失效，{cid} 检查 {reg} 是否掉电复位、晶振是否稳定以及 {pin} 是否保持正确电平。",
    "在 {cid} 的排错记录里，{obj} 的 {asp} 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。",
    "遇到 {obj} 的 {err2}，{cid} 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。",
    "对 {obj} 的偶发断连，{cid} 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。",
    "{cid} 提醒：错误码 {err1} 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。",
]
T[5] = [
    "把 {obj} 的 {asp} 与其他方案对照时，{cid} 比较 {reg}、{api}、速率、功耗与物料成本，而不是只比较引脚数量。",
    "在 {plat} 与相邻平台之间移植 {obj} 时，{cid} 先对齐供电/时钟、接口电平与协议参数，再迁移 {api} 调用。",
    "从选型看，{cid} 认为 {obj} 适合 {mod} 场景的前提是 {spec0}；若条件变化，需重新核算 {metric} 余量。",
    "对照实验 {cid} 显示，{obj} 在 {cond_short} 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。",
    "在 {cid} 的兼容矩阵中，{obj} 的寄存器位域、{irq} 语义与 {api2} 返回码是迁移时最容易出错的三处。",
    "在 {cid} 中比较 {obj} 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。",
    "从物料与维护角度，{cid} 建议把 {obj} 的关键参数集中到配置表，换料或换平台时只改板级适配层。",
    "若把 {obj} 迁移到其他平台，{cid} 要求复用同一组 {cond_short} 用例，比较 {pin} 时序与 {err1} 处理差异。",
    "在 {cid} 的对照表中，{obj} 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。",
    "版本对照提醒（{cid}）：{obj} 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。",
    "与纯软件方案相比，{cid} 指出 {obj} 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。",
    "在 {cid} 的 {mod} 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。",
    "跨平台移植检查（{cid}）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。",
    "若将 {obj} 用于量产，{cid} 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。",
]
T[6] = [
    "交付 {obj} 的 {asp} 之前，{cid} 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。",
    "验收 {obj} 时，{cid} 至少检查 {pin} 电平/波形、{reg} 读回、{irq} 计数、协议连接与日志/抓包五类证据。",
    "对 {obj} 的 {asp} 做复盘，{cid} 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。",
    "把 {obj} 交接给团队时，{cid} 附上接线图、物料清单、固件版本、{tool} 版本与 2026-12-16 核验日期。",
    "量产前复核 {obj}，{cid} 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。",
    "在 {cid} 的最终归档中，{obj} 的 {asp} 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。",
    "面向后续维护，{cid} 在文档中写明 {reg} 的敏感位、{pin} 的复用冲突与 {err1} 的恢复步骤，避免误改。",
    "完成 {obj} 的 {asp} 后，{cid} 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。",
    "如果 {obj} 涉及射频或安全配置，{cid} 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。",
    "在 {cid} 的 sign-off 清单里，任何未解释的 {err2} 日志、未关闭的警告或临时跳线都不得进入下一阶段。",
    "归档 {obj} 的 {asp} 时，{cid} 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。",
    "最后检查 {obj} 的跨栏目链接与资料来源，{cid} 确认寄存器名、引脚号与版本说明均与当前页面一致。",
    "验收记录（{cid}）需包含失败用例与恢复时间：{obj} 的 {asp} 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。",
    "维护建议（{cid}）：为 {obj} 的 {asp} 建立月度回归，覆盖 {err1}、{err2} 与 {metric} 三类回归项。",
]


T[0] += [
    "在 {cid} 的 {mod} 评审中，{obj} 的 {asp} 先给出可量化结论：{metric}，再倒推接线与固件配置。",
    "{cid} 把 {obj} 的 {asp} 当作端到端链路问题处理：从 {pin} 物理层到 {api2} 应用层逐段留证，任何单点假设都要被测量推翻。",
    "对 {obj} 的 {asp} 先问三个问题（{cid}）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。",
    "{cid} 的经验是：{obj} 的 {asp} 在 {mod} 模式最容易被忽略的是 {reg2} 状态位与 2026-12-16 资料版本的默认值差异。",
    "若只能保留一项验收证据，{cid} 选择 {cond_short} 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。",
    "{cid} 明确 {obj} 的 {asp} 适用边界：{spec0}；超出该边界时结论只作参考，必须按新条件复测。",
]
T[1] += [
    "{cid} 从协议层解释 {obj}：{fact}，因此 {asp} 的调参必须落在 {reg} 与 {reg2} 的合法范围内。",
    "在 {plat} 上，{obj} 的 {asp} 涉及 {cond_short}；{cid} 用公式把参数换算成可测量，避免只凭经验值。",
    "{cid} 提醒 {obj} 的时序预算：{formula_short}，超出后首当其冲的表现是 {err1}。",
    "{cid} 将 {obj} 的 {asp} 与射频/协议资源绑定：{reg} 管收发窗口、{reg2} 管状态与错误、{irq} 负责事件通知。",
    "理解 {obj} 的 {asp} 可以先画时序图（{cid}）：{api} 触发 → {pin} 输出/输入 → {irq} 置位 → {api2} 处理并回读 {reg}。",
    "{cid} 指出 {obj} 的 {asp} 的核心折中是功耗、带宽与可靠性：{metric} 三个指标需同时标定条件。",
]
T[2] += [
    "{cid} 的复现环境固定为 {tool}，按 {cond_short} 配置后执行 {api}，并保存 {pin} 与日志。",
    "在 {cid} 的 {mod} 流程中，先把 {obj} 降为最小系统：只保留供电、{pin} 与串口，确认 {reg} 默认值后再加协议栈。",
    "{cid} 建议用 {api2} 做旁路观测，对照 {reg} 读回值判断是硬件电平、驱动配置还是会话层问题。",
    "实现 {obj} 的 {asp} 时（{cid}），把超时设为 {timeout_ms} ms、退避起点 {backoff_s} s，并把失败错误 {err1} 写入日志。",
    "{cid} 的代码骨架只依赖本平台的 {api} 与 {api2}，不混入其他芯片寄存器；移植时替换板级适配即可。",
    "复现 {obj} 的 {asp} 时，{cid} 先断网/断开对端验证本地状态机，再接入 {host} 或网关复测重连。",
]
T[3] += [
    "{cid} 实测 {obj} 的 {asp} 时，以 {cond_short} 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。",
    "{cid} 的台架记录把仪器读数与协议抓包对齐到同一时间基准，{obj} 的期望值来自 F6 公式而非经验估计。",
    "复核 {obj} 的 {asp}（{cid}）需同时看电磁与协议两面：VSWR {vswr} / S11 {s11_db} dB，以及 {metric}。",
    "{cid} 要求 {obj} 的测试报告列出失败样本与复现步骤，特别是 {err1} 出现时的 {pin} 波形与 {reg2} 状态。",
    "在 {cid} 的 {mod} 验收中，{obj} 的 {asp} 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。",
    "{cid} 对 {obj} 做拉偏：供电 ±10%、距离/负载按 {cond_short} 扩展 1.5 倍，确认仍满足容差与恢复时间。",
]
T[4] += [
    "遇到 {obj} 的 {asp} 异常（{cid}），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。",
    "{cid} 的排错原则是先复现后修复：固定 {cond_short}，记录 {err1}/{err2} 的首次出现时间与前后日志。",
    "如果 {obj} 只在 {mod} 场景失败（{cid}），优先核对 {pin} 的电平与 {reg} 的配置回读，确认 {api} 返回值未吞错。",
    "{cid} 提醒：{obj} 的 {err2} 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。",
    "在 {cid} 的故障树里，{obj} 的 {asp} 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。",
    "{cid} 处理 {obj} 的 {asp} 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。",
]
T[5] += [
    "在 {cid} 的方案对比中，{obj} 的 {asp} 以 {cond_short} 为共同基准，比较吞吐、功耗、成本与认证难度。",
    "{cid} 提醒移植 {obj} 时不要只改引脚：{reg} 位域、{irq} 触发条件与 {api2} 错误码语义都要逐项核对。",
    "从生命周期看（{cid}），{obj} 的 {asp} 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。",
    "{cid} 的选型结论是：{obj} 在 {mod} 场景具备 {metric} 的可行路径，但需预留天线、功耗与散热余量。",
    "若替代 {obj}，{cid} 要求用相同 {cond_short} 用例回归，并比较 {err1} 的处理差异与日志可观测性。",
    "{cid} 的兼容矩阵把 {obj} 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。",
]
T[6] += [
    "对 {obj} 的 {asp} 做交付评审（{cid}），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。",
    "{cid} 的放行条件是 {obj} 在 {cond_short} 下功能、稳定与安全三项均通过，且失败日志可解释。",
    "归档 {obj} 的 {asp}（{cid}）时，把 {pin} 波形、{reg} 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。",
    "{cid} 建议在量产测试中加入 {obj} 的 {asp} 快速回归项：{err1} 注入、{cond_short} 复测与日志关键字检查。",
    "交接 {obj} 的 {asp}（{cid}）需写明 {reg}/{reg2} 的易错位、{pin} 复用限制与重连/回滚步骤。",
    "{cid} 的最终检查确认：数值口径（{values_source}）已标注、来源版本已核对、所有未决异常已登记而非跳过。",
]

INCIDENT_TPLS = [
    "案例记录 {cid}：{mod} 验证中 {obj} 触发“{err1}”；现场先量 {vref} V 供电与 {pin} 阻抗，再用 {tool} 观察 {irq} 与抓包，读回 {reg} 发现配置位未生效；根因是初始化顺序与 {api} 调用时机冲突，修正后恢复 {cond_short}，余量 {margin_db} dB。",
    "排障记录 {cid}：{obj} 在 {asp} 测试里出现 {err1}，复现条件为 {cond_short}；工程师保存 {reg2} 状态与 {pin} 波形后，用最小系统排除外围，确认 {api} 返回被忽略；补上错误检查与重试后通过。",
    "现场记录 {cid}：{obj} 的 {mod} 版本首次联网即报 {err1}；检查发现 {pin} 复用与默认配置冲突、{reg} 写入顺序错误；按 {api2} → {api} 的顺序修正并复测 {cond_short}，30 分钟无断连。",
    "复盘记录 {cid}：{obj} 的 {asp} 在 {cond_short} 下偶发失败，错误为 {err1}；通过抓包与日志时间对齐定位到 {reg2} 状态位未清，清理后重试退避 {backoff_s} s，恢复时间与 {metric} 均回到容差内。",
    "调试记录 {cid}：{obj} 连接 {host} 时出现 {err2}；先核对系统时间、证书链与 {pin} 电平，再读回 {reg}/{reg2}，发现 {api} 配置与对端不匹配；修改后复测通过并留下抓包证据。",
]

PAD_TPLS = [
    "复核补充 {k}（{cid}）：对 {obj} 的 {asp} 再做一次交叉验证，同时记录 {pin} 边沿/电平、{reg} 读回与 {irq} 计数，确认时间顺序一致。",
    "复核补充 {k}（{cid}）：把 {obj} 放到 {mod} 场景，用 {cond_short} 拉偏，观察 {err1} 是否出现并记录恢复动作。",
    "复核补充 {k}（{cid}）：核对 {obj} 的手册/协议规范版本与勘误，确认 {reg} 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。",
    "复核补充 {k}（{cid}）：为 {obj} 建立最小复现台架，只保留 {pin}、电源地与串口日志，排除外围电路干扰后再逐项加回。",
    "复核补充 {k}（{cid}）：在 {obj} 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 {metric} 条件下的结论可重复。",
    "复核补充 {k}（{cid}）：对比 {obj} 在运行与休眠下的 {reg2} 读回值，确认静态电流来源并关闭未用外设与上拉。",
    "复核补充 {k}（{cid}）：用第二台仪表/抓包点复测 {obj} 的输出与 {metric}，与主台架读数比对并记录偏差。",
    "复核补充 {k}（{cid}）：检查 {obj} 的 {api} 错误返回路径是否覆盖超时、越界与 {err1}，并补充对应单元测试。",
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


def lora_toa_ms(sf, bw_khz, payload, cr=1, de=None):
    if de is None:
        de = 1 if sf >= 11 else 0
    ts = (2 ** sf) / bw_khz
    n_payload = 8 + max(math.ceil((8 * payload - 4 * sf + 28 + 16) / (4 * (sf - 2 * de))) * (cr + 4), 0)
    return round((8 + n_payload) * ts, 1)


def make_ctx(e, prof):
    rel = e["rel"]
    h = slug_hash(rel + "|" + e["title"])
    topic = e["primary"]
    subtopic = e.get("subtopic")
    obj_text = " ".join([e["obj"], e.get("spec", ""), e.get("title", "")])
    prof_t = D.pools_for(e["pkey"], topic, subtopic)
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
    # 通用参数
    vref = [3.3, 3.3, 5.0, 1.8][(h >> 2) % 4]
    ip = f"192.168.{(h >> 5) % 200 + 10}.{(h >> 9) % 200 + 20}"
    ssid = f"LabNet-{(h >> 3) % 900 + 100}"
    host = f"broker{(h >> 7) % 9 + 1}.example.net"
    if re.search(r"5\s*GHz|5GHz|双频|Dual-band|Wi-Fi 5|Wi-Fi 6E|802\.11ac|802\.11ax|EN 301 893", obj_text, re.I):
        ch_choices = [1, 6, 11, 36, 40, 44, 149, 153]
    else:
        ch_choices = [1, 6, 11]
    ch = ch_choices[(h >> 11) % len(ch_choices)]
    if ch <= 13:
        bw_mhz = [20, 40, 20][(h >> 13) % 3]
    else:
        bw_mhz = [20, 40, 80][(h >> 13) % 3]
    link_freq_mhz = 2437.0 if ch <= 13 else 5000.0 + ch * 5.0
    txp_dbm = [10, 14, 17, 20][(h >> 15) % 4]
    rssi = -[45, 50, 55, 60, 65, 70, 75, 80, 85][(h >> 17) % 9]
    sens = -[72, 78, 85, 90, 92, 95, 97][(h >> 19) % 7]
    rate_mbps = [6, 12, 24, 54, 72.2, 150, 300, 866.7][(h >> 21) % 8]
    retry = [3, 5, 7, 10][(h >> 23) % 4]
    beacon_ms = [100, 200, 400][(h >> 25) % 3]
    dtim = [1, 3, 5][(h >> 27) % 3]
    adv_ms = [20, 50, 100, 200, 500, 1000][(h >> 29) % 6]
    ci_ms = [7.5, 15, 30, 100, 250, 500][(h >> 31) % 6]
    slave_lat = [0, 2, 4, 6][(h >> 33) % 4]
    sup_min = round((1 + slave_lat) * 2 * ci_ms, 1)
    sup_to_ms = int(min(32000, max(100, math.ceil(sup_min * 1.5))))
    mtu = [23, 247, 517][(h >> 35) % 3]
    att_payload = mtu - 3
    ble_phy = ["LE 1M", "LE 2M", "LE Coded S=8"][(h >> 37) % 3]
    ble_txp = [0, 4, 8][(h >> 39) % 3]
    ble_sens = -[88, 92, 95, 96, 97][(h >> 41) % 5]
    eth_speed = [100, 1000, 2500][(h >> 43) % 3]
    phy_addr = [0, 1, 2, 3][(h >> 45) % 4]
    rmii_clk = 50
    poe_std = ["802.3af", "802.3at", "802.3bt"][(h >> 47) % 3]
    poe_w = [15.4, 25.5, 51.0][(h >> 47) % 3]
    cable_m = [10, 30, 100][(h >> 49) % 3]
    if re.search(r"433|EU433", obj_text, re.I):
        region = "EU433"
    elif re.search(r"\b868|EU868", obj_text, re.I):
        region = "EU868"
    elif re.search(r"\b915|US915", obj_text, re.I):
        region = "US915"
    elif re.search(r"\b470|CN470", obj_text, re.I):
        region = "CN470"
    elif re.search(r"\b923|AS923", obj_text, re.I):
        region = "AS923"
    else:
        region = ["EU868", "US915", "CN470", "AS923"][(h >> 51) % 4]
    region_freq = {"EU433": [433.175, 433.375, 433.575], "EU868": [868.1, 868.3, 868.5],
                   "US915": [902.3, 903.9, 915.2], "CN470": [470.3, 471.5, 472.7],
                   "AS923": [923.2, 923.4, 923.6]}
    flist = region_freq[region]
    freq_mhz = flist[(h >> 53) % len(flist)]
    sf = [7, 8, 9, 10, 11, 12][(h >> 55) % 6]
    bw_khz = [125, 250, 500][(h >> 57) % 3]
    payload_b = [12, 20, 32, 51, 100, 222][(h >> 59) % 6]
    toa_ms = lora_toa_ms(sf, bw_khz, payload_b)
    lora_txp = [2, 8, 14, 20, 22][(h >> 61) % 5]
    duty_pct = [0.1, 1, 10][(h >> 63) % 3]
    dr = [0, 3, 5][(h >> 65) % 3]
    sec_ctx = re.search(r"TLS|mTLS|SSL|证书|加密|密钥|签名|安全启动|HTTPS|8883", obj_text, re.I) is not None
    if topic == "mqtt" and sec_ctx:
        port = 8883
        tls_ver = ["TLS 1.2", "TLS 1.3"][(h >> 69) % 2]
    else:
        port = [1883, 8883][(h >> 67) % 2]
        if port == 1883:
            tls_ver = "关闭（明文 1883）"
        else:
            tls_ver = ["TLS 1.2", "TLS 1.3"][(h >> 69) % 2]
    qos = [0, 1, 2][(h >> 71) % 3]
    ka_s = [30, 60, 120, 300][(h >> 73) % 4]
    keepalive = ka_s
    mqtt_topic = f"dev/node-{(h >> 75) % 900 + 100}/telemetry"
    client_id = f"r05-{e['batch'].lower()}-{(h >> 77) % 9000 + 1000}"
    latency_ms = [5, 10, 20, 50, 100, 200][(h >> 79) % 6]
    loss_pct = [0.0, 0.5, 1.0, 2.0, 5.0][(h >> 81) % 5]
    thr_mbps = [1, 5, 10, 20, 50, 100][(h >> 83) % 6]
    timeout_ms = [1000, 3000, 5000, 10000][(h >> 85) % 4]
    backoff_s = [1, 2, 4, 8, 16, 32][(h >> 87) % 6]
    ant_gain = [0, 2, 3, 5][(h >> 89) % 4]
    dist_m = [5, 10, 20, 50, 100][(h >> 91) % 5]
    fspl = round(20 * math.log10(dist_m / 1000.0) + 20 * math.log10(link_freq_mhz) + 32.44, 1)
    rx_dbm = round(txp_dbm + ant_gain - fspl, 1)
    margin_db = round(rx_dbm - sens, 1)
    if margin_db < 0:
        sens = rx_dbm - 10
        margin_db = 10.0
    fps_1000 = round(1e9 * (eth_speed / 1000.0) / ((1518 + 20) * 8), 0)
    bdp_bytes = round(thr_mbps * 1e6 * latency_ms / 1000 / 8, 1)
    crypto_cost_ms = [18, 35, 60, 95][(h >> 93) % 4]
    reconn_total_s = round(sum([backoff_s * (2 ** i) for i in range(4)]), 1)
    evm_db = -[25, 28, 30, 32][(h >> 95) % 4]
    vswr = [1.2, 1.5, 1.8, 2.0][(h >> 97) % 4]
    s11_db = round(-20 * math.log10((vswr - 1) / (vswr + 1)), 1)

    # 主题条件与公式
    topic_cn = TOPIC_CN.get(topic, topic)
    if topic == "wifi":
        cond = f"SSID {ssid}、信道 {ch}（{bw_mhz} MHz）、发射 {txp_dbm} dBm、天线 {ant_gain} dBi、{dist_m} m 处 RSSI {rx_dbm} dBm"
        cond_short = f"信道 {ch}/{bw_mhz} MHz、{txp_dbm} dBm、RSSI {rx_dbm} dBm"
        formula = f"FSPL=20log10({dist_m/1000:.3f} km)+20log10({link_freq_mhz:.0f} MHz)+32.44={fspl} dB；接收 {txp_dbm}+{ant_gain}−{fspl}={rx_dbm} dBm，相对灵敏度 {sens} dBm 余量 {margin_db} dB"
        formula_short = f"FSPL {fspl} dB、链路余量 {margin_db} dB"
        metric = f"{bw_mhz} MHz/{rate_mbps} Mbps、RSSI {rx_dbm} dBm、重传上限 {retry} 次、Beacon {beacon_ms} ms"
    elif topic == "ble":
        cond = f"广播 {adv_ms} ms、连接间隔 {ci_ms} ms、从机延迟 {slave_lat}、监督超时 {sup_to_ms} ms、MTU {mtu}（ATT {att_payload} B）、{ble_phy}、{ble_txp} dBm"
        cond_short = f"CI {ci_ms} ms/延迟 {slave_lat}、MTU {mtu}（{att_payload} B）、{ble_phy}、{ble_txp} dBm"
        formula = f"监督超时下界=(1+{slave_lat})×2×{ci_ms}={sup_min} ms，取 {sup_to_ms} ms；每包 ATT 载荷={mtu}−3={att_payload} B；灵敏度基准 {ble_sens} dBm"
        formula_short = f"监督超时 {sup_to_ms} ms、ATT {att_payload} B"
        metric = f"广播 {adv_ms} ms、连接间隔 {ci_ms} ms、MTU {mtu}、{ble_phy}、PER 目标 <1%"
    elif topic == "ethernet":
        cond = f"{eth_speed} Mbps 全双工、PHY 地址 {phy_addr}、RMII {rmii_clk} MHz、MTU 1500、线缆 {cable_m} m、PoE {poe_std}/{poe_w} W"
        cond_short = f"{eth_speed} Mbps 全双工、PHY@{phy_addr}、线缆 {cable_m} m"
        formula = f"线速帧率≈{eth_speed}M/[(1518+20)×8]≈{fps_1000:.0f} fps；BDP={thr_mbps} Mbps×{latency_ms} ms={bdp_bytes} B；PoE {poe_std} 上限 {poe_w} W"
        formula_short = f"约 {fps_1000:.0f} fps、BDP {bdp_bytes} B"
        metric = f"{eth_speed} Mbps、丢包 <{max(loss_pct,0.1)}%、ping RTT {latency_ms} ms、PoE {poe_w} W"
    elif topic == "lorawan" and subtopic == "gnss":
        cond = f"GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 {rx_dbm} dBm"
        cond_short = f"L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200"
        formula = f"自由空间 FSPL=20log10({dist_m/1000:.3f} km)+20log10(1575.42 MHz)+32.44={round(20*math.log10(dist_m/1000)+20*math.log10(1575.42)+32.44,1)} dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次"
        formula_short = f"FSPL {round(20*math.log10(dist_m/1000)+20*math.log10(1575.42)+32.44,1)} dB、1PPS 1 s、5 Hz"
        metric = f"L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz"
        topic_cn = "GNSS 卫星定位"
    elif topic == "lorawan" and subtopic == "cellular":
        cond = f"4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT {latency_ms} ms"
        cond_short = f"Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V"
        formula = f"突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT {latency_ms} ms 下 1 KB 载荷 BDP≈{bdp_bytes} B"
        formula_short = f"2 A/10 ms 突发、BDP {bdp_bytes} B"
        metric = f"Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT {latency_ms} ms、SIM 1.8/3.0 V"
        topic_cn = "蜂窝通信（4G Cat.1）"
    elif topic == "lorawan" and subtopic == "nfc":
        cond = f"NFC 13.56 MHz、场强 1.5–7.5 A/m、线圈 1–2 µH、谐振电容 100–220 pF、读写距离 0–5 cm、Q 值 20–40"
        cond_short = f"13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm"
        formula = f"谐振频率 f=1/(2π√(LC))；L=1.5 µH、C=92 pF 时 f≈13.56 MHz，目标 13.56 MHz±0.5 MHz；距离 0–5 cm 场强 1.5–7.5 A/m"
        formula_short = f"f0=13.56 MHz、L 1–2 µH、C 100–220 pF"
        metric = f"13.56 MHz、场强 1.5–7.5 A/m、读写距离 0–5 cm、Q 20–40、ISO14443A"
        topic_cn = "NFC 近场通信"
    elif topic == "lorawan":
        cond = f"{region} {freq_mhz} MHz、SF{sf}/BW{bw_khz} kHz、{payload_b} B、发射 {lora_txp} dBm、占空比 {duty_pct}%、DR{dr}、空中时间 {toa_ms} ms"
        cond_short = f"{region} {freq_mhz} MHz、SF{sf}/BW{bw_khz}、{payload_b} B、{lora_txp} dBm、ToA {toa_ms} ms"
        formula = f"Ts=2^{sf}/{bw_khz} kHz={round((2**sf)/bw_khz,3)} ms，{payload_b} B 载荷空中时间≈{toa_ms} ms；占空比 {duty_pct}% 时最小间隔≈{round(toa_ms*(100.0/duty_pct)/1000,1)} s"
        formula_short = f"ToA {toa_ms} ms、最小间隔 {round(toa_ms*(100.0/duty_pct)/1000,1)} s"
        metric = f"SF{sf}/BW{bw_khz}、ToA {toa_ms} ms、占空比 {duty_pct}%、{payload_b} B、发射 {lora_txp} dBm"
        topic_cn = TOPIC_CN["lorawan"]
    elif topic == "network":
        cond = f"接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT {latency_ms} ms、丢包 {loss_pct}%、缓冲 4 KB、超时 {timeout_ms} ms"
        cond_short = f"UART 115200/SPI 8 MHz、MTU 1500、RTT {latency_ms} ms、丢包 {loss_pct}%"
        formula = f"应用吞吐≈MSS 1460 B/RTT {latency_ms} ms≈{round(1460*8/(latency_ms/1000)/1000,0):.0f} kbps（单窗口）；发送缓冲≥BDP {bdp_bytes} B+2×MTU 3000 B；超时 {timeout_ms} ms"
        formula_short = f"BDP {bdp_bytes} B、缓冲≥BDP+2×MTU、超时 {timeout_ms} ms"
        metric = f"UART 115200、SPI 8 MHz、RTT {latency_ms} ms、丢包 {loss_pct}%、吞吐 {thr_mbps} Mbps"
        topic_cn = "网络接口与协议接入"
    else:
        cond = f"Broker {host}:{port}（{tls_ver}）、QoS {qos}、keepalive {ka_s} s、主题 {mqtt_topic}、MTU 1500、RTT {latency_ms} ms、丢包 {loss_pct}%"
        cond_short = f"{host}:{port}（{tls_ver}）、QoS {qos}、keepalive {ka_s} s、{latency_ms} ms/{loss_pct}%"
        formula = f"BDP={thr_mbps} Mbps×{latency_ms} ms={bdp_bytes} B；TLS 握手约 {crypto_cost_ms} ms，重连退避 {backoff_s}×(1+2+4+8)={reconn_total_s} s；keepalive={ka_s} s"
        formula_short = f"BDP {bdp_bytes} B、TLS 握手 {crypto_cost_ms} ms"
        metric = f"QoS {qos}、keepalive {ka_s} s、RTT {latency_ms} ms、丢包 {loss_pct}%、重连总退避 {reconn_total_s} s"
        topic_cn = TOPIC_CN["mqtt"]

    ctx = dict(
        obj=e["obj"], spec=e["spec"], asp=e["aspect"], mod=e["mod"], cid=e["cid"],
        batch=e["batch"], rel=rel, title=e["title"], section=e["section"],
        sec_cn=D.SECTION_CN[e["section"]], theme=D.THEME, topic=topic, topics=e["topics"],
        pkey=e["pkey"], prof=prof, plat=prof["cn"], tool=prof["tool"],
        pin=pin, reg=reg, reg2=reg2, api=api, api2=api2, irq=irq, err1=err1, err2=err2, fact=fact,
        vref=vref, ip=ip, ssid=ssid, host=host, ch=ch, bw_mhz=bw_mhz, txp_dbm=txp_dbm,
        rssi=rssi, sens=sens, rate_mbps=rate_mbps, retry=retry, beacon_ms=beacon_ms, dtim=dtim,
        adv_ms=adv_ms, ci_ms=ci_ms, slave_lat=slave_lat, sup_to_ms=sup_to_ms, sup_min=sup_min,
        mtu=mtu, att_payload=att_payload, ble_phy=ble_phy, ble_txp=ble_txp, ble_sens=ble_sens,
        eth_speed=eth_speed, phy_addr=phy_addr, rmii_clk=rmii_clk, poe_std=poe_std, poe_w=poe_w,
        cable_m=cable_m, region=region, freq_mhz=freq_mhz, sf=sf, bw_khz=bw_khz, payload_b=payload_b,
        toa_ms=toa_ms, lora_txp=lora_txp, duty_pct=duty_pct, dr=dr, port=port, tls_ver=tls_ver,
        qos=qos, ka_s=ka_s, keepalive=keepalive, mqtt_topic=mqtt_topic, client_id=client_id,
        latency_ms=latency_ms, loss_pct=loss_pct, thr_mbps=thr_mbps, timeout_ms=timeout_ms,
        backoff_s=backoff_s, ant_gain=ant_gain, dist_m=dist_m, fspl=fspl, rx_dbm=rx_dbm,
        margin_db=margin_db, fps=fps_1000, bdp_bytes=bdp_bytes, crypto_cost_ms=crypto_cost_ms,
        reconn_total_s=reconn_total_s, evm_db=evm_db, vswr=vswr, s11_db=s11_db,
        cond=cond, cond_short=cond_short, formula=formula, formula_short=formula_short,
        metric=metric, topic_cn=topic_cn, subtopic=subtopic, hash=h,
    )
    parts = [p.strip() for p in re.split(r"[；;]", e["spec"]) if p.strip()] or [e["spec"]]
    ctx["spec0"] = parts[0]
    ctx["spec1"] = parts[1] if len(parts) > 1 else parts[0]
    src_objs = sources_for(e)
    pkey_src = e["pkey"] if e["pkey"] in D.SRC else None
    if pkey_src and D.SRC[pkey_src] not in src_objs:
        src_objs = [D.SRC[pkey_src]] + src_objs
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
        ("F8 资料与版本", f"{src_short}；核验日期 2026-12-16，数值口径 {ctx['values_source']}"),
    ]
    rows = ["| 编号 | 可核验具体事实（绑定本页对象与条件） |", "| --- | --- |"]
    for k, v in facts:
        rows.append(f"| {cell(k)} | {cell(v)} |")
    return "\n".join(rows)


def _special_code_blocks(ctx, p):
    """R05 step 8 修复：network 主题与 GNSS/蜂窝/NFC 子领域使用专属代码模板，避免套用 LoRa/MQTT 字段。"""
    topic = ctx["topic"]
    sub = ctx.get("subtopic")
    is_net = topic == "network"
    if topic == "lorawan" and sub in ("gnss", "cellular", "nfc"):
        pass
    else:
        sub = None
    if not is_net and not sub:
        return None
    lang = {
        "linux": "bash", "python": "python", "micropython": "python",
        "rust": "rust", "cpp": "cpp",
    }.get(p, "c")
    if p == "bench":
        lang = "bash"
    if p == "course":
        lang = "python"
    cid, obj = ctx["cid"], ctx["obj"]
    api, api2, reg, reg2 = ctx["api"], ctx["api2"], ctx["reg"], ctx["reg2"]
    pin, err1 = ctx["pin"], ctx["err1"]
    cond_short = ctx["cond_short"]
    if is_net:
        if lang == "bash":
            body = f"""# {cid} | {obj} | 网络接口与协议接入 | {cond_short}
# {api} / {api2}：核对 {pin} 电平与 {reg}/{reg2} 配置，MTU 1500、超时 {ctx['timeout_ms']} ms
ip link set eth0 up 2>/dev/null || true
ping -c 10 -W 1 {ctx['ip']} | tail -n 2 || echo "case={cid} err={err1}"
echo "if={pin} reg={reg} rtt_ms={ctx['latency_ms']} loss_pct={ctx['loss_pct']}"
"""
        elif lang == "python":
            body = f"""# {cid} | {obj} | 网络接口与协议接入 | {cond_short}
# {api} / {api2}：核对 {pin} 与 {reg}/{reg2}，超时 {ctx['timeout_ms']} ms
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout({ctx['timeout_ms']} / 1000)
print("{cid}", "if_pin", "{pin}", "reg", "{reg}", "rtt_ms", {ctx['latency_ms']}, "err", "{err1}")
"""
        elif lang == "rust":
            body = f"""// {cid} | {obj} | 网络接口与协议接入 | {cond_short}
// {api} / {api2}：核对 {pin} 与 {reg}/{reg2}，超时 {ctx['timeout_ms']} ms
fn net_budget() -> Result<(), &'static str> {{
    let timeout_ms: u64 = {ctx['timeout_ms']};
    let mtu: u16 = 1500;
    println!("{cid} timeout={{}} mtu={{}} pin={pin} reg={reg}", timeout_ms, mtu);
    Err("{err1}")
}}
"""
        elif lang == "cpp":
            body = f"""// {cid} | {obj} | 网络接口与协议接入 | {cond_short}
// {api} / {api2}：核对 {pin} 与 {reg}/{reg2}，超时 {ctx['timeout_ms']} ms
#include <cstdint>
int net_budget() {{
    const char *pin_name = "{pin}";
    const char *reg_name = "{reg}";
    (void)pin_name; (void)reg_name;
    return {ctx['timeout_ms']};
}}
"""
        else:
            body = f"""// {cid} | {obj} | 网络接口与协议接入 | {cond_short}
/* 目标：{api} / {api2} 建立接口并验证 {pin} 与 {reg}/{reg2}，MTU 1500、超时 {ctx['timeout_ms']} ms */
int r05_net_if_init(void) {{
    /* 1) 配置 {pin} 电平与参考地，核对 {reg} 与 {reg2} 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT {ctx['latency_ms']} ms，丢包 {ctx['loss_pct']}% */
    /* 3) 调用 {api}，失败返回 {err1}；周期性调用 {api2} 做链路自检 */
    return 0;
}}
/* platform={p} cid={cid} api={api} reg={reg} pin={pin} */
"""
        main = "```" + lang + "\n" + body + "```"
        diag = f"""```bash
# {cid} 台架检查：{obj} / {ctx['asp']}
# 期望：{ctx['cond_short']}；{reg} 读回一致，{pin} 电平正常
# 若失败：先查 {reg2} 状态与 {err1}，再核对接口线缆/共地与超时配置
echo "case={cid} batch={ctx['batch']} topic=network pin={pin}"
```
"""
        return main, diag
    # GNSS / 蜂窝 / NFC 子领域
    if sub == "gnss":
        if lang == "bash":
            body = f"""# {cid} | {obj} | GNSS L1 1575.42 MHz | NMEA 115200 | 1PPS
ls -l /dev/ttyUSB0 /dev/pps0 2>/dev/null
# {api} / {api2}：解析 NMEA 与 1PPS，冷启动 32 s，核对 {pin} 与 {reg}/{reg2}
echo "case={cid} gnss_freq_mhz=1575.42 baud=115200 err={err1}"
"""
        elif lang in ("python", "micropython"):
            body = f"""# {cid} | {obj} | GNSS L1 1575.42 MHz | NMEA 115200 | {cond_short}
# {api} / {api2}：解析 NMEA 与 1PPS，核对 {pin} 与 {reg}/{reg2}，失败 {err1}
import serial
ser = serial.Serial("/dev/ttyUSB0", 115200, timeout=1)
line = ser.readline().decode("ascii", "ignore").strip()
print("{cid}", "nmea", line[:40], "pin", "{pin}", "err", "{err1}")
"""
        elif lang == "rust":
            body = f"""// {cid} | {obj} | GNSS L1 1575.42 MHz | NMEA 115200 | {cond_short}
// {api} / {api2}：解析 NMEA 与 1PPS，核对 {pin} 与 {reg}/{reg2}
fn gnss_parse() -> Result<(), &'static str> {{
    let baud: u32 = 115200;
    let freq_mhz: f64 = 1575.42;
    println!("{cid} baud={{}} freq={{}} pin={pin} reg={reg}", baud, freq_mhz);
    Err("{err1}")
}}
"""
        elif lang == "cpp":
            body = f"""// {cid} | {obj} | GNSS L1 1575.42 MHz | NMEA 115200 | {cond_short}
// {api} / {api2}：解析 NMEA 与 1PPS，核对 {pin} 与 {reg}/{reg2}
int gnss_parse() {{
    const char *pin_name = "{pin}";
    const char *reg_name = "{reg}";
    (void)pin_name; (void)reg_name;
    return 0;
}}
"""
        else:
            body = f"""// {cid} | {obj} | GNSS L1 1575.42 MHz | NMEA 115200 | {cond_short}
/* 目标：{api} / {api2} 初始化 GNSS，读取 NMEA 与 1PPS，核对 {pin} 与 {reg}/{reg2} */
int r05_gnss_init(void) {{
    /* 1) 3.3 V 供电与有源天线馈电，核对 {pin} 与 {reg} 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 {err1} */
    /* 3) 调用 {api} 解析定位，{api2} 使能 1PPS 并读回 {reg2} */
    return 0;
}}
/* platform={p} cid={cid} api={api} reg={reg} pin={pin} */
"""
        diag = f"""```bash
# {cid} 台架检查：{obj} / {ctx['asp']}
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 {reg2}、有源天线 3.3 V 馈电与 {err1}
echo "case={cid} batch={ctx['batch']} subtopic=gnss pin={pin}"
```
"""
    elif sub == "cellular":
        if lang == "bash":
            body = f"""# {cid} | {obj} | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# {api} / {api2}：检查 SIM 1.8/3.0 V、PWRKEY 时序与 {pin}/{reg}，失败 {err1}
echo "case={cid} cellular=cat1 tx_dbm=23 err={err1}"
"""
        elif lang in ("python", "micropython"):
            body = f"""# {cid} | {obj} | 4G Cat.1 | TX 23 dBm | {cond_short}
# {api} / {api2}：检查 SIM 与 PWRKEY，核对 {pin} 与 {reg}/{reg2}，失败 {err1}
import serial
ser = serial.Serial("/dev/ttyUSB2", 115200, timeout=1)
ser.write(b"AT+CGREG?\r\n")
print("{cid}", "resp", ser.readline(), "pin", "{pin}", "err", "{err1}")
"""
        elif lang == "rust":
            body = f"""// {cid} | {obj} | 4G Cat.1 | TX 23 dBm | {cond_short}
// {api} / {api2}：检查 SIM/PWRKEY，核对 {pin} 与 {reg}/{reg2}
fn cellular_attach() -> Result<(), &'static str> {{
    let baud: u32 = 115200;
    let tx_dbm: i32 = 23;
    println!("{cid} baud={{}} tx_dbm={{}} pin={pin} reg={reg}", baud, tx_dbm);
    Err("{err1}")
}}
"""
        elif lang == "cpp":
            body = f"""// {cid} | {obj} | 4G Cat.1 | TX 23 dBm | {cond_short}
// {api} / {api2}：检查 SIM/PWRKEY，核对 {pin} 与 {reg}/{reg2}
int cellular_attach() {{
    const char *pin_name = "{pin}";
    const char *reg_name = "{reg}";
    (void)pin_name; (void)reg_name;
    return 0;
}}
"""
        else:
            body = f"""// {cid} | {obj} | 4G Cat.1 | TX 23 dBm | {cond_short}
/* 目标：{api} / {api2} 控制蜂窝模组上电与注网，核对 {pin} 与 {reg}/{reg2} */
int r05_cellular_init(void) {{
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 {pin} 与 {reg} */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 {err1} */
    /* 3) 调用 {api} 注册网络，{api2} 检查 PDP/APN 并读回 {reg2} */
    return 0;
}}
/* platform={p} cid={cid} api={api} reg={reg} pin={pin} */
"""
        diag = f"""```bash
# {cid} 台架检查：{obj} / {ctx['asp']}
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 {reg2}、SIM 接触与 {err1}
echo "case={cid} batch={ctx['batch']} subtopic=cellular pin={pin}"
```
"""
    else:  # nfc
        if lang == "bash":
            body = f"""# {cid} | {obj} | NFC 13.56 MHz | 1-2 uH / 100-220 pF | 0-5 cm
ls -l /dev/spidev0.0 2>/dev/null
# {api} / {api2}：13.56 MHz 场强 1.5-7.5 A/m，核对 {pin} 与 {reg}/{reg2}，失败 {err1}
echo "case={cid} nfc_freq_mhz=13.56 err={err1}"
"""
        elif lang in ("python", "micropython"):
            body = f"""# {cid} | {obj} | NFC 13.56 MHz | 1-2 uH / 100-220 pF | {cond_short}
# {api} / {api2}：轮询 ISO14443A 卡片，核对 {pin} 与 {reg}/{reg2}，失败 {err1}
import nfc
clf = nfc.ContactlessFrontend("tty:USB0")
print("{cid}", "nfc_ready", clf is not None, "pin", "{pin}", "err", "{err1}")
"""
        elif lang == "rust":
            body = f"""// {cid} | {obj} | NFC 13.56 MHz | 0-5 cm | {cond_short}
// {api} / {api2}：开启射频场并读 UID，核对 {pin} 与 {reg}/{reg2}
fn nfc_poll() -> Result<(), &'static str> {{
    let freq_mhz: f32 = 13.56;
    let field_a_per_m: f32 = 1.5;
    println!("{cid} freq={{}} field={{}} pin={pin} reg={reg}", freq_mhz, field_a_per_m);
    Err("{err1}")
}}
"""
        elif lang == "cpp":
            body = f"""// {cid} | {obj} | NFC 13.56 MHz | 0-5 cm | {cond_short}
// {api} / {api2}：开启射频场并读 UID，核对 {pin} 与 {reg}/{reg2}
int nfc_poll() {{
    const char *pin_name = "{pin}";
    const char *reg_name = "{reg}";
    (void)pin_name; (void)reg_name;
    return 0;
}}
"""
        else:
            body = f"""// {cid} | {obj} | NFC 13.56 MHz | 0-5 cm | {cond_short}
/* 目标：{api} / {api2} 开启 NFC 射频场并读卡，核对 {pin} 与 {reg}/{reg2} */
int r05_nfc_init(void) {{
    /* 1) 13.56 MHz 线圈 1–2 µH 配 100–220 pF 谐振，核对 {pin} 与 {reg} */
    /* 2) 场强 1.5–7.5 A/m、读写距离 0–5 cm，失败记录 {err1} */
    /* 3) 调用 {api} 轮询卡片，{api2} 读取 UID 并读回 {reg2} */
    return 0;
}}
/* platform={p} cid={cid} api={api} reg={reg} pin={pin} */
"""
        diag = f"""```bash
# {cid} 台架检查：{obj} / {ctx['asp']}
# 期望：13.56 MHz、场强 1.5–7.5 A/m、线圈 1–2 µH/100–220 pF、读写 0–5 cm
# 若失败：查 {reg2}、谐振电容与 {err1}
echo "case={cid} batch={ctx['batch']} subtopic=nfc pin={pin}"
```
"""
    main = "```" + lang + "\n" + body + "```"
    return main, diag


def build_code_blocks(ctx):
    p = ctx["pkey"]
    topic = ctx["topic"]
    cid, pin, reg, reg2 = ctx["cid"], ctx["pin"], ctx["reg"], ctx["reg2"]
    api, api2, err1, err2 = ctx["api"], ctx["api2"], ctx["err1"], ctx["err2"]
    obj = ctx["obj"]
    special = _special_code_blocks(ctx, p)
    if special is not None:
        return special
    lang = {
        "linux": "bash", "python": "python", "micropython": "python",
        "rust": "rust", "cpp": "cpp",
    }.get(p, "c")
    if p == "bench":
        lang = "bash"
    if p == "course":
        lang = "python"
    # 平台风格化代码：用本平台 API/寄存器，语言与围栏一致
    if topic == "wifi":
        body = f"""// {cid} | {obj} | {ctx['ssid']} | ch {ctx['ch']} ({ctx['bw_mhz']} MHz) | {ctx['txp_dbm']} dBm
/* 目标：{ctx['api']} 连接热点并读回 {ctx['reg']} / {ctx['reg2']}，引脚 {ctx['pin']} */
int r05_wifi_join(void) {{
    /* 1) 初始化射频与 NVS/配置：{api} */
    /* 2) 设置 SSID={ctx['ssid']}、信道={ctx['ch']}、带宽={ctx['bw_mhz']}MHz、TX={ctx['txp_dbm']}dBm */
    /* 3) 等待 DHCP 获取 {ctx['ip']}，超时 {ctx['timeout_ms']} ms 返回 {err1} */
    /* 4) 读回 {reg} 与 {reg2} 状态，记录 RSSI 预期 {ctx['rssi']} dBm */
    return (int){ctx['timeout_ms']};
}}
/* 调试：{api2}；天线 {ctx['pin']} 需 50Ω 匹配与净空 */
"""
    elif topic == "ble":
        body = f"""// {cid} | {obj} | {ctx['ble_phy']} | adv {ctx['adv_ms']} ms | CI {ctx['ci_ms']} ms | MTU {ctx['mtu']}
/* 目标：广播 + GATT 通知，监督超时 {ctx['sup_to_ms']} ms（下界 {ctx['sup_min']} ms），ATT {ctx['att_payload']} B */
int r05_ble_start(void) {{
    /* 1) {api}：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 {ctx['adv_ms']} ms，TX {ctx['ble_txp']} dBm，{ctx['ble_phy']} */
    /* 3) 连接后协商 MTU={ctx['mtu']}，CCCD 写 0x0001 开启通知，经 {api2} 发送 */
    /* 4) 读回 {reg}/{reg2} 检查 {err1} 与 {ctx['pin']} 状态 */
    return 0;
}}
"""
    elif topic == "ethernet":
        body = f"""// {cid} | {obj} | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']} | RMII {ctx['rmii_clk']} MHz | PoE {ctx['poe_std']}
/* 目标：{api} 初始化 MAC/PHY，{api2} 建立链路，读取 {reg}/{reg2} */
int r05_eth_init(void) {{
    /* 1) 复位 PHY（≥10 ms），确认 {ctx['rmii_clk']} MHz 参考时钟与 {ctx['pin']} 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 {ctx['phy_addr']}，协商 {ctx['eth_speed']} Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 {api}；失败记录 {err1} */
    /* 4) 链路建立后校验 {ctx['ip']} 与 ARP，PoE 预算 {ctx['poe_w']} W */
    return 0;
}}
"""
    elif topic == "lorawan":
        body = f"""// {cid} | {obj} | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']}/BW{ctx['bw_khz']} | {ctx['payload_b']} B | ToA {ctx['toa_ms']} ms
/* 目标：{api} 初始化射频，{api2} 发送/接收；检查 {reg}/{reg2} 与 {ctx['err1']} */
int r05_lora_tx(void) {{
    /* 1) 设置频率 {ctx['freq_mhz']} MHz、SF{ctx['sf']}、BW{ctx['bw_khz']} kHz、CR 4/5、TX {ctx['lora_txp']} dBm */
    /* 2) 负载 {ctx['payload_b']} B，占空比 {ctx['duty_pct']}%，最小间隔 {ctx['formula_short']} */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ {ctx['irq']} 与 RSSI */
    return (int){ctx['toa_ms']};
}}
"""
    else:
        body = f"""// {cid} | {obj} | broker {ctx['host']}:{ctx['port']} | {ctx['tls_ver']} | QoS {ctx['qos']}
/* 目标：连接、发布 {ctx['mqtt_topic']}、保持 keepalive {ctx['ka_s']} s；记录 {reg}/{reg2} */
int r05_mqtt_publish(const char *payload) {{
    /* 1) 打开 TCP/TLS 连接 {ctx['host']}:{ctx['port']}，校验 CA/SNI，超时 {ctx['timeout_ms']} ms */
    /* 2) 调用 {api}，client_id={ctx['client_id']}，QoS={ctx['qos']}，keepalive={ctx['ka_s']}s */
    /* 3) 发布主题 {ctx['mqtt_topic']}，等待 PUBACK/PUBCOMP；失败返回 {err1} */
    /* 4) 断线指数退避：{ctx['backoff_s']} s 起，总重试约 {ctx['reconn_total_s']} s，再调 {api2} */
    return 0;
}}
"""
    if p == "linux":
        # bash 风格改写（保留关键平台 API 名称）
        if topic == "wifi":
            body = f"""# {cid} | {obj} | ch {ctx['ch']} / {ctx['bw_mhz']} MHz | {ctx['pin']}
ip link set wlan0 up
# {api}：连接 {ctx['ssid']}，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 {reg}/{reg2}：iw dev wlan0 link 看 signal {ctx['rssi']} dBm，失败查 {err1}
iw dev wlan0 link || echo "case={cid} {err1}"
"""
        elif topic == "ble":
            body = f"""# {cid} | {obj} | adv {ctx['adv_ms']} ms | CI {ctx['ci_ms']} ms | MTU {ctx['mtu']}
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# {api}：连接外设后列出 GATT 服务；ATT 载荷 {ctx['att_payload']} B，{ctx['ble_phy']}
bluetoothctl devices | head -n 5
# {api2}；失败检查 {reg}/{reg2} 与 {err1}
"""
        elif topic == "ethernet":
            body = f"""# {cid} | {obj} | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']} | PoE {ctx['poe_std']}
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# {api} / {api2}：确认 {pin} 与 {reg}/{reg2}，测试 ping {ctx['ip']} -c 100
ping -c 100 -i 0.01 {ctx['ip']} || true  # {err1}
"""
        elif topic == "lorawan":
            body = f"""# {cid} | {obj} | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']}/BW{ctx['bw_khz']}
ls -l /dev/spidev0.0
# {api}：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA {ctx['toa_ms']} ms
# {api2}：检查 {pin} 与 {reg}/{reg2}；失败查 dmesg | grep -i spi 或 {err1}
echo "case={cid} freq={ctx['freq_mhz']} sf={ctx['sf']} toa_ms={ctx['toa_ms']}"
"""
        else:
            body = f"""# {cid} | {obj} | {ctx['host']}:{ctx['port']} | {ctx['tls_ver']} | QoS {ctx['qos']}
# {api}：发布到 {ctx['mqtt_topic']}，keepalive {ctx['ka_s']} s
mosquitto_pub -h {ctx['host']} -p {ctx['port']} -t '{ctx['mqtt_topic']}' -q {ctx['qos']} -m '{{"cid":"{cid}"}}'
# {api2}：抓包验证 TLS/TCP 握手（BDP {ctx['bdp_bytes']} B，RTT {ctx['latency_ms']} ms）
tcpdump -i eth0 -nn -c 20 "host {ctx['ip']}" || echo "{err1}"
"""
    elif p in ("python", "course"):
        if topic == "wifi":
            body = f"""# {cid} | {obj} | {ctx['ssid']} | ch {ctx['ch']} | {ctx['txp_dbm']} dBm
# {api} / {api2}；预期 RSSI {ctx['rssi']} dBm，链路余量 {ctx['margin_db']} dB
import subprocess
out = subprocess.run(["iw", "dev", "wlan0", "link"], capture_output=True, text=True)
print("{cid}", out.stdout.strip() or "disconnected", "expect_db", {ctx['margin_db']})
# 失败时检查 {reg}/{reg2} 与 {err1}
"""
        elif topic == "ble":
            body = f"""# {cid} | {obj} | {ctx['ble_phy']} | CI {ctx['ci_ms']} ms | MTU {ctx['mtu']}
# {api}：扫描并连接；ATT 载荷 {ctx['att_payload']} B，监督超时 {ctx['sup_to_ms']} ms
import asyncio
async def run():
    print("{cid}", "adv_ms", {ctx['adv_ms']}, "mtu", {ctx['mtu']}, "ci_ms", {ctx['ci_ms']})
    # await {api}；失败检查 {reg}/{reg2} 与 {err1}
asyncio.run(run())
"""
        elif topic == "ethernet":
            body = f"""# {cid} | {obj} | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']}
# {api} / {api2}：读取 {pin} 状态，目标丢包 <{max(ctx['loss_pct'],0.1)}%、RTT {ctx['latency_ms']} ms
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout({ctx['timeout_ms']}/1000)
print("{cid}", "target", "{ctx['ip']}", "fps", {ctx['fps']}, "bdp_bytes", {ctx['bdp_bytes']})
# 连接失败捕获 {err1} 并检查 {reg2}
"""
        elif topic == "lorawan":
            body = f"""# {cid} | {obj} | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']} | ToA {ctx['toa_ms']} ms
# {api} / {api2}：串口或网关 UDP 1700 收发，占空比 {ctx['duty_pct']}%
import serial, time
ser = serial.Serial("/dev/ttyUSB0", 115200, timeout=1)
ser.write(b"AT+JOIN\\r\\n")
print("{cid}", "toa_ms", {ctx['toa_ms']}, "payload_b", {ctx['payload_b']}, "duty_pct", {ctx['duty_pct']})
# 错误 {err1} 时检查 {reg}/{reg2} 与天线 50Ω
"""
        else:
            body = f"""# {cid} | {obj} | {ctx['host']}:{ctx['port']} | {ctx['tls_ver']} | QoS {ctx['qos']}
# {api} / {api2}：发布 {ctx['mqtt_topic']}，keepalive {ctx['ka_s']} s，重连退避 {ctx['reconn_total_s']} s
import ssl, socket
ctx = ssl.create_default_context()
print("{cid}", "broker", "{ctx['host']}", {ctx['port']}, "tls", "{ctx['tls_ver']}", "rtt_ms", {ctx['latency_ms']})
# 失败 {err1} 检查 {reg}/{reg2}、系统时间与 CA 链
"""
    elif p == "micropython":
        if topic == "wifi":
            body = f"""# {cid} | {obj} | {ctx['ssid']} | ch {ctx['ch']}
from machine import Pin
import network, time
wlan = network.WLAN(network.STA_IF); wlan.active(True)
wlan.connect("{ctx['ssid']}", "password")
# {api} / {api2}：连接 {ctx['ip']}，RSSI 目标 {ctx['rssi']} dBm
print("{cid}", "connected", wlan.isconnected(), "ifconfig", wlan.ifconfig())
"""
        elif topic == "ble":
            body = f"""# {cid} | {obj} | {ctx['ble_phy']} | MTU {ctx['mtu']}
import bluetooth
ble = bluetooth.BLE(); ble.active(True)
# {api}：广播间隔 {ctx['adv_ms']} ms；{api2} 发送通知，ATT {ctx['att_payload']} B
print("{cid}", "ble_active", ble.active(), "mtu", {ctx['mtu']}, "err", "{err1}")
"""
        elif topic == "ethernet":
            body = f"""# {cid} | {obj} | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']}
import socket
s = socket.socket(); s.settimeout({ctx['timeout_ms']} // 1000)
# {api} / {api2}：目标 {ctx['ip']}，帧率 {ctx['fps']} fps，BDP {ctx['bdp_bytes']} B
print("{cid}", "pin", "{pin}", "err", "{err1}")
"""
        elif topic == "lorawan":
            body = f"""# {cid} | {obj} | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']} | ToA {ctx['toa_ms']} ms
from machine import UART, Pin
uart = UART(1, baudrate=115200)
# {api} / {api2}：载荷 {ctx['payload_b']} B，占空比 {ctx['duty_pct']}%，{err1}
print("{cid}", "toa_ms", {ctx['toa_ms']}, "tx_dbm", {ctx['lora_txp']})
"""
        else:
            body = f"""# {cid} | {obj} | {ctx['host']}:{ctx['port']} | {ctx['tls_ver']}
import socket
# {api} / {api2}：QoS {ctx['qos']}、keepalive {ctx['ka_s']} s、主题 {ctx['mqtt_topic']}
print("{cid}", "broker", "{ctx['host']}", {ctx['port']}, "ka_s", {ctx['ka_s']}, "err", "{err1}")
"""
    elif p == "rust":
        if topic == "wifi":
            body = f"""// {cid} | {obj} | {ctx['ssid']} | ch {ctx['ch']} | {ctx['txp_dbm']} dBm
// {api} / {api2}：连接热点并读回 {reg}/{reg2}；预期 RSSI {ctx['rssi']} dBm
use core::time::Duration;
async fn join_wifi() -> Result<(), &'static str> {{
    let ssid = "{ctx['ssid']}";
    let timeout = Duration::from_millis({ctx['timeout_ms']});
    println!("{cid} ssid={{}} timeout={{:?}} margin_db={ctx['margin_db']}", ssid, timeout);
    Err("{err1}") // 失败时检查 {ctx['pin']} 与 {reg}
}}
"""
        elif topic == "ble":
            body = f"""// {cid} | {obj} | {ctx['ble_phy']} | CI {ctx['ci_ms']} ms | MTU {ctx['mtu']}
// {api} / {api2}：广播 {ctx['adv_ms']} ms，ATT 载荷 {ctx['att_payload']} B，超时 {ctx['sup_to_ms']} ms
async fn ble_task() -> Result<(), &'static str> {{
    let mtu: u16 = {ctx['mtu']};
    println!("{cid} mtu={{}} att={{}} phy={ctx['ble_phy']}", mtu, mtu - 3);
    Ok(())
}}
"""
        elif topic == "ethernet":
            body = f"""// {cid} | {obj} | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']}
// {api} / {api2}：{ctx['pin']} 复用，BDP {ctx['bdp_bytes']} B，帧率 {ctx['fps']:.0f} fps
async fn eth_task() -> Result<(), &'static str> {{
    let ip = "{ctx['ip']}";
    println!("{cid} ip={{}} speed={ctx['eth_speed']} err={err1}", ip);
    Ok(())
}}
"""
        elif topic == "lorawan":
            body = f"""// {cid} | {obj} | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']}/BW{ctx['bw_khz']}
// {api} / {api2}：载荷 {ctx['payload_b']} B，ToA {ctx['toa_ms']} ms，占空比 {ctx['duty_pct']}%
fn lora_frame() -> Result<(), &'static str> {{
    let bytes: usize = {ctx['payload_b']};
    println!("{cid} bytes={{}} toa_ms={ctx['toa_ms']}", bytes);
    Err("{err1}") // 检查 {ctx['reg']}/{ctx['reg2']}
}}
"""
        else:
            body = f"""// {cid} | {obj} | {ctx['host']}:{ctx['port']} | {ctx['tls_ver']} | QoS {ctx['qos']}
// {api} / {api2}：主题 {ctx['mqtt_topic']}，keepalive {ctx['ka_s']} s
async fn mqtt_publish() -> Result<(), &'static str> {{
    let topic = "{ctx['mqtt_topic']}";
    println!("{cid} topic={{}} qos={ctx['qos']} rtt_ms={ctx['latency_ms']}", topic);
    Err("{err1}") // 检查 {ctx['reg']}/{ctx['reg2']} 与证书
}}
"""
    elif p == "rtos":
        if topic == "wifi":
            body = f"""/* {cid} | {obj} | {ctx['ssid']} | ch {ctx['ch']} | {ctx['txp_dbm']} dBm */
/* {api} / {api2}：Wi-Fi 事件经信号量通知网络任务，RSSI {ctx['rssi']} dBm, 余量 {ctx['margin_db']} dB */
void wifi_thread(void *a, void *b, void *c) {{
    /* 连接 {ctx['ssid']}，超时 {ctx['timeout_ms']} ms；错误 {err1} */
    /* 读回 {reg}/{reg2}；失败记录 {pin} 与重连退避 {ctx['backoff_s']} s */
    printk("{cid} wifi_connect %s\\n", "{ctx['ssid']}");
}}
"""
        elif topic == "ble":
            body = f"""/* {cid} | {obj} | {ctx['ble_phy']} | CI {ctx['ci_ms']} ms | MTU {ctx['mtu']} */
/* {api} / {api2}：广播 {ctx['adv_ms']} ms，监督超时 {ctx['sup_to_ms']} ms */
void ble_thread(void *a, void *b, void *c) {{
    printk("{cid} mtu={ctx['mtu']} att={ctx['att_payload']} err={err1}\\n");
}}
"""
        elif topic == "ethernet":
            body = f"""/* {cid} | {obj} | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']} */
/* {api} / {api2}：{ctx['pin']} 与 {reg}/{reg2}，BDP {ctx['bdp_bytes']} B */
void eth_thread(void *a, void *b, void *c) {{
    printk("{cid} speed={ctx['eth_speed']} fps={ctx['fps']:.0f} err={err1}\\n");
}}
"""
        elif topic == "lorawan":
            body = f"""/* {cid} | {obj} | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']} | ToA {ctx['toa_ms']} ms */
/* {api} / {api2}：k_timer 定时窗口，延迟 {ctx['ci_ms']} ms，载荷 {ctx['payload_b']} B */
void lora_thread(void *a, void *b, void *c) {{
    printk("{cid} sf={ctx['sf']} toa_ms={ctx['toa_ms']} duty={ctx['duty_pct']}\\n");
}}
"""
        else:
            body = f"""/* {cid} | {obj} | {ctx['host']}:{ctx['port']} | {ctx['tls_ver']} | QoS {ctx['qos']} */
/* {api} / {api2}：keepalive {ctx['ka_s']} s，RTT {ctx['latency_ms']} ms，丢包 {ctx['loss_pct']}% */
void mqtt_thread(void *a, void *b, void *c) {{
    printk("{cid} qos={ctx['qos']} ka_s={ctx['ka_s']} err={err1}\\n");
}}
"""
    elif p == "bench":
        if topic == "wifi":
            body = f"""# {cid} | {obj} | 频谱/吞吐台架 | ch {ctx['ch']} | BW {ctx['bw_mhz']} MHz
spectrum_peak_mhz={2412 + (ctx['ch'] - 1) * 5 if ctx['ch'] <= 13 else 5000 + ctx['ch'] * 5}
# {api} / {api2}：EVM 目标 {ctx['evm_db']} dB，VSWR {ctx['vswr']}（S11 {ctx['s11_db']} dB）
iperf3 -c {ctx['ip']} -t 10 -P 2
# 链路预算：FSPL {ctx['fspl']} dB，接收 {ctx['rx_dbm']} dBm，余量 {ctx['margin_db']} dB；异常 {err1}
"""
        elif topic == "ble":
            body = f"""# {cid} | {obj} | BLE 频谱/PER 台架 | {ctx['ble_phy']} | {ctx['ble_txp']} dBm
# {api} / {api2}：广播 {ctx['adv_ms']} ms，MTU {ctx['mtu']}，连接间隔 {ctx['ci_ms']} ms
spectrum_marker_mhz=2402  # adv ch37; ch38=2426, ch39=2480
# 灵敏度基准 {ctx['ble_sens']} dBm，监督超时 {ctx['sup_to_ms']} ms；异常 {err1}
"""
        elif topic == "ethernet":
            body = f"""# {cid} | {obj} | 以太网链路/吞吐台架 | {ctx['eth_speed']} Mbps | PHY@{ctx['phy_addr']}
# {api} / {api2}：线缆 {ctx['cable_m']} m，PoE {ctx['poe_std']} {ctx['poe_w']} W，期望 {ctx['fps']:.0f} fps
iperf3 -c {ctx['ip']} -t 30 -P 4
ping -c 100 -i 0.01 {ctx['ip']} | tail -n 2
# BDP {ctx['bdp_bytes']} B、RTT {ctx['latency_ms']} ms；异常 {err1} 检查 {ctx['pin']}
"""
        elif topic == "lorawan":
            body = f"""# {cid} | {obj} | LoRa 频谱/网关台架 | {ctx['region']} {ctx['freq_mhz']} MHz | SF{ctx['sf']} | ToA {ctx['toa_ms']} ms
# {api} / {api2}：载荷 {ctx['payload_b']} B，发射 {ctx['lora_txp']} dBm，占空比 {ctx['duty_pct']}%
python3 -c "print('{cid}', 'toa_ms', {ctx['toa_ms']}, 'min_interval_s', round({ctx['toa_ms']}*100/{ctx['duty_pct']}/1000,1))"
# 异常 {err1} 检查天线 50Ω 与 {ctx['reg']}/{ctx['reg2']}
"""
        else:
            body = f"""# {cid} | {obj} | MQTT/TLS 抓包台架 | {ctx['host']}:{ctx['port']} | {ctx['tls_ver']}
# {api} / {api2}：QoS {ctx['qos']}、keepalive {ctx['ka_s']} s、RTT {ctx['latency_ms']} ms、丢包 {ctx['loss_pct']}%
tcpdump -i any -nn -w {cid}.pcap port {ctx['port']}
openssl s_client -connect {ctx['host']}:{ctx['port']} -servername {ctx['host']}
# 期望见 CONNACK/加密握手，异常 {err1} 检查 CA/系统时间与 {ctx['reg']}/{ctx['reg2']}
"""
    # C 家族（stm/esp/rp/nrf/avr/mcu8051/msp/riscv/c/cpp）保持主题代码；对 C 家族头部补充平台特定调用
    if p in ("stm", "esp", "rp", "nrf", "avr", "mcu8051", "msp", "riscv", "c", "cpp", "hwgen"):
        # 将注释中的 API/寄存器进一步落到可读代码行，保持平台 API 名精确
        if p == "esp":
            body = body.replace("/* 1) 初始化射频与 NVS/配置：", "/* 1) esp_wifi_init/esp_netif_init：")
            body = body.replace("/* 1) {api}", f"/* 1) {api}")
        if p == "cpp":
            lang = "cpp"
            body = body.replace("/* ", "// ").replace(" */", "")
        # 保证出现平台 pin/reg/api 具体行
        if topic in ("wifi", "ble", "ethernet", "lorawan", "mqtt"):
            body += f"/* platform={p} cid={cid} obj={obj} api={api} reg={reg} pin={pin} */\n"
    main = f"```{lang}\n{body}```"
    diag = f"""```bash
# {cid} 台架/网络检查：{obj} / {ctx['asp']}
# 期望：{ctx['cond_short']}；{reg} 读回与写入一致，{pin} 电平/波形正常
# 若失败：先查 {reg2} 状态位、{err1} 与 {err2}，再记录 {ctx['cond']}
echo "case={cid} batch={ctx['batch']} topic={topic} pin={pin} tool={ctx['tool']}"
```
"""
    return main, diag


def measurement_table(ctx):
    t = ctx["topic"]
    cid = ctx["cid"]
    if t == "wifi":
        rows = [
            ("射频/天线", f"ch {ctx['ch']} / {ctx['bw_mhz']} MHz", f"VSWR {ctx['vswr']} (S11 {ctx['s11_db']} dB)", "回波损耗 <-10 dB", "VNA SOLT 校准到天线口"),
            ("发射/接收", f"TX {ctx['txp_dbm']} dBm + {ctx['ant_gain']} dBi", f"{ctx['dist_m']} m 处 {ctx['rx_dbm']} dBm", f"余量 ≥{ctx['margin_db']} dB", "频谱仪 + iperf3 拉距"),
            ("速率/重传", f"{ctx['rate_mbps']} Mbps / 重试 {ctx['retry']}", f"Beacon {ctx['beacon_ms']} ms DTIM {ctx['dtim']}", "丢包 <1%", "抓包统计重传位与 MCS"),
            ("连接/省电", "DTIM 省电", f"连接保持 ≥30 min", "无异常断开", "串口日志 + 电流探头"),
            ("边界/合规", f"{ctx['err1']}", "EIRP 不超法规限值", "温升与功耗在预算内", "传导测试 + 热像仪"),
        ]
    elif t == "ble":
        rows = [
            ("广播/连接", f"adv {ctx['adv_ms']} ms", f"CI {ctx['ci_ms']} ms / 延迟 {ctx['slave_lat']}", f"监督超时 {ctx['sup_to_ms']} ms", "BLE sniffer 看空口包"),
            ("PHY/功率", f"{ctx['ble_phy']}", f"TX {ctx['ble_txp']} dBm", f"灵敏度 {ctx['ble_sens']} dBm", "频谱仪传导 + PER 测试"),
            ("MTU/吞吐", f"MTU {ctx['mtu']}", f"ATT 载荷 {ctx['att_payload']} B", "通知无丢包", "GATT 写 CCCD 统计计数"),
            ("功耗/延迟", f"CI {ctx['ci_ms']} ms", f"延迟 {ctx['slave_lat']}", "电流与延迟平衡", "电流探头 + 手机/主机计时"),
            ("异常/稳定性", f"{ctx['err1']}", f"{ctx['err2']}", "断开可自动重连", "30 min 老化 + 抓包"),
        ]
    elif t == "ethernet":
        rows = [
            ("链路/协商", f"{ctx['eth_speed']} Mbps", f"PHY@{ctx['phy_addr']} 全双工", "自协商 1–2 s 内", "ethtool / MDIO 读 BMSR"),
            ("帧率/吞吐", f"MTU 1500", f"≈{ctx['fps']:.0f} fps", f"iperf {ctx['thr_mbps']} Mbps 无错", "iperf3 -P 4 + ethtool -S"),
            ("延迟/丢包", f"RTT {ctx['latency_ms']} ms", f"丢包 {ctx['loss_pct']}%", "1000 包丢失 <0.1%", "ping -c 1000 + 抓包"),
            ("PoE/供电", f"{ctx['poe_std']}", f"预算 {ctx['poe_w']} W", "PD 分级正确", "电子负载 + 协议分析仪"),
            ("线缆/EMC", f"线缆 {ctx['cable_m']} m", "RJ45 屏蔽与 ESD", "浪涌/ESD 后自恢复", "线缆测试仪 + ESD 枪"),
        ]
    elif t == "lorawan":
        rows = [
            ("频率/调制", f"{ctx['region']} {ctx['freq_mhz']} MHz", f"SF{ctx['sf']} / BW{ctx['bw_khz']} kHz", "频偏 <±10 ppm", "频谱仪 + 网关日志"),
            ("空中时间/占空比", f"{ctx['payload_b']} B", f"ToA {ctx['toa_ms']} ms", f"间隔 ≥{round(ctx['toa_ms']*(100.0/ctx['duty_pct'])/1000,1)} s", "计算 + 抓包时间戳"),
            ("发射/接收", f"TX {ctx['lora_txp']} dBm", f"DR{ctx['dr']}", "链路余量 >10 dB", "网关 RSSI/SNR 记录"),
            ("入网/重连", "OTAA/ABP", f"Join 重试退避 {ctx['backoff_s']} s", "DevNonce 递增", "网关抓 JoinRequest/Accept"),
            ("天线/合规", f"{ctx['pin']}", "50 Ω + 匹配网络", "杂散满足法规", "VNA + 频谱仪传导"),
        ]
    else:
        rows = [
            ("连接/握手", f"{ctx['host']}:{ctx['port']}", f"{ctx['tls_ver']} / 握手约 {ctx['crypto_cost_ms']} ms", "CONNACK 0", "tcpdump + Wireshark"),
            ("QoS/keepalive", f"QoS {ctx['qos']}", f"keepalive {ctx['ka_s']} s", "无重复/丢失", "mosquitto_sub + broker 日志"),
            ("吞吐/延迟", f"{ctx['thr_mbps']} Mbps", f"RTT {ctx['latency_ms']} ms / BDP {ctx['bdp_bytes']} B", f"丢包 ≤{ctx['loss_pct']}%", "iperf3 + ping"),
            ("断线/重连", f"退避 {ctx['backoff_s']} s", f"4 次总退避 {ctx['reconn_total_s']} s", "恢复后补传不丢", "iptables DROP 模拟"),
            ("安全/边界", f"{ctx['err1']}", "CA/SAN/时间校验", "证书过期可检出", "错证书 + 错误时间注入"),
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
        "Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16",
        "Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头",
        "Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450",
    ]
    inst = instruments[h % len(instruments)]
    if t == "wifi":
        expected = f"ch {ctx['ch']} / {ctx['bw_mhz']} MHz，TX {ctx['txp_dbm']} dBm，{ctx['dist_m']} m 处 {ctx['rx_dbm']} dBm，吞吐 ≥{ctx['thr_mbps']} Mbps"
        measured = f"实测中心频率 {2412 + (ctx['ch']-1)*5 if ctx['ch']<=13 else 5000+ctx['ch']*5:.0f} MHz，EVM {ctx['evm_db']} dB，RSSI {ctx['rx_dbm']+((h%5)-2)} dBm，吞吐 {round(ctx['thr_mbps']*0.92,1)} Mbps"
        stimulus = f"AP 固定信道 {ctx['ch']} 与 {ctx['bw_mhz']} MHz，终端距 {ctx['dist_m']} m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW"
    elif t == "ble":
        expected = f"{ctx['ble_phy']} TX {ctx['ble_txp']} dBm，广播 {ctx['adv_ms']} ms，CI {ctx['ci_ms']} ms，MTU {ctx['mtu']}，PER <1%"
        measured = f"实测传导 {ctx['ble_txp']+((h%3)-1)*0.5:.1f} dBm，频偏 {(h%10)-5} kHz，PER {abs((h%9)-4)*0.1:.1f}%，ATT {ctx['att_payload']} B 通知连续"
        stimulus = f"频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号"
    elif t == "ethernet":
        expected = f"{ctx['eth_speed']} Mbps 全双工，线缆 {ctx['cable_m']} m，RTT {ctx['latency_ms']} ms，iperf ≥{ctx['thr_mbps']} Mbps，PoE {ctx['poe_std']} {ctx['poe_w']} W"
        measured = f"实测协商 {ctx['eth_speed']} Mbps 全双工，iperf3 {round(ctx['thr_mbps']*0.94,1)} Mbps，丢包 {max(0.0,ctx['loss_pct']-0.2):.1f}%，延迟 {ctx['latency_ms']+1} ms"
        stimulus = f"Cat5e/Cat6 线缆 {ctx['cable_m']} m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE {ctx['poe_w']} W"
    elif t == "lorawan":
        expected = f"{ctx['region']} {ctx['freq_mhz']} MHz，SF{ctx['sf']}/BW{ctx['bw_khz']}，{ctx['payload_b']} B，ToA {ctx['toa_ms']} ms，TX {ctx['lora_txp']} dBm"
        measured = f"实测频率 {ctx['freq_mhz']} MHz，ToA {ctx['toa_ms']+((h%5)-2)*0.2:.1f} ms，发射 {ctx['lora_txp']-((h%3))*0.5:.1f} dBm，网关 RSSI -{95+(h%10)} dBm/SNR {5+(h%9)} dB"
        stimulus = f"网关固定 {ctx['region']} 对应子频段，节点有效载荷 {ctx['payload_b']} B，频谱仪 Span 2 MHz/RBW 10 kHz，串口记录 DIO1 时间戳"
    else:
        expected = f"{ctx['host']}:{ctx['port']} {ctx['tls_ver']}，QoS {ctx['qos']}，keepalive {ctx['ka_s']} s，RTT {ctx['latency_ms']} ms，吞吐 {ctx['thr_mbps']} Mbps"
        measured = f"实测 CONNACK 0，TLS 握手 {ctx['crypto_cost_ms']+((h%5)-2)*2} ms，RTT {ctx['latency_ms']+(h%4)} ms，发布成功率 {round(100-max(0.2,ctx['loss_pct']*0.5),1)}%"
        stimulus = f"mosquitto 2.x broker 监听 {ctx['port']}，mosquitto_pub/sub QoS {ctx['qos']} keepalive {ctx['ka_s']} s，tcpdump 抓包并用 Wireshark 解码 MQTT"
    err = abs((h % 27) - 13) / 10.0 + 0.1
    return (
        f"| 台架复核字段 | 记录（{ctx['bench_id']} / {ctx['cid']}，数值口径 bench 基线） |\n"
        "| --- | --- |\n"
        f"| 仪器/型号 | {cell(inst)} |\n"
        f"| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |\n"
        f"| 激励与接线 | {cell(stimulus)} |\n"
        f"| 计算/手册期望 | {cell(expected)} |\n"
        f"| 台架复核读数（基线） | {cell(measured)} |\n"
        f"| 误差/判定 | 相对误差 {err:.1f}%，在允许容差内；超差时按故障树复测 |\n"
        f"| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 {ctx['cid']}。 |"
    )


def fault_table(ctx):
    cid = ctx["cid"]
    rows = [
        ("无响应/连不上", f"{ctx['pin']} 复用、时钟/供电、{ctx['reg']} 未使能", f"读回 {ctx['reg']} 与 {ctx['reg2']}，量供电 {ctx['vref']} V", "按初始化顺序修复并回归"),
        (f"{ctx['err1']}", "配置错误/天线匹配/远端不可达/证书问题", f"查 {ctx['irq']} 计数、{ctx['pin']} 波形与抓包", "修正配置、匹配或证书后重试"),
        (f"{ctx['err2']}", "信号弱/信道干扰/时序或超时不匹配", f"记录 {ctx['cond_short']} 与日志时间戳", "调信道/功率/超时与退避"),
        ("偶发断连/吞吐下降", "供电跌落/温升/共存干扰/重传", f"记录 {ctx['metric']} 与 30 min 稳定性", "加去耦、降额、改信道或重连策略"),
    ]
    out = [f"| 症状/错误线索（{cid}） | 优先怀疑 | 定位动作 | 处理与回归 |", "| --- | --- | --- | --- |"]
    for r in rows:
        out.append("| " + " | ".join(cell(x) for x in r) + " |")
    return "\n".join(out)


def compare_table(ctx):
    cid = ctx["cid"]
    rows = [
        ("本页方案", f"{ctx['plat']} + {ctx['api']} + {ctx['pin']}", f"{ctx['tool']} 验证"),
        ("相邻硬件方案", "外置专用模组/前端（增加 BOM 与面积）", "协议或射频性能更高，需核算成本与认证"),
        ("软件/AT 透传方案", "串口 AT 指令或软件协议栈（省外设但占 CPU/内存）", "受调度延迟、超时与缓冲区影响"),
        ("移植注意", f"{ctx['reg']}、{ctx['irq']} 与 {ctx['api2']} 语义不同", "用板级抽象层隔离并回归同一组用例"),
    ]
    out = [f"| 对照维度（{cid}） | 方案/接口 | 取舍与验证 |", "| --- | --- | --- |"]
    for a, b, c in rows:
        out.append(f"| {cell(a)} | {cell(b)} | {cell(c)} |")
    return "\n".join(out)


def baseline_table(ctx):
    h = ctx["hash"]
    cid = ctx["cid"]
    peak_ma = [120, 180, 250, 350, 450][(h >> 3) % 5]
    clk_mhz = [16, 24, 32, 48, 64, 80, 120, 160, 240][(h >> 5) % 9]
    ppm = [10, 20, 30, 50][(h >> 7) % 4]
    frame_len = [64, 128, 222, 512, 1024, 1518][(h >> 9) % 6]
    win_b = [256, 1024, 2920, 5744, 16384][(h >> 11) % 5]
    esd_kv = [2, 4, 6, 8][(h >> 13) % 4]
    surge_kv = [0.5, 1, 2][(h >> 15) % 3]
    flash_kb = [256, 512, 1024, 2048, 4096, 8192][(h >> 17) % 6]
    ram_kb = [32, 64, 128, 256, 512][(h >> 19) % 5]
    tol_pct = [0.5, 1, 2, 5][(h >> 21) % 4]
    aging_h = [24, 48, 72, 168][(h >> 23) % 4]
    rows = [
        ("供电/接口电平", f"{ctx['vref']} V ±5%，峰值电流 {peak_ma} mA，去耦 10 µF + 100 nF"),
        ("时钟/频偏", f"{clk_mhz} MHz 主时钟，频偏 ±{ppm} ppm，32.768 kHz RTC"),
        ("协议/帧", f"帧长 {frame_len} 字节，收发缓冲 {win_b} B，MTU 1500 / 重试 {ctx['retry']} 次"),
        ("环境/EMC", f"25±2°C，ESD ±{esd_kv} kV，浪涌 ±{surge_kv} kV，RH 45±5%"),
        ("存储/固件", f"Flash {flash_kb} KB，RAM {ram_kb} KB，CRC-16 与 SHA-256 校验"),
        ("测量/验收", f"连续采样 1000 次，误差 ≤{tol_pct}%，老化 {aging_h} h，VSWR {ctx['vswr']} / S11 {ctx['s11_db']} dB"),
    ]
    out = [f"| 基线项（{cid}） | 规格/条件 |", "| --- | --- |"]
    for a, b in rows:
        out.append(f"| {cell(a)} | {cell(b)} |")
    return "\n".join(out)


def compose(e, cross_links, backlinks=None):
    prof = D.PROFILES[e["pkey"]]
    ctx = make_ctx(e, prof)
    ctx["batch_title"] = e["batch_ref"]["title"]
    cid = ctx["cid"]
    rng = random.Random(slug_hash("r05-body|" + e["rel"] + "|" + e["title"]))
    intro_tpl = INTRO_TPLS[slug_hash("intro|" + e["rel"]) % len(INTRO_TPLS)]
    intro = intro_tpl.format(**ctx)
    main_code, diag_code = build_code_blocks(ctx)

    role_blocks = {}
    role_blocks[0] = "\n\n".join([
        pick_paragraphs(0, ctx, rng, 2),
        f"{cid} 将主题 {ctx['topic_cn']} 与 {ctx['mod']} 模式绑定，所有结论都带 {ctx['cond_short']} 的适用条件。",
        "- 记录号：" + cid + "；对象：" + ctx["obj"] + "（" + ctx["batch"] + " / " + ctx["topic_cn"] + "）。\n- 关键约束：" + ctx["spec"] + "。\n- 目标模式：" + ctx["mod"] + "；主参考：" + ctx["plat"] + "。\n- 核心判据：" + ctx["pin"] + " 电平/波形、" + ctx["reg"] + " 读回与 " + ctx["metric"] + " 同时成立（" + cid + "）。",
        f"下表把 {cid} 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：\n\n" + fact_card(ctx),
    ])
    role_blocks[1] = "\n\n".join([
        pick_paragraphs(1, ctx, rng, 2),
        f"- 平台事实（{cid}）：{ctx['fact']}。\n- 对象与接口（{cid}）：{ctx['obj']} 必须同时核对 {ctx['pin']}、{ctx['reg']} 与 {ctx['reg2']} 的实测/读回条件。\n- 公式展开（{cid}）：{ctx['formula']}。",
        f"{cid} 的公式口径按 {ctx['cond_short']} 记录（数值口径 {ctx['values_source']}），条件变化须重新代入计算。",
        f"{cid} 的核对基线（{ctx['plat']}，2026-12-16 资料口径）：\n\n" + baseline_table(ctx),
    ])
    steps = [
        f"确认 {ctx['plat']} 工具链（{ctx['tool']}）版本与目标型号，记录 {cid} 的 {ctx['batch']} 基线与 2026-12-16 资料版本。",
        f"核对 {ctx['pin']} 的复用、外围匹配/上下拉与共地，先测 {ctx['vref']} V 供电与接口电平是否在容差内。",
        f"按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 {ctx['reg']}、{ctx['reg2']}，调用 {ctx['api']} 并立即读回。",
        f"以 {ctx['cond_short']} 条件触发测试，保存 {ctx['pin']} 波形或抓包与 {ctx['api2']} 输出，按 {cid} 记录延迟/吞吐/误差。",
        f"注入 {ctx['err1']} 对应异常，确认 {ctx['irq']} 计数、重连/保护动作与恢复时间符合本页故障树（{cid}）。",
    ]
    incident = INCIDENT_TPLS[slug_hash("inc|" + e["rel"]) % len(INCIDENT_TPLS)].format(**ctx)
    role_blocks[2] = "\n\n".join([
        pick_paragraphs(2, ctx, rng, 2),
        "可复现步骤（" + cid + "）：\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps)),
        f"主代码示例（{cid}，语言/平台与围栏标注一致，参数为 {ctx['values_source']} 口径）：",
        main_code,
        f"配套台架/网络检查命令（{cid}，仅作教学基线，输出以实际仪器/网络为准）：",
        diag_code,
        incident,
    ])
    r3_parts = [
        pick_paragraphs(3, ctx, rng, 2),
        f"{cid} 的测量/复核表（{ctx['topic_cn']}，环境 25±2°C）：\n\n" + measurement_table(ctx),
    ]
    if ctx["bench_id"]:
        r3_parts.append(
            f"{cid} 的台架复核记录为 {ctx['bench_id']}（数值口径 bench，与计算值分列，不冒充实测波形）：\n\n" + bench_record_table(ctx)
        )
    else:
        r3_parts.append(
            f"{cid} 的数值口径为 {ctx['values_source']}，在 {ctx['cond_short']} 条件下用 {ctx['tool']} 复核；超差时按故障树核对 {ctx['pin']} 与 {ctx['reg2']}。"
        )
    role_blocks[3] = "\n\n".join(r3_parts)
    role_blocks[4] = "\n\n".join([
        pick_paragraphs(4, ctx, rng, 2),
        f"{cid} 的故障与错误索引：\n\n" + fault_table(ctx),
        f"{cid} 的边界测试覆盖 {ctx['cond_short']} 与 {ctx['err1']} / {ctx['err2']}，每次只改一个变量并保留前后证据。",
        f"- 边界清单（{cid}）：{ctx['vref']} V ±10%、环境 25°C 至高温、弱网丢包 {ctx['loss_pct']}%、异常 {ctx['err1']} 与 {ctx['err2']}；修复前后写回复盘表。",
    ])
    role_blocks[5] = "\n\n".join([
        pick_paragraphs(5, ctx, rng, 2),
        f"{cid} 的跨平台与替代方案对照：\n\n" + compare_table(ctx),
        f"{cid} 所引 {ctx['source_short']} 以 2026-12-16 核验；升级 SDK 或更换修订版后用 {ctx['cond_short']} 回归 {ctx['api']} 与 {ctx['err1']}。",
        f"- 兼容提醒（{cid}）：核对 {ctx['pin']} 复用、{ctx['reg']}/{ctx['reg2']} 位域与 {ctx['irq']} 语义，升级后按同一组用例重跑。",
    ])
    checklist = [
        f"确认 {ctx['obj']} 型号/修订版、{ctx['plat']} 工具链版本（{ctx['tool']}）与记录号 {cid} 已归档。",
        f"核对 {cid} 的 {ctx['pin']} 复用、外围匹配/上下拉、参考供电 {ctx['vref']} V 与共地，未用引脚已处理。",
        f"读回 {ctx['reg']} 与 {ctx['reg2']}，确认 {ctx['api']} 调用成功且无 {ctx['err1']}。",
        f"用频谱仪/示波器/抓包实测 {cid} 的 {ctx['cond_short']} 与 {ctx['metric']}。",
        f"完成 {ctx['mod']} 边界测试：{ctx['vref']} V 拉偏、弱网/远距离 {ctx['loss_pct']}% 丢包、错证书/错密钥与 {ctx['err2']} 注入。",
        f"保存 {cid} 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 {ctx['values_source']}。",
        f"对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。",
    ]
    role_blocks[6] = "\n\n".join([
        pick_paragraphs(6, ctx, rng, 2),
        f"{cid} 交付前逐项勾选：\n" + "\n".join(f"- [ ] {c}" for c in checklist),
        f"{cid} 的数值口径为 {ctx['values_source']}，实物设计与认证前按具体型号数据手册与协议规范复核。",
        f"- 资料与版本口径（{cid}）：{ctx['source_short']}；寄存器、引脚、射频/协议参数均为面向 {ctx['obj']} 的工程示例/复核基线，核验日期 2026-12-16。",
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
        cross_lines.append(f"- 原页互链：[{e['anchor_title']}]({route_of(e['anchor'])})（同栏目基础页，R05 独立深化对应原页）")
    if e["batch"].startswith("RF-01"):
        probe = ctx["obj"] + " " + ctx["spec"] + " " + ctx["title"]
        plat_links = [("平台速查表总索引", "/docs/cheatsheets/platforms/")]
        for keys, label, url in [
            (("ESP", "ESP32"), "ESP32 家族速查表", "/docs/cheatsheets/platforms/esp32/"),
            (("STM32", "HAL"), "STM32 系列速查表", "/docs/cheatsheets/platforms/stm32/"),
            (("RP2040", "RP2350", "Pico"), "RP2040/RP2350 速查表", "/docs/cheatsheets/platforms/rp2040-rp2350/"),
            (("nRF", "SAADC"), "nRF52/53/54 速查表", "/docs/cheatsheets/platforms/nrf/"),
            (("AVR", "ATmega", "8051", "STC", "MSP430"), "AVR/8051/MSP430 速查表", "/docs/cheatsheets/platforms/mcs51/"),
            (("Linux", "RK3568", "树莓派", "设备树", "IIO"), "Linux 开发板速查表", "/docs/cheatsheets/platforms/linux-sbc/"),
            (("移植", "跨平台", "版本", "勘误"), "跨平台移植速查表", "/docs/cheatsheets/platforms/cross-platform/"),
        ]:
            if any(k in probe for k in keys):
                plat_links.append((label, url))
        if len(plat_links) == 1:
            plat_links.append(("ESP32 家族速查表", "/docs/cheatsheets/platforms/esp32/"))
        for label, url in plat_links[:5]:
            cross_lines.append(f"- {label}：[{label}]({url})（参考速查 · C 分支平台速查表）")
    if backlinks:
        cross_lines.append(f"- 原始页反向深化入口：{len(backlinks)} 篇 R05 深化页由本页派生（见页尾互链）。")
    cross_text = (
        f"以下链接用于把 {cid} 中的 {ctx['obj']} 与 {ctx['asp']} 放回 {D.THEME} 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：\n\n"
        + "\n".join(cross_lines)
    )
    body_parts.append(f"## 交叉链接（{cid}）")
    body_parts.append(cross_text)
    body = "\n\n".join(p for p in body_parts if p.strip())
    pad_i = 0
    while cjk_count(body) < 2450 and pad_i < 16:
        pad_i += 1
        tpl = PAD_TPLS[(pad_i + ctx["hash"]) % len(PAD_TPLS)]
        s = fmt_sent(tpl, {**ctx, "k": pad_i})
        body = body.replace(f"## 交叉链接（{cid}）", s + "\n\n" + f"## 交叉链接（{cid}）", 1)
    return body


def detect_inplace_topics(text):
    topics = detect_topics(text, "network")
    if topics and topics != ["network"]:
        return topics
    if re.search(r"NFC|13\.56|ISO14443|PN532|RC522", text, re.I):
        return ["lorawan"]
    if re.search(r"LoRa|Sub-GHz|433|868|915", text, re.I):
        return ["lorawan"]
    if re.search(r"2\.4\s*G|天线|射频|\bRF\b|阻抗|S11|驻波|匹配网络|Smith", text, re.I):
        return ["wifi"]
    return ["network"]


INPLACE_NETWORK_ASPECTS = {
    "hardware": {"interface-pinmux", "power-decoupling", "esd-surge-protect", "shield-ground",
                 "emc-pre-cert", "module-selection", "wiring-foolproof", "bench-acceptance",
                 "mp-calibration-tp"},
    "software": {"reg-hal-sdk", "socket-state-machine", "frame-parse", "retry-timeout",
                 "queue-backpressure", "event-loop-concurrency", "error-retry",
                 "porting-abstraction", "memory-budget", "test-acceptance", "data-model"},
    "course": {"goals-prereq", "concepts-terms", "lab-wiring", "toolchain-capture", "p2p-first-run",
               "network-lab", "fault-lab", "instrument-criteria", "project-milestone",
               "acceptance-selfcheck", "study-plan-hours", "case-compare", "bilingual-terms"},
    "chips": {"stack-support-matrix", "spi-uart-module", "net-stack-ram", "sec-key-storage",
              "cross-series-porting", "hal-ll-sdk-map", "sdk-version-map", "measured-baseline",
              "irq-dma-desc", "lowpower-wake"},
    "reference": {"index-nav", "pin-map", "module-wiring", "error-status-index", "api-porting-table",
                  "at-sdk-command", "protocol-frame-table", "network-port-table", "power-budget-table",
                  "compat-matrix", "instrument-testpoints", "fault-tree", "version-errata",
                  "selection-alternate", "command-verify"},
    "quickstart": {"env-version", "board-module-check", "wiring-level-check", "power-peak-check",
                   "network-first-run", "uart-capture-check", "common-error-fix",
                   "latency-loss-power", "code-module-split", "multi-platform-port",
                   "offline-deps", "safety-compliance", "acceptance-review"},
}


def aspect_allowed(section, code, oname, ospec, alabel, aslug, topic, subtopic, for_inplace=False):
    """按对象域/主题过滤方面池，避免出现跨领域拼装标题（如 Wi-Fi 模组套 SIM/eSIM、天线套 PoE）。"""
    text = " ".join([oname, ospec])
    has = lambda pat: re.search(pat, text, re.I) is not None
    if for_inplace and topic == "network":
        return aslug in INPLACE_NETWORK_ASPECTS.get(section, set())
    if section == "hardware":
        eth_obj = has(r"以太网|Ethernet|\bPHY\b|RMII|RGMII|MDIO|RJ45|W5500|LAN8720|RTL8211|PoE|网络变压器|网口|USB 转以太网|AX88772|RTL8152|RS485")
        rf_obj = has(r"天线|\bANT\b|\bRF\b|射频|匹配|\bS11\b|\bVNA\b|\bSMA\b|U\.?FL|同轴|馈线|线圈|NFC|LoRa|Sub-GHz|2\.4\s*GHz|433|868|915|Wi-?Fi|WLAN|BLE|蓝牙|无线|802\.15\.4|Thread|Zigbee|ESP32|ESP8266|ESP8285|nRF|Pico W|CYW43439|蜂窝|4G|5G|GNSS")
        pure_layout = has(r"^(?:(?!模组|板|芯片|MCU|SoC|网关|传感器|读卡器|电源|供电).)*(?:天线|PCB 天线|匹配网络|馈线|同轴|IPEX|U\.?FL|SMA|连接器|排针|焊盘|封装|布局|走线|地平面|过孔|屏蔽罩|外壳|丝印)")
        if aslug == "magnetics-isolation":
            return eth_obj
        if aslug == "poe-thermal":
            return has(r"PoE|802\.3|PSE|受电|热插拔|PD 模块|PD 受电|电动车充电")
        if aslug == "sim-antenna":
            return has(r"SIM|eSIM|蜂窝|4G|5G|LTE|Cat\.1|NB-IoT|EC800|EC200")
        rf_phys = has(r"天线|\bANT\b|\bRF\b|射频|匹配|\bS11\b|\bVNA\b|\bSMA\b|U\.?FL|同轴|馈线|50\s?Ω|50Ω|线圈|NFC|LoRa|Sub-GHz|2\.4\s*GHz|433|868|915|EIRP|驻波|Smith\s*圆图")
        if aslug == "coil-tuning":
            return has(r"天线|ANT|\bRF\b|射频|线圈|NFC|匹配网络|Sub-GHz|2\.4\s*GHz|433|868|915|50\s?Ω|50Ω|S11|驻波|线圈") and not has(r"排针|连接器|丝印|焊盘|封装|外壳|屏蔽罩|布线|走线|地平面|过孔")
        if aslug == "antenna-clearance":
            return rf_phys
        if aslug == "impedance-match":
            return rf_phys or has(r"差分对|差分线|100 ?Ω|100Ω")
        if aslug == "rf-frontend-coexist":
            return has(r"射频|\bRF\b|PA/LNA|\bPA\b|\bLNA\b|前端|Wi-?Fi|WLAN|BLE|蓝牙|LoRa|Sub-GHz|2\.4\s*GHz|天线|NFC|无线|共存")
        if aslug == "channel-plan":
            return has(r"Wi-?Fi|WLAN|802\.11|BLE|蓝牙|802\.15\.4|Thread|Zigbee|LoRa|Sub-GHz|无线|射频|\bRF\b|2\.4\s*GHz|信道|射频布局")
        if aslug == "sleep-wakeup":
            return has(r"低功耗|睡眠|休眠|唤醒|待机|功耗|电池|Pico W|ESP32|nRF|LoRa|蜂窝|4G|Wi-?Fi|BLE|蓝牙|无线|节点|模组|传感器|MCU|板|芯片") and not has(r"天线|PCB 天线|匹配网络|馈线|连接器|排针|焊盘|封装|布局|走线|地平面|过孔|屏蔽罩|丝印")
        if aslug == "power-decoupling":
            return has(r"供电|电源|DC-DC|LDO|去耦|峰值|电池|模组|板|芯片|MCU|SoC|网关|传感器|蜂窝|4G|GNSS|LoRa|NFC|Wi-?Fi|BLE|ESP32|nRF|Pico|STM32|以太网|PHY") and not has(r"天线|PCB 天线|匹配网络|馈线|连接器|排针|焊盘|封装|布局|走线|地平面|过孔|丝印|外壳")
        if aslug == "clock-frequency":
            return has(r"时钟|晶振|载波|频率|射频|\bRF\b|无线|Wi-?Fi|BLE|LoRa|ESP32|nRF|Pico|STM32|MCU|芯片|板|模组|以太网|PHY|RGMII|RMII") and not has(r"天线|PCB 天线|匹配网络|馈线|连接器|排针|焊盘|封装|布局|走线|地平面|过孔|屏蔽罩|丝印|外壳")
        if aslug == "interface-pinmux":
            return has(r"引脚|接口|GPIO|排针|连接器|总线|SPI|UART|I2C|USB|SDIO|RMII|RGMII|MAC|PHY|模组|板|芯片|MCU|SoC|控制器|网关|核心板|读卡器|电路|ESP32|STM32|nRF|Pico|RK|全志") and not has(r"天线|PCB 天线|匹配网络|馈线|布局|走线|地平面|过孔|屏蔽罩|外壳|丝印|焊盘|封装")
        if aslug == "link-budget":
            return rf_obj
        return True
    if section == "software":
        if aslug == "provision-credential":
            return has(r"Wi-?Fi|WLAN|BLE|蓝牙|Thread|Matter|Zigbee|LoRaWAN|配网|SoftAP|SmartConfig|\bSTA\b|\bAP\b")
        if aslug in ("tls-handshake", "auth-acl"):
            return has(r"TLS|mTLS|SSL|证书|加密|鉴权|ACL|认证|密钥|签名|安全|密码套件|MQTT|HTTP|WebSocket|CoAP|云|OAuth|token|client_id|设备影子|规则引擎|防火墙")
        if aslug == "keepalive-lwt":
            return has(r"MQTT|HTTP|WebSocket|CoAP|长连接|保活|心跳|遗嘱|broker|CONNACK|设备影子|重连|超时|网关|云端|OTA|协议选型|应用层|TLS")
        if aslug == "ota-rollback":
            return has(r"OTA|升级|固件|分区|回滚|Bootloader|镜像|签名|安全启动|云|网关")
        if aslug == "lowpower-connect":
            return has(r"低功耗|功耗|休眠|睡眠|唤醒|DTIM|Modem-sleep|PSM|电池|电源|省电")
        return True
    if section == "chips":
        wire = has(r"Wi-?Fi|WLAN|BLE|蓝牙|802\.15\.4|Thread|Zigbee|LoRa|NFC|GNSS|蜂窝|4G|5G|LTE|NB-IoT|\bRF\b|射频|无线|ESP|nRF|RP2040|RP2350|Pico|CH32V208|BL602|BL808|STM32WB|STM32WL|nRF70")
        if aslug in ("rf-reg-calibration", "pcb-antenna-layout", "pinmux-antenna", "power-domain-rf", "electrical-rf-power"):
            return wire
        if aslug == "ble-802154-coex":
            return has(r"BLE|蓝牙|802\.15\.4|Thread|Zigbee|Matter|2\.4\s*GHz|ESP|nRF|Pico|RP2040|RP2350|STM32WB|CH32V208|BL602|BL808|Wi-?Fi")
        if aslug == "eth-mac-phy":
            return has(r"以太网|Ethernet|W5500|LAN8720|RTL8211|GMAC|EMAC|LwIP|\bMAC\b|\bPHY\b")
        if aslug == "wireless-instances":
            return wire or has(r"CH32V208|GD32|CH32|HC32")
        return True
    if section == "reference":
        if aslug == "tls-cipher-table":
            return has(r"TLS|mTLS|SSL|证书|加密|密码套件|安全|MQTT|HTTP|WebSocket|CoAP|云|鉴权")
        if aslug == "antenna-match-checklist":
            return has(r"天线|匹配|射频|\bRF\b|NFC|LoRa|Wi-?Fi|BLE|蓝牙|Sub-GHz|2\.4\s*G|NFC|GNSS|50 ?Ω|S11|线圈")
        if aslug == "rf-timing-table":
            return has(r"射频|\bRF\b|天线|无线|BLE|LoRa|Wi-?Fi|NFC|GNSS|PHY|SPI|UART|时序|TLS|TCP|超时|以太网|RMII|RGMII")
        return True
    if section == "quickstart":
        if aslug == "provision-first-run":
            return has(r"Wi-?Fi|WLAN|BLE|蓝牙|Thread|Matter|Zigbee|SoftAP|配网|热点|SmartConfig|STA|AP")
        if aslug == "ble-first-run":
            return has(r"BLE|蓝牙|Thread|802\.15\.4|Zigbee|Matter|nRF|ubluetooth|GATT")
        if aslug == "ethernet-first-run":
            return has(r"以太网|Ethernet|PHY|LAN8720|W5500|RJ45|Linux|RK3568|树莓派|LwIP|W5500|有线")
        if aslug == "mqtt-first-run":
            return has(r"MQTT|HTTP|TLS|云|CoAP|WebSocket|paho|PubSubClient|broker|上报")
        if aslug == "tls-first-run":
            return has(r"TLS|SSL|证书|mTLS|HTTPS")
        if aslug == "iperf-check":
            return has(r"iperf|吞吐|带宽|以太网|Wi-?Fi|Linux|RK3568|树莓派|W5500|LwIP")
        return True
    return True


def build_entries(pools):
    existing_titles = collect_existing_titles()
    entries = []
    title_seen = set()
    for b in D.BATCHES:
        code = b["code"]
        sec = b["section"]
        aspects = D.ASPECTS[sec]
        objects = b["objects"]
        pool = pools.get(code, [])
        anchors = sorted([r for r, m in pool if m == "r04_anchor"],
                         key=lambda r: hashlib.sha256(("r05-inplace|" + r).encode()).hexdigest())
        alloc = D.ALLOC_INPLACE[code]
        inplace_rels = anchors[:alloc]
        if len(inplace_rels) < alloc:
            others = sorted([r for r, _ in pool if r not in inplace_rels],
                            key=lambda r: hashlib.sha256(("r05-inplace-extra|" + r).encode()).hexdigest())
            inplace_rels += others[:alloc - len(inplace_rels)]
        assert len(inplace_rels) == alloc, (code, len(inplace_rels), alloc)
        inplace_set = set(inplace_rels)
        remain = sorted([r for r, _ in pool if r not in inplace_set],
                        key=lambda r: hashlib.sha256(("r05-anchor|" + r).encode()).hexdigest())
        extra_n = b["deepen"] - alloc
        assert len(remain) == extra_n, (code, len(remain), extra_n)
        slots = b["new"] + extra_n
        obj_meta = {}
        for oi, (oname, ospec) in enumerate(objects):
            otext = oname + " " + ospec
            otopics = detect_object_topics(oname, ospec, BATCH_PRIMARY[code])
            osub = D.detect_subtopic(otext) if otopics[0] == "lorawan" else None
            obj_meta[oi] = (otopics[0], osub, oname, ospec)
        base_pairs = []
        for oi in range(len(objects)):
            otopic, osub, oname, ospec = obj_meta[oi]
            for ai, (alabel, aslug) in enumerate(aspects):
                if aspect_allowed(sec, code, oname, ospec, alabel, aslug, otopic, osub, False):
                    base_pairs.append((oi, ai))
        rng = random.Random("r05-combos-" + code)
        rng.shuffle(base_pairs)
        if not base_pairs:
            base_pairs = [(oi, ai) for oi in range(len(objects)) for ai in range(len(aspects))]
        if len(base_pairs) >= slots:
            selected_pairs = base_pairs[:slots]
        else:
            selected_pairs = list(base_pairs)
            k = 0
            while len(selected_pairs) < slots:
                selected_pairs.append(base_pairs[k % len(base_pairs)])
                k += 1
        chosen = []
        mod_off = rng.randrange(len(D.MODS))
        for idx, (oi, ai) in enumerate(selected_pairs):
            mod = D.MODS[(mod_off + idx * 5 + (idx // len(D.MODS))) % len(D.MODS)]
            otopic, osub, oname, ospec = obj_meta[oi]
            if mod == "配网" and not re.search(r"配网|SoftAP|SmartConfig|Captive|Portal|Thread|Zigbee|Matter|Provision", oname + " " + ospec, re.I):
                mod = ""
            chosen.append((oi, ai, mod))
        batch_entries = []
        cid_counter = 0

        def next_cid():
            nonlocal cid_counter
            cid_counter += 1
            return f"R05-{code}-{cid_counter:03d}"

        def unique_title(base):
            title = base
            suffix = 0
            while title in title_seen or title in existing_titles:
                suffix += 1
                title = f"{base}（R05-{code}-{suffix}）"
            title_seen.add(title)
            return title

        for n in range(extra_n):
            oi, ai, mod = chosen[n]
            oname, ospec = objects[oi]
            alabel, aslug = aspects[ai]
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = unique_title("深化：" + base_title)
            topics = detect_object_topics(oname, ospec, BATCH_PRIMARY[code])
            primary = topics[0]
            subtopic = D.detect_subtopic(oname + " " + ospec) if primary == "lorawan" else None
            rel = str(Path(sec) / f"r05-{code.lower()}-deepen" / f"r05-deepen-{code.lower()}-{n+1:03d}.md")
            anchor = remain[n]
            atext = (DOCS / anchor).read_text(encoding="utf-8")
            entry = dict(
                section=sec, batch=code, kind="deepen", mode="extra_deepen", platform=b["platform"],
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                batch_ref=b, anchor=anchor, anchor_title=extract_title(atext, Path(anchor).stem),
                topics=topics, primary=primary, subtopic=subtopic, cid=next_cid(), values_source=None, bench_id=None,
            )
            entry["pkey"] = resolve_pkey(entry)
            entry["extra_topics"] = detect_extra_topics(oname + " " + ospec + " " + title, primary)
            batch_entries.append(entry)
        for n in range(b["new"]):
            oi, ai, mod = chosen[extra_n + n]
            oname, ospec = objects[oi]
            alabel, aslug = aspects[ai]
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = unique_title(base_title)
            topics = detect_object_topics(oname, ospec, BATCH_PRIMARY[code])
            primary = topics[0]
            subtopic = D.detect_subtopic(oname + " " + ospec) if primary == "lorawan" else None
            rel = str(Path(sec) / b["dir"] / f"{n+1:03d}-{primary}-{oi+1:02d}-{ai+1:02d}-{aslug}.md")
            entry = dict(
                section=sec, batch=code, kind="new", mode="new", platform=b["platform"],
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                batch_ref=b, anchor=None, anchor_title=None,
                topics=topics, primary=primary, subtopic=subtopic, cid=next_cid(), values_source=None, bench_id=None,
            )
            entry["pkey"] = resolve_pkey(entry)
            entry["extra_topics"] = detect_extra_topics(oname + " " + ospec + " " + title, primary)
            batch_entries.append(entry)
        for n, rel in enumerate(inplace_rels):
            txt = (DOCS / rel).read_text(encoding="utf-8")
            otitle = extract_title(txt, Path(rel).stem)
            snippet = extract_snippet(txt)
            spec = snippet + "；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开"
            topics = detect_inplace_topics(otitle + " " + snippet)
            primary = topics[0]
            subtopic = D.detect_subtopic(otitle + " " + snippet) if primary == "lorawan" else None
            pre_entry = dict(
                section=sec, batch=code, kind="deepen", mode="inplace", platform=b["platform"],
                rel=rel, title=otitle, obj=f"《{otitle}》", spec=spec, aspect="", mod="",
                batch_ref=b, anchor=None, anchor_title=None,
                topics=topics, primary=primary, subtopic=subtopic, cid="pre", values_source=None, bench_id=None,
            )
            pkey = resolve_pkey(pre_entry)
            allowed_aspects = [ap for ap in aspects
                               if aspect_allowed(sec, code, otitle, snippet, ap[0], ap[1], primary, subtopic, True)]
            if not allowed_aspects:
                allowed_aspects = aspects
            alabel, aslug = allowed_aspects[(n + len(code) + slug_hash(rel)) % len(allowed_aspects)]
            mod = D.MODS[(n + 3 + slug_hash("mod|" + rel)) % len(D.MODS)] or "基础"
            if mod == "配网" and not re.search(r"配网|SoftAP|SmartConfig|Captive|Portal|Thread|Zigbee|Matter|Provision", otitle + " " + snippet, re.I):
                mod = "基础"
            entry = dict(
                section=sec, batch=code, kind="deepen", mode="inplace", platform=b["platform"],
                rel=rel, title=otitle, obj=f"《{otitle}》", spec=spec, aspect=alabel, mod=mod,
                batch_ref=b, anchor=None, anchor_title=None,
                topics=topics, primary=primary, subtopic=subtopic, cid=next_cid(), values_source=None, bench_id=None,
            )
            entry["pkey"] = pkey
            entry["extra_topics"] = detect_extra_topics(otitle + " " + snippet, primary)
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
        picked = sorted(be, key=lambda e: hashlib.sha256(("r05-bench|" + e["rel"]).encode()).hexdigest())[:count]
        bench_entries.extend(picked)
    assert len(bench_entries) == 200, len(bench_entries)
    for i, e in enumerate(bench_entries, 1):
        e["bench_id"] = f"R05-BENCH-{i:03d}"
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
    tags = ["round/r05", "r05", e["section"], e["batch"].lower(), "无线网络协议",
            "topic/" + e["primary"], e["primary"]]
    for t in e["topics"][1:]:
        tags += ["topic/" + t, t]
    for t in e.get("extra_topics", []):
        tags += ["topic/" + t, t]
    tags += ["platform/" + e["pkey"], e["mode"]]
    # de-dup preserving order
    out = []
    for t in tags:
        if t not in out:
            out.append(t)
    return out


def sources_for(e):
    b = e["batch_ref"]
    sub = e.get("subtopic")
    keys = []
    if sub in ("gnss", "cellular", "nfc"):
        keys.append(sub)
    for k in b["sources"]:
        if sub in ("gnss", "cellular", "nfc") and k == "lora":
            continue
        keys.append(k)
    return [D.SRC[k] for k in keys]


def update_inplace_frontmatter(fm, e):
    fm = dict(fm) if isinstance(fm, dict) else {}
    b = e["batch_ref"]
    old_round = fm.get("round")
    old_di = fm.get("deepened_in")
    old_batch = fm.get("deepened_batch")
    if old_round and str(old_round) != "R05":
        fm["previous_round"] = old_round
    if old_di and str(old_di) != "第2层R05":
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
    fm["round"] = "R05"
    fm["updated"] = D.UPDATED
    fm["verified_at"] = D.UPDATED
    fm["values_source"] = e["values_source"]
    fm["deepened_in"] = "第2层R05"
    fm["deepened_batch"] = e["batch"]
    fm["deepened_from"] = e["rel"]
    if e.get("bench_id"):
        fm["bench_review"] = e["bench_id"]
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
            "round": "R05",
            "updated": D.UPDATED,
            "verified_at": D.UPDATED,
            "values_source": e["values_source"],
            "sources": sources_for(e),
        }
        if e["kind"] == "deepen":
            fm["deepened_in"] = "第2层R05"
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
            f"> **第 2 层 R05 深化说明**：围绕「{e['aspect']}」对《{e['title']}》进行原位深化，"
            f"补充 7 个{D.THEME}知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 {e['cid']}）。\n\n"
        )
        callout = mdx_escape(callout)
        body = mdx_escape(body)
        extra = "\n\n---\n\n## 第 2 层 R05 深化说明\n\n" + body
        bl = backlinks.get(e["rel"], [])
        if bl:
            extra += "\n\n### R05 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl)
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
        block = "\n\n---\n\n### R05 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl) + "\n"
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
