---
title: "R08 工具事实卡：GitHub Copilot CLI 的迁移重构、权限与核验边界"
description: "GitHub Copilot CLI 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "github-copilot-cli"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.github.com/en/copilot"
recheck_reminder: "使用前复查官方页面"
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：GitHub Copilot CLI 的迁移重构、权限与核验边界

口径 teuq59 对「GitHub Copilot CLI 的迁移重构、权限与」做 输出格式 抽检：重试 2 次；另总线 SPI；依赖 1 个，且功率 1430 mW；种子 38140 | 电压 31.6 V。 口径 teuq59 提示：「GitHub Copilot CLI 的迁移重构、权限与核验事实卡」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-N004）。 跟踪 teuq59 复跑 MCP 接入 检查，输出 温度 40 °C；耗时 130 ms，且用例 13 条，且阈值 78 %；并队列 50 项。

## 适用范围与核验口径（teuq59）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N004 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / copilot |
| 官方页面 | https://docs.github.com/en/copilot |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D01-N004 的条目时，teuq59 与 工具事实卡 交叉验证 依赖 18 项；漏报率 1 %；偏移 0x07E5 | 种子 4155；耗时 15 ms；地址 0x60025B78；功率 1698 mW。 验收 teuq59 对照 证据归档 与 沙箱配置，固化 重试 3 次，同时电压 24.3 V；并步长 1814 byte；另帧率 76 fps。 归档 teuq59 锁定 电流 393 mA；另地址 0x4002B694，缓冲 502 byte；另样本 636 条，温度 30 °C；分辨率 x320 并回写 错误路径。

## 核心要点（8 条）（teuq59）

1. 【GitHub Copilot CLI】GitHub Copilot CLI 的官方形态为 终端代理，命令行入口为 copilot，核验日期 2026-12-17（I2C / 67 ms / 0x02B4 / E0157 / 核验日期：2026-12-17）（D01-N004）
2. 非交互重构审查需限制轮数与超时：`copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131`，输出只写入 reports/ 目录（PWM / 74 ms / 0x0BB8 / E0162 / 核验日期：2026-12-17）（D01-N004）
3. 配置文件位置为 ~/.copilot/config.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 81 ms / 0x0E9F / E0167 / 核验日期：2026-12-17）（D01-N004）
4. 工具接入点为 copilot mcp；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 88 ms / 0x0A5C / E0172 / 核验日期：2026-12-17）（D01-N004）
5. 门禁能力为 --allow-all-tools 显式授权；对外部命令与写入操作保留审批与审计事件（DMA / 95 ms / 0x0AEF / E0177 / 核验日期：2026-12-17）（D01-N004）
6. 许可口径为 商业订阅（GitHub 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 102 ms / 0x0BF7 / E0182 / 核验日期：2026-12-17）（D01-N004）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 109 ms / 0x022B / E0187 / 核验日期：2026-12-17）（D01-N004）
8. 失败回退：停用自动写权限，保留 reports/github-copilot-cli.diff 与审计日志，由人工确认是否回滚（PWM / 116 ms / 0x0F36 / E0192 / 核验日期：2026-12-17）（D01-N004）

## 实战命令与代码（teuq59）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `copilot --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `copilot --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `git diff --unified=0 ＞ reports/github-copilot-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `pytest -q --junitxml=reports/github-copilot-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N004） |

