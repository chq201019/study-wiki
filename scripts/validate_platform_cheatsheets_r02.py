#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2层 R02 多平台硬件速查表全量校验：配额/结构/链接/唯一性/跨系列噪音/来源/移植。"""
import argparse, hashlib, json, re, sys
from pathlib import Path
from collections import Counter, defaultdict
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令", "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain", "error": "error", "api": "api", "porting": "porting"}

def parse_frontmatter(txt):
    if not txt.startswith("---\n"):
        return None, txt
    end = txt.find("\n---\n", 4)
    if end < 0:
        return None, txt
    fm = txt[4:end]
    body = txt[end+5:]
    data = {}
    cur = None
    for line in fm.splitlines():
        if not line.strip(): continue
        if line.startswith("  - "):
            val = line[4:].strip()
            try: val = json.loads(val)
            except Exception: val = val.strip('"')
            if cur: data.setdefault(cur, []).append(val)
        elif ":" in line:
            k, v = line.split(":", 1)
            k = k.strip(); v = v.strip()
            cur = k
            if v == "":
                data[k] = []
            else:
                if v.startswith("[") or v.startswith("{"):
                    try: data[k] = json.loads(v)
                    except Exception: data[k] = v
                else:
                    if v.startswith('"') and v.endswith('"'):
                        try: data[k] = json.loads(v)
                        except Exception: data[k] = v.strip('"')
                    else: data[k] = v
    return data, body

def strip_code_fences(txt):
    """返回 (无代码围栏文本, 代码块列表)。"""
    out = []; blocks = []; inb = False; lang = ""; buf = []
    for line in txt.splitlines():
        if line.startswith("```"):
            if not inb:
                inb = True; lang = line[3:].strip(); buf = []
            else:
                blocks.append((lang, "\n".join(buf))); inb = False; lang = ""; buf = []
            out.append("")
        else:
            if inb: buf.append(line)
            else: out.append(line)
    if inb: blocks.append(("__UNCLOSED__", "\n".join(buf)))
    return "\n".join(out), blocks

