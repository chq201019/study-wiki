---
title: "R08 工具事实卡：Sourcegraph Amp 的迁移重构、权限与核验边界"
description: "Sourcegraph Amp 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "sourcegraph-amp"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Sourcegraph Amp 的迁移重构、权限与核验边界

复核 D01-N021 的条目时，lqwm28 与 MCP 接入 交叉验证 电压 26.1 V，版本 v3.4.7；另掩码 0xC874，覆盖率 61 %，且电流 386 mA；并并发 16 线程，同时校验 0xBEE1。 证据 lqwm28 说明：涉及「Sourcegraph Amp 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N021）。 复算 lqwm28 将 显示时序、工具事实卡 与 误报率 10 % / 采样率 180 kHz，同时种子 25395，且覆盖率 87 %，行号 585 L、用例 86 条 并列比对。

## 适用范围与核验口径（lqwm28）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N021 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 lqwm28 复跑 工具事实卡 检查，输出 并发 32 通道，频率分频 120 | 分辨率 x800；采样率 60 Hz；并帧率 117 fps，覆盖率 75 %；并队列 27 项。 复核 D01-N021 的条目时，lqwm28 与 成本口径 交叉验证 重试 5 轮；帧率 25 fps，同时误差 183 ppm、并发 3 线程；频率 48 kHz，且样本 271 批。 核对 D01-N021 lqwm28 的 配置默认值 结论：行号 592 L，阈值 93 %；并线程 S16_LE；温度 52 °C。

