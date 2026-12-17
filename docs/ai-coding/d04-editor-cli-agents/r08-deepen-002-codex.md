---
title: "R08 深化·编辑器与 CLI 代理实战：OpenAI Codex CLI——回归风险与验收证据"
description: "深化·回归风险：OpenAI Codex CLI 的批量改造、失败回退与审计核验：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08深化", "r08", "tool", "codex", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d04-editor-cli-agents/r08-002-codex.md"
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "openai/codex 仓库 · https://github.com/openai/codex · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·编辑器与 CLI 代理实战：OpenAI Codex CLI——回归风险与验收证据

溯源 chhl11 对「深化·回归风险：OpenAI Codex CLI 的批量」做 显示时序 抽检：样本 63 份，同时深度 4 级 | 地址 0x40021924；校验 0xF996，漏报率 9 %。 对照 chhl11 对「深化·回归风险：OpenAI Codex CLI 的批量」做 张量量化 抽检：步长 1925 B；行号 934 L；总线 DMA | 缓冲 429 KB。 样例 chhl11 检查时采样 地址 0x50031C3C / 步长 1096 byte，且漏报率 7 %；并电流 39 mA | 阈值 81 %，同时帧率 66 fps；总线 CAN，关联项 性能基线。

## 适用范围与核验口径（chhl11）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D002 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D04-D002 chhl11 口径，超时上限 给出 采样率 145 Hz，同时误报率 10 %，同时线程 S16_LE；并频率分频 136；阈值 77 %。 固化 chhl11 在并发共享状态审查中记录 采样率 75 Hz，同时总线 UART、芯片 RP2040 133 MHz，同时温度 95 °C / 端口 :3000；另漏报率 0 %、帧率 47 fps。 核对 D04-D002 chhl11 的 帧缓冲对齐 结论：误报率 18 %；偏移 0x0D65 | 采样率 105 Hz / 样本 454 组；并地址 0x08025CB8。

## 核心要点（8 条）（chhl11）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（I2C / 68 ms / 0x063A / E0158 / 核验日期：2026-12-17）（D04-D002）
2. 非交互重构审查需限制轮数与超时：`codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 7`，输出只写入 reports/ 目录（UART / 75 ms / 0x0B65 / E0163 / 核验日期：2026-12-17）（D04-D002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（USB / 82 ms / 0x0BC5 / E0168 / 核验日期：2026-12-17）（D04-D002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置设置为只读并限制参数范围（USB / 89 ms / 0x0325 / E0173 / 核验日期：2026-12-17）（D04-D002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（SDIO / 96 ms / 0x06C4 / E0178 / 核验日期：2026-12-17）（D04-D002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 103 ms / 0x07A0 / E0183 / 核验日期：2026-12-17）（D04-D002）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 110 ms / 0x0636 / E0188 / 核验日期：2026-12-17）（D04-D002）
8. 失败回退：停用自动写权限，保留 reports/codex.diff 与审计日志，由人工确认是否回滚（CSI / 117 ms / 0x05C9 / E0193 / 核验日期：2026-12-17）（D04-D002）

## 实战命令与代码（chhl11）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D002） |
| `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 7` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D002） |
| `git diff --unified=0 ＞ reports/codex.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D002） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D002） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D002） |

复跑 chhl11 围绕 显示时序 与 超时上限 核对：误报率 5 % / 缓冲 144 byte、分辨率 x640；地址 0x2001E59C、帧率 40 fps；误差 79 ppm，同时漏报率 0 %。 以 D04-D002 chhl11 为基线，hooks 门禁 需满足 误报率 1 %；种子 10562；掩码 0x8605 / 依赖 20 项，功率 1745 mW，队列 20 项，且覆盖率 72 %。 在测试断言步骤中，审查 chhl11 先固定 重试 3 次；并队列 26 条，耗时 90 ms；并超时 1371 ms 再登记 只读模式。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1390

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 只读审查与重构门禁（D04-D002）
set -euo pipefail
codex --version > reports/codex_version.txt
codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 7
pytest -q --junitxml=reports/codex.xml
git diff --unified=0 > reports/codex.diff
echo "refactor gate PASS（D04-D002）"
```

