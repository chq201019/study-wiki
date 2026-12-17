#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R06 多平台速查表质量独立复核：6-gram 相似度、跨轮去重、分层/高风险/跨平台抽样与统计。"""
import argparse
import hashlib
import json
import math
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2
import r06_platform_data as D

KW5 = [D.DOMAIN_KW[d] for d in D.DOMAINS]
THEME_TAGS = D.THEME_TAGS


def parse_fm(txt):
    if not txt.startswith("---\n"):
        return None, txt
    e = txt.find("\n---\n", 4)
    if e < 0:
        return None, txt
    try:
        fm = yaml.safe_load(txt[4:e])
    except Exception:
        return None, txt
    return fm, txt[e + 5:]


def strip_code(txt):
    out, inb = [], False
    for line in txt.splitlines():
        if line.startswith("```"):
            inb = not inb
            if not inb:
                out.append("")
            continue
        if not inb:
            out.append(line)
    return "\n".join(out)


def ngrams(text, n=6):
    s = re.sub(r"\s+", "", text)
    return {s[i:i + n] for i in range(max(0, len(s) - n + 1))}


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def first_variant(key):
    meta = R2.SUB[key]
    if meta.get("kind", "single") != "single":
        return None
    variants = meta.get("variants") or [meta.get("label", key)]
    return variants[0]


def check_page(p, root):
    txt = p.read_text(encoding="utf-8")
    fm, body = parse_fm(txt)
    errs = []
    if not fm:
        return ["frontmatter"], {}
    for k in ("title", "description", "tags", "category", "platform", "sheet_type", "series", "round",
              "updated", "verified_at", "applies_to", "sources"):
        if k not in fm or fm[k] in ("", [], None):
            errs.append(f"missing {k}")
    if fm.get("round") != "R06" or fm.get("verified_at") != "2026-12-17":
        errs.append("round/date")
    tags = fm.get("tags", []) or []
    if "round/r06" not in tags or not any(str(t).startswith("topic/") for t in tags):
        errs.append("tags")
    for tneed in THEME_TAGS:
        if tneed not in tags:
            errs.append(f"tag {tneed}")
    if len(fm.get("sources", []) or []) < 4:
        errs.append("sources<4")
    if "R06" not in fm.get("title", ""):
        errs.append("title lacks R06")
    nocode = strip_code(txt)
    sec = re.search(r"## 12 个核心要点\n(.*?)\n## 对照表", body, re.S)
    pts = re.findall(r"^(\d+)\. ", sec.group(1), re.M) if sec else []
    if [int(x) for x in pts] != list(range(1, 13)):
        errs.append(f"points {pts}")
    if not re.search(r"^\|.*\|\n\| ---", nocode, re.M):
        errs.append("no table")
    if "```" not in txt:
        errs.append("no code")
    if "## 来源与口径" not in nocode:
        errs.append("no sources section")
    else:
        ss = re.search(r"## 来源与口径\n(.*?)\n## ", nocode, re.S)
        if not ss or len([l for l in ss.group(1).splitlines() if l.startswith("- ")]) < 4:
            errs.append("body sources<4")
    for kw in KW5:
        if kw not in nocode:
            errs.append(f"kw {kw}")
    for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", nocode):
        t = m.group(1).strip()
        if t.startswith(("http", "mailto:", "#")):
            continue
        if not (p.parent / t.split("#")[0]).resolve().exists():
            errs.append(f"link {t}")
    if "迁移提示" not in nocode and "平台迁到" not in nocode:
        errs.append("migration")
    if re.search(r"\bNone\b", nocode):
        errs.append("literal None")
    if re.search(r"(?i)\b(TODO|TBD|FIXME|XXX)\b|占位|待补充", nocode):
        errs.append("placeholder")
    return errs, {"title": fm.get("title", ""), "tags": tags,
                  "domain": next((str(t).split("/", 1)[1] for t in tags if str(t).startswith("topic/")), ""),
                  "series": fm.get("series", "")}


