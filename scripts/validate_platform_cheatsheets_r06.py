#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2层 R06 多平台硬件速查表全量校验：配额/结构/链接/唯一性/跨系列噪音/来源/移植/主题/截断/占位。"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2
import r06_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令",
           "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain",
             "error": "error", "api": "api", "porting": "porting"}
DOMAINS = D.DOMAINS
KW5 = [D.DOMAIN_KW[d] for d in DOMAINS]
THEME_TAGS = D.THEME_TAGS
ESP_NAMES = ["ESP32 classic", "ESP32-S2", "ESP32-S3", "ESP32-C3", "ESP32-C6", "ESP32-C2", "ESP32-C5",
             "ESP32-C61", "ESP32-H2", "ESP32-P4"]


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
    out, blocks, inb, lang, buf = [], [], False, "", []
    for line in txt.splitlines():
        if line.startswith("```"):
            if not inb:
                inb = True
                lang = line[3:].strip()
                buf = []
            else:
                blocks.append((lang, "\n".join(buf)))
                inb = False
                lang = ""
                buf = []
            out.append("")
        else:
            if inb:
                buf.append(line)
            else:
                out.append(line)
    if inb:
        blocks.append(("__UNCLOSED__", "\n".join(buf)))
    return "\n".join(out), blocks


def _tok(tok, text):
    pat = r"(?<![A-Za-z0-9])" + re.escape(tok) + r"(?![A-Za-z0-9])"
    return re.search(pat, text) is not None


def _forbid_tokens(errs, tokens, txt_nocode, code_text):
    for tok in tokens:
        if not tok:
            continue
        if _tok(tok, txt_nocode) or _tok(tok, code_text):
            errs.append(f"forbidden token '{tok}'")


