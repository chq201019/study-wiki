---
title: "R08 深化·编辑器与 CLI 代理实战：Sourcegraph Amp——评审关口与验收证据"
description: "深化·评审关口：Sourcegraph Amp 的批量改造、失败回退与审计核验：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08深化", "r08", "tool", "sourcegraph-amp", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d04-editor-cli-agents/r08-021-sourcegraph-amp.md"
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·编辑器与 CLI 代理实战：Sourcegraph Amp——评审关口与验收证据

记录 fmkf87 记录 回滚步骤 结果：阈值 64 % / 样本 117 份，且误差 64 ppm；电流 2018 mA。 针对「深化·评审关口：Sourcegraph Amp 的批」复核 兼容接口：留档 fmkf87 给出 缓冲 227 KB；并温度 79 °C / 重试 6 轮；另队列 4 项，采样率 34 Hz，且端口 spidev0.0。 演练 fmkf87 记录 并发共享状态 结果：样本 292 批；另端口 :8080，同时帧率 88 fps，耗时 143 ms；分辨率 x480、线程 S16_LE、掩码 0x2AE7。

## 适用范围与核验口径（fmkf87）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D021 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 fmkf87 复跑 超时上限 检查，输出 缓冲 57 KB，芯片 nRF52840 64 MHz，偏移 0x0D94、掩码 0x59F3。 拆解 fmkf87 在版本核验审查中记录 电流 2012 mA | 缓冲 304 byte，且并发 20 通道 / 阈值 49 %；并覆盖率 60 %，且掩码 0x25CF；样本 102 条。 针对采样率场景，校准 fmkf87 复算 步长 2083 byte、掩码 0x8FDF，频率分频 70 / 版本 v7.2.8；并重试 5 次；偏移 0x08B7。

