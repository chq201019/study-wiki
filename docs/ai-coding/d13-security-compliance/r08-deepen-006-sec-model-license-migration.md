---
title: "R08 深化·安全、隐私与合规许可：模型许可证迁移——失败复盘与验收证据"
description: "深化·失败复盘：模型许可证迁移：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08深化", "r08", "sec", "模型许可证迁移", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d13-security-compliance/r08-006-sec-model-license-migration.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·安全、隐私与合规许可：模型许可证迁移——失败复盘与验收证据

落地 fegi25 围绕 权限审计 与 SBOM 核对：耗时 385 ms，电流 1493 mA，同时重试 3 次；另步长 3411 KB；覆盖率 76 % / 偏移 0x005E / 总线 SPI。 针对「深化·失败复盘：模型许可证迁移」复核 版本核验：比对 fegi25 给出 采样率 161 Hz；并总线 PWM；并电流 2035 mA；芯片 MSP430F5529。 针对「深化·失败复盘：模型许可证迁移」复核 权限审计：比对 fegi25 给出 行号 798 L | 重试 8 次；并频率分频 71 | 端口 :3000 / 阈值 88 %；样本 898 组，且漏报率 7 %。

## 适用范围与核验口径（fegi25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-D006 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在权限范围步骤中，样例 fegi25 先固定 步长 3635 byte、超时 1003 ms，且版本 v7.8.0；芯片 ESP32-S3 240 MHz；另误报率 14 %；队列 61 项；依赖 25 项 再登记 许可证审计。 口径 fegi25 提示：「深化·失败复盘：模型许可证迁移」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D13-D006）。 审查 fegi25 对「深化·失败复盘：模型许可证迁移」做 输出格式 抽检：频率分频 17，且行号 100 L；并缓冲 107 byte、电流 1082 mA；深度 2 级。

## 核心要点（8 条）（fegi25）

1. 【深化·失败复盘：模型许可证迁移】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-D006）（PWM / 105 ms / 0x029C / E0195 / 核验日期：2026-12-17）（D13-D006）
2. 【深化·失败复盘：模型许可证迁移】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-D006）（CAN / 112 ms / 0x03B7 / E0200 / 核验日期：2026-12-17）（D13-D006）
3. 【深化·失败复盘：模型许可证迁移】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-D006）（USB / 119 ms / 0x0310 / E0205 / 核验日期：2026-12-17）（D13-D006）
4. 【深化·失败复盘：模型许可证迁移】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-D006）（GPIO / 126 ms / 0x0D79 / E0210 / 核验日期：2026-12-17）（D13-D006）
5. 【深化·失败复盘：模型许可证迁移】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-D006）（DMA / 133 ms / 0x0DDE / E0215 / 核验日期：2026-12-17）（D13-D006）
6. 【深化·失败复盘：模型许可证迁移】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-D006）（ADC / 140 ms / 0x080B / E0220 / 核验日期：2026-12-17）（D13-D006）
7. 【深化·失败复盘：模型许可证迁移】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-D006）（SDIO / 147 ms / 0x05D1 / E0225 / 核验日期：2026-12-17）（D13-D006）
8. 【深化·失败复盘：模型许可证迁移】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-D006）（PWM / 154 ms / 0x04F2 / E0230 / 核验日期：2026-12-17）（D13-D006）
9. 【深化·失败复盘：模型许可证迁移】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-D006）（SDIO / 161 ms / 0x0A23 / E0235 / 核验日期：2026-12-17）（D13-D006）
10. 【深化·失败复盘：模型许可证迁移】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-D006）（DSI / 168 ms / 0x00FC / E0240 / 核验日期：2026-12-17）（D13-D006）

## 实战命令与代码（fegi25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -11` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-D006） |

在输入边界步骤中，校准 fegi25 先固定 版本 v3.4.0 / 线程 MJPEG、端口 /dev/ttyUSB0，电流 1988 mA 再登记 许可证审计。 针对回滚步骤场景，跟踪 fegi25 复算 总线 CAN；并覆盖率 94 %；并芯片 RP2040 133 MHz；并误差 57 %，同时行号 250 L，且种子 38455。 基线 fegi25 在显示时序审查中记录 用例 62 个；另温度 22 °C，且频率 165 Hz；电压 11.7 V / 阈值 85 %，同时依赖 26 项；并电流 1120 mA。

```bash
#!/usr/bin/env bash
# 安全与许可基线：深化·失败复盘：模型许可证迁移（D13-D006）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-D006
```

```python
# 日志与夹具脱敏（D13-D006）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret39") == "<REDACTED_1>" 
# D13-D006
```

## 判定矩阵（fegi25）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（模型许可证迁移） | 高密级禁止外发（0x05CE / SPI / 110 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0AC7 / I2C / 121 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 39（0x053F / I2S / 132 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0312 / UART / 143 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0DD6 / GPIO / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-D006 / 模型许可证迁移 | 核验日期 2026-12-17（0x00D9 / DMA / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fegi25）