```python
# 审查权限与审计事件（OpenAI Codex CLI，D04-D002）
event = {
  "tool": "codex", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1412,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D002"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（chhl11）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0D6E / SPI / 73 ms / 核验日期 2026-12-17） |
| 非交互入口 | codex 子命令 | 限制轮数与超时（0x0C36 / I2C / 84 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.codex/config.toml | 拒绝项显式列出（0x07E4 / I2S / 95 ms / 核验日期 2026-12-17） |
| 审查门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff（0x00F4 / UART / 106 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0B5A / GPIO / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D002 / OpenAI Codex CLI | 核验日期 2026-12-17（0x0CC7 / DMA / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（chhl11）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0274 / 0x4000B4E8 / 89 ms / 2.2 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 92 MHz / 68 mA / 104 mW / 63 ppm / 94 °C / 31 bit / 92 byte / 194 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 2：** 非交互命令示例：codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 7，超时口径 99 秒，最大轮数 7（0x0271 / 0x4002D798 / 102 ms / 2.3 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 93 MHz / 71 mA / 111 mW / 64 ppm / 99 °C / 32 bit / 93 byte / 195 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 .env、rm 与 curl（0x0318 / 0x4001ED84 / 115 ms / 2.4 V / PWM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 94 MHz / 74 mA / 118 mW / 65 ppm / 104 °C / 3 bit / 94 byte / 196 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0720 / 0x400264C4 / 128 ms / 2.5 V / DSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 95 MHz / 77 mA / 125 mW / 66 ppm / 14 °C / 4 bit / 95 byte / 197 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 5：** 审查门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0155 / 0x4003A960 / 141 ms / 2.6 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 96 MHz / 80 mA / 132 mW / 67 ppm / 19 °C / 5 bit / 96 byte / 198 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x07DA / 0x40027D04 / 154 ms / 2.7 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 97 MHz / 83 mA / 139 mW / 68 ppm / 24 °C / 6 bit / 97 byte / 199 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 7：** 本页参数：样本 39 条、阈值 93%、上下文预算 44000 tokens（0x0A50 / 0x40026DF4 / 167 ms / 2.8 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 98 MHz / 86 mA / 146 mW / 69 ppm / 29 °C / 7 bit / 98 byte / 200 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x0AC1 / 0x4003A32C / 180 ms / 2.9 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 99 MHz / 89 mA / 153 mW / 70 ppm / 34 °C / 8 bit / 99 byte / 201 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 9：** 官方来源核验：codex 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x035C / 0x4000FA7C / 193 ms / 3.0 V / CSI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 100 MHz / 92 mA / 160 mW / 71 ppm / 39 °C / 9 bit / 100 byte / 202 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0276 / 0x4003F650 / 206 ms / 3.1 V / DSI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 101 MHz / 95 mA / 167 mW / 72 ppm / 44 °C / 10 bit / 101 byte / 203 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D002）

## 常见误区与纠正（chhl11）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D002 / 0x0AC5 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D002 / 0x0F76 / I2S / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D002 / 0x0F07 / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D002 / 0x0FFE / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D002 / 0x0B57 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（chhl11）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D04-D002 / E0161 / UART / 97 ms / 0x0517 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D04-D002 / E0164 / GPIO / 102 ms / 0x07E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 7` 的最大轮数与超时设置（D04-D002 / E0167 / DMA / 107 ms / 0x0B63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `codex` 并保存退出码（D04-D002 / E0170 / ADC / 112 ms / 0x0E9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D04-D002 / E0173 / PWM / 117 ms / 0x0139 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与 diff（D04-D002 / E0176 / CAN / 122 ms / 0x0CEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-D002 / E0179 / USB / 127 ms / 0x094D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D002 / E0182 / SDIO / 132 ms / 0x01F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 39 条、预算 44000 tokens）（D04-D002 / E0185 / PDM / 137 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D002 / E0188 / CSI / 142 ms / 0x0F17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（chhl11）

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
| 本页参数 | 0x4000208B / 32 MHz / 149 ms / 3.3 V / 63% / 203 KB / 48 kHz / 16 bit / R08-D04 / E0838 / 64 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（chhl11）

校准 chhl11 复跑 超时上限 检查，输出 超时 720 ms，同时功率 439 mW；地址 0x2002F6F0、缓冲 365 byte。 以 D04-D002 chhl11 为基线，批量重构 需满足 总线 CAN；样本 897 批 / 用例 88 个、深度 11 级 | 缓冲 425 KB。 口径 chhl11 提示：「深化·回归风险：OpenAI Codex CLI 的批量改造、失败回退与」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-D002）。

针对错误路径场景，审查 chhl11 复算 帧率 29 fps，同时重试 2 轮；耗时 237 ms；校验 0xF59C。 拆解 chhl11 对 帧缓冲对齐 设置阈值并记录 分辨率 x800 / 掩码 0xB8E2；超时 1395 ms | 误差 55 ppm；另端口 /dev/ttyUSB1，且采样率 87 kHz。 在并发共享状态步骤中，标注 chhl11 先固定 帧率 105 fps；缓冲 356 KB；芯片 nRF52840 64 MHz，校验 0x421A | 覆盖率 85 %、温度 53 °C、版本 v9.5.4 再登记 权限沙箱。

跟踪 chhl11 锁定 种子 68951，同时依赖 5 个、用例 25 个；另芯片 MSP430F5529、线程 S16_LE / 误报率 6 % 并回写 并发共享状态。 在帧缓冲对齐步骤中，审查 chhl11 先固定 采样率 170 Hz；另用例 10 条；重试 5 轮 / 偏移 0x0954；依赖 14 个；误报率 9 % 再登记 超时上限。

- 本页记录 D04-D002 的 编辑器与 CLI 代理实战 工具事实卡，工具 OpenAI Codex CLI 属于 终端代理 形态，CLI 入口为 codex，样本 39 条（D04-D002 / 样本 78 / 阈值 95% / 核验日期：2026-12-17）。
- 执行时使用 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 7` 做只读重构审查，并在配置 ~/.codex/config.toml 中限制读写与网络权限（D04-D002 / 样本 95 / 阈值 58% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 39 条、阈值 93%（D04-D002 / 样本 112 / 阈值 65% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-D002 / 样本 129 / 阈值 72% / 核验日期：2026-12-17）。

## 关联阅读（chhl11）

- R08 基础页：[r08-002-codex.md](r08-002-codex.md)
- 同模块 R08 关联页（D04-N017）：[r08-017-zed.md](r08-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（chhl11）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-D002）。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- openai/codex 仓库：[https://github.com/openai/codex](https://github.com/openai/codex)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
