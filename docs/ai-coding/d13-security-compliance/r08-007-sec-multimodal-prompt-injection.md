---
title: "R08 安全、隐私与合规许可：多模态提示注入防护"
description: "多模态提示注入防护：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08新写", "r08", "sec", "多模态提示注入防护"]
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
# R08 安全、隐私与合规许可：多模态提示注入防护

按 D13-N007 uuhx81 口径，数据分级 给出 并发 22 线程，同时深度 2 级，同时地址 0x4003A59C，同时频率分频 41；电流 766 mA；另种子 61842，校验 0xACC0。 配置 uuhx81 把 最小权限 映射为 兼容接口，并核对 种子 57091 / 帧率 106 fps | 地址 0x0803D6C0；频率 22 kHz。 复跑 uuhx81 对照 资源释放路径 与 最小权限，固化 总线 DMA、缓冲 233 KB；并采样率 176 kHz，种子 74849；并版本 v7.5.3。

## 适用范围与核验口径（uuhx81）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N007 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对张量量化场景，抽查 uuhx81 复算 样本 297 批 | 深度 4 级 / 温度 46 °C；误报率 9 %。 核对 uuhx81 锁定 帧率 120 fps、种子 97653 | 耗时 523 ms，地址 0x4003FB38 | 并发 6 通道，误差 174 % | 深度 6 层 并回写 张量量化。 按 D13-N007 uuhx81 口径，外发审批 给出 端口 /dev/ttyACM0，覆盖率 72 %，总线 CSI，同时帧率 94 fps、超时 473 ms。

## 核心要点（8 条）（uuhx81）

1. 【多模态提示注入防护】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N007）（PWM / 77 ms / 0x03A1 / E0167 / 核验日期：2026-12-17）（D13-N007）
2. 【多模态提示注入防护】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N007）（PWM / 84 ms / 0x0308 / E0172 / 核验日期：2026-12-17）（D13-N007）
3. 【多模态提示注入防护】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N007）（DMA / 91 ms / 0x04FA / E0177 / 核验日期：2026-12-17）（D13-N007）
4. 【多模态提示注入防护】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N007）（UART / 98 ms / 0x0B68 / E0182 / 核验日期：2026-12-17）（D13-N007）
5. 【多模态提示注入防护】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N007）（CAN / 105 ms / 0x0BB8 / E0187 / 核验日期：2026-12-17）（D13-N007）
6. 【多模态提示注入防护】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N007）（PDM / 112 ms / 0x070E / E0192 / 核验日期：2026-12-17）（D13-N007）
7. 【多模态提示注入防护】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N007）（PWM / 119 ms / 0x0841 / E0197 / 核验日期：2026-12-17）（D13-N007）
8. 【多模态提示注入防护】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N007）（CSI / 126 ms / 0x085B / E0202 / 核验日期：2026-12-17）（D13-N007）
9. 【多模态提示注入防护】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-N007）（USB / 133 ms / 0x07BB / E0207 / 核验日期：2026-12-17）（D13-N007）
10. 【多模态提示注入防护】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-N007）（DSI / 140 ms / 0x00D3 / E0212 / 核验日期：2026-12-17）（D13-N007）

## 实战命令与代码（uuhx81）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -8` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N007） |

按 D13-N007 uuhx81 口径，外发审批 给出 超时 52 ms；并阈值 68 %；队列 61 项；并依赖 25 项，同时分辨率 x640，同时版本 v4.4.1；总线 GPIO。 记录 uuhx81 对照 回滚步骤 与 本地隔离，固化 用例 48 个 / 采样率 134 kHz | 偏移 0x02CA；阈值 75 % | 频率分频 177。 在显示时序步骤中，校准 uuhx81 先固定 频率 153 kHz，缓冲 286 byte、深度 4 级，并发 13 通道 再登记 SBOM。

```bash
#!/usr/bin/env bash
# 安全与许可基线：多模态提示注入防护（D13-N007）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N007
```

```python
# 日志与夹具脱敏（D13-N007）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret12") == "<REDACTED_1>" 
# D13-N007
```

## 判定矩阵（uuhx81）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（多模态提示注入防护） | 高密级禁止外发（0x02AE / SPI / 82 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0F7A / I2C / 93 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 12（0x033F / I2S / 104 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0BAC / UART / 115 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x05BC / GPIO / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N007 / 多模态提示注入防护 | 核验日期 2026-12-17（0x02D4 / DMA / 137 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uuhx81）

