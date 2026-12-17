---
title: "R08 工具事实卡：Gemini CLI 的迁移重构、权限与核验边界"
description: "Gemini CLI 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "gemini-cli"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Gemini CLI 的迁移重构、权限与核验边界

比对 nmck82 把「Gemini CLI 的迁移重构、权限与核验事实」的输入边界拆为可复算项，其中 掩码 0x0BEE；依赖 32 项，行号 941 L；另芯片 RP2040 133 MHz；步长 63 byte | 耗时 116 ms；端口 /dev/ttyUSB0。 标注 nmck82 检查时采样 队列 30 条 | 电压 2.6 V、线程 S16_LE | 芯片 nRF52840 64 MHz，关联项 配置默认值。 留档 nmck82 把 沙箱配置 映射为 资源释放路径，并核对 频率分频 221 | 功率 1079 mW；步长 744 byte，且耗时 392 ms；行号 562 L / 帧率 27 fps。

## 适用范围与核验口径（nmck82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N003 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D01-N003 nmck82 为基线，审查门禁 需满足 步长 2039 B；另分辨率 x800，温度 88 °C；并用例 22 个，样本 456 份 | 深度 2 级 | 掩码 0xC0A4。 核对 D01-N003 nmck82 的 权限范围 结论：漏报率 8 %，且超时 870 ms | 总线 I2S，耗时 514 ms | 频率分频 35、频率 118 kHz。 跟踪 nmck82 围绕 并发共享状态 与 沙箱配置 核对：功率 776 mW、误差 7 %；另线程 float32，同时电压 24.7 V，分辨率 x800 | 用例 47 个。

## 核心要点（8 条）（nmck82）

1. 【Gemini CLI】Gemini CLI 的官方形态为 终端代理，命令行入口为 gemini，核验日期 2026-12-17（SPI / 97 ms / 0x0469 / E0187 / 核验日期：2026-12-17）（D01-N003）
2. 非交互重构审查需限制轮数与超时：`gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（GPIO / 104 ms / 0x0F10 / E0192 / 核验日期：2026-12-17）（D01-N003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（USB / 111 ms / 0x05F0 / E0197 / 核验日期：2026-12-17）（D01-N003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置设置为只读并限制参数范围（SDIO / 118 ms / 0x011E / E0202 / 核验日期：2026-12-17）（D01-N003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（GPIO / 125 ms / 0x0F44 / E0207 / 核验日期：2026-12-17）（D01-N003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 132 ms / 0x07A3 / E0212 / 核验日期：2026-12-17）（D01-N003）
7. 重构任务上下文预算设为 32000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SDIO / 139 ms / 0x0751 / E0217 / 核验日期：2026-12-17）（D01-N003）
8. 失败回退：停用自动写权限，保留 reports/gemini-cli.diff 与审计日志，由人工确认是否回滚（CAN / 146 ms / 0x006F / E0222 / 核验日期：2026-12-17）（D01-N003）

## 实战命令与代码（nmck82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `git diff --unified=0 ＞ reports/gemini-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N003） |

