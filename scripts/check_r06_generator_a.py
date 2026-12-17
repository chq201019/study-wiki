#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R06 分支 A：生成器一致性全量核对（标题-平台画像-主题-代码-来源）+ 200 篇分层抽样记录。"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r06_data as D

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R06）.txt"
OUT = Path("/tmp/opencode/r06_generator_consistency.json")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
FENCE_RE = re.compile(r"```([^\n]*)\n(.*?)```", re.S)

TOPIC_COND = {
    "rtos-kernel": r"tick|优先级|栈|堆|words|Hz|ms",
    "scheduling": r"tick|优先级|周期|WCET|CPU 负载|ms",
    "concurrency": r"队列|锁|临界区|ms|B",
    "isr-priority": r"抢占|ISR|抖动|tick|µs|ms",
    "rtos": r"看门狗|休眠|唤醒|tick|µs|ms|µA",
}

PKG_LANG = {
    "linux": "bash", "python": "python", "micropython": "python", "course": "python",
    "rust": "rust", "cpp": "cpp", "bench": "bash",
}


def parse_fm(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        return yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}, text[m.end():]
    except Exception:
        return {}, text[m.end():]


def parse_tokens(pkey):
    toks = set()
    for t in D.PROFILES[pkey]["topics"].values():
        toks |= set(t["regs"]) | set(t["apis"]) | set(t["pins"]) | set(t["errs"]) | set(t["irqs"])
    return toks


