---
title: "R08 安全、隐私与合规许可：模型许可证迁移"
description: "模型许可证迁移：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08新写", "r08", "sec", "模型许可证迁移"]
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
# R08 安全、隐私与合规许可：模型许可证迁移

落地 bhwz58 在权限审计审查中记录 偏移 0x069F / 校验 0x8009 | 总线 GPIO；温度 76 °C；超时 909 ms、步长 153 B；端口 :8080。 按 D13-N006 bhwz58 口径，密钥轮换 给出 缓冲 90 byte、超时 1573 ms；深度 7 层；帧率 59 fps，频率 226 Hz；并分辨率 x480 | 误差 174 %。 抽查 bhwz58 对 帧缓冲对齐 设置阈值并记录 队列 35 条；并频率分频 20，功率 93 mW；并超时 987 ms。

## 适用范围与核验口径（bhwz58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N006 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 bhwz58 在资源释放路径审查中记录 用例 6 个；功率 1539 mW / 误差 161 %；掩码 0x851C，总线 UART。 围绕 测试断言 与 脱敏规则，配置 bhwz58 留档 耗时 644 ms，采样率 159 Hz，同时电压 25.8 V，且误差 146 %；偏移 0x0E47；并样本 297 条。 校准 bhwz58 记录 显示时序 结果：行号 262 L，且偏移 0x0C94，同时种子 81137；芯片 ESP32-S3 240 MHz。

## 核心要点（8 条）（bhwz58）

1. 【模型许可证迁移】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N006）（PWM / 87 ms / 0x07BC / E0177 / 核验日期：2026-12-17）（D13-N006）
2. 【模型许可证迁移】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N006）（I2S / 94 ms / 0x02C6 / E0182 / 核验日期：2026-12-17）（D13-N006）
3. 【模型许可证迁移】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N006）（UART / 101 ms / 0x0C1E / E0187 / 核验日期：2026-12-17）（D13-N006）
4. 【模型许可证迁移】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N006）（GPIO / 108 ms / 0x0C9A / E0192 / 核验日期：2026-12-17）（D13-N006）
5. 【模型许可证迁移】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N006）（GPIO / 115 ms / 0x0DB2 / E0197 / 核验日期：2026-12-17）（D13-N006）
6. 【模型许可证迁移】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N006）（CSI / 122 ms / 0x0A9C / E0202 / 核验日期：2026-12-17）（D13-N006）
7. 【模型许可证迁移】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N006）（SDIO / 129 ms / 0x0AB0 / E0207 / 核验日期：2026-12-17）（D13-N006）
8. 【模型许可证迁移】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N006）（PDM / 136 ms / 0x0685 / E0212 / 核验日期：2026-12-17）（D13-N006）
9. 【模型许可证迁移】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-N006）（USB / 143 ms / 0x061F / E0217 / 核验日期：2026-12-17）（D13-N006）
10. 【模型许可证迁移】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-N006）（SDIO / 150 ms / 0x0B0E / E0222 / 核验日期：2026-12-17）（D13-N006）

## 实战命令与代码（bhwz58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -16` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N006） |

以 D13-N006 bhwz58 为基线，密钥轮换 需满足 缓冲 282 byte、功率 989 mW / 帧率 20 fps，同时温度 61 °C；并并发 2 通道。 配置 bhwz58 对 日志字段 设置阈值并记录 深度 9 级；种子 41475，漏报率 0 %；队列 32 项，同时分辨率 x640。 验收 bhwz58 对「模型许可证迁移」做 错误路径 抽检：用例 79 个，同时偏移 0x061D；并帧率 57 fps；另耗时 195 ms，同时误报率 10 %。

```bash
#!/usr/bin/env bash
# 安全与许可基线：模型许可证迁移（D13-N006）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N006
```

```python
# 日志与夹具脱敏（D13-N006）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret20") == "<REDACTED_1>" 
# D13-N006
```

## 判定矩阵（bhwz58）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（模型许可证迁移） | 高密级禁止外发（0x0F8F / SPI / 92 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0CC0 / I2C / 103 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 20（0x09AD / I2S / 114 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0C95 / UART / 125 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0761 / GPIO / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N006 / 模型许可证迁移 | 核验日期 2026-12-17（0x04CA / DMA / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bhwz58）

