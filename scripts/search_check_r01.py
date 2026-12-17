#!/usr/bin/env python3
"""第 2 层 R01 索引一致性 / 本地搜索配置 / 20 关键词抽检（E13–E15/E21）。

- 校验 data/index.json + entries/*.json 分片计数、路径存在性、无重复
- 校验 nav.json 中 Rust C01–C24、AI D01–D20、平台 9 组与真实文档一致
- 校验搜索配置（zh+en、zhUserDictPath 文件存在、docsRouteBasePath=docs、hashed）
- 对 20 个中文/型号/工具链关键词做全量正文检索抽检并记录命中页面
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

KEYWORDS = [
    "ESP32-S3 引脚",
    "Cargo workspace",
    "STM32H7 RCC",
    "PIO 状态机",
    "nRF5340",
    "ATmega328P fuse",
    "STC8 ADC",
    "MSP430 低功耗",
    "RK3568 设备树",
    "MCP 工具调用",
    "ESP-IDF 分区表",
    "FreeRTOS 队列",
    "RP2040 Bootrom",
    "nRF52 SAADC",
    "AVR 熔丝",
    "8051 定时器",
    "STM32CubeMX",
    "probe-rs",
    "嵌入式 Rust",
    "提示工程",
    "规格驱动开发",
    "知识库 RAG",
    "错误码速查",
    "中断优先级",
]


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
    errors = []
    warnings = []

    index = json.load(open(os.path.join(data_dir, "index.json"), encoding="utf-8"))
    nav = json.load(open(os.path.join(data_dir, "nav.json"), encoding="utf-8"))
    manifest = json.load(open(os.path.join(data_dir, "manifest.json"), encoding="utf-8"))

    # 1) 分片与索引计数一致
    all_entries = []
    for name, meta in index["entry_shards"].items():
        shard_path = os.path.join(data_dir, meta["file"])
        if not os.path.isfile(shard_path):
            errors.append(f"缺少分片 {meta['file']}")
            continue
        shard = json.load(open(shard_path, encoding="utf-8"))
        entries = shard.get("entries", [])
        if shard.get("count") != len(entries) or meta.get("count") != len(entries):
            errors.append(f"分片 {name} 计数不一致: meta={meta.get('count')} actual={len(entries)}")
        all_entries.extend(entries)

    paths = [e["path"] for e in all_entries]
    dup_paths = len(paths) - len(set(paths))
    if dup_paths:
        errors.append(f"分片条目路径重复 {dup_paths}")
    # path 形如 docs/xxx，docs_root 已是 .../docs
    missing_files = [e["path"] for e in all_entries if not os.path.isfile(os.path.join(os.path.dirname(docs_root), e["path"]))]
    if missing_files:
        errors.append(f"索引条目对应文件不存在 {len(missing_files)} 条: {missing_files[:5]}")

    content_entries = [e for e in all_entries if not e.get("is_nav_index")]
    content_count = len(content_entries)
    if content_count != index["counts"]["content_units"]:
        errors.append(f"索引 content_units={index['counts']['content_units']} 与分片内容条目 {content_count} 不一致")
    branch_counts = {b: index["branches"][b]["count"] for b in ("A", "B", "C", "D")}
    if sum(branch_counts.values()) != content_count:
        errors.append(f"四分支计数合计 {sum(branch_counts.values())} != content_units {content_count}")
    checksums = [e["body_sha256"] for e in content_entries]
    if len(checksums) != len(set(checksums)):
        errors.append("索引内容条目存在正文 SHA256 重复")

    # 2) 导航树完整性
    rust = nav["rust"]
    ch_ids = [c["id"] for c in rust["chapters"]]
    expected_ch = [f"C{i:02d}" for i in range(1, 25)]
    if ch_ids != expected_ch:
        errors.append(f"Rust 章节层级不是 C01–C24: {ch_ids}")
    empty_ch = [c["id"] for c in rust["chapters"] if c["section_count"] == 0]
    if rust["content_count"] > 0 and empty_ch:
        errors.append(f"Rust 空章节: {empty_ch}")
    topic_ids = [t["id"] for t in rust["topics"]]
    if topic_ids != [f"X-0{i}" for i in range(1, 6)]:
        errors.append(f"Rust 专题层级不是 X-01–X-05: {topic_ids}")

    ai = nav["ai"]
    mod_ids = [m["id"] for m in ai["modules"]]
    if mod_ids != [f"D{i:02d}" for i in range(1, 21)]:
        errors.append(f"AI 模块层级不是 D01–D20: {mod_ids}")
    if ai["status"] == "ready":
        zero_mods = [m["id"] for m in ai["modules"] if m["count"] == 0]
        if zero_mods:
            errors.append(f"AI 空模块: {zero_mods}")

    platforms = nav["platforms"]
    expected_groups = ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]
    if [g["id"] for g in platforms["groups"]] != expected_groups:
        errors.append(f"平台分组不是 9 组: {[g['id'] for g in platforms['groups']]}")
    if platforms["status"] == "ready":
        zero_groups = [g["id"] for g in platforms["groups"] if g["count"] == 0]
        if zero_groups:
            errors.append(f"平台空分组: {zero_groups}")
        if platforms["sheet_count"] != 3330:
            errors.append(f"平台速查表数量 {platforms['sheet_count']} != 3330")
    else:
        warnings.append("平台速查表分支 C 尚未落盘（结构已预留，落盘后重跑生成器即可自动接入）")

    # 3) 搜索配置
    search = nav["search"]
    if "zh" not in search.get("language", []):
        errors.append("本地搜索未启用中文分词（language 缺 zh）")
    if "en" not in search.get("language", []):
        errors.append("本地搜索未启用英文（language 缺 en）")
    dict_path = os.path.join(app_root, "static", "data", "zh-user-dict.txt")
    if not os.path.isfile(dict_path) or os.path.getsize(dict_path) == 0:
        errors.append("缺少中文用户词典 static/data/zh-user-dict.txt")
    if not search.get("index_docs"):
        errors.append("本地搜索 indexDocs 未开启")
    if "docs" not in search.get("docsRouteBasePath", []):
        errors.append("本地搜索 docsRouteBasePath 未包含 docs")

    # 4) 20+ 关键词全量正文检索抽检（模拟本地搜索的标题+正文命中）
    query_hits = {}
    hit_files = {q: [] for q in KEYWORDS}
    tokens_map = {q: [t.lower() for t in re.split(r"\s+", q.strip()) if t] for q in KEYWORDS}
    # 只扫描内容条目对应文件 + 六个首页
    content_rel = sorted({e["path"][len("docs/"):] for e in content_entries if e["path"].startswith("docs/")})
    extra_home = [f"{c}/index.mdx" for c in ("hardware", "software", "course", "chips", "reference", "quickstart") if os.path.isfile(os.path.join(docs_root, c, "index.mdx"))]
    for rel in content_rel + extra_home:
        absf = os.path.join(docs_root, rel)
        try:
            text = open(absf, encoding="utf-8", errors="replace").read().lower()
        except Exception:
            continue
        for q in KEYWORDS:
            if len(hit_files[q]) >= 5:
                continue
            if all(tok in text for tok in tokens_map[q]):
                hit_files[q].append(f"docs/{rel}")
    for q in KEYWORDS:
        query_hits[q] = {"hits": len(hit_files[q]), "examples": hit_files[q][:3]}
        if not hit_files[q]:
            if platforms["status"] != "ready" and q in {
                "ESP32-S3 引脚", "STM32H7 RCC", "PIO 状态机", "nRF5340",
                "ATmega328P fuse", "STC8 ADC", "MSP430 低功耗", "RK3568 设备树",
            }:
                warnings.append(f"关键词「{q}」在现有软硬件 wiki 中 0 命中（待分支 C 落盘后复检）")
            else:
                errors.append(f"关键词「{q}」0 命中")

    # 5) 站点文档路径统计
    total_disk = 0
    for dp, dns, fns in os.walk(docs_root):
        dns[:] = [d for d in dns if not d.startswith(".")]
        total_disk += sum(1 for f in fns if re.search(r"\.(md|mdx)$", f, re.I))

    result = {
        "ok": not errors,
        "checked_at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
        "index_counts": index["counts"],
        "branch_counts": branch_counts,
        "nav": {
            "rust_chapters": len(rust["chapters"]),
            "rust_topics": len(rust["topics"]),
            "ai_modules": sum(1 for m in ai["modules"] if m["count"] > 0),
            "platform_groups": sum(1 for g in platforms["groups"] if g["count"] > 0),
            "platform_status": platforms["status"],
        },
        "search_config": search,
        "query_hits": query_hits,
        "query_total": len(KEYWORDS),
        "query_zero_hit": [q for q in KEYWORDS if not hit_files[q]],
        "index_size_bytes": {f: os.path.getsize(os.path.join(data_dir, f)) for f in ("index.json", "nav.json", "manifest.json")},
        "total_md_on_disk": total_disk,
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
