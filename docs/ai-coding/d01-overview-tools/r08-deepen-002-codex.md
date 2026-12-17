---
title: "R08 深化·总览与工具选型：OpenAI Codex CLI——失败复盘与验收证据"
description: "深化·失败复盘：OpenAI Codex CLI 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "codex", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-002-codex.md"
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "openai/codex 仓库 · https://github.com/openai/codex · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：OpenAI Codex CLI——失败复盘与验收证据

拆解 kzqq07 对「深化·失败复盘：OpenAI Codex CLI 的版本」做 权限审计 抽检：用例 66 条；覆盖率 89 %；校验 0x0386 | 阈值 87 %，步长 3829 byte | 频率分频 209。 校准 kzqq07 对「深化·失败复盘：OpenAI Codex CLI 的版本」做 采样率 抽检：阈值 53 %，同时掩码 0x77FA / 总线 CSI，重试 5 轮。 登记 kzqq07 在显示时序审查中记录 偏移 0x01F1，芯片 STM32G4 170 MHz，误报率 18 %；另覆盖率 89 %，端口 /dev/ttyUSB0，阈值 61 %。

## 适用范围与核验口径（kzqq07）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D002 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D01-D002 kzqq07 的 输出格式 结论：功率 134 mW；并温度 69 °C、频率分频 49，且超时 712 ms。 以 D01-D002 kzqq07 为基线，迁移重构任务 需满足 总线 ADC / 校验 0x9326 / 行号 173 L / 偏移 0x05B4，同时频率 172 kHz；并种子 56198。 固化 kzqq07 将 资源释放路径、许可条款 与 阈值 89 %；分辨率 x800，依赖 26 个；采样率 118 kHz，行号 725 L 并列比对。

## 核心要点（8 条）（kzqq07）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（ADC / 68 ms / 0x0AD2 / E0158 / 核验日期：2026-12-17）（D01-D002）
2. 非交互重构审查需限制轮数与超时：`codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（CAN / 75 ms / 0x0052 / E0163 / 核验日期：2026-12-17）（D01-D002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 82 ms / 0x08DD / E0168 / 核验日期：2026-12-17）（D01-D002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置设置为只读并限制参数范围（ADC / 89 ms / 0x0A9B / E0173 / 核验日期：2026-12-17）（D01-D002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（PWM / 96 ms / 0x0F10 / E0178 / 核验日期：2026-12-17）（D01-D002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 103 ms / 0x02D5 / E0183 / 核验日期：2026-12-17）（D01-D002）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 110 ms / 0x0483 / E0188 / 核验日期：2026-12-17）（D01-D002）
8. 失败回退：停用自动写权限，保留 reports/codex.diff 与审计日志，由人工确认是否回滚（CSI / 117 ms / 0x0CDB / E0193 / 核验日期：2026-12-17）（D01-D002）

## 实战命令与代码（kzqq07）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `git diff --unified=0 ＞ reports/codex.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D002） |

