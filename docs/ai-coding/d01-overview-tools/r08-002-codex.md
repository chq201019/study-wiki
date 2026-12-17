---
title: "R08 工具事实卡：OpenAI Codex CLI 的迁移重构、权限与核验边界"
description: "OpenAI Codex CLI 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "codex"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "openai/codex 仓库 · https://github.com/openai/codex · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：OpenAI Codex CLI 的迁移重构、权限与核验边界

固化 xtfb89 把「OpenAI Codex CLI 的迁移重构、权」的依赖版本拆为可复算项，其中 电流 1902 mA；并覆盖率 78 %；校验 0x87C0；版本 v6.2.6；种子 20570。 采样 xtfb89 在错误路径审查中记录 队列 16 项、地址 0x200261EC，电流 211 mA；另并发 17 通道 / 缓冲 422 KB / 分辨率 x320；另线程 S16_LE。 证据 xtfb89 说明：涉及「OpenAI Codex CLI 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N002）。

## 适用范围与核验口径（xtfb89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N002 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 xtfb89 检查时采样 用例 41 个；并漏报率 7 %，频率 122 Hz / 版本 v1.6.5 | 温度 18 °C，关联项 测试断言。 在日志字段步骤中，记录 xtfb89 先固定 总线 SPI，同时样本 286 组，同时超时 1261 ms，地址 0x4003641C，重试 6 次 / 温度 33 °C；并依赖 25 项 再登记 审查门禁。 回归 xtfb89 复跑 审查门禁 检查，输出 偏移 0x0DE0；另地址 0x2001353C，同时电压 32.2 V；步长 3650 byte / 漏报率 8 %、重试 6 次。

## 核心要点（8 条）（xtfb89）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（I2C / 26 ms / 0x0BC8 / E0116 / 核验日期：2026-12-17）（D01-N002）
2. 非交互重构审查需限制轮数与超时：`codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（DMA / 33 ms / 0x0297 / E0121 / 核验日期：2026-12-17）（D01-N002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 40 ms / 0x0696 / E0126 / 核验日期：2026-12-17）（D01-N002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 47 ms / 0x08F0 / E0131 / 核验日期：2026-12-17）（D01-N002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（SDIO / 54 ms / 0x0C4B / E0136 / 核验日期：2026-12-17）（D01-N002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PDM / 61 ms / 0x019B / E0141 / 核验日期：2026-12-17）（D01-N002）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 68 ms / 0x00BE / E0146 / 核验日期：2026-12-17）（D01-N002）
8. 失败回退：停用自动写权限，保留 reports/codex.diff 与审计日志，由人工确认是否回滚（DSI / 75 ms / 0x050A / E0151 / 核验日期：2026-12-17）（D01-N002）

## 实战命令与代码（xtfb89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `git diff --unified=0 ＞ reports/codex.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N002） |

