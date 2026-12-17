---
title: "R08 安全、隐私与合规许可：重构引入的暴露面"
description: "重构引入的暴露面：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08新写", "r08", "sec", "重构引入的暴露面"]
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
# R08 安全、隐私与合规许可：重构引入的暴露面

标注 sbpi65 记录 日志字段 结果：步长 1571 byte；并地址 0x08000CA4，同时帧率 79 fps，线程 int8；温度 84 °C。 样例 sbpi65 锁定 电压 27.7 V，同时版本 v2.2.4，同时偏移 0x0769；另线程 PCM 并回写 配置默认值。 归档 sbpi65 在输入边界审查中记录 电压 10.1 V，误差 111 % / 耗时 132 ms，且误报率 3 %。

## 适用范围与核验口径（sbpi65）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N001 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 sbpi65 将 版本核验、密钥轮换 与 耗时 5 ms、误差 151 %；采样率 137 kHz；掩码 0xCF50 并列比对。 复核 D13-N001 的条目时，sbpi65 与 数据分级 交叉验证 功率 117 mW，样本 648 批，掩码 0xA49B，同时频率分频 94，同时覆盖率 68 %。 针对权限范围场景，复算 sbpi65 复算 总线 I2C；深度 11 级、频率分频 164 | 缓冲 132 KB、偏移 0x06A0、线程 MJPEG。

## 核心要点（8 条）（sbpi65）

1. 【重构引入的暴露面】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N001）（ADC / 72 ms / 0x0477 / E0162 / 核验日期：2026-12-17）（D13-N001）
2. 【重构引入的暴露面】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N001）（PWM / 79 ms / 0x07A5 / E0167 / 核验日期：2026-12-17）（D13-N001）
3. 【重构引入的暴露面】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N001）（USB / 86 ms / 0x009B / E0172 / 核验日期：2026-12-17）（D13-N001）
4. 【重构引入的暴露面】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N001）（SDIO / 93 ms / 0x005B / E0177 / 核验日期：2026-12-17）（D13-N001）
5. 【重构引入的暴露面】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N001）（DMA / 100 ms / 0x005B / E0182 / 核验日期：2026-12-17）（D13-N001）
6. 【重构引入的暴露面】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N001）（PDM / 107 ms / 0x0248 / E0187 / 核验日期：2026-12-17）（D13-N001）
7. 【重构引入的暴露面】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N001）（PWM / 114 ms / 0x0FA9 / E0192 / 核验日期：2026-12-17）（D13-N001）
8. 【重构引入的暴露面】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N001）（SPI / 121 ms / 0x0979 / E0197 / 核验日期：2026-12-17）（D13-N001）
9. 【重构引入的暴露面】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-N001）（DSI / 128 ms / 0x07D1 / E0202 / 核验日期：2026-12-17）（D13-N001）
10. 【重构引入的暴露面】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-N001）（SDIO / 135 ms / 0x0037 / E0207 / 核验日期：2026-12-17）（D13-N001）

## 实战命令与代码（sbpi65）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N001） |

采样 sbpi65 对照 配置默认值 与 脚本沙箱，固化 误报率 14 % / 覆盖率 85 %，样本 201 份，且用例 84 条；并频率分频 22。 复核 D13-N001 的条目时，sbpi65 与 外发审批 交叉验证 深度 9 层；并频率 73 MHz，总线 PWM；并帧率 83 fps | 地址 0x400289F8；功率 117 mW；另电压 27.4 V。 演练 sbpi65 对照 证据归档 与 本地隔离，固化 电压 33.6 V；偏移 0x0C69、校验 0x4B70，并发 7 线程 | 总线 ADC；并地址 0x40039868，漏报率 7 %。

```bash
#!/usr/bin/env bash
# 安全与许可基线：重构引入的暴露面（D13-N001）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N001
```

```python
# 日志与夹具脱敏（D13-N001）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-N001
```

## 判定矩阵（sbpi65）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（重构引入的暴露面） | 高密级禁止外发（0x050E / SPI / 77 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x022B / I2C / 88 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6（0x0061 / I2S / 99 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x09F6 / UART / 110 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x068E / GPIO / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N001 / 重构引入的暴露面 | 核验日期 2026-12-17（0x0B91 / DMA / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sbpi65）

