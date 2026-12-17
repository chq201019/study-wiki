#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R06 分支 A：R05 既有示例值页面 200 篇确定性抽检复核（只读抽样 + 条件口径/画像池/数值复核）。"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r05_data as D

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
NUM_UNIT_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:V|mV|A|mA|µA|W|mW|Ω|kΩ|MΩ|Hz|kHz|MHz|dBm|dB|ms|µs|ns|°C|%|mAh|Ah|pF|nF|µF|uF|H|µH|uH|rpm|CPR|bit|bps|Mbps|mm|cm|m\b|B|字节)", re.I)
COND_RE = re.compile(r"示例|条件|典型值|教学基线|非厂商保证值|台架|复核|口径|前提|平台|型号|手册|数据手册|@|环境|供电|版本|核验|基线")
TOPIC_COND = {
    "wifi": r"SSID|信道|RSSI|dBm|MHz",
    "ble": r"MTU|连接间隔|广播|监督超时|BLE|dBm",
    "ethernet": r"全双工|Mbps|PHY|PoE|线缆|RMII",
    "lorawan": r"SF\d|BW\d|MHz|ToA|占空比|dBm|MHz",
    "mqtt": r"Broker|QoS|keepalive|TLS|RTT|丢包",
    "network": r"接口|网络|socket|Mbps|bps|RTT|丢包|MTU",
}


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
        pool = sorted(by_sec[s], key=lambda r: hashlib.sha256(("r06-r05-old-review|" + r[5]).encode()).hexdigest())
        chosen.extend(pool[:alloc[s]])
    return chosen


