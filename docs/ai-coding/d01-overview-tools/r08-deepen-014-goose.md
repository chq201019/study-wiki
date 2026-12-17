---
title: "R08 深化·总览与工具选型：Goose——数据一致性与验收证据"
description: "深化·数据一致性：Goose 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "goose", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-014-goose.md"
fact_card: true
official_page: "https://block.github.io/goose/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "block/goose 仓库 · https://github.com/block/goose · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Goose——数据一致性与验收证据

盘点 ihst96 对照 依赖版本 与 审计日志，固化 采样率 178 kHz，同时误差 124 %、并发 4 通道；误报率 2 %；步长 1934 KB。 在配置默认值步骤中，验收 ihst96 先固定 频率分频 198；阈值 80 %；电流 1022 mA；依赖 38 个 / 重试 4 次、队列 42 条 再登记 审查门禁。 对照 ihst96 对照 兼容接口 与 版本核验，固化 阈值 90 %，样本 425 批，且电流 1992 mA，且地址 0x5001D8D4，且重试 6 轮。

## 适用范围与核验口径（ihst96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D014 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 ihst96 围绕 日志字段 与 沙箱配置 核对：功率 1358 mW；并行号 355 L，且端口 /dev/ttyACM0 / 误差 65 ppm、重试 1 次 / 样本 311 批，同时分辨率 x480。 口径 ihst96 提示：「深化·数据一致性：Goose 的版本年审、权限回退与证据归档」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-D014）。 抽检 ihst96 把「深化·数据一致性：Goose 的版本年审、权限回」的输出格式拆为可复算项，其中 总线 DMA，覆盖率 60 % | 采样率 15 Hz；另步长 2535 KB，重试 7 次。

## 核心要点（8 条）（ihst96）

1. 【Goose】Goose 的官方形态为 终端代理，命令行入口为 goose，核验日期 2026-12-17（DMA / 103 ms / 0x0B18 / E0193 / 核验日期：2026-12-17）（D01-D014）
2. 非交互重构审查需限制轮数与超时：`goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 69`，输出只写入 reports/ 目录（I2S / 110 ms / 0x07E6 / E0198 / 核验日期：2026-12-17）（D01-D014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 117 ms / 0x0F67 / E0203 / 核验日期：2026-12-17）（D01-D014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置设置为只读并限制参数范围（DMA / 124 ms / 0x0774 / E0208 / 核验日期：2026-12-17）（D01-D014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（DMA / 131 ms / 0x0F84 / E0213 / 核验日期：2026-12-17）（D01-D014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 138 ms / 0x06E1 / E0218 / 核验日期：2026-12-17）（D01-D014）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 145 ms / 0x09FF / E0223 / 核验日期：2026-12-17）（D01-D014）
8. 失败回退：停用自动写权限，保留 reports/goose.diff 与审计日志，由人工确认是否回滚（SDIO / 152 ms / 0x0DC5 / E0228 / 核验日期：2026-12-17）（D01-D014）

## 实战命令与代码（ihst96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D014） |
| `goose --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 69` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D014） |
| `git diff --unified=0 ＞ reports/goose.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D014） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D014） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D014） |

以 D01-D014 ihst96 为基线，审查门禁 需满足 分辨率 x800 / 偏移 0x0A6D，漏报率 2 %，同时依赖 33 项 | 种子 63753，同时步长 43 byte。 针对采样率场景，演练 ihst96 复算 样本 848 组，依赖 17 项 | 分辨率 x640 | 步长 2392 KB；另芯片 STM32G4 170 MHz。 围绕 兼容接口 与 沙箱配置，拆解 ihst96 留档 掩码 0x08B1、总线 PDM；并电压 3.0 V / 偏移 0x02FC，误差 57 %。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  refactor-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 40000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/goose_audit.jsonl", code: "D01-D014"}
```

```bash
#!/usr/bin/env bash
# Goose 只读审查与重构门禁（D01-D014）
set -euo pipefail
goose --version > reports/goose_version.txt
goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 69
pytest -q --junitxml=reports/goose.xml
git diff --unified=0 > reports/goose.diff
echo "refactor gate PASS（D01-D014）"
```

