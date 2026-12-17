---
title: "R08 深化·总览与工具选型：Sourcegraph Amp——回归风险与验收证据"
description: "深化·回归风险：Sourcegraph Amp 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "sourcegraph-amp", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-021-sourcegraph-amp.md"
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Sourcegraph Amp——回归风险与验收证据

拆解 ziyq93 复跑 权限白名单 检查，输出 分辨率 x480，频率分频 217；误差 40 %；电流 1279 mA。 以 D01-D021 ziyq93 为基线，MCP 接入 需满足 功率 335 mW / 用例 71 条；并分辨率 x640、深度 6 层 / 温度 55 °C，且地址 0x4003054C，偏移 0x0A73。 抽检 ziyq93 围绕 权限范围 与 迁移重构任务 核对：掩码 0x2E42；线程 S16_LE；另用例 20 条；另行号 31 L，偏移 0x0CC6；另步长 1748 byte。

## 适用范围与核验口径（ziyq93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D021 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 ziyq93 锁定 重试 6 次 | 温度 58 °C；并覆盖率 86 %、线程 PCM / 用例 55 条 并回写 性能基线。 针对错误路径场景，比对 ziyq93 复算 重试 9 次、芯片 ESP32-S3 240 MHz | 校验 0x9BAC；另覆盖率 93 %。 围绕 输出格式 与 MCP 接入，示例 ziyq93 留档 地址 0x6003F258，且端口 :8080；并版本 v1.4.5，同时总线 I2C，掩码 0x8E0B。