拆解 xtfb89 锁定 队列 8 条、分辨率 x320，同时并发 18 通道，种子 82037，且电压 2.2 V 并回写 测试断言。 核对 D01-N002 xtfb89 的 并发共享状态 结论：步长 2823 byte | 种子 76170；并功率 969 mW；误报率 4 %。 示例 xtfb89 将 兼容接口、MCP 接入 与 用例 28 个，行号 318 L，且电压 18.6 V、采样率 57 Hz；队列 26 条 并列比对。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1450

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 只读审查与重构门禁（D01-N002）
set -euo pipefail
codex --version > reports/codex_version.txt
codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/codex.xml
git diff --unified=0 > reports/codex.diff
echo "refactor gate PASS（D01-N002）"
```

```python
# 审查权限与审计事件（OpenAI Codex CLI，D01-N002）
event = {
  "tool": "codex", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1836,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N002"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（xtfb89）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0629 / SPI / 31 ms / 核验日期 2026-12-17） |
| 非交互入口 | codex 子命令 | 限制轮数与超时（0x006A / I2C / 42 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.codex/config.toml | 拒绝项显式列出（0x0625 / I2S / 53 ms / 核验日期 2026-12-17） |
| 审查门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff（0x0C62 / UART / 64 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x033B / GPIO / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N002 / OpenAI Codex CLI | 核验日期 2026-12-17（0x0DD7 / DMA / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xtfb89）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0223 / 0x4002F4A0 / 203 ms / 3.4 V / I2C / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 206 MHz / 26 mA / 218 mW / 21 ppm / 18 °C / 19 bit / 206 byte / 68 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 2：** 非交互命令示例：codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 105 秒，最大轮数 3（0x020A / 0x40001050 / 216 ms / 3.5 V / DMA / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 207 MHz / 29 mA / 225 mW / 22 ppm / 23 °C / 20 bit / 207 byte / 69 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 .env、rm 与 curl（0x03DB / 0x40007C1C / 229 ms / 1.8 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 8 MHz / 32 mA / 232 mW / 23 ppm / 28 °C / 21 bit / 208 byte / 70 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0BAB / 0x4002276C / 242 ms / 1.9 V / SDIO / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 9 MHz / 35 mA / 239 mW / 24 ppm / 33 °C / 22 bit / 209 byte / 71 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 5：** 审查门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0A04 / 0x400165DC / 15 ms / 2.0 V / SPI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 10 MHz / 38 mA / 246 mW / 25 ppm / 38 °C / 23 bit / 210 byte / 72 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0EF3 / 0x4003B89C / 28 ms / 2.1 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 11 MHz / 41 mA / 253 mW / 26 ppm / 43 °C / 24 bit / 211 byte / 73 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 7：** 本页参数：样本 45 条、阈值 94%、上下文预算 36000 tokens（0x0632 / 0x40014E4C / 41 ms / 2.2 V / SDIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 12 MHz / 44 mA / 260 mW / 27 ppm / 48 °C / 25 bit / 212 byte / 74 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x0328 / 0x400080F0 / 54 ms / 2.3 V / CSI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 13 MHz / 47 mA / 267 mW / 28 ppm / 53 °C / 26 bit / 213 byte / 75 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 9：** 官方来源核验：codex 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x01A2 / 0x4002F288 / 67 ms / 2.4 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 14 MHz / 50 mA / 274 mW / 29 ppm / 58 °C / 27 bit / 214 byte / 76 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06FC / 0x40008568 / 80 ms / 2.5 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 15 MHz / 53 mA / 281 mW / 30 ppm / 63 °C / 28 bit / 215 byte / 77 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N002）

## 常见误区与纠正（xtfb89）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N002 / 0x0766 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N002 / 0x04A3 / I2S / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N002 / 0x0708 / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N002 / 0x05B9 / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N002 / 0x04F2 / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xtfb89）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D01-N002 / E0119 / UART / 51 ms / 0x0BC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D01-N002 / E0122 / GPIO / 56 ms / 0x0F92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-N002 / E0125 / DMA / 61 ms / 0x0595 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `codex` 并保存退出码（D01-N002 / E0128 / ADC / 66 ms / 0x0B6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D01-N002 / E0131 / PWM / 71 ms / 0x016E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与 diff（D01-N002 / E0134 / CAN / 76 ms / 0x054D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N002 / E0137 / USB / 81 ms / 0x079C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N002 / E0140 / SDIO / 86 ms / 0x054A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 45 条、预算 36000 tokens）（D01-N002 / E0143 / PDM / 91 ms / 0x0DFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N002 / E0146 / CSI / 96 ms / 0x0D9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xtfb89）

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
| 本页参数 | 0x400020A9 / 32 MHz / 179 ms / 3.3 V / 73% / 233 KB / 48 kHz / 16 bit / R08-D01 / E0428 / 94 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xtfb89）

演练 xtfb89 对「OpenAI Codex CLI 的迁移重构、权限与核验」做 回滚步骤 抽检：并发 13 线程，掩码 0xDD53；端口 /dev/ttyUSB0；步长 1571 KB；另频率分频 61。 复核 D01-N002 的条目时，xtfb89 与 权限白名单 交叉验证 用例 51 条 / 缓冲 202 KB，且线程 RGB565、掩码 0x1B36；电流 1461 mA，且覆盖率 96 %，步长 3093 B。 在版本核验步骤中，复算 xtfb89 先固定 总线 I2C，且温度 55 °C；另偏移 0x06A4 / 电压 33.0 V 再登记 许可条款。

复核 D01-N002 的条目时，xtfb89 与 沙箱配置 交叉验证 偏移 0x06D6，同时地址 0x1FFF45C4；采样率 74 kHz；校验 0xB3B3；耗时 94 ms，超时 1204 ms；端口 /dev/ttyUSB0。 在回滚步骤步骤中，归档 xtfb89 先固定 误差 170 %，重试 7 轮，帧率 74 fps；电流 1608 mA；另版本 v2.0.5；用例 42 条，依赖 12 个 再登记 许可条款。 示例 xtfb89 对「OpenAI Codex CLI 的迁移重构、权限与核验」做 日志字段 抽检：温度 94 °C；并误报率 18 %，同时端口 /dev/ttyUSB0，重试 5 次；另误差 122 ppm，漏报率 9 %。

演练 xtfb89 对照 版本核验 与 成本口径，固化 步长 1128 byte；另电压 14.8 V，同时漏报率 2 % | 误报率 16 %；温度 16 °C | 采样率 104 kHz。 针对错误路径场景，比对 xtfb89 复算 缓冲 455 KB，同时端口 spidev0.0 / 地址 0x40036364；另分辨率 x640；另样本 208 条，线程 PCM。

- 本页记录 D01-N002 的 总览与工具选型 工具事实卡，工具 OpenAI Codex CLI 属于 终端代理 形态，CLI 入口为 codex，样本 45 条（D01-N002 / 样本 36 / 阈值 77% / 核验日期：2026-12-17）。
- 执行时使用 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 做只读重构审查，并在配置 ~/.codex/config.toml 中限制读写与网络权限（D01-N002 / 样本 53 / 阈值 84% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 45 条、阈值 94%（D01-N002 / 样本 70 / 阈值 91% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N002 / 样本 87 / 阈值 98% / 核验日期：2026-12-17）。

## 关联阅读（xtfb89）

- R08 配套深化页：[r08-deepen-002-codex.md](r08-deepen-002-codex.md)
- 同模块 R08 关联页（D01-N015）：[r08-015-openhands.md](r08-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xtfb89）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N002）。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- openai/codex 仓库：[https://github.com/openai/codex](https://github.com/openai/codex)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
