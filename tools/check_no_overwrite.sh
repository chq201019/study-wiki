#!/usr/bin/env bash
# study-wiki 同名覆盖防护入口（R07 新增，R08 五倍扩容增强，R09/R10/R11/R12/R13/R14/R15/R16 沿用，R17/R18/R19 五倍基线增强，R20 终检与发布准备沿用）。
# 用法：
#   bash tools/check_no_overwrite.sh                        # 构建期全量扫描（目标轮次自动推算）
#   bash tools/check_no_overwrite.sh --round R20 --expect-chapters 405  # 405 章目标路径扫描
#   bash tools/check_no_overwrite.sh check <path> [...]     # 写入前守卫（A/B 分支写文件前）
#   bash tools/check_no_overwrite.sh --targets-file <清单> --dry-run    # 批量写入前 dry-run 报告
#   bash tools/check_no_overwrite.sh --verify-sync --round R20          # chapter/title 与 H1 同步校验
#   bash tools/check_no_overwrite.sh --preflight --round R20            # R20 对 R01–R19 跨轮同名 + 章节数不减少预检
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
exec python3 tools/check_no_overwrite.py "$@"