def check_noise(txt_nocode, meta, group, key, code_text="", applies="", variant="", fm_title=""):
    errs = []
    if meta.get("kind") in ("cross_family", "cross_platform"):
        return errs
    uv = (variant or "").upper()
    # R02 general forbidden tokens
    _forbid_tokens(errs, list(meta.get("forbidden", [])), txt_nocode, code_text)
    alltext = txt_nocode + "\n" + code_text
    if group == "stm32":
        if key == "stm32-f1":
            _forbid_tokens(errs, ["GPIO_MODER", "GPIO_PUPDR", "GPIO_AFRL", "GPIO_AFRH", "SYSCFG_EXTICR"], txt_nocode, code_text)
        else:
            _forbid_tokens(errs, ["AFIO", "GPIO_CRL", "GPIO_CRH", "AFIO_MAPR", "AFIO_EXTICR"], txt_nocode, code_text)
        if key in ("stm32-l0", "stm32-l1"):
            errs += [f"forbidden token '{t}'" for t in ("TIM1_", "BDTR", "TIM8") if t in alltext]
        if key == "stm32-g0":
            _forbid_tokens(errs, ["TIM4", "TIM8", "GPIOE"], txt_nocode, code_text)
        if key != "stm32-mp1":
            _forbid_tokens(errs, ["MP1", "STM32MP1", "MP157", "MP135"], txt_nocode, code_text)
        if key != "stm32-wb-wl":
            _forbid_tokens(errs, ["STM32WB", "STM32WL", "WB55", "WL55", "SUBGHZ"], txt_nocode, code_text)
            h7_dual = (key == "stm32-h7" and any(x in uv for x in ("H745", "H747")))
            if key != "stm32-mp1" and not h7_dual and not (key == "stm32-wb-wl" and "WL" not in uv):
                _forbid_tokens(errs, ["IPCC", "HSEM"], txt_nocode, code_text)
        else:
            if "WL" in uv:
                _forbid_tokens(errs, ["STM32WB", "WB55", "IPCC", "HSEM", "BLE", "stm32wbxx_hal.h", "2.4 GHz"], txt_nocode, code_text)
            else:
                _forbid_tokens(errs, ["STM32WL", "WL55", "SUBGHZ", "Sub-GHz", "stm32wlxx_hal.h"], txt_nocode, code_text)
        if key == "stm32-u0-u5":
            if "U0" in uv:
                _forbid_tokens(errs, ["U5", "TrustZone", "GPDMA", "stm32u5xx_hal.h"], txt_nocode, code_text)
            else:
                _forbid_tokens(errs, ["U0", "stm32u0xx_hal.h", "Cortex-M0+"], txt_nocode, code_text)
        if key == "stm32-h7" and not any(x in uv for x in ("H745", "H747")):
            _forbid_tokens(errs, ["H745", "H747", "HSEM", "M4 240"], txt_nocode, code_text)
        bits = D.support_for(key, variant)["prio_bits"]
        if bits == 2 and key != "stm32-wb-wl":
            for t in ("16 级", "4 bit", "BASEPRI", "ICSR.PendSV"):
                if t in alltext:
                    errs.append(f"forbidden M0 token '{t}'")
        # header check
        hdrs = set(re.findall(r'stm32[a-z0-9]+xx_hal\.h', code_text))
        if hdrs:
            exp = D.stm_header(key, variant)
            for hm in hdrs:
                if key in ("stm32-u0-u5", "stm32-wb-wl", "stm32-mp1"):
                    if hm != exp:
                        errs.append(f"header {hm} expected {exp}")
                else:
                    if hm != exp:
                        errs.append(f"header {hm} expected {exp}")
    if group == "esp32":
        if key != "esp32-others":
            own = {"esp32-classic": "ESP32 classic", "esp32-s2": "ESP32-S2", "esp32-s3": "ESP32-S3",
                   "esp32-c3": "ESP32-C3", "esp32-c6": "ESP32-C6"}[key]
            for nm in ESP_NAMES:
                if nm != own:
                    _forbid_tokens(errs, [nm], txt_nocode, code_text)
            own_label = own
        else:
            own_label = D.display_label(key, variant)
            for nm in ESP_NAMES:
                if nm != own_label:
                    _forbid_tokens(errs, [nm], txt_nocode, code_text)
        sup = D.support_for(key, variant)
        if not sup.get("smp"):
            for t in ("SMP 双核", "xTaskCreatePinnedToCore", "双核（CPU0/CPU1）", "CPU0/CPU1 上运行"):
                if t in alltext:
                    errs.append(f"forbidden single-core token '{t}'")
    if group == "rp2040-rp2350":
        if key == "rp2040":
            _forbid_tokens(errs, ["RP2350", "Pico 2", "POWMAN", "Hazard3", "RISC-V", "Cortex-M33", "RP2350-E9"], txt_nocode, code_text)
        if key == "rp2350":
            _forbid_tokens(errs, ["RP2040", "Pico W", "Cortex-M0+", "ARM_CM0", "bootrom_m0"], txt_nocode, code_text)
    if group == "nrf":
        if key == "nrf52":
            _forbid_tokens(errs, ["nRF5340", "nRF54", "GRTC", "DPPIC", "nrfx_dppi", "TrustZone", "应用核/网络核"], txt_nocode, code_text)
        if key == "nrf53":
            _forbid_tokens(errs, ["nRF52840", "nRF52832", "nRF52", "nRF54", "GRTC", "nrfx_dppi", "PPI", "nrfx_ppi"], txt_nocode, code_text)
        if key == "nrf54":
            _forbid_tokens(errs, ["nRF52840", "nRF52832", "nRF5340", "nRF52", "nRF5 SDK", "nrfx_rtc_init", "RTC0", "nrfx_ppi"], txt_nocode, code_text)
    if group == "avr":
        if key == "atmega328p":
            _forbid_tokens(errs, ["ATmega2560", "ATmega32U4", "ATtiny", "AT90USB"], txt_nocode, code_text)
        if key == "atmega2560":
            _forbid_tokens(errs, ["ATmega328P", "ATmega32U4", "ATtiny", "AT90USB"], txt_nocode, code_text)
        if key == "atmega32u4":
            _forbid_tokens(errs, ["ATmega328P", "ATmega2560", "ATtiny", "AT90USB1286"], txt_nocode, code_text)
        if key == "attiny":
            _forbid_tokens(errs, ["ATmega328P", "ATmega2560", "ATmega32U4", "AT90USB"], txt_nocode, code_text)
        if key == "avr-toolchain":
            _forbid_tokens(errs, ["STM32", "HAL_GPIO", "P1DIR"], txt_nocode, code_text)
    if group == "mcs51":
        fam = {"classic51": ["STC89", "STC15", "STC8", "STC12"], "stc89": ["STC15", "STC8", "STC12"],
               "stc15": ["STC89", "STC8", "STC12"], "stc8": ["STC89", "STC15", "STC12"],
               "mcs51-toolchain": ["STM32", "HAL_GPIO", "P1DIR", "AVR", "ATmega", "avrdude"]}.get(key, [])
        _forbid_tokens(errs, fam, txt_nocode, code_text)
        if key == "classic51":
            _forbid_tokens(errs, ["STC-ISP", "AUXR", "WDT_CONTR"], txt_nocode, code_text)
    if group == "msp430":
        if key == "msp430g2":
            _forbid_tokens(errs, ["MSP430F5529", "MSP430F5525", "MSP430F6xx", "MSP430FR59", "FRAM", "UCSCTL", "FRCTL"], txt_nocode, code_text)
        if key in ("msp430f5529", "msp430f5525"):
            _forbid_tokens(errs, ["MSP430G2553", "MSP430FR5969", "FRAM", "FRCTL", "G2"], txt_nocode, code_text)
            if key == "msp430f5525":
                _forbid_tokens(errs, ["F5529", "MSP430F5529"], txt_nocode, code_text)
        if key == "msp430f6xx":
            _forbid_tokens(errs, ["MSP430G2553", "MSP430F5529", "MSP430F5525", "MSP430FR5969", "FRAM"], txt_nocode, code_text)
        if key == "msp430fr59":
            _forbid_tokens(errs, ["MSP430G2553", "MSP430F5529", "MSP430F6xx", "Flash"], txt_nocode, code_text)
        if key == "msp430-tools":
            _forbid_tokens(errs, ["STM32", "HAL_GPIO", "T0CON", "AFIO", "AVR", "ATmega"], txt_nocode, code_text)
    if group == "linux-sbc":
        if key == "rpi":
            _forbid_tokens(errs, ["RK3568", "RK3588", "Rockchip", "Allwinner", "Jetson", "BeagleBone", "全志"], txt_nocode, code_text)
            if "PI 5" in uv:
                _forbid_tokens(errs, ["BCM2711", "BCM2837", "BCM2710", "Pi 4", "Pi 3", "Zero 2 W"], txt_nocode, code_text)
            elif "PI 4" in uv or "CM4" in uv:
                _forbid_tokens(errs, ["BCM2712", "BCM2837", "BCM2710", "Pi 5", "Pi 3", "Zero 2 W", "RP1"], txt_nocode, code_text)
            elif "ZERO" in uv:
                _forbid_tokens(errs, ["BCM2712", "BCM2711", "BCM2837", "Pi 5", "Pi 4", "Pi 3", "RP1"], txt_nocode, code_text)
            elif "PI 3" in uv:
                _forbid_tokens(errs, ["BCM2712", "BCM2711", "BCM2710", "Pi 5", "Pi 4", "Zero 2 W", "RP1"], txt_nocode, code_text)
        if key == "rockchip":
            _forbid_tokens(errs, ["Raspberry Pi", "BCM2711", "BCM2712", "Allwinner", "Jetson", "BeagleBone", "树莓派", "全志"], txt_nocode, code_text)
            if "RK3588" in uv:
                _forbid_tokens(errs, ["RK3568", "RK3566"], txt_nocode, code_text)
            elif "RK3566" in uv:
                _forbid_tokens(errs, ["RK3588", "RK3568"], txt_nocode, code_text)
            elif "RK3568" in uv:
                _forbid_tokens(errs, ["RK3588", "RK3566"], txt_nocode, code_text)
        if key == "allwinner":
            _forbid_tokens(errs, ["Raspberry Pi", "BCM2711", "BCM2712", "RK3568", "RK3588", "Rockchip", "Jetson", "BeagleBone", "树莓派"], txt_nocode, code_text)
            if "D1" in uv or "LICHEE" in uv or "MANGO" in uv:
                _forbid_tokens(errs, ["H3", "H6", "A64", "H616"], txt_nocode, code_text)
            elif "H616" in uv:
                _forbid_tokens(errs, ["H3", "H6", "A64", "D1"], txt_nocode, code_text)
            elif "H6" in uv:
                _forbid_tokens(errs, ["H3", "A64", "H616", "D1"], txt_nocode, code_text)
            elif "A64" in uv:
                _forbid_tokens(errs, ["H3", "H6", "H616", "D1"], txt_nocode, code_text)
            elif "H3" in uv:
                _forbid_tokens(errs, ["H6", "A64", "H616", "D1"], txt_nocode, code_text)
        if key == "other-sbc":
            _forbid_tokens(errs, ["STM32", "HAL_GPIO", "T0CON", "AFIO", "BCM2711"], txt_nocode, code_text)
            if "BEAGLE" in uv or "AM335" in uv:
                _forbid_tokens(errs, ["Jetson", "Lichee", "Orange Pi", "NanoPi", "Tegra"], txt_nocode, code_text)
            elif "JETSON" in uv or "ORIN" in uv:
                _forbid_tokens(errs, ["BeagleBone", "Lichee", "Orange Pi", "NanoPi", "AM335"], txt_nocode, code_text)
            elif "LICHEE" in uv or "D1" in uv or "MANGO" in uv:
                _forbid_tokens(errs, ["BeagleBone", "Jetson", "Orange Pi", "NanoPi", "Tegra"], txt_nocode, code_text)
            else:
                _forbid_tokens(errs, ["BeagleBone", "Jetson", "Lichee", "MangoPi", "Tegra"], txt_nocode, code_text)
        if key == "linux-tools":
            _forbid_tokens(errs, ["STM32", "HAL_GPIO", "T0CON", "AFIO", "Raspberry Pi", "Rockchip", "Allwinner"], txt_nocode, code_text)
    return errs