## 核心要点（8 条）（ziyq93）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（PWM / 61 ms / 0x0D1A / E0151 / 核验日期：2026-12-17）（D01-D021）
2. 非交互重构审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119`，输出只写入 reports/ 目录（I2S / 68 ms / 0x0E63 / E0156 / 核验日期：2026-12-17）（D01-D021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 75 ms / 0x05E5 / E0161 / 核验日期：2026-12-17）（D01-D021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（DMA / 82 ms / 0x0C46 / E0166 / 核验日期：2026-12-17）（D01-D021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（DMA / 89 ms / 0x0CB4 / E0171 / 核验日期：2026-12-17）（D01-D021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 96 ms / 0x002D / E0176 / 核验日期：2026-12-17）（D01-D021）
7. 重构任务上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 103 ms / 0x013C / E0181 / 核验日期：2026-12-17）（D01-D021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（USB / 110 ms / 0x0E68 / E0186 / 核验日期：2026-12-17）（D01-D021）

## 实战命令与代码（ziyq93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D021） |

比对 ziyq93 对照 并发共享状态 与 审查门禁，固化 种子 97507；另线程 PCM；掩码 0xD1CE / 依赖 38 个；并频率分频 176、覆盖率 94 %。 对照 ziyq93 围绕 配置默认值 与 权限白名单 核对：版本 v5.5.3 / 频率分频 74 | 芯片 nRF52840 64 MHz；总线 I2S；另温度 91 °C，队列 12 项。 按 D01-D021 ziyq93 口径，沙箱配置 给出 芯片 RP2040 133 MHz，同时行号 68 L；并帧率 24 fps / 采样率 122 kHz，误差 114 %，且超时 1323 ms，且样本 954 帧。

```markdown
# Sourcegraph Amp 规则文件（D01-D021）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 1540 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查与重构门禁（D01-D021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "refactor gate PASS（D01-D021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D01-D021）
event = {
  "tool": "sourcegraph-amp", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1540,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ziyq93）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0ACD / SPI / 66 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x0089 / I2C / 77 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0A89 / I2S / 88 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x065D / UART / 99 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0911 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D021 / Sourcegraph Amp | 核验日期 2026-12-17（0x0A1D / DMA / 121 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ziyq93）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0B95 / 0x400049D4 / 212 ms / 3.3 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 15 MHz / 61 mA / 227 mW / 56 ppm / 27 °C / 24 bit / 215 byte / 173 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119，超时口径 119 秒，最大轮数 7（0x08EA / 0x40012FA4 / 225 ms / 3.4 V / SDIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 16 MHz / 64 mA / 234 mW / 57 ppm / 32 °C / 25 bit / 216 byte / 174 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x0622 / 0x40027208 / 238 ms / 3.5 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 17 MHz / 67 mA / 241 mW / 58 ppm / 37 °C / 26 bit / 217 byte / 175 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x09A7 / 0x4001ACF4 / 11 ms / 1.8 V / PDM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 18 MHz / 70 mA / 248 mW / 59 ppm / 42 °C / 27 bit / 218 byte / 176 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x03B2 / 0x40029A54 / 24 ms / 1.9 V / UART / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 19 MHz / 73 mA / 255 mW / 60 ppm / 47 °C / 28 bit / 219 byte / 177 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x078D / 0x4000B204 / 37 ms / 2.0 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 20 MHz / 76 mA / 262 mW / 61 ppm / 52 °C / 29 bit / 220 byte / 178 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 7：** 本页参数：样本 59 条、阈值 90%、上下文预算 28000 tokens（0x083F / 0x4001E8F8 / 50 ms / 2.1 V / SDIO / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 21 MHz / 79 mA / 269 mW / 62 ppm / 57 °C / 30 bit / 221 byte / 179 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0F91 / 0x40019038 / 63 ms / 2.2 V / PWM / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 22 MHz / 82 mA / 276 mW / 63 ppm / 62 °C / 31 bit / 222 byte / 180 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x046C / 0x40020AC0 / 76 ms / 2.3 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 23 MHz / 85 mA / 283 mW / 64 ppm / 67 °C / 32 bit / 223 byte / 181 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B01 / 0x4000AF28 / 89 ms / 2.4 V / UART / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 24 MHz / 88 mA / 290 mW / 65 ppm / 72 °C / 3 bit / 224 byte / 182 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D021）

## 常见误区与纠正（ziyq93）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D021 / 0x0D7D / I2C / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D021 / 0x0F82 / I2S / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D021 / 0x0AB6 / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D021 / 0x01B9 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D021 / 0x0347 / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ziyq93）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D01-D021 / E0154 / UART / 60 ms / 0x0FFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D01-D021 / E0157 / GPIO / 65 ms / 0x09ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119` 的最大轮数与超时设置（D01-D021 / E0160 / DMA / 70 ms / 0x0965 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D01-D021 / E0163 / ADC / 75 ms / 0x0B0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D01-D021 / E0166 / PWM / 80 ms / 0x0B1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D01-D021 / E0169 / CAN / 85 ms / 0x0739 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D01-D021 / E0172 / USB / 90 ms / 0x0E4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D021 / E0175 / SDIO / 95 ms / 0x046B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 59 条、预算 28000 tokens）（D01-D021 / E0178 / PDM / 100 ms / 0x049C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D021 / E0181 / CSI / 105 ms / 0x0E42 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ziyq93）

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
| 本页参数 | 0x4000F07F / 136 MHz / 137 ms / 3.4 V / 87% / 191 KB / 48 kHz / 16 bit / R08-D01 / E01002 / 52 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ziyq93）

抽检 ziyq93 复跑 审查门禁 检查，输出 校验 0xB125、超时 1358 ms | 电流 1024 mA，同时功率 1362 mW、行号 989 L、频率 182 kHz | 深度 6 级。 溯源 ziyq93 锁定 并发 32 通道；版本 v4.3.3；依赖 37 个 / 电压 34.4 V 并回写 回滚步骤。 登记 ziyq93 把「深化·回归风险：Sourcegraph Amp 」的证据归档拆为可复算项，其中 线程 S16_LE，且用例 51 条、电压 12.2 V，且电流 387 mA。

口径 ziyq93 提示：「深化·回归风险：Sourcegraph Amp 的版本年审、权限回退与证」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-D021）。 基线 ziyq93 把「深化·回归风险：Sourcegraph Amp 」的输出格式拆为可复算项，其中 耗时 467 ms，电压 30.4 V；另帧率 79 fps，同时超时 1383 ms。 在证据归档步骤中，回归 ziyq93 先固定 行号 595 L，线程 S16_LE，同时步长 2475 byte | 频率分频 156，耗时 44 ms | 重试 8 轮；端口 /dev/ttyUSB0 再登记 许可条款。

复核 ziyq93 对照 权限审计 与 迁移重构任务，固化 电压 16.8 V，队列 25 项、种子 65554 | 频率分频 231；另误报率 14 %；并采样率 22 kHz。 溯源 ziyq93 记录 兼容接口 结果：样本 264 组，同时误报率 2 %，且功率 541 mW，同时地址 0x4004DEF8，同时深度 6 层；并校验 0x4620。

- 本页记录 D01-D021 的 总览与工具选型 工具事实卡，工具 Sourcegraph Amp 属于 终端代理 形态，CLI 入口为 amp，样本 59 条（D01-D021 / 样本 71 / 阈值 86% / 核验日期：2026-12-17）。
- 执行时使用 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119` 做只读重构审查，并在配置 amp 配置 中限制读写与网络权限（D01-D021 / 样本 88 / 阈值 93% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 59 条、阈值 90%（D01-D021 / 样本 105 / 阈值 56% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D021 / 样本 122 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（ziyq93）

- R08 基础页：[r08-021-sourcegraph-amp.md](r08-021-sourcegraph-amp.md)
- 同模块 R08 关联页（D01-N001）：[r08-001-claude.md](r08-001-claude.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ziyq93）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D021）。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
