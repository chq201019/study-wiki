#!/usr/bin/env bash
# 本机链接与索引一致性 + 结构规则 + 构建产物回归校验入口（R06 增强：速查表索引页/cs-data 一致性）。
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
python3 tools/link_check.py
