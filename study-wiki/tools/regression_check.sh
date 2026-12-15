#!/usr/bin/env bash
# R06 回归规则库校验入口（每轮必跑，含 frontmatter 规范、stage-round 映射与 R05 已修 9 项防复现，0 错误 0 警告才算通过）。
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
python3 tools/regression_check.py
