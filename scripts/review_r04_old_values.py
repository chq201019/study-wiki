#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R04 分支 A：R01–R03 既有示例值页面 200 篇确定性抽检复核。

输出 /tmp/opencode/r04_old_values_review.json 与工作区 docs/分支A-R01-R03示例值抽检复核记录（第2层·R04）.md。
不修改旧页面（仅在发现确证矛盾时由单独修复脚本留痕修正；本脚本只读抽样）。
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
NUM_UNIT_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:V|mV|A|mA|µA|W|mW|Ω|kΩ|MΩ|Hz|kHz|MHz|ms|µs|ns|°C|%|mAh|Ah|pF|nF|µF|uF|H|µH|uH|rpm|CPR|bit|位|次|秒|分钟|小时|mm|cm)", re.I)
COND_RE = re.compile(r"示例|条件|典型值|教学基线|非厂商保证值|实测|复核|前提|平台|型号|手册|数据手册|@|环境|供电|参考电压|版本|核验")
TOPIC_RE = re.compile(r"ADC|DAC|PWM|电源|LDO|Buck|Boost|电池|BMS|充电|电机|步进|BLDC|H\s*桥|编码器|电流|电压|纹波|功率|采样|传感器|滤波|标定|PID|分流|驱动|模拟|散热|温升", re.I)


def parse(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def pick_round(rows, n):
    """按栏目分层、按 SHA 稳定排序抽取 n 篇"""
    by_sec = defaultdict(list)
    for r in rows:
        by_sec[r[2]].append(r)
    secs = ["hardware", "software", "course", "chips", "reference", "quickstart"]
    total = sum(len(by_sec[s]) for s in secs)
    chosen = []
    # 配额最大余数法
    raw = [(s, n * len(by_sec[s]) / total) for s in secs]
    alloc = {s: int(v) for s, v in raw}
    rem = n - sum(alloc.values())
    for s, v in sorted(raw, key=lambda x: -(x[1] - int(x[1]))):
        if rem <= 0:
            break
        alloc[s] += 1
        rem -= 1
    for s in secs:
        pool = sorted(by_sec[s], key=lambda r: hashlib.sha256(("r04-old-review|" + r[5]).encode()).hexdigest())
        chosen.extend(pool[:alloc[s]])
    return chosen


def main():
    specs = [("R01", 60), ("R02", 70), ("R03", 70)]
    sampled = []
    for rnd, n in specs:
        manifest = ROOT / f"docs/分支A-软硬件wiki路径清单（第2层·{rnd}）.txt"
        rows = [l.split("\t") for l in manifest.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
        # 仅取每轮独立新页/独立深化页，避免同一基础页跨轮重复；优先 R04 主题相关
        rows = [r for r in rows if r[1] in ("new", "extra_deepen")]
        for r in pick_round(rows, n):
            sampled.append((rnd, r))
    assert len(sampled) == 200
    results = []
    seen = set()
    for rnd, r in sampled:
        kind, mode, sec, batch, cjk_m, rel, title = r
        if rel in seen:
            continue
        seen.add(rel)
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        fm, body = parse(txt)
        nums = NUM_UNIT_RE.findall(body)
        has_num = len(nums) >= 3
        has_cond = bool(COND_RE.search(body))
        verified = str(fm.get("verified_at") or "")
        values_source = fm.get("values_source")
        sources = fm.get("sources") or []
        r03_baseline_note = "教学基线，非厂商保证值" in body or "示例值" in body or "示例" in body
        topic_hit = bool(TOPIC_RE.search(title + " " + str(fm.get("description") or "") + " " + body[:1200]))
        flags = []
        if not has_cond:
            flags.append("缺少显式条件/示例口径声明")
        if not verified and rnd != "R01":
            flags.append("缺少 verified_at")
        if rnd == "R01" and not verified:
            flags.append("R01 历史页面无 verified_at 字段（元数据观察，非数值矛盾）")
        if not values_source:
            flags.append("R01–R03 页面未设 values_source（R04 新增字段，历史页面观察项）")
        if not has_num:
            flags.append("数值样例偏少")
        results.append({
            "round": rnd, "section": sec, "batch": batch, "rel": rel, "title": title,
            "cjk": int(cjk_m), "numeric_tokens": len(nums), "has_condition": has_cond,
            "has_verified_at": bool(verified), "values_source": values_source,
            "sources_count": len(sources) if isinstance(sources, list) else 1,
            "teaching_baseline_note": r03_baseline_note, "topic_match": topic_hit,
            "flags": flags,
        })
    # 汇总
    summary = {
        "sampled_total": len(results),
        "unique_paths": len({x["rel"] for x in results}),
        "by_round": {rnd: sum(1 for x in results if x["round"] == rnd) for rnd, _ in specs},
        "by_section": {s: sum(1 for x in results if x["section"] == s) for s in ["hardware", "software", "course", "chips", "reference", "quickstart"]},
        "topic_related": sum(1 for x in results if x["topic_match"]),
        "numeric_pages": sum(1 for x in results if x["numeric_tokens"] >= 3),
        "condition_declared_pages": sum(1 for x in results if x["has_condition"]),
        "verified_at_pages": sum(1 for x in results if x["has_verified_at"]),
        "values_source_pages": sum(1 for x in results if x["values_source"]),
        "needs_r04_fix": [x for x in results if any(f in ("缺少显式条件/示例口径声明", "缺少 verified_at") for f in x["flags"])],
        "results": results,
    }
    Path("/tmp/opencode/r04_old_values_review.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
