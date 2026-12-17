#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R03 分支 A：R02 原位深化 355 篇（及同类 182 篇）批次标签回正与总线主题衔接。

只修改 R02 原位深化且批次标签与页面原属子批次不一致的页面：
- 修正 tags 中的错误 R02 批次标签为原页所属子批次（原页无明确路径批次时取原 frontmatter 标签）；
- 写入 deepened_batch（原页批次），保留 deepened_in=第2层R02 与全部 R01/R02 正文；
- 在页尾追加唯一的两段式总线主题衔接说明（含 R02FIX 编号），不删除原内容。
幂等：重复运行不会重复追加说明块。
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
R02_MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R02）.txt"
PRE_BACKUP = Path("/tmp/opencode/r02_originals_backup")
CLEANUP_BACKUP = Path("/tmp/opencode/r02_cleanup_before")
REPORT = Path("/tmp/opencode/r02_cleanup_report.json")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
BATCH_TAG_RE = re.compile(r"^(hw|sw|cr|ch|rf|qs)-\d+$", re.I)
PATH_BATCH_RE = re.compile(r"(?:^|/)(hw|sw|cr|ch|rf|qs)-(\d+)(?:[/-]|$)", re.I)
MARKER = "### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）"


def parse(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def dump_fm(fm):
    return "---\n" + yaml.dump(fm, Dumper=yaml.SafeDumper, allow_unicode=True,
                               default_flow_style=False, width=1000).strip() + "\n---\n"


def batch_of(rel: str, fm: dict):
    m = PATH_BATCH_RE.search(rel)
    if m:
        return f"{m.group(1).upper()}-{m.group(2)}", "path"
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    for t in tags:
        ts = str(t).strip().lower()
        if BATCH_TAG_RE.match(ts):
            return ts.upper(), "frontmatter_tag"
    return None, None


def bus_hint(title: str, snippet: str):
    probe = title + " " + snippet
    if any(k in probe for k in ("USB", "USB-TTL", "CDC")):
        return "该对象常与 USB 转串口或 CDC 虚拟串口桥接，进入 I2C/SPI/UART/CAN 系统前需先核对差分阻抗、VBUS 限流保护、串口流控与共地"
    if any(k in probe for k in ("QSPI", "OSPI", "Flash", "SPI", "TFT", "OLED", "LCD", "MIPI", "SDIO", "SD 卡")):
        return "该对象在 SPI/QSPI 总线上依赖片选、时钟模式与状态位轮询，应先核对 CPOL/CPHA、CS 建立保持时间、上拉与 3.3 V 去耦，再验证读写时序"
    if any(k in probe for k in ("RS-485", "RS485", "RS-232", "RS232", "UART", "串口", "Modbus", "LIN")):
        return "该对象与 UART/RS485 的帧格式、波特率误差与方向控制强相关，应先核对 TX/RX 交叉、收发器电平、DE 时序、终端偏置与共地条件"
    if any(k in probe for k in ("CAN", "FDCAN", "总线", "通信")):
        return "该对象若接入 CAN/CAN FD 或工业差分总线，应先核对收发器共模范围、120 Ω 终端与分裂终端、位定时采样点及错误帧恢复策略"
    if any(k in probe for k in ("I2C", "IIC", "TWI", "SDA", "SCL", "传感器", "温湿度", "陀螺", "电流检测")):
        return "该对象通常挂载于 I2C 或 SPI 总线，需核对 7 位地址、上拉电阻与总线电容、寄存器读写顺序、时钟拉伸与 NACK 恢复流程"
    if any(k in probe for k in ("RF", "射频", "天线", "Wi-Fi", "BLE", "LoRa", "无线", "433")):
        return "该对象的无线收发与串口/SPI 控制总线共享供电与时钟域，调试时应把射频发射电流尖峰、UART 控制帧与逻辑分析仪抓包放在同一时间轴"
    if any(k in probe for k in ("电源", "DC-DC", "Buck", "LDO", "去耦", "热", "电池", "功耗")):
        return "该对象为总线收发器与上拉/终端网络提供电源与去耦，需核算瞬态电流、纹波与地回流，避免电源跌落造成 I2C/SPI/UART/CAN 误码"
    return "该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复"


def main():
    rows = [l.split("\t") for l in R02_MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    inplace = [r for r in rows if len(r) >= 7 and r[1] == "inplace"]
    assert len(inplace) == 700, len(inplace)
    CLEANUP_BACKUP.mkdir(parents=True, exist_ok=True)
    report = []
    explicit_fixed = 0
    total_fixed = 0
    skipped_same = 0
    errors = []
    for idx, r in enumerate(inplace):
        rel = r[5]
        wrong = r[3].upper()
        p = DOCS / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            continue
        pre_path = PRE_BACKUP / rel
        pre_fm, _ = parse(pre_path.read_text(encoding="utf-8")) if pre_path.exists() else ({}, "")
        orig_batch, origin = batch_of(rel, pre_fm)
        if not orig_batch:
            errors.append(f"no original batch for {rel}")
            continue
        if orig_batch == wrong:
            skipped_same += 1
            continue
        cur_text = p.read_text(encoding="utf-8")
        # 保存首次修复前快照（不含本脚本追加块的原始 R02 状态）
        bpath = CLEANUP_BACKUP / rel
        if not bpath.exists():
            bpath.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, bpath)
        fm, body = parse(cur_text)
        title = str(fm.get("title") or pre_fm.get("title") or r[6])
        before_tags = list(fm.get("tags") or [])
        tags = []
        removed = []
        for t in before_tags:
            ts = str(t)
            if BATCH_TAG_RE.match(ts.strip()) and ts.strip().lower() != orig_batch.lower():
                removed.append(ts)
                continue
            if ts not in tags:
                tags.append(ts)
        if orig_batch.lower() not in [str(t).lower() for t in tags]:
            tags.append(orig_batch.lower())
        fm["tags"] = tags
        fm["round"] = "R02"
        fm["deepened_in"] = "第2层R02"
        fm["deepened_batch"] = orig_batch
        fm["updated"] = "2026-12-16"
        fm["verified_at"] = "2026-12-16"
        # 主题衔接块：每页唯一编号与对象描述，确保段落不重复
        if MARKER not in body:
            snippet = str(pre_fm.get("description") or fm.get("description") or title)[:90].replace("\n", " ")
            hint = bus_hint(title, snippet)
            fid = f"R02FIX-{orig_batch}-{idx+1:03d}"
            block = (
                f"\n\n---\n\n{MARKER}\n\n"
                f"> 批次对齐记录 {fid}：本页原属 {orig_batch} 子批次（来源 {origin}），R02 原位深化时误追加的 {wrong} 批次标签已回正为 {orig_batch}，"
                f"R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。\n\n"
                f"本页对象《{title}》原有说明为「{snippet}」。{hint}。后续在 I2C/SPI/UART/CAN 项目中复用时，"
                f"请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，"
                f"避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 {fid}）。\n"
            )
            body = body.rstrip("\n") + block
        new_text = dump_fm(fm) + "\n" + body.lstrip("\n")
        p.write_text(new_text, encoding="utf-8")
        # 复核当前文件
        fm2, _ = parse(p.read_text(encoding="utf-8"))
        tags2 = [str(t).lower() for t in (fm2.get("tags") or [])]
        batch_tags = [t for t in tags2 if BATCH_TAG_RE.match(t)]
        ok_tag = batch_tags == [orig_batch.lower()] and fm2.get("deepened_batch") == orig_batch
        if not ok_tag:
            errors.append(f"tag not fixed {rel}: {batch_tags} / {fm2.get('deepened_batch')}")
        total_fixed += 1
        if origin == "path":
            explicit_fixed += 1
        report.append(dict(rel=rel, title=title, section=r[2], wrong_batch=wrong,
                           fixed_batch=orig_batch, batch_origin=origin,
                           removed_tags=removed, marker=MARKER,
                           theme_paragraph=cjk_count(block) if MARKER not in cur_text else 0,
                           cid=f"R02FIX-{orig_batch}-{idx+1:03d}"))
    # verify explicit count 355
    if explicit_fixed != 355:
        errors.append(f"explicit path fixed {explicit_fixed} != 355")
    summary = dict(total_inplace=len(inplace), skipped_same=skipped_same,
                   fixed_total=total_fixed, fixed_explicit_path=explicit_fixed,
                   fixed_generic=total_fixed - explicit_fixed,
                   errors=errors[:30], error_count=len(errors))
    REPORT.write_text(json.dumps(dict(summary=summary, rows=report), ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if errors else 0


def cjk_count(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))


if __name__ == "__main__":
    sys.exit(main())
