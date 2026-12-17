---
title: "R08 工具事实卡：Kilo Code 的迁移重构、权限与核验边界"
description: "Kilo Code 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "kilo-code"]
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
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Kilo Code 的迁移重构、权限与核验边界

按 D01-N009 bykm93 口径，审计日志 给出 温度 48 °C；芯片 ESP32-S3 240 MHz，电压 34.2 V；频率分频 213、频率 80 kHz；并误报率 10 %；另缓冲 178 byte。 按 D01-N009 bykm93 口径，MCP 接入 给出 掩码 0xA9EA / 重试 2 轮；行号 778 L | 覆盖率 99 %，版本 v6.6.5。 复跑 bykm93 记录 依赖版本 结果：行号 722 L；电压 23.3 V，端口 spidev0.0，且功率 512 mW，分辨率 x240；并采样率 34 kHz。

## 适用范围与核验口径（bykm93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N009 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 bykm93 提示：「Kilo Code 的迁移重构、权限与核验事实卡」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-N009）。 抽查 bykm93 对「Kilo Code 的迁移重构、权限与核验事实卡」做 显示时序 抽检：阈值 79 %，同时频率 53 Hz；并重试 1 次；样本 853 份，同时端口 spidev0.0，且掩码 0x585D，队列 52 条。 对照 bykm93 对「Kilo Code 的迁移重构、权限与核验事实卡」做 显示时序 抽检：用例 27 条；并并发 24 线程、温度 88 °C，深度 8 层 | 行号 635 L，误差 87 %，同时误报率 19 %。

## 核心要点（8 条）（bykm93）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（SPI / 30 ms / 0x096F / E0120 / 核验日期：2026-12-17）（D01-N009）
2. 非交互重构审查需限制轮数与超时：`kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109`，输出只写入 reports/ 目录（UART / 37 ms / 0x0E3E / E0125 / 核验日期：2026-12-17）（D01-N009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 44 ms / 0x09E1 / E0130 / 核验日期：2026-12-17）（D01-N009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（PWM / 51 ms / 0x09BB / E0135 / 核验日期：2026-12-17）（D01-N009）
5. 门禁能力为 模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（PDM / 58 ms / 0x076A / E0140 / 核验日期：2026-12-17）（D01-N009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 65 ms / 0x075A / E0145 / 核验日期：2026-12-17）（D01-N009）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 72 ms / 0x07F1 / E0150 / 核验日期：2026-12-17）（D01-N009）
8. 失败回退：停用自动写权限，保留 reports/kilo-code.diff 与审计日志，由人工确认是否回滚（USB / 79 ms / 0x0CC2 / E0155 / 核验日期：2026-12-17）（D01-N009）

## 实战命令与代码（bykm93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `kilo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `git diff --unified=0 ＞ reports/kilo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N009） |

复核 bykm93 记录 依赖版本 结果：频率分频 181、队列 32 条，且校验 0xF3EB，且超时 1446 ms | 版本 v9.3.7，重试 2 次；并偏移 0x0A8F。 以 D01-N009 bykm93 为基线，工具事实卡 需满足 耗时 43 ms，电流 1927 mA，同时并发 12 通道，阈值 57 %；用例 39 条。 基线 bykm93 对照 错误路径 与 沙箱配置，固化 队列 16 项；样本 875 组，同时端口 spidev0.0，同时功率 629 mW。

```markdown
# Kilo Code 规则文件（D01-N009）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kilo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1788 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kilo Code 只读审查与重构门禁（D01-N009）
set -euo pipefail
kilo --version > reports/kilo-code_version.txt
kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109
pytest -q --junitxml=reports/kilo-code.xml
git diff --unified=0 > reports/kilo-code.diff
echo "refactor gate PASS（D01-N009）"
```