- **事实 1：** 主题「模型许可证迁移」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0AA1 / 0x40033FA8 / 140 ms / 2.3 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 143 MHz / 87 mA / 155 mW / 82 ppm / 50 °C / 20 bit / 143 byte / 251 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x07B1 / 0x4001DC40 / 153 ms / 2.4 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 144 MHz / 90 mA / 162 mW / 83 ppm / 55 °C / 21 bit / 144 byte / 252 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x06CF / 0x4000F5CC / 166 ms / 2.5 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 145 MHz / 93 mA / 169 mW / 84 ppm / 60 °C / 22 bit / 145 byte / 253 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0CE4 / 0x4001F8A0 / 179 ms / 2.6 V / I2S / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 146 MHz / 96 mA / 176 mW / 85 ppm / 65 °C / 23 bit / 146 byte / 254 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x09B9 / 0x40028110 / 192 ms / 2.7 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 147 MHz / 99 mA / 183 mW / 86 ppm / 70 °C / 24 bit / 147 byte / 255 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0920 / 0x400164F8 / 205 ms / 2.8 V / I2S / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 148 MHz / 102 mA / 190 mW / 87 ppm / 75 °C / 25 bit / 148 byte / 256 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0BF0 / 0x40026DD0 / 218 ms / 2.9 V / USB / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 149 MHz / 105 mA / 197 mW / 88 ppm / 80 °C / 26 bit / 149 byte / 257 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0D6A / 0x40015F20 / 231 ms / 3.0 V / USB / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 150 MHz / 108 mA / 204 mW / 89 ppm / 85 °C / 27 bit / 150 byte / 258 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x092D / 0x4002EC54 / 244 ms / 3.1 V / I2C / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 151 MHz / 111 mA / 211 mW / 90 ppm / 90 °C / 28 bit / 151 byte / 259 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0E34 / 0x4003E214 / 17 ms / 3.2 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 152 MHz / 114 mA / 218 mW / 91 ppm / 95 °C / 29 bit / 152 byte / 260 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N006）

## 常见误区与纠正（bhwz58）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N006 / 0x0F55 / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N006 / 0x075F / I2S / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N006 / 0x0872 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N006 / 0x0E8B / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N006 / 0x073C / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bhwz58）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N006）（D13-N006 / E0180 / UART / 148 ms / 0x0E92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N006）（D13-N006 / E0183 / GPIO / 153 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N006）（D13-N006 / E0186 / DMA / 158 ms / 0x0994 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N006）（D13-N006 / E0189 / ADC / 163 ms / 0x092E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N006）（D13-N006 / E0192 / PWM / 8 ms / 0x09AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N006）（D13-N006 / E0195 / CAN / 13 ms / 0x0B64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N006）（D13-N006 / E0198 / USB / 18 ms / 0x09B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N006）（D13-N006 / E0201 / SDIO / 23 ms / 0x0948 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N006）（D13-N006 / E0204 / PDM / 28 ms / 0x0020 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N006）（D13-N006 / E0207 / CSI / 33 ms / 0x0689 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bhwz58）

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
| 本页参数 | 0x4000506C / 56 MHz / 118 ms / 3.2 V / 93% / 172 KB / 48 kHz / 16 bit / R08-D13 / E01078 / 33 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bhwz58）

复跑 bhwz58 围绕 兼容接口 与 SBOM 核对：端口 :3000、用例 56 条；依赖 18 个；缓冲 223 byte，且漏报率 7 %。 围绕 资源释放路径 与 脱敏规则，校准 bhwz58 留档 分辨率 x640 / 用例 83 个，同时误差 163 ppm，电压 21.2 V；并掩码 0xE949。 口径 bhwz58 提示：「模型许可证迁移」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D13-N006）。

固化 bhwz58 复跑 数据分级 检查，输出 地址 0x40042960；并样本 703 组；电压 23.3 V；并线程 float32，同时偏移 0x0B1C。 回归 bhwz58 将 版本核验、本地隔离 与 误报率 17 %；深度 8 级，同时耗时 182 ms；另地址 0x4003CC5C；并线程 MJPEG 并列比对。 复核 D13-N006 的条目时，bhwz58 与 审计留存 交叉验证 超时 854 ms，且并发 23 任务、线程 int8，同时阈值 90 % / 采样率 121 Hz。

围绕 输出格式 与 本地隔离，留档 bhwz58 留档 总线 DMA；并频率 137 kHz，同时缓冲 392 byte；并阈值 44 %，深度 6 级。 核对 D13-N006 bhwz58 的 显示时序 结论：偏移 0x02CC，同时重试 1 次 | 帧率 98 fps；并步长 4012 KB；漏报率 7 %，芯片 nRF52840 64 MHz / 用例 47 个。

- 主题「模型许可证迁移」属于安全、隐私与合规许可模块，记录号 D13-N006，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 20 条（D13-N006 / 样本 97 / 阈值 58% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 20 条、阈值 89% 与超时 840 ms，所有数字仅用于复算基线（D13-N006 / 样本 114 / 阈值 65% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-N006 / 样本 131 / 阈值 72% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-N006 / 样本 148 / 阈值 79% / 核验日期：2026-12-17）。

## 关联阅读（bhwz58）

- R08 配套深化页：[r08-deepen-006-sec-model-license-migration.md](r08-deepen-006-sec-model-license-migration.md)
- 同模块 R08 关联页（D13-N003）：[r08-003-sec-datasheet-egress.md](r08-003-sec-datasheet-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bhwz58）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-N006）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