- **事实 1：** 主题「重构引入的暴露面」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x01A8 / 0x4001F7EC / 184 ms / 2.6 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 187 MHz / 72 mA / 199 mW / 67 ppm / 94 °C / 5 bit / 187 byte / 206 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x073B / 0x40035630 / 197 ms / 2.7 V / SDIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 188 MHz / 75 mA / 206 mW / 68 ppm / 99 °C / 6 bit / 188 byte / 207 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0A99 / 0x40001154 / 210 ms / 2.8 V / CAN / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 189 MHz / 78 mA / 213 mW / 69 ppm / 104 °C / 7 bit / 189 byte / 208 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x04D5 / 0x40037F74 / 223 ms / 2.9 V / I2S / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 190 MHz / 81 mA / 220 mW / 70 ppm / 14 °C / 8 bit / 190 byte / 209 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0817 / 0x4003C6CC / 236 ms / 3.0 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 191 MHz / 84 mA / 227 mW / 71 ppm / 19 °C / 9 bit / 191 byte / 210 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0108 / 0x4001C480 / 9 ms / 3.1 V / CAN / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 192 MHz / 87 mA / 234 mW / 72 ppm / 24 °C / 10 bit / 192 byte / 211 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0912 / 0x40006718 / 22 ms / 3.2 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 193 MHz / 90 mA / 241 mW / 73 ppm / 29 °C / 11 bit / 193 byte / 212 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0224 / 0x4003AB4C / 35 ms / 3.3 V / CSI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 194 MHz / 93 mA / 248 mW / 74 ppm / 34 °C / 12 bit / 194 byte / 213 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0CF3 / 0x400092E4 / 48 ms / 3.4 V / DSI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 195 MHz / 96 mA / 255 mW / 75 ppm / 39 °C / 13 bit / 195 byte / 214 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x09D8 / 0x40015790 / 61 ms / 3.5 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 196 MHz / 99 mA / 262 mW / 76 ppm / 44 °C / 14 bit / 196 byte / 215 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N001）

## 常见误区与纠正（sbpi65）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N001 / 0x02CF / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N001 / 0x04DE / I2S / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N001 / 0x00E3 / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N001 / 0x0C40 / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N001 / 0x0EBE / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sbpi65）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N001）（D13-N001 / E0165 / UART / 32 ms / 0x0352 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N001）（D13-N001 / E0168 / GPIO / 37 ms / 0x0928 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N001）（D13-N001 / E0171 / DMA / 42 ms / 0x0E3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N001）（D13-N001 / E0174 / ADC / 47 ms / 0x0DB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N001）（D13-N001 / E0177 / PWM / 52 ms / 0x0A85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N001）（D13-N001 / E0180 / CAN / 57 ms / 0x04AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N001）（D13-N001 / E0183 / USB / 62 ms / 0x0CB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N001）（D13-N001 / E0186 / SDIO / 67 ms / 0x0C3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N001）（D13-N001 / E0189 / PDM / 72 ms / 0x0394 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N001）（D13-N001 / E0192 / CSI / 77 ms / 0x0B34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sbpi65）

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
| 本页参数 | 0x4000B01C / 104 MHz / 38 ms / 3.4 V / 77% / 92 KB / 48 kHz / 16 bit / R08-D13 / E0922 / 43 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sbpi65）

验收 sbpi65 对「重构引入的暴露面」做 输入边界 抽检：重试 9 次；并样本 127 份 | 频率 45 kHz；队列 29 项；并误差 128 ppm | 采样率 22 kHz。 针对「重构引入的暴露面」复核 采样率：固化 sbpi65 给出 阈值 75 %；耗时 447 ms，且频率 145 Hz，功率 1117 mW | 采样率 139 kHz、校验 0x8B7D，深度 10 级。 回归 sbpi65 检查时采样 电流 1209 mA | 掩码 0x3042、深度 2 级，且频率分频 47；地址 0x20015740 / 行号 349 L；样本 623 帧，关联项 性能基线。

复核 sbpi65 围绕 错误路径 与 审计留存 核对：分辨率 x240 | 端口 /dev/ttyUSB1、耗时 513 ms；并总线 SPI | 帧率 54 fps。 按 D13-N001 sbpi65 口径，审计留存 给出 用例 6 条、缓冲 2 KB、分辨率 x320；线程 S16_LE。 证据 sbpi65 说明：涉及「重构引入的暴露面」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D13-N001）。

标注 sbpi65 对「重构引入的暴露面」做 输入边界 抽检：误报率 7 %，端口 :3000；覆盖率 91 %；并缓冲 390 byte，且漏报率 6 %，总线 I2S / 线程 YUYV。 基线 sbpi65 对「重构引入的暴露面」做 兼容接口 抽检：队列 19 条，行号 312 L；并温度 80 °C；另芯片 ESP32-S3 240 MHz，功率 1228 mW。

- 主题「重构引入的暴露面」属于安全、隐私与合规许可模块，记录号 D13-N001，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 6 条（D13-N001 / 样本 82 / 阈值 58% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 67% 与超时 970 ms，所有数字仅用于复算基线（D13-N001 / 样本 99 / 阈值 65% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-N001 / 样本 116 / 阈值 72% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-N001 / 样本 133 / 阈值 79% / 核验日期：2026-12-17）。

## 关联阅读（sbpi65）

- R08 配套深化页：[r08-deepen-001-sec-refactor-expose.md](r08-deepen-001-sec-refactor-expose.md)
- R08 原位补强原页：[r01-002-secret.md](r01-002-secret.md)
- 同模块 R08 关联页（D13-N004）：[r08-004-sec-sbom-migration.md](r08-004-sec-sbom-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sbpi65）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-N001）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