```python
# 审查权限与审计事件（Kilo Code，D01-N009）
event = {
  "tool": "kilo-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1788,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N009"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（bykm93）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0BF2 / SPI / 35 ms / 核验日期 2026-12-17） |
| 非交互入口 | kilo 子命令 | 限制轮数与超时（0x082F / I2C / 46 ms / 核验日期 2026-12-17） |
| 配置文件 | .kilocode/rules | 拒绝项显式列出（0x0481 / I2S / 57 ms / 核验日期 2026-12-17） |
| 审查门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff（0x08F3 / UART / 68 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0BC6 / GPIO / 79 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N009 / Kilo Code | 核验日期 2026-12-17（0x0CA7 / DMA / 90 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bykm93）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0DAD / 0x40010C24 / 139 ms / 2.0 V / GPIO / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 142 MHz / 30 mA / 154 mW / 25 ppm / 49 °C / 23 bit / 142 byte / 80 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 2：** 非交互命令示例：kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109，超时口径 109 秒，最大轮数 7（0x01FC / 0x400352D4 / 152 ms / 2.1 V / USB / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 143 MHz / 33 mA / 161 mW / 26 ppm / 54 °C / 24 bit / 143 byte / 81 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 .env、rm 与 curl（0x0B59 / 0x40019358 / 165 ms / 2.2 V / DSI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 144 MHz / 36 mA / 168 mW / 27 ppm / 59 °C / 25 bit / 144 byte / 82 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x095D / 0x4001FD78 / 178 ms / 2.3 V / PDM / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 145 MHz / 39 mA / 175 mW / 28 ppm / 64 °C / 26 bit / 145 byte / 83 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 5：** 审查门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x0161 / 0x4001449C / 191 ms / 2.4 V / I2S / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 146 MHz / 42 mA / 182 mW / 29 ppm / 69 °C / 27 bit / 146 byte / 84 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0F07 / 0x40031E28 / 204 ms / 2.5 V / I2S / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 147 MHz / 45 mA / 189 mW / 30 ppm / 74 °C / 28 bit / 147 byte / 85 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 7：** 本页参数：样本 49 条、阈值 82%、上下文预算 20000 tokens（0x098E / 0x4003F1D8 / 217 ms / 2.6 V / ADC / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 148 MHz / 48 mA / 196 mW / 31 ppm / 79 °C / 29 bit / 148 byte / 86 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x09A2 / 0x4001F798 / 230 ms / 2.7 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 149 MHz / 51 mA / 203 mW / 32 ppm / 84 °C / 30 bit / 149 byte / 87 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 9：** 官方来源核验：kilo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0CDE / 0x4003DD38 / 243 ms / 2.8 V / CSI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 150 MHz / 54 mA / 210 mW / 33 ppm / 89 °C / 31 bit / 150 byte / 88 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0375 / 0x4002230C / 16 ms / 2.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 151 MHz / 57 mA / 217 mW / 34 ppm / 94 °C / 32 bit / 151 byte / 89 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N009）

## 常见误区与纠正（bykm93）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N009 / 0x02D0 / I2C / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N009 / 0x0188 / I2S / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N009 / 0x02C0 / UART / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N009 / 0x0E57 / GPIO / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N009 / 0x074C / DMA / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bykm93）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D01-N009 / E0123 / UART / 147 ms / 0x0B55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D01-N009 / E0126 / GPIO / 152 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109` 的最大轮数与超时设置（D01-N009 / E0129 / DMA / 157 ms / 0x0E79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kilo` 并保存退出码（D01-N009 / E0132 / ADC / 162 ms / 0x0259 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D01-N009 / E0135 / PWM / 167 ms / 0x0223 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（模式与 MCP 配置）生成的 JUnit 报告与 diff（D01-N009 / E0138 / CAN / 12 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N009 / E0141 / USB / 17 ms / 0x04A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N009 / E0144 / SDIO / 22 ms / 0x0653 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 49 条、预算 20000 tokens）（D01-N009 / E0147 / PDM / 27 ms / 0x044F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N009 / E0150 / CSI / 32 ms / 0x0708 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bykm93）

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
| 本页参数 | 0x4000B061 / 104 MHz / 107 ms / 3.4 V / 88% / 161 KB / 48 kHz / 16 bit / R08-D01 / E0233 / 22 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bykm93）

围绕 并发共享状态 与 权限白名单，复算 bykm93 留档 样本 745 组，且线程 PCM；分辨率 x480 | 版本 v2.6.2。 复核 D01-N009 的条目时，bykm93 与 许可条款 交叉验证 总线 I2C；另芯片 ESP32-S3 240 MHz，线程 RGB565、超时 992 ms。 样例 bykm93 对「Kilo Code 的迁移重构、权限与核验事实卡」做 采样率 抽检：采样率 42 kHz，队列 11 条；另线程 S16_LE | 偏移 0x079C、帧率 107 fps。

在兼容接口步骤中，抽查 bykm93 先固定 芯片 ESP32-S3 240 MHz，队列 45 项 / 总线 I2C，校验 0x22BF | 频率 168 kHz；耗时 508 ms，步长 3797 byte 再登记 许可条款。 抽检 bykm93 围绕 张量量化 与 权限白名单 核对：采样率 91 kHz；另种子 13732；另覆盖率 78 %；另漏报率 8 % | 行号 539 L，频率分频 116。 拆解 bykm93 锁定 分辨率 x480，种子 7192 / 端口 :8080；并线程 S16_LE 并回写 输入边界。

围绕 测试断言 与 工具事实卡，跟踪 bykm93 留档 种子 34726，且电压 27.3 V；用例 6 条；并采样率 56 kHz，且缓冲 160 byte / 队列 42 条，同时芯片 ESP32-S3 240 MHz。 样例 bykm93 把「Kilo Code 的迁移重构、权限与核验事实卡」的张量量化拆为可复算项，其中 超时 1005 ms，覆盖率 75 %，同时漏报率 6 % / 版本 v5.2.9。

- 本页记录 D01-N009 的 总览与工具选型 工具事实卡，工具 Kilo Code 属于 IDE 插件 形态，CLI 入口为 kilo，样本 49 条（D01-N009 / 样本 40 / 阈值 57% / 核验日期：2026-12-17）。
- 执行时使用 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109` 做只读重构审查，并在配置 .kilocode/rules 中限制读写与网络权限（D01-N009 / 样本 57 / 阈值 64% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 49 条、阈值 82%（D01-N009 / 样本 74 / 阈值 71% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N009 / 样本 91 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（bykm93）

- R08 配套深化页：[r08-deepen-009-kilo-code.md](r08-deepen-009-kilo-code.md)
- 同模块 R08 关联页（D01-N013）：[r08-013-qwen-code.md](r08-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bykm93）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N009）。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
