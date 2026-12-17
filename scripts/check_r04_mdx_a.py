#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R04 分支 A：对全部 6,720 篇做 pre_mdx 编译与静态 MDX 危险语法扫描。"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = Path("/opt/study-wiki/app/docs")
MANIFEST = ROOT / "docs/分支A-软硬件wiki路径清单（第2层·R04）.txt"
APP = Path("/opt/study-wiki/app")
FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_RE = re.compile(r"`[^`\n]*`")
MATH_BLOCK_RE = re.compile(r"\$\$.*?\$\$", re.S)
MATH_INLINE_RE = re.compile(r"(?<!\\)\$[^$\n]+\$")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json-out", default="/tmp/opencode/r04_mdx_a.json")
    args = ap.parse_args()
    rows = [l.split("\t") for l in MANIFEST.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    files = [r[5] for r in rows]
    mdx_ext = [f for f in files if f.endswith(".mdx")]
    errors, warnings = [], []
    auto_links, bare_lt, braces = [], [], []
    for rel in files:
        text = (DOCS / rel).read_text(encoding="utf-8", errors="replace")
        body = FENCE_RE.sub("", text)
        body = INLINE_RE.sub("", body)
        if re.search(r"<https?://", body):
            auto_links.append(rel)
        b2 = MATH_BLOCK_RE.sub("", body)
        b2 = MATH_INLINE_RE.sub("", b2)
        if re.search(r"<[A-Za-z/!]", b2):
            bare_lt.append(rel)
        if rel.endswith(".mdx") and re.search(r"[{}]", b2):
            braces.append(rel)
    if auto_links:
        errors.append(f"auto links {len(auto_links)}: {auto_links[:5]}")
    if bare_lt:
        errors.append(f"bare < {len(bare_lt)}: {bare_lt[:5]}")
    if braces:
        errors.append(f"mdx braces {len(braces)}: {braces[:5]}")
    pre_mdx = str(APP / "pre_mdx.mjs")
    abs_files = [str(DOCS / f) for f in files]
    ok = 0
    fail = []
    batch = 100
    for i in range(0, len(abs_files), batch):
        chunk = abs_files[i:i+batch]
        p = subprocess.run(["node", pre_mdx] + chunk, cwd=str(APP), capture_output=True, text=True)
        out = (p.stdout or "") + (p.stderr or "")
        m = re.search(r"MDX (\d+)/(\d+)", out)
        if m:
            ok += int(m.group(1))
        for line in out.splitlines():
            if line.startswith("FAIL "):
                fail.append(line)
        if p.returncode != 0 and not m:
            errors.append(f"pre_mdx batch {i//batch+1} failed: {out[:300]}")
    if ok != len(files) or fail:
        errors.append(f"pre_mdx passed {ok}/{len(files)} fail {len(fail)}: {fail[:5]}")
    res = {
        "ok": not errors,
        "files_total": len(files),
        "mdx_ext_files": len(mdx_ext),
        "pre_mdx_passed": ok,
        "pre_mdx_failed": len(fail),
        "pre_mdx_failures": fail[:20],
        "static_scan": {"auto_links": len(auto_links), "bare_lt": len(bare_lt), "mdx_braces": len(braces)},
        "errors": errors,
        "warnings": warnings,
    }
    Path(args.json_out).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
