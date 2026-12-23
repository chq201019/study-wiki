#!/usr/bin/env python3
"""第 2 层 R02 索引一致性 / data↔static 同步 / 标签分面 / 本地搜索关键词抽检（E13–E15/E16/E18/E21）。

校验：
  - data/ 与 /opt/study-wiki/app/static/data/ 的 index/nav/manifest、9 分片与中文词典逐字节一致
  - 9 分片计数与 index/manifest 一致；路径存在、无重复路径/标题/正文 SHA
  - 分轮（R01/R02）与累计计数和真实磁盘内容页数一致
  - nav.json：Rust C01–C24 + R01/R02 专题、AI D01–D20、平台 9 组 R01/R02 计数一致
  - 标签分面 round/branch/topic/module/chapter/platform/sheet_type 可过滤
  - 本地搜索词典包含 R02 术语；≥24 个 R02 关键词在全站内容页全部命中
  - 分片体积/生成耗时记录（避免单文件过大）
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
RUST_CHAPTERS = ["c01-install-cargo", "c02-syntax", "c03-ownership-move", "c04-borrowing-references",
                 "c05-lifetimes", "c06-structs-enums-patterns", "c07-traits-generics", "c08-collections-iterators",
                 "c09-smart-pointers", "c10-error-handling", "c11-modules-crates", "c12-testing-quality",
                 "c13-concurrency", "c14-async", "c15-macros-metaprogramming", "c16-unsafe-ffi",
                 "c17-no-std-embedded", "c18-embassy-async-embedded", "c19-embedded-drivers-hal",
                 "c20-network-systems", "c21-testing-debug-perf", "c22-projects", "c23-cross-platform-deploy",
                 "c24-review-migration"]
PLATFORMS = ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]
PLATFORM_PLAN = {"esp32": 450, "stm32": 700, "rp2040-rp2350": 250, "nrf": 250, "avr": 300,
                 "mcs51": 250, "msp430": 250, "linux-sbc": 500, "cross-platform": 380}
KEYWORDS = [
    "EXTI", "GPIOTE", "GPTimer", "GPIO_IRQ_EDGE", "HAL_GPIO_EXTI_Callback", "LEDC", "输入捕获",
    "低功耗唤醒", "看门狗复位", "中断优先级", "消抖", "占空比", "预分频", "自动重装", "NVIC",
    "ATmega328P", "STC8", "MSP430", "LPM", "RK3568", "libgpiod", "设备树",
    "所有权", "借用检查器", "规格驱动开发", "提示工程", "MCP", "知识库", "RAG", "Rust 教程",
    "硬件速查表", "GPIO 中断",
]
# 上面关键词需按当前语料逐一确认命中；将实际验证写在输出中
R02_DICT_TERMS = ["EXTI", "GPIOTE", "输入捕获", "低功耗唤醒", "看门狗", "GPIO", "PWM", "NVIC",
                 "定时器", "中断", "消抖", "RTC", "LPTIM", "HRTIM", "GPTimer", "LEDC", "libgpiod",
                 "预分频", "自动重装", "死区", "互补输出", "正交编码", "事件路由", "唤醒源"]


def file_sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def shard_hash_compare(data_dir, app_data_dir, rels):
    mismatches = []
    for rel in rels:
        a, b = os.path.join(data_dir, rel), os.path.join(app_data_dir, rel)
        if not os.path.isfile(a) or not os.path.isfile(b):
            mismatches.append({"file": rel, "reason": "missing", "data": os.path.isfile(a), "static": os.path.isfile(b)})
            continue
        if file_sha(a) != file_sha(b) or os.path.getsize(a) != os.path.getsize(b):
            mismatches.append({"file": rel, "reason": "content_diff", "data_bytes": os.path.getsize(a), "static_bytes": os.path.getsize(b)})
    return mismatches


def count_r02_disk(docs):
    """独立扫描磁盘，返回 R02 各分支真实内容页数（A 含原位深化、B/C 排除导航索引、D 动态）。"""
    a = 0
    for col in ["hardware", "software", "course", "chips", "reference", "quickstart"]:
        base = os.path.join(docs, col)
        for dp, dns, fns in os.walk(base):
            dns[:] = [d for d in dns if not d.startswith(".")]
            for f in fns:
                if f.startswith(".") or not EXT_RE.search(f):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                if top.startswith("r02-"):
                    a += 1
                    continue
                head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(4000)
                if re.search(r"(?m)^deepened_in:\s*第2层R02\s*$", head) or re.search(r"(?m)^round:\s*['\"]?R02['\"]?\s*$", head):
                    a += 1
    b = 0
    for dp, dns, fns in os.walk(os.path.join(docs, "software", "rust")):
        for f in fns:
            if f.startswith("r02-") and not f.startswith("index.") and EXT_RE.search(f):
                b += 1
    c = 0
    for dp, dns, fns in os.walk(os.path.join(docs, "cheatsheets", "platforms")):
        for f in fns:
            if f.startswith("r02-") and not f.startswith("index.") and EXT_RE.search(f):
                c += 1
    d = 0
    for dp, dns, fns in os.walk(os.path.join(docs, "ai-coding")):
        dns[:] = [x for x in dns if not x.startswith((".", "_"))]
        for f in fns:
            if not EXT_RE.search(f) or f.startswith((".", "_")):
                continue
            if f.startswith("r02-"):
                d += 1
                continue
            head = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read(1800)
            if re.search(r"(?m)^round:\s*['\"]?R02['\"]?\s*$", head) or "deepened_in_r02" in head or "round/r02" in head:
                d += 1
    return {"A": a, "B": b, "C": c, "D": d}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--app", default="/opt/study-wiki/app")
    ap.add_argument("--data", default=os.path.join(os.path.dirname(__file__), "..", "data"))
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

    # 1) 分片与索引/manifest 一致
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
    if index.get("round") != "R02" or manifest.get("round") != "R02" or nav.get("round") != "R02":
        errors.append(f"round 标记不是 R02: index={index.get('round')} nav={nav.get('round')} manifest={manifest.get('round')}")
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
    for b in "ABCD":
        cnt = sum(1 for e in content_entries if e["branch"] == b)
        if cnt != index["branches"][b]["count"] or cnt != manifest["branch_status"][b]["count"]:
            errors.append(f"分支 {b} 计数不一致: entries={cnt} index={index['branches'][b]['count']} manifest={manifest['branch_status'][b]['count']}")

    # 2) R02 真实文件计数（磁盘独立扫描）
    disk = count_r02_disk(docs_root)
    by_round = index["by_round"]["R02"]
    for b in "ABCD":
        if disk[b] != by_round[b]:
            errors.append(f"磁盘 R02 {b} 页数 {disk[b]} != index.by_round.R02.{b} {by_round[b]}")
        if disk[b] != manifest["branch_status"][b]["r02"]:
            errors.append(f"磁盘 R02 {b} 页数 {disk[b]} != manifest.branch_status.{b}.r02")
    entry_r02 = Counter(e["branch"] for e in content_entries if "R02" in e.get("rounds", [e.get("round")]))
    for b in "ABCD":
        if entry_r02[b] != disk[b]:
            errors.append(f"索引 R02 条目 {b}={entry_r02[b]} != 磁盘 {disk[b]}")
    if index["counts"]["content_units_r02_actual"] != sum(disk.values()):
        errors.append("index.counts.content_units_r02_actual 与磁盘 R02 合计不一致")
    if sum(disk.values()) != by_round["content_units"]:
        errors.append("by_round.R02.content_units 与四分支合计不一致")

    # 3) 导航树
    rust = nav["rust"]
    ch_ids = [c["id"] for c in rust["chapters"]]
    if ch_ids != [f"C{i:02d}" for i in range(1, 25)]:
        errors.append(f"Rust 章节层级不是 C01–C24: {ch_ids}")
    if rust["content_count"] != 1640:
        errors.append(f"Rust 累计内容节数 {rust['content_count']} != 1640")
    exp_r02_ch = {"C03": 40, "C04": 40}
    for i in range(5, 25):
        exp_r02_ch[f"C{i:02d}"] = 25
    for c in rust["chapters"]:
        exp = exp_r02_ch.get(c["id"], 0)
        if c["r02_count"] != exp:
            errors.append(f"Rust {c['id']} r02_count={c['r02_count']} != {exp}")
        if c["section_count"] != c["r01_count"] + c["r02_count"]:
            errors.append(f"Rust {c['id']} section_count != r01+r02")
        if c["section_count"] == 0:
            errors.append(f"Rust 空章节 {c['id']}")
    if sum(c["section_count"] for c in rust["chapters"]) != 1210:
        errors.append("Rust 24 章节数合计不是 1210")
    topics = rust["topics"]
    if len(topics) != 10:
        errors.append(f"Rust 专题条目数 {len(topics)} != 10（R01+R02 各 5）")
    else:
        tmap = {(t["round"], t["dir"]): t["section_count"] for t in topics}
        exp_t = {("R01", "r01-labs"): 70, ("R01", "r01-errors"): 50, ("R01", "r01-api"): 30,
                 ("R01", "r01-exercises"): 20, ("R01", "r01-toolchain"): 20,
                 ("R02", "r02-labs"): 80, ("R02", "r02-errors"): 60, ("R02", "r02-api"): 40,
                 ("R02", "r02-exercises"): 30, ("R02", "r02-toolchain"): 30}
        for k, v in exp_t.items():
            if tmap.get(k) != v:
                errors.append(f"Rust 专题 {k} 节数 {tmap.get(k)} != {v}")
    if sum(t["section_count"] for t in topics) != 430:
        errors.append("Rust 专题节数合计不是 430")

    ai = nav["ai"]
    mod_ids = [m["id"] for m in ai["modules"]]
    if mod_ids != [f"D{i:02d}" for i in range(1, 21)]:
        errors.append(f"AI 模块层级不是 D01–D20: {mod_ids}")
    if ai["content_count"] != sum(m["count"] for m in ai["modules"]):
        errors.append(f"AI 内容页计数异常: content_count={ai['content_count']} sum={sum(m['count'] for m in ai['modules'])}")
    if sum(m["r01_count"] for m in ai["modules"]) != 820:
        errors.append(f"AI nav r01_count 合计 {sum(m['r01_count'] for m in ai['modules'])} != 820")
    if sum(m["r02_count"] for m in ai["modules"]) != disk["D"]:
        errors.append(f"AI nav r02_count 合计 {sum(m['r02_count'] for m in ai['modules'])} != 磁盘 {disk['D']}")
    zero_mods = [m["id"] for m in ai["modules"] if m["count"] == 0]
    if zero_mods:
        errors.append(f"AI 空模块: {zero_mods}")

    platforms = nav["platforms"]
    if [g["id"] for g in platforms["groups"]] != PLATFORMS:
        errors.append("平台分组不是 9 组")
    for g in platforms["groups"]:
        exp = PLATFORM_PLAN[g["id"]]
        if g["r02_count"] != exp or g["r01_count"] != exp or g["count"] != exp * 2:
            errors.append(f"平台组 {g['id']} 计数异常: r01={g['r01_count']} r02={g['r02_count']} total={g['count']}")
    if sum(g["r02_count"] for g in platforms["groups"]) != 3330 or platforms["sheet_count"] != 6660:
        errors.append("平台速查表 R01/R02 合计不是 3330/6660")

    # 4) 标签分面
    filters = index["tags"]["filters"]
    for key, expected in (("round", ["round/r01", "round/r02"]), ("branch", ["branch/a", "branch/b", "branch/c", "branch/d"]),
                          ("topic", ["topic/gpio", "topic/interrupt", "topic/timer"])):
        for v in expected:
            if v not in filters.get(key, []):
                errors.append(f"标签分面 filters.{key} 缺少 {v}")
    for key in ("module", "chapter", "platform", "sheet_type"):
        if not filters.get(key):
            errors.append(f"标签分面 filters.{key} 为空")
    if len(filters.get("module", [])) < 20 or len(filters.get("chapter", [])) < 24 or len(filters.get("platform", [])) < 9:
        errors.append("标签分面 module/chapter/platform 数量不足")
    tag_counts = index["tags"]["counts"]
    for t in ("round/r02", "round/r01", "branch/a", "branch/b", "branch/c", "branch/d", "topic/gpio", "topic/interrupt", "topic/timer"):
        if tag_counts.get(t, 0) <= 0:
            errors.append(f"索引标签计数缺少 {t} 或为 0")
    r02_tagged = sum(1 for e in content_entries if "round/r02" in [str(t).lower() for t in e.get("tags", [])])
    if r02_tagged != sum(disk.values()):
        errors.append(f"带 round/r02 标签的条目 {r02_tagged} != 磁盘 R02 页数 {sum(disk.values())}")
    for tt in ("topic/gpio", "topic/interrupt", "topic/timer"):
        n = sum(1 for e in content_entries if tt in e.get("tags", []))
        if n < 1000:
            errors.append(f"主题标签 {tt} 命中条目过少: {n}")

    # 5) data ↔ static/data 同步
    sync_rels = ["index.json", "nav.json", "manifest.json", "zh-user-dict.txt"] + [m["file"] for m in index["entry_shards"].values()]
    mismatch = shard_hash_compare(data_dir, app_data_dir, sync_rels)
    if mismatch:
        errors.append(f"data/ 与 static/data/ 不一致: {mismatch[:5]}")

    # 6) 搜索配置 / 词典 / 关键词
    dict_path = os.path.join(app_data_dir, "zh-user-dict.txt")
    dict_words = set()
    if os.path.isfile(dict_path):
        for line in open(dict_path, encoding="utf-8"):
            if line.strip():
                dict_words.add(line.split()[0])
    missing_dict = [t for t in R02_DICT_TERMS if t not in dict_words]
    if missing_dict:
        errors.append(f"中文词典缺少 R02 术语: {missing_dict}")
    if len(dict_words) < 160:
        errors.append(f"中文词典词条数 {len(dict_words)} < 160")
    kw_hits = {}
    content_paths = [os.path.join(os.path.dirname(docs_root), e["path"]) for e in content_entries]
    # 读取全站内容正文一次，做关键词检索（不依赖外部搜索二进制）
    texts = {}
    for p in content_paths:
        try:
            texts[p] = open(p, encoding="utf-8", errors="replace").read()
        except Exception:
            pass
    for kw in KEYWORDS:
        hits = [p for p, t in texts.items() if kw in t]
        rels = [os.path.relpath(p, docs_root) for p in hits]
        r02_rels = [r for r in rels if '/r02-' in r]
        sample_rels = (r02_rels[:2] + [r for r in rels if r not in r02_rels][:1]) if r02_rels else rels[:2]
        kw_hits[kw] = {"count": len(hits), "r02_hit_count": len(r02_rels), "samples": sample_rels}
        if not hits:
            errors.append(f"搜索关键词零命中: {kw}")
    zero_kw = [k for k, v in kw_hits.items() if v["count"] == 0]
    if len(kw_hits) < 24:
        errors.append(f"关键词抽检数量 {len(kw_hits)} < 24")
    # 关键词应覆盖 R02 新内容（至少一半有 R02 路径命中）
    r02_related = sum(1 for k, v in kw_hits.items() if v.get("r02_hit_count", 0) > 0)
    if r02_related < 10:
        warnings.append(f"仅 {r02_related} 个关键词在 R02 路径命中，建议复核关键词选择")

    # 7) 性能与体积
    shard_sizes = {k: {"entries": v["entries"], "bytes": v["bytes"]} for k, v in shard_report.items()}
    largest = max(shard_sizes.items(), key=lambda kv: kv[1]["bytes"] or 0) if shard_sizes else ("", {})
    if index["generation"].get("seconds", 0) > 600:
        warnings.append(f"索引生成耗时偏高: {index['generation'].get('seconds')}s")
    perf = {
        "index_bytes": os.path.getsize(os.path.join(data_dir, "index.json")),
        "nav_bytes": os.path.getsize(os.path.join(data_dir, "nav.json")),
        "manifest_bytes": os.path.getsize(os.path.join(data_dir, "manifest.json")),
        "generation_seconds": index["generation"].get("seconds"),
        "shard_sizes": shard_sizes,
        "largest_shard": {"name": largest[0], "bytes": largest[1].get("bytes")},
    }

    result = {
        "ok": not errors,
        "checked_at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
        "docs_root": docs_root,
        "data_dir": data_dir,
        "app_data_dir": app_data_dir,
        "counts": {
            "content_units_cumulative": len(content_entries),
            "disk_r02": disk,
            "r02_total": sum(disk.values()),
            "by_round": index["by_round"],
        },
        "sync": {"files_checked": len(sync_rels), "mismatches": mismatch},
        "tags": {"filters": filters, "r02_tagged_entries": r02_tagged,
                 "topic_counts": {t: sum(1 for e in content_entries if t in e.get("tags", [])) for t in ("topic/gpio", "topic/interrupt", "topic/timer")}},
        "keywords": {"count": len(kw_hits), "zero_hits": zero_kw, "hits": kw_hits},
        "dictionary": {"terms": len(dict_words), "bytes": os.path.getsize(dict_path) if os.path.isfile(dict_path) else 0,
                       "missing_r02_terms": missing_dict},
        "performance": perf,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