def check_noise(txt_nocode, meta, stype, group, key, filename):
    errs = []
    k = key
    g = group
    if meta.get("kind") in ("cross_family", "cross_platform"):
        # cross pages: expect both labels present, no single-series forbidden
        return errs
    forbidden = list(meta.get("forbidden", []))
    if g == "stm32":
        if k == "stm32-f1":
            forbidden += ["GPIO_MODER", "GPIO_PUPDR", "GPIO_AFRL", "GPIO_AFRH", "SYSCFG", "stm32f4xx", "stm32g4xx", "stm32h7xx", "stm32l4xx"]
        else:
            forbidden += ["AFIO", "GPIO_CRL", "GPIO_CRH", "AFIO_MAPR", "AFIO_EXTICR"]
            if k in ("stm32-l0", "stm32-l1"):
                forbidden += ["TIM1_", "BDTR", "TIM8"]
            if k == "stm32-g0":
                forbidden += ["TIM4", "TIM8", "GPIOE"]
        # header mismatch
        for hm in re.findall(r'stm32[a-z0-9]+xx_hal\.h', txt_nocode):
            if k == "stm32-f1" and hm != "stm32f1xx_hal.h": errs.append(f"header {hm}")
            elif k == "stm32-f4" and hm != "stm32f4xx_hal.h": errs.append(f"header {hm}")
            elif k == "stm32-g4" and hm != "stm32g4xx_hal.h": errs.append(f"header {hm}")
            elif k == "stm32-h7" and hm != "stm32h7xx_hal.h": errs.append(f"header {hm}")
            elif k == "stm32-l4" and hm != "stm32l4xx_hal.h": errs.append(f"header {hm}")
    if g == "esp32" and k != "esp32-others":
        own = {"esp32-classic": ["ESP32 classic", "ESP32-classic"], "esp32-s2": ["ESP32-S2"], "esp32-s3": ["ESP32-S3"],
               "esp32-c3": ["ESP32-C3"], "esp32-c6": ["ESP32-C6"]}[k]
        allnames = ["ESP32-S2", "ESP32-S3", "ESP32-C3", "ESP32-C6", "ESP32-C2", "ESP32-C5", "ESP32-C61", "ESP32-H2", "ESP32-P4"]
        for nm in allnames:
            if nm not in own and nm in txt_nocode:
                errs.append(f"other chip {nm}")
    if g == "rp2040-rp2350":
        if k == "rp2040" and "RP2350" in txt_nocode: errs.append("RP2350 on RP2040")
        if k == "rp2350" and "RP2040" in txt_nocode: errs.append("RP2040 on RP2350")
    if g == "nrf":
        if k == "nrf52": forbidden += ["nRF5340", "nRF54", "nrfx_dppi", "GRTC"]
        if k == "nrf53": forbidden += ["nRF52840", "nRF52832", "nRF54", "GRTC"]
        if k == "nrf54": forbidden += ["nRF52840", "nRF52832", "nRF5340", "nRF5 SDK", "nrfx_rtc"]
    if g == "avr":
        if k == "atmega328p": forbidden += ["ATmega2560", "ATmega32U4", "ATtiny", "AT90USB"]
        if k == "atmega2560": forbidden += ["ATmega328P", "ATmega32U4", "ATtiny", "AT90USB"]
        if k == "atmega32u4": forbidden += ["ATmega328P", "ATmega2560", "ATtiny", "AT90USB1286"]
        if k == "attiny": forbidden += ["ATmega328P", "ATmega2560", "ATmega32U4", "AT90USB"]
        if k == "avr-other": forbidden += []
        if k == "avr-toolchain": forbidden += ["STM32", "HAL_GPIO", "P1DIR"]
    if g == "mcs51":
        if k == "classic51": forbidden += ["STC89", "STC15", "STC8", "STC12"]
        if k == "stc89": forbidden += ["STC15", "STC8", "STC12"]
        if k == "stc15": forbidden += ["STC89", "STC8", "STC12"]
        if k == "stc8": forbidden += ["STC89", "STC15", "STC12"]
        if k == "mcs51-toolchain": forbidden += ["STM32", "HAL_GPIO", "AVR", "ATmega"]
    if g == "msp430":
        if k == "msp430g2": forbidden += ["MSP430F5529", "MSP430F5525", "MSP430F6xx", "MSP430FR59", "FRAM"]
        if k == "msp430f5529": forbidden += ["MSP430G2553", "MSP430FR5969", "FRAM"]
        if k == "msp430f5525": forbidden += ["MSP430G2553", "MSP430FR5969", "FRAM"]
        if k == "msp430f6xx": forbidden += ["MSP430G2553", "MSP430F5529", "MSP430FR5969", "FRAM"]
        if k == "msp430fr59": forbidden += ["MSP430G2553", "MSP430F5529", "MSP430F6xx", "Flash"]
        if k == "msp430-tools": forbidden += ["STM32", "HAL_GPIO", "AVR", "ATmega"]
    if g == "linux-sbc":
        if k == "rpi": forbidden += ["RK3568", "RK3588", "Rockchip", "Allwinner", "Jetson", "BeagleBone", "全志"]
        if k == "rockchip": forbidden += ["Raspberry Pi", "BCM2711", "BCM2712", "Allwinner", "Jetson", "BeagleBone", "树莓派", "全志"]
        if k == "allwinner": forbidden += ["Raspberry Pi", "BCM2711", "BCM2712", "RK3568", "RK3588", "Rockchip", "Jetson", "BeagleBone", "树莓派", "Rockchip"]
        if k == "other-sbc": forbidden += []
        if k == "linux-tools": forbidden += ["STM32", "HAL_GPIO", "AVR"]
    for tok in forbidden:
        if not tok: continue
        pat = r"(?<![A-Za-z0-9])" + re.escape(tok) + r"(?![A-Za-z0-9])"
        if re.search(pat, txt_nocode):
            errs.append(f"forbidden token '{tok}'")
    # sdk/version consistency
    sdk = meta["sdk"]
    first = sdk.split(" / ")[0].strip()
    if first not in txt_nocode:
        errs.append(f"sdk '{first}' missing")
    if meta["docver"].split(" / ")[0].strip()[:20] not in txt_nocode:
        errs.append("docver hint missing")
    return errs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--write-report", default="")
    args = ap.parse_args()
    root = Path(args.dir)
    r02_files = sorted(p for p in root.glob("*/*.md") if p.name.startswith("r02-"))
    errors = []
    warnings = []
    metas = {}
    for p in r02_files:
        key = p.name[len("r02-"):]
        metas[p] = p
    # quota
    r01 = json.load(open(root / "r01-manifest.json", encoding="utf-8"))
    r02m = json.load(open(root / "r02-manifest.json", encoding="utf-8"))
    quotas = {sk: dict(v) for g in r01["groups"].values() for sk, v in g["by_subtype"].items()}
    actual = Counter()
    group_actual = Counter()
    type_actual = Counter()
    sub_actual = defaultdict(Counter)
    titles = Counter(); bodyhash = Counter(); pathset = set()
    total_points = 0
    porting_count = 0
    link_count = 0
    min_len = 10**9; max_len = 0; total_len = 0
    images = 0
    for p in r02_files:
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(txt)
        rel = str(p.relative_to(root))
        if fm is None:
            errors.append(f"{rel}: no frontmatter"); continue
        required = ["title", "description", "tags", "category", "platform", "sheet_type", "series", "round", "updated", "verified_at", "applies_to", "sources"]
        for k in required:
            if k not in fm or fm[k] in ("", []):
                errors.append(f"{rel}: missing frontmatter {k}")
        if fm.get("round") != "R02": errors.append(f"{rel}: round != R02")
        if fm.get("verified_at") != "2026-12-16": errors.append(f"{rel}: verified_at bad")
        if fm.get("category") != "硬件速查表": errors.append(f"{rel}: category bad")
        if fm.get("updated") != "2026-12-16": errors.append(f"{rel}: updated bad")
        tags = fm.get("tags", [])
        if "round/r02" not in tags: errors.append(f"{rel}: tag round/r02 missing")
        if not any(t.startswith("topic/") for t in tags): errors.append(f"{rel}: topic tag missing")
        if not any(t.startswith("platform/") for t in tags): errors.append(f"{rel}: platform tag missing")
        if not any(t.startswith("sheet-type/") for t in tags): errors.append(f"{rel}: sheet-type tag missing")
        if len(fm.get("sources", [])) < 4: errors.append(f"{rel}: sources < 4")
        # key from meta
        series = fm.get("series")
        stype = {v: k for k, v in TYPE_CN.items()}.get(fm.get("sheet_type"))
        m = re.match(r"r02-(.+)-(" + "|".join(TYPE_SLUG.values()) + r")-(\d{3})\.md$", p.name)
        if not m:
            errors.append(f"{rel}: bad filename"); continue
        skey, slug, seq = m.group(1), m.group(2), int(m.group(3))
        if skey != series: errors.append(f"{rel}: series/filename mismatch {series} vs {skey}")
        if slug != TYPE_SLUG.get(stype): errors.append(f"{rel}: type/filename mismatch")
        meta = D.SUB.get(skey)
        if not meta:
            errors.append(f"{rel}: unknown series"); continue
        if meta["group"] != str(p.parent.name): errors.append(f"{rel}: group dir mismatch")
        actual[skey] += 1; group_actual[meta["group"]] += 1; type_actual[stype] += 1; sub_actual[skey][stype] += 1
        if seq < 1: errors.append(f"{rel}: seq bad")
        # titles/paths/hashes
        title = fm.get("title", "")
        if title in titles: errors.append(f"{rel}: duplicate title with {titles[title]}")
        titles[title] += 1
        if rel in pathset: errors.append(f"{rel}: duplicate path")
        pathset.add(rel)
        h = hashlib.sha256(body.encode("utf-8")).hexdigest()
        if h in bodyhash: errors.append(f"{rel}: duplicate body hash with {bodyhash[h]}")
        bodyhash[h] = rel
        if "R02" not in title or "R02" not in txt.split("\n---\n",1)[0]:
            errors.append(f"{rel}: title/fm lacks R02")
        if meta["label"] not in title and not (meta.get("kind") == "cross_platform" and "↔" in title):
            # cross titles are pair labels
            if meta.get("kind") not in ("cross_family", "cross_platform"):
                errors.append(f"{rel}: title lacks label")
        # structure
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
        # 12 numbered points section
        sec = re.search(r"## 12 个核心要点\n(.*?)\n## 对照表", body, re.S)
        if not sec:
            errors.append(f"{rel}: missing 12 points section")
        else:
            pts = re.findall(r"^(\d+)\. ", sec.group(1), re.M)
            if [int(x) for x in pts] != list(range(1, 13)):
                errors.append(f"{rel}: numbered points not 1..12: {pts[:15]}")
            total_points += len(pts)
            if len(pts) != 12: errors.append(f"{rel}: points count {len(pts)}")
        # ensure only 12 ordered numbered lines in entire doc
        all_nums = re.findall(r"^(\d+)\. ", txt_nocode, re.M)
        if [int(x) for x in all_nums] != list(range(1, 13)):
            errors.append(f"{rel}: extra/missing ordered numbers in doc: {all_nums}")
        # table
        lines = txt_nocode.splitlines()
        table_ok = False
        for i in range(len(lines) - 2):
            if lines[i].startswith("|") and lines[i+1].startswith("| ---") and lines[i+2].startswith("|"):
                table_ok = True; break
        if not table_ok: errors.append(f"{rel}: no markdown table")
        # sections
        for need in ["## 适用范围与版本", "## 12 个核心要点", "## 对照表", "## 命令 / 代码片段", "## 使用与核验建议", "## 易错点与边界条件", "## 来源与口径", "## 相关速查表与入口"]:
            if need not in txt_nocode: errors.append(f"{rel}: missing section {need}")
        if "迁移提示" not in txt_nocode and "平台迁到" not in txt_nocode:
            errors.append(f"{rel}: missing migration hint")
        # pitfalls bullets >=3 in section
        ps = re.search(r"## 易错点与边界条件\n(.*?)\n## ", txt, re.S)
        if ps and ps.group(1).count("\n- ") < 3:
            errors.append(f"{rel}: pitfalls < 3")
        # body sources >=4 bullets after 来源与口径
        ss = re.search(r"## 来源与口径\n(.*?)\n## ", txt, re.S)
        if ss:
            src_lines = [l for l in ss.group(1).splitlines() if l.startswith("- ")]
            if len(src_lines) < 4: errors.append(f"{rel}: body sources < 4")
        # chars count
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
        # MDX sensitive raw chars outside code (rough; strips inline code too)
        plain = re.sub(r"`[^`]*`", "", txt_nocode)
        # ignore blockquote markers etc; look for raw { or <
        if re.search(r"(?<![\\])[<{]", plain):
            # allow html comment markers
            hits = re.findall(r".{0,20}[<{].{0,20}", plain)
            if any("<!--" not in h and "-->" not in h for h in hits):
                warnings.append(f"{rel}: raw < or {{ outside code: {hits[:2]}")
        # noise check only single subtype non-porting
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
        # pairing check for cross pages
        if meta.get("kind") in ("cross_family", "cross_platform") and stype != "porting":
            if "↔" not in title: errors.append(f"{rel}: cross title lacks pair")
        if meta.get("kind") in ("cross_family", "cross_platform") and stype == "porting":
            if "迁到" not in title: errors.append(f"{rel}: cross porting title lacks migration")
    # quota compare
    for sk, tmap in quotas.items():
        if sum(tmap.values()) != actual[sk]:
            errors.append(f"quota total mismatch {sk}: expected {sum(tmap.values())} actual {actual[sk]}")
        for t in TYPE_ORDER:
            if int(tmap.get(t, 0)) != sub_actual[sk].get(t, 0):
                errors.append(f"quota mismatch {sk}/{t}: expected {tmap.get(t,0)} actual {sub_actual[sk].get(t,0)}")
    # r01 untouched existence check
    missing_r01 = [s["path"] for s in r01["sheets"] if not (root / s["path"]).exists()]
    if missing_r01: errors.append(f"R01 missing {len(missing_r01)} files")
    # index pages checks
    for g in list(r01["groups"].keys()) + ["."]:
        idx = (root / g / "index.md") if g != "." else (root / "index.md")
        if not idx.exists(): errors.append(f"index missing {idx}"); continue
        itxt = idx.read_text(encoding="utf-8")
        if "R02-INDEX-BEGIN" not in itxt: errors.append(f"index lacks R02 section: {idx}")
        if g != ".":
            # all r02 files in that group linked from index
            for p in sorted((root / g).glob("r02-*.md")):
                if f"]({ './' + p.name })" not in itxt and f"](./{p.name})" not in itxt:
                    errors.append(f"index {g} missing link {p.name}")
        for mlink in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", itxt):
            target = mlink.group(1).strip()
            if target.startswith("http") or target.startswith("#"): continue
            if not (idx.parent / target.split("#")[0]).resolve().exists():
                errors.append(f"broken index link {idx}: {target}")
    # cross pages check mention both labels? fine
    # writing stats
    stats = {
        "total_sheets": len(r02_files), "total_points": total_points,
        "by_group": dict(group_actual), "by_type": dict(type_actual),
        "porting_sheets": porting_count, "relative_links_checked": link_count,
        "body_chars_min": min_len, "body_chars_avg": round(total_len / max(1, len(r02_files)), 1),
        "body_chars_max": max_len, "unique_titles": len(titles), "unique_body_sha256": len(bodyhash),
        "errors": errors, "warnings": warnings,
        "manifest_matches": (r02m["total_sheets"] == len(r02_files) and r02m["total_points"] == total_points),
    }
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:8000])
    if args.write_report:
        Path(args.write_report).write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
