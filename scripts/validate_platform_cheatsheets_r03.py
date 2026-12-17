#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2层 R03 多平台硬件速查表全量校验：配额/结构/链接/唯一性/跨系列噪音/来源/移植/总线覆盖。"""
import argparse, hashlib, json, re, sys
from pathlib import Path
from collections import Counter, defaultdict
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2
import r03_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令", "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain", "error": "error", "api": "api", "porting": "porting"}


def parse_frontmatter(txt):
    if not txt.startswith("---\n"):
        return None, txt
    end = txt.find("\n---\n", 4)
    if end < 0:
        return None, txt
    fm_txt = txt[4:end]
    body = txt[end + 5:]
    try:
        fm = yaml.safe_load(fm_txt)
    except Exception:
        return None, body
    return fm, body


def strip_code_fences(txt):
    out = []; blocks = []; inb = False; lang = ""; buf = []
    for line in txt.splitlines():
        if line.startswith("```"):
            if not inb:
                inb = True; lang = line[3:].strip(); buf = []
            else:
                blocks.append((lang, "\n".join(buf))); inb = False; lang = ""; buf = []
            out.append("")
        else:
            if inb:
                buf.append(line)
            else:
                out.append(line)
    if inb:
        blocks.append(("__UNCLOSED__", "\n".join(buf)))
    return "\n".join(out), blocks