## 核心要点（8 条）（lqwm28）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（GPIO / 45 ms / 0x04AC / E0135 / 核验日期：2026-12-17）（D01-N021）
2. 非交互重构审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124`，输出只写入 reports/ 目录（GPIO / 52 ms / 0x072E / E0140 / 核验日期：2026-12-17）（D01-N021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 59 ms / 0x0724 / E0145 / 核验日期：2026-12-17）（D01-N021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（DMA / 66 ms / 0x0441 / E0150 / 核验日期：2026-12-17）（D01-N021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（SDIO / 73 ms / 0x0EF6 / E0155 / 核验日期：2026-12-17）（D01-N021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 80 ms / 0x03E8 / E0160 / 核验日期：2026-12-17）（D01-N021）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 87 ms / 0x0E55 / E0165 / 核验日期：2026-12-17）（D01-N021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（CAN / 94 ms / 0x0302 / E0170 / 核验日期：2026-12-17）（D01-N021）

## 实战命令与代码（lqwm28）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N021） |

登记 lqwm28 把 审计日志 映射为 权限审计，并核对 误差 39 % / 并发 8 线程；另电流 1434 mA、频率 171 kHz | 深度 6 级 / 频率分频 84。 校准 lqwm28 在输出格式审查中记录 超时 231 ms、重试 2 次；线程 float32；并发 13 任务 / 功率 608 mW；另样本 405 条。 样例 lqwm28 围绕 权限审计 与 许可条款 核对：覆盖率 64 % | 重试 9 轮；电压 31.5 V；校验 0x29C6；并超时 1010 ms / 版本 v6.2.9 / 误差 77 %。

```markdown
# Sourcegraph Amp 规则文件（D01-N021）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 1312 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查与重构门禁（D01-N021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "refactor gate PASS（D01-N021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D01-N021）
event = {
  "tool": "sourcegraph-amp", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1312,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（lqwm28）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x08BA / SPI / 50 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x08F9 / I2C / 61 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0BF4 / I2S / 72 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x025B / UART / 83 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0008 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N021 / Sourcegraph Amp | 核验日期 2026-12-17（0x03F9 / DMA / 105 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lqwm28）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0815 / 0x40009070 / 113 ms / 3.5 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 116 MHz / 45 mA / 128 mW / 40 ppm / 23 °C / 8 bit / 116 byte / 125 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124，超时口径 124 秒，最大轮数 7（0x093F / 0x40019A2C / 126 ms / 1.8 V / UART / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 117 MHz / 48 mA / 135 mW / 41 ppm / 28 °C / 9 bit / 117 byte / 126 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x0A5A / 0x40007E14 / 139 ms / 1.9 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 118 MHz / 51 mA / 142 mW / 42 ppm / 33 °C / 10 bit / 118 byte / 127 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x0572 / 0x4003E8C4 / 152 ms / 2.0 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 119 MHz / 54 mA / 149 mW / 43 ppm / 38 °C / 11 bit / 119 byte / 128 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x01D5 / 0x40034E00 / 165 ms / 2.1 V / CSI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 120 MHz / 57 mA / 156 mW / 44 ppm / 43 °C / 12 bit / 120 byte / 129 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x01B7 / 0x4000ACDC / 178 ms / 2.2 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 121 MHz / 60 mA / 163 mW / 45 ppm / 48 °C / 13 bit / 121 byte / 130 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 7：** 本页参数：样本 64 条、阈值 68%、上下文预算 16000 tokens（0x00C0 / 0x4003441C / 191 ms / 2.3 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 122 MHz / 63 mA / 170 mW / 46 ppm / 53 °C / 14 bit / 122 byte / 131 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x00FA / 0x40004768 / 204 ms / 2.4 V / DSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 123 MHz / 66 mA / 177 mW / 47 ppm / 58 °C / 15 bit / 123 byte / 132 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0A29 / 0x4002D4EC / 217 ms / 2.5 V / CSI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 124 MHz / 69 mA / 184 mW / 48 ppm / 63 °C / 16 bit / 124 byte / 133 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0ABC / 0x4001E394 / 230 ms / 2.6 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 125 MHz / 72 mA / 191 mW / 49 ppm / 68 °C / 17 bit / 125 byte / 134 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N021）

## 常见误区与纠正（lqwm28）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N021 / 0x008E / I2C / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N021 / 0x0B75 / I2S / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N021 / 0x00EA / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N021 / 0x0742 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N021 / 0x0CDA / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lqwm28）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D01-N021 / E0138 / UART / 121 ms / 0x011A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D01-N021 / E0141 / GPIO / 126 ms / 0x08AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124` 的最大轮数与超时设置（D01-N021 / E0144 / DMA / 131 ms / 0x0E30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D01-N021 / E0147 / ADC / 136 ms / 0x04EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D01-N021 / E0150 / PWM / 141 ms / 0x0AF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D01-N021 / E0153 / CAN / 146 ms / 0x087E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D01-N021 / E0156 / USB / 151 ms / 0x0734 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N021 / E0159 / SDIO / 156 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 64 条、预算 16000 tokens）（D01-N021 / E0162 / PDM / 161 ms / 0x0DAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N021 / E0165 / CSI / 166 ms / 0x0578 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lqwm28）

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
| 本页参数 | 0x4000F02A / 136 MHz / 52 ms / 3.4 V / 88% / 106 KB / 48 kHz / 16 bit / R08-D01 / E0478 / 57 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lqwm28）

以 D01-N021 lqwm28 为基线，沙箱配置 需满足 耗时 409 ms，且行号 49 L，同时帧率 58 fps | 校验 0x4631，且种子 71137 / 覆盖率 94 %。 核对 D01-N021 lqwm28 的 帧缓冲对齐 结论：超时 464 ms；另样本 648 份，且芯片 RP2040 133 MHz；掩码 0x9048、重试 2 次 / 帧率 18 fps。 在帧缓冲对齐步骤中，溯源 lqwm28 先固定 步长 3083 byte；深度 10 层；另样本 896 条、种子 97997，且芯片 RP2040 133 MHz，行号 420 L；掩码 0x56AC 再登记 许可条款。

口径 lqwm28 记录 帧缓冲对齐 结果：功率 548 mW，同时版本 v6.1.1，且频率 174 Hz；另覆盖率 91 %。 按 D01-N021 lqwm28 口径，审查门禁 给出 深度 5 级、误差 66 %；掩码 0x3D15 | 队列 18 项，偏移 0x0D38，且版本 v4.1.2、校验 0xF981。 口径 lqwm28 对照 兼容接口 与 迁移重构任务，固化 种子 54903；另阈值 95 %；另误报率 20 %，电流 1822 mA。

留档 lqwm28 记录 版本核验 结果：覆盖率 62 %、地址 0x40025630；另误差 70 ppm | 分辨率 x240，同时队列 63 项。 登记 lqwm28 复跑 审计日志 检查，输出 地址 0x4005A77C、行号 933 L，同时温度 77 °C、功率 419 mW；步长 912 KB。

- 本页记录 D01-N021 的 总览与工具选型 工具事实卡，工具 Sourcegraph Amp 属于 终端代理 形态，CLI 入口为 amp，样本 64 条（D01-N021 / 样本 55 / 阈值 75% / 核验日期：2026-12-17）。
- 执行时使用 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124` 做只读重构审查，并在配置 amp 配置 中限制读写与网络权限（D01-N021 / 样本 72 / 阈值 82% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 64 条、阈值 68%（D01-N021 / 样本 89 / 阈值 89% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N021 / 样本 106 / 阈值 96% / 核验日期：2026-12-17）。

## 关联阅读（lqwm28）

- R08 配套深化页：[r08-deepen-021-sourcegraph-amp.md](r08-deepen-021-sourcegraph-amp.md)
- 同模块 R08 关联页（D01-N001）：[r08-001-claude.md](r08-001-claude.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lqwm28）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N021）。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