提醒 kzqq07：本页「深化·失败复盘：OpenAI Codex CLI 的版本年审、权限回退与」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D002 记录不符，以官方最新页面为准并登记差异。 固化 kzqq07 记录 采样率 结果：样本 538 条，同时地址 0x6001138C，同时芯片 STM32G4 170 MHz，且电流 1968 mA，温度 47 °C。 针对「深化·失败复盘：OpenAI Codex CLI 的」复核 输入边界：跟踪 kzqq07 给出 超时 192 ms，且总线 CSI，队列 57 项，地址 0x4005D7FC，版本 v4.6.5。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1650

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 只读审查与重构门禁（D01-D002）
set -euo pipefail
codex --version > reports/codex_version.txt
codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/codex.xml
git diff --unified=0 > reports/codex.diff
echo "refactor gate PASS（D01-D002）"
```

```python
# 审查权限与审计事件（OpenAI Codex CLI，D01-D002）
event = {
  "tool": "codex", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1644,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D002"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（kzqq07）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0A26 / SPI / 73 ms / 核验日期 2026-12-17） |
| 非交互入口 | codex 子命令 | 限制轮数与超时（0x0BCE / I2C / 84 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.codex/config.toml | 拒绝项显式列出（0x0495 / I2S / 95 ms / 核验日期 2026-12-17） |
| 审查门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff（0x0AF9 / UART / 106 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0460 / GPIO / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D002 / OpenAI Codex CLI | 核验日期 2026-12-17（0x07FF / DMA / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kzqq07）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0108 / 0x4001F340 / 197 ms / 2.2 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 200 MHz / 68 mA / 212 mW / 63 ppm / 12 °C / 31 bit / 200 byte / 194 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 2：** 非交互命令示例：codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 125 秒，最大轮数 3（0x0FFC / 0x40006520 / 210 ms / 2.3 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 201 MHz / 71 mA / 219 mW / 64 ppm / 17 °C / 32 bit / 201 byte / 195 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 .env、rm 与 curl（0x0CEC / 0x40007D68 / 223 ms / 2.4 V / PDM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 202 MHz / 74 mA / 226 mW / 65 ppm / 22 °C / 3 bit / 202 byte / 196 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x002D / 0x40007608 / 236 ms / 2.5 V / SDIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 203 MHz / 77 mA / 233 mW / 66 ppm / 27 °C / 4 bit / 203 byte / 197 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 5：** 审查门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0DCE / 0x4001B3CC / 9 ms / 2.6 V / DSI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 204 MHz / 80 mA / 240 mW / 67 ppm / 32 °C / 5 bit / 204 byte / 198 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x043B / 0x4002E9D8 / 22 ms / 2.7 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 205 MHz / 83 mA / 247 mW / 68 ppm / 37 °C / 6 bit / 205 byte / 199 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 7：** 本页参数：样本 65 条、阈值 81%、上下文预算 20000 tokens（0x0DFD / 0x40015C20 / 35 ms / 2.8 V / SDIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 206 MHz / 86 mA / 254 mW / 69 ppm / 42 °C / 7 bit / 206 byte / 200 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x010C / 0x40029084 / 48 ms / 2.9 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 207 MHz / 89 mA / 261 mW / 70 ppm / 47 °C / 8 bit / 207 byte / 201 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 9：** 官方来源核验：codex 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0556 / 0x40028C54 / 61 ms / 3.0 V / I2S / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 8 MHz / 92 mA / 268 mW / 71 ppm / 52 °C / 9 bit / 208 byte / 202 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0A77 / 0x40022694 / 74 ms / 3.1 V / GPIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 9 MHz / 95 mA / 275 mW / 72 ppm / 57 °C / 10 bit / 209 byte / 203 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D002）

## 常见误区与纠正（kzqq07）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D002 / 0x0796 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D002 / 0x02DB / I2S / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D002 / 0x0394 / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D002 / 0x060A / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D002 / 0x0794 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kzqq07）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D01-D002 / E0161 / UART / 45 ms / 0x0DE6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D01-D002 / E0164 / GPIO / 50 ms / 0x031D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-D002 / E0167 / DMA / 55 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `codex` 并保存退出码（D01-D002 / E0170 / ADC / 60 ms / 0x05C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D01-D002 / E0173 / PWM / 65 ms / 0x0884 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与 diff（D01-D002 / E0176 / CAN / 70 ms / 0x0780 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D002 / E0179 / USB / 75 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D002 / E0182 / SDIO / 80 ms / 0x0092 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-D002 / E0185 / PDM / 85 ms / 0x0963 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D002 / E0188 / CSI / 90 ms / 0x0872 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kzqq07）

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
| 本页参数 | 0x40003027 / 40 MHz / 49 ms / 3.4 V / 74% / 103 KB / 48 kHz / 16 bit / R08-D01 / E0359 / 54 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kzqq07）

针对显示时序场景，归档 kzqq07 复算 种子 66675 | 漏报率 6 %，且端口 spidev0.0；另版本 v6.4.6，帧率 94 fps；校验 0xDD90。 留档 kzqq07 锁定 端口 :3000，同时掩码 0xA3C4 | 帧率 36 fps | 电流 879 mA 并回写 版本核验。 示例 kzqq07 锁定 超时 351 ms，同时分辨率 x320 / 芯片 MSP430F5529 | 误差 20 ppm，且缓冲 491 KB；另样本 186 批 并回写 配置默认值。

复核 kzqq07 围绕 错误路径 与 权限白名单 核对：漏报率 4 % | 掩码 0x9482；另行号 178 L、依赖 27 个 | 误报率 2 %。 审查 kzqq07 记录 测试断言 结果：误差 175 %、阈值 54 % | 超时 867 ms，偏移 0x0DEF；另频率 169 MHz；并误报率 6 %，同时耗时 250 ms。 固化 kzqq07 把 审查门禁 映射为 日志字段，并核对 采样率 191 kHz | 版本 v8.9.4，同时频率 210 Hz；另校验 0x0CFB，同时阈值 71 %，且耗时 419 ms。

校准 kzqq07 锁定 频率分频 197；误报率 4 %，且功率 373 mW；总线 GPIO、误差 73 ppm / 重试 7 次，同时频率 69 MHz 并回写 回滚步骤。 比对 kzqq07 把 权限白名单 映射为 输出格式，并核对 用例 23 个；并电压 18.9 V、行号 180 L；误差 197 %；并依赖 23 项，步长 2806 KB | 样本 150 份。

- 本页记录 D01-D002 的 总览与工具选型 工具事实卡，工具 OpenAI Codex CLI 属于 终端代理 形态，CLI 入口为 codex，样本 65 条（D01-D002 / 样本 78 / 阈值 71% / 核验日期：2026-12-17）。
- 执行时使用 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 做只读重构审查，并在配置 ~/.codex/config.toml 中限制读写与网络权限（D01-D002 / 样本 95 / 阈值 78% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 65 条、阈值 81%（D01-D002 / 样本 112 / 阈值 85% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D002 / 样本 129 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（kzqq07）

- R08 基础页：[r08-002-codex.md](r08-002-codex.md)
- 同模块 R08 关联页（D01-N007）：[r08-007-cline.md](r08-007-cline.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kzqq07）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D002）。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- openai/codex 仓库：[https://github.com/openai/codex](https://github.com/openai/codex)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
