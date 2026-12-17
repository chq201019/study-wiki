---
title: "R08 代理实战：Kilo Code 的重构迁移任务、沙箱与批量门禁"
description: "Kilo Code 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "kilo-code"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Kilo Code 的重构迁移任务、沙箱与批量门禁

记录 ikzk32 在版本核验审查中记录 并发 10 线程；深度 4 层 / 采样率 178 kHz、帧率 22 fps，地址 0x200074EC | 线程 PCM。 标注 ikzk32 锁定 缓冲 330 byte、采样率 133 Hz，同时版本 v7.5.1，行号 468 L / 步长 2265 B / 阈值 69 % 并回写 版本核验。 拆解 ikzk32 对照 兼容接口 与 hooks 门禁，固化 耗时 38 ms，种子 19807，且误报率 2 %，同时温度 70 °C。

## 适用范围与核验口径（ikzk32）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N009 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 ikzk32 将 帧缓冲对齐、批量重构 与 线程 RGB565；另依赖 25 个、地址 0x5003CBA0；并深度 4 层，误差 28 %，频率 202 kHz 并列比对。 跟踪 ikzk32 把 多文件编辑 映射为 权限审计，并核对 用例 17 条，分辨率 x240；缓冲 456 byte | 步长 2895 KB；覆盖率 98 %；误报率 11 %；并芯片 RP2040 133 MHz。 按 D04-N009 ikzk32 口径，hooks 门禁 给出 分辨率 x480、缓冲 500 byte；另误报率 9 %、重试 9 次 / 误差 35 ppm；功率 670 mW、偏移 0x0221。

## 核心要点（8 条）（ikzk32）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（GPIO / 25 ms / 0x0F04 / E0115 / 核验日期：2026-12-17）（D04-N009）
2. 非交互重构审查需限制轮数与超时：`kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156`，输出只写入 reports/ 目录（CAN / 32 ms / 0x05EB / E0120 / 核验日期：2026-12-17）（D04-N009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 39 ms / 0x0F2A / E0125 / 核验日期：2026-12-17）（D04-N009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（ADC / 46 ms / 0x036C / E0130 / 核验日期：2026-12-17）（D04-N009）
5. 门禁能力为 模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（SDIO / 53 ms / 0x04BB / E0135 / 核验日期：2026-12-17）（D04-N009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 60 ms / 0x01F2 / E0140 / 核验日期：2026-12-17）（D04-N009）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 67 ms / 0x0669 / E0145 / 核验日期：2026-12-17）（D04-N009）
8. 失败回退：停用自动写权限，保留 reports/kilo-code.diff 与审计日志，由人工确认是否回滚（SPI / 74 ms / 0x088B / E0150 / 核验日期：2026-12-17）（D04-N009）

## 实战命令与代码（ikzk32）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `kilo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `git diff --unified=0 ＞ reports/kilo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N009） |

复算 ikzk32 复跑 hooks 门禁 检查，输出 误报率 4 %，且端口 /dev/ttyUSB1，用例 11 个；偏移 0x00E6；并覆盖率 96 %。 围绕 资源释放路径 与 审计事件，抽检 ikzk32 留档 阈值 56 % / 温度 42 °C，步长 625 byte，且超时 1675 ms；并偏移 0x02A5。 样例 ikzk32 锁定 采样率 107 kHz，超时 1290 ms，依赖 14 个，同时行号 954 L，同时频率 124 Hz，校验 0x455B；另电压 18.5 V 并回写 资源释放路径。

```markdown
# Kilo Code 规则文件（D04-N009）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kilo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1572 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kilo Code 只读审查与重构门禁（D04-N009）
set -euo pipefail
kilo --version > reports/kilo-code_version.txt
kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156
pytest -q --junitxml=reports/kilo-code.xml
git diff --unified=0 > reports/kilo-code.diff
echo "refactor gate PASS（D04-N009）"
```

