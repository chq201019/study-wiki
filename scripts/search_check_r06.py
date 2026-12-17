#!/usr/bin/env python3
"""E14–E21 R06 索引一致性 / data↔static 同步 / 标签分面 / 本地搜索关键词抽检。

校验：
  - data/ 与 /opt/study-wiki/app/static/data/ 的 index/nav/manifest、9 分片、中文词典逐字节一致
  - 分片计数与 index/manifest 一致；路径存在；无重复路径/doc_id/标题/正文 SHA
  - 分轮（R01–R06）与累计计数与磁盘真实内容页数一致；R06 = A 6720 / B 820 / C 3330 / D 820
  - 逐条内容 SHA-256 与中文字符数 vs 最终落盘文件 0 条陈旧
  - nav.json：Rust C01–C24（累计 4920）+ 30 专题；AI D01–D20（R06 820）；平台 9 组（R01–R06 19980）
  - 标签分面 round/r06、branch、module、chapter、platform、sheet_type、R06 topic 可过滤
  - 本地搜索中文词典含 R06 术语；≥32 个 R06 关键词全站命中
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from collections import Counter

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
PLATFORMS = ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]
PLATFORM_PLAN = {"esp32": 450, "stm32": 700, "rp2040-rp2350": 250, "nrf": 250, "avr": 300,
                 "mcs51": 250, "msp430": 250, "linux-sbc": 500, "cross-platform": 380}
AI_PLAN_R06 = {"D01": 50, "D02": 50, "D03": 50, "D04": 50, "D05": 60, "D06": 220, "D07": 50,
               "D08": 20, "D09": 25, "D10": 20, "D11": 20, "D12": 20, "D13": 25, "D14": 25,
               "D15": 20, "D16": 20, "D17": 30, "D18": 25, "D19": 20, "D20": 20}
R06_TOPICS = ["topic/rtos", "topic/interrupt-priority", "topic/clock", "topic/testing", "topic/concurrency", "topic/scheduling"]
KEYWORDS = [
    "FreeRTOS", "Zephyr", "Embassy", "RTIC", "RT-Thread", "优先级继承", "优先级反转", "任务通知", "事件组",
    "栈溢出", "上下文切换", "Tickless", "SysTick", "NVIC 优先级分组", "中断优先级分组", "中断优先级",
    "ESP32 双核", "RP2040 双核", "nRF5340", "PREEMPT_RT", "cyclictest", "chrt", "看门狗", "中断延迟",
    "单元测试", "属性测试", "proptest", "mutation 测试", "flaky", "HIL 测试", "HIL", "测试覆盖率",
    "pytest", "cargo test", "断言", "测试夹具", "回归测试", "端到端测试", "模糊测试", "硬件在环",
]
R06_DICT_TERMS = [
    "FreeRTOS", "Zephyr", "Embassy", "RTIC", "RT-Thread", "Tickless", "SysTick", "上下文切换", "优先级继承",
    "优先级反转", "任务通知", "事件组", "互斥量", "信号量", "临界区", "看门狗", "独立看门狗", "窗口看门狗",
    "任务看门狗", "栈溢出", "中断优先级", "中断优先级分组", "抢占优先级", "子优先级", "中断延迟", "中断向量表",
    "NVIC", "PendSV", "双核", "核间通信", "绑核", "自旋锁", "内存屏障", "缓存一致性", "调度器", "抢占式调度",
    "时间片", "就绪队列", "空闲任务", "周期性任务", "单元测试", "集成测试", "属性测试", "变异测试", "覆盖率",
    "不稳定测试", "回归测试", "硬件在环", "测试夹具", "断言", "PREEMPT_RT", "实时调度", "调度策略", "中断亲和",
    "优先级", "看门狗复位", "RTOS", "Zephyr线程", "FreeRTOS任务", "测试金字塔", "端到端测试", "模糊测试",
    "任务状态", "上下文保存", "中断嵌套", "时钟树", "事件标志", "消息队列", "软件定时器", "互斥锁", "死锁",
]


def file_sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def count_disk(docs):
    a = b = c = d = 0
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        base = os.path.join(docs, col)
        for dp, dns, fns in os.walk(base):
            dns[:] = [x for x in dns if not x.startswith(".")]
            for f in fns:
                if f.startswith(".") or not EXT_RE.search(f):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                if top.startswith("r06-"):
                    a += 1
                    continue
                if f.startswith((".", "_")):
                    continue
                head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(6000)
                if re.search(r"(?m)^deepened_in:\s*第2层R06\s*$", head) or re.search(r"(?m)^round:\s*['\"]?R06['\"]?\s*$", head):
                    a += 1
    for dp, dns, fns in os.walk(os.path.join(docs, "software", "rust")):
        for f in fns:
            if f.startswith("r06-") and not f.startswith("index.") and EXT_RE.search(f):
                b += 1
    for dp, dns, fns in os.walk(os.path.join(docs, "cheatsheets", "platforms")):
        for f in fns:
            if f.startswith("r06-") and f.endswith(".md"):
                c += 1
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = [x for x in dns if not x.startswith((".", "_"))]
        for f in fns:
            if not EXT_RE.search(f) or f.startswith((".", "_")):
                continue
            if f.startswith("r06-"):
                d += 1
                continue
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(6000)
            if (re.search(r"(?m)^round:\s*['\"]?R06['\"]?\s*$", head) or "deepened_in_r06" in head
                    or "round/r06" in head or re.search(r"(?m)^deepened_in:\s*第2层R06\s*$", head)):
                d += 1
    return {"A": a, "B": b, "C": c, "D": d}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--app", default="/opt/study-wiki/app")
    ap.add_argument("--data", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    docs_root = os.path.abspath(args.docs)
    app_root = os.path.abspath(args.app)
    data_dir = os.path.abspath(args.data)
    app_data_dir = os.path.join(app_root, "static", "data")
    errors, warnings = [], []
    index = json.load(open(os.path.join(data_dir, "index.json"), encoding="utf-8"))
    nav = json.load(open(os.path.join(data_dir, "nav.json"), encoding="utf-8"))
    manifest = json.load(open(os.path.join(data_dir, "manifest.json"), encoding="utf-8"))

    if index.get("round") != "R06" or manifest.get("round") != "R06" or nav.get("round") != "R06":
        errors.append(f"round 标记不是 R06: index={index.get('round')} nav={nav.get('round')} manifest={manifest.get('round')}")
    if index.get("rounds") != ["R01", "R02", "R03", "R04", "R05", "R06"]:
        errors.append(f"index.rounds 异常: {index.get('rounds')}")
    if manifest.get("validator_version") != "r06-structure-v1":
        errors.append(f"manifest.validator_version={manifest.get('validator_version')} != r06-structure-v1")

    all_entries = []
    shard_report = {}
    for name, meta in index["entry_shards"].items():
        p = os.path.join(data_dir, meta["file"])
        if not os.path.isfile(p):
            errors.append(f"缺少分片 {meta['file']}")
            continue
        shard = json.load(open(p, encoding="utf-8"))
        entries = shard.get("entries", [])
        if shard.get("count") != len(entries) or meta.get("count") != len(entries):
            errors.append(f"分片 {name} 计数不一致: meta={meta.get('count')} shard={shard.get('count')} actual={len(entries)}")
        all_entries.extend(entries)
        shard_report[name] = {"entries": len(entries), "bytes": meta.get("bytes"), "shard_round": shard.get("round")}
    expected_shards = ["hardware", "software", "course", "chips", "reference", "quickstart", "rust", "ai-coding", "platforms"]
    if sorted(index["entry_shards"].keys()) != sorted(expected_shards):
        errors.append(f"分片集合异常: {sorted(index['entry_shards'].keys())}")
    paths = [e["path"] for e in all_entries]
    if len(paths) != len(set(paths)):
        errors.append("分片条目路径重复")
    docids = [e["doc_id"] for e in all_entries]
    if len(docids) != len(set(docids)):
        errors.append("分片 doc_id 重复")
    missing_files = [e["path"] for e in all_entries if not os.path.isfile(os.path.join(os.path.dirname(docs_root), e["path"]))]
    if missing_files:
        errors.append(f"索引条目对应文件不存在 {len(missing_files)} 条: {missing_files[:5]}")
    content_entries = [e for e in all_entries if not e.get("is_nav_index")]
    if len(content_entries) != index["counts"]["content_units"]:
        errors.append(f"content_units={index['counts']['content_units']} 与内容分片 {len(content_entries)} 不一致")
    sha_c = Counter(e["body_sha256"] for e in content_entries)
    dup_sha = [h for h, n in sha_c.items() if n > 1]
    if dup_sha:
        errors.append(f"内容条目正文 SHA256 重复 {len(dup_sha)} 组")
    title_c = Counter(e["title"] for e in content_entries)
    dup_title = [t for t, n in title_c.items() if n > 1]
    if dup_title:
        errors.append(f"内容条目标题重复 {len(dup_title)} 组: {dup_title[:3]}")
    for b in "ABCD":
        cnt = sum(1 for e in content_entries if e["branch"] == b)
        if cnt != index["branches"][b]["count"] or cnt != manifest["branch_status"][b]["count"]:
            errors.append(f"分支 {b} 计数不一致: entries={cnt} index={index['branches'][b]['count']} manifest={manifest['branch_status'][b]['count']}")

    # 逐条 SHA 与中文字符数 vs 最终落盘文件（0 陈旧）
    stale_sha, stale_cjk = [], []
    cjk_re = re.compile(r"[\u4e00-\u9fff]")
    texts = {}
    for e in content_entries:
        p = os.path.join(os.path.dirname(docs_root), e["path"])
        try:
            text = open(p, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        texts[p] = text
        m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
        if not m:
            continue
        body = text[m.end():]
        if hashlib.sha256(body.encode("utf-8")).hexdigest() != e["body_sha256"]:
            stale_sha.append(e["path"])
        if len(cjk_re.findall(body)) != e.get("cjk_chars"):
            stale_cjk.append(e["path"])
    if stale_sha:
        errors.append(f"索引正文 SHA 与最终落盘不一致 {len(stale_sha)} 条: {stale_sha[:5]}")
    if stale_cjk:
        errors.append(f"索引中文字符数与最终落盘不一致 {len(stale_cjk)} 条: {stale_cjk[:5]}")

    disk = count_disk(docs_root)
    expected_disk = {"A": 6720, "B": 820, "C": 3330, "D": 820}
    for b in "ABCD":
        if disk[b] != expected_disk[b]:
            errors.append(f"磁盘 R06 {b} 页数 {disk[b]} != {expected_disk[b]}")
    by_round = index["by_round"]["R06"]
    for b in "ABCD":
        if disk[b] != by_round[b]:
            errors.append(f"磁盘 R06 {b} 页数 {disk[b]} != index.by_round.R06.{b} {by_round[b]}")
        if disk[b] != manifest["branch_status"][b]["r06"]:
            errors.append(f"磁盘 R06 {b} 页数 {disk[b]} != manifest.branch_status.{b}.r06")
    entry_r06 = Counter(e["branch"] for e in content_entries if "R06" in e.get("rounds", [e.get("round")]))
    for b in "ABCD":
        if entry_r06[b] != disk[b]:
            errors.append(f"索引 R06 条目 {b}={entry_r06[b]} != 磁盘 {disk[b]}")
    if index["counts"]["content_units_r06_actual"] != sum(disk.values()):
        errors.append("index.counts.content_units_r06_actual 与磁盘 R06 合计不一致")
    if sum(disk.values()) != by_round["content_units"]:
        errors.append("by_round.R06.content_units 与四分支合计不一致")

    rust = nav["rust"]
    ch_ids = [c["id"] for c in rust["chapters"]]
    if ch_ids != [f"C{i:02d}" for i in range(1, 25)]:
        errors.append(f"Rust 章节层级不是 C01–C24: {ch_ids}")
    if rust["content_count"] != 4920:
        errors.append(f"Rust 累计内容节数 {rust['content_count']} != 4920")
    exp_ch = {"C11": 40, "C12": 40}
    for i in range(13, 25):
        exp_ch[f"C{i:02d}"] = 25
    for c in rust["chapters"]:
        if c["r06_count"] != exp_ch.get(c["id"], 0):
            errors.append(f"Rust {c['id']} r06_count={c['r06_count']} != {exp_ch.get(c['id'], 0)}")
        if c["section_count"] != c["r01_count"] + c["r02_count"] + c["r03_count"] + c["r04_count"] + c["r05_count"] + c["r06_count"]:
            errors.append(f"Rust {c['id']} section_count != r01+...+r06")
        if c["section_count"] == 0:
            errors.append(f"Rust 空章节 {c['id']}")
    if sum(c["section_count"] for c in rust["chapters"]) != 3030:
        errors.append("Rust 24 章节数合计不是 3030")
    topics = rust["topics"]
    if len(topics) != 30:
        errors.append(f"Rust 专题条目数 {len(topics)} != 30（R01–R06 各 5）")
    else:
        tmap = {(t["round"], t["dir"]): t["section_count"] for t in topics}
        exp_t = {("R06", "r06-labs"): 130, ("R06", "r06-errors"): 100, ("R06", "r06-api"): 80,
                 ("R06", "r06-exercises"): 70, ("R06", "r06-toolchain"): 60}
        for k, v in exp_t.items():
            if tmap.get(k) != v:
                errors.append(f"Rust 专题 {k} 节数 {tmap.get(k)} != {v}")
        r06_t = sum(t["section_count"] for t in topics if t["round"] == "R06")
        if r06_t != 440:
            errors.append(f"Rust R06 专题节数合计 {r06_t} != 440")
    if sum(t["section_count"] for t in topics) != 1890:
        errors.append("Rust 专题节数累计不是 1890")

    ai = nav["ai"]
    mod_ids = [m["id"] for m in ai["modules"]]
    if mod_ids != [f"D{i:02d}" for i in range(1, 21)]:
        errors.append(f"AI 模块层级不是 D01–D20: {mod_ids}")
    if ai["content_count"] != sum(m["count"] for m in ai["modules"]):
        errors.append(f"AI 内容页计数异常: content_count={ai['content_count']} sum={sum(m['count'] for m in ai['modules'])}")
    for rd in ("R01", "R02", "R03", "R04", "R05", "R06"):
        s = sum(m[f"{rd.lower()}_count"] for m in ai["modules"])
        if s != 820:
            errors.append(f"AI nav {rd} 计数合计 {s} != 820")
    for m in ai["modules"]:
        if m["r06_count"] != AI_PLAN_R06.get(m["id"], 0):
            errors.append(f"AI {m['id']} r06_count={m['r06_count']} != {AI_PLAN_R06.get(m['id'], 0)}")
    if sum(m["r06_count"] for m in ai["modules"]) != disk["D"]:
        errors.append(f"AI nav r06_count 合计 {sum(m['r06_count'] for m in ai['modules'])} != 磁盘 {disk['D']}")
    zero_mods = [m["id"] for m in ai["modules"] if m["count"] == 0]
    if zero_mods:
        errors.append(f"AI 空模块: {zero_mods}")

    platforms = nav["platforms"]
    if [g["id"] for g in platforms["groups"]] != PLATFORMS:
        errors.append("平台分组不是 9 组")
    for g in platforms["groups"]:
        exp = PLATFORM_PLAN[g["id"]]
        for rd in ("R01", "R02", "R03", "R04", "R05", "R06"):
            if g[f"{rd.lower()}_count"] != exp:
                errors.append(f"平台组 {g['id']} {rd} 计数 {g[f'{rd.lower()}_count']} != {exp}")
        if g["count"] != exp * 6:
            errors.append(f"平台组 {g['id']} 累计 {g['count']} != {exp * 6}")
    if sum(g["r06_count"] for g in platforms["groups"]) != 3330 or platforms["sheet_count"] != 19980:
        errors.append("平台速查表 R06 合计不是 3330 或累计不是 19980")

    filters = index["tags"]["filters"]
    for key, expected in (("round", [f"round/r0{i}" for i in range(1, 7)]),
                          ("branch", ["branch/a", "branch/b", "branch/c", "branch/d"]),
                          ("topic", ["topic/gpio", "topic/interrupt", "topic/timer", "topic/i2c", "topic/spi", "topic/uart", "topic/can"] + R06_TOPICS)):
        for v in expected:
            if v not in filters.get(key, []):
                errors.append(f"标签分面 filters.{key} 缺少 {v}")
    for key in ("module", "chapter", "platform", "sheet_type"):
        if not filters.get(key):
            errors.append(f"标签分面 filters.{key} 为空")
    if len(filters.get("module", [])) < 20 or len(filters.get("chapter", [])) < 24 or len(filters.get("platform", [])) < 9:
        errors.append("标签分面 module/chapter/platform 数量不足")
    tag_counts = index["tags"]["counts"]
    for t in [f"round/r0{i}" for i in range(1, 7)] + ["branch/a", "branch/b", "branch/c", "branch/d"] + R06_TOPICS:
        if tag_counts.get(t, 0) <= 0:
            errors.append(f"索引标签计数缺少 {t} 或为 0")
    r06_tagged = sum(1 for e in content_entries if "round/r06" in [str(t).lower() for t in e.get("tags", [])])
    if r06_tagged != sum(disk.values()):
        errors.append(f"带 round/r06 标签的条目 {r06_tagged} != 磁盘 R06 页数 {sum(disk.values())}")
    topic_hits = {}
    for tt in R06_TOPICS:
        n = sum(1 for e in content_entries if tt in e.get("tags", []))
        topic_hits[tt] = n
        if n < 100:
            errors.append(f"R06 主题标签 {tt} 命中条目过少: {n}")

    sync_rels = ["index.json", "nav.json", "manifest.json", "zh-user-dict.txt"] + [m["file"] for m in index["entry_shards"].values()]
    mismatch = []
    for rel in sync_rels:
        a, b = os.path.join(data_dir, rel), os.path.join(app_data_dir, rel)
        if not os.path.isfile(a) or not os.path.isfile(b):
            mismatch.append({"file": rel, "reason": "missing"})
        elif file_sha(a) != file_sha(b) or os.path.getsize(a) != os.path.getsize(b):
            mismatch.append({"file": rel, "reason": "content_diff"})
    if mismatch:
        errors.append(f"data/ 与 static/data/ 不一致: {mismatch[:5]}")

    dict_path = os.path.join(app_data_dir, "zh-user-dict.txt")
    dict_words = set()
    if os.path.isfile(dict_path):
        for line in open(dict_path, encoding="utf-8"):
            if line.strip():
                dict_words.add(line.split()[0])
    missing_dict = [t for t in R06_DICT_TERMS if t not in dict_words]
    if missing_dict:
        errors.append(f"中文词典缺少 R06 术语: {missing_dict}")
    if len(dict_words) < 460:
        errors.append(f"中文词典词条数 {len(dict_words)} < 460")
    kw_hits = {}
    for kw in KEYWORDS:
        hits = [p for p, t in texts.items() if kw in t]
        rels = [os.path.relpath(p, docs_root) for p in hits]
        r06_rels = [r for r in rels if "r06" in r]
        kw_hits[kw] = {"count": len(hits), "r06_hit_count": len(r06_rels), "samples": (r06_rels[:2] or rels[:2])}
        if not hits:
            errors.append(f"搜索关键词零命中: {kw}")
    if len(kw_hits) < 32:
        errors.append(f"关键词抽检数量 {len(kw_hits)} < 32")
    r06_related = sum(1 for v in kw_hits.values() if v.get("r06_hit_count", 0) > 0)
    if r06_related < 32:
        warnings.append(f"仅 {r06_related} 个关键词在 R06 路径命中")
    if index.get("generation", {}).get("seconds", 0) > 900:
        warnings.append(f"索引生成耗时偏高: {index['generation'].get('seconds')}s")
    largest = max(shard_report.items(), key=lambda kv: kv[1]["bytes"] or 0) if shard_report else ("", {})
    perf = {
        "index_bytes": os.path.getsize(os.path.join(data_dir, "index.json")),
        "nav_bytes": os.path.getsize(os.path.join(data_dir, "nav.json")),
        "manifest_bytes": os.path.getsize(os.path.join(data_dir, "manifest.json")),
        "generation_seconds": index.get("generation", {}).get("seconds"),
        "shard_sizes": {k: {"entries": v["entries"], "bytes": v["bytes"]} for k, v in shard_report.items()},
        "largest_shard": {"name": largest[0], "bytes": largest[1].get("bytes")},
    }
    result = {
        "ok": not errors,
        "checked_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "docs_root": docs_root, "data_dir": data_dir, "app_data_dir": app_data_dir,
        "counts": {"content_units_cumulative": len(content_entries), "disk_r06": disk, "r06_total": sum(disk.values()),
                   "by_round": index["by_round"]},
        "sync": {"files_checked": len(sync_rels), "mismatches": mismatch},
        "tags": {"r06_tagged_entries": r06_tagged, "topic_counts": topic_hits},
        "keywords": {"count": len(kw_hits), "zero_hits": [k for k, v in kw_hits.items() if v["count"] == 0],
                     "r06_related": r06_related, "hits": kw_hits},
        "dictionary": {"terms": len(dict_words), "bytes": os.path.getsize(dict_path) if os.path.isfile(dict_path) else 0,
                       "missing_r06_terms": missing_dict},
        "performance": perf, "stale_entries": len(stale_sha) + len(stale_cjk),
        "errors": errors, "warnings": warnings,
    }
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
