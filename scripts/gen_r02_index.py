#!/usr/bin/env python3
"""第 2 层 R02 站点索引 / 导航 / manifest 生成器（动态扫描真实文档，不硬编码数量）。

用法:
  python3 tools/gen_r02_index.py --docs /opt/study-wiki/app/docs --out data

输出（覆盖 data/ 下 R01 索引为 R02 最新版，保留 gen_r01_index.py 可复现 R01）:
  index.json            R02 与累计计数、分支/章节/模块/平台树、标签分面、去重与分片清单
  nav.json              顶部导航与六栏目/Rust/AI/平台导航树（含 R01+R02 分轮与累计）
  manifest.json         round=R02 的 manifest（校验版本、计数、时间、九科基线哈希）
  entries/<name>.json   9 个条目分片（A 六栏目、rust、ai-coding、platforms），含累计全部内容页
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

SCHEMA_VERSION = 4
ROUND = "R02"
LAYER = 2
THEME = "GPIO / 中断 / 定时器"

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
A_PREFIX = {"hardware": "HW", "software": "SW", "course": "CR", "chips": "CH", "reference": "RF", "quickstart": "QS"}
A_COLUMNS = ["hardware", "software", "course", "chips", "reference", "quickstart"]

A_BATCH_LABELS = {
    "HW-01": "开发板 GPIO 排针与引脚复用入门", "HW-02": "GPIO 电气特性与中断引脚硬件",
    "HW-03": "定时器/PWM/输入捕获/编码器硬件基础", "HW-04": "中断硬件与事件路由",
    "HW-05": "低功耗唤醒与看门狗硬件", "HW-06": "通信接口与中断/DMA 协同硬件基础",
    "HW-07": "无线/RF 定时与中断", "HW-08": "显示/音频/摄像头/存储时序与定时",
    "HW-09": "PCB/EMC/热设计与时钟/中断布局", "HW-10": "调试与 trace：中断/PWM/编码器与复位测量",
    "SW-01": "C/C++/Python GPIO/中断/定时器编程入门", "SW-02": "Rust GPIO/中断/定时器与 embedded-hal/Embassy 入门",
    "SW-03": "中断服务程序（ISR）设计", "SW-04": "定时器/计数器/PWM/输入捕获驱动与时间基准",
    "SW-05": "状态机与事件驱动编程", "SW-06": "RTOS 任务/中断/定时器协作",
    "SW-07": "测试/调试/性能：中断延迟与定时精度", "SW-08": "协议栈与低功耗：间歇采样与定时唤醒",
    "SW-09": "上位机/GUI 与数据采集定时",
    "CR-01": "l0–l7 既有八级课程 GPIO/中断/定时器专题深化", "CR-02": "课程总览与能力地图深化",
    "CR-03": "l0–l7 导学与衔接", "CR-04": "嵌入式全栈学习路线：GPIO/中断/定时器阶段",
    "CR-05": "硬件设计路线：按键/时钟/复位/PWM 阶段", "CR-06": "Rust 系统与嵌入式路线",
    "CR-07": "Linux 驱动路线：GPIO/中断/时钟/PWM 子系统", "CR-08": "AI 硬件与边缘 AI 路线：事件采集与时序",
    "CR-09": "项目实战与故障排查路线", "CR-10": "量产认证、面试与能力地图",
    "CH-01": "STM32 全系 GPIO/EXTI/NVIC/TIM 与低功耗", "CH-02": "ESP 家族 GPIO 矩阵/中断/GPTimer/LEDC 与唤醒",
    "CH-03": "RP2040/RP2350 GPIO/IO_IRQ/定时器与低功耗", "CH-04": "nRF52/53/54 GPIO/GPIOTE/PPI 与低功耗定时",
    "CH-05": "AVR/8051/MSP430 中断、定时器与低功耗", "CH-06": "RISC-V 与国产 MCU 中断/GPIO/定时器对照",
    "CH-07": "Linux SoC：RK3568/RK3588/全志 pinmux/GPIO/PWM/看门狗",
    "RF-01": "速查表入口与 GPIO/中断/定时器主题导航", "RF-02": "引脚映射、GPIO 复用与中断能力总览",
    "RF-03": "按键/编码器/传感器/电机模块接线与消抖", "RF-04": "跨型号 GPIO/中断/定时器 API 与移植指南",
    "RF-05": "中断/定时器/看门狗/低功耗错误码与故障索引", "RF-06": "时钟树/定时器寄存器/中断向量/低功耗模式对照",
    "RF-07": "时序图与数据手册阅读", "RF-08": "跨平台差异、勘误与移植验证清单",
    "QS-01": "ESP-IDF GPIO/中断/GPTimer/LEDC/低功耗首例", "QS-02": "Arduino/PlatformIO/Mixly：中断/millis/PWM 首例",
    "QS-03": "STM32CubeIDE：EXTI 按键/TIM PWM/输入捕获/低功耗", "QS-04": "RP2040 SDK/MicroPython/PIO：定时器/GPIO IRQ/PWM",
    "QS-05": "nRF Connect SDK/Zephyr：GPIOTE/k_timer/PWM/低功耗", "QS-06": "Linux 开发板：libgpiod/PWM/设备树中断",
    "QS-07": "点灯到低功耗：首例与测量排错",
}
A_PLAN = {"hardware": 2140, "software": 1930, "course": 915, "chips": 510, "reference": 610, "quickstart": 615}

RUST_CHAPTERS = [
    ("c01-install-cargo", "C01 安装与 Cargo"), ("c02-syntax", "C02 基础语法与类型"),
    ("c03-ownership-move", "C03 所有权与移动"), ("c04-borrowing-references", "C04 借用与引用"),
    ("c05-lifetimes", "C05 生命周期"), ("c06-structs-enums-patterns", "C06 结构体、枚举与模式匹配"),
    ("c07-traits-generics", "C07 Trait 与泛型"), ("c08-collections-iterators", "C08 集合与迭代器"),
    ("c09-smart-pointers", "C09 智能指针"), ("c10-error-handling", "C10 错误处理"),
    ("c11-modules-crates", "C11 模块与 Crate"), ("c12-testing-quality", "C12 测试与质量"),
    ("c13-concurrency", "C13 并发编程"), ("c14-async", "C14 异步编程"),
    ("c15-macros-metaprogramming", "C15 宏与元编程"), ("c16-unsafe-ffi", "C16 Unsafe 与 FFI"),
    ("c17-no-std-embedded", "C17 no_std 与嵌入式基础"), ("c18-embassy-async-embedded", "C18 Embassy 与异步嵌入式"),
    ("c19-embedded-drivers-hal", "C19 嵌入式驱动与 HAL"), ("c20-network-systems", "C20 网络与系统编程"),
    ("c21-testing-debug-perf", "C21 测试、调试与性能"), ("c22-projects", "C22 实战项目"),
    ("c23-cross-platform-deploy", "C23 跨平台与部署"), ("c24-review-migration", "C24 综合复习与迁移"),
]
RUST_TOPICS = [
    ("r01-labs", "X-01 综合实验课", "R01", "X-01"), ("r01-errors", "X-02 错误图鉴", "R01", "X-02"),
    ("r01-api", "X-03 API 深挖", "R01", "X-03"), ("r01-exercises", "X-04 习题讲解", "R01", "X-04"),
    ("r01-toolchain", "X-05 版本与工具链", "R01", "X-05"),
    ("r02-labs", "X-01 综合实验课（R02）", "R02", "X-01"), ("r02-errors", "X-02 错误图鉴（R02）", "R02", "X-02"),
    ("r02-api", "X-03 API 深挖（R02）", "R02", "X-03"), ("r02-exercises", "X-04 习题讲解（R02）", "R02", "X-04"),
    ("r02-toolchain", "X-05 版本与工具链（R02）", "R02", "X-05"),
]
AI_MODULES = [
    ("d01", "D01 总览与工具选型", "d01-overview-tools"), ("d02", "D02 上下文与提示工程", "d02-context-prompting"),
    ("d03", "D03 规格驱动开发", "d03-spec-driven"), ("d04", "D04 编辑器与 CLI 代理实战", "d04-editor-cli-agents"),
    ("d05", "D05 AI 辅助调试", "d05-ai-debugging"), ("d06", "D06 AI 辅助测试", "d06-ai-testing"),
    ("d07", "D07 AI 辅助代码审查", "d07-ai-code-review"), ("d08", "D08 AI 辅助重构与迁移", "d08-ai-refactoring"),
    ("d09", "D09 MCP / 工具调用 / Agent / Skills", "d09-mcp-agent-skills"), ("d10", "D10 知识库与 RAG", "d10-knowledge-rag"),
    ("d11", "D11 本地与云端模型选型", "d11-model-selection"), ("d12", "D12 成本与配额管理", "d12-cost-quota"),
    ("d13", "D13 安全、隐私与合规许可", "d13-security-compliance"), ("d14", "D14 幻觉与事实核验", "d14-hallucination-verification"),
    ("d15", "D15 嵌入式与硬件开发场景", "d15-embedded-hardware"), ("d16", "D16 团队流程与治理", "d16-team-governance"),
    ("d17", "D17 实测案例库", "d17-case-studies"), ("d18", "D18 清单与模板库", "d18-checklists-templates"),
    ("d19", "D19 评测与持续改进", "d19-evaluation-improvement"), ("d20", "D20 维护与误区", "d20-maintenance-antipatterns"),
]
PLATFORMS = [
    ("esp32", "ESP32 家族"), ("stm32", "STM32 各系列"), ("rp2040-rp2350", "RP2040 / RP2350"),
    ("nrf", "nRF52 / 53 / 54"), ("avr", "AVR / ATmega"), ("mcs51", "8051 / STC"),
    ("msp430", "MSP430"), ("linux-sbc", "Linux 开发板"), ("cross-platform", "跨平台 / 移植 / 工具链 / 错误码"),
]
NINE_CHEATSHEET_DIRS = ["chinese", "math", "english", "physics", "chemistry", "biology", "history", "geography", "politics", "topics"]


def now_iso():
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def list_md(root, rel="", include_underscore=False):
    base = os.path.join(root, rel) if rel else root
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and (include_underscore or not d.startswith("_")))
        for f in sorted(fns):
            if f.startswith(".") or (not include_underscore and f.startswith("_")) or not EXT_RE.search(f):
                continue
            out.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    return sorted(out)


def parse_frontmatter(text):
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


def heading_title(body):
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def route_for(doc_id, slug=None):
    if slug:
        s = str(slug)
        return s if s.startswith("/") else "/docs/" + s
    if doc_id.endswith("/index"):
        return "/docs/" + doc_id[:-6] + "/"
    return "/docs/" + doc_id


def count_points_a(body, round_id):
    r02_m = re.search(r"(?m)^##\s*第\s*2\s*层\s*R02\s*深化说明\s*$", body)
    r01_m = re.search(r"(?m)^##\s*第\s*2\s*层\s*R01\s*深化说明\s*$", body)
    r02_i = r02_m.start() if r02_m else -1
    r01_i = r01_m.start() if r01_m else -1
    if round_id == "R02":
        seg = body[r02_i:] if r02_i >= 0 else body
    else:
        if r01_i >= 0 and (r02_i < 0 or r01_i < r02_i):
            seg = body[r01_i:r02_i] if r02_i > r01_i else body[r01_i:]
        elif r02_i >= 0:
            seg = body[:r02_i]
        else:
            seg = body
    return len(re.findall(r"(?m)^##\s*知识点\s*\d+", seg))


def count_points(branch, body):
    if branch == "B":
        return len(re.findall(r"(?m)^###\s*要点\s*\d+", body))
    if branch == "D":
        m = re.search(r"(?ms)^##\s*核心要点\s*\n(.*?)(?=^##\s|\Z)", body)
        if m:
            return len(re.findall(r"(?m)^\s*\d+[.、)]\s+", m.group(1)))
        return 0
    if branch == "C":
        m = re.search(r"(?ms)^##\s*(?:核心要点|12\s*个?核心要点|12\s*个?要点)[^\n]*\n(.*?)(?=^##\s|\Z)", body)
        seg = m.group(1) if m else body
        nums = [int(x) for x in re.findall(r"(?m)^\s*(\d+)[.、)]\s+", seg)]
        return len([n for n in nums if 1 <= n <= 12])
    return 0


def count_points_d_new(body):
    seq = 0
    expected = 1
    best = 0
    for line in body.splitlines():
        m = re.match(r"^\s*(\d+)[.、)]\s+", line)
        if m:
            n = int(m.group(1))
            if n == expected:
                seq += 1
                expected += 1
            elif n == 1:
                seq = 1
                expected = 2
            else:
                seq = 0
                expected = 1
            best = max(best, seq)
        elif line.strip() == "":
            # 段落空行不强制重置，真正的下一编号列表通常从 1 重新开始
            continue
        else:
            if seq and line.lstrip().startswith(("#", "|", "```", "-", "*")):
                seq = 0
                expected = 1
    return best


def topic_tags(title, body):
    text = (title or "") + "\n" + (body or "")[:6000]
    tags = []
    if re.search(r"GPIO|引脚|排针|上拉|下拉|开漏", text, re.I):
        tags.append("topic/gpio")
    if re.search(r"中断|EXTI|GPIOTE|NVIC|ISR|中断向量|事件路由", text, re.I):
        tags.append("topic/interrupt")
    if re.search(r"定时|PWM|TIM\b|GPTimer|计数器|看门狗|RTC|输入捕获|编码器", text, re.I):
        tags.append("topic/timer")
    return tags


def make_entry(docs_root, rel, branch, extra):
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
    code_blocks = len(re.findall(r"(?m)^```", body)) // 2
    entry = {
        "path": f"docs/{rel}", "rel_path": rel, "doc_id": doc_id,
        "route": route_for(doc_id, fm.get("slug")), "title": title,
        "description": description[:300], "branch": branch, "tags": tags,
        "category": fm.get("category"), "round": str(fm.get("round") or ""),
        "updated": str(fm.get("updated") or ""), "cjk_chars": cjk,
        "code_blocks": code_blocks, "body_sha256": body_sha, "is_nav_index": False,
    }
    for k in ("deepened_in", "previous_deepened_in", "previous_round", "platform", "sheet_type", "series",
              "chapter", "section", "verified_at", "edition", "toolchain", "applies_to", "case_env", "measured_at"):
        if fm.get(k) is not None:
            v = fm.get(k)
            entry[k] = v.isoformat() if hasattr(v, "isoformat") else str(v)
    entry.update(extra)
    return entry, fm, body


def batch_from_dir(top, col):
    m = re.match(r"r0[12]-(hw|sw|cr|ch|rf|qs)-?(\d+)", top)
    if m:
        return f"{m.group(1).upper()}-{int(m.group(2)):02d}"
    return None


def batch_from_tags(tags, col, r02):
    prefix = A_PREFIX[col].lower()
    found = []
    for t in tags:
        m = re.match(rf"^{prefix}-(\d+)$", str(t), re.I)
        if m:
            found.append(f"{prefix.upper()}-{int(m.group(1)):02d}")
    if not found:
        return "INPLACE"
    return found[-1] if r02 else found[0]


def collect_a(docs_root):
    entries = []
    for col in A_COLUMNS:
        col_root = os.path.join(docs_root, col)
        if not os.path.isdir(col_root):
            continue
        for dp, dns, fns in os.walk(col_root):
            dns[:] = sorted(d for d in dns if not d.startswith("."))
            for f in sorted(fns):
                if f.startswith(".") or not EXT_RE.search(f):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs_root).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                absf = os.path.join(docs_root, rel)
                with open(absf, encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
                fm, body = parse_frontmatter(text)
                di, rd = str(fm.get("deepened_in") or ""), str(fm.get("round") or "")
                pdi, prd = str(fm.get("previous_deepened_in") or ""), str(fm.get("previous_round") or "")
                in_r02_dir = top.startswith("r02-")
                in_r01_dir = top.startswith("r01-") or (top.endswith("-deepen") and not in_r02_dir)
                in_r02 = in_r02_dir or ("R02" in di) or rd.upper() == "R02"
                in_r01 = in_r01_dir or ("R01" in di) or rd.upper() == "R01" or ("R01" in pdi) or prd.upper() == "R01"
                if not (in_r02 or in_r01):
                    continue
                rounds = []
                if in_r01:
                    rounds.append("R01")
                if in_r02:
                    rounds.append("R02")
                primary = "R02" if in_r02 else "R01"
                # per-round mode
                def mode_for(r):
                    if r == "R02":
                        if in_r02_dir:
                            return ("extra_deepen" if top.endswith("-deepen") else "new")
                        return "inplace"
                    else:
                        if in_r01_dir:
                            return ("extra_deepen" if top.endswith("-deepen") else "new")
                        return "inplace"
                modes = {r: mode_for(r) for r in rounds}
                kinds = {r: ("new" if modes[r] == "new" else "deepen") for r in rounds}
                points = {r: count_points_a(body, r) for r in rounds}
                tags = fm.get("tags") or []
                if isinstance(tags, str):
                    tags = [tags]
                tags = [str(t) for t in tags]
                sub_map = {}
                for r in rounds:
                    b = batch_from_dir(top, col) if (r == "R02" and in_r02_dir) or (r == "R01" and in_r01_dir) else None
                    if not b:
                        b = batch_from_tags(tags, col, r == "R02")
                    sub_map[r] = b
                extra = {
                    "column": col, "kind": kinds[primary], "mode": modes[primary],
                    "subbatch": sub_map[primary], "rounds": rounds,
                    "round_modes": modes, "round_kinds": kinds,
                    "round_points": points, "round_subbatches": sub_map,
                    "points": points[primary], "points_by_round": points,
                    "topic_tags": topic_tags(str(fm.get("title") or heading_title(body)), body),
                    "title": str(fm.get("title") or heading_title(body) or os.path.basename(rel)),
                }
                entry = make_entry(docs_root, rel, "A", extra)[0]
                if os.path.basename(rel).startswith("_"):
                    entry["site_build_included"] = False
                    entry["exclusion_reason"] = "Docusaurus docs 插件默认 GlobExcludeDefault 忽略 **/_*.{md,mdx}；保留不公开"
                else:
                    entry["site_build_included"] = True
                entries.append(entry)
    return entries


def collect_rust(docs_root):
    root = os.path.join(docs_root, "software", "rust")
    content, nav_pages = [], []
    if not os.path.isdir(root):
        return content, nav_pages
    chapter_map = {slug: (f"C{i+1:02d}", title) for i, (slug, title) in enumerate(RUST_CHAPTERS)}
    topic_map = {slug: (title, rnd, tid) for slug, title, rnd, tid in RUST_TOPICS}
    for rel in list_md(docs_root, "software/rust"):
        sub = rel[len("software/rust/"):]
        parts = sub.split("/")
        top = parts[0]
        is_index = len(parts) == 1 or parts[-1].startswith("index.")
        base = os.path.basename(rel)
        round_id = "R02" if base.startswith("r02-") else "R01"
        # 以 frontmatter round 为准（索引页也覆盖）
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm = parse_frontmatter(text)[0]
        if str(fm.get("round") or "").upper() == "R02":
            round_id = "R02"
        if top in chapter_map:
            cid, ctitle = chapter_map[top]
            extra = {"column": "software/rust", "chapter": cid, "chapter_title": ctitle,
                     "kind": "nav_index" if is_index else "content", "rounds": [round_id],
                     "round": round_id}
        elif top in topic_map:
            title, rnd, tid = topic_map[top]
            extra = {"column": "software/rust", "chapter": tid, "topic_round": rnd,
                     "kind": "nav_index" if is_index else "content", "rounds": [round_id],
                     "round": round_id}
        else:
            extra = {"column": "software/rust", "chapter": "OTHER", "kind": "nav_index" if is_index else "content",
                     "rounds": [round_id], "round": round_id}
        entry, fm2, body = make_entry(docs_root, rel, "B", extra)
        entry["points"] = 0 if is_index else count_points("B", body)
        entry["round_points"] = {round_id: entry["points"]}
        entry["points_by_round"] = {round_id: entry["points"]}
        entry["round_modes"] = {round_id: "new"}
        entry["round_kinds"] = {round_id: "new"}
        entry["topic_tags"] = topic_tags(entry["title"], body)
        if is_index:
            entry["is_nav_index"] = True
            nav_pages.append(entry)
        else:
            content.append(entry)
    return content, nav_pages


def collect_platforms(docs_root):
    root = os.path.join(docs_root, "cheatsheets", "platforms")
    sheets, nav_pages = [], []
    if not os.path.isdir(root):
        return sheets, nav_pages
    for rel in list_md(docs_root, "cheatsheets/platforms"):
        sub = rel[len("cheatsheets/platforms/"):]
        parts = sub.split("/")
        platform = parts[0] if len(parts) > 1 else "root"
        base = os.path.basename(rel)
        is_index = base.startswith("index.")
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm0 = parse_frontmatter(text)[0]
        round_id = "R02" if (base.startswith("r02-") or str(fm0.get("round") or "").upper() == "R02") else "R01"
        extra = {"column": "cheatsheets/platforms", "platform": platform,
                 "kind": "nav_index" if is_index else "sheet", "rounds": [round_id], "round": round_id}
        entry, fm, body = make_entry(docs_root, rel, "C", extra)
        entry["points"] = 0 if is_index else count_points("C", body)
        entry["round_points"] = {round_id: entry["points"]}
        entry["points_by_round"] = {round_id: entry["points"]}
        entry["round_modes"] = {round_id: "new"}
        entry["round_kinds"] = {round_id: "new"}
        entry["topic_tags"] = topic_tags(entry["title"], body)
        if is_index:
            entry["is_nav_index"] = True
            nav_pages.append(entry)
        else:
            sheets.append(entry)
    return sheets, nav_pages


def collect_ai(docs_root):
    root = os.path.join(docs_root, "ai-coding")
    entries = []
    if not os.path.isdir(root):
        return entries
    for rel in list_md(docs_root, "ai-coding"):
        sub = rel[len("ai-coding/"):]
        parts = sub.split("/")
        base = os.path.basename(rel)
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm0, body = parse_frontmatter(text)
        tags = fm0.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags_l = [str(t).lower() for t in tags]
        is_new_file = base.startswith("r02-")
        is_extra_deepen_r02 = base.startswith("r02-deepen-")
        in_r02 = (is_new_file or "round/r02" in tags_l
                  or str(fm0.get("round") or "").upper() == "R02"
                  or "R02" in str(fm0.get("deepened_in_r02") or "")
                  or ("R02" in str(fm0.get("deepened_in") or "") and base.startswith("r02-")))
        in_r01 = (not is_new_file) and (("round/r01" in tags_l) or str(fm0.get("round") or "").upper() == "R01" or not in_r02)
        # 对 R01 独立深化/原位页保留原有分类
        is_r01_deepen = (not is_new_file) and (base.startswith("r01-deepen") or "deepen" in base.lower() or "深化" in body[:200])
        if len(parts) == 1:
            doc_id = rel[: -len(os.path.splitext(rel)[1])]
            module = "D01" if doc_id in {"ai-coding/index", "ai-coding/workflow"} else "D02"
            module_dir = "top"
        else:
            module_dir = parts[0]
            m = re.match(r"d(\d{2})", module_dir)
            module = f"D{int(m.group(1)):02d}" if m else "D00"
        rounds = []
        if in_r01:
            rounds.append("R01")
        if in_r02:
            rounds.append("R02")
        primary = "R02" if in_r02 else "R01"
        modes, kinds, points = {}, {}, {}
        # R01 口径
        if in_r01:
            if len(parts) == 1:
                kinds["R01"], modes["R01"] = "deepen", "inplace"
            elif is_r01_deepen:
                kinds["R01"], modes["R01"] = "deepen", "extra_deepen"
            else:
                kinds["R01"], modes["R01"] = "new", "new"
            if in_r02 and not is_new_file:
                # 原位补强页：R01 要点按 R02 区块前正文计（保持 R01 基线口径）
                m2 = re.search(r"(?m)^##\s*第\s*2\s*层\s*R02", body)
                seg_r01 = body[:m2.start()] if m2 else body
                points["R01"] = count_points("D", seg_r01)
            else:
                points["R01"] = count_points("D", body)
        # R02 口径
        if in_r02:
            if is_new_file:
                if is_extra_deepen_r02:
                    kinds["R02"], modes["R02"] = "deepen", "extra_deepen"
                else:
                    kinds["R02"], modes["R02"] = "new", "new"
                points["R02"] = count_points_d_new(body)
            else:
                kinds["R02"], modes["R02"] = "deepen", "inplace"
                m2 = re.search(r"(?m)^##\s*第\s*2\s*层\s*R02", body)
                seg_r02 = body[m2.start():] if m2 else body
                points["R02"] = count_points_d_new(seg_r02)
        extra = {"column": "ai-coding", "module": module, "module_dir": module_dir,
                 "kind": kinds[primary], "mode": modes[primary], "rounds": rounds, "round": primary,
                 "round_modes": modes, "round_kinds": kinds, "points": points[primary],
                 "round_points": points, "points_by_round": points}
        entry, fm, body2 = make_entry(docs_root, rel, "D", extra)
        entry["topic_tags"] = topic_tags(entry["title"], body2)
        entries.append(entry)
    return entries


def stats_for_round(entries, round_id):
    es = [e for e in entries if round_id in e.get("rounds", [e.get("round")])]
    return {
        "count": len(es),
        "new": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "new" or e.get("kind") == "new"),
        "deepen": sum(1 for e in es if not (e.get("round_modes", {}).get(round_id) == "new" or (round_id == e.get("round") and e.get("kind") == "new" and round_id not in e.get("round_modes", {})))),
        "inplace": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "inplace"),
        "extra_deepen": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "extra_deepen"),
        "points": sum(int(e.get("round_points", {}).get(round_id, e.get("points") if round_id == e.get("round") else 0) or 0) for e in es),
        "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in es),
        "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in es), default=0),
    }


def snapshot_nine_subjects(docs_root):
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
                files.append({"path": rel, "size": st.st_size, "mtime": int(st.st_mtime),
                              "sha256": hashlib.sha256(open(absf, "rb").read()).hexdigest()})
    idx = os.path.join(docs_root, "cheatsheets", "index.md")
    if os.path.isfile(idx):
        st = os.stat(idx)
        files.append({"path": "cheatsheets/index.md", "size": st.st_size, "mtime": int(st.st_mtime),
                      "sha256": hashlib.sha256(open(idx, "rb").read()).hexdigest()})
    files.sort(key=lambda x: x["path"])
    tree_hash = hashlib.sha256("\n".join(f"{x['path']}:{x['sha256']}" for x in files).encode("utf-8")).hexdigest()
    return {"file_count": len(files), "tree_sha256": tree_hash, "max_mtime": max((x["mtime"] for x in files), default=0), "files": files}


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
    return os.path.getsize(path)


def first_doc_route(entries, prefix):
    for e in sorted(entries, key=lambda x: x["rel_path"]):
        if e["rel_path"].startswith(prefix):
            return e["route"]
    return None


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
    all_content = a_entries + rust_entries + ai_entries + platform_entries
    # ---- 标签规范化：分轮标签、分支标签、主题分面 ----
    for e in all_content:
        tags = list(e.get("tags", []))
        low = {str(t).lower() for t in tags}
        btag = f"branch/{e['branch'].lower()}"
        if btag not in tags:
            tags.append(btag)
        for r in e.get("rounds", [e.get("round")]):
            rt = f"round/{r.lower()}"
            if rt not in {str(t).lower() for t in tags}:
                tags.append(rt)
        for tt in e.get("topic_tags", []):
            if tt not in tags:
                tags.append(tt)
        e["tags"] = tags
        e["branch_tag"] = btag
        e["round_tags"] = [f"round/{r.lower()}" for r in e.get("rounds", [e.get("round")])]
        e["topic_tags"] = sorted(set(e.get("topic_tags", []) + [t for t in tags if t.startswith("topic/")]))
    tag_counts = Counter()
    for e in all_content:
        for t in e.get("tags", []):
            tag_counts[t] += 1

    shard_meta = {}
    shard_dir = os.path.join(out_dir, "entries")
    os.makedirs(shard_dir, exist_ok=True)
    for name, items in shards.items():
        fpath = os.path.join(shard_dir, f"{name}.json")
        size = write_json(fpath, {"schema_version": SCHEMA_VERSION, "round": ROUND, "column": name, "count": len(items), "entries": items})
        shard_meta[name] = {"file": f"entries/{name}.json", "count": len(items), "bytes": size}


    # ---- 去重与空壳 ----
    path_c = Counter(e["path"] for e in all_content)
    docid_c = Counter(e["doc_id"] for e in all_content)
    title_c = Counter(e["title"] for e in all_content)
    sha_c = Counter(e["body_sha256"] for e in all_content)
    dup_paths = [k for k, v in path_c.items() if v > 1]
    dup_docids = [k for k, v in docid_c.items() if v > 1]
    dup_titles = [k for k, v in title_c.items() if v > 1]
    dup_shas = [k for k, v in sha_c.items() if v > 1]
    empty_shell = [e["path"] for e in all_content if int(e.get("cjk_chars") or 0) < 200]
    token_bad = [e["path"] for e in all_content if int(e.get("cjk_chars") or 0) >= 200 and re.search(r"\bTODO\b|待补充|待填写|占位页|placeholder\s+page", e["title"], re.I)]

    # ---- A 栏目/子批次树（分 R01/R02） ----
    a_by_col = {}
    for col in A_COLUMNS:
        col_entries = [e for e in a_entries if e["column"] == col]
        col_r01 = [e for e in col_entries if "R01" in e["rounds"]]
        col_r02 = [e for e in col_entries if "R02" in e["rounds"]]
        batches = {}
        for round_id, subset in (("R01", col_r01), ("R02", col_r02)):
            bmap = defaultdict(list)
            for e in subset:
                sid = e.get("round_subbatches", {}).get(round_id) or e.get("subbatch") or "INPLACE"
                bmap[sid].append(e)
            blist = []
            for b in sorted(bmap):
                es = bmap[b]
                blist.append({
                    "id": b, "label": A_BATCH_LABELS.get(b, b if b != "INPLACE" else "原位深化"),
                    "count": len(es),
                    "new": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "new"),
                    "deepen": sum(1 for e in es if e.get("round_modes", {}).get(round_id) != "new"),
                    "inplace": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "inplace"),
                    "extra_deepen": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "extra_deepen"),
                    "points": sum(int(e.get("round_points", {}).get(round_id, 0) or 0) for e in es),
                    "first_doc": es[0]["rel_path"] if es else None,
                })
            batches[round_id] = blist
        label = {"hardware": "硬件开发", "software": "软件编程", "course": "完整教程", "chips": "其他芯片", "reference": "速查表", "quickstart": "快速上手"}[col]
        a_by_col[col] = {
            "label": label, "planned": A_PLAN[col], "home": f"docs/{col}/index.mdx",
            "shard": shard_meta[col]["file"], "count": len(col_entries),
            "r01": stats_for_round(col_entries, "R01"), "r02": stats_for_round(col_entries, "R02"),
            "cumulative": stats_for_round(col_entries, "R01"),
            "r01_batches": batches["R01"], "r02_batches": batches["R02"],
            "first_r02_batch_doc": next((b["first_doc"] for b in batches["R02"] if b["first_doc"]), None),
        }
        # 修正 cumulative 为累计全量
        a_by_col[col]["cumulative"] = {
            "count": len(col_entries), "new": len(col_entries) - sum(1 for e in col_entries if "deepen" in e.get("mode", "") or "deepen" in e.get("kind", "")),
            "deepen": sum(1 for e in col_entries if "deepen" in e.get("kind", "") or "deepen" in e.get("mode", "")),
            "points": sum(int(e.get("points") or 0) for e in col_entries),
            "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in col_entries),
            "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in col_entries), default=0),
        }

    # ---- Rust 树 ----
    rust_by_ch = defaultdict(list)
    for e in rust_entries:
        rust_by_ch[e["chapter"]].append(e)
    rust_chapters = []
    for slug, label in RUST_CHAPTERS:
        cid = label.split(" ")[0]
        es = sorted(rust_by_ch.get(cid, []), key=lambda x: x["rel_path"])
        r01 = [e for e in es if "R01" in e.get("rounds", [e["round"]])]
        r02 = [e for e in es if "R02" in e.get("rounds", [e["round"]])]
        rust_chapters.append({
            "id": cid, "title": label, "dir": slug, "index": f"software/rust/{slug}/index.mdx",
            "section_count": len(es), "r01_count": len(r01), "r02_count": len(r02),
            "points": sum(int(e.get("points") or 0) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    rust_topics = []
    for slug, label, rnd, tid in RUST_TOPICS:
        es = sorted([e for e in rust_by_ch.get(tid, []) if e.get("topic_round") == rnd or (rnd == "R01" and "R01" in e.get("rounds", [])) or (rnd == "R02" and "R02" in e.get("rounds", []))], key=lambda x: x["rel_path"])
        # 若章节归属为 X-0x，按目录名精确筛选
        es = [e for e in es if e["rel_path"].startswith(f"software/rust/{slug}/")]
        rust_topics.append({
            "id": tid, "title": label, "dir": slug, "round": rnd,
            "index": f"software/rust/{slug}/index.mdx", "section_count": len(es),
            "points": sum(int(e.get("points") or 0) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    rust_tree = {
        "planned": 820, "home": "docs/software/rust/index.mdx",
        "content_count": len(rust_entries), "nav_index_count": len(rust_nav),
        "r01": stats_for_round(rust_entries, "R01"), "r02": stats_for_round(rust_entries, "R02"),
        "stats": {"count": len(rust_entries), "points": sum(int(e.get("points") or 0) for e in rust_entries),
                  "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in rust_entries), default=0),
                  "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in rust_entries)},
        "chapters": rust_chapters, "topics": rust_topics,
    }

    # ---- C 平台树 ----
    c_by_platform = defaultdict(list)
    for e in platform_entries:
        c_by_platform[e["platform"]].append(e)
    platform_groups = []
    for slug, label in PLATFORMS:
        es = sorted(c_by_platform.get(slug, []), key=lambda x: x["rel_path"])
        r01 = [e for e in es if "R01" in e.get("rounds", [e["round"]])]
        r02 = [e for e in es if "R02" in e.get("rounds", [e["round"]])]
        platform_groups.append({
            "id": slug, "label": label, "planned": 3330 // 9,
            "count": len(es), "r01_count": len(r01), "r02_count": len(r02),
            "points": sum(int(e.get("points") or 0) for e in es),
            "index": f"cheatsheets/platforms/{slug}/index.md",
            "first_doc": es[0]["rel_path"] if es else None,
            "sheet_types": dict(Counter(str(e.get("sheet_type") or "") for e in es)),
            "sheet_types_r02": dict(Counter(str(e.get("sheet_type") or "") for e in r02)),
        })
    platforms_tree = {
        "present": bool(platform_entries), "status": "ready" if platform_entries else "pending",
        "planned": 3330, "home": "docs/cheatsheets/platforms/index.md",
        "sheet_count": len(platform_entries), "nav_index_count": len(platform_nav),
        "r01": stats_for_round(platform_entries, "R01"), "r02": stats_for_round(platform_entries, "R02"),
        "stats": {"count": len(platform_entries), "points": sum(int(e.get("points") or 0) for e in platform_entries)},
        "groups": platform_groups,
    }

    # ---- D AI 树 ----
    ai_by_mod = defaultdict(list)
    for e in ai_entries:
        ai_by_mod[e["module"]].append(e)
    ai_modules = []
    for prefix, label, dirname in AI_MODULES:
        mid = prefix.upper()
        es = sorted(ai_by_mod.get(mid, []), key=lambda x: x["rel_path"])
        ai_modules.append({
            "id": mid, "label": label, "dir": dirname,
            "planned": 120 if mid == "D01" else 130 if mid == "D02" else 210 if mid == "D03" else 40 if mid == "D04" else 20,
            "count": len(es),
            "r01_count": sum(1 for e in es if "R01" in e.get("rounds", [e["round"]])),
            "r02_count": sum(1 for e in es if "R02" in e.get("rounds", [e["round"]])),
            "new": sum(1 for e in es if e.get("kind") == "new"),
            "deepen": sum(1 for e in es if e.get("kind") == "deepen"),
            "points": sum(int(e.get("points") or 0) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    ai_tree = {
        "planned": 820, "present": bool(ai_entries), "status": "ready" if ai_entries else "pending",
        "home": "docs/ai-coding/index.mdx",
        "r01": stats_for_round(ai_entries, "R01"), "r02": stats_for_round(ai_entries, "R02"),
        "stats": {"count": len(ai_entries), "points": sum(int(e.get("points") or 0) for e in ai_entries),
                  "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in ai_entries), default=0)},
        "modules": ai_modules, "existing_pages": ["index.mdx", "prompting.mdx", "workflow.mdx", "pitfalls.mdx"],
    }

    # ---- 汇总统计 ----
    branch_round_stats = {
        "A": {"R01": stats_for_round(a_entries, "R01"), "R02": stats_for_round(a_entries, "R02")},
        "B": {"R01": stats_for_round(rust_entries, "R01"), "R02": stats_for_round(rust_entries, "R02")},
        "C": {"R01": stats_for_round(platform_entries, "R01"), "R02": stats_for_round(platform_entries, "R02")},
        "D": {"R01": stats_for_round(ai_entries, "R01"), "R02": stats_for_round(ai_entries, "R02")},
    }
    # R01 基线修正：R01 的 D 点数为 R01 index 记载 6528（由现有 820 页实际核心要点计数得到）
    round_summary = {}
    for r in ("R01", "R02"):
        counts = {b: branch_round_stats[b][r]["count"] for b in "ABCD"}
        pts = {b: branch_round_stats[b][r]["points"] for b in "ABCD"}
        round_summary[r] = {
            "A": counts["A"], "B": counts["B"], "C": counts["C"], "D": counts["D"],
            "content_units": sum(counts.values()), "points": sum(pts.values()),
            "cheatsheets": counts["C"], "long_form_pages": counts["A"] + counts["B"] + counts["D"],
            "branch_points": pts,
        }
    content_units = len(all_content)
    build_excluded = [e["path"] for e in all_content if e.get("site_build_included") is False]
    total_points_unique = sum(int(e.get("points") or 0) for e in all_content)
    site_total_docs = len(list_md(docs_root))
    total_md_on_disk = 0
    for dp, dns, fns in os.walk(docs_root):
        dns[:] = [d for d in dns if not d.startswith(".")]
        total_md_on_disk += sum(1 for f in fns if EXT_RE.search(f))

    nine = snapshot_nine_subjects(docs_root)
    baseline_path = os.path.join(out_dir, "nine-subjects-baseline.json")
    baseline = json.load(open(baseline_path, encoding="utf-8")) if os.path.isfile(baseline_path) else None
    if baseline is None:
        write_json(baseline_path, {**nine, "description": "九科目录（docs/subjects/** 与九科速查表目录）只读基线快照"})
        baseline = nine
    baseline_ok = baseline.get("tree_sha256") == nine["tree_sha256"]
    cutoff = dt.datetime(2026, 12, 16, 0, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
    nine_mod = sum(1 for x in nine["files"] if x["mtime"] > cutoff)

    gen_seconds = round(time.time() - t0, 2)
    generated_at = now_iso()
    tags_filters = {
        "round": ["round/r01", "round/r02"],
        "branch": ["branch/a", "branch/b", "branch/c", "branch/d"],
        "category": sorted({str(e.get("category") or "") for e in all_content if e.get("category")}),
        "module": sorted({t for t in tag_counts if t.startswith("module/")}),
        "chapter": sorted({t for t in tag_counts if t.startswith("chapter/")}),
        "platform": sorted({t for t in tag_counts if t.startswith("platform/")}),
        "sheet_type": sorted({t for t in tag_counts if t.startswith("sheet-type/") or t.startswith("sheet_type/")}),
        "topic": ["topic/gpio", "topic/interrupt", "topic/timer"],
    }
    index_obj = {
        "schema_version": SCHEMA_VERSION, "generated_by": "tools/gen_r02_index.py",
        "generated_at": generated_at,
        "site": {"url": "https://study.chennet.dpdns.org", "framework": "Docusaurus 3.10.2", "docs_root": "docs", "route_base": "/docs/"},
        "layer": LAYER, "round": ROUND, "theme": THEME,
        "description": "第 2 层 R02 全站结构索引：R01+R02 累计内容页、R02 分轮真实计数、六栏目/Rust/AI/平台导航、标签分面、去重与分片校验；九科只读不计数。",
        "rounds": ["R01", "R02"],
        "counts": {
            "site_total_docs": site_total_docs,
            "site_total_md_files_on_disk": total_md_on_disk,
            "content_units": content_units,
            "content_units_r02_planned": 11690,
            "content_units_r02_actual": round_summary["R02"]["content_units"],
            "content_units_r01_actual": round_summary["R01"]["content_units"],
            "site_build_included_units": content_units - len(build_excluded),
            "site_build_excluded_units": build_excluded,
            "long_form_pages": sum(1 for e in all_content if e["branch"] in ("A", "B", "D")),
            "cheatsheets": len(platform_entries),
            "points_unique": total_points_unique,
            "points_by_round": {r: round_summary[r]["points"] for r in ("R01", "R02")},
            "counts_by_round": round_summary,
        },
        "branches": {
            "A": {"name": "软硬件 wiki 扩充与新写", "planned_r02": 6720,
                  "count": len(a_entries), "r01": branch_round_stats["A"]["R01"], "r02": branch_round_stats["A"]["R02"],
                  "columns": a_by_col, "shard": "entries/<column>.json"},
            "B": {"name": "完整 Rust 教程", "planned_r02": 820, "count": len(rust_entries),
                  "r01": branch_round_stats["B"]["R01"], "r02": branch_round_stats["B"]["R02"], "tree": rust_tree},
            "C": {"name": "多平台硬件速查表", "planned_r02": 3330, "count": len(platform_entries),
                  "r01": branch_round_stats["C"]["R01"], "r02": branch_round_stats["C"]["R02"], "tree": platforms_tree},
            "D": {"name": "AI 辅助开发扩充", "planned_r02": 820, "count": len(ai_entries),
                  "r01": branch_round_stats["D"]["R01"], "r02": branch_round_stats["D"]["R02"], "tree": ai_tree},
        },
        "by_round": round_summary,
        "tags": {"counts": dict(tag_counts.most_common()), "filters": tags_filters},
        "duplicates": {
            "path": dup_paths[:20], "doc_id": dup_docids[:20], "title": dup_titles[:20],
            "body_sha256_count": len(dup_shas), "body_sha256_sample": dup_shas[:10],
            "empty_shell_count": len(empty_shell), "empty_shell_sample": empty_shell[:20],
            "token_placeholder_count": len(token_bad),
        },
        "entry_shards": shard_meta,
        "nine_subjects": {
            "tree_sha256": nine["tree_sha256"], "file_count": nine["file_count"],
            "baseline_match": baseline_ok, "files_modified_after_r01_start": nine_mod,
        },
        "generation": {"seconds": gen_seconds, "sharding": "9 个分片 entries/<name>.json，按栏目/rust/ai-coding/platforms 懒加载"},
    }

    # ---- nav.json ----
    r02_ref_route = first_doc_route(a_entries, "reference/r02-rf01-gpio-index/") or "/docs/reference/"
    nav_obj = {
        "schema_version": SCHEMA_VERSION, "generated_by": "tools/gen_r02_index.py",
        "generated_at": generated_at, "round": ROUND, "site": "https://study.chennet.dpdns.org",
        "top_nav": {
            "columns": [{"id": col, "label": a_by_col[col]["label"], "home": f"/docs/{col}/",
                         "r01_count": a_by_col[col]["r01"]["count"], "r02_count": a_by_col[col]["r02"]["count"],
                         "total_count": a_by_col[col]["count"]} for col in A_COLUMNS],
            "rust": {"label": "Rust 教程", "home": "/docs/software/rust/", "sections": len(rust_entries),
                     "sections_r02": branch_round_stats["B"]["R02"]["count"], "sidebar": "rustTutorialSidebar"},
            "ai": {"label": "AI 辅助开发", "home": "/docs/ai-coding/", "pages": len(ai_entries),
                   "pages_r02": branch_round_stats["D"]["R02"]["count"], "sidebar": "aiSidebar"},
            "platforms": {"label": "多平台硬件速查表", "home": "/docs/cheatsheets/platforms/",
                          "sheets": len(platform_entries), "sheets_r02": branch_round_stats["C"]["R02"]["count"],
                          "sidebar": "referenceSidebar"},
        },
        "columns": {
            col: {
                "label": a_by_col[col]["label"], "home": f"docs/{col}/index.mdx",
                "sidebar": {"hardware": "hardwareSidebar", "software": "softwareSidebar", "course": "espSidebar",
                            "chips": "othersSidebar", "reference": "referenceSidebar", "quickstart": "espSidebar"}[col],
                "count": a_by_col[col]["count"],
                "r01": a_by_col[col]["r01"], "r02": a_by_col[col]["r02"],
                "r01_batches": a_by_col[col]["r01_batches"], "r02_batches": a_by_col[col]["r02_batches"],
            } for col in A_COLUMNS
        },
        "rust": {
            "home": "docs/software/rust/index.mdx", "sidebar": "rustTutorialSidebar",
            "content_count": len(rust_entries), "nav_index_count": len(rust_nav),
            "r01_count": branch_round_stats["B"]["R01"]["count"], "r02_count": branch_round_stats["B"]["R02"]["count"],
            "chapters": rust_chapters, "topics": rust_topics,
        },
        "ai": {
            "home": "docs/ai-coding/index.mdx", "sidebar": "aiSidebar", "status": ai_tree["status"],
            "content_count": len(ai_entries), "r01_count": branch_round_stats["D"]["R01"]["count"],
            "r02_count": branch_round_stats["D"]["R02"]["count"],
            "existing_pages": ai_tree["existing_pages"], "modules": ai_modules,
        },
        "platforms": {
            "home": "docs/cheatsheets/platforms/index.md", "sidebar": "referenceSidebar",
            "status": platforms_tree["status"], "sheet_count": len(platform_entries),
            "r01_count": branch_round_stats["C"]["R01"]["count"], "r02_count": branch_round_stats["C"]["R02"]["count"],
            "groups": platform_groups, "r02_topic": "GPIO / 中断 / 定时器 / PWM / 低功耗",
        },
        "cross_links": {
            "columns": [f"/docs/{c}/" for c in A_COLUMNS], "rust": "/docs/software/rust/",
            "ai": "/docs/ai-coding/", "platforms": "/docs/cheatsheets/platforms/",
            "reference_r02": r02_ref_route,
            "reference_r01": first_doc_route(a_entries, "reference/r01-rf01-cheatsheet-index/") or "/docs/reference/",
            "search": "/search/",
        },
        "search": {
            "engine": "@easyops-cn/docusaurus-search-local", "language": ["zh", "en"],
            "zh_user_dict": "static/data/zh-user-dict.txt", "index_docs": True, "index_pages": True,
            "docsRouteBasePath": ["docs"], "hashed": True,
        },
        "entry_shards": shard_meta,
    }

    # ---- manifest.json ----
    manifest_obj = {
        "schema_version": SCHEMA_VERSION, "name": "study-wiki-site", "generated_by": "tools/gen_r02_index.py",
        "generated_at": generated_at, "layer": LAYER, "round": ROUND, "theme": THEME,
        "site_url": "https://study.chennet.dpdns.org", "validator_version": "r02-structure-v1",
        "counts": index_obj["counts"],
        "branch_status": {
            "A": {"count": len(a_entries), "r01": branch_round_stats["A"]["R01"]["count"],
                  "r02": branch_round_stats["A"]["R02"]["count"], "planned_r02": 6720},
            "B": {"count": len(rust_entries), "r01": branch_round_stats["B"]["R01"]["count"],
                  "r02": branch_round_stats["B"]["R02"]["count"], "planned_r02": 820},
            "C": {"count": len(platform_entries), "r01": branch_round_stats["C"]["R01"]["count"],
                  "r02": branch_round_stats["C"]["R02"]["count"], "planned_r02": 3330, "status": platforms_tree["status"]},
            "D": {"count": len(ai_entries), "r01": branch_round_stats["D"]["R01"]["count"],
                  "r02": branch_round_stats["D"]["R02"]["count"], "planned_r02": 820, "status": ai_tree["status"]},
        },
        "navigation": {
            "sidebars": ["softwareSidebar", "hardwareSidebar", "espSidebar", "othersSidebar",
                         "rustTutorialSidebar", "aiSidebar", "referenceSidebar"],
            "rust_chapters": len([c for c in rust_chapters if c["section_count"] > 0]),
            "rust_topics": len([t for t in rust_topics if t["section_count"] > 0]),
            "ai_modules": len([m for m in ai_modules if m["count"] > 0]),
            "platform_groups": len([g for g in platform_groups if g["count"] > 0]),
        },
        "search": nav_obj["search"], "entry_shards": shard_meta,
        "generation_seconds": gen_seconds,
        "nine_subjects": {"tree_sha256": nine["tree_sha256"], "baseline_match": baseline_ok, "files_modified_after_r01_start": nine_mod},
        "deploy_note": "R02 只生成索引与构建准备，不运行全量 npm run build、不推送、不部署；发布流程见 PROJECT.md 与 docs/结构与工具链说明（第2层·R02）.md",
    }

    sizes = {
        "index.json": write_json(os.path.join(out_dir, "index.json"), index_obj),
        "nav.json": write_json(os.path.join(out_dir, "nav.json"), nav_obj),
        "manifest.json": write_json(os.path.join(out_dir, "manifest.json"), manifest_obj),
    }
    print(json.dumps({
        "ok": True, "generated_at": generated_at, "seconds": gen_seconds,
        "counts": index_obj["counts"],
        "branches": {k: {"count": v["count"], "r01": v["r01"]["count"], "r02": v["r02"]["count"]} for k, v in index_obj["branches"].items()},
        "duplicates": {"path": len(dup_paths), "doc_id": len(dup_docids), "title": len(dup_titles), "body_sha256": len(dup_shas), "empty_shell": len(empty_shell)},
        "shards": {k: {"count": v["count"], "bytes": v["bytes"]} for k, v in shard_meta.items()},
        "files": sizes,
        "nine_subjects": {"files": nine["file_count"], "baseline_match": baseline_ok, "modified_after_r01_start": nine_mod},
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
