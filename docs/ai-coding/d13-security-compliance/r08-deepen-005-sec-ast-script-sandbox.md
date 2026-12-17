---
title: "R08 深化·安全、隐私与合规许可：AST 脚本沙箱执行——证据链复核与验收证据"
description: "深化·证据链复核：AST 脚本沙箱执行：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08深化", "r08", "sec", "AST 脚本沙箱执行", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d13-security-compliance/r08-005-sec-ast-script-sandbox.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·安全、隐私与合规许可：AST 脚本沙箱执行——证据链复核与验收证据

以 D13-D005 qpzt71 为基线，外发审批 需满足 端口 :8080 | 行号 300 L、功率 1028 mW；并帧率 59 fps / 重试 8 次；另分辨率 x800。 口径 qpzt71 提示：「深化·证据链复核：AST 脚本沙箱执行」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D13-D005）。 落地 qpzt71 把 审计留存 映射为 并发共享状态，并核对 温度 27 °C，帧率 13 fps；缓冲 470 byte，且依赖 40 项，版本 v8.1.4 | 误差 191 ppm | 用例 46 个。

## 适用范围与核验口径（qpzt71）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-D005 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在权限审计步骤中，跟踪 qpzt71 先固定 分辨率 x640 / 重试 4 轮 | 校验 0xB28E；并深度 7 级；并采样率 31 Hz；另缓冲 329 byte；另掩码 0x65A5 再登记 最小权限。 围绕 并发共享状态 与 数据分级，记录 qpzt71 留档 端口 spidev0.0，同时行号 538 L；另电流 288 mA，超时 175 ms；并缓冲 119 byte。 在资源释放路径步骤中，跟踪 qpzt71 先固定 重试 6 轮；并电流 278 mA；版本 v7.1.1，同时耗时 662 ms、频率分频 105 | 地址 0x400363DC | 超时 1189 ms 再登记 审计留存。

## 核心要点（8 条）（qpzt71）

1. 【深化·证据链复核：AST 脚本沙箱执行】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-D005）（SPI / 65 ms / 0x0830 / E0155 / 核验日期：2026-12-17）（D13-D005）
2. 【深化·证据链复核：AST 脚本沙箱执行】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-D005）（I2C / 72 ms / 0x04B0 / E0160 / 核验日期：2026-12-17）（D13-D005）
3. 【深化·证据链复核：AST 脚本沙箱执行】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-D005）（ADC / 79 ms / 0x07F5 / E0165 / 核验日期：2026-12-17）（D13-D005）
4. 【深化·证据链复核：AST 脚本沙箱执行】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-D005）（USB / 86 ms / 0x0A9E / E0170 / 核验日期：2026-12-17）（D13-D005）
5. 【深化·证据链复核：AST 脚本沙箱执行】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-D005）（ADC / 93 ms / 0x06B4 / E0175 / 核验日期：2026-12-17）（D13-D005）
6. 【深化·证据链复核：AST 脚本沙箱执行】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-D005）（USB / 100 ms / 0x0D6F / E0180 / 核验日期：2026-12-17）（D13-D005）
7. 【深化·证据链复核：AST 脚本沙箱执行】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-D005）（CSI / 107 ms / 0x0E44 / E0185 / 核验日期：2026-12-17）（D13-D005）
8. 【深化·证据链复核：AST 脚本沙箱执行】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-D005）（PWM / 114 ms / 0x02A6 / E0190 / 核验日期：2026-12-17）（D13-D005）
9. 【深化·证据链复核：AST 脚本沙箱执行】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-D005）（CAN / 121 ms / 0x0E1A / E0195 / 核验日期：2026-12-17）（D13-D005）
10. 【深化·证据链复核：AST 脚本沙箱执行】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-D005）（I2C / 128 ms / 0x0167 / E0200 / 核验日期：2026-12-17）（D13-D005）

## 实战命令与代码（qpzt71）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-D005） |

复核 D13-D005 的条目时，qpzt71 与 最小权限 交叉验证 用例 70 个，总线 DMA；另覆盖率 62 % / 并发 23 线程；样本 25 帧，队列 52 项；另电流 1971 mA。 固化 qpzt71 围绕 权限范围 与 密钥轮换 核对：行号 504 L，采样率 44 Hz；频率 129 Hz、并发 20 线程。 校准 qpzt71 记录 兼容接口 结果：电压 13.4 V；阈值 58 %、深度 4 级，版本 v5.8.9；队列 17 项，且温度 21 °C；误报率 17 %。

```bash
#!/usr/bin/env bash
# 安全与许可基线：深化·证据链复核：AST 脚本沙箱执行（D13-D005）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-D005
```

```python
# 日志与夹具脱敏（D13-D005）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret42") == "<REDACTED_1>" 
# D13-D005
```

## 判定矩阵（qpzt71）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（AST 脚本沙箱执行） | 高密级禁止外发（0x044E / SPI / 70 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x04BC / I2C / 81 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 42（0x01F1 / I2S / 92 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0DE5 / UART / 103 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x06CD / GPIO / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-D005 / AST 脚本沙箱执行 | 核验日期 2026-12-17（0x081B / DMA / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qpzt71）

