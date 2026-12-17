#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R05 多平台速查表质量独立复核：6-gram 相似度、跨轮去重、分层/高风险/跨平台抽样与统计。"""
import argparse, hashlib, json, random, re, sys
from pathlib import Path
from collections import Counter, defaultdict
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2

KW8 = ["Wi-Fi", "BLE", "以太网", "Thread", "LoRaWAN", "MQTT", "TLS", "TCP/UDP"]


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
    out = []; inb = False; buf = []
    for line in txt.splitlines():
        if line.startswith("```"):
            if not inb:
                inb = True
            else:
                inb = False
                out.append("")
            continue
        if not inb:
            out.append(line)
    return "\n".join(out)


def ngrams(text, n=6):
    s = re.sub(r"\s+", "", text)
    return {s[i:i+n] for i in range(max(0, len(s) - n + 1))}


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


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
    if fm.get("round") != "R05" or fm.get("verified_at") != "2026-12-16":
        errs.append("round/date")
    tags = fm.get("tags", []) or []
    if "round/r05" not in tags or not any(str(t).startswith("topic/") for t in tags):
        errs.append("tags")
    if len(fm.get("sources", []) or []) < 4:
        errs.append("sources<4")
    if "R05" not in fm.get("title", ""):
        errs.append("title lacks R05")
    nocode = strip_code(txt)
    sec = re.search(r"## 12 个核心要点\n(.*?)\n## 对照表", body, re.S)
    pts = re.findall(r"^(\d+)\. ", sec.group(1), re.M) if sec else []
    if [int(x) for x in pts] != list(range(1, 13)):
        errs.append(f"points {pts}")
    if not re.search(r"^\|.*\|\n\| ---", nocode, re.M):
        errs.append("no table")
    if "```" not in txt:
        errs.append("no code")
    if len(re.findall(r"^- ", re.search(r"## 来源与口径\n(.*?)\n## ", nocode, re.S).group(1), re.M)) < 4 if re.search(r"## 来源与口径\n(.*?)\n## ", nocode, re.S) else True:
        errs.append("body sources<4")
    for kw in KW8:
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
    return errs, {"title": fm.get("title", ""), "tags": tags, "domain": next((str(t).split("/", 1)[1] for t in tags if str(t).startswith("topic/")), ""),
                  "series": fm.get("series", "")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--write-report", default="")
    ap.add_argument("--skip-sim", action="store_true")
    ap.add_argument("--seed", type=int, default=20261216)
    args = ap.parse_args()
    root = Path(args.dir)
    manifest = json.load(open(root / "r05-manifest.json", encoding="utf-8"))
    sheets = manifest["sheets"]
    rng = random.Random(args.seed)
    stats = {"seed": args.seed, "total_sheets": len(sheets)}
    # 1) stratified 10% sample across 9 groups
    by_group = defaultdict(list)
    for s in sheets:
        by_group[s["group"]].append(s)
    groups = ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]
    quotas = {g: round(len(by_group[g]) * 0.1) for g in groups}
    # adjust sum to 333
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
    sample_groups = {}
    sample_fail = []
    sample_paths = []
    for g in groups:
        picks = rng.sample(by_group[g], quotas[g])
        ok = 0
        for s in picks:
            p = root / s["path"]
            errs, _ = check_page(p, root)
            if errs:
                sample_fail.append({"path": s["path"], "errs": errs})
            else:
                ok += 1
            sample_paths.append(s["path"])
        sample_groups[g] = {"sampled": len(picks), "pass": ok}
    stats["stratified_sample"] = {"total": sum(quotas.values()), "by_group": sample_groups, "pass": sum(v["pass"] for v in sample_groups.values()), "fail": sample_fail[:5]}
    # 2) high-risk 30
    high_keys = {"stm32-l0", "stm32-l1", "stm32-g0", "stm32-wb-wl", "stm32-mp1", "esp32-s2", "esp32-others", "rp2350",
                 "nrf54", "classic51", "stc89", "msp430fr59", "stm32-f1", "other-sbc", "rpi", "rockchip", "allwinner"}
    high_pool = [s for s in sheets if s["subtype"] in high_keys or s["sheet_type"] in ("porting", "error") or s["group"] == "cross-platform"]
    high_picks = rng.sample(high_pool, 30)
    high_fail = []
    for s in high_picks:
        errs, _ = check_page(root / s["path"], root)
        if errs:
            high_fail.append({"path": s["path"], "errs": errs})
    stats["high_risk_sample"] = {"sampled": 30, "pass": 30 - len(high_fail), "paths": [s["path"] for s in high_picks], "fail": high_fail[:5]}
    # 3) cross-platform 60 dual check
    cross_meta = [s for s in sheets if "cross-platform" in s["path"].split("/")]
    cp_picks = rng.sample(cross_meta, 60)
    cp_fail = []
    for s in cp_picks:
        p = root / s["path"]
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_fm(txt)
        errs, _ = check_page(p, root)
        plats = s.get("platforms", [])
        if len(plats) < 2 or len(set(plats)) < 2:
            errs.append("platforms<2")
        else:
            al, bl = R2.SUB[plats[0]]["label"], R2.SUB[plats[1]]["label"]
            nocode = strip_code(txt)
            if al not in txt or bl not in txt or f"### {al} 侧片段" not in txt or f"### {bl} 侧片段" not in txt:
                errs.append("dual labels/code")
            hdr_ok = False
            lines = nocode.splitlines()
            for i in range(len(lines) - 1):
                if lines[i].startswith("|") and lines[i + 1].startswith("| ---") and al in lines[i] and bl in lines[i]:
                    hdr_ok = True
            if not hdr_ok:
                errs.append("dual table header")
        if errs:
            cp_fail.append({"path": s["path"], "errs": errs})
    stats["cross_platform_sample"] = {"sampled": 60, "pass": 60 - len(cp_fail), "fail": cp_fail[:5]}
    # 4) 6-gram similarity same subtype+type (full pairs) and R05↔R04 sample
    if not args.skip_sim:
        by_st = defaultdict(list)
        for s in sheets:
            by_st[(s["subtype"], s["sheet_type"])].append(s["path"])
        pairs = 0; sum_j = 0.0; max_j = 0.0; max_pair = None; ge80 = 0; high_pairs = []
        for (sk, st), ps in sorted(by_st.items()):
            sets = {}
            for rel in ps:
                txt = (root / rel).read_text(encoding="utf-8")
                _, body = parse_fm(txt)
                sets[rel] = ngrams(body, 6)
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    jv = jac(sets[ps[i]], sets[ps[j]])
                    pairs += 1; sum_j += jv
                    if jv > max_j:
                        max_j = jv; max_pair = [ps[i], ps[j]]
                    if jv >= 0.80:
                        ge80 += 1
                        if len(high_pairs) < 5:
                            high_pairs.append([ps[i], ps[j], round(jv, 4)])
        stats["similarity_same_subtype_type"] = {"n_gram": 6, "pairs": pairs, "avg": round(sum_j / max(1, pairs), 4),
                                                 "max": round(max_j, 4), "max_pair": max_pair, "ge_0.80": ge80, "high_pairs": high_pairs}
        # R05 ↔ R04 sample 333
        r04_pool = [s["path"].replace("r05-", "r04-", 1) for s in sheets]
        rng2 = random.Random(42)
        sel = rng2.sample(list(range(len(sheets))), 333)
        cross_pairs = 0; sum_c = 0.0; max_c = 0.0; max_cp = None
        for idx in sel:
            rel5 = sheets[idx]["path"]
            rel4 = rel5.replace("r05-", "r04-", 1)
            p4 = root / rel4
            if not p4.exists():
                continue
            _, b5 = parse_fm((root / rel5).read_text(encoding="utf-8"))
            _, b4 = parse_fm(p4.read_text(encoding="utf-8"))
            jv = jac(ngrams(b5, 6), ngrams(b4, 6))
            cross_pairs += 1; sum_c += jv
            if jv > max_c:
                max_c = jv; max_cp = [rel5, rel4]
        stats["similarity_r05_vs_r04_sample"] = {"pairs": cross_pairs, "avg": round(sum_c / max(1, cross_pairs), 4),
                                                  "max": round(max_c, 4), "max_pair": max_cp}
    if args.write_report:
        Path(args.write_report).write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:12000])
    return 0 if not (sample_fail or high_fail or cp_fail) else 1


if __name__ == "__main__":
    sys.exit(main())