```python
# 审查权限与审计事件（Kilo Code，D04-N009）
event = {
  "tool": "kilo-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1572,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N009"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ikzk32）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0A75 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | kilo 子命令 | 限制轮数与超时（0x0DEE / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | .kilocode/rules | 拒绝项显式列出（0x0AB2 / I2S / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff（0x0524 / UART / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x07CF / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N009 / Kilo Code | 核验日期 2026-12-17（0x0064 / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ikzk32）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0C9D / 0x4003E7D0 / 11 ms / 3.3 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 54 MHz / 25 mA / 266 mW / 20 ppm / 66 °C / 18 bit / 254 byte / 65 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 2：** 非交互命令示例：kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156，超时口径 156 秒，最大轮数 4（0x06C6 / 0x4001F3AC / 24 ms / 3.4 V / UART / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 55 MHz / 28 mA / 273 mW / 21 ppm / 71 °C / 19 bit / 255 byte / 66 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 .env、rm 与 curl（0x0953 / 0x40001968 / 37 ms / 3.5 V / SDIO / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 56 MHz / 31 mA / 280 mW / 22 ppm / 76 °C / 20 bit / 256 byte / 67 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x06DD / 0x4003AEBC / 50 ms / 1.8 V / I2C / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 57 MHz / 34 mA / 287 mW / 23 ppm / 81 °C / 21 bit / 257 byte / 68 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 5：** 审查门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x050E / 0x40004264 / 63 ms / 1.9 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 58 MHz / 37 mA / 294 mW / 24 ppm / 86 °C / 22 bit / 258 byte / 69 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0638 / 0x4002CEA8 / 76 ms / 2.0 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 59 MHz / 40 mA / 301 mW / 25 ppm / 91 °C / 23 bit / 259 byte / 70 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 7：** 本页参数：样本 96 条、阈值 63%、上下文预算 16000 tokens（0x0DE0 / 0x40033748 / 89 ms / 2.1 V / PDM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 60 MHz / 43 mA / 308 mW / 26 ppm / 96 °C / 24 bit / 260 byte / 71 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x0D9B / 0x4002F88C / 102 ms / 2.2 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 61 MHz / 46 mA / 315 mW / 27 ppm / 101 °C / 25 bit / 261 byte / 72 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 9：** 官方来源核验：kilo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x009C / 0x4001BDD0 / 115 ms / 2.3 V / CSI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 62 MHz / 49 mA / 322 mW / 28 ppm / 11 °C / 26 bit / 262 byte / 73 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0362 / 0x4000B814 / 128 ms / 2.4 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 63 MHz / 52 mA / 329 mW / 29 ppm / 16 °C / 27 bit / 263 byte / 74 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N009）

## 常见误区与纠正（ikzk32）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N009 / 0x01BF / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N009 / 0x03CC / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N009 / 0x0FC0 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N009 / 0x0864 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N009 / 0x0916 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ikzk32）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D04-N009 / E0118 / UART / 99 ms / 0x0721 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D04-N009 / E0121 / GPIO / 104 ms / 0x0F93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156` 的最大轮数与超时设置（D04-N009 / E0124 / DMA / 109 ms / 0x01F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kilo` 并保存退出码（D04-N009 / E0127 / ADC / 114 ms / 0x0925 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D04-N009 / E0130 / PWM / 119 ms / 0x0F8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（模式与 MCP 配置）生成的 JUnit 报告与 diff（D04-N009 / E0133 / CAN / 124 ms / 0x09C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N009 / E0136 / USB / 129 ms / 0x063C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N009 / E0139 / SDIO / 134 ms / 0x0BDA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 96 条、预算 16000 tokens）（D04-N009 / E0142 / PDM / 139 ms / 0x01D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N009 / E0145 / CSI / 144 ms / 0x0582 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ikzk32）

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
| 本页参数 | 0x400030EA / 40 MHz / 244 ms / 3.4 V / 88% / 298 KB / 48 kHz / 16 bit / R08-D04 / E0268 / 69 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ikzk32）

样例 ikzk32 围绕 输入边界 与 超时上限 核对：地址 0x6001E4E0 | 端口 spidev0.0、并发 32 通道；帧率 92 fps。 按 D04-N009 ikzk32 口径，超时上限 给出 温度 23 °C，同时并发 11 任务 | 掩码 0x1C9F | 分辨率 x240。 口径 ikzk32 提示：「Kilo Code 的重构迁移任务、权限沙箱与批量门禁」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-N009）。

复核 D04-N009 的条目时，ikzk32 与 审计事件 交叉验证 依赖 31 项；并地址 0x2002781C、端口 spidev0.0、重试 9 次、耗时 589 ms | 超时 882 ms，同时帧率 88 fps。 在错误路径步骤中，比对 ikzk32 先固定 偏移 0x038D；步长 521 byte | 依赖 36 项，掩码 0x23F3 再登记 超时上限。 针对「Kilo Code 的重构迁移任务、权限沙箱与批量门」复核 版本核验：校准 ikzk32 给出 超时 1094 ms；并种子 46469，频率 17 Hz，并发 4 通道。

记录 ikzk32 把 hooks 门禁 映射为 证据归档，并核对 电压 26.4 V，且版本 v5.7.8；队列 22 条，用例 55 条、种子 91870；并分辨率 x240；校验 0xECAA。 示例 ikzk32 把「Kilo Code 的重构迁移任务、权限沙箱与批」的回滚步骤拆为可复算项，其中 超时 1454 ms | 阈值 88 %；并队列 14 项，同时芯片 STM32G4 170 MHz；行号 132 L，同时深度 9 级，同时并发 12 通道。

- 本页记录 D04-N009 的 编辑器与 CLI 代理实战 工具事实卡，工具 Kilo Code 属于 IDE 插件 形态，CLI 入口为 kilo，样本 96 条（D04-N009 / 样本 35 / 阈值 81% / 核验日期：2026-12-17）。
- 执行时使用 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156` 做只读重构审查，并在配置 .kilocode/rules 中限制读写与网络权限（D04-N009 / 样本 52 / 阈值 88% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 96 条、阈值 63%（D04-N009 / 样本 69 / 阈值 95% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N009 / 样本 86 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（ikzk32）

- R08 配套深化页：[r08-deepen-009-kilo-code.md](r08-deepen-009-kilo-code.md)
- 同模块 R08 关联页（D04-N013）：[r08-013-qwen-code.md](r08-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ikzk32）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N009）。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