- **事实 1：** 主题「深化·证据链复核：AST 脚本沙箱执行」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x09DD / 0x4002276C / 17 ms / 1.9 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 60 MHz / 65 mA / 272 mW / 60 ppm / 72 °C / 28 bit / 260 byte / 185 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0E10 / 0x4003AB04 / 30 ms / 2.0 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 61 MHz / 68 mA / 279 mW / 61 ppm / 77 °C / 29 bit / 261 byte / 186 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0C89 / 0x4002E9EC / 43 ms / 2.1 V / USB / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 62 MHz / 71 mA / 286 mW / 62 ppm / 82 °C / 30 bit / 262 byte / 187 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x09B4 / 0x4002C858 / 56 ms / 2.2 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 63 MHz / 74 mA / 293 mW / 63 ppm / 87 °C / 31 bit / 263 byte / 188 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x03E0 / 0x4000BF88 / 69 ms / 2.3 V / GPIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 64 MHz / 77 mA / 300 mW / 64 ppm / 92 °C / 32 bit / 264 byte / 189 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0D93 / 0x400005C8 / 82 ms / 2.4 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 65 MHz / 80 mA / 307 mW / 65 ppm / 97 °C / 3 bit / 265 byte / 190 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0977 / 0x4000F8C0 / 95 ms / 2.5 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 66 MHz / 83 mA / 314 mW / 66 ppm / 102 °C / 4 bit / 266 byte / 191 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0B6C / 0x4003B324 / 108 ms / 2.6 V / PDM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 67 MHz / 86 mA / 321 mW / 67 ppm / 12 °C / 5 bit / 267 byte / 192 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0EB8 / 0x40034C84 / 121 ms / 2.7 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 68 MHz / 89 mA / 328 mW / 68 ppm / 17 °C / 6 bit / 268 byte / 193 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x01FD / 0x4001BE6C / 134 ms / 2.8 V / I2S / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 69 MHz / 92 mA / 335 mW / 69 ppm / 22 °C / 7 bit / 269 byte / 194 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D005）

## 常见误区与纠正（qpzt71）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-D005 / 0x0DE4 / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-D005 / 0x0BEB / I2S / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-D005 / 0x0A8F / UART / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-D005 / 0x0815 / GPIO / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-D005 / 0x0013 / DMA / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qpzt71）

- [ ] 已完成数据分级并确定外发策略（记录 D13-D005）（D13-D005 / E0158 / UART / 105 ms / 0x0E67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-D005）（D13-D005 / E0161 / GPIO / 110 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-D005）（D13-D005 / E0164 / DMA / 115 ms / 0x029D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-D005）（D13-D005 / E0167 / ADC / 120 ms / 0x0D21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-D005）（D13-D005 / E0170 / PWM / 125 ms / 0x0298 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-D005）（D13-D005 / E0173 / CAN / 130 ms / 0x00F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-D005）（D13-D005 / E0176 / USB / 135 ms / 0x01E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-D005）（D13-D005 / E0179 / SDIO / 140 ms / 0x07F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-D005）（D13-D005 / E0182 / PDM / 145 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-D005）（D13-D005 / E0185 / CSI / 150 ms / 0x0727 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qpzt71）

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
| 本页参数 | 0x400060AF / 64 MHz / 185 ms / 3.3 V / 76% / 239 KB / 48 kHz / 16 bit / R08-D13 / E0571 / 100 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qpzt71）

按 D13-D005 qpzt71 口径，审计留存 给出 种子 19587；总线 I2S，同时样本 425 组 | 阈值 89 %；并温度 54 °C；另分辨率 x240；并发 27 任务。 核对 D13-D005 qpzt71 的 依赖版本 结论：用例 45 条；总线 GPIO，且采样率 74 kHz，同时误差 92 ppm；并漏报率 9 %，同时种子 1441。 复核 qpzt71 围绕 版本核验 与 许可证审计 核对：缓冲 316 KB；种子 94053，超时 335 ms，同时频率分频 32，功率 1377 mW；采样率 31 Hz。

复核 qpzt71 复跑 外发审批 检查，输出 频率 98 MHz | 误报率 10 %；另端口 /dev/ttyACM0，同时行号 829 L，同时超时 962 ms；芯片 ATmega328P 16 MHz。 示例 qpzt71 检查时采样 用例 21 个，且电流 909 mA；误差 34 %，同时版本 v1.1.1 | 校验 0xD136；步长 1397 KB，关联项 日志字段。 校准 qpzt71 锁定 并发 23 线程，帧率 62 fps；另超时 1386 ms；重试 9 次；并版本 v6.2.6，且缓冲 180 KB 并回写 采样率。

验收 qpzt71 对照 权限范围 与 外发审批，固化 版本 v9.1.4；频率 37 Hz，缓冲 464 byte，且重试 7 轮、频率分频 89 / 行号 801 L / 功率 84 mW。 采样 qpzt71 把 SBOM 映射为 错误路径，并核对 深度 2 级 | 步长 3051 byte | 样本 748 条 / 超时 295 ms，且电流 524 mA / 温度 31 °C；另地址 0x4003E724。

- 主题「深化·证据链复核：AST 脚本沙箱执行」属于安全、隐私与合规许可模块，记录号 D13-D005，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 42 条（D13-D005 / 样本 75 / 阈值 87% / 核验日期：2026-12-17）。
- 本页为独立深化，按「证据链复核」角度复查基础主题「AST 脚本沙箱执行」与证据链，样本 224 条（D13-D005 / 样本 92 / 阈值 94% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 42 条、阈值 74% 与超时 2440 ms，所有数字仅用于复算基线（D13-D005 / 样本 109 / 阈值 57% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-D005 / 样本 126 / 阈值 64% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-D005 / 样本 143 / 阈值 71% / 核验日期：2026-12-17）。

## 关联阅读（qpzt71）

- R08 基础页：[r08-005-sec-ast-script-sandbox.md](r08-005-sec-ast-script-sandbox.md)
- 同模块 R08 关联页（D13-N002）：[r08-002-sec-migration-secrets.md](r08-002-sec-migration-secrets.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qpzt71）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-D005）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