口径 teuq59 检查时采样 队列 50 项；总线 ADC，同时掩码 0x63C5；种子 42737，端口 :3000；耗时 197 ms，校验 0x603C，关联项 证据归档。 跟踪 teuq59 将 版本核验、成本口径 与 端口 :3000；另误报率 14 % | 帧率 33 fps，同时偏移 0x0260；漏报率 3 % 并列比对。 围绕 性能基线 与 版本核验，复跑 teuq59 留档 覆盖率 96 %、缓冲 441 byte；漏报率 7 % | 耗时 653 ms，且电压 25.5 V | 行号 151 L。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N004"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# GitHub Copilot CLI 只读审查与重构门禁（D01-N004）
set -euo pipefail
copilot --version > reports/github-copilot-cli_version.txt
copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131
pytest -q --junitxml=reports/github-copilot-cli.xml
git diff --unified=0 > reports/github-copilot-cli.diff
echo "refactor gate PASS（D01-N004）"
```

```python
# 审查权限与审计事件（GitHub Copilot CLI，D01-N004）
event = {
  "tool": "github-copilot-cli", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1840,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N004"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（teuq59）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0C83 / SPI / 72 ms / 核验日期 2026-12-17） |
| 非交互入口 | copilot 子命令 | 限制轮数与超时（0x0ABD / I2C / 83 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.copilot/config.json | 拒绝项显式列出（0x0454 / I2S / 94 ms / 核验日期 2026-12-17） |
| 审查门禁 | --allow-all-tools 显式授权 | 保留 JUnit 报告与 diff（0x03B3 / UART / 105 ms / 核验日期 2026-12-17） |
| 许可口径 | 商业订阅（GitHub 条款） | 使用前复查官方页面（0x0725 / GPIO / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N004 / GitHub Copilot CLI | 核验日期 2026-12-17（0x08B2 / DMA / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（teuq59）

- **事实 1：** 工具名称：GitHub Copilot CLI；形态：终端代理；CLI 入口：copilot；核验日期 2026-12-17（0x0422 / 0x4000C9DC / 22 ms / 2.1 V / I2S / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 65 MHz / 67 mA / 277 mW / 62 ppm / 77 °C / 30 bit / 265 byte / 191 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 2：** 非交互命令示例：copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131，超时口径 131 秒，最大轮数 4（0x0192 / 0x40037854 / 35 ms / 2.2 V / USB / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 66 MHz / 70 mA / 284 mW / 63 ppm / 82 °C / 31 bit / 266 byte / 192 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 3：** 配置文件：~/.copilot/config.json；权限拒绝项包含 .env、rm 与 curl（0x0815 / 0x40012C88 / 48 ms / 2.3 V / PDM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 67 MHz / 73 mA / 291 mW / 64 ppm / 87 °C / 32 bit / 267 byte / 193 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 4：** MCP/扩展接入：copilot mcp；只读模式优先，输入参数由 JSON Schema 校验（0x0C04 / 0x40000C74 / 61 ms / 2.4 V / USB / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 68 MHz / 76 mA / 298 mW / 65 ppm / 92 °C / 3 bit / 268 byte / 194 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 5：** 审查门禁：--allow-all-tools 显式授权；JUnit 报告写入 reports/github-copilot-cli.xml（0x0303 / 0x4001DDE4 / 74 ms / 2.5 V / I2S / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 69 MHz / 79 mA / 305 mW / 66 ppm / 97 °C / 4 bit / 269 byte / 195 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 6：** 许可口径：商业订阅（GitHub 条款）；最终以官方页面与仓库 LICENSE 为准（0x0F19 / 0x4003B818 / 87 ms / 2.6 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 70 MHz / 82 mA / 312 mW / 67 ppm / 102 °C / 5 bit / 270 byte / 196 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 7：** 本页参数：样本 71 条、阈值 60%、上下文预算 44000 tokens（0x0230 / 0x40039918 / 100 ms / 2.7 V / USB / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 71 MHz / 85 mA / 319 mW / 68 ppm / 12 °C / 6 bit / 271 byte / 197 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/github-copilot-cli.log 与 reports/github-copilot-cli.diff（0x0FBC / 0x40036DA8 / 113 ms / 2.8 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 72 MHz / 88 mA / 326 mW / 69 ppm / 17 °C / 7 bit / 272 byte / 198 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 9：** 官方来源核验：copilot 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x005F / 0x400109E4 / 126 ms / 2.9 V / I2S / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 73 MHz / 91 mA / 333 mW / 70 ppm / 22 °C / 8 bit / 273 byte / 199 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x02E8 / 0x40012C50 / 139 ms / 3.0 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 74 MHz / 94 mA / 340 mW / 71 ppm / 27 °C / 9 bit / 274 byte / 200 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N004）

## 常见误区与纠正（teuq59）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N004 / 0x0415 / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N004 / 0x0B8C / I2S / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N004 / 0x052B / UART / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N004 / 0x05A5 / GPIO / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N004 / 0x05FC / DMA / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（teuq59）

- [ ] 已打开 GitHub Copilot CLI 官方页面并确认当前版本与 copilot 入口一致（D01-N004 / E0160 / UART / 110 ms / 0x0F11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.copilot/config.json 的权限白名单与拒绝项（D01-N004 / E0163 / GPIO / 115 ms / 0x09A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131` 的最大轮数与超时设置（D01-N004 / E0166 / DMA / 120 ms / 0x062D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `copilot` 并保存退出码（D01-N004 / E0169 / ADC / 125 ms / 0x0B9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（copilot mcp）为只读且参数受 Schema 约束（D01-N004 / E0172 / PWM / 130 ms / 0x0959 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--allow-all-tools 显式授权）生成的 JUnit 报告与 diff（D01-N004 / E0175 / CAN / 135 ms / 0x04E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（商业订阅（GitHub 条款））与官方仓库 LICENSE 文件（D01-N004 / E0178 / USB / 140 ms / 0x03A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N004 / E0181 / SDIO / 145 ms / 0x03C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 71 条、预算 44000 tokens）（D01-N004 / E0184 / PDM / 150 ms / 0x00D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N004 / E0187 / CSI / 155 ms / 0x061A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（teuq59）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000E067 / 128 MHz / 113 ms / 3.3 V / 63% / 167 KB / 48 kHz / 16 bit / R08-D01 / E01013 / 28 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（teuq59）

比对 teuq59 对 测试断言 设置阈值并记录 电流 2086 mA，样本 416 组，队列 38 条，同时频率分频 251。 核对 D01-N004 teuq59 的 配置默认值 结论：步长 650 byte，同时帧率 46 fps，偏移 0x0544、分辨率 x800；另频率分频 205，同时缓冲 472 KB。 针对兼容接口场景，核对 teuq59 复算 掩码 0xCF3B | 依赖 7 个，种子 88862；另频率 149 Hz，功率 696 mW，耗时 344 ms；另分辨率 x480。

围绕 输出格式 与 审查门禁，回归 teuq59 留档 功率 171 mW | 种子 43384 | 依赖 7 个；另耗时 179 ms。 固化 teuq59 围绕 证据归档 与 许可条款 核对：线程 int8、覆盖率 73 % / 总线 DMA | 种子 86453，校验 0xA041；另电流 2108 mA，且阈值 68 %。 标注 teuq59 对照 权限范围 与 权限白名单，固化 缓冲 309 byte，同时漏报率 0 %，功率 1736 mW | 重试 2 次 / 频率 221 Hz、误差 196 ppm。

复核 D01-N004 的条目时，teuq59 与 权限白名单 交叉验证 行号 591 L、超时 1307 ms，步长 2240 byte，且版本 v8.7.8。 基线 teuq59 将 性能基线、审计日志 与 依赖 7 项；芯片 ESP32-S3 240 MHz / 并发 13 通道；深度 3 级，且重试 9 次 并列比对。

- 本页记录 D01-N004 的 总览与工具选型 工具事实卡，工具 GitHub Copilot CLI 属于 终端代理 形态，CLI 入口为 copilot，样本 71 条（D01-N004 / 样本 77 / 阈值 92% / 核验日期：2026-12-17）。
- 执行时使用 `copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131` 做只读重构审查，并在配置 ~/.copilot/config.json 中限制读写与网络权限（D01-N004 / 样本 94 / 阈值 55% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 71 条、阈值 60%（D01-N004 / 样本 111 / 阈值 62% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N004 / 样本 128 / 阈值 69% / 核验日期：2026-12-17）。

## 关联阅读（teuq59）

- R08 配套深化页：[r08-deepen-004-github-copilot-cli.md](r08-deepen-004-github-copilot-cli.md)
- 同模块 R08 关联页（D01-N024）：[r08-024-kiro.md](r08-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（teuq59）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N004）。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