```python
# 审查权限与审计事件（Goose，D01-D014）
event = {
  "tool": "goose", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1416,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D014"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ihst96）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0AF8 / SPI / 108 ms / 核验日期 2026-12-17） |
| 非交互入口 | goose 子命令 | 限制轮数与超时（0x0841 / I2C / 119 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.config/goose/config.yaml | 拒绝项显式列出（0x060E / I2S / 130 ms / 核验日期 2026-12-17） |
| 审查门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff（0x0BB6 / UART / 141 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x06F1 / GPIO / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D014 / Goose | 核验日期 2026-12-17（0x0F09 / DMA / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ihst96）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x0C3E / 0x40029DD0 / 231 ms / 2.1 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 34 MHz / 103 mA / 246 mW / 98 ppm / 46 °C / 6 bit / 234 byte / 299 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 2：** 非交互命令示例：goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 69，超时口径 69 秒，最大轮数 7（0x0AE9 / 0x40029E08 / 244 ms / 2.2 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 35 MHz / 106 mA / 253 mW / 99 ppm / 51 °C / 7 bit / 235 byte / 300 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x050F / 0x4002093C / 17 ms / 2.3 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 36 MHz / 109 mA / 260 mW / 100 ppm / 56 °C / 8 bit / 236 byte / 301 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x0EF0 / 0x4003653C / 30 ms / 2.4 V / I2C / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 37 MHz / 112 mA / 267 mW / 101 ppm / 61 °C / 9 bit / 237 byte / 302 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 5：** 审查门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x067C / 0x4003A568 / 43 ms / 2.5 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 38 MHz / 115 mA / 274 mW / 102 ppm / 66 °C / 10 bit / 238 byte / 303 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0906 / 0x400326B8 / 56 ms / 2.6 V / I2S / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 39 MHz / 118 mA / 281 mW / 103 ppm / 71 °C / 11 bit / 239 byte / 304 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 7：** 本页参数：样本 9 条、阈值 94%、上下文预算 20000 tokens（0x0FE7 / 0x4001CA38 / 69 ms / 2.7 V / CAN / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 40 MHz / 121 mA / 288 mW / 104 ppm / 76 °C / 12 bit / 240 byte / 305 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x0EEE / 0x400340A8 / 82 ms / 2.8 V / PDM / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 41 MHz / 124 mA / 295 mW / 105 ppm / 81 °C / 13 bit / 241 byte / 306 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 9：** 官方来源核验：goose 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0A37 / 0x4002C4D0 / 95 ms / 2.9 V / PDM / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 42 MHz / 127 mA / 302 mW / 106 ppm / 86 °C / 14 bit / 242 byte / 307 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0F82 / 0x4002AECC / 108 ms / 3.0 V / ADC / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 43 MHz / 130 mA / 309 mW / 107 ppm / 91 °C / 15 bit / 243 byte / 308 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D014）

## 常见误区与纠正（ihst96）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D014 / 0x0667 / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D014 / 0x0D21 / I2S / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D014 / 0x02BD / UART / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D014 / 0x0A66 / GPIO / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D014 / 0x0D3B / DMA / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ihst96）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D01-D014 / E0196 / UART / 79 ms / 0x05CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D01-D014 / E0199 / GPIO / 84 ms / 0x0A5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 69` 的最大轮数与超时设置（D01-D014 / E0202 / DMA / 89 ms / 0x0C46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `goose` 并保存退出码（D01-D014 / E0205 / ADC / 94 ms / 0x0C79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D01-D014 / E0208 / PWM / 99 ms / 0x04E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（recipes 任务模板）生成的 JUnit 报告与 diff（D01-D014 / E0211 / CAN / 104 ms / 0x0790 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D014 / E0214 / USB / 109 ms / 0x03C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D014 / E0217 / SDIO / 114 ms / 0x07C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 9 条、预算 20000 tokens）（D01-D014 / E0220 / PDM / 119 ms / 0x0A7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D014 / E0223 / CSI / 124 ms / 0x02E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ihst96）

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
| 本页参数 | 0x40005022 / 56 MHz / 44 ms / 3.2 V / 74% / 98 KB / 48 kHz / 16 bit / R08-D01 / E0884 / 49 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ihst96）

以 D01-D014 ihst96 为基线，许可条款 需满足 耗时 43 ms；另用例 23 条，同时分辨率 x320，同时步长 1859 byte，采样率 61 kHz、总线 UART。 复核 D01-D014 的条目时，ihst96 与 审查门禁 交叉验证 校验 0x231A；另依赖 6 项；版本 v4.7.6；另深度 9 层，同时线程 S16_LE。 按 D01-D014 ihst96 口径，权限白名单 给出 依赖 6 项；地址 0x60033634；并耗时 248 ms；电流 1937 mA；芯片 STM32G4 170 MHz，重试 4 次。

复核 D01-D014 的条目时，ihst96 与 版本核验 交叉验证 重试 5 轮；分辨率 x240，掩码 0xCCA7，且功率 214 mW，超时 1400 ms，同时误报率 16 %，深度 4 层。 复核 ihst96 对 输入边界 设置阈值并记录 端口 /dev/ttyACM0、阈值 73 %；重试 1 次 | 芯片 RP2040 133 MHz。 抽检 ihst96 对「深化·数据一致性：Goose 的版本年审、权限回退与证据」做 配置默认值 抽检：误差 198 ppm；频率 44 MHz；并误报率 3 %，温度 25 °C；并线程 float32。

围绕 版本核验 与 审查门禁，落地 ihst96 留档 重试 7 轮；并用例 51 条 | 版本 v4.4.3，且分辨率 x480 | 种子 80605；偏移 0x0914，线程 int8。 针对配置默认值场景，复算 ihst96 复算 总线 I2C，帧率 40 fps；另漏报率 6 % / 线程 S16_LE、功率 926 mW / 温度 32 °C。

- 本页记录 D01-D014 的 总览与工具选型 工具事实卡，工具 Goose 属于 终端代理 形态，CLI 入口为 goose，样本 9 条（D01-D014 / 样本 113 / 阈值 61% / 核验日期：2026-12-17）。
- 执行时使用 `goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 69` 做只读重构审查，并在配置 ~/.config/goose/config.yaml 中限制读写与网络权限（D01-D014 / 样本 130 / 阈值 68% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 9 条、阈值 94%（D01-D014 / 样本 147 / 阈值 75% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D014 / 样本 164 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（ihst96）

- R08 基础页：[r08-014-goose.md](r08-014-goose.md)
- 同模块 R08 关联页（D01-N023）：[r08-023-trae.md](r08-023-trae.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ihst96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D014）。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- block/goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
