#!/usr/bin/env python3
"""E32 代码/命令示例抽检：Rust 抽样 rustc 编译 ≥30 块；Python/Shell 语法抽检 ≥20 块。

- Rust 块从分支 B 内容页抽取，优先 C01/C02/C03/C04/C08/C10 中带 fn main 且不依赖嵌入式外部 crate 的完整示例；
- Python/Shell 块从分支 A/D 文稿抽取，Python 用 ast.parse、Shell 用 bash -n（临时文件）校验；
- 输出抽检数量、通过数与失败样例，任何抽检失败返回非 0。
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
FENCE_RE = re.compile(r"(?ms)^```([^\n`]*)\n(.*?)^```")
EXTERNAL_PAT = re.compile(
    r"#!\[no_std\]|use\s+(cortex_m|embassy|embedded_hal|stm32|nrf|rp_pico|panic_|heapless|defmt|rtic|probe_rs|nb::|embedded_)"
    r"|extern\s+crate\s+(cortex_m|embassy|stm32|nrf|rp_pico|panic_|heapless|defmt|rtic)"
)


def iter_blocks(paths):
    for rel in paths:
        text = open(rel, encoding="utf-8", errors="replace").read()
        m = FM_RE.match(text)
        body = text[m.end():] if m else text
        for fm in FENCE_RE.finditer(body):
            lang = fm.group(1).strip().split()[0].lower() if fm.group(1).strip() else ""
            code = fm.group(2).rstrip() + "\n"
            yield rel, lang, code


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--json-out", default="")
    ap.add_argument("--rustc", default="")
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    rustc = args.rustc or shutil.which("rustc")
    if not rustc:
        import glob as _glob
        cands = sorted(_glob.glob("/tmp/opencode/rustup/toolchains/*/bin/rustc")) + sorted(_glob.glob("/root/.rustup/toolchains/*/bin/rustc"))
        rustc = cands[-1] if cands else "rustc"
    report = {"ok": False, "rustc": rustc, "rust": {}, "python": {}, "shell": {}, "errors": []}

    # --- Rust sample from B content files ---
    rust_dir = os.path.join(docs, "software", "rust")
    files = []
    for dp, dns, fns in os.walk(rust_dir):
        dns.sort()
        for f in sorted(fns):
            if f.endswith((".md", ".mdx")):
                files.append(os.path.join(dp, f))
    files.sort()
    # 优先顺序：c01/c02/c03/c04/c08/c10/c12/c13/c14/c16/c20；覆盖各章
    def prio(p):
        b = os.path.basename(p)
        for pref, n in (("c01-", 0), ("c02-", 1), ("c03-", 2), ("c04-", 3), ("c08-", 4), ("c10-", 5), ("c12-", 6), ("c13-", 7), ("c14-", 8), ("c16-", 9), ("c20-", 10)):
            if b.startswith(pref):
                return n
        return 99
    files.sort(key=lambda p: (prio(p), p))
    selected = []
    seen = set()
    for rel, lang, code in iter_blocks(files):
        if len(selected) >= 36:
            break
        if lang != "rust":
            continue
        if not re.search(r"(?m)^\s*fn\s+main\s*\(", code):
            continue
        if EXTERNAL_PAT.search(code):
            continue
        if code.count("fn main") > 1:
            continue
        if re.search(r"std::process::Command|TcpListener|TcpStream|File::create|reqwest", code):
            continue
        key = code.strip()[:200]
        if key in seen:
            continue
        seen.add(key)
        selected.append((rel, code))
    passed = 0
    failed = []
    with tempfile.TemporaryDirectory(prefix="r01_rustcheck_") as td:
        for i, (rel, code) in enumerate(selected):
            src = os.path.join(td, f"s{i}.rs")
            out = os.path.join(td, f"s{i}.bin")
            with open(src, "w", encoding="utf-8") as fh:
                fh.write(code)
            p = subprocess.run([rustc, "--edition", "2024", "-A", "warnings", src, "-o", out], capture_output=True, text=True)
            if p.returncode == 0:
                passed += 1
            else:
                failed.append({"file": os.path.relpath(rel, docs), "error": (p.stderr or "").splitlines()[:3]})
    report["rust"] = {"sampled": len(selected), "passed": passed, "failed": len(failed), "failures": failed[:5]}
    if len(selected) < 30 or passed != len(selected):
        report["errors"].append(f"Rust 抽检失败: sampled={len(selected)} passed={passed} failed={len(failed)}")

    # --- Python / Shell sample from A + D ---
    other_files = []
    for col in ("hardware", "software", "course", "chips", "reference", "quickstart"):
        base = os.path.join(docs, col)
        for dp, dns, fns in os.walk(base):
            dns[:] = [d for d in dns if not d.startswith((".", "_"))]
            for f in sorted(fns):
                if f.endswith((".md", ".mdx")) and not f.startswith((".", "_")):
                    other_files.append(os.path.join(dp, f))
    base = os.path.join(docs, "ai-coding")
    for dp, dns, fns in os.walk(base):
        dns[:] = [d for d in dns if not d.startswith((".", "_"))]
        for f in sorted(fns):
            if f.endswith((".md", ".mdx")) and not f.startswith((".", "_")):
                other_files.append(os.path.join(dp, f))
    other_files.sort()
    py_samples, sh_samples = [], []
    for rel, lang, code in iter_blocks(other_files):
        if len(py_samples) < 12 and lang in ("python", "py") and "def " in code and not re.search(r"(?m)^\s*(import|from)\s+(serial|pyserial|requests|self)", code):
            py_samples.append((rel, code))
        elif len(sh_samples) < 12 and lang in ("bash", "sh", "shell", "console"):
            # 只抽简单独立命令行，去掉提示符与注释
            lines = [l for l in code.splitlines() if l.strip() and not l.strip().startswith("#")]
            if lines and all(not re.search(r"[<>|`$(){}]", l) or l.strip().startswith("#") for l in lines):
                sh_samples.append((rel, code))
        if len(py_samples) >= 12 and len(sh_samples) >= 12:
            break
    py_ok, py_fail = 0, []
    for rel, code in py_samples:
        try:
            ast.parse(code)
            py_ok += 1
        except SyntaxError as e:
            py_fail.append({"file": os.path.relpath(rel, docs), "error": str(e)})
    sh_ok, sh_fail = 0, []
    with tempfile.TemporaryDirectory(prefix="r01_shcheck_") as td:
        for i, (rel, code) in enumerate(sh_samples):
            p = os.path.join(td, f"s{i}.sh")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(code)
            r = subprocess.run(["bash", "-n", p], capture_output=True, text=True)
            if r.returncode == 0:
                sh_ok += 1
            else:
                sh_fail.append({"file": os.path.relpath(rel, docs), "error": (r.stderr or "").splitlines()[:3]})
    report["python"] = {"sampled": len(py_samples), "passed": py_ok, "failed": len(py_fail), "failures": py_fail[:5]}
    report["shell"] = {"sampled": len(sh_samples), "passed": sh_ok, "failed": len(sh_fail), "failures": sh_fail[:5]}
    checked = len(py_samples) + len(sh_samples)
    if checked < 20:
        report["errors"].append(f"Python/Shell 抽检数量不足 20: {checked}")
    if py_fail or sh_fail:
        report["errors"].append("Python/Shell 语法抽检存在失败项")

    report["ok"] = not report["errors"]
    if args.json_out:
        json.dump(report, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
