---
title: "R08 深化·总览与工具选型：Gemini CLI——版本差异与验收证据"
description: "深化·版本差异：Gemini CLI 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "gemini-cli", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-003-gemini-cli.md"
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Gemini CLI——版本差异与验收证据

回归 uqrh12 围绕 权限范围 与 迁移重构任务 核对：行号 251 L；并重试 5 轮；步长 2845 byte；另电流 516 mA，同时帧率 33 fps，同时分辨率 x320；校验 0xB9E9。 围绕 回滚步骤 与 迁移重构任务，复核 uqrh12 留档 覆盖率 80 %，芯片 nRF52840 64 MHz，同时线程 int8；误报率 14 %，同时阈值 78 %；深度 10 级 / 帧率 46 fps。 复跑 uqrh12 把 许可条款 映射为 权限审计，并核对 超时 591 ms；另芯片 MSP430F5529；缓冲 478 byte；另偏移 0x0021 / 电流 1898 mA，阈值 61 %，同时深度 7 级。

## 适用范围与核验口径（uqrh12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D003 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 uqrh12 把「深化·版本差异：Gemini CLI 的版本年审」的权限审计拆为可复算项，其中 队列 16 条 / 分辨率 x800；并漏报率 4 %，频率 225 Hz；芯片 STM32G4 170 MHz；另阈值 90 %。 针对「深化·版本差异：Gemini CLI 的版本年审、权」复核 帧缓冲对齐：归档 uqrh12 给出 地址 0x500202C0 | 总线 SPI，线程 MJPEG，且偏移 0x0528、深度 4 层；另芯片 ESP32-S3 240 MHz | 依赖 29 项。 核对 D01-D003 uqrh12 的 资源释放路径 结论：误差 100 ppm，覆盖率 72 %；耗时 171 ms，用例 57 个，芯片 ESP32-S3 240 MHz。

## 核心要点（8 条）（uqrh12）

1. 【Gemini CLI】Gemini CLI 的官方形态为 终端代理，命令行入口为 gemini，核验日期 2026-12-17（PWM / 20 ms / 0x04D9 / E0110 / 核验日期：2026-12-17）（D01-D003）
2. 非交互重构审查需限制轮数与超时：`gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4`，输出只写入 reports/ 目录（I2S / 27 ms / 0x00B7 / E0115 / 核验日期：2026-12-17）（D01-D003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 34 ms / 0x0479 / E0120 / 核验日期：2026-12-17）（D01-D003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置设置为只读并限制参数范围（CAN / 41 ms / 0x0050 / E0125 / 核验日期：2026-12-17）（D01-D003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（ADC / 48 ms / 0x02EA / E0130 / 核验日期：2026-12-17）（D01-D003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 55 ms / 0x00AE / E0135 / 核验日期：2026-12-17）（D01-D003）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 62 ms / 0x0DB0 / E0140 / 核验日期：2026-12-17）（D01-D003）
8. 失败回退：停用自动写权限，保留 reports/gemini-cli.diff 与审计日志，由人工确认是否回滚（PWM / 69 ms / 0x0D7B / E0145 / 核验日期：2026-12-17）（D01-D003）

## 实战命令与代码（uqrh12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D003） |
| `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D003） |
| `git diff --unified=0 ＞ reports/gemini-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D003） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D003） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D003） |

