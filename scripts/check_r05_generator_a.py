#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R05 分支 A：生成器一致性全量核对（标题-平台画像-主题-代码-来源）+ 200 篇分层抽样记录。"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r05_data as D

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
MANIFEST = ROOT / "docs/分支A-软硬件wiki路径清单（第2层·R05）.txt"
OUT = Path("/tmp/opencode/r05_generator_consistency.json")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
FENCE_RE = re.compile(r"```([^\n]*)\n(.*?)```", re.S)

SIGNATURES = {
    "esp": r"esp_wifi|esp_ble|esp_mqtt|ESP_ERR|ESP32|ESP-IDF",
    "stm": r"STM32|HAL_|LAN8720|RTL8211|CubeMX",
    "rp": r"RP2040|RP2350|cyw43|CYW43439|pico_sdk|pico_cyw43",
    "nrf": r"nRF|nrfx_|NRF_|bt_gatt|bt_le_|NRF_ERROR|nrf_delay",
    "linux": r"wpa_|bluetoothctl|BlueZ|ethtool|iw dev|ip link|cfg80211|mosquitto|dmesg|/sys/class",
    "avr": r"ATmega|UCSR0|SPCR|avr-gcc|avrdude|PORTD|DDRB|USART_RX_vect",
    "mcu8051": r"STC8|SCON|SBUF|UART1_IRQn|P_SW2|IAP_CONTR|Keil C51|SDCC",
    "msp": r"MSP430|USCI|UCA0|UCB0|LPM[0-3]|LaunchPad|ADC10",
    "riscv": r"GD32|CH32|HC32|BL602|BL808|USART_STAT0|rcu_periph|PLIC",
    "c": r"WIFI_CTRL|BLE_CTRL|ETH_DMA|LORA_FRF|MQTT_FIXED_HDR|IEEE80211",
    "cpp": r"std::|WifiStation|MqttClient|GattService|EthernetPort|LoRaRadio",
    "python": r"paho|bleak|scapy|subprocess|asyncio|pyserial",
    "micropython": r"machine\.|network\.WLAN|ubluetooth|urequests|umqtt",
    "rust": r"tokio|rumqttc|embassy|rustls|std::net|TcpStream|embedded_io",
    "rtos": r"k_sem|k_work|k_timer|net_mgmt|xTask|vTaskDelay|printk|k_mutex",
    "bench": r"spectrum_|vna_|cable_test|iperf3|tcpdump|mosquitto_sub|openssl s_client|gateway_packet",
    "course": r"实验记录表|BLE 扫描记录表|网线/路由器|LoRa 节点/网关|MQTT Broker",
    "hwgen": r"RF_MATCH_PI|WIFI_MODULE_EN|BLE_ANT_SEL|MAG_CT|LORA_MATCH_PI|TLS_CA_STORE|rf_match_tune|magnetics_check|antenna_clearance|poe_pd_classify|lora_conducted_measure|mdio_read_phy|ble_antenna_select|tls_cert_verify",
}
TOPIC_COND = {
    "wifi": r"SSID|信道|RSSI|dBm|MHz",
    "ble": r"MTU|连接间隔|广播|监督超时|BLE|dBm",
    "ethernet": r"全双工|Mbps|PHY|PoE|线缆|RMII",
    "lorawan": r"SF\d|BW\d|MHz|ToA|占空比|dBm|MHz",
    "mqtt": r"Broker|QoS|keepalive|TLS|RTT|丢包",
    "network": r"接口|网络|socket|Mbps|bps|RTT|丢包|MTU",
}

PKG_LANG = {
    "linux": "bash", "python": "python", "micropython": "python", "course": "python",
    "rust": "rust", "cpp": "cpp", "bench": "bash",
}


def parse_fm(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        return yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}, text[m.end():]
    except Exception:
        return {}, text[m.end():]


def build_exclusive():
    own = {}
    owners = {}
    for pk, prof in D.PROFILES.items():
        toks = set()
        for t in prof["topics"].values():
            toks |= set(t["regs"]) | set(t["apis"]) | set(t["pins"])
        for src in (D.NETWORK_PROFILES.get(pk, {}), *((D.SUBTYPE_PROFILES.get(pk) or {}).values())):
            toks |= set(src.get("regs", [])) | set(src.get("apis", [])) | set(src.get("pins", []))
        own[pk] = toks
        for tok in toks:
            owners.setdefault(tok, set()).add(pk)
    excl = {}
    for pk, toks in own.items():
        excl[pk] = {tok for tok in toks if owners[tok] == {pk} and len(tok) >= 4}
    return own, excl


