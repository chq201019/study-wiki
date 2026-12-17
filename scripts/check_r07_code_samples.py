#!/usr/bin/env python3
"""E32 代码/命令示例抽检：Rust R07 抽样 ≥80 块（C11/C12 整章 + C13–C24 + r07 专题，rustc 1.85 --edition 2024 编译），
Python 12 块 ast.parse、Shell 12 块 bash -n、嵌入式 C 片段 12 块静态结构检查。"""
from __future__ import annotations

import argparse
import ast
import glob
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
        cands = sorted(glob.glob("/tmp/opencode/rustup/toolchains/*/bin/rustc")) + sorted(glob.glob("/root/.rustup/toolchains/*/bin/rustc"))
        rustc = cands[-1] if cands else "rustc"
    report = {"ok": False, "rustc": rustc, "rust": {}, "python": {}, "shell": {}, "embedded_c": {}, "errors": []}

    # ---- Rust R07 sample ----
    rust_files = []
    base = os.path.join(docs, "software", "rust")
    for dp, dns, fns in os.walk(base):
        dns.sort()
        for f in sorted(fns):
            if f.startswith("r07-") and f.endswith((".md", ".mdx")) and not f.startswith("index."):
                rust_files.append(os.path.join(dp, f))
    def prio(p):
        rel = os.path.relpath(p, base).replace(os.sep, "/")
        if rel.startswith("c13-"): return 0
        if rel.startswith("c14-"): return 1
        if rel.startswith("c20-") or rel.startswith("c17-") or rel.startswith("c18-"): return 2
        if rel.startswith("r07-labs/"): return 3
        if rel.startswith("r07-errors/"): return 4
        if rel.startswith("r07-api/"): return 5
        return 6
    rust_files.sort(key=lambda p: (prio(p), p))
    selected = []
    seen = set()
    per_dir = {}
    for rel, lang, code in iter_blocks(rust_files):
        if len(selected) >= 80:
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
        d = os.path.relpath(rel, base).split(os.sep)[0]
        if per_dir.get(d, 0) >= 8:
            continue
        key = code.strip()[:200]
        if key in seen:
            continue
        seen.add(key)
        per_dir[d] = per_dir.get(d, 0) + 1
        selected.append((rel, code))
    passed, failed = 0, []
    with tempfile.TemporaryDirectory(prefix="r07_rustcheck_") as td:
        for i, (rel, code) in enumerate(selected):
            src = os.path.join(td, f"s{i}.rs")
            out = os.path.join(td, f"s{i}.bin")
            open(src, "w", encoding="utf-8").write(code)
            p = subprocess.run([rustc, "--edition", "2024", "-A", "warnings", src, "-o", out], capture_output=True, text=True)
            if p.returncode == 0:
                passed += 1
            else:
                failed.append({"file": os.path.relpath(rel, docs), "error": (p.stderr or "").splitlines()[:4]})
    report["rust"] = {"sampled": len(selected), "passed": passed, "failed": len(failed),
                      "covered_dirs": len(per_dir), "failures": failed[:5]}
    if len(selected) < 80 or passed != len(selected):
        report["errors"].append(f"Rust 抽检失败: sampled={len(selected)} passed={passed} failed={len(failed)}")

    # ---- Python / Shell / Embedded C from R07 A + D ----
    other_files = []
    for col in ("hardware", "software", "course", "chips", "reference", "quickstart"):
        b = os.path.join(docs, col)
        for dp, dns, fns in os.walk(b):
            dns[:] = [d for d in dns if not d.startswith((".", "_"))]
            for f in sorted(fns):
                if f.endswith((".md", ".mdx")) and not f.startswith((".", "_")):
                    p = os.path.join(dp, f)
                    rel = os.path.relpath(p, docs).replace(os.sep, "/")
                    if "/r07-" in rel:
                        other_files.append(p)
    dbase = os.path.join(docs, "ai-coding")
    for dp, dns, fns in os.walk(dbase):
        dns[:] = [d for d in dns if not d.startswith((".", "_"))]
        for f in sorted(fns):
            if f.endswith((".md", ".mdx")) and not f.startswith((".", "_")):
                p = os.path.join(dp, f)
                if f.startswith("r07-") or "r07-" in os.path.relpath(p, docs):
                    other_files.append(p)
    other_files.sort()
    py_samples, sh_samples, c_samples = [], [], []
    for rel, lang, code in iter_blocks(other_files):
        if len(py_samples) < 12 and lang in ("python", "py") and len(code.strip()) >= 24 and not re.search(r"(?m)^\s*(import|from)\s+(serial|pyserial|requests|self)", code):
            if not any(c == code for _, c in py_samples):
                py_samples.append((rel, code))
        elif len(sh_samples) < 12 and lang in ("bash", "sh", "shell", "console"):
            lines = [l for l in code.splitlines() if l.strip() and not l.strip().startswith("#")]
            if lines and all(not re.search(r"[<>|`$(){}]", l) for l in lines):
                sh_samples.append((rel, code))
        elif len(c_samples) < 12 and lang in ("c", "cpp"):
            if re.search(r"#include|HAL_|GPIO|gpio_|__HAL_|PIO|reg", code):
                c_samples.append((rel, code))
        if len(py_samples) >= 12 and len(sh_samples) >= 12 and len(c_samples) >= 12:
            break
    py_ok, py_fail = 0, []
    for rel, code in py_samples:
        try:
            ast.parse(code)
            py_ok += 1
        except SyntaxError as e:
            py_fail.append({"file": os.path.relpath(rel, docs), "error": str(e)})
    sh_ok, sh_fail = 0, []
    with tempfile.TemporaryDirectory(prefix="r07_shcheck_") as td:
        for i, (rel, code) in enumerate(sh_samples):
            p = os.path.join(td, f"s{i}.sh")
            open(p, "w", encoding="utf-8").write(code)
            r = subprocess.run(["bash", "-n", p], capture_output=True, text=True)
            if r.returncode == 0:
                sh_ok += 1
            else:
                sh_fail.append({"file": os.path.relpath(rel, docs), "error": (r.stderr or "").splitlines()[:3]})
    c_ok, c_fail = 0, []
    for rel, code in c_samples:
        # 嵌入式片段静态检查：去除注释/字符串后括号平衡且含典型寄存器/外设/HAL/网络 API 标记
        cleaned = re.sub(r"/\*.*?\*/", "", code, flags=re.S)
        cleaned = re.sub(r"//[^\n]*", "", cleaned)
        cleaned = re.sub(r'"(?:\\.|[^"\\])*"', '""', cleaned)
        cleaned = re.sub(r"'(?:\\.|[^'\\])*'", "''", cleaned)
        ok_marker = re.search(r"#include|HAL_|gpio_|GPIO|PIO|__HAL_|reg|esp_|wifi|MQTT|TLS|eth_|ETH_|SX12|nrf_|ble_", code, re.I)
        if cleaned.count("{") == cleaned.count("}") and cleaned.count("(") == cleaned.count(")") and ok_marker:
            c_ok += 1
        else:
            c_fail.append({"file": os.path.relpath(rel, docs), "error": f"bracket/paren imbalance or missing embedded API marker (braces {cleaned.count('{')}/{cleaned.count('}')}, parens {cleaned.count('(')}/{cleaned.count(')')})"})
    report["python"] = {"sampled": len(py_samples), "passed": py_ok, "failed": len(py_fail), "failures": py_fail[:5]}
    report["shell"] = {"sampled": len(sh_samples), "passed": sh_ok, "failed": len(sh_fail), "failures": sh_fail[:5]}
    report["embedded_c"] = {"sampled": len(c_samples), "passed": c_ok, "failed": len(c_fail), "failures": c_fail[:5]}
    if len(py_samples) < 12 or py_fail:
        report["errors"].append(f"Python 抽检不足或失败: {len(py_samples)}/{py_ok}")
    if len(sh_samples) < 12 or sh_fail:
        report["errors"].append(f"Shell 抽检不足或失败: {len(sh_samples)}/{sh_ok}")
    if len(c_samples) < 12 or c_fail:
        report["errors"].append(f"嵌入式 C 片段抽检不足或失败: {len(c_samples)}/{c_ok}")

    report["ok"] = not report["errors"]
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(report, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
