#!/usr/bin/env bash
# 搜索与构建回归校验入口（R04 起由 scripts/build.sh 串联；可单独运行）。
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
python3 tools/search_check.py