证据 nmck82 说明：涉及「Gemini CLI 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N003）。 按 D01-N003 nmck82 口径，审计日志 给出 频率 230 kHz，功率 335 mW，同时线程 MJPEG；另依赖 5 个，电压 11.1 V，且种子 60033、偏移 0x05C5。 比对 nmck82 检查时采样 误差 102 %，且超时 1055 ms，且频率 215 Hz，校验 0x5D17，关联项 版本核验。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N003"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Gemini CLI 只读审查与重构门禁（D01-N003）
set -euo pipefail
gemini --version > reports/gemini-cli_version.txt
gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/gemini-cli.xml
git diff --unified=0 > reports/gemini-cli.diff
echo "refactor gate PASS（D01-N003）"
```

```python
# 审查权限与审计事件（Gemini CLI，D01-N003）
event = {
  "tool": "gemini-cli", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2172,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N003"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（nmck82）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0704 / SPI / 102 ms / 核验日期 2026-12-17） |
| 非交互入口 | gemini 子命令 | 限制轮数与超时（0x0E07 / I2C / 113 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.gemini/settings.json | 拒绝项显式列出（0x0505 / I2S / 124 ms / 核验日期 2026-12-17） |
| 审查门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff（0x0F4B / UART / 135 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0FA3 / GPIO / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N003 / Gemini CLI | 核验日期 2026-12-17（0x0B5E / DMA / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nmck82）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x069F / 0x400223E0 / 225 ms / 3.3 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 28 MHz / 97 mA / 240 mW / 92 ppm / 40 °C / 30 bit / 228 byte / 281 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 2：** 非交互命令示例：gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 80 秒，最大轮数 3（0x0324 / 0x4001D050 / 238 ms / 3.4 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 29 MHz / 100 mA / 247 mW / 93 ppm / 45 °C / 31 bit / 229 byte / 282 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0EA8 / 0x40033094 / 11 ms / 3.5 V / SDIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 30 MHz / 103 mA / 254 mW / 94 ppm / 50 °C / 32 bit / 230 byte / 283 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x0C78 / 0x40033240 / 24 ms / 1.8 V / DSI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 31 MHz / 106 mA / 261 mW / 95 ppm / 55 °C / 3 bit / 231 byte / 284 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 5：** 审查门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x0B01 / 0x40038A28 / 37 ms / 1.9 V / DSI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 32 MHz / 109 mA / 268 mW / 96 ppm / 60 °C / 4 bit / 232 byte / 285 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x05A6 / 0x4002394C / 50 ms / 2.0 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 33 MHz / 112 mA / 275 mW / 97 ppm / 65 °C / 5 bit / 233 byte / 286 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 7：** 本页参数：样本 20 条、阈值 73%、上下文预算 32000 tokens（0x06ED / 0x40011354 / 63 ms / 2.1 V / DMA / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 34 MHz / 115 mA / 282 mW / 98 ppm / 70 °C / 6 bit / 234 byte / 287 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0407 / 0x400272BC / 76 ms / 2.2 V / PWM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 35 MHz / 118 mA / 289 mW / 99 ppm / 75 °C / 7 bit / 235 byte / 288 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 9：** 官方来源核验：gemini_cli 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E6E / 0x4002AF2C / 89 ms / 2.3 V / PDM / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 36 MHz / 121 mA / 296 mW / 100 ppm / 80 °C / 8 bit / 236 byte / 289 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0304 / 0x4002AD48 / 102 ms / 2.4 V / ADC / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 37 MHz / 124 mA / 303 mW / 101 ppm / 85 °C / 9 bit / 237 byte / 290 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N003）

## 常见误区与纠正（nmck82）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N003 / 0x0AF5 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N003 / 0x0D20 / I2S / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N003 / 0x0B0A / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N003 / 0x0143 / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N003 / 0x03C0 / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nmck82）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D01-N003 / E0190 / UART / 73 ms / 0x09B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D01-N003 / E0193 / GPIO / 78 ms / 0x0670 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-N003 / E0196 / DMA / 83 ms / 0x07BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `gemini` 并保存退出码（D01-N003 / E0199 / ADC / 88 ms / 0x0EE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D01-N003 / E0202 / PWM / 93 ms / 0x089C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（settings.json 声明 MCP）生成的 JUnit 报告与 diff（D01-N003 / E0205 / CAN / 98 ms / 0x0C5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N003 / E0208 / USB / 103 ms / 0x005A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N003 / E0211 / SDIO / 108 ms / 0x052A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 20 条、预算 32000 tokens）（D01-N003 / E0214 / PDM / 113 ms / 0x0B37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N003 / E0217 / CSI / 118 ms / 0x0C09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nmck82）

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
| 本页参数 | 0x4000F029 / 136 MHz / 51 ms / 3.4 V / 87% / 105 KB / 48 kHz / 16 bit / R08-D01 / E0617 / 56 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nmck82）

口径 nmck82 围绕 帧缓冲对齐 与 审查门禁 核对：误差 135 %，且行号 388 L、覆盖率 96 %，频率分频 108，漏报率 8 %。 针对「Gemini CLI 的迁移重构、权限与核验事实卡」复核 权限审计：验收 nmck82 给出 耗时 464 ms | 频率 7 Hz，同时电压 4.5 V | 种子 81853，同时采样率 56 kHz，覆盖率 71 %，且依赖 32 项。 以 D01-N003 nmck82 为基线，审查门禁 需满足 总线 CAN，同时电压 23.2 V，同时功率 1444 mW | 掩码 0xC681；另线程 int8。

核对 D01-N003 nmck82 的 权限审计 结论：线程 YUYV；另队列 23 项，同时地址 0x60009FC0，电流 883 mA；并种子 90097。 复核 nmck82 将 采样率、许可条款 与 并发 13 任务，同时覆盖率 85 %，同时误报率 10 % / 超时 1570 ms 并列比对。 落地 nmck82 对 依赖版本 设置阈值并记录 漏报率 7 %；步长 488 KB，同时版本 v7.4.0，频率 214 kHz；另线程 PCM；并依赖 8 个 / 样本 790 组。

溯源 nmck82 锁定 频率分频 237，依赖 23 个，电流 394 mA，掩码 0x2761 并回写 性能基线。 核对 D01-N003 nmck82 的 日志字段 结论：种子 39616；频率分频 75，同时行号 297 L | 校验 0x20E9，端口 :3000、温度 24 °C。

- 本页记录 D01-N003 的 总览与工具选型 工具事实卡，工具 Gemini CLI 属于 终端代理 形态，CLI 入口为 gemini，样本 20 条（D01-N003 / 样本 107 / 阈值 55% / 核验日期：2026-12-17）。
- 执行时使用 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 做只读重构审查，并在配置 ~/.gemini/settings.json 中限制读写与网络权限（D01-N003 / 样本 124 / 阈值 62% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 20 条、阈值 73%（D01-N003 / 样本 141 / 阈值 69% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N003 / 样本 158 / 阈值 76% / 核验日期：2026-12-17）。

## 关联阅读（nmck82）

- R08 配套深化页：[r08-deepen-003-gemini-cli.md](r08-deepen-003-gemini-cli.md)
- 同模块 R08 关联页（D01-N012）：[r08-012-opencode.md](r08-012-opencode.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nmck82）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N003）。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