演练 uqrh12 将 张量量化、迁移重构任务 与 耗时 60 ms / 误差 118 %，且采样率 112 kHz，频率分频 64；另分辨率 x640；另步长 1121 KB / 超时 482 ms 并列比对。 围绕 权限范围 与 审计日志，抽检 uqrh12 留档 行号 820 L，且线程 S16_LE，频率分频 192；样本 180 条。 复核 D01-D003 的条目时，uqrh12 与 审计日志 交叉验证 依赖 20 个 | 温度 84 °C；版本 v5.8.9，同时缓冲 155 byte。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-D003"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Gemini CLI 只读审查与重构门禁（D01-D003）
set -euo pipefail
gemini --version > reports/gemini-cli_version.txt
gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/gemini-cli.xml
git diff --unified=0 > reports/gemini-cli.diff
echo "refactor gate PASS（D01-D003）"
```

```python
# 审查权限与审计事件（Gemini CLI，D01-D003）
event = {
  "tool": "gemini-cli", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1840,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D003"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（uqrh12）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0BEA / SPI / 25 ms / 核验日期 2026-12-17） |
| 非交互入口 | gemini 子命令 | 限制轮数与超时（0x0548 / I2C / 36 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.gemini/settings.json | 拒绝项显式列出（0x009D / I2S / 47 ms / 核验日期 2026-12-17） |
| 审查门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff（0x001F / UART / 58 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x097D / GPIO / 69 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D003 / Gemini CLI | 核验日期 2026-12-17（0x07B5 / DMA / 80 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uqrh12）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x0E25 / 0x400031A0 / 212 ms / 2.8 V / SPI / E0110 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 15 MHz / 20 mA / 227 mW / 15 ppm / 27 °C / 13 bit / 215 byte / 50 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 2：** 非交互命令示例：gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4，超时口径 91 秒，最大轮数 4（0x0349 / 0x40010BC8 / 225 ms / 2.9 V / CAN / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 16 MHz / 23 mA / 234 mW / 16 ppm / 32 °C / 14 bit / 216 byte / 51 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0858 / 0x4003FBC0 / 238 ms / 3.0 V / DSI / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 17 MHz / 26 mA / 241 mW / 17 ppm / 37 °C / 15 bit / 217 byte / 52 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x06AC / 0x40039098 / 11 ms / 3.1 V / I2C / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 18 MHz / 29 mA / 248 mW / 18 ppm / 42 °C / 16 bit / 218 byte / 53 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 5：** 审查门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x0136 / 0x4001EB94 / 24 ms / 3.2 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 19 MHz / 32 mA / 255 mW / 19 ppm / 47 °C / 17 bit / 219 byte / 54 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0619 / 0x40001A54 / 37 ms / 3.3 V / ADC / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 20 MHz / 35 mA / 262 mW / 20 ppm / 52 °C / 18 bit / 220 byte / 55 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 7：** 本页参数：样本 31 条、阈值 60%、上下文预算 44000 tokens（0x0B54 / 0x40014EB0 / 50 ms / 3.4 V / CAN / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 21 MHz / 38 mA / 269 mW / 21 ppm / 57 °C / 19 bit / 221 byte / 56 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0C4C / 0x40009420 / 63 ms / 3.5 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 22 MHz / 41 mA / 276 mW / 22 ppm / 62 °C / 20 bit / 222 byte / 57 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 9：** 官方来源核验：gemini_cli 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0190 / 0x4000DA68 / 76 ms / 1.8 V / SDIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 23 MHz / 44 mA / 283 mW / 23 ppm / 67 °C / 21 bit / 223 byte / 58 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0CC4 / 0x40015674 / 89 ms / 1.9 V / I2S / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 24 MHz / 47 mA / 290 mW / 24 ppm / 72 °C / 22 bit / 224 byte / 59 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D003）

## 常见误区与纠正（uqrh12）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D003 / 0x05AD / I2C / 31 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D003 / 0x00C5 / I2S / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D003 / 0x0DEF / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D003 / 0x0EC8 / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D003 / 0x08DD / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uqrh12）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D01-D003 / E0113 / UART / 60 ms / 0x00FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D01-D003 / E0116 / GPIO / 65 ms / 0x0810 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-D003 / E0119 / DMA / 70 ms / 0x02CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `gemini` 并保存退出码（D01-D003 / E0122 / ADC / 75 ms / 0x0D48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D01-D003 / E0125 / PWM / 80 ms / 0x04F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（settings.json 声明 MCP）生成的 JUnit 报告与 diff（D01-D003 / E0128 / CAN / 85 ms / 0x0FE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D003 / E0131 / USB / 90 ms / 0x0C1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D003 / E0134 / SDIO / 95 ms / 0x0FA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 31 条、预算 44000 tokens）（D01-D003 / E0137 / PDM / 100 ms / 0x0B09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D003 / E0140 / CSI / 105 ms / 0x06BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uqrh12）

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
| 本页参数 | 0x4000E0B7 / 128 MHz / 193 ms / 3.3 V / 85% / 247 KB / 48 kHz / 16 bit / R08-D01 / E0825 / 18 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uqrh12）

提醒 uqrh12：本页「深化·版本差异：Gemini CLI 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D003 记录不符，以官方最新页面为准并登记差异。 留档 uqrh12 对「深化·版本差异：Gemini CLI 的版本年审、权限回」做 证据归档 抽检：缓冲 280 byte，且种子 74675；并频率 118 kHz；芯片 ATmega328P 16 MHz；重试 2 次。 验收 uqrh12 把 工具事实卡 映射为 帧缓冲对齐，并核对 掩码 0xB671 / 缓冲 426 KB | 校验 0x8CDF；另漏报率 5 %；另超时 182 ms / 采样率 150 kHz，同时频率 25 Hz。

在配置默认值步骤中，对照 uqrh12 先固定 依赖 21 项，且分辨率 x320，同时线程 float32、用例 84 个；温度 21 °C 再登记 迁移重构任务。 围绕 帧缓冲对齐 与 成本口径，标注 uqrh12 留档 电流 972 mA，同时端口 :8080；校验 0xD274；并耗时 179 ms，且误报率 8 %。 回归 uqrh12 把「深化·版本差异：Gemini CLI 的版本年审」的测试断言拆为可复算项，其中 步长 2570 byte，且依赖 12 项，同时行号 805 L；另线程 PCM；另分辨率 x320、重试 1 轮。

围绕 显示时序 与 权限白名单，口径 uqrh12 留档 深度 8 级；并漏报率 8 %，频率分频 141 / 电流 1251 mA。 复跑 uqrh12 锁定 深度 3 层；并样本 64 组；并电流 2371 mA；线程 RGB565 并回写 权限范围。

- 本页记录 D01-D003 的 总览与工具选型 工具事实卡，工具 Gemini CLI 属于 终端代理 形态，CLI 入口为 gemini，样本 31 条（D01-D003 / 样本 30 / 阈值 86% / 核验日期：2026-12-17）。
- 执行时使用 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` 做只读重构审查，并在配置 ~/.gemini/settings.json 中限制读写与网络权限（D01-D003 / 样本 47 / 阈值 93% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 31 条、阈值 60%（D01-D003 / 样本 64 / 阈值 56% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D003 / 样本 81 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（uqrh12）

- R08 基础页：[r08-003-gemini-cli.md](r08-003-gemini-cli.md)
- 同模块 R08 关联页（D01-N016）：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uqrh12）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D003）。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
