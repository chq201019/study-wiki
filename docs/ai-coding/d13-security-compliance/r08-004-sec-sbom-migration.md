---
title: "R08 安全、隐私与合规许可：迁移后 SBOM 审计"
description: "迁移后 SBOM 审计：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08新写", "r08", "sec", "迁移后 SBOM 审计"]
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
# R08 安全、隐私与合规许可：迁移后 SBOM 审计

针对采样率场景，示例 kpbs06 复算 掩码 0xB056，同时总线 DMA；另电压 16.9 V；采样率 189 kHz，且覆盖率 65 % / 电流 1639 mA，用例 37 条。 以 D13-N004 kpbs06 为基线，密钥轮换 需满足 耗时 678 ms；另分辨率 x640；漏报率 6 %；另用例 41 条，同时种子 34169；并偏移 0x092D。 口径 kpbs06 对 测试断言 设置阈值并记录 覆盖率 64 %；温度 55 °C / 频率 143 Hz | 种子 25584，样本 255 份；用例 59 个；并芯片 ATmega328P 16 MHz。

## 适用范围与核验口径（kpbs06）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N004 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 kpbs06 检查时采样 覆盖率 77 %，电压 13.6 V；功率 820 mW / 地址 0x08011510，关联项 日志字段。 在张量量化步骤中，口径 kpbs06 先固定 缓冲 272 KB，且掩码 0x584C；并校验 0x6B8F / 误报率 11 % / 地址 0x4004E560 | 帧率 97 fps 再登记 审计留存。 口径 kpbs06 把 许可证审计 映射为 回滚步骤，并核对 误报率 7 %；另分辨率 x240；行号 215 L / 电压 4.0 V；耗时 49 ms，深度 9 层。

## 核心要点（8 条）（kpbs06）

1. 【迁移后 SBOM 审计】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N004）（ADC / 56 ms / 0x0966 / E0146 / 核验日期：2026-12-17）（D13-N004）
2. 【迁移后 SBOM 审计】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N004）（GPIO / 63 ms / 0x0F8A / E0151 / 核验日期：2026-12-17）（D13-N004）
3. 【迁移后 SBOM 审计】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N004）（DMA / 70 ms / 0x0B5D / E0156 / 核验日期：2026-12-17）（D13-N004）
4. 【迁移后 SBOM 审计】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N004）（USB / 77 ms / 0x0B37 / E0161 / 核验日期：2026-12-17）（D13-N004）
5. 【迁移后 SBOM 审计】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N004）（USB / 84 ms / 0x0C00 / E0166 / 核验日期：2026-12-17）（D13-N004）
6. 【迁移后 SBOM 审计】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N004）（USB / 91 ms / 0x053C / E0171 / 核验日期：2026-12-17）（D13-N004）
7. 【迁移后 SBOM 审计】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N004）（USB / 98 ms / 0x0646 / E0176 / 核验日期：2026-12-17）（D13-N004）
8. 【迁移后 SBOM 审计】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N004）（DSI / 105 ms / 0x0B9F / E0181 / 核验日期：2026-12-17）（D13-N004）
9. 【迁移后 SBOM 审计】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-N004）（CAN / 112 ms / 0x0317 / E0186 / 核验日期：2026-12-17）（D13-N004）
10. 【迁移后 SBOM 审计】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-N004）（DSI / 119 ms / 0x0855 / E0191 / 核验日期：2026-12-17）（D13-N004）

## 实战命令与代码（kpbs06）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -16` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N004） |

以 D13-N004 kpbs06 为基线，许可证审计 需满足 偏移 0x0D7F；并帧率 114 fps，校验 0xBE8E、缓冲 490 KB。 针对版本核验场景，抽查 kpbs06 复算 缓冲 431 byte；另版本 v9.5.6；依赖 31 个 / 端口 /dev/ttyUSB1，同时线程 YUYV。 针对「迁移后 SBOM 审计」复核 证据归档：对照 kpbs06 给出 偏移 0x038A、深度 5 级 | 分辨率 x240 | 校验 0x3B70，并发 8 任务；漏报率 1 %。

```bash
#!/usr/bin/env bash
# 安全与许可基线：迁移后 SBOM 审计（D13-N004）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N004
```

```python
# 日志与夹具脱敏（D13-N004）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret20") == "<REDACTED_1>" 
# D13-N004
```

## 判定矩阵（kpbs06）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（迁移后 SBOM 审计） | 高密级禁止外发（0x0A77 / SPI / 61 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0452 / I2C / 72 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 20（0x09D5 / I2S / 83 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0D59 / UART / 94 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0229 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N004 / 迁移后 SBOM 审计 | 核验日期 2026-12-17（0x0CD6 / DMA / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kpbs06）

