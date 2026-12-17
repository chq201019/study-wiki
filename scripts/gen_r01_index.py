#!/usr/bin/env python3
"""第 2 层 R01 站点索引 / 导航 / manifest 生成器（不硬编码数量，按真实文档动态推导）。

用法:
  python3 tools/gen_r01_index.py --docs /opt/study-wiki/app/docs --out data

输出:
  <out>/index.json           全站索引概览（真实计数、分支/章节/模块/平台树、分片清单、去重结果）
  <out>/nav.json             导航树（六栏目、Rust C01–C24、AI D01–D20、平台 9 组）
  <out>/manifest.json        构建/发布用 manifest（round=R01、页面数、校验版本、生成时间）
  <out>/entries/<name>.json  条目分片（按栏目/rust/ai-coding/platforms 懒加载，避免单文件过大）
  <out>/nine-subjects-baseline.json  九科目录快照（零改动校验基线）
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import time
from collections import Counter, defaultdict

import yaml

SCHEMA_VERSION = 3
ROUND = "R01"
LAYER = 2

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

A_COLUMNS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
A_PREFIX = {
    "hardware": "HW",
    "software": "SW",
    "course": "CR",
    "chips": "CH",
    "reference": "RF",
    "quickstart": "QS",
}
A_BATCH_LABELS = {
    "HW-01": "开发板图鉴与选型入门",
    "HW-02": "芯片与最小系统认知",
    "HW-03": "电源、电池、BMS 与上电时序基础",
    "HW-04": "传感器与测量入门",
    "HW-05": "电机、执行器、继电器与驱动入门",
    "HW-06": "通信接口与总线硬件基础",
    "HW-07": "无线/RF/天线/NFC/GNSS 入门",
    "HW-08": "显示/音频/摄像头/存储硬件基础",
    "HW-09": "PCB/焊接/DFM/EMC/热设计入门",
    "HW-10": "调试与 trace、嵌入式 Linux 硬件基础与首件案例",
    "SW-01": "C/C++/Python 基础与工具链入门",
    "SW-02": "Rust 基础与 Cargo 工程化",
    "SW-03": "算法与数据结构、编码规范与调试入门",
    "SW-04": "系统与网络编程、Linux 用户态基础",
    "SW-05": "编译链接、CMake/Make、Git 与工程化",
    "SW-06": "RTOS/并发/驱动/固件架构入门",
    "SW-07": "测试/CI/调试/性能/可观测性入门",
    "SW-08": "协议栈与安全启动基础",
    "SW-09": "上位机/GUI/Qt/LVGL、IoT 平台与数据管道",
    "CR-01": "l0–l7 既有八级课程逐级深化",
    "CR-02": "课程总览与能力地图深化",
    "CR-03": "l0–l7 导学与衔接",
    "CR-04": "嵌入式全栈学习路线",
    "CR-05": "硬件设计学习路线",
    "CR-06": "Rust 系统与嵌入式学习路线",
    "CR-07": "Linux 驱动学习路线",
    "CR-08": "AI 硬件与边缘 AI 学习路线",
    "CR-09": "项目实战与故障排查路线",
    "CR-10": "量产认证、面试与能力地图",
    "CH-01": "STM32 全系深度导览",
    "CH-02": "ESP 家族芯片导览",
    "CH-03": "RP2040 与 RP2350 芯片导览",
    "CH-04": "nRF52/53/54 芯片导览",
    "CH-05": "AVR/ATmega、8051、MSP430 芯片导览",
    "CH-06": "RISC-V 与国产 MCU 导览",
    "CH-07": "Linux SoC 导览",
    "RF-01": "速查表入口与平台索引承载页",
    "RF-02": "引脚映射总览与板级对照",
    "RF-03": "模块接线与常见外设接线",
    "RF-04": "跨型号移植指南与 API 对照",
    "RF-05": "错误码与故障排查索引",
    "RF-06": "库与例程、寄存器/内存/时钟/电源树",
    "RF-07": "时序图与数据手册阅读、选型矩阵",
    "RF-08": "跨平台差异、勘误与移植验证清单",
    "QS-01": "ESP-IDF 与 ESP32 快速上手",
    "QS-02": "Arduino IDE / PlatformIO / Mixly 快速上手",
    "QS-03": "STM32CubeIDE/Keil/STM32CubeMX 快速上手",
    "QS-04": "RP2040 SDK / MicroPython / CircuitPython 快速上手",
    "QS-05": "nRF Connect SDK / probe-rs / 调试器快速上手",
    "QS-06": "Linux 开发板 SDK 与驱动安装",
    "QS-07": "点灯/串口/下载/调试/总线/联网首例与新手排错",
}
A_BATCH_PLAN = {
    "hardware": 2140, "software": 1930, "course": 915,
    "chips": 510, "reference": 610, "quickstart": 615,
}

RUST_CHAPTERS = [
    ("c01-install-cargo", "C01 安装与 Cargo"),
    ("c02-syntax", "C02 基础语法与类型"),
    ("c03-ownership-move", "C03 所有权与移动"),
    ("c04-borrowing-references", "C04 借用与引用"),
    ("c05-lifetimes", "C05 生命周期"),
    ("c06-structs-enums-patterns", "C06 结构体、枚举与模式匹配"),
    ("c07-traits-generics", "C07 Trait 与泛型"),
    ("c08-collections-iterators", "C08 集合与迭代器"),
    ("c09-smart-pointers", "C09 智能指针"),
    ("c10-error-handling", "C10 错误处理"),
    ("c11-modules-crates", "C11 模块与 Crate"),
    ("c12-testing-quality", "C12 测试与质量"),
    ("c13-concurrency", "C13 并发编程"),
    ("c14-async", "C14 异步编程"),
    ("c15-macros-metaprogramming", "C15 宏与元编程"),
    ("c16-unsafe-ffi", "C16 Unsafe 与 FFI"),
    ("c17-no-std-embedded", "C17 no_std 与嵌入式基础"),
    ("c18-embassy-async-embedded", "C18 Embassy 与异步嵌入式"),
    ("c19-embedded-drivers-hal", "C19 嵌入式驱动与 HAL"),
    ("c20-network-systems", "C20 网络与系统编程"),
    ("c21-testing-debug-perf", "C21 测试、调试与性能"),
    ("c22-projects", "C22 实战项目"),
    ("c23-cross-platform-deploy", "C23 跨平台与部署"),
    ("c24-review-migration", "C24 综合复习与迁移"),
]
RUST_TOPICS = [
    ("r01-labs", "X-01 综合实验课"),
    ("r01-errors", "X-02 错误图鉴"),
    ("r01-api", "X-03 API 深挖"),
    ("r01-exercises", "X-04 习题讲解"),
    ("r01-toolchain", "X-05 版本与工具链"),
]
AI_MODULES = [
    ("d01", "D01 总览与工具选型", "d01-overview-tools"),
    ("d02", "D02 上下文与提示工程", "d02-context-prompting"),
    ("d03", "D03 规格驱动开发", "d03-spec-driven"),
    ("d04", "D04 编辑器与 CLI 代理实战", "d04-editor-cli-agents"),
    ("d05", "D05 AI 辅助调试", "d05-ai-debugging"),
    ("d06", "D06 AI 辅助测试", "d06-ai-testing"),
    ("d07", "D07 AI 辅助代码审查", "d07-ai-code-review"),
    ("d08", "D08 AI 辅助重构与迁移", "d08-ai-refactoring"),
    ("d09", "D09 MCP / 工具调用 / Agent / Skills", "d09-mcp-agent-skills"),
    ("d10", "D10 知识库与 RAG", "d10-knowledge-rag"),
    ("d11", "D11 本地与云端模型选型", "d11-model-selection"),
    ("d12", "D12 成本与配额管理", "d12-cost-quota"),
    ("d13", "D13 安全、隐私与合规许可", "d13-security-compliance"),
    ("d14", "D14 幻觉与事实核验", "d14-hallucination-verification"),
    ("d15", "D15 嵌入式与硬件开发场景", "d15-embedded-hardware"),
    ("d16", "D16 团队流程与治理", "d16-team-governance"),
    ("d17", "D17 实测案例库", "d17-case-studies"),
    ("d18", "D18 清单与模板库", "d18-checklists-templates"),
    ("d19", "D19 评测与持续改进", "d19-evaluation-improvement"),
    ("d20", "D20 维护与误区", "d20-maintenance-antipatterns"),
]
PLATFORMS = [
    ("esp32", "ESP32 家族", 450),
    ("stm32", "STM32 各系列", 700),
    ("rp2040-rp2350", "RP2040 / RP2350", 250),
    ("nrf", "nRF52 / 53 / 54", 250),
    ("avr", "AVR / ATmega", 300),
    ("mcs51", "8051", 250),
    ("msp430", "MSP430", 250),
    ("linux-sbc", "Linux 开发板", 500),
    ("cross-platform", "跨平台 / 移植 / 工具链 / 错误码", 380),
]
NINE_CHEATSHEET_DIRS = [
    "chinese", "math", "english", "physics", "chemistry",
    "biology", "history", "geography", "politics", "topics",
]


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def list_md(root: str, rel: str = "") -> list[str]:
    base = os.path.join(root, rel) if rel else root
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and not d.startswith("_"))
        for f in sorted(fns):
            if f.startswith(".") or f.startswith("_"):
                continue
            if EXT_RE.search(f):
                out.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    return sorted(out)


def parse_frontmatter(text: str) -> tuple[dict, str]:
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
        if not isinstance(fm, dict):
            fm = {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def heading_title(body: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def route_for(doc_id: str, slug: str | None = None) -> str:
    if slug:
        s = str(slug)
        if s.startswith("/"):
            return s
        return "/docs/" + s
    if doc_id.endswith("/index"):
        return "/docs/" + doc_id[: -len("/index")] + "/"
    return "/docs/" + doc_id


def count_points(branch: str, body: str) -> int:
    if branch == "A":
        return len(re.findall(r"(?m)^##\s*知识点\s*\d+", body))
    if branch == "B":
        return len(re.findall(r"(?m)^###\s*要点\s*\d+", body))
    if branch == "D":
        # 统计「## 核心要点」小节内的编号列表项
        m = re.search(r"(?ms)^##\s*核心要点\s*\n(.*?)(?=^##\s|\Z)", body)
        if m:
            return len(re.findall(r"(?m)^\s*\d+[.、)]\s+", m.group(1)))
        return 0
    if branch == "C":
        # 优先统计「核心要点/12 个要点」小节内 1–12 编号项
        m = re.search(r"(?ms)^##\s*(?:核心要点|要点|12\s*个?要点)[^\n]*\n(.*?)(?=^##\s|\Z)", body)
        seg = m.group(1) if m else body
        nums = [int(x) for x in re.findall(r"(?m)^\s*(\d+)[.、)]\s+", seg)]
        return len(nums) if nums else 0
    return 0


def make_entry(docs_root: str, rel: str, branch: str, extra: dict) -> dict:
    abs_path = os.path.join(docs_root, rel)
    with open(abs_path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    fm, body = parse_frontmatter(text)
    doc_id = rel[: -len(os.path.splitext(rel)[1])]
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tags = [str(t) for t in tags]
    title = str(fm.get("title") or heading_title(body) or os.path.basename(rel))
    description = str(fm.get("description") or "")
    cjk = len(CJK_RE.findall(body))
    body_sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
    points = count_points(branch, body)
    code_blocks = len(re.findall(r"(?m)^```", body)) // 2
    entry = {
        "path": f"docs/{rel}",
        "rel_path": rel,
        "doc_id": doc_id,
        "route": route_for(doc_id, fm.get("slug")),
        "title": title,
        "description": description[:300],
        "branch": branch,
        "tags": tags,
        "category": fm.get("category"),
        "round": str(fm.get("round") or ""),
        "updated": str(fm.get("updated") or ""),
        "cjk_chars": cjk,
        "points": points,
        "code_blocks": code_blocks,
        "body_sha256": body_sha,
        "is_nav_index": False,
    }
    for k in ("deepened_in", "platform", "sheet_type", "chapter", "section", "verified_at", "edition", "toolchain"):
        if fm.get(k) is not None:
            v = fm.get(k)
            entry[k] = v.isoformat() if hasattr(v, "isoformat") else str(v)
    entry.update(extra)
    return entry


def batch_from_dir(dirname: str, col: str) -> str:
    m = re.match(r"r01-[a-z]+(\d+)-", dirname)
    if m:
        return f"{A_PREFIX[col]}-{int(m.group(1)):02d}"
    m = re.match(r"[a-z]+-(\d+)-deepen$", dirname)
    if m:
        return f"{A_PREFIX[col]}-{int(m.group(1)):02d}"
    return "INPLACE"


def collect_a(docs_root: str) -> list[dict]:
    entries = []
    for col in A_COLUMNS:
        col_root = os.path.join(docs_root, col)
        if not os.path.isdir(col_root):
            continue
        for dp, dns, fns in os.walk(col_root):
            dns.sort()
            for f in sorted(fns):
                # 保留以下划线开头的既有文档用于清单勾稽，但标记其被 Docusaurus 默认 GlobExcludeDefault 排除
                if not EXT_RE.search(f) or f.startswith("."):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs_root).replace(os.sep, "/")
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                if top.startswith("r01-"):
                    kind, mode = "new", "new"
                    subbatch = batch_from_dir(top, col)
                elif top.endswith("-deepen"):
                    kind, mode = "deepen", "extra_deepen"
                    subbatch = batch_from_dir(top, col)
                else:
                    # 只纳入 A 原位深化页（frontmatter deepened_in + round=R01），排除 B/D 目录
                    if col == "software" and (rel.startswith("software/rust/") or rel.startswith("software/rust-embedded/")):
                        continue
                    fm = parse_frontmatter(open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read())[0]
                    if str(fm.get("deepened_in") or "") != "第2层R01" and str(fm.get("round") or "") != "R01":
                        continue
                    kind, mode = "deepen", "inplace"
                    subbatch = "INPLACE"
                entry = make_entry(docs_root, rel, "A", {"column": col, "kind": kind, "mode": mode, "subbatch": subbatch})
                if os.path.basename(rel).startswith("_"):
                    entry["site_build_included"] = False
                    entry["exclusion_reason"] = "Docusaurus docs 插件默认 GlobExcludeDefault 忽略 **/_*.{md,mdx}；该文件为既有内部交接文档（原位深化），保留不公开、不由站点路由暴露"
                else:
                    entry["site_build_included"] = True
                if subbatch == "INPLACE":
                    for t in entry["tags"]:
                        if re.match(r"^(hw|sw|cr|ch|rf|qs)-\d+$", t, re.I):
                            entry["subbatch"] = t.upper()
                            break
                entries.append(entry)
    return entries


def collect_rust(docs_root: str) -> tuple[list[dict], list[dict]]:
    root = os.path.join(docs_root, "software", "rust")
    content, nav_pages = [], []
    if not os.path.isdir(root):
        return content, nav_pages
    chapter_map = {slug: (f"C{i+1:02d}", title) for i, (slug, title) in enumerate(RUST_CHAPTERS)}
    topic_map = {slug: title.split(" ")[0] for slug, title in RUST_TOPICS}
    rels = list_md(docs_root, "software/rust")
    for rel in rels:
        sub = rel[len("software/rust/"):]
        parts = sub.split("/")
        top = parts[0]
        is_index = len(parts) == 1 or parts[-1].startswith("index.")
        if top in chapter_map:
            cid, ctitle = chapter_map[top]
            extra = {"column": "software/rust", "chapter": cid, "chapter_title": ctitle, "kind": "nav_index" if is_index else "content"}
        elif top in topic_map:
            cid = topic_map[top]
            extra = {"column": "software/rust", "chapter": cid, "kind": "nav_index" if is_index else "content"}
        else:
            extra = {"column": "software/rust", "chapter": "OTHER", "kind": "nav_index" if is_index else "content"}
        entry = make_entry(docs_root, rel, "B", extra)
        if is_index:
            entry["is_nav_index"] = True
            nav_pages.append(entry)
        else:
            content.append(entry)
    return content, nav_pages


def collect_platforms(docs_root: str) -> tuple[list[dict], list[dict]]:
    root = os.path.join(docs_root, "cheatsheets", "platforms")
    sheets, nav_pages = [], []
    if not os.path.isdir(root):
        return sheets, nav_pages
    for rel in list_md(docs_root, "cheatsheets/platforms"):
        sub = rel[len("cheatsheets/platforms/"):]
        parts = sub.split("/")
        platform = parts[0] if len(parts) > 1 else "root"
        is_index = len(parts) == 1 or parts[-1].startswith("index.")
        entry = make_entry(docs_root, rel, "C", {"column": "cheatsheets/platforms", "platform": platform, "kind": "nav_index" if is_index else "sheet"})
        if is_index:
            entry["is_nav_index"] = True
            nav_pages.append(entry)
        else:
            sheets.append(entry)
    return sheets, nav_pages


def collect_ai(docs_root: str) -> list[dict]:
    root = os.path.join(docs_root, "ai-coding")
    entries = []
    if not os.path.isdir(root):
        return entries
    top_existing = {"ai-coding/index", "ai-coding/prompting", "ai-coding/workflow", "ai-coding/pitfalls"}
    for rel in list_md(docs_root, "ai-coding"):
        sub = rel[len("ai-coding/"):]
        parts = sub.split("/")
        doc_id = rel[: -len(os.path.splitext(rel)[1])]
        if len(parts) == 1:
            module = "D01" if doc_id in {"ai-coding/index", "ai-coding/workflow"} else "D02"
            kind = "deepen"
            mode = "inplace"
            module_dir = AI_MODULES[0][2] if module == "D01" else AI_MODULES[1][2]
        else:
            module_dir = parts[0]
            m = re.match(r"d(\d{2})", module_dir)
            module = f"D{int(m.group(1)):02d}" if m else "D00"
            if "deepen" in sub.lower() or "深化" in open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read(400):
                kind, mode = "deepen", "extra_deepen"
            else:
                kind, mode = "new", "new"
        entry = make_entry(
            docs_root, rel, "D",
            {"column": "ai-coding", "module": module, "module_dir": module_dir, "kind": kind, "mode": mode},
        )
        entries.append(entry)
    return entries


def count_tree_stats(entries: list[dict]) -> dict:
    return {
        "count": len(entries),
        "new": sum(1 for e in entries if e.get("kind") == "new"),
        "deepen": sum(1 for e in entries if e.get("kind") == "deepen"),
        "inplace": sum(1 for e in entries if e.get("mode") == "inplace"),
        "extra_deepen": sum(1 for e in entries if e.get("mode") == "extra_deepen"),
        "points": sum(int(e.get("points") or 0) for e in entries),
        "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in entries),
        "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in entries), default=0),
    }


def snapshot_nine_subjects(docs_root: str) -> dict:
    files = []
    for rel_dir in ["subjects"] + [f"cheatsheets/{d}" for d in NINE_CHEATSHEET_DIRS]:
        base = os.path.join(docs_root, rel_dir)
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns.sort()
            for f in sorted(fns):
                absf = os.path.join(dp, f)
                rel = os.path.relpath(absf, docs_root).replace(os.sep, "/")
                st = os.stat(absf)
                h = hashlib.sha256(open(absf, "rb").read()).hexdigest()
                files.append({
                    "path": rel,
                    "size": st.st_size,
                    "mtime": int(st.st_mtime),
                    "sha256": h,
                })
    # 顶层 cheatsheets/index.md 也属于九科速查表目录入口（只记录不改动）
    idx = os.path.join(docs_root, "cheatsheets", "index.md")
    if os.path.isfile(idx):
        rel = "cheatsheets/index.md"
        st = os.stat(idx)
        files.append({
            "path": rel,
            "size": st.st_size,
            "mtime": int(st.st_mtime),
            "sha256": hashlib.sha256(open(idx, "rb").read()).hexdigest(),
        })
    files.sort(key=lambda x: x["path"])
    tree_hash = hashlib.sha256(
        "\n".join(f"{x['path']}:{x['sha256']}" for x in files).encode("utf-8")
    ).hexdigest()
    return {
        "description": "九科目录（docs/subjects/** 与九科速查表目录）只读基线快照，用于证明第2层 R01 零新增/零改写/零删除",
        "captured_at": now_iso(),
        "file_count": len(files),
        "tree_sha256": tree_hash,
        "max_mtime": max((x["mtime"] for x in files), default=0),
        "files": files,
    }


def write_json(path: str, obj) -> int:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
    return os.path.getsize(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    t0 = time.time()
    docs_root = os.path.abspath(args.docs)
    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)

    a_entries = collect_a(docs_root)
    rust_entries, rust_nav = collect_rust(docs_root)
    platform_entries, platform_nav = collect_platforms(docs_root)
    ai_entries = collect_ai(docs_root)

    # ---- 分片（按栏目 / rust / ai-coding / platforms），避免单文件过大 ----
    shards = {
        "hardware": [e for e in a_entries if e["column"] == "hardware"],
        "software": [e for e in a_entries if e["column"] == "software"],
        "course": [e for e in a_entries if e["column"] == "course"],
        "chips": [e for e in a_entries if e["column"] == "chips"],
        "reference": [e for e in a_entries if e["column"] == "reference"],
        "quickstart": [e for e in a_entries if e["column"] == "quickstart"],
        "rust": rust_entries + rust_nav,
        "ai-coding": ai_entries,
        "platforms": platform_entries + platform_nav,
    }
    shard_meta = {}
    shard_dir = os.path.join(out_dir, "entries")
    os.makedirs(shard_dir, exist_ok=True)
    for name, items in shards.items():
        fpath = os.path.join(shard_dir, f"{name}.json")
        size = write_json(fpath, {
            "schema_version": SCHEMA_VERSION,
            "round": ROUND,
            "column": name,
            "count": len(items),
            "entries": items,
        })
        shard_meta[name] = {
            "file": f"entries/{name}.json",
            "count": len(items),
            "bytes": size,
        }

    # ---- 去重与空壳检查 ----
    all_content = a_entries + rust_entries + ai_entries + platform_entries
    path_counter = Counter(e["path"] for e in all_content)
    docid_counter = Counter(e["doc_id"] for e in all_content)
    title_counter = Counter(e["title"] for e in all_content)
    sha_counter = Counter(e["body_sha256"] for e in all_content)
    dup_paths = [k for k, v in path_counter.items() if v > 1]
    dup_docids = [k for k, v in docid_counter.items() if v > 1]
    dup_titles = [k for k, v in title_counter.items() if v > 1]
    dup_shas = [k for k, v in sha_counter.items() if v > 1]
    empty_shell = [e["path"] for e in all_content if int(e.get("cjk_chars") or 0) < 200]
    token_not_ok = [
        e["path"] for e in all_content
        if int(e.get("cjk_chars") or 0) >= 200 and re.search(r"\bTODO\b|待补充|待填写|占位页|placeholder\s+page", e["title"], re.I)
    ]

    # ---- A 子批次汇总 ----
    a_by_column = {}
    for col in A_COLUMNS:
        items = shards[col]
        batches = defaultdict(list)
        for e in items:
            batches[e["subbatch"]].append(e)
        batch_list = []
        for b in sorted(batches):
            es = batches[b]
            batch_list.append({
                "id": b,
                "label": A_BATCH_LABELS.get(b, b),
                "count": len(es),
                "new": sum(1 for e in es if e["kind"] == "new"),
                "deepen": sum(1 for e in es if e["kind"] == "deepen"),
                "inplace": sum(1 for e in es if e["mode"] == "inplace"),
                "extra_deepen": sum(1 for e in es if e["mode"] == "extra_deepen"),
                "points": sum(int(e["points"]) for e in es),
                "first_doc": es[0]["rel_path"] if es else None,
            })
        csv = count_tree_stats(items)
        csv.update({
            "label": {
                "hardware": "硬件开发", "software": "软件编程", "course": "完整教程",
                "chips": "其他芯片", "reference": "速查表", "quickstart": "快速上手",
            }[col],
            "planned": A_BATCH_PLAN[col],
            "home": f"docs/{col}/index.mdx",
            "shard": shard_meta[col]["file"],
            "batches": batch_list,
        })
        a_by_column[col] = csv

    # ---- Rust 树 ----
    rust_by_ch = defaultdict(list)
    for e in rust_entries:
        rust_by_ch[e["chapter"]].append(e)
    rust_chapters = []
    for slug, label in RUST_CHAPTERS:
        cid = label.split(" ")[0]
        es = sorted(rust_by_ch.get(cid, []), key=lambda x: x["rel_path"])
        rust_chapters.append({
            "id": cid,
            "title": label,
            "dir": slug,
            "index": f"software/rust/{slug}/index.mdx",
            "section_count": len(es),
            "points": sum(int(e["points"]) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    rust_topics = []
    for i, (slug, label) in enumerate(RUST_TOPICS, 1):
        cid = label.split(" ")[0]
        es = sorted(rust_by_ch.get(cid, []), key=lambda x: x["rel_path"])
        rust_topics.append({
            "id": cid,
            "title": label,
            "dir": slug,
            "index": f"software/rust/{slug}/index.mdx",
            "section_count": len(es),
            "points": sum(int(e["points"]) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    rust_tree = {
        "planned": 820,
        "home": "docs/software/rust/index.mdx",
        "content_count": len(rust_entries),
        "nav_index_count": len(rust_nav),
        "stats": count_tree_stats(rust_entries),
        "chapters": rust_chapters,
        "topics": rust_topics,
    }

    # ---- C 平台树 ----
    c_by_platform = defaultdict(list)
    for e in platform_entries:
        c_by_platform[e["platform"]].append(e)
    platform_groups = []
    for slug, label, planned in PLATFORMS:
        es = sorted(c_by_platform.get(slug, []), key=lambda x: x["rel_path"])
        platform_groups.append({
            "id": slug,
            "label": label,
            "planned": planned,
            "count": len(es),
            "points": sum(int(e["points"]) for e in es),
            "index": f"cheatsheets/platforms/{slug}/index.md",
            "first_doc": es[0]["rel_path"] if es else None,
            "sheet_types": dict(Counter(str(e.get("sheet_type") or "") for e in es)),
        })
    platforms_tree = {
        "present": bool(platform_entries or platform_nav),
        "status": "ready" if platform_entries else "pending",
        "planned": 3330,
        "home": "docs/cheatsheets/platforms/index.md",
        "sheet_count": len(platform_entries),
        "nav_index_count": len(platform_nav),
        "stats": count_tree_stats(platform_entries),
        "groups": platform_groups,
    }

    # ---- D 模块树 ----
    ai_by_mod = defaultdict(list)
    for e in ai_entries:
        ai_by_mod[e["module"]].append(e)
    ai_modules = []
    for prefix, label, dirname in AI_MODULES:
        mid = prefix.upper()
        es = sorted(ai_by_mod.get(mid, []), key=lambda x: x["rel_path"])
        ai_modules.append({
            "id": mid,
            "label": label,
            "dir": dirname,
            "planned": 210 if mid == "D01" else 230 if mid == "D02" else 30 if mid in ("D03", "D04") else 20,
            "count": len(es),
            "new": sum(1 for e in es if e["kind"] == "new"),
            "deepen": sum(1 for e in es if e["kind"] == "deepen"),
            "points": sum(int(e["points"]) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    ai_tree = {
        "planned": 820,
        "present": bool(ai_entries),
        "status": "ready" if ai_entries else "pending",
        "home": "docs/ai-coding/index.mdx",
        "stats": count_tree_stats(ai_entries),
        "modules": ai_modules,
        "existing_pages": ["index.mdx", "prompting.mdx", "workflow.mdx", "pitfalls.mdx"],
    }

    # ---- 汇总统计 ----
    # 标签规范化：只写索引字段，不改动内容文件；确保 branch/a|b|c|d 与 round/r01 在索引中可过滤
    for e in all_content:
        tags = list(e.get("tags", []))
        btag = f"branch/{e['branch'].lower()}"
        if btag not in tags:
            tags.append(btag)
        if "round/r01" not in [t.lower() for t in tags]:
            tags.append("round/r01")
        e["tags"] = tags
        e["branch_tag"] = btag
    tag_counts = Counter()
    for e in all_content:
        for t in e.get("tags", []):
            tag_counts[t] += 1
    total_site_docs = len(list_md(docs_root))
    total_md_files_on_disk = 0
    for dp, dns, fns in os.walk(docs_root):
        dns[:] = [d for d in dns if not d.startswith(".")]
        total_md_files_on_disk += sum(1 for f in fns if EXT_RE.search(f))
    build_excluded = [e["path"] for e in all_content if e.get("site_build_included") is False]
    content_units = len(a_entries) + len(rust_entries) + len(platform_entries) + len(ai_entries)
    total_points = sum(int(e.get("points") or 0) for e in all_content)
    branches_summary = {
        "A": {
            "name": "软硬件 wiki 扩充与新写",
            "planned": 6720,
            "count": len(a_entries),
            "stats": count_tree_stats(a_entries),
            "columns": a_by_column,
            "shard": shard_meta["hardware"]["file"].rsplit("/", 1)[0] + "/<column>.json",
        },
        "B": {
            "name": "完整 Rust 教程",
            "planned": 820,
            "count": len(rust_entries),
            "stats": rust_tree["stats"],
            "tree": rust_tree,
        },
        "C": {
            "name": "多平台硬件速查表",
            "planned": 3330,
            "count": len(platform_entries),
            "stats": platforms_tree["stats"],
            "tree": platforms_tree,
        },
        "D": {
            "name": "AI 辅助开发扩充",
            "planned": 820,
            "count": len(ai_entries),
            "stats": ai_tree["stats"],
            "tree": ai_tree,
        },
    }

    nine = snapshot_nine_subjects(docs_root)
    baseline_file = os.path.join(out_dir, "nine-subjects-baseline.json")
    baseline_created = not os.path.exists(baseline_file)
    if baseline_created:
        write_json(baseline_file, nine)
    else:
        prev = json.load(open(baseline_file, encoding="utf-8"))
        nine["baseline_match"] = prev.get("tree_sha256") == nine["tree_sha256"]
        nine["baseline_changed_files"] = [
            x["path"] for x in nine["files"]
            if x["path"] not in {y["path"] for y in prev.get("files", [])}
            or x["sha256"] != next((y["sha256"] for y in prev.get("files", []) if y["path"] == x["path"]), None)
        ][:50]
    # 本轮九科文件最后修改时间应停留在第 1 层合并时刻（2026-12-15 22:59:xx +0800），
    # 以 2026-12-16 00:00:00 +0800 为界做一次零改动提示（不替代基线比对）。
    cutoff = dt.datetime(2026, 12, 16, 0, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
    nine["files_modified_after_r01_start"] = sum(1 for x in nine["files"] if x["mtime"] > cutoff)

    gen_seconds = round(time.time() - t0, 2)
    generated_at = now_iso()
    index_obj = {
        "schema_version": SCHEMA_VERSION,
        "generated_by": "tools/gen_r01_index.py",
        "generated_at": generated_at,
        "site": {
            "url": "https://study.chennet.dpdns.org",
            "framework": "Docusaurus 3.10.2",
            "docs_root": "docs",
            "route_base": "/docs/",
        },
        "layer": LAYER,
        "round": ROUND,
        "theme": "基座与快速上手",
        "description": "第 2 层 R01 全站结构索引：五分支真实计数、六栏目/Rust 章节/AI 模块/平台分组导航、分片条目与去重校验；九科只读不计数。",
        "counts": {
            "site_total_docs": total_site_docs,
            "site_total_md_files_on_disk": total_md_files_on_disk,
            "content_units": content_units,
            "content_units_planned": 11690,
            "site_build_included_units": content_units - len(build_excluded),
            "site_build_excluded_units": build_excluded,
            "long_form_pages": len(a_entries) + len(rust_entries) + len(ai_entries),
            "cheatsheets": len(platform_entries),
            "points": total_points,
        },
        "branches": branches_summary,
        "by_round": {
            ROUND: {
                "A": len(a_entries),
                "B": len(rust_entries),
                "C": len(platform_entries),
                "D": len(ai_entries),
                "content_units": content_units,
                "points": total_points,
                "cheatsheets": len(platform_entries),
            }
        },
        "tags": {
            "counts": dict(tag_counts.most_common()),
            "filters": {
                "round": ["round/r01"],
                "branch": ["branch/a", "branch/b", "branch/c", "branch/d"],
                "round_tags": ["round/r01"],
                "category": sorted({str(e.get("category") or "") for e in all_content if e.get("category")}),
                "module": sorted({t for t in tag_counts if t.startswith("module/")}),
                "chapter": sorted({t for t in tag_counts if t.startswith("chapter/")}),
                "platform": sorted({t for t in tag_counts if t.startswith("platform/")}),
                "sheet_type": sorted({t for t in tag_counts if t.startswith("sheet-type/") or t.startswith("sheet_type/")}),
            },
        },
        "duplicates": {
            "path": dup_paths[:20],
            "doc_id": dup_docids[:20],
            "title": dup_titles[:20],
            "body_sha256_count": len(dup_shas),
            "body_sha256_sample": dup_shas[:10],
            "empty_shell_count": len(empty_shell),
            "empty_shell_sample": empty_shell[:20],
            "token_placeholder_count": len(token_not_ok),
        },
        "entry_shards": shard_meta,
        "nine_subjects": {
            "tree_sha256": nine["tree_sha256"],
            "file_count": nine["file_count"],
            "baseline_created": baseline_created,
            "baseline_match": nine.get("baseline_match"),
            "files_modified_after_r01_start": nine["files_modified_after_r01_start"],
        },
        "generation": {
            "seconds": gen_seconds,
            "sharding": "按栏目/rust/ai-coding/platforms 分片写入 entries/<name>.json，index.json 只保留汇总与导航树",
        },
    }

    # ---- nav.json ----
    nav_obj = {
        "schema_version": SCHEMA_VERSION,
        "generated_by": "tools/gen_r01_index.py",
        "generated_at": generated_at,
        "round": ROUND,
        "site": "https://study.chennet.dpdns.org",
        "top_nav": {
            "columns": [
                {"id": col, "label": a_by_column[col]["label"], "home": f"/docs/{col}/", "r01_count": a_by_column[col]["count"]}
                for col in A_COLUMNS
            ],
            "rust": {"label": "Rust 教程", "home": "/docs/software/rust/", "sections": len(rust_entries), "sidebar": "rustTutorialSidebar"},
            "ai": {"label": "AI 辅助开发", "home": "/docs/ai-coding/", "pages": len(ai_entries), "sidebar": "aiSidebar"},
            "platforms": {"label": "多平台硬件速查表", "home": "/docs/cheatsheets/platforms/", "sheets": len(platform_entries), "sidebar": "referenceSidebar"},
        },
        "columns": {
            col: {
                "label": a_by_column[col]["label"],
                "home": f"docs/{col}/index.mdx",
                "sidebar": {
                    "hardware": "hardwareSidebar", "software": "softwareSidebar",
                    "course": "espSidebar", "chips": "othersSidebar",
                    "reference": "referenceSidebar", "quickstart": "espSidebar",
                }[col],
                "count": a_by_column[col]["count"],
                "new": a_by_column[col]["new"],
                "deepen": a_by_column[col]["deepen"],
                "points": a_by_column[col]["points"],
                "batches": [
                    {k: b[k] for k in ("id", "label", "count", "new", "deepen", "inplace", "extra_deepen", "first_doc")}
                    for b in a_by_column[col]["batches"]
                ],
            }
            for col in A_COLUMNS
        },
        "rust": {
            "home": "docs/software/rust/index.mdx",
            "sidebar": "rustTutorialSidebar",
            "content_count": len(rust_entries),
            "nav_index_count": len(rust_nav),
            "chapters": rust_chapters,
            "topics": rust_topics,
        },
        "ai": {
            "home": "docs/ai-coding/index.mdx",
            "sidebar": "aiSidebar",
            "status": ai_tree["status"],
            "content_count": len(ai_entries),
            "existing_pages": ai_tree["existing_pages"],
            "modules": ai_modules,
        },
        "platforms": {
            "home": "docs/cheatsheets/platforms/index.md",
            "sidebar": "referenceSidebar",
            "status": platforms_tree["status"],
            "sheet_count": len(platform_entries),
            "groups": platform_groups,
        },
        "cross_links": {
            "columns": [f"/docs/{c}/" for c in A_COLUMNS],
            "rust": "/docs/software/rust/",
            "ai": "/docs/ai-coding/",
            "platforms": "/docs/cheatsheets/platforms/",
            "reference_r01": "/docs/reference/r01-rf01-cheatsheet-index/",
            "search": "/search/",
        },
        "search": {
            "engine": "@easyops-cn/docusaurus-search-local",
            "language": ["zh", "en"],
            "zh_user_dict": "static/data/zh-user-dict.txt",
            "index_docs": True,
            "index_pages": True,
            "docsRouteBasePath": ["docs"],
            "hashed": True,
        },
        "entry_shards": shard_meta,
    }

    # ---- manifest.json ----
    manifest_obj = {
        "schema_version": SCHEMA_VERSION,
        "name": "study-wiki-site",
        "generated_by": "tools/gen_r01_index.py",
        "generated_at": generated_at,
        "layer": LAYER,
        "round": ROUND,
        "theme": "基座与快速上手",
        "site_url": "https://study.chennet.dpdns.org",
        "validator_version": "r01-structure-v1",
        "counts": index_obj["counts"],
        "branch_status": {
            "A": {"count": len(a_entries), "planned": 6720},
            "B": {"count": len(rust_entries), "planned": 820},
            "C": {"count": len(platform_entries), "planned": 3330, "status": platforms_tree["status"]},
            "D": {"count": len(ai_entries), "planned": 820, "status": ai_tree["status"]},
        },
        "navigation": {
            "sidebars": [
                "softwareSidebar", "hardwareSidebar", "espSidebar", "othersSidebar",
                "rustTutorialSidebar", "aiSidebar", "referenceSidebar",
            ],
            "rust_chapters": len([c for c in rust_chapters if c["section_count"] > 0]),
            "rust_topics": len([t for t in rust_topics if t["section_count"] > 0]),
            "ai_modules": len([m for m in ai_modules if m["count"] > 0]),
            "platform_groups": len([g for g in platform_groups if g["count"] > 0]),
        },
        "search": nav_obj["search"],
        "entry_shards": shard_meta,
        "generation_seconds": gen_seconds,
        "deploy_note": "R01 只生成索引与构建准备，不运行全量 npm run build、不推送、不部署；发布流程见 PROJECT.md 与 docs/结构与工具链说明（第2层·R01）.md",
    }

    sizes = {
        "index.json": write_json(os.path.join(out_dir, "index.json"), index_obj),
        "nav.json": write_json(os.path.join(out_dir, "nav.json"), nav_obj),
        "manifest.json": write_json(os.path.join(out_dir, "manifest.json"), manifest_obj),
    }
    print(json.dumps({
        "ok": True,
        "generated_at": generated_at,
        "seconds": gen_seconds,
        "counts": index_obj["counts"],
        "branches": {k: v["count"] for k, v in branches_summary.items()},
        "duplicates": {
            "path": len(dup_paths), "doc_id": len(dup_docids),
            "title": len(dup_titles), "body_sha256": len(dup_shas),
            "empty_shell": len(empty_shell),
        },
        "shards": {k: {"count": v["count"], "bytes": v["bytes"]} for k, v in shard_meta.items()},
        "files": sizes,
        "nine_subjects": {
            "files": nine["file_count"],
            "modified_after_r01_start": nine["files_modified_after_r01_start"],
            "baseline_created": baseline_created,
            "baseline_match": nine.get("baseline_match"),
        },
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