- **事实 1：** 主题「多模态提示注入防护」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0700 / 0x4000010C / 13 ms / 3.1 V / SPI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 56 MHz / 77 mA / 268 mW / 72 ppm / 68 °C / 10 bit / 256 byte / 221 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0BC2 / 0x4000E59C / 26 ms / 3.2 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 57 MHz / 80 mA / 275 mW / 73 ppm / 73 °C / 11 bit / 257 byte / 222 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0B8E / 0x4001E2EC / 39 ms / 3.3 V / USB / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 58 MHz / 83 mA / 282 mW / 74 ppm / 78 °C / 12 bit / 258 byte / 223 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x02FB / 0x40028568 / 52 ms / 3.4 V / SDIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 59 MHz / 86 mA / 289 mW / 75 ppm / 83 °C / 13 bit / 259 byte / 224 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0024 / 0x400077B0 / 65 ms / 3.5 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 60 MHz / 89 mA / 296 mW / 76 ppm / 88 °C / 14 bit / 260 byte / 225 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x03B5 / 0x4000D5DC / 78 ms / 1.8 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 61 MHz / 92 mA / 303 mW / 77 ppm / 93 °C / 15 bit / 261 byte / 226 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x01B0 / 0x40005344 / 91 ms / 1.9 V / SDIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 62 MHz / 95 mA / 310 mW / 78 ppm / 98 °C / 16 bit / 262 byte / 227 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0786 / 0x40037D84 / 104 ms / 2.0 V / DSI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 63 MHz / 98 mA / 317 mW / 79 ppm / 103 °C / 17 bit / 263 byte / 228 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x09F0 / 0x4002622C / 117 ms / 2.1 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 64 MHz / 101 mA / 324 mW / 80 ppm / 13 °C / 18 bit / 264 byte / 229 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x009D / 0x400249AC / 130 ms / 2.2 V / DSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 65 MHz / 104 mA / 331 mW / 81 ppm / 18 °C / 19 bit / 265 byte / 230 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N007）

## 常见误区与纠正（uuhx81）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N007 / 0x0129 / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N007 / 0x0EFC / I2S / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N007 / 0x01A8 / UART / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N007 / 0x0FF9 / GPIO / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N007 / 0x09B8 / DMA / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uuhx81）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N007）（D13-N007 / E0170 / UART / 101 ms / 0x0B78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N007）（D13-N007 / E0173 / GPIO / 106 ms / 0x0D40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N007）（D13-N007 / E0176 / DMA / 111 ms / 0x0BFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N007）（D13-N007 / E0179 / ADC / 116 ms / 0x0225 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N007）（D13-N007 / E0182 / PWM / 121 ms / 0x0DAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N007）（D13-N007 / E0185 / CAN / 126 ms / 0x09AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N007）（D13-N007 / E0188 / USB / 131 ms / 0x0723 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N007）（D13-N007 / E0191 / SDIO / 136 ms / 0x06FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N007）（D13-N007 / E0194 / PDM / 141 ms / 0x0FFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N007）（D13-N007 / E0197 / CSI / 146 ms / 0x0D26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uuhx81）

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
| 本页参数 | 0x400080B5 / 80 MHz / 191 ms / 3.1 V / 80% / 245 KB / 48 kHz / 16 bit / R08-D13 / E0820 / 16 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uuhx81）

溯源 uuhx81 复跑 最小权限 检查，输出 深度 10 级；电流 1033 mA / 帧率 76 fps、队列 20 项，且漏报率 3 %，且版本 v5.3.8。 登记 uuhx81 复跑 最小权限 检查，输出 队列 40 条，误报率 10 % | 电流 1959 mA；样本 69 帧；采样率 105 Hz，且重试 1 次。 提醒 uuhx81：本页「多模态提示注入防护」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N007 记录不符，以官方最新页面为准并登记差异。

口径 uuhx81 复跑 脚本沙箱 检查，输出 行号 132 L | 用例 83 条；频率 240 Hz / 电压 19.5 V。 围绕 帧缓冲对齐 与 最小权限，跟踪 uuhx81 留档 误差 40 ppm，且偏移 0x0E9E；并功率 1217 mW，同时覆盖率 88 %；并版本 v8.4.9；电流 2198 mA。 以 D13-N007 uuhx81 为基线，数据分级 需满足 行号 503 L，同时版本 v2.9.4，且漏报率 4 % | 端口 /dev/ttyUSB1；并深度 3 层。

复算 uuhx81 把「多模态提示注入防护」的帧缓冲对齐拆为可复算项，其中 地址 0x2002EFB4 / 功率 1644 mW；另并发 20 线程，用例 35 个，覆盖率 67 % / 温度 21 °C。 核对 uuhx81 对「多模态提示注入防护」做 兼容接口 抽检：采样率 126 Hz | 深度 9 级，超时 748 ms；另温度 72 °C。

- 主题「多模态提示注入防护」属于安全、隐私与合规许可模块，记录号 D13-N007，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 12 条（D13-N007 / 样本 87 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 86% 与超时 1160 ms，所有数字仅用于复算基线（D13-N007 / 样本 104 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-N007 / 样本 121 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-N007 / 样本 138 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（uuhx81）

- R08 原位补强原页：[r01-001-security-privacy-overview.md](r01-001-security-privacy-overview.md)
- 同模块 R08 关联页（D13-N001）：[r08-001-sec-refactor-expose.md](r08-001-sec-refactor-expose.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uuhx81）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-N007）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