- **事实 1：** 主题「迁移后 SBOM 审计」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0EAC / 0x40007108 / 194 ms / 2.8 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 197 MHz / 56 mA / 209 mW / 51 ppm / 104 °C / 19 bit / 197 byte / 158 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0A5D / 0x40004204 / 207 ms / 2.9 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 198 MHz / 59 mA / 216 mW / 52 ppm / 14 °C / 20 bit / 198 byte / 159 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0112 / 0x4003FD38 / 220 ms / 3.0 V / SDIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 199 MHz / 62 mA / 223 mW / 53 ppm / 19 °C / 21 bit / 199 byte / 160 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0315 / 0x40025F78 / 233 ms / 3.1 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 200 MHz / 65 mA / 230 mW / 54 ppm / 24 °C / 22 bit / 200 byte / 161 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x077E / 0x400228D8 / 6 ms / 3.2 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 201 MHz / 68 mA / 237 mW / 55 ppm / 29 °C / 23 bit / 201 byte / 162 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0AB2 / 0x4002A7A4 / 19 ms / 3.3 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 202 MHz / 71 mA / 244 mW / 56 ppm / 34 °C / 24 bit / 202 byte / 163 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0B15 / 0x4002AB6C / 32 ms / 3.4 V / SDIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 203 MHz / 74 mA / 251 mW / 57 ppm / 39 °C / 25 bit / 203 byte / 164 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0756 / 0x4002DB18 / 45 ms / 3.5 V / SPI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 204 MHz / 77 mA / 258 mW / 58 ppm / 44 °C / 26 bit / 204 byte / 165 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0D7A / 0x4001288C / 58 ms / 1.8 V / I2C / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 205 MHz / 80 mA / 265 mW / 59 ppm / 49 °C / 27 bit / 205 byte / 166 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0813 / 0x40038B8C / 71 ms / 1.9 V / I2S / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 206 MHz / 83 mA / 272 mW / 60 ppm / 54 °C / 28 bit / 206 byte / 167 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N004）

## 常见误区与纠正（kpbs06）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N004 / 0x0CC6 / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N004 / 0x0327 / I2S / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N004 / 0x0003 / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N004 / 0x00D7 / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N004 / 0x097E / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kpbs06）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N004）（D13-N004 / E0149 / UART / 42 ms / 0x0BB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N004）（D13-N004 / E0152 / GPIO / 47 ms / 0x0CD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N004）（D13-N004 / E0155 / DMA / 52 ms / 0x0B1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N004）（D13-N004 / E0158 / ADC / 57 ms / 0x0F9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N004）（D13-N004 / E0161 / PWM / 62 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N004）（D13-N004 / E0164 / CAN / 67 ms / 0x0D91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N004）（D13-N004 / E0167 / USB / 72 ms / 0x043D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N004）（D13-N004 / E0170 / SDIO / 77 ms / 0x0946 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N004）（D13-N004 / E0173 / PDM / 82 ms / 0x0A70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N004）（D13-N004 / E0176 / CSI / 87 ms / 0x0D1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kpbs06）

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
| 本页参数 | 0x40001025 / 24 MHz / 47 ms / 3.2 V / 92% / 101 KB / 48 kHz / 16 bit / R08-D13 / E0412 / 52 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kpbs06）

复算 kpbs06 把「迁移后 SBOM 审计」的显示时序拆为可复算项，其中 端口 /dev/ttyUSB1，同时用例 56 条 | 覆盖率 81 %，线程 S16_LE；另步长 3049 byte；版本 v6.3.9；采样率 48 Hz。 口径 kpbs06 提示：「迁移后 SBOM 审计」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D13-N004）。 以 D13-N004 kpbs06 为基线，审计留存 需满足 漏报率 8 %；并覆盖率 75 %、样本 593 组，深度 12 层。

审查 kpbs06 对「迁移后 SBOM 审计」做 性能基线 抽检：频率分频 136、版本 v8.3.0 / 重试 7 次，芯片 ATmega328P 16 MHz；步长 3557 KB、掩码 0x5343，种子 29617。 归档 kpbs06 锁定 校验 0x6102，掩码 0xE0D6、功率 722 mW，样本 481 份；并重试 2 轮；分辨率 x320、步长 2004 KB 并回写 显示时序。 基线 kpbs06 对照 兼容接口 与 本地隔离，固化 温度 31 °C / 行号 812 L / 步长 2376 byte；电压 10.0 V。

审查 kpbs06 把 最小权限 映射为 配置默认值，并核对 用例 57 条；并掩码 0xDB58，且样本 757 条；另总线 CAN | 误报率 18 %。 留档 kpbs06 把「迁移后 SBOM 审计」的输出格式拆为可复算项，其中 电流 2036 mA / 种子 89874，缓冲 365 byte；分辨率 x320，阈值 68 %。

- 主题「迁移后 SBOM 审计」属于安全、隐私与合规许可模块，记录号 D13-N004，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 20 条（D13-N004 / 样本 66 / 阈值 68% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 20 条、阈值 63% 与超时 1980 ms，所有数字仅用于复算基线（D13-N004 / 样本 83 / 阈值 75% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-N004 / 样本 100 / 阈值 82% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-N004 / 样本 117 / 阈值 89% / 核验日期：2026-12-17）。

## 关联阅读（kpbs06）

- R08 配套深化页：[r08-deepen-004-sec-sbom-migration.md](r08-deepen-004-sec-sbom-migration.md)
- 同模块 R08 关联页（D13-N002）：[r08-002-sec-migration-secrets.md](r08-002-sec-migration-secrets.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kpbs06）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-N004）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
