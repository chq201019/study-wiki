#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R05 分支 A：R04 既有示例值页面 200 篇确定性抽检复核（只读抽样 + 条件口径/数值复核）。"""
from __future__ import annotations

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
NUM_UNIT_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:V|mV|A|mA|µA|W|mW|Ω|kΩ|MΩ|Hz|kHz|MHz|dBm|dB|ms|µs|ns|°C|%|mAh|Ah|pF|nF|µF|uF|H|µH|uH|rpm|CPR|bit|bps|Mbps|mm|cm|m\b|B|字节)", re.I)
COND_RE = re.compile(r"示例|条件|典型值|教学基线|非厂商保证值|台架|复核|口径|前提|平台|型号|手册|数据手册|@|环境|供电|版本|核验|基线")
TOPIC_RE = re.compile(r"ADC|DAC|PWM|电源|LDO|Buck|Boost|电池|BMS|充电|电机|步进|BLDC|H\s*桥|编码器|电流|电压|纹波|功率|采样|传感器|滤波|标定|PID|分流|驱动|模拟|散热|温升|Wi-Fi|BLE|蓝牙|以太网|MQTT|TLS|LoRa|GNSS|NFC|无线|网络|射频|天线|以太网|TCP|UDP|HTTP", re.I)


def parse_head(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def pick_round(rows, n):
    by_sec = defaultdict(list)
    for r in rows:
        by_sec[r[2]].append(r)
    secs = ["hardware", "software", "course", "chips", "reference", "quickstart"]
    total = sum(len(by_sec[s]) for s in secs)
    raw = [(s, n * len(by_sec[s]) / total) for s in secs]
    alloc = {s: int(v) for s, v in raw}
    rem = n - sum(alloc.values())
    for s, v in sorted(raw, key=lambda x: -(x[1] - int(x[1]))):
        if rem <= 0:
            break
        alloc[s] += 1
        rem -= 1
    chosen = []
    for s in secs:
        pool = sorted(by_sec[s], key=lambda r: hashlib.sha256(("r05-old-review|" + r[5]).encode()).hexdigest())
        chosen.extend(pool[:alloc[s]])
    return chosen


def main():
    manifest = ROOT / "docs/分支A-软硬件wiki路径清单（第2层·R04）.txt"
    rows = [l.split("\t") for l in manifest.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    rows_new = [r for r in rows if r[1] in ("new", "extra_deepen")]
    sampled = pick_round(rows_new, 200)
    assert len(sampled) == 200
    results = []
    seen = set()
    for r in sampled:
        kind, mode, sec, batch, cjk_m, rel, title = r
        if rel in seen:
            continue
        seen.add(rel)
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_head(txt)
        nums = NUM_UNIT_RE.findall(body)
        has_num = len(nums) >= 3
        has_cond = bool(COND_RE.search(body))
        verified = str(fm.get("verified_at") or "")
        values_source = fm.get("values_source")
        sources = fm.get("sources") or []
        topic_hit = bool(TOPIC_RE.search(title + " " + str(fm.get("description") or "") + " " + body[:1500]))
        flags = []
        if not has_cond:
            flags.append("缺少显式条件/示例口径声明")
        if not verified:
            flags.append("缺少 verified_at")
        if not values_source:
            flags.append("缺少 values_source")
        if not has_num:
            flags.append("数值样例偏少")
        if not topic_hit:
            flags.append("主题未命中软硬件/联网关键词")
        results.append({
            "round": "R04", "section": sec, "batch": batch, "rel": rel, "title": title,
            "cjk": int(cjk_m), "numeric_tokens": len(nums), "has_condition": has_cond,
            "has_verified_at": bool(verified), "values_source": values_source,
            "sources_count": len(sources) if isinstance(sources, list) else 1,
            "topic_match": topic_hit, "flags": flags,
        })
    summary = {
        "sampled_total": len(results),
        "unique_paths": len({x["rel"] for x in results}),
        "by_section": {s: sum(1 for x in results if x["section"] == s) for s in ["hardware", "software", "course", "chips", "reference", "quickstart"]},
        "topic_related": sum(1 for x in results if x["topic_match"]),
        "numeric_pages": sum(1 for x in results if x["numeric_tokens"] >= 3),
        "condition_declared_pages": sum(1 for x in results if x["has_condition"]),
        "verified_at_pages": sum(1 for x in results if x["has_verified_at"]),
        "values_source_pages": sum(1 for x in results if x["values_source"]),
        "needs_r05_fix": [x for x in results if any(f in ("缺少显式条件/示例口径声明", "缺少 verified_at", "缺少 values_source") for f in x["flags"])],
        "results": results,
    }
    Path("/tmp/opencode/r05_old_values_review.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