def check_noise(txt_nocode, meta, stype, group, key, filename):
    errs = []
    if meta.get("kind") in ("cross_family", "cross_platform"):
        return errs
    forbidden = list(meta.get("forbidden", []))
    if group == "stm32":
        p = D.STM32_PARAMS.get(key, {})
        if key == "stm32-f1":
            forbidden += ["GPIO_MODER", "GPIO_PUPDR", "GPIO_AFRL", "GPIO_AFRH", "SYSCFG_EXTICR"]
        else:
            forbidden += ["AFIO", "GPIO_CRL", "GPIO_CRH", "AFIO_MAPR", "AFIO_EXTICR"]
            if key in ("stm32-l0", "stm32-l1"):
                forbidden += ["TIM1_", "BDTR", "TIM8"]
            if key == "stm32-g0":
                forbidden += ["TIM4", "TIM8", "GPIOE"]
        # header match
        expected = None
        for hm in re.findall(r'stm32[a-z0-9]+xx_hal\.h', txt_nocode):
            if key == "stm32-u0-u5":
                if hm not in ("stm32u0xx_hal.h", "stm32u5xx_hal.h"):
                    errs.append(f"header {hm}")
            elif key == "stm32-wb-wl":
                if hm not in ("stm32wbxx_hal.h", "stm32wlxx_hal.h"):
                    errs.append(f"header {hm}")
            elif key == "stm32-mp1":
                if hm != "stm32mp1xx_hal.h": errs.append(f"header {hm}")
            else:
                pref = key.split("-")[1]
                exp = f"stm32{pref}xx_hal.h"
                if hm != exp:
                    errs.append(f"header {hm} expected {exp}")
        # bus register family noise
        if p.get("i2c") == "v1":
            forbidden += ["I2C_TIMINGR", "I2C_ISR", "I2C_ICR", "I2C_RXDR", "I2C_TXDR"]
        else:
            forbidden += ["I2C_SR1", "I2C_SR2", "I2C_CCR", "I2C_TRISE"]
        if p.get("uart") == "v1":
            forbidden += ["USART_ISR", "USART_RDR", "USART_TDR"]
        else:
            forbidden += ["USART_SR", "USART_DR"]
        if p.get("can") == "bx":
            forbidden += ["FDCAN_", "HAL_FDCAN", "CAN FD", "bxCAN 不支持 CAN FD 的表述禁用"]
        elif p.get("can") == "fd":
            forbidden += ["CAN_MCR", "CAN_MSR", "CAN_TSR", "CAN_RF0R", "CAN_BTR", "HAL_CAN_", "bxCAN"]
        elif p.get("can") == "none":
            forbidden += ["FDCAN_", "HAL_FDCAN", "CAN FD", "CAN_MCR", "CAN_MSR", "CAN_TSR", "CAN_BTR", "HAL_CAN_", "bxCAN"]
    if group == "esp32" and key != "esp32-others" and meta.get("kind", "single") == "single":
        own = {"esp32-classic": ["ESP32 classic", "ESP32-classic"], "esp32-s2": ["ESP32-S2"], "esp32-s3": ["ESP32-S3"],
               "esp32-c3": ["ESP32-C3"], "esp32-c6": ["ESP32-C6"]}[key]
        allnames = ["ESP32-S2", "ESP32-S3", "ESP32-C3", "ESP32-C6", "ESP32-C2", "ESP32-C5", "ESP32-C61", "ESP32-H2", "ESP32-P4"]
        for nm in allnames:
            if nm not in own and nm in txt_nocode:
                errs.append(f"other chip {nm}")
    if group == "rp2040-rp2350":
        if key == "rp2040" and "RP2350" in txt_nocode: errs.append("RP2350 on RP2040")
        if key == "rp2350" and "RP2040" in txt_nocode: errs.append("RP2040 on RP2350")
    if group == "nrf":
        if key == "nrf52": forbidden += ["nRF5340", "nRF54", "nrfx_dppi", "GRTC"]
        if key == "nrf53": forbidden += ["nRF52840", "nRF52832", "nRF54", "GRTC"]
        if key == "nrf54": forbidden += ["nRF52840", "nRF52832", "nRF5340", "nRF5 SDK", "nrfx_rtc"]
    if group == "avr":
        if key == "atmega328p": forbidden += ["ATmega2560", "ATmega32U4", "ATtiny", "AT90USB"]
        if key == "atmega2560": forbidden += ["ATmega328P", "ATmega32U4", "ATtiny", "AT90USB"]
        if key == "atmega32u4": forbidden += ["ATmega328P", "ATmega2560", "ATtiny", "AT90USB1286"]
        if key == "attiny": forbidden += ["ATmega328P", "ATmega2560", "ATmega32U4", "AT90USB"]
        if key == "avr-toolchain": forbidden += ["STM32", "HAL_GPIO", "P1DIR"]
    if group == "mcs51":
        if key == "classic51": forbidden += ["STC89", "STC15", "STC8", "STC12"]
        if key == "stc89": forbidden += ["STC15", "STC8", "STC12"]
        if key == "stc15": forbidden += ["STC89", "STC8", "STC12"]
        if key == "stc8": forbidden += ["STC89", "STC15", "STC12"]
        if key == "mcs51-toolchain": forbidden += ["STM32", "HAL_GPIO", "AVR", "ATmega", "avrdude"]
    if group == "msp430":
        if key == "msp430g2": forbidden += ["MSP430F5529", "MSP430F5525", "MSP430F6xx", "MSP430FR59", "FRAM"]
        if key in ("msp430f5529", "msp430f5525"): forbidden += ["MSP430G2553", "MSP430FR5969", "FRAM"]
        if key == "msp430f6xx": forbidden += ["MSP430G2553", "MSP430F5529", "MSP430FR5969", "FRAM"]
        if key == "msp430fr59": forbidden += ["MSP430G2553", "MSP430F5529", "MSP430F6xx", "Flash"]
        if key == "msp430-tools": forbidden += ["STM32", "HAL_GPIO", "AVR", "ATmega"]
    if group == "linux-sbc":
        if key == "rpi": forbidden += ["RK3568", "RK3588", "Rockchip", "Allwinner", "Jetson", "BeagleBone", "全志"]
        if key == "rockchip": forbidden += ["Raspberry Pi", "BCM2711", "BCM2712", "Allwinner", "Jetson", "BeagleBone", "树莓派", "全志", "GPIO12/13"]
        if key == "allwinner": forbidden += ["Raspberry Pi", "BCM2711", "BCM2712", "RK3568", "RK3588", "Rockchip", "Jetson", "BeagleBone", "树莓派"]
        if key == "linux-tools": forbidden += ["STM32", "HAL_GPIO", "AVR"]
    for tok in forbidden:
        if not tok: continue
        pat = r"(?<![A-Za-z0-9])" + re.escape(tok) + r"(?![A-Za-z0-9])"
        if re.search(pat, txt_nocode):
            errs.append(f"forbidden token '{tok}'")
    sdk = meta.get("sdk", "")
    if sdk:
        first = sdk.split(" / ")[0].strip()
        if first not in txt_nocode:
            errs.append(f"sdk '{first}' missing")
    docver = meta.get("docver", "")
    if docver and docver.split(" / ")[0].strip()[:20] not in txt_nocode:
        errs.append("docver hint missing")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--write-report", default="")
    ap.add_argument("--skip-existing-hash", action="store_true")
    args = ap.parse_args()
    root = Path(args.dir)
    r03_files = sorted(p for p in root.glob("*/*.md") if p.name.startswith("r03-"))
    r01_files = sorted(p for p in root.glob("*/*.md") if p.name.startswith("r01-"))
    r02_files = sorted(p for p in root.glob("*/*.md") if p.name.startswith("r02-"))
    errors = []; warnings = []
    r01m = json.load(open(root / "r01-manifest.json", encoding="utf-8"))
    r02m = json.load(open(root / "r02-manifest.json", encoding="utf-8"))
    r03m = json.load(open(root / "r03-manifest.json", encoding="utf-8"))
    quotas = {sk: dict(v) for g in r01m["groups"].values() for sk, v in g["by_subtype"].items()}
    actual = Counter(); group_actual = Counter(); type_actual = Counter(); sub_actual = defaultdict(Counter); bus_actual = Counter()
    titles = Counter(); bodyhash = Counter(); pathset = set()
    old_titles = set(); old_hashes = set()
    if not args.skip_existing_hash:
        for p in r01_files + r02_files:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            fm, body = parse_frontmatter(txt)
            if fm and fm.get("title"): old_titles.add(fm["title"])
            old_hashes.add(hashlib.sha256(body.encode("utf-8")).hexdigest())
    else:
        for m in (r01m, r02m):
            for s in m.get("sheets", []):
                old_titles.add(s.get("title", ""))
    total_points = 0; porting_count = 0; link_count = 0
    min_len = 10**9; max_len = 0; total_len = 0
    bus_keywords = Counter(); topic_keywords = Counter()
    kw_set = ["I2C", "SPI", "UART", "CAN", "NACK", "时钟拉伸", "CPOL", "CPHA", "片选", "波特率", "终端电阻", "位定时", "TWAI", "FDCAN", "USCI", "TWIM", "SPIM", "UARTE", "SocketCAN", "MCP2515", "i2cdetect", "candump", "stm32f1xx_hal.h", "stm32f4xx_hal.h", "stm32h7xx_hal.h"]
    for p in r03_files:
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(txt)
        rel = str(p.relative_to(root))
        if fm is None:
            errors.append(f"{rel}: frontmatter parse error"); continue
        required = ["title", "description", "tags", "category", "platform", "sheet_type", "series", "round", "updated", "verified_at", "applies_to", "sources"]
        for k in required:
            if k not in fm or fm[k] in ("", [], None):
                errors.append(f"{rel}: missing frontmatter {k}")
        if fm.get("round") != "R03": errors.append(f"{rel}: round != R03")
        if fm.get("verified_at") != "2026-12-16": errors.append(f"{rel}: verified_at bad")
        if fm.get("category") != "硬件速查表": errors.append(f"{rel}: category bad")
        if fm.get("updated") != "2026-12-16": errors.append(f"{rel}: updated bad")
        tags = fm.get("tags", []) or []
        if "round/r03" not in tags: errors.append(f"{rel}: tag round/r03 missing")
        topic_tags = [t for t in tags if str(t).startswith("topic/")]
        if len(topic_tags) != 1 or topic_tags[0].split("/", 1)[1] not in ("i2c", "spi", "uart", "can"):
            errors.append(f"{rel}: topic tag bad {topic_tags}")
        if not any(str(t).startswith("platform/") for t in tags): errors.append(f"{rel}: platform tag missing")
        if not any(str(t).startswith("sheet-type/") for t in tags): errors.append(f"{rel}: sheet-type tag missing")
        if len(fm.get("sources", []) or []) < 4: errors.append(f"{rel}: sources < 4")
        m = re.match(r"r03-(.+)-(" + "|".join(TYPE_SLUG.values()) + r")-(\d{3})\.md$", p.name)
        if not m:
            errors.append(f"{rel}: bad filename"); continue
        skey, slug, seq = m.group(1), m.group(2), int(m.group(3))
        stype = {v: k for k, v in TYPE_CN.items()}.get(fm.get("sheet_type"))
        if stype is None:
            errors.append(f"{rel}: bad sheet_type"); continue
        if fm.get("series") != skey: errors.append(f"{rel}: series/filename mismatch")
        if slug != TYPE_SLUG.get(stype): errors.append(f"{rel}: type/filename mismatch")
        meta = R2.SUB.get(skey)
        if not meta:
            errors.append(f"{rel}: unknown series"); continue
        if meta["group"] != str(p.parent.name): errors.append(f"{rel}: group dir mismatch {meta['group']} vs {p.parent.name}")
        actual[skey] += 1; group_actual[meta["group"]] += 1; type_actual[stype] += 1; sub_actual[skey][stype] += 1
        bus = topic_tags[0].split("/", 1)[1] if topic_tags else "i2c"
        bus_actual[bus] += 1
        if fm.get("series") not in D.BUS and meta.get("kind", "single") == "single":
            errors.append(f"{rel}: missing R03 meta")
        if seq < 1: errors.append(f"{rel}: seq bad")
        # titles/paths/hashes + de-dup
        title = fm.get("title", "")
        if title in titles: errors.append(f"{rel}: duplicate title with {titles[title]}")
        titles[title] += 1
        if title in old_titles: errors.append(f"{rel}: title collides with R01/R02: {title}")
        if rel in pathset: errors.append(f"{rel}: duplicate path")
        pathset.add(rel)
        h = hashlib.sha256(body.encode("utf-8")).hexdigest()
        if h in bodyhash: errors.append(f"{rel}: duplicate body hash with {bodyhash[h]}")
        bodyhash[h] = rel
        if h in old_hashes: errors.append(f"{rel}: body hash collides with R01/R02")
        if "R03" not in title or "R03" not in txt.split("\n---\n", 1)[0]:
            errors.append(f"{rel}: title/fm lacks R03")
        if meta.get("kind") in ("cross_family", "cross_platform"):
            if "↔" not in title: errors.append(f"{rel}: cross title lacks pair symbol")
            if stype == "porting" and "迁到" not in title: errors.append(f"{rel}: cross porting title lacks migration")
        else:
            if meta["label"] not in title:
                errors.append(f"{rel}: title lacks label {meta['label']}")
        # body structure
        txt_nocode, blocks = strip_code_fences(txt)
        if any(l == "__UNCLOSED__" for l, _ in blocks):
            errors.append(f"{rel}: unclosed code fence")
        if not blocks:
            errors.append(f"{rel}: no code block")
        for lang, code in blocks:
            if not lang or lang == "__UNCLOSED__":
                errors.append(f"{rel}: code block missing language")
            if len(code.strip()) < 20:
                errors.append(f"{rel}: code block too short")
        sec = re.search(r"## 12 个核心要点\n(.*?)\n## 对照表", body, re.S)
        if not sec:
            errors.append(f"{rel}: missing 12 points section")
        else:
            pts = re.findall(r"^(\d+)\. ", sec.group(1), re.M)
            if [int(x) for x in pts] != list(range(1, 13)):
                errors.append(f"{rel}: numbered points not 1..12: {pts[:15]}")
            total_points += len(pts)
        all_nums = re.findall(r"^(\d+)\. ", txt_nocode, re.M)
        if [int(x) for x in all_nums] != list(range(1, 13)):
            errors.append(f"{rel}: extra/missing ordered numbers in doc: {all_nums[:20]}")
        lines = txt_nocode.splitlines()
        table_ok = False
        for i in range(len(lines) - 2):
            if lines[i].startswith("|") and lines[i + 1].startswith("| ---") and lines[i + 2].startswith("|"):
                table_ok = True; break
        if not table_ok: errors.append(f"{rel}: no markdown table")
        for need in ["## 适用范围与版本", "## 12 个核心要点", "## 对照表", "## 命令 / 代码片段", "## 使用与核验建议", "## 易错点与边界条件", "## 来源与口径", "## 相关速查表与入口"]:
            if need not in txt_nocode:
                errors.append(f"{rel}: missing section {need}")
        if "迁移提示" not in txt_nocode and "平台迁到" not in txt_nocode:
            errors.append(f"{rel}: missing migration hint")
        ps = re.search(r"## 易错点与边界条件\n(.*?)\n## ", txt, re.S)
        if ps and ps.group(1).count("\n- ") < 3:
            errors.append(f"{rel}: pitfalls < 3")
        ss = re.search(r"## 来源与口径\n(.*?)\n## ", txt, re.S)
        if ss:
            src_lines = [l for l in ss.group(1).splitlines() if l.startswith("- ")]
            if len(src_lines) < 4: errors.append(f"{rel}: body sources < 4")
        # bus keyword coverage (every page must mention all four buses + focused bus)
        for kw in ["I2C", "SPI", "UART", "CAN"]:
            if kw in txt_nocode:
                bus_keywords[kw] += 1
            else:
                errors.append(f"{rel}: missing bus keyword {kw}")
        for kw in kw_set:
            if kw in txt_nocode:
                topic_keywords[kw] += 1
        # body chars (body only)
        nchar = len(body)
        min_len = min(min_len, nchar); max_len = max(max_len, nchar); total_len += nchar
        if nchar < 3000: warnings.append(f"{rel}: body chars {nchar} < 3000")
        # links
        for mlink in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", txt_nocode):
            target = mlink.group(1).strip()
            if target.startswith("http") or target.startswith("mailto:") or target.startswith("#"):
                continue
            link_count += 1
            tp = (p.parent / target.split("#")[0]).resolve()
            if not tp.exists():
                errors.append(f"{rel}: broken link {target} -> {tp}")
        for need_link in ["./index.md", "../index.md", "../cross-platform/index.md", "../../index.md", "../../../reference/index.mdx"]:
            if f"]({need_link})" not in txt_nocode:
                errors.append(f"{rel}: missing entry link {need_link}")
        if not re.search(r"\]\(\./r03-" + re.escape(skey) + r"-(?:pinout|periph|wiring|toolchain|error|api|porting)-\d{3}\.md\)", txt_nocode):
            errors.append(f"{rel}: missing related r03 link")
        if not re.search(r"\]\(\./r02-" + re.escape(skey) + r"-(?:pinout|periph|wiring|toolchain|error|api|porting)-\d{3}\.md\)", txt_nocode):
            errors.append(f"{rel}: missing related r02 link")
        # MDX sensitive raw chars outside code and inline code
        plain = re.sub(r"`[^`]*`", "", txt_nocode)
        if re.search(r"(?<![\\])[<{]", plain):
            hits = re.findall(r".{0,20}[<{].{0,20}", plain)
            if any("<!--" not in h and "-->" not in h for h in hits):
                warnings.append(f"{rel}: raw < or {{ outside code: {hits[:2]}")
        # noise check only non-porting single pages; cross pages skip
        if stype != "porting":
            for e in check_noise(txt_nocode, meta, stype, meta["group"], skey, rel):
                errors.append(f"{rel}: noise: {e}")
        if stype == "porting":
            porting_count += 1
            if "平台迁到" not in txt_nocode:
                errors.append(f"{rel}: porting missing 从A平台迁到B平台 phrase")
            for i in range(1, 6):
                if f"步骤 {i}" not in txt_nocode:
                    errors.append(f"{rel}: porting missing 步骤 {i}")
    # quota compare
    for sk, tmap in quotas.items():
        if sum(tmap.values()) != actual[sk]:
            errors.append(f"quota total mismatch {sk}: expected {sum(tmap.values())} actual {actual[sk]}")
        for t in TYPE_ORDER:
            if int(tmap.get(t, 0)) != sub_actual[sk].get(t, 0):
                errors.append(f"quota mismatch {sk}/{t}: expected {tmap.get(t,0)} actual {sub_actual[sk].get(t,0)}")
    # manifest compare
    if r03m.get("total_sheets") != len(r03_files) or r03m.get("total_points") != total_points:
        errors.append("manifest totals mismatch")
    manifest_paths = {s["path"] for s in r03m.get("sheets", [])}
    if manifest_paths != {str(p.relative_to(root)) for p in r03_files}:
        errors.append(f"manifest path set mismatch diff={len(manifest_paths ^ {str(p.relative_to(root)) for p in r03_files})}")
    # existing R01/R02 protection
    if len(r01_files) != 3330 or len(r02_files) != 3330:
        errors.append(f"R01/R02 file count changed: r01={len(r01_files)} r02={len(r02_files)}")
    for m, fs, tag in ((r01m, r01_files, "R01"), (r02m, r02_files, "R02")):
        miss = [s["path"] for s in m.get("sheets", []) if not (root / s["path"]).exists()]
        if miss: errors.append(f"{tag} missing {len(miss)} files")
    # indexes
    for g in list(r01m["groups"].keys()) + ["."]:
        idx = (root / g / "index.md") if g != "." else (root / "index.md")
        if not idx.exists(): errors.append(f"index missing {idx}"); continue
        itxt = idx.read_text(encoding="utf-8")
        if "R03-INDEX-BEGIN" not in itxt: errors.append(f"index lacks R03 section: {idx}")
        if "R02-INDEX-BEGIN" not in itxt: errors.append(f"index lost R02 section: {idx}")
        if g != ".":
            for p in sorted((root / g).glob("r03-*.md")):
                if f"](./{p.name})" not in itxt:
                    errors.append(f"index {g} missing link {p.name}")
        for mlink in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", itxt):
            target = mlink.group(1).strip()
            if target.startswith("http") or target.startswith("#"): continue
            if not (idx.parent / target.split("#")[0]).resolve().exists():
                errors.append(f"broken index link {idx}: {target}")
    # stats
    stats = {
        "total_sheets": len(r03_files), "total_points": total_points,
        "by_group": dict(group_actual), "by_type": dict(type_actual), "by_bus": dict(bus_actual),
        "porting_sheets": porting_count, "relative_links_checked": link_count,
        "body_chars_min": min_len, "body_chars_avg": round(total_len / max(1, len(r03_files)), 1),
        "body_chars_max": max_len, "unique_titles": len(titles), "unique_body_sha256": len(bodyhash),
        "bus_keyword_coverage": {k: bus_keywords[k] for k in ["I2C", "SPI", "UART", "CAN"]},
        "topic_keyword_coverage": {k: topic_keywords[k] for k in kw_set},
        "errors": errors, "warnings": warnings,
        "manifest_matches": (r03m.get("total_sheets") == len(r03_files) and r03m.get("total_points") == total_points),
    }
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:12000])
    if args.write_report:
        Path(args.write_report).write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
