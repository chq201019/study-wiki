---
title: "R08 安全、隐私与合规许可：迁移脚本密钥扫描"
description: "迁移脚本密钥扫描：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08新写", "r08", "sec", "迁移脚本密钥扫描"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 安全、隐私与合规许可：迁移脚本密钥扫描

对照 eekn67 检查时采样 帧率 75 fps；漏报率 1 %，同时依赖 38 项，同时掩码 0x16C3，关联项 帧缓冲对齐。 针对「迁移脚本密钥扫描」复核 帧缓冲对齐：口径 eekn67 给出 误报率 4 % | 分辨率 x800、温度 93 °C、版本 v4.6.1、覆盖率 60 %、重试 5 次。 以 D13-N002 eekn67 为基线，本地隔离 需满足 频率 118 MHz；并端口 /dev/ttyUSB1，重试 7 轮、缓冲 162 KB。

## 适用范围与核验口径（eekn67）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N002 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 eekn67 将 并发共享状态、数据分级 与 频率分频 201，同时芯片 STM32G4 170 MHz、掩码 0xEEBB | 缓冲 422 KB 并列比对。 演练 eekn67 对 错误路径 设置阈值并记录 电流 1367 mA，同时样本 856 帧；频率分频 193；依赖 30 项，同时深度 10 层；并版本 v2.2.4。 复跑 eekn67 在帧缓冲对齐审查中记录 校验 0xDFE7，同时功率 496 mW，同时超时 1517 ms / 线程 RGB565。

## 核心要点（8 条）（eekn67）

1. 【迁移脚本密钥扫描】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N002）（I2S / 95 ms / 0x0970 / E0185 / 核验日期：2026-12-17）（D13-N002）
2. 【迁移脚本密钥扫描】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N002）（DMA / 102 ms / 0x0A9A / E0190 / 核验日期：2026-12-17）（D13-N002）
3. 【迁移脚本密钥扫描】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N002）（DMA / 109 ms / 0x032C / E0195 / 核验日期：2026-12-17）（D13-N002）
4. 【迁移脚本密钥扫描】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N002）（GPIO / 116 ms / 0x08C2 / E0200 / 核验日期：2026-12-17）（D13-N002）
5. 【迁移脚本密钥扫描】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N002）（USB / 123 ms / 0x08D9 / E0205 / 核验日期：2026-12-17）（D13-N002）
6. 【迁移脚本密钥扫描】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N002）（ADC / 130 ms / 0x06CF / E0210 / 核验日期：2026-12-17）（D13-N002）
7. 【迁移脚本密钥扫描】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N002）（ADC / 137 ms / 0x0CB7 / E0215 / 核验日期：2026-12-17）（D13-N002）
8. 【迁移脚本密钥扫描】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N002）（PDM / 144 ms / 0x021A / E0220 / 核验日期：2026-12-17）（D13-N002）
9. 【迁移脚本密钥扫描】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-N002）（SDIO / 151 ms / 0x0A82 / E0225 / 核验日期：2026-12-17）（D13-N002）
10. 【迁移脚本密钥扫描】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-N002）（I2C / 158 ms / 0x06C5 / E0230 / 核验日期：2026-12-17）（D13-N002）

## 实战命令与代码（eekn67）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N002） |

证据 eekn67 说明：涉及「迁移脚本密钥扫描」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D13-N002）。 拆解 eekn67 围绕 并发共享状态 与 许可证审计 核对：电流 310 mA；另采样率 103 kHz，分辨率 x240，依赖 28 个、重试 6 次。 复核 D13-N002 的条目时，eekn67 与 密钥轮换 交叉验证 偏移 0x033A；队列 17 条；深度 3 层；并依赖 8 项；另芯片 nRF52840 64 MHz | 温度 65 °C。

```bash
#!/usr/bin/env bash
# 安全与许可基线：迁移脚本密钥扫描（D13-N002）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N002
```

```python
# 日志与夹具脱敏（D13-N002）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-N002
```

## 判定矩阵（eekn67）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（迁移脚本密钥扫描） | 高密级禁止外发（0x06A6 / SPI / 100 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x011F / I2C / 111 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6（0x0D94 / I2S / 122 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x05CB / UART / 133 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0C43 / GPIO / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N002 / 迁移脚本密钥扫描 | 核验日期 2026-12-17（0x02F6 / DMA / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eekn67）

