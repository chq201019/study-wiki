#!/usr/bin/env bash
# study-wiki 本机部署演练入口（R08 新增）：build/ 自包含校验 + 可选 HTTP 抽检。
# 用法：
#   bash tools/deploy_check.sh            # 静态自包含校验（不推送）
#   bash tools/deploy_check.sh --http     # 临时起 8080 抽检后停服
#   bash tools/deploy_check.sh --http --port 8080
# 约束：只在本机执行，不推送 Gitea、不跨主机；真正部署留待工作流 step 7。
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
exec python3 tools/deploy_check.py "$@"