def first_variant(key):
    meta = R2.SUB[key]
    if meta.get("kind", "single") != "single":
        return None
    variants = meta.get("variants") or [meta.get("label", key)]
    return variants[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--write-report", default="")
    ap.add_argument("--skip-existing-hash", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    root = Path(args.dir)
    r06_files = sorted(p for p in root.glob("*/*.md") if p.name.startswith("r06-"))
    old_files = {t: sorted(p for p in root.glob("*/*.md") if p.name.startswith(f"{t}-")) for t in
                 ("r01", "r02", "r03", "r04", "r05")}
    errors, warnings = [], []
    manifests = {t: json.load(open(root / f"{t}-manifest.json", encoding="utf-8")) for t in ("r01", "r02", "r03", "r04", "r05")}
    r06m = json.load(open(root / "r06-manifest.json", encoding="utf-8"))
    r01m = manifests["r01"]
    quotas = {sk: dict(v) for g in r01m["groups"].values() for sk, v in g["by_subtype"].items()}
    actual = Counter()
    group_actual = Counter()
    type_actual = Counter()
    sub_actual = defaultdict(Counter)
    dom_actual = Counter()
    titles = Counter()
    title_map = {}
    bodyhash = {}
    pathset = set()
    old_titles = set()
    old_hashes = set()
    for m in manifests.values():
        for s in m.get("sheets", []):
            old_titles.add(s.get("title", ""))
    if not args.skip_existing_hash:
        for t in ("r01", "r02", "r03", "r04", "r05"):
            for p in old_files[t]:
                txt = p.read_text(encoding="utf-8", errors="ignore")
                fm, body = parse_frontmatter(txt)
                old_hashes.add(hashlib.sha256(body.encode("utf-8")).hexdigest())
    total_points = 0
    porting_count = 0
    link_count = 0
    min_len = 10 ** 9; max_len = 0; total_len = 0
    total_cjk = 0; min_cjk = 10 ** 9; max_cjk = 0
    kw_count = Counter()
    table_cells = 0
    single_cell = 0
    placeholder_hits = []
    duplicate_sentence = Counter()
    duplicate_para = Counter()
    cross_count = 0
    cross_bad = []
    dual_ok = 0
    diff_ok = 0
    diff_bad = []
    manifest_meta = {s["path"]: s for s in r06m.get("sheets", [])}
    for p in r06_files:
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(txt)
        rel = str(p.relative_to(root))
        if fm is None:
            errors.append(f"{rel}: frontmatter parse error")
            continue
        required = ["title", "description", "tags", "category", "platform", "sheet_type", "series", "round",
                    "updated", "verified_at", "applies_to", "sources"]
        for k in required:
            if k not in fm or fm[k] in ("", [], None):
                errors.append(f"{rel}: missing frontmatter {k}")
        if fm.get("round") != "R06":
            errors.append(f"{rel}: round != R06")
        if fm.get("verified_at") != "2026-12-17" or fm.get("updated") != "2026-12-17":
            errors.append(f"{rel}: date bad")
        if fm.get("category") != "硬件速查表":
            errors.append(f"{rel}: category bad")
        tags = fm.get("tags", []) or []
        if "round/r06" not in tags:
            errors.append(f"{rel}: tag round/r06 missing")
        topic_tags = [t for t in tags if str(t).startswith("topic/")]
        if len(topic_tags) != 1 or topic_tags[0].split("/", 1)[1] not in DOMAINS:
            errors.append(f"{rel}: topic tag bad {topic_tags}")
        dom = topic_tags[0].split("/", 1)[1] if topic_tags else "rtos"
        for tneed in [dom] + THEME_TAGS:
            if tneed not in tags:
                errors.append(f"{rel}: tag {tneed} missing")
        if not any(str(t).startswith("platform/") for t in tags):
            errors.append(f"{rel}: platform tag missing")
        if not any(str(t).startswith("sheet-type/") for t in tags):
            errors.append(f"{rel}: sheet-type tag missing")
        if not any(str(t).startswith("series/") for t in tags):
            errors.append(f"{rel}: series tag missing")
        if len(fm.get("sources", []) or []) < 4:
            errors.append(f"{rel}: sources < 4")
        m = re.match(r"r06-(.+)-(" + "|".join(TYPE_SLUG.values()) + r")-(\d{3})\.md$", p.name)
        if not m:
            errors.append(f"{rel}: bad filename")
            continue
        skey, slug, seq = m.group(1), m.group(2), int(m.group(3))
        stype = {v: k for k, v in TYPE_CN.items()}.get(fm.get("sheet_type"))
        if stype is None:
            errors.append(f"{rel}: bad sheet_type")
            continue
        if fm.get("series") != skey:
            errors.append(f"{rel}: series/filename mismatch")
        if slug != TYPE_SLUG.get(stype):
            errors.append(f"{rel}: type/filename mismatch")
        meta = R2.SUB.get(skey)
        if not meta:
            errors.append(f"{rel}: unknown series")
            continue
        if meta["group"] != str(p.parent.name):
            errors.append(f"{rel}: group dir mismatch {meta['group']} vs {p.parent.name}")
        actual[skey] += 1
        group_actual[meta["group"]] += 1
        type_actual[stype] += 1
        sub_actual[skey][stype] += 1
        dom_actual[dom] += 1
        title = fm.get("title", "")
        if title in titles:
            errors.append(f"{rel}: duplicate title with {titles[title]}")
        titles[title] += 1
        title_map[title] = rel
        if title in old_titles:
            errors.append(f"{rel}: title collides with R01-R05: {title}")
        if rel in pathset:
            errors.append(f"{rel}: duplicate path")
        pathset.add(rel)
        h = hashlib.sha256(body.encode("utf-8")).hexdigest()
        if h in bodyhash:
            errors.append(f"{rel}: duplicate body hash with {bodyhash[h]}")
        bodyhash[h] = rel
        if h in old_hashes:
            errors.append(f"{rel}: body hash collides with R01-R05")
        if "R06" not in title or "R06" not in txt.split("\n---\n", 1)[0]:
            errors.append(f"{rel}: title/fm lacks R06")
        kind = meta.get("kind", "single")
        is_cross = kind in ("cross_family", "cross_platform")
        mm = manifest_meta.get(rel)
        if not mm:
            errors.append(f"{rel}: missing in manifest")
        else:
            for fld in ("title", "group", "subtype", "sheet_type", "seq", "domain"):
                exp = title if fld == "title" else (meta["group"] if fld == "group" else (skey if fld == "subtype" else (stype if fld == "sheet_type" else (seq if fld == "seq" else dom))))
                if mm.get(fld) != exp:
                    errors.append(f"{rel}: manifest {fld} mismatch {mm.get(fld)} vs {exp}")
        variant = mm.get("variant", "") if mm else ""
        if is_cross:
            if "↔" not in title:
                errors.append(f"{rel}: cross title lacks ↔")
            if stype == "porting" and "迁到" not in title:
                errors.append(f"{rel}: cross porting title lacks migration")
        else:
            if "↔" in variant:
                errors.append(f"{rel}: single variant contains ↔")
            label = D.display_label(skey, variant)
            if label not in title:
                errors.append(f"{rel}: title lacks label {label}")
        if stype == "porting" and "迁到" not in title:
            errors.append(f"{rel}: porting title lacks 迁到")
        txt_nocode, blocks = strip_code_fences(txt)
        code_text = "\n".join(c for _, c in blocks)
        if any(l == "__UNCLOSED__" for l, _ in blocks):
            errors.append(f"{rel}: unclosed code fence")
        if not blocks:
            errors.append(f"{rel}: no code block")
        for lang, code in blocks:
            if not lang or lang == "__UNCLOSED__":
                errors.append(f"{rel}: code block missing language")
            if len(code.strip()) < 20:
                errors.append(f"{rel}: code block too short")
            if lang not in ("c", "bash"):
                errors.append(f"{rel}: unexpected code lang {lang}")
            if lang == "c" and code.count("{") != code.count("}"):
                errors.append(f"{rel}: C code brace mismatch {code.count('{')} vs {code.count('}')}")
        if is_cross:
            cross_count += 1
            if mm and (len(mm.get("platforms", [])) < 2 or len(set(mm.get("platforms", []))) < 2):
                errors.append(f"{rel}: manifest platforms missing/mixed")
            a_key, b_key = (mm.get("platforms") or [None, None])[:2]
            if a_key in R2.SUB and b_key in R2.SUB:
                va, vb = first_variant(a_key), first_variant(b_key)
                al, bl = D.display_label(a_key, va), D.display_label(b_key, vb)
                if not (al in title and bl in title):
                    cross_bad.append(f"{rel}: title missing labels {al}/{bl}")
                cnt_a = txt_nocode.count(al); cnt_b = txt_nocode.count(bl)
                if cnt_a < 5 or cnt_b < 5:
                    cross_bad.append(f"{rel}: body label count low {cnt_a}/{cnt_b}")
                if f"### {al} 侧片段" not in txt or f"### {bl} 侧片段" not in txt:
                    cross_bad.append(f"{rel}: dual code headings missing")
                lines = txt_nocode.splitlines()
                table_ok = False
                for i in range(len(lines) - 1):
                    if lines[i].startswith("|") and lines[i + 1].startswith("| ---"):
                        if al in lines[i] and bl in lines[i]:
                            table_ok = True
                if not table_ok:
                    cross_bad.append(f"{rel}: cross table header missing labels")
                else:
                    dual_ok += 1
                # diff table real differences
                sec = re.search(r"## RTOS/中断/时钟/看门狗/调度差异对照\n(.*?)(?:\n## |\Z)", txt_nocode, re.S)
                if not sec:
                    diff_bad.append(f"{rel}: missing RTOS diff table")
                else:
                    rows = [ln for ln in sec.group(1).splitlines() if ln.startswith("|") and not ln.startswith("| ---")]
                    if len(rows) < 6:
                        diff_bad.append(f"{rel}: diff table rows<6")
                    else:
                        hdr = rows[0]
                        if not (al in hdr and bl in hdr):
                            diff_bad.append(f"{rel}: diff table header lacks labels")
                        n_diff = 0
                        cats = []
                        for r in rows[1:]:
                            cells = [c.strip() for c in r.strip().strip("|").split("|")]
                            if len(cells) < 4:
                                continue
                            cat = cells[0]
                            va1 = cells[1].replace(f"{al}：", "", 1).strip()
                            vb1 = cells[2].replace(f"{bl}：", "", 1).strip()
                            if va1 != vb1:
                                n_diff += 1
                                cats.append(cat)
                        need_cats = ["RTOS", "中断优先级", "时钟", "看门狗", "调度"]
                        covered = [c for c in need_cats if any(c in x for x in cats)]
                        if n_diff < 2 or len(covered) < 2:
                            diff_bad.append(f"{rel}: diff rows={n_diff} covered={covered}")
                        else:
                            diff_ok += 1
                if "步骤 1" not in txt_nocode or "步骤 5" not in txt_nocode:
                    errors.append(f"{rel}: cross missing step 1-5")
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
                table_ok = True
        if not table_ok:
            errors.append(f"{rel}: no markdown table")
        for li, line in enumerate(lines):
            if not line.startswith("|"):
                continue
            if re.match(r"^\|\s*---", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            for ci, c in enumerate(cells):
                table_cells += 1
                naked = c.strip("`*_ ").strip()
                if len(naked) < 2:
                    single_cell += 1
                    errors.append(f"{rel}: single-char/empty table cell line {li+1} col {ci+1}: {c!r}")
                if re.search(r"(?i)\b(TODO|TBD|FIXME|XXX|lorem)\b|占位|待补充|待填写", c):
                    placeholder_hits.append(f"{rel}:{li+1}:{c[:60]}")
                    errors.append(f"{rel}: placeholder in table cell {c[:60]}")
        need_sections = ["## 适用范围与版本", "## 12 个核心要点", "## 对照表", "## 命令 / 代码片段",
                         "## 使用与核验建议", "## 易错点与边界条件", "## 来源与口径", "## 相关速查表与入口"]
        if stype != "porting":
            need_sections.append("## 迁移提示")
        else:
            need_sections.append("平台迁到")
        for need in need_sections:
            if need not in txt_nocode:
                errors.append(f"{rel}: missing section/phrase {need}")
        ps = re.search(r"## 易错点与边界条件\n(.*?)\n## ", txt_nocode, re.S)
        if ps and ps.group(1).count("\n- ") < 3:
            errors.append(f"{rel}: pitfalls < 3")
        ss = re.search(r"## 来源与口径\n(.*?)\n## ", txt_nocode, re.S)
        if ss:
            src_lines = [l for l in ss.group(1).splitlines() if l.startswith("- ")]
            if len(src_lines) < 4:
                errors.append(f"{rel}: body sources < 4")
        for kw in KW5:
            if kw in txt_nocode:
                kw_count[kw] += 1
            else:
                errors.append(f"{rel}: missing theme keyword {kw}")
        if re.search(r"(?i)\b(TODO|TBD|FIXME|XXX)\b|占位|待补充", txt_nocode):
            placeholder_hits.append(f"{rel}: body")
            errors.append(f"{rel}: placeholder in body")
        if re.search(r"\bNone\b", txt_nocode):
            errors.append(f"{rel}: literal None in body")
        body_for_dup = body.split("\n## 来源与口径\n")[0]
        body_for_dup = body_for_dup.split("\n## 相关速查表与入口\n")[0]
        body_for_dup, _ = strip_code_fences(body_for_dup)
        dup_lines = [l for l in body_for_dup.splitlines() if not l.startswith("|") and not l.startswith("- [") and not l.startswith("#")]
        clean_dup = "\n".join(dup_lines)
        for sent in re.split(r"[。\n]", clean_dup):
            s = sent.strip().strip("- ")
            if len(s) >= 80:
                duplicate_sentence[hashlib.sha1(s.encode("utf-8")).hexdigest()] += 1
        for para in re.split(r"\n\s*\n", clean_dup):
            para = para.strip()
            if len(para) >= 80:
                duplicate_para[hashlib.sha1(para.encode("utf-8")).hexdigest()] += 1
        nchar = len(body)
        min_len = min(min_len, nchar); max_len = max(max_len, nchar); total_len += nchar
        cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
        min_cjk = min(min_cjk, cjk); max_cjk = max(max_cjk, cjk); total_cjk += cjk
        if nchar < 3000:
            warnings.append(f"{rel}: body chars {nchar} < 3000")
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
        if not re.search(r"\]\(\./r06-" + re.escape(skey) + r"-(?:pinout|periph|wiring|toolchain|error|api|porting)-\d{3}\.md\)", txt_nocode):
            errors.append(f"{rel}: missing related r06 link")
        if not re.search(r"\]\(\./r05-" + re.escape(skey) + r"-(?:pinout|periph|wiring|toolchain|error|api|porting)-\d{3}\.md\)", txt_nocode):
            errors.append(f"{rel}: missing related r05 link")
        plain = re.sub(r"`[^`]*`", "", txt_nocode)
        if re.search(r"(?<![\\])[<{]", plain):
            hits = re.findall(r".{0,20}[<{].{0,20}", plain)
            if any("<!--" not in h and "-->" not in h for h in hits):
                errors.append(f"{rel}: raw < or {{ outside code: {hits[:2]}")
        if stype != "porting":
            for e in check_noise(txt_nocode, meta, meta["group"], skey, code_text, fm.get("applies_to", ""), variant, title):
                errors.append(f"{rel}: noise: {e}")
        else:
            porting_count += 1
            if "平台迁到" not in txt_nocode:
                errors.append(f"{rel}: porting missing 从A平台迁到B平台 phrase")
            for i in range(1, 6):
                if f"步骤 {i}" not in txt_nocode:
                    errors.append(f"{rel}: porting missing 步骤 {i}")
            # noise also for porting? skip because merged two platforms
    cp_files = [p for p in r06_files if "cross-platform" in p.parts]
    if len(cp_files) != 380:
        errors.append(f"cross-platform group count {len(cp_files)} != 380")
    if cross_bad:
        errors.append(f"cross-platform pages lacking >=2 platform comparison: {len(cross_bad)} sample={cross_bad[:5]}")
    if diff_bad:
        errors.append(f"cross diff table issues: {len(diff_bad)} sample={diff_bad[:5]}")
    if dual_ok != cross_count:
        errors.append(f"cross dual table ok {dual_ok} != cross pages {cross_count}")
    if diff_ok != cross_count:
        errors.append(f"cross diff table ok {diff_ok} != cross pages {cross_count}")
    for sk, tmap in quotas.items():
        if sum(tmap.values()) != actual[sk]:
            errors.append(f"quota total mismatch {sk}: expected {sum(tmap.values())} actual {actual[sk]}")
        for t in TYPE_ORDER:
            if int(tmap.get(t, 0)) != sub_actual[sk].get(t, 0):
                errors.append(f"quota mismatch {sk}/{t}: expected {tmap.get(t,0)} actual {sub_actual[sk].get(t,0)}")
    if r06m.get("total_sheets") != len(r06_files) or r06m.get("total_points") != total_points:
        errors.append("manifest totals mismatch")
    manifest_paths = {s["path"] for s in r06m.get("sheets", [])}
    if manifest_paths != {str(p.relative_to(root)) for p in r06_files}:
        errors.append(f"manifest path set mismatch diff={len(manifest_paths ^ {str(p.relative_to(root)) for p in r06_files})}")
    for gk, gd in r01m["groups"].items():
        exp_g = {"total": sum(v for sub in gd["by_subtype"].values() for v in sub.values()),
                 "by_type": {t: sum(int(sub.get(t, 0)) for sub in gd["by_subtype"].values()) for t in TYPE_ORDER},
                 "by_subtype": {sk: {t: int(v.get(t, 0)) for t in TYPE_ORDER} for sk, v in gd["by_subtype"].items()}}
        if r06m["groups"].get(gk) != exp_g:
            errors.append(f"manifest group mismatch {gk}")
    for t in ("r01", "r02", "r03", "r04", "r05"):
        if len(old_files[t]) != 3330:
            errors.append(f"{t.upper()} file count changed: {len(old_files[t])}")
        miss = [s["path"] for s in manifests[t].get("sheets", []) if not (root / s["path"]).exists()]
        if miss:
            errors.append(f"{t.upper()} missing {len(miss)} files")
    dup_sents = [(k, n) for k, n in duplicate_sentence.items() if n > 1]
    dup_paras = [(k, n) for k, n in duplicate_para.items() if n > 1]
    if dup_paras:
        errors.append(f"duplicate paragraph across pages: {len(dup_paras)} sample={[x[0][:60] for x in dup_paras[:3]]}")
    # indexes
    for g in list(r01m["groups"].keys()) + ["."]:
        idx = (root / g / "index.md") if g != "." else (root / "index.md")
        if not idx.exists():
            errors.append(f"index missing {idx}")
            continue
        itxt = idx.read_text(encoding="utf-8")
        if "R06-INDEX-BEGIN" not in itxt or "R06-INDEX-END" not in itxt:
            errors.append(f"index lacks R06 section: {idx}")
        for oldtag in ("R02-INDEX-BEGIN", "R03-INDEX-BEGIN", "R04-INDEX-BEGIN", "R05-INDEX-BEGIN"):
            if oldtag not in itxt:
                errors.append(f"index {idx} lost {oldtag}")
        if g != ".":
            for p in sorted((root / g).glob("r06-*.md")):
                if f"](./{p.name})" not in itxt:
                    errors.append(f"index {g} missing link {p.name}")
        for mlink in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", itxt):
            target = mlink.group(1).strip()
            if target.startswith("http") or target.startswith("#"):
                continue
            if not (idx.parent / target.split("#")[0]).resolve().exists():
                errors.append(f"broken index link {idx}: {target}")
    stats = {
        "total_sheets": len(r06_files), "total_points": total_points,
        "by_group": dict(group_actual), "by_type": dict(type_actual), "by_domain": dict(dom_actual),
        "porting_sheets": porting_count, "cross_total": cross_count, "cross_platform_sheets": len(cp_files),
        "cross_dual_ok": dual_ok, "cross_diff_ok": diff_ok, "relative_links_checked": link_count,
        "body_chars_min": min_len, "body_chars_avg": round(total_len / max(1, len(r06_files)), 1), "body_chars_max": max_len,
        "cjk_chars_min": min_cjk, "cjk_chars_avg": round(total_cjk / max(1, len(r06_files)), 1), "cjk_chars_max": max_cjk,
        "cjk_chars_total": total_cjk, "unique_titles": len(titles), "unique_body_sha256": len(bodyhash),
        "theme_keyword_coverage": {k: kw_count[k] for k in KW5},
        "table_cells_checked": table_cells, "single_char_cells": single_cell,
        "placeholder_hits": placeholder_hits[:10], "duplicate_sentences": len(dup_sents), "duplicate_paragraphs": len(dup_paras),
        "errors": errors, "warnings": warnings,
        "manifest_matches": (r06m.get("total_sheets") == len(r06_files) and r06m.get("total_points") == total_points),
    }
    if not args.quiet:
        print(json.dumps({k: v for k, v in stats.items() if k not in ("errors", "warnings")}, ensure_ascii=False, indent=2)[:8000])
        print("ERRORS:", len(errors), errors[:40])
        print("WARNINGS:", len(warnings), warnings[:20])
    if args.write_report:
        Path(args.write_report).write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