def main():
    manifest = ROOT / "docs/分支A-软硬件wiki路径清单（第2层·R05）.txt"
    rows = [l.split("\t") for l in manifest.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    sampled = pick_round(rows, 200)
    assert len(sampled) == 200
    results = []
    contradictions = []
    for r in sampled:
        kind, mode, sec, batch, cjk_m, rel, title = r
        p = DOCS / rel
        if not p.exists():
            contradictions.append({"rel": rel, "issue": "file missing"})
            continue
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_head(txt)
        if mode == "inplace":
            idx = body.rfind("## 第 2 层 R05 深化说明")
            b = body[idx:] if idx >= 0 else body
            if b.startswith("## 第 2 层 R05 深化说明"):
                b = b.split("\n", 1)[1].lstrip("\n")
            for cut in ("## 第 2 层 R06 深化说明", "### R06 独立深化页互链"):
                if cut in b:
                    b = b.split(cut)[0]
        else:
            b = body
        # frontmatter 核验
        flags = []
        if fm.get("round") != "R05":
            flags.append(f"round={fm.get('round')}")
        if str(fm.get("verified_at") or "") != "2026-12-16":
            flags.append(f"verified_at={fm.get('verified_at')}")
        vs = fm.get("values_source")
        if vs not in ("datasheet", "bench", "calculated"):
            flags.append(f"values_source={vs}")
        if not fm.get("sources"):
            flags.append("missing sources")
        if vs and vs not in b:
            flags.append("values_source not explained in body")
        # 事实卡与画像池
        cells = {}
        for m in re.finditer(r"^\|\s*(F\d)\s+[^|]*\|\s*(.*?)\s*\|$", b, re.M):
            cells[m.group(1)] = m.group(2)
        if len(cells) < 8:
            flags.append(f"fact cells {len(cells)}")
        tags = [str(x) for x in (fm.get("tags") or [])]
        pks = [t.split("/", 1)[1] for t in tags if t.startswith("platform/")]
        pkey = pks[-1] if pks else ""
        topics = [t.split("/", 1)[1] for t in tags if t.startswith("topic/")]
        primary = next((t for t in topics if t in D.TOPICS), "")
        if pkey not in D.PROFILES:
            flags.append(f"pkey={pkey}")
        if primary not in D.TOPICS:
            flags.append(f"primary={primary}")
        if len(cells) >= 8 and pkey in D.PROFILES and primary in D.TOPICS:
            f1, f2, f3, f4, f5 = cells["F1"], cells["F2"], cells["F3"], cells["F4"], cells["F5"]
            subtopic = D.detect_subtopic(f1) if primary == "lorawan" else None
            pt = D.pools_for(pkey, primary, subtopic)
            if not re.search(TOPIC_COND[primary], f2):
                flags.append("F2 topic condition mismatch")
            f3n = f3.replace("｜", "|").replace("＜", "<").replace("＞", ">")
            f4n = f4.replace("｜", "|").replace("＜", "<").replace("＞", ">")
            f5n = f5.replace("｜", "|").replace("＜", "<").replace("＞", ">")
            m3 = re.match(r"^(.*?) 与 (.*?)；接口调用 (.*?) / (.*)$", f3n)
            m4 = re.match(r"^(.*?)；中断/事件 (.*)$", f4n)
            f5parts = f5n.split("；")
            ok_pool = False
            if m3 and m4 and len(f5parts) == 2:
                r1, r2, a1, a2 = m3.groups()
                p1, i1 = m4.groups()
                ok_pool = (r1 in pt["regs"] and r2 in pt["regs"] and a1 in pt["apis"] and a2 in pt["apis"]
                           and p1 in pt["pins"] and i1 in pt["irqs"] and all(x in pt["errs"] for x in f5parts))
            if not ok_pool:
                flags.append("F3/F4/F5 pool mismatch")
            if not cells.get("F6", "").strip():
                flags.append("F6 empty")
        # 数值与条件
        nums = NUM_UNIT_RE.findall(b)
        has_cond = bool(COND_RE.search(b))
        if len(nums) < 3:
            flags.append("numeric tokens <3")
        if not has_cond:
            flags.append("no condition declaration")
        # CJK 计数一致性（R05 清单记录值）
        cjk_cur = len(re.findall(r"[\u4e00-\u9fff]", b))
        cjk_ok = abs(cjk_cur - int(cjk_m)) <= 2
        if not cjk_ok:
            flags.append(f"cjk drift {cjk_cur} vs {cjk_m}")
        pts = re.findall(r"^##\s+知识点\s+(\d+)：", b, flags=re.M)
        if [int(x) for x in pts] != list(range(1, 8)):
            flags.append("points != 1..7")
        if flags:
            contradictions.append({"rel": rel, "flags": flags})
        results.append({
            "rel": rel, "section": sec, "batch": batch, "mode": mode, "title": title,
            "cjk": cjk_cur, "numeric_tokens": len(nums), "has_condition": has_cond,
            "verified_at": str(fm.get("verified_at") or ""), "values_source": vs,
            "pkey": pkey, "topic": primary, "flags": flags,
        })
    summary = {
        "sampled_total": len(results),
        "unique_paths": len({x["rel"] for x in results}),
        "by_section": {s: sum(1 for x in results if x["section"] == s) for s in ["hardware", "software", "course", "chips", "reference", "quickstart"]},
        "by_batch_count": len({x["batch"] for x in results}),
        "numeric_pages": sum(1 for x in results if x["numeric_tokens"] >= 3),
        "condition_declared_pages": sum(1 for x in results if x["has_condition"]),
        "verified_at_pages": sum(1 for x in results if x["verified_at"] == "2026-12-16"),
        "values_source_pages": sum(1 for x in results if x["values_source"] in ("datasheet", "bench", "calculated")),
        "profile_pool_ok": sum(1 for x in results if not any("pool" in f for f in x["flags"])),
        "cjk_match_pages": sum(1 for x in results if not any("cjk drift" in f for f in x["flags"])),
        "confirmed_contradictions": len(contradictions),
        "contradictions": contradictions,
        "fixes_in_round": 0,
        "results": results,
    }
    Path("/tmp/opencode/r06_r05_old_values_review.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k not in ("results", "contradictions")}, ensure_ascii=False, indent=2))
    print("contradictions sample", contradictions[:5])


if __name__ == "__main__":
    main()