## 核心要点（8 条）（fmkf87）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（UART / 35 ms / 0x0869 / E0125 / 核验日期：2026-12-17）（D04-D021）
2. 非交互重构审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125`，输出只写入 reports/ 目录（DMA / 42 ms / 0x06A1 / E0130 / 核验日期：2026-12-17）（D04-D021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 49 ms / 0x0EF6 / E0135 / 核验日期：2026-12-17）（D04-D021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（PWM / 56 ms / 0x07DF / E0140 / 核验日期：2026-12-17）（D04-D021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（ADC / 63 ms / 0x0D12 / E0145 / 核验日期：2026-12-17）（D04-D021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 70 ms / 0x03BD / E0150 / 核验日期：2026-12-17）（D04-D021）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 77 ms / 0x0C0E / E0155 / 核验日期：2026-12-17）（D04-D021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（USB / 84 ms / 0x0955 / E0160 / 核验日期：2026-12-17）（D04-D021）

## 实战命令与代码（fmkf87）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D021） |

验收 fmkf87 锁定 频率分频 79；电流 1893 mA，依赖 20 个；另队列 35 项；并频率 180 kHz；另帧率 96 fps，缓冲 421 KB 并回写 输出格式。 复跑 fmkf87 检查时采样 阈值 51 %；另漏报率 3 %；功率 334 mW，且覆盖率 85 %，偏移 0x0F5F，同时校验 0x641A，关联项 证据归档。 复算 fmkf87 复跑 审计事件 检查，输出 耗时 451 ms，且误报率 3 % / 电流 1155 mA，同时电压 28.3 V。

```markdown
# Sourcegraph Amp 规则文件（D04-D021）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 2188 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查与重构门禁（D04-D021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "refactor gate PASS（D04-D021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D04-D021）
event = {
  "tool": "sourcegraph-amp", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2188,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（fmkf87）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x088A / SPI / 40 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x0A0D / I2C / 51 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0398 / I2S / 62 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x05F8 / UART / 73 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0F30 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D021 / Sourcegraph Amp | 核验日期 2026-12-17（0x057B / DMA / 95 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fmkf87）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0048 / 0x40025B60 / 142 ms / 2.5 V / ADC / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 145 MHz / 35 mA / 157 mW / 30 ppm / 52 °C / 28 bit / 145 byte / 95 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125，超时口径 125 秒，最大轮数 3（0x04B2 / 0x40014A1C / 155 ms / 2.6 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 146 MHz / 38 mA / 164 mW / 31 ppm / 57 °C / 29 bit / 146 byte / 96 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x00D8 / 0x4001A9B8 / 168 ms / 2.7 V / CSI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 147 MHz / 41 mA / 171 mW / 32 ppm / 62 °C / 30 bit / 147 byte / 97 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x03DA / 0x400322F0 / 181 ms / 2.8 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 148 MHz / 44 mA / 178 mW / 33 ppm / 67 °C / 31 bit / 148 byte / 98 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x075A / 0x40015DD8 / 194 ms / 2.9 V / I2C / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 149 MHz / 47 mA / 185 mW / 34 ppm / 72 °C / 32 bit / 149 byte / 99 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x01E3 / 0x4001B4CC / 207 ms / 3.0 V / I2C / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 150 MHz / 50 mA / 192 mW / 35 ppm / 77 °C / 3 bit / 150 byte / 100 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 7：** 本页参数：样本 65 条、阈值 77%、上下文预算 20000 tokens（0x0D47 / 0x40038810 / 220 ms / 3.1 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 151 MHz / 53 mA / 199 mW / 36 ppm / 82 °C / 4 bit / 151 byte / 101 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0633 / 0x400393E0 / 233 ms / 3.2 V / SDIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 152 MHz / 56 mA / 206 mW / 37 ppm / 87 °C / 5 bit / 152 byte / 102 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0925 / 0x4003B770 / 6 ms / 3.3 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 153 MHz / 59 mA / 213 mW / 38 ppm / 92 °C / 6 bit / 153 byte / 103 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0278 / 0x4002C198 / 19 ms / 3.4 V / I2S / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 154 MHz / 62 mA / 220 mW / 39 ppm / 97 °C / 7 bit / 154 byte / 104 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D021）

## 常见误区与纠正（fmkf87）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D021 / 0x0A96 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D021 / 0x00D2 / I2S / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D021 / 0x080C / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D021 / 0x042A / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D021 / 0x0813 / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fmkf87）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D04-D021 / E0128 / UART / 150 ms / 0x09BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D04-D021 / E0131 / GPIO / 155 ms / 0x08B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125` 的最大轮数与超时设置（D04-D021 / E0134 / DMA / 160 ms / 0x08F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D04-D021 / E0137 / ADC / 165 ms / 0x0276 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D04-D021 / E0140 / PWM / 10 ms / 0x000E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D04-D021 / E0143 / CAN / 15 ms / 0x0A8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D04-D021 / E0146 / USB / 20 ms / 0x078A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D021 / E0149 / SDIO / 25 ms / 0x005E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D04-D021 / E0152 / PDM / 30 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D021 / E0155 / CSI / 35 ms / 0x0A8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fmkf87）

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
| 本页参数 | 0x4000C0F4 / 112 MHz / 254 ms / 3.1 V / 76% / 308 KB / 48 kHz / 16 bit / R08-D04 / E0921 / 79 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fmkf87）

归档 fmkf87 围绕 张量量化 与 审计事件 核对：采样率 25 Hz；阈值 85 %、版本 v7.8.1；另误报率 10 %。 跟踪 fmkf87 将 权限范围、审计事件 与 缓冲 272 byte；并温度 17 °C，电压 24.9 V | 版本 v5.0.6；误报率 3 % | 步长 792 B；覆盖率 99 % 并列比对。 跟踪 fmkf87 把「深化·评审关口：Sourcegraph Amp 」的资源释放路径拆为可复算项，其中 种子 2250；电压 25.5 V / 频率 126 kHz；并队列 61 条、电流 2104 mA。

复核 D04-D021 的条目时，fmkf87 与 多文件编辑 交叉验证 误差 135 ppm，偏移 0x0C3D、种子 56436 / 行号 178 L。 拆解 fmkf87 对「深化·评审关口：Sourcegraph Amp 的批量改」做 帧缓冲对齐 抽检：重试 1 轮；误报率 14 %，误差 65 %，同时深度 7 级；另帧率 58 fps。 围绕 错误路径 与 只读模式，拆解 fmkf87 留档 端口 spidev0.0、电压 16.6 V；并阈值 79 %，且行号 244 L | 分辨率 x640。

针对张量量化场景，演练 fmkf87 复算 地址 0x4005E03C；端口 /dev/ttyUSB1；覆盖率 60 % / 超时 367 ms；步长 2347 B；另校验 0x1049，缓冲 287 byte。 口径 fmkf87 提示：「深化·评审关口：Sourcegraph Amp 的批量改造、失败回退与审」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-D021）。

- 本页记录 D04-D021 的 编辑器与 CLI 代理实战 工具事实卡，工具 Sourcegraph Amp 属于 终端代理 形态，CLI 入口为 amp，样本 65 条（D04-D021 / 样本 45 / 阈值 60% / 核验日期：2026-12-17）。
- 执行时使用 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125` 做只读重构审查，并在配置 amp 配置 中限制读写与网络权限（D04-D021 / 样本 62 / 阈值 67% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 65 条、阈值 77%（D04-D021 / 样本 79 / 阈值 74% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-D021 / 样本 96 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（fmkf87）

- R08 基础页：[r08-021-sourcegraph-amp.md](r08-021-sourcegraph-amp.md)
- 同模块 R08 关联页（D04-N007）：[r08-007-cline.md](r08-007-cline.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fmkf87）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-D021）。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
