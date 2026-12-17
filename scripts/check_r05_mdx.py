#!/usr/bin/env python3
"""E35–E36 pre_mdx 全量覆盖本轮新增/改写 MDX + 静态危险语法扫描（代码围栏外）。

收集规则（动态，不硬编码文件数量）：
  - docs 下全部包含 R05 标记（R05 文本）的 .mdx（含 A 原位深化/反链改写的既有 .mdx、B 索引、E 首页 R05 导航块）
  - 路径含 r05- 的 .mdx（B 新建 R05 专题索引等）
  - 既有 4 个 AI 核心页 ai-coding/{index,prompting,workflow,pitfalls}.mdx（R01 构建阻断教训，固定纳入）
  - 六栏目首页与 software/rust-embedded/index.mdx（导航入口改动页）
逐个运行 `node pre_mdx.mjs` 并要求 100% 通过；静态扫描 `<https://…>` 自动链接、裸 `<`/`{`（排除代码围栏/行内代码/数学公式/注释后仍命中的仅记告警，除非编译失败）。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

FENCE_RE = re.compile(r"(?ms)^```.*?^```")
INLINE_RE = re.compile(r"`[^`\n]*`")
MATH_BLOCK_RE = re.compile(r"\$\$.*?\$\$", re.S)
MATH_INLINE_RE = re.compile(r"(?<!\\)\$[^$\n]+\$")
MDX_COMMENT_RE = re.compile(r"\{/\*.*?\*/\}", re.S)


def collect_mdx(docs):
    out = []
    forced = {
        "ai-coding/index.mdx", "ai-coding/prompting.mdx", "ai-coding/workflow.mdx", "ai-coding/pitfalls.mdx",
        "software/rust-embedded/index.mdx",
    } | {f"{c}/index.mdx" for c in ("hardware", "software", "course", "chips", "reference", "quickstart")}
    for dp, dns, fns in os.walk(docs):
        dns[:] = [d for d in dns if not d.startswith(".")]
        for f in sorted(fns):
            if not f.endswith(".mdx"):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, docs).replace(os.sep, "/")
            text = open(p, encoding="utf-8", errors="replace").read()
            if rel in forced or "R05" in text or "/r05-" in rel:
                out.append(rel)
    return sorted(set(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--app", default="/opt/study-wiki/app")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    docs = os.path.abspath(args.docs)
    app = os.path.abspath(args.app)
    files = collect_mdx(docs)
    errors, warnings = [], []
    # 静态扫描
    auto_links, bare_lt, brace_candidates = [], [], []
    for rel in files:
        text = open(os.path.join(docs, rel), encoding="utf-8", errors="replace").read()
        body = FENCE_RE.sub("", text)
        body = INLINE_RE.sub("", body)
        if re.search(r"<https?://", body):
            auto_links.append(rel)
        b2 = MDX_COMMENT_RE.sub("", body)
        if re.search(r"<[A-Za-z/!]", b2):
            m = re.search(r"<[A-Za-z/!].{0,40}", b2)
            bare_lt.append({"file": rel, "sample": m.group(0) if m else ""})
        b3 = MATH_BLOCK_RE.sub("", b2)
        b3 = MATH_INLINE_RE.sub("", b3)
        if re.search(r"\{", b3):
            m = re.search(r".{0,20}\{.{0,40}", b3)
            brace_candidates.append({"file": rel, "sample": m.group(0) if m else ""})
    if auto_links:
        errors.append(f"MDX 静态扫描发现 <https://…> 自动链接 {len(auto_links)} 个: {auto_links[:10]}")
    if bare_lt:
        errors.append(f"MDX 静态扫描发现裸 < 语法 {len(bare_lt)} 处: {bare_lt[:5]}")
    if brace_candidates:
        warnings.append(f"MDX 文本存在 {len(brace_candidates)} 处 {{{{ 候选（多数为旧页公式/代码残留，以 pre_mdx 编译为准）: {brace_candidates[:5]}")

    # 逐个 pre_mdx
    pre_mdx = os.path.join(app, "pre_mdx.mjs")
    ok_count = 0
    fail = []
    if not os.path.isfile(pre_mdx):
        errors.append(f"缺少 {pre_mdx}")
    else:
        abs_files = [os.path.join(docs, rel) for rel in files]
        # 分批避免命令行过长
        batch = 120
        for i in range(0, len(abs_files), batch):
            chunk = abs_files[i:i + batch]
            p = subprocess.run(["node", pre_mdx] + chunk, cwd=app, capture_output=True, text=True)
            out = (p.stdout or "") + (p.stderr or "")
            m = re.search(r"MDX (\d+)/(\d+)", out)
            if m:
                ok_count += int(m.group(1))
            for line in out.splitlines():
                if line.startswith("FAIL "):
                    fail.append(line)
            if p.returncode != 0 and not m:
                errors.append(f"pre_mdx 批次 {i//batch+1} 运行失败: {out[:400]}")
        if ok_count != len(files):
            errors.append(f"pre_mdx 未覆盖 100%: passed={ok_count}/{len(files)} fails={len(fail)}")
        if fail:
            errors.append(f"pre_mdx 编译失败 {len(fail)} 个: {fail[:10]}")

    result = {
        "ok": not errors,
        "checked_by": "tools/check_r05_mdx.py",
        "mdx_total": len(files),
        "pre_mdx_passed": ok_count,
        "pre_mdx_failed": len(fail),
        "pre_mdx_failures": fail[:50],
        "static_scan": {
            "autolink_angle": len(auto_links), "autolink_files": auto_links[:20],
            "bare_less_than": len(bare_lt), "bare_less_samples": bare_lt[:10],
            "brace_candidates": len(brace_candidates), "brace_samples": brace_candidates[:10],
        },
        "files": files,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps({k: v for k, v in result.items() if k != "files"}, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