def main():
    own_tokens = {pk: parse_tokens(pk) for pk in D.PROFILES}
    rows = [l.split("\t") for l in MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    errors = []
    stats = Counter()
    records = []
    for r in rows:
        kind, mode, sec, batch, cjk_m, rel, title = r
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        fm, body = parse_fm(txt)
        if mode == "inplace":
            idx = body.rfind("## 第 2 层 R06 深化说明")
            b = body[idx:] if idx >= 0 else body
        else:
            b = body
        tags = [str(x) for x in (fm.get("tags") or [])]
        pks = [t.split("/", 1)[1] for t in tags if t.startswith("platform/")]
        pkey = pks[-1] if pks else ""
        topics = [t.split("/", 1)[1] for t in tags if t.startswith("topic/")]
        primary = next((t for t in topics if t in D.TOPICS), "")
        stats["checked"] += 1
        if pkey not in D.PROFILES:
            errors.append((rel, "unknown pkey", pkey))
            continue
        if primary not in D.TOPICS:
            errors.append((rel, "unknown primary topic", primary))
            continue
        cells = {}
        for m in re.finditer(r"^\|\s*(F\d)\s+[^|]*\|\s*(.*?)\s*\|$", b, re.M):
            cells[m.group(1)] = m.group(2)
        if len(cells) < 8:
            errors.append((rel, "missing fact cells", len(cells)))
            continue
        f1, f2, f3, f4, f5 = cells["F1"], cells["F2"], cells["F3"], cells["F4"], cells["F5"]
        pt = D.pools_for(pkey, primary)
        f3n, f4n, f5n = f3.replace("｜", "|").replace("＜", "<").replace("＞", ">"), f4.replace("｜", "|").replace("＜", "<").replace("＞", ">"), f5.replace("｜", "|").replace("＜", "<").replace("＞", ">")
        if not f1.strip():
            errors.append((rel, "F1 empty"))
        # 主题条件一致性
        if not re.search(TOPIC_COND[primary], f2):
            errors.append((rel, "F2 cond mismatches primary topic", primary, f2[:60]))
        else:
            stats["topic_cond_ok"] += 1
        # 画像池一致性：F3 含画像 regs+apis，F4 含 pins+irqs，F5 含 errs
        m3 = re.match(r"^(.*?) 与 (.*?)；接口调用 (.*?) / (.*)$", f3n)
        m4 = re.match(r"^(.*?)；中断/事件 (.*)$", f4n)
        f5parts = f5n.split("；")
        cell_ok = False
        if m3 and m4 and len(f5parts) == 2:
            r1, r2, a1, a2 = m3.groups()
            p1, i1 = m4.groups()
            cell_ok = (r1 in pt["regs"] and r2 in pt["regs"] and a1 in pt["apis"] and a2 in pt["apis"]
                       and p1 in pt["pins"] and i1 in pt["irqs"]
                       and all(x in pt["errs"] for x in f5parts))
        if not cell_ok:
            errors.append((rel, "F3/F4/F5 not exactly from own profile pools", pkey, primary))
        else:
            stats["profile_pool_ok"] += 1
        # 来源一致性
        srcs = fm.get("sources") or []
        if not srcs or not all(isinstance(x, str) and len(x) > 10 for x in srcs):
            errors.append((rel, "sources incomplete"))
        else:
            stats["sources_ok"] += 1
        # 平台签名与代码块：语言、画像 token
        fences = FENCE_RE.findall(b)
        if len(fences) < 2:
            errors.append((rel, "missing code fences", len(fences)))
            continue
        main_lang = fences[0][0].strip().split()[0] if fences[0][0].strip() else ""
        expected_lang = PKG_LANG.get(pkey, "c")
        if main_lang != expected_lang:
            errors.append((rel, "language mismatch", pkey, main_lang, expected_lang))
        else:
            stats["lang_ok"] += 1
        main_code = fences[0][1]
        if not any(tok in main_code for tok in own_tokens[pkey]):
            errors.append((rel, "main code lacks own profile token", pkey))
        else:
            stats["signature_ok"] += 1
        evidence = f3 + " " + f4 + " " + f5 + "\n" + main_code
        if any(tok in evidence for tok in own_tokens[pkey]) and cell_ok:
            stats["own_signature_ok"] += 1
            stats["no_pollution"] += 1
        else:
            errors.append((rel, "profile pollution in F3/F4/F5/evidence", pkey))
        # 主题/对象关键词与标题一致性（标题包含对象或模块关键词）
        obj = cells["F1"].split("（")[0].strip()
        if obj and obj not in title and obj.strip("《》") not in title:
            # 标题带修饰后缀/前缀“深化：”或对象引用书名号
            if obj.lstrip("《").rstrip("》") not in title:
                errors.append((rel, "title lacks object", obj[:30], title[:40]))
        records.append({
            "rel": rel, "section": sec, "batch": batch, "title": title, "pkey": pkey,
            "topic": primary, "lang": main_lang, "f1": f1, "f2": f2[:160],
            "f3": f3, "f4": f4, "f5": f5, "sources": len(srcs),
        })
    # 200 篇分层抽样（按栏目最大余数法）
    by_sec = {}
    for rec in records:
        by_sec.setdefault(rec["section"], []).append(rec)
    secs = ["hardware", "software", "course", "chips", "reference", "quickstart"]
    total = len(records)
    raw = [(s, 200 * len(by_sec.get(s, [])) / total) for s in secs]
    alloc = {s: int(v) for s, v in raw}
    rem = 200 - sum(alloc.values())
    for s, v in sorted(raw, key=lambda x: -(x[1] - int(x[1]))):
        if rem <= 0:
            break
        alloc[s] += 1
        rem -= 1
    sample = []
    for s in secs:
        pool = sorted(by_sec.get(s, []), key=lambda x: hashlib.sha256(("r06-gen-audit|" + x["rel"]).encode()).hexdigest())
        sample.extend(pool[:alloc[s]])
    res = {
        "ok": not errors,
        "checked": stats["checked"],
        "stats": dict(stats),
        "pkey_distribution": dict(Counter(x["pkey"] for x in records)),
        "topic_distribution": dict(Counter(x["topic"] for x in records)),
        "error_count": len(errors),
        "errors": [list(e) for e in errors[:200]],
        "sample_200": sample,
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "sample_200"}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