def main():
    own_tokens, exclusive = build_exclusive()
    rows = [l.split("\t") for l in MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    errors = []
    stats = Counter()
    records = []
    for r in rows:
        kind, mode, sec, batch, cjk_m, rel, title = r
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_fm(txt)
        if mode == "inplace":
            idx = body.rfind("## 第 2 层 R05 深化说明")
            b = body[idx:] if idx >= 0 else body
        else:
            b = body
        tags = [str(x) for x in (fm.get("tags") or [])]
        pks = [t.split("/", 1)[1] for t in tags if t.startswith("platform/")]
        pkey = pks[-1] if pks else ""
        topics = [t.split("/", 1)[1] for t in tags if t.startswith("topic/")]
        primary = next((t for t in topics if t in D.TOPICS), "")
        stats["checked"] += 1
        if pkey not in D.PROFILES:
            errors.append((rel, "unknown pkey", pkey))
            continue
        if primary not in D.TOPICS:
            errors.append((rel, "unknown primary topic", primary))
            continue
        # 解析事实行
        cells = {}
        for m in re.finditer(r"^\|\s*(F\d)\s+[^|]*\|\s*(.*?)\s*\|$", b, re.M):
            cells[m.group(1)] = m.group(2)
        if len(cells) < 8:
            errors.append((rel, "missing fact cells", len(cells)))
            continue
        f1, f2, f3, f4, f5 = cells["F1"], cells["F2"], cells["F3"], cells["F4"], cells["F5"]
        subtopic = D.detect_subtopic(f1) if primary == "lorawan" else None
        pt = D.pools_for(pkey, primary, subtopic)
        f3n, f4n, f5n = f3.replace("｜", "|"), f4.replace("｜", "|"), f5.replace("｜", "|")
        if title.split("（R05-")[0] not in f1 and not f1.strip():
            errors.append((rel, "F1 lacks object/title context"))
        # 主题条件一致性
        if not re.search(TOPIC_COND[primary], f2):
            errors.append((rel, "F2 cond mismatches primary topic", primary, f2[:60]))
        else:
            stats["topic_cond_ok"] += 1
        # 画像池一致性：F3 含画像 regs+apis，F4 含 pins+irqs，F5 含 errs
        m3 = re.match(r"^(.*?) 与 (.*?)；接口调用 (.*?) / (.*)$", f3n)
        m4 = re.match(r"^(.*?)；中断/事件 (.*)$", f4n)
        f5parts = f5n.split("；")
        cell_ok = False
        if m3 and m4 and len(f5parts) == 2:
            r1, r2, a1, a2 = m3.groups()
            p1, i1 = m4.groups()
            cell_ok = (r1 in pt["regs"] and r2 in pt["regs"] and a1 in pt["apis"] and a2 in pt["apis"]
                       and p1 in pt["pins"] and i1 in pt["irqs"]
                       and all(x in pt["errs"] for x in f5parts))
        if not cell_ok:
            errors.append((rel, "F3/F4/F5 not exactly from own profile pools", pkey, primary))
        else:
            stats["profile_pool_ok"] += 1
        # 来源一致性
        srcs = fm.get("sources") or []
        if not srcs or not all(isinstance(x, str) and len(x) > 10 for x in srcs):
            errors.append((rel, "sources incomplete"))
        else:
            stats["sources_ok"] += 1
        # 代码块：语言、画像签名、无跨平台污染
        fences = FENCE_RE.findall(b)
        if len(fences) < 2:
            errors.append((rel, "missing code fences", len(fences)))
            continue
        main_lang = fences[0][0].strip().split()[0] if fences[0][0].strip() else ""
        expected_lang = PKG_LANG.get(pkey, "c")
        if main_lang != expected_lang:
            errors.append((rel, "language mismatch", pkey, main_lang, expected_lang))
        else:
            stats["lang_ok"] += 1
        code_txt = "\n".join(c for _, c in fences)
        main_code_lines = []
        for ln in fences[0][1].splitlines():
            if "platform=" in ln and "cid=" in ln:
                continue
            if ln.startswith(("//", "#", "/*")) and ("|" in ln) and re.search(r"R05-[A-Z]{2}-\d", ln):
                continue
            main_code_lines.append(ln)
        main_code = "\n".join(main_code_lines)
        if not any(tok in main_code for tok in own_tokens[pkey]):
            errors.append((rel, "main code lacks own profile token", pkey))
        else:
            stats["signature_ok"] += 1
        # 跨平台污染核对：F3/F4/F5 每个字段必须精确来自本页画像/主题池，主代码必须含本画像 token
        evidence = f3 + " " + f4 + " " + f5 + "\n" + main_code
        own_ok = any(tok in main_code for tok in own_tokens[pkey])
        if not own_ok:
            errors.append((rel, "own profile token missing in main code", pkey))
        elif not cell_ok:
            errors.append((rel, "profile pollution in F3/F4/F5", pkey))
        else:
            stats["no_pollution"] += 1
        if not any(tok in evidence for tok in own_tokens[pkey]):
            errors.append((rel, "own profile token missing in evidence/code", pkey))
        else:
            stats["own_signature_ok"] = stats.get("own_signature_ok", 0) + 1
        # 200 篇分层抽样记录（按 sha 稳定排序，按栏目分层最大余数法）
        records.append({
            "rel": rel, "section": sec, "batch": batch, "title": title, "pkey": pkey,
            "topic": primary, "subtopic": subtopic, "lang": main_lang, "f1": f1, "f2": f2[:160],
            "f3": f3, "f4": f4, "f5": f5, "sources": len(srcs),
        })
    # 抽样 200
    by_sec = {}
    for rec in records:
        by_sec.setdefault(rec["section"], []).append(rec)
    secs = ["hardware", "software", "course", "chips", "reference", "quickstart"]
    total = len(records)
    raw = [(s, 200 * len(by_sec.get(s, [])) / total) for s in secs]
    alloc = {s: int(v) for s, v in raw}
    rem = 200 - sum(alloc.values())
    for s, v in sorted(raw, key=lambda x: -(x[1] - int(x[1]))):
        if rem <= 0:
            break
        alloc[s] += 1
        rem -= 1
    sample = []
    for s in secs:
        pool = sorted(by_sec.get(s, []), key=lambda x: hashlib.sha256(("r05-gen-audit|" + x["rel"]).encode()).hexdigest())
        sample.extend(pool[:alloc[s]])
    res = {
        "ok": not errors,
        "checked": stats["checked"],
        "stats": dict(stats),
        "pkey_distribution": dict(Counter(x["pkey"] for x in records)),
        "topic_distribution": dict(Counter(x["topic"] for x in records)),
        "error_count": len(errors),
        "errors": [list(e) for e in errors[:400]],
        "sample_200": sample,
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "sample_200"}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
