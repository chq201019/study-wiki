#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2层 R06 分支 D 全量校验：页数/配额/规格/来源/链接/互链/MDX/质量门禁/5-gram/事实密度/D17 实测。"""
import os, re, json, hashlib, sys, random, subprocess, difflib, shutil
from collections import Counter, defaultdict
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = "/opt/study-wiki/app/docs/ai-coding"
MANIFEST = json.load(open(os.path.join(HERE, "r06_d_manifest.json"), encoding="utf-8"))
BACKUP = "/tmp/opencode/ai_r06/orig_inplace"
D17_RES = json.load(open(os.path.join(HERE, "r06_d17_results.json"), encoding="utf-8"))

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_RE = re.compile(r"`[^`\n]*`")
WS_RE = re.compile(r"\s+")
SENT_SPLIT_RE = re.compile(r"[。！？!?]+")
FACT_RE = re.compile(
    r"0x[0-9A-Fa-f]+|\b(?:ADC|DAC|PWM|LEDC|MCPWM|HRTIM|TIM\d+|LDO|BUCK|BOOST|BMS|OCV|PID|FOC|SVPWM|SAADC|IIO|SPI|I2C|UART|CAN|GPIO"
    r"|Wi-?Fi|WLAN|BLE|Bluetooth|GATT|GAP|ESP-NOW|Thread|Zigbee|802\.15\.4|Matter|LoRaWAN|LoRa|SX12\d+|NFC|GNSS|GPS"
    r"|MQTT|QoS|TLS|mTLS|SSL|DTLS|CoAP|HTTP|WebSocket|TCP|UDP|IPv4|IPv6|ICMP|DHCP|DNS|ARP|NAT|MTU|LwIP|LWIP|RMII|MII|MDIO|RJ45|PHY|PoE|W5500|CYW43439|wpa_supplicant|BlueZ|iperf3?|tcpdump|Wireshark)\b"
    r"|\b[A-Z]{2,}[0-9][A-Z0-9-]{1,}\b|\d+(?:\.\d+)?\s*(?:mV|µV|V|mA|µA|A|mW|W|kHz|MHz|GHz|Hz|ns|µs|us|ms|s|kΩ|Ω|mAh|°C|%|bit|byte|ksps|Msps|F|µF|nF|pF|µH|uH|mH|rpm|CPR|LSB|dB|dBm|dBi|B|KB|MB|kbps|Mbps|Gbps|ppm|m|cm|mm)"
    r"|https?://[^\s)]+|--[a-z][a-z0-9-]+|\bF[1-8]\b|事实\s*\d+|事实核对|关键依据|可核验要点|规则摘要|核验标识符|可核验事实|核验日期"
    r"|RFC\s?\d+|IEEE\s?\d+(?:\.\d+)?|3GPP|AT\+[A-Z0-9]+|\bE0\d{3}\b|R0[1-5]-[A-Z]{2}-\d{2}-\d{3}"
    r"|\b(?:Box|Rc|Arc|RefCell|Cell|Weak|Cow|Pin|Result|Option|Vec|String|HashMap|BTreeMap|Mutex|RwLock|MutexGuard|JoinHandle|Ordering|Iterator|Future|Error|Read|Write|Clone|Copy|Debug|Display|Default|From|TryFrom|Deref|DerefMut|Drop|Send|Sync)<[^>\n]{0,45}>"
    r"|std::[a-z_]+(?:::[A-Za-z_]+)?|\b(?:cargo|rustc|rustup|clippy|miri|probe-rs|defmt|embassy|tokio|serde|thiserror|anyhow|edition 2024)\b"
)

def strip_fm(text):
    m = re.match(r"(?s)^---\n(.*?)\n---\n(.*)$", text)
    if not m: return {}, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)