def check_cross_page(p, s, root):
    txt = p.read_text(encoding="utf-8")
    fm, body = parse_fm(txt)
    errs = []
    plats = s.get("platforms", [])
    if len(plats) < 2 or len(set(plats)) < 2:
        return ["platforms<2"]
    ak, bk = plats[:2]
    al, bl = D.display_label(ak, first_variant(ak)), D.display_label(bk, first_variant(bk))
    nocode = strip_code(txt)
    if al not in txt or bl not in txt:
        errs.append("dual labels")
    if f"### {al} 侧片段" not in txt or f"### {bl} 侧片段" not in txt:
        errs.append("dual code headings")
    hdr_ok = False
    lines = nocode.splitlines()
    for i in range(len(lines) - 1):
        if lines[i].startswith("|") and lines[i + 1].startswith("| ---") and al in lines[i] and bl in lines[i]:
            hdr_ok = True
            break
    if not hdr_ok:
        errs.append("dual table header")
    sec = re.search(r"## RTOS/中断/时钟/看门狗/调度差异对照\n(.*?)(?:\n## |\Z)", nocode, re.S)
    if not sec:
        errs.append("missing diff table")
    else:
        rows = [ln for ln in sec.group(1).splitlines() if ln.startswith("|") and not ln.startswith("| ---")]
        if len(rows) < 6:
            errs.append("diff rows<6")
        else:
            if not (al in rows[0] and bl in rows[0]):
                errs.append("diff header labels")
            n_diff, cats = 0, []
            for r in rows[1:]:
                cells = [c.strip() for c in r.strip().strip("|").split("|")]
                if len(cells) < 4:
                    continue
                va = cells[1].replace(f"{al}：", "", 1).strip()
                vb = cells[2].replace(f"{bl}：", "", 1).strip()
                if va != vb:
                    n_diff += 1
                    cats.append(cells[0])
            covered = [c for c in ["RTOS", "中断优先级", "时钟", "看门狗", "调度"] if any(c in x for x in cats)]
            if n_diff < 2 or len(covered) < 2:
                errs.append(f"diff insufficient rows={n_diff} covered={covered}")
    if "步骤 1" not in nocode or "步骤 5" not in nocode:
        errs.append("migration steps 1-5 missing")
    if "跨平台" not in nocode and "↔" not in fm.get("title", ""):
        errs.append("not cross")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--write-report", default="")
    ap.add_argument("--skip-sim", action="store_true")
    ap.add_argument("--seed", type=int, default=20261217)
    args = ap.parse_args()
    root = Path(args.dir)
    manifest = json.load(open(root / "r06-manifest.json", encoding="utf-8"))
    sheets = manifest["sheets"]
    rng = random.Random(args.seed)
    stats = {"seed": args.seed, "total_sheets": len(sheets)}
    # 1) stratified 10% sample across 9 groups -> 333
    by_group = defaultdict(list)
    for s in sheets:
        by_group[s["group"]].append(s)
    groups = ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]
    quotas = {g: round(len(by_group[g]) * 0.1) for g in groups}
    while sum(quotas.values()) < 333:
        for g in sorted(groups, key=lambda x: len(by_group[x]) * 0.1 - quotas[x], reverse=True):
            if sum(quotas.values()) >= 333:
                break
            quotas[g] += 1
    while sum(quotas.values()) > 333:
        for g in sorted(groups, key=lambda x: quotas[x] - len(by_group[x]) * 0.1, reverse=True):
            if sum(quotas.values()) <= 333:
                break
            quotas[g] -= 1
    sample_groups, sample_fail, sample_paths = {}, [], []
    for g in groups:
        picks = rng.sample(by_group[g], quotas[g])
        ok = 0
        for s in picks:
            errs, _ = check_page(root / s["path"], root)
            if errs:
                sample_fail.append({"path": s["path"], "errs": errs})
            else:
                ok += 1
            sample_paths.append(s["path"])
        sample_groups[g] = {"sampled": len(picks), "pass": ok}
    stats["stratified_sample"] = {"total": sum(quotas.values()), "by_group": sample_groups,
                                  "pass": sum(v["pass"] for v in sample_groups.values()), "fail": sample_fail[:5]}
    # 2) high-risk 30
    high_keys = {"stm32-l0", "stm32-l1", "stm32-g0", "stm32-wb-wl", "stm32-mp1", "stm32-f1", "stm32-h7",
                 "stm32-u0-u5", "esp32-s2", "esp32-others", "rp2350", "nrf54", "classic51", "stc89",
                 "msp430fr59", "rpi", "rockchip", "allwinner", "other-sbc", "linux-tools", "attiny",
                 "atmega32u4", "stm32-f0", "stm32-l5", "stm32-h5"}
    high_pool = [s for s in sheets if s["subtype"] in high_keys or s["sheet_type"] in ("porting", "error") or "cross-platform" in s["path"].split("/")]
    high_picks = rng.sample(high_pool, 30)
    high_fail = []
    for s in high_picks:
        errs, _ = check_page(root / s["path"], root)
        if errs:
            high_fail.append({"path": s["path"], "errs": errs})
    stats["high_risk_sample"] = {"sampled": 30, "pass": 30 - len(high_fail),
                                 "paths": [s["path"] for s in high_picks], "fail": high_fail[:5]}
    # 3) cross-platform 60 dual + diff check
    cross_meta = [s for s in sheets if "cross-platform" in s["path"].split("/")]
    cp_picks = rng.sample(cross_meta, 60)
    cp_fail = []
    for s in cp_picks:
        p = root / s["path"]
        errs, _ = check_page(p, root)
        errs += check_cross_page(p, s, root)
        if errs:
            cp_fail.append({"path": s["path"], "errs": errs})
    stats["cross_platform_sample"] = {"sampled": 60, "pass": 60 - len(cp_fail), "fail": cp_fail[:5]}
    # 4) all cross pages programmatic check (510)
    cross_fail = []
    for s in sheets:
        if "platforms" in s and len(s.get("platforms", [])) >= 2:
            if s["path"].split("/")[0] == "cross-platform" or s["subtype"].endswith("-cross"):
                errs, _ = check_page(root / s["path"], root)
                errs += check_cross_page(root / s["path"], s, root)
                if errs:
                    cross_fail.append({"path": s["path"], "errs": errs[:3]})
    stats["cross_all_checked"] = {"total": sum(1 for s in sheets if "platforms" in s and len(s.get("platforms", [])) >= 2),
                                  "fail": len(cross_fail), "sample": cross_fail[:5]}
    # 5) similarity same subtype+type full pairs and R06 vs R05 sample
    if not args.skip_sim:
        by_st = defaultdict(list)
        for s in sheets:
            by_st[(s["subtype"], s["sheet_type"])].append(s["path"])
        pairs, sum_j, max_j, max_pair, ge80, high_pairs = 0, 0.0, 0.0, None, 0, []
        for (sk, st), ps in sorted(by_st.items()):
            sets = {}
            for rel in ps:
                txt = (root / rel).read_text(encoding="utf-8")
                _, b = parse_fm(txt)
                sets[rel] = ngrams(b, 6)
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    jv = jac(sets[ps[i]], sets[ps[j]])
                    pairs += 1
                    sum_j += jv
                    if jv > max_j:
                        max_j = jv
                        max_pair = [ps[i], ps[j]]
                    if jv >= 0.80:
                        ge80 += 1
                        if len(high_pairs) < 5:
                            high_pairs.append([ps[i], ps[j], round(jv, 4)])
        stats["similarity_same_subtype_type"] = {"n_gram": 6, "pairs": pairs, "avg": round(sum_j / max(1, pairs), 4),
                                                 "max": round(max_j, 4), "max_pair": max_pair,
                                                 "ge_0.80": ge80, "high_pairs": high_pairs}
        rng2 = random.Random(42)
        sel = rng2.sample(list(range(len(sheets))), 333)
        cpairs, sum_c, max_c, max_cp = 0, 0.0, 0.0, None
        for idx in sel:
            rel6 = sheets[idx]["path"]
            rel5 = rel6.replace("r06-", "r05-", 1)
            p5 = root / rel5
            if not p5.exists():
                continue
            _, b6 = parse_fm((root / rel6).read_text(encoding="utf-8"))
            _, b5 = parse_fm(p5.read_text(encoding="utf-8"))
            jv = jac(ngrams(b6, 6), ngrams(b5, 6))
            cpairs += 1
            sum_c += jv
            if jv > max_c:
                max_c = jv
                max_cp = [rel6, rel5]
        stats["similarity_r06_vs_r05_sample"] = {"pairs": cpairs, "avg": round(sum_c / max(1, cpairs), 4),
                                                 "max": round(max_c, 4), "max_pair": max_cp}
    if args.write_report:
        Path(args.write_report).write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:12000])
    bad = bool(sample_fail or high_fail or cp_fail or cross_fail)
    if not args.skip_sim:
        bad = bad or stats.get("similarity_same_subtype_type", {}).get("ge_0.80", 0) > 0
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