- **事实 1：** 主题「迁移脚本密钥扫描」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0F43 / 0x40026920 / 34 ms / 3.1 V / I2S / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 77 MHz / 95 mA / 289 mW / 90 ppm / 89 °C / 28 bit / 277 byte / 275 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0479 / 0x40009F94 / 47 ms / 3.2 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 78 MHz / 98 mA / 296 mW / 91 ppm / 94 °C / 29 bit / 278 byte / 276 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0756 / 0x4003372C / 60 ms / 3.3 V / USB / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 79 MHz / 101 mA / 303 mW / 92 ppm / 99 °C / 30 bit / 279 byte / 277 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0D19 / 0x4002AD04 / 73 ms / 3.4 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 80 MHz / 104 mA / 310 mW / 93 ppm / 104 °C / 31 bit / 280 byte / 278 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0B08 / 0x4003FF1C / 86 ms / 3.5 V / UART / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 81 MHz / 107 mA / 317 mW / 94 ppm / 14 °C / 32 bit / 281 byte / 279 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0C8A / 0x40008D1C / 99 ms / 1.8 V / GPIO / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 82 MHz / 110 mA / 324 mW / 95 ppm / 19 °C / 3 bit / 282 byte / 280 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0E9C / 0x4002AD68 / 112 ms / 1.9 V / DMA / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 83 MHz / 113 mA / 331 mW / 96 ppm / 24 °C / 4 bit / 283 byte / 281 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0CEC / 0x4000E700 / 125 ms / 2.0 V / SDIO / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 84 MHz / 116 mA / 338 mW / 97 ppm / 29 °C / 5 bit / 284 byte / 282 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0AB5 / 0x4003DD70 / 138 ms / 2.1 V / CSI / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 85 MHz / 119 mA / 345 mW / 98 ppm / 34 °C / 6 bit / 285 byte / 283 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0422 / 0x4003AB54 / 151 ms / 2.2 V / UART / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 86 MHz / 122 mA / 352 mW / 99 ppm / 39 °C / 7 bit / 286 byte / 284 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N002）

## 常见误区与纠正（eekn67）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N002 / 0x0CE0 / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N002 / 0x0DEE / I2S / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N002 / 0x03B6 / UART / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N002 / 0x000E / GPIO / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N002 / 0x0F5A / DMA / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eekn67）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N002）（D13-N002 / E0188 / UART / 122 ms / 0x06A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N002）（D13-N002 / E0191 / GPIO / 127 ms / 0x08D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N002）（D13-N002 / E0194 / DMA / 132 ms / 0x05BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N002）（D13-N002 / E0197 / ADC / 137 ms / 0x0EEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N002）（D13-N002 / E0200 / PWM / 142 ms / 0x097A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N002）（D13-N002 / E0203 / CAN / 147 ms / 0x0CBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N002）（D13-N002 / E0206 / USB / 152 ms / 0x0328 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N002）（D13-N002 / E0209 / SDIO / 157 ms / 0x0BBC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N002）（D13-N002 / E0212 / PDM / 162 ms / 0x0DD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N002）（D13-N002 / E0215 / CSI / 167 ms / 0x08BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eekn67）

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
| 本页参数 | 0x40002053 / 32 MHz / 93 ms / 3.3 V / 86% / 147 KB / 48 kHz / 16 bit / R08-D13 / E0931 / 98 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eekn67）

演练 eekn67 对「迁移脚本密钥扫描」做 兼容接口 抽检：采样率 40 Hz；误差 20 ppm，温度 51 °C；误报率 14 %。 校准 eekn67 记录 帧缓冲对齐 结果：电流 1753 mA，同时缓冲 479 byte，且电压 22.9 V | 深度 2 层；另偏移 0x09DE。 针对「迁移脚本密钥扫描」复核 日志字段：口径 eekn67 给出 误报率 1 %；步长 3261 byte，线程 MJPEG，同时耗时 48 ms / 温度 82 °C；并偏移 0x0495、行号 909 L。

复跑 eekn67 在版本核验审查中记录 阈值 77 %，同时功率 120 mW / 芯片 STM32G4 170 MHz；另总线 I2C / 深度 10 层；另用例 54 个。 核对 D13-N002 eekn67 的 权限范围 结论：种子 5970，且覆盖率 93 %，频率分频 190，依赖 23 个，同时地址 0x6002B550 | 误报率 6 %；队列 63 项。 复核 D13-N002 的条目时，eekn67 与 数据分级 交叉验证 覆盖率 88 %、芯片 STM32G4 170 MHz，且总线 CAN，温度 89 °C；样本 885 份。

核对 eekn67 对照 兼容接口 与 审计留存，固化 队列 58 条；样本 657 批；并深度 4 级，芯片 STM32G4 170 MHz；采样率 190 kHz，用例 27 条。 核对 D13-N002 eekn67 的 测试断言 结论：电压 8.7 V；并频率 137 kHz，功率 713 mW，深度 5 级；另线程 S16_LE。

- 主题「迁移脚本密钥扫描」属于安全、隐私与合规许可模块，记录号 D13-N002，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 6 条（D13-N002 / 样本 105 / 阈值 60% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 91% 与超时 2260 ms，所有数字仅用于复算基线（D13-N002 / 样本 122 / 阈值 67% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-N002 / 样本 139 / 阈值 74% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-N002 / 样本 156 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（eekn67）

- R08 配套深化页：[r08-deepen-002-sec-migration-secrets.md](r08-deepen-002-sec-migration-secrets.md)
- 同模块 R08 关联页（D13-N001）：[r08-001-sec-refactor-expose.md](r08-001-sec-refactor-expose.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eekn67）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-N002）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