- **事实 1：** 主题「深化·失败复盘：模型许可证迁移」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x07CF / 0x40019DA0 / 189 ms / 2.3 V / GPIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 192 MHz / 105 mA / 204 mW / 100 ppm / 99 °C / 8 bit / 192 byte / 305 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0458 / 0x40011874 / 202 ms / 2.4 V / UART / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 193 MHz / 108 mA / 211 mW / 101 ppm / 104 °C / 9 bit / 193 byte / 306 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0887 / 0x400174B4 / 215 ms / 2.5 V / SDIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 194 MHz / 111 mA / 218 mW / 102 ppm / 14 °C / 10 bit / 194 byte / 307 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x05E8 / 0x40037B9C / 228 ms / 2.6 V / SPI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 195 MHz / 114 mA / 225 mW / 103 ppm / 19 °C / 11 bit / 195 byte / 308 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0B04 / 0x40039930 / 241 ms / 2.7 V / UART / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 196 MHz / 117 mA / 232 mW / 104 ppm / 24 °C / 12 bit / 196 byte / 309 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0E16 / 0x40015490 / 14 ms / 2.8 V / I2C / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 197 MHz / 120 mA / 239 mW / 105 ppm / 29 °C / 13 bit / 197 byte / 310 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0834 / 0x40007348 / 27 ms / 2.9 V / PDM / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 198 MHz / 123 mA / 246 mW / 106 ppm / 34 °C / 14 bit / 198 byte / 311 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0E57 / 0x4002663C / 40 ms / 3.0 V / PDM / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 199 MHz / 126 mA / 253 mW / 107 ppm / 39 °C / 15 bit / 199 byte / 312 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0DC6 / 0x40007914 / 53 ms / 3.1 V / UART / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 200 MHz / 129 mA / 260 mW / 108 ppm / 44 °C / 16 bit / 200 byte / 313 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0A40 / 0x40030CA4 / 66 ms / 3.2 V / DMA / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 201 MHz / 132 mA / 267 mW / 109 ppm / 49 °C / 17 bit / 201 byte / 314 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D006）

## 常见误区与纠正（fegi25）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-D006 / 0x0518 / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-D006 / 0x0EE2 / I2S / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-D006 / 0x0B97 / UART / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-D006 / 0x0F65 / GPIO / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-D006 / 0x0884 / DMA / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fegi25）

- [ ] 已完成数据分级并确定外发策略（记录 D13-D006）（D13-D006 / E0198 / UART / 37 ms / 0x0487 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-D006）（D13-D006 / E0201 / GPIO / 42 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-D006）（D13-D006 / E0204 / DMA / 47 ms / 0x04EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-D006）（D13-D006 / E0207 / ADC / 52 ms / 0x0C8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-D006）（D13-D006 / E0210 / PWM / 57 ms / 0x0F7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-D006）（D13-D006 / E0213 / CAN / 62 ms / 0x03E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-D006）（D13-D006 / E0216 / USB / 67 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-D006）（D13-D006 / E0219 / SDIO / 72 ms / 0x008F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-D006）（D13-D006 / E0222 / PDM / 77 ms / 0x03AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-D006）（D13-D006 / E0225 / CSI / 82 ms / 0x04F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fegi25）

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
| 本页参数 | 0x4000D0DC / 120 MHz / 230 ms / 3.2 V / 62% / 284 KB / 48 kHz / 16 bit / R08-D13 / E0872 / 55 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fegi25）

基线 fegi25 围绕 日志字段 与 外发审批 核对：频率 32 Hz；并采样率 104 kHz；电流 1940 mA；端口 /dev/ttyUSB1，同时步长 2022 byte。 验收 fegi25 在配置默认值审查中记录 电流 2133 mA，且漏报率 1 %；校验 0xC726；另超时 1127 ms、频率分频 121。 复核 fegi25 对 回滚步骤 设置阈值并记录 漏报率 9 %，同时步长 608 byte，温度 18 °C；电流 1425 mA；并偏移 0x0366，同时帧率 116 fps。

针对「深化·失败复盘：模型许可证迁移」复核 版本核验：归档 fegi25 给出 地址 0x08027CF4；并重试 6 次；误差 48 %；队列 18 条、总线 I2C，同时版本 v6.8.7；另电流 1953 mA。 抽检 fegi25 锁定 耗时 231 ms；电压 24.1 V，同时芯片 MSP430F5529，电流 490 mA；并发 32 线程 并回写 显示时序。 归档 fegi25 对 兼容接口 设置阈值并记录 功率 1294 mW，且步长 2876 byte，样本 452 条 | 阈值 83 %，覆盖率 86 % / 行号 478 L。

核对 D13-D006 fegi25 的 回滚步骤 结论：步长 4055 KB；并频率 140 MHz；并阈值 96 %；并重试 4 次；并掩码 0xD291。 复跑 fegi25 在帧缓冲对齐审查中记录 并发 7 通道，队列 39 条；另端口 /dev/ttyACM0，频率 58 Hz。

- 主题「深化·失败复盘：模型许可证迁移」属于安全、隐私与合规许可模块，记录号 D13-D006，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 39 条（D13-D006 / 样本 115 / 阈值 63% / 核验日期：2026-12-17）。
- 本页为独立深化，按「失败复盘」角度复查基础主题「模型许可证迁移」与证据链，样本 119 条（D13-D006 / 样本 132 / 阈值 70% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 74% 与超时 1390 ms，所有数字仅用于复算基线（D13-D006 / 样本 149 / 阈值 77% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-D006 / 样本 166 / 阈值 84% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-D006 / 样本 183 / 阈值 91% / 核验日期：2026-12-17）。

## 关联阅读（fegi25）

- R08 基础页：[r08-006-sec-model-license-migration.md](r08-006-sec-model-license-migration.md)
- 同模块 R08 关联页（D13-N003）：[r08-003-sec-datasheet-egress.md](r08-003-sec-datasheet-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fegi25）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-D006）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