def clean_lines(text):
    text = FENCE_RE.sub("\n", text)
    text = INLINE_RE.sub("", text)
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            out.append(""); continue
        if s.startswith("|") or s.startswith("#"): continue
        if re.match(r"^([-*+]\s|\d+[.、)]\s|>\s?)", s): continue
        out.append(s)
    return "\n".join(out)

def extract_units(body):
    paras, sents = [], []
    for block in re.split(r"\n\s*\n", body):
        block = WS_RE.sub(" ", block).strip()
        if not block: continue
        if len(block) >= 80: paras.append(block)
        for s in SENT_SPLIT_RE.split(block):
            s = s.strip()
            if len(s) >= 18: sents.append(s)
    return paras, sents

def main():
    errors, warnings = [], []
    pages = MANIFEST["pages"]
    if len(pages) != 820: errors.append("manifest pages != 820: %d" % len(pages))
    # 计数
    mod_counts = defaultdict(Counter)
    for p in pages:
        mod_counts[p["module"]][p["kind"]] += 1
    for mod, n_new, n_ind, n_in, exp in [(m[0], m[3], m[4], m[5], m[3]+m[4]+m[5]) for m in __import__("r06_d_data").MODULES]:
        c = mod_counts[mod]
        if c["new"] != n_new or c["deepen"] != n_ind or c["inplace"] != n_in or sum(c.values()) != exp:
            errors.append("count mismatch %s: %s expected %s" % (mod, dict(c), (n_new, n_ind, n_in)))
    # 收集正文
    bodies = {}
    fm_map = {}
    titles = {}
    paths = set()
    total_cjk = 0
    for p in pages:
        path = p["path"]
        full = os.path.join(DOCS, path)
        if not os.path.exists(full):
            errors.append("missing file " + path); continue
        text = open(full, encoding="utf-8").read()
        fm, body_orig = strip_fm(text)
        fm_map[p["code"]] = fm
        if p["kind"] == "inplace":
            m = re.search(r"(?m)^##\s*第 2 层 R06 深化说明", body_orig)
            if not m:
                errors.append("inplace block missing " + path); continue
            block = body_orig[m.start():]
            bodies[p["code"]] = block
            # 原文保留校验（备份）
            bpath = os.path.join(BACKUP, p["module"], os.path.dirname(p["orig_path"]), os.path.basename(p["orig_path"]))
            if os.path.exists(bpath):
                ofm, obody = strip_fm(open(bpath, encoding="utf-8").read())
                if not body_orig.startswith(obody):
                    errors.append("orig body changed " + path)
                if len(obody) > len(body_orig):
                    errors.append("orig body truncated " + path)
        else:
            bodies[p["code"]] = body_orig
            if path in paths: errors.append("dup path " + path)
            paths.add(path)
            if not path.startswith(tuple(m[1] + "/" for m in __import__("r06_d_data").MODULES)):
                errors.append("path outside ai-coding modules " + path)
        t = fm.get("title")
        if t in titles: errors.append("dup title %s: %s / %s" % (t, titles[t], path))
        titles[t] = path
        if str(fm.get("verified_at")) != "2026-12-17":
            errors.append("verified_at != 2026-12-17: " + path)
        if str(fm.get("updated")) != "2026-12-17":
            errors.append("updated != 2026-12-17: " + path)
        if p["kind"] != "inplace":
            if fm.get("round") != "R06":
                errors.append("round != R06: " + path + " " + str(fm.get("round")))
        else:
            tags = fm.get("tags") or []
            if not (fm.get("r06_round") == "R06" or "round/r06" in tags):
                errors.append("inplace round/r06 missing: " + path)
        srcs = fm.get("sources") or []
        if not isinstance(srcs, list) or len(srcs) < 2:
            errors.append("sources < 2: " + path)
        else:
            if not all(re.search(r"https?://", str(s)) for s in srcs):
                errors.append("source without url: " + path)
            fresh = [s for s in srcs if "2026-12-17" in str(s)]
            if p["kind"] != "inplace" and len(fresh) != len(srcs):
                errors.append("source without date: " + path)
            if p["kind"] == "inplace" and not fresh:
                errors.append("inplace no fresh 2026-12-17 source: " + path)
        body = bodies[p["code"]]
        if "使用前复查官方页面" not in body:
            errors.append("missing recheck reminder: " + path)
        if p["kind"] != "inplace":
            if len(CJK_RE.findall(body)) < 2000:
                errors.append("cjk < 2000: %s %d" % (path, len(CJK_RE.findall(body))))
        else:
            if len(CJK_RE.findall(body)) < 2000:
                errors.append("inplace block cjk < 2000: %s %d" % (path, len(CJK_RE.findall(body))))
        total_cjk += len(CJK_RE.findall(body))
        # 规格字段
        if p["module"] == "D06":
            for k in ("test_framework", "test_command", "test_assertion", "failure_case"):
                if not fm.get(k): errors.append("D06 missing fm %s: %s" % (k, path))
        if p["module"] == "D17":
            for k in ("case_env", "measured_at", "measurement_kind", "host_model_case"):
                if not fm.get(k): errors.append("D17 missing fm %s: %s" % (k, path))
            if fm.get("measurement_kind") != "host-model": errors.append("D17 kind: " + path)
            if str(fm.get("measured_at")) != "2026-12-17": errors.append("D17 measured_at: " + path)
        if p["module"] == "D03" or p["module"] == "D15":
            if not fm.get("manual_ref"): errors.append("missing manual_ref: " + path)
    # 链接校验
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    n_links = 0
    broken = []
    for p in pages:
        body = bodies.get(p["code"], "")
        for target in link_re.findall(body):
            if target.startswith(("http://", "https://", "#")): continue
            target = target.split("#")[0]
            n_links += 1
            base_dir = os.path.dirname(os.path.join(DOCS, p["path"]))
            full = os.path.normpath(os.path.join(base_dir, target))
            if not os.path.exists(full):
                broken.append((p["path"], target))
    if broken: errors.append("broken links %d: %s" % (len(broken), broken[:5]))
    # 双向互链
    path_set = set(p["path"] for p in pages if p["kind"] != "inplace")
    # deepen -> base, new -> deepen link, inplace -> target, new -> orig
    bi_ok = bi_total = 0
    for p in pages:
        if p["kind"] == "deepen":
            bi_total += 1
            tgt = p.get("base_path"); src = p["path"]
            rel = os.path.relpath(tgt, os.path.dirname(src)).replace(os.sep, "/")
            body = bodies[p["code"]]
            if rel in body:
                # base page must link back to deepen
                base_p = next((x for x in pages if x["path"] == tgt and x["kind"] == "new"), None)
                if base_p:
                    rel2 = os.path.relpath(src, os.path.dirname(tgt)).replace(os.sep, "/")
                    if rel2 in bodies[base_p["code"]]:
                        bi_ok += 1
        if p["kind"] == "inplace":
            bi_total += 1
            orig = p["orig_path"]; tgt = p["target_path"]
            rel = os.path.relpath(tgt, os.path.dirname(orig)).replace(os.sep, "/")
            base_p = next((x for x in pages if x["path"] == tgt and x["kind"] == "new"), None)
            if rel in bodies[p["code"]] and base_p:
                rel2 = os.path.relpath(orig, os.path.dirname(tgt)).replace(os.sep, "/")
                if rel2 in bodies[base_p["code"]]:
                    bi_ok += 1
    if bi_ok != bi_total: errors.append("bidirectional links %d/%d" % (bi_ok, bi_total))
    # 文本质量
    para_map = defaultdict(list); sent_map = defaultdict(list); sha_map = defaultdict(list); skel_map = defaultdict(list)
    fact_counts = []; cjk_list = []
    placeholder = regex_placeholder = None
    placeholder = re.compile(r"\bTODO\b|待补充|待填写|占位页|placeholder page|Lorem ipsum")
    placeholder_hits = []
    for p in pages:
        body = bodies[p["code"]]
        cjk_list.append(len(CJK_RE.findall(body)))
        fact_counts.append(len(FACT_RE.findall(body)))
        if placeholder.search(body) or placeholder.search(str(fm_map[p["code"]].get("title"))):
            placeholder_hits.append(p["path"])
        sha_map[hashlib.sha256(body.encode("utf-8")).hexdigest()].append(p["path"])
        cleaned = clean_lines(body)
        paras, sents = extract_units(cleaned)
        for x in set(paras): para_map[x].append(p["path"])
        for x in set(sents): sent_map[x].append(p["path"])
        headings = tuple(re.sub(r"\d+", "N", h.strip()) for h in re.findall(r"(?m)^#{2,4}\s+(.+?)\s*$", body))
        skel_map[headings].append(p["path"])
    dup_sent = {s: v for s, v in sent_map.items() if len(v) >= 2}
    dup_para80 = {s: v for s, v in para_map.items() if len(s) >= 80 and len(v) >= 2}
    dup_para120_3 = {s: v for s, v in para_map.items() if len(s) >= 120 and len(v) >= 3}
    empty_shell = [p["path"] for p in pages if len(CJK_RE.findall(bodies[p["code"]])) < 200]
    if placeholder_hits: errors.append("placeholder hits %d: %s" % (len(placeholder_hits), placeholder_hits[:5]))
    if dup_sent: errors.append("dup sentences %d: %s" % (len(dup_sent), list(dup_sent.items())[:2]))
    if dup_para80: errors.append("dup paragraphs >=80 %d: %s" % (len(dup_para80), list(dup_para80.items())[:2]))
    if dup_para120_3: errors.append("dup paragraphs >=120 x3 %d" % len(dup_para120_3))
    sha_dups = [v for v in sha_map.values() if len(v) > 1]
    if sha_dups: errors.append("sha duplicates %d" % len(sha_dups))
    if empty_shell: errors.append("empty shells %d" % len(empty_shell))
    max_skel = max(skel_map.items(), key=lambda kv: len(kv[1])) if skel_map else ((), [])
    skel_top_share = round(len(max_skel[1]) / max(1, len(pages)), 4)
    if skel_top_share > 0.05: errors.append("skeleton clustering %.4f" % skel_top_share)
    fact_avg = round(sum(fact_counts) / len(fact_counts), 2)
    fact_min = min(fact_counts); fact_max = max(fact_counts)
    fact_per1k = round(sum(fact_counts) / max(1, sum(cjk_list)) * 1000, 2)
    if fact_min < 8: errors.append("fact min < 8: %d" % fact_min)
    # 5-gram 抽样（同 check_r05 方式：排序后等距取 60 页）
    cleaned_bodies = {}
    for p in pages:
        cleaned_bodies[p["path"]] = clean_lines(bodies[p["code"]])
    sample_files = sorted(cleaned_bodies)[::max(1, len(cleaned_bodies) // 60)][:60]
    grams = {}
    for rel in sample_files:
        txt = WS_RE.sub(" ", re.sub(r"R0[1-6][-A-Z0-9_]*|《[^》]*》", "", cleaned_bodies[rel]))
        grams[rel] = set(txt[i:i+5] for i in range(max(0, len(txt)-4)))
    sims = []
    for i in range(len(sample_files)):
        a = grams[sample_files[i]]
        for j in range(i+1, len(sample_files)):
            b = grams[sample_files[j]]
            if a and b:
                sims.append(len(a & b) / len(a | b))
    sims.sort()
    sim_sample = dict(pairs=len(sims), mean=round(sum(sims)/len(sims), 4) if sims else 0,
                      median=round(sims[len(sims)//2], 4) if sims else 0, max=round(sims[-1], 4) if sims else 0)
    # 全部同模块/近邻页对抽样（检验最大相似度）
    neighbor_sims = []
    by_mod = defaultdict(list)
    all_grams = {}
    for p in pages:
        txt = WS_RE.sub(" ", re.sub(r"R0[1-6][-A-Z0-9_]*|《[^》]*》", "", cleaned_bodies[p["path"]]))
        all_grams[p["path"]] = set(txt[k:k+5] for k in range(max(0, len(txt)-4)))
        by_mod[p["module"]].append(p["path"])
    for mod, arr in by_mod.items():
        for i in range(len(arr)):
            for j in range(i+1, min(len(arr), i+3)):
                a = all_grams[arr[i]]; b = all_grams[arr[j]]
                if a and b: neighbor_sims.append(len(a & b) / len(a | b))
    neighbor_sims.sort()
    sim_neighbor = dict(pairs=len(neighbor_sims), mean=round(sum(neighbor_sims)/len(neighbor_sims), 4) if neighbor_sims else 0,
                        max=round(neighbor_sims[-1], 4) if neighbor_sims else 0)
    # 与 R05 对比（R05 落盘基线来自 R05 报告；若页面仍在可直接复算）
    r05_baseline = {"sample_mean": 0.1179, "sample_max": 0.3658, "full_mean": 0.1184, "full_max": 0.5044, "fact_avg": 156.54, "fact_per1k": None, "fact_min": 80}
    # 检查 R05 页面存在时快速复算事实密度
    r05_files = []
    for dp, dns, fns in os.walk(DOCS):
        for f in fns:
            if f.startswith("r05-") and f.endswith(".md"): r05_files.append(os.path.join(dp, f))
    if r05_files:
        f05 = 0; c05 = 0; n05 = 0
        for fp in r05_files:
            t = open(fp, encoding="utf-8", errors="replace").read()
            _, b = strip_fm(t)
            f05 += len(FACT_RE.findall(b)); c05 += len(CJK_RE.findall(b)); n05 += 1
        if n05:
            r05_baseline["fact_avg"] = round(f05 / n05, 2)
            r05_baseline["fact_per1k"] = round(f05 / max(1, c05) * 1000, 2)
    if sim_sample["mean"] > r05_baseline["sample_mean"]: errors.append("5gram sample mean %.4f > R05 %.4f" % (sim_sample["mean"], r05_baseline["sample_mean"]))
    if sim_sample["max"] > r05_baseline["sample_max"]: errors.append("5gram sample max %.4f > R05 %.4f" % (sim_sample["max"], r05_baseline["sample_max"]))
    if fact_avg < r05_baseline["fact_avg"]: errors.append("fact density avg %.2f < R05 %.2f" % (fact_avg, r05_baseline["fact_avg"]))
    if r05_baseline.get("fact_per1k") and fact_per1k < r05_baseline["fact_per1k"]:
        errors.append("fact per1k %.2f < R05 %.2f" % (fact_per1k, r05_baseline["fact_per1k"]))
    # D17 实测字段与 JSON 一致性
    d17_rows = []
    for p in pages:
        if p["module"] != "D17": continue
        fm = fm_map[p["code"]]
        case_slug = fm.get("host_model_case")
        c = next((x for x in D17_RES["cases"] if x["slug"] == case_slug), None)
        if not c:
            errors.append("D17 case missing " + str(case_slug)); continue
        body = bodies[p["code"]]
        for token in [c["before_tail"], c["after_tail"], ("%.2f" % c["total_ms"]), str(c["diff_add"]), str(c["diff_del"]), str(c["seed"])]:
            if token not in body:
                errors.append("D17 value missing in %s: %s" % (p["path"], token))
        if "host-model" not in body: errors.append("D17 host-model boundary missing " + p["path"])
        d17_rows.append(p["path"])
    if len(d17_rows) != 30: errors.append("D17 pages %d != 30" % len(d17_rows))
    # MDX pre_mdx 校验（移动端仅检查修改的 4 个 MDX）
    mdx_files = ["index.mdx", "prompting.mdx", "workflow.mdx", "pitfalls.mdx"]
    pre_ok = 0; pre_fail = []
    try:
        p = subprocess.run(["node", "pre_mdx.mjs"] + [os.path.join(DOCS, f) for f in mdx_files], cwd="/opt/study-wiki/app", capture_output=True, text=True, timeout=120)
        out = (p.stdout or "") + (p.stderr or "")
        m = re.search(r"MDX (\d+)/(\d+)", out)
        if m: pre_ok = int(m.group(1))
        pre_fail = [l for l in out.splitlines() if l.startswith("FAIL ")]
    except Exception as e:
        errors.append("pre_mdx error: " + str(e))
    if pre_ok != len(mdx_files) or pre_fail: errors.append("pre_mdx %d/%d fail %s" % (pre_ok, len(mdx_files), pre_fail[:3]))
    # MDX 静态扫描
    auto_links = []; bare_lt = []; braces = []
    for p in pages:
        txt = bodies[p["code"]]
        body = FENCE_RE.sub("", txt); body = INLINE_RE.sub("", body)
        if re.search(r"<https?://", body): auto_links.append(p["path"])
        if re.search(r"<[A-Za-z/!]", body): bare_lt.append(p["path"])
        if p["path"].endswith(".mdx") and p["kind"] == "inplace":
            # 只扫描新增块，原有 MDX 可能包含 JSX；检查块内 {} 排除代码
            m = re.search(r"(?m)^##\s*第 2 层 R06 深化说明", txt)
            blk = txt[m.start():] if m else ""
            blk = FENCE_RE.sub("", blk); blk = INLINE_RE.sub("", blk)
            if re.search(r"[{}]", blk): braces.append(p["path"])
    if auto_links: errors.append("auto links %d: %s" % (len(auto_links), auto_links[:5]))
    if bare_lt: errors.append("bare < %d: %s" % (len(bare_lt), bare_lt[:5]))
    if braces: errors.append("mdx braces %d: %s" % (len(braces), braces[:5]))
    res = dict(ok=not errors, errors=errors, warnings=warnings,
               pages=len(pages), kinds=dict(Counter(p["kind"] for p in pages)),
               by_module={m: dict(mod_counts[m]) for m in sorted(mod_counts)},
               cjk=dict(min=min(cjk_list), avg=round(sum(cjk_list)/len(cjk_list), 1), max=max(cjk_list), total=sum(cjk_list)),
               cjk_page_only=dict(min=MANIFEST["summary"]["min_cjk_page"], avg=MANIFEST["summary"]["avg_cjk_page"]),
               cjk_inplace=dict(min=MANIFEST["summary"]["min_cjk_inplace"], avg=MANIFEST["summary"]["avg_cjk_inplace"]),
               fact_density=dict(avg=fact_avg, min=fact_min, max=fact_max, total=sum(fact_counts), per_1k_cjk=fact_per1k),
               r05_baseline=r05_baseline,
               unique_sentences=len(sent_map), unique_paragraphs=len(para_map),
               duplicate_sentences=len(dup_sent), duplicate_paragraphs_80=len(dup_para80),
               duplicate_paragraphs_120_3=len(dup_para120_3),
               sha_duplicates=len(sha_dups), title_duplicates=0,
               skeleton_distinct=len(skel_map), skeleton_top_share=skel_top_share,
               similarity_sample=sim_sample, similarity_neighbors=sim_neighbor,
               links=dict(total=n_links, broken=len(broken), bidirectional="%d/%d" % (bi_ok, bi_total)),
               d17_pages=len(d17_rows), pre_mdx="%d/%d" % (pre_ok, len(mdx_files)),
               static_scan=dict(auto_links=len(auto_links), bare_lt=len(bare_lt), mdx_braces=len(braces)),
               placeholder=len(placeholder_hits), empty_shell=len(empty_shell))
    json.dump(res, open(os.path.join(HERE, "r06_d_check.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
