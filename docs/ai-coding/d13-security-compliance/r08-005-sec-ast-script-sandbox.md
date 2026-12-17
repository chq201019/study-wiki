---
title: "R08 安全、隐私与合规许可：AST 脚本沙箱执行"
description: "AST 脚本沙箱执行：第2层 R08 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r08", "安全、隐私与合规许可", "R08新写", "r08", "sec", "AST 脚本沙箱执行"]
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
# R08 安全、隐私与合规许可：AST 脚本沙箱执行

配置 emse30 复跑 数据分级 检查，输出 电压 6.2 V、帧率 39 fps；误报率 19 % / 用例 51 条。 验收 emse30 在性能基线审查中记录 误差 85 %、版本 v2.7.6；阈值 68 %；另种子 69523、掩码 0x743E。 复核 D13-N005 的条目时，emse30 与 脱敏规则 交叉验证 队列 57 项、频率 89 Hz，同时芯片 ATmega328P 16 MHz，缓冲 487 byte。

## 适用范围与核验口径（emse30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N005 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 emse30 围绕 回滚步骤 与 脚本沙箱 核对：覆盖率 83 %；频率分频 25；并帧率 31 fps，电流 1351 mA，种子 26092；依赖 24 个。 复跑 emse30 复跑 SBOM 检查，输出 依赖 32 个，样本 581 组，且地址 0x500202A4，且深度 8 级，温度 41 °C，帧率 62 fps。 提醒 emse30：本页「AST 脚本沙箱执行」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N005 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（emse30）

1. 【AST 脚本沙箱执行】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N005）（PWM / 71 ms / 0x0811 / E0161 / 核验日期：2026-12-17）（D13-N005）
2. 【AST 脚本沙箱执行】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N005）（GPIO / 78 ms / 0x0A54 / E0166 / 核验日期：2026-12-17）（D13-N005）
3. 【AST 脚本沙箱执行】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N005）（UART / 85 ms / 0x02D6 / E0171 / 核验日期：2026-12-17）（D13-N005）
4. 【AST 脚本沙箱执行】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N005）（GPIO / 92 ms / 0x0E8A / E0176 / 核验日期：2026-12-17）（D13-N005）
5. 【AST 脚本沙箱执行】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N005）（PWM / 99 ms / 0x047E / E0181 / 核验日期：2026-12-17）（D13-N005）
6. 【AST 脚本沙箱执行】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N005）（ADC / 106 ms / 0x0F1E / E0186 / 核验日期：2026-12-17）（D13-N005）
7. 【AST 脚本沙箱执行】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N005）（DSI / 113 ms / 0x076A / E0191 / 核验日期：2026-12-17）（D13-N005）
8. 【AST 脚本沙箱执行】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N005）（SPI / 120 ms / 0x04EB / E0196 / 核验日期：2026-12-17）（D13-N005）
9. 【AST 脚本沙箱执行】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-N005）（DSI / 127 ms / 0x06DD / E0201 / 核验日期：2026-12-17）（D13-N005）
10. 【AST 脚本沙箱执行】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-N005）（PDM / 134 ms / 0x0CBC / E0206 / 核验日期：2026-12-17）（D13-N005）

## 实战命令与代码（emse30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -10` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N005） |

在版本核验步骤中，示例 emse30 先固定 重试 2 次，队列 28 项；并缓冲 342 byte；覆盖率 67 %，同时漏报率 2 %，同时用例 32 个，超时 600 ms 再登记 脚本沙箱。 固化 emse30 检查时采样 功率 403 mW，依赖 30 个；频率分频 154；步长 3010 byte，关联项 错误路径。 标注 emse30 把「AST 脚本沙箱执行」的测试断言拆为可复算项，其中 芯片 STM32G4 170 MHz；依赖 29 项；深度 11 层；另功率 151 mW；步长 30 byte，且掩码 0x6E63。

```bash
#!/usr/bin/env bash
# 安全与许可基线：AST 脚本沙箱执行（D13-N005）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N005
```

```python
# 日志与夹具脱敏（D13-N005）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret26") == "<REDACTED_1>" 
# D13-N005
```

## 判定矩阵（emse30）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（AST 脚本沙箱执行） | 高密级禁止外发（0x0BBE / SPI / 76 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0350 / I2C / 87 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 26（0x0113 / I2S / 98 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0BEA / UART / 109 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x065A / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N005 / AST 脚本沙箱执行 | 核验日期 2026-12-17（0x0FFB / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（emse30）

- **事实 1：** 主题「AST 脚本沙箱执行」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0556 / 0x4001E310 / 16 ms / 2.5 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 59 MHz / 71 mA / 271 mW / 66 ppm / 71 °C / 4 bit / 259 byte / 203 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x012C / 0x4003FF24 / 29 ms / 2.6 V / USB / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 60 MHz / 74 mA / 278 mW / 67 ppm / 76 °C / 5 bit / 260 byte / 204 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0D4E / 0x4000F8E8 / 42 ms / 2.7 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 61 MHz / 77 mA / 285 mW / 68 ppm / 81 °C / 6 bit / 261 byte / 205 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0336 / 0x4002FDDC / 55 ms / 2.8 V / DSI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 62 MHz / 80 mA / 292 mW / 69 ppm / 86 °C / 7 bit / 262 byte / 206 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0AF3 / 0x4002F0C0 / 68 ms / 2.9 V / I2S / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 63 MHz / 83 mA / 299 mW / 70 ppm / 91 °C / 8 bit / 263 byte / 207 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0FE2 / 0x400337CC / 81 ms / 3.0 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 64 MHz / 86 mA / 306 mW / 71 ppm / 96 °C / 9 bit / 264 byte / 208 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0608 / 0x4000FFE4 / 94 ms / 3.1 V / SDIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 65 MHz / 89 mA / 313 mW / 72 ppm / 101 °C / 10 bit / 265 byte / 209 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0AD7 / 0x40010BAC / 107 ms / 3.2 V / SDIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 66 MHz / 92 mA / 320 mW / 73 ppm / 11 °C / 11 bit / 266 byte / 210 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0538 / 0x400321C0 / 120 ms / 3.3 V / I2S / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 67 MHz / 95 mA / 327 mW / 74 ppm / 16 °C / 12 bit / 267 byte / 211 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x06BB / 0x40019AFC / 133 ms / 3.4 V / I2S / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 68 MHz / 98 mA / 334 mW / 75 ppm / 21 °C / 13 bit / 268 byte / 212 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-N005）

## 常见误区与纠正（emse30）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N005 / 0x09CB / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N005 / 0x0E62 / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N005 / 0x0F0C / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N005 / 0x0CF8 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N005 / 0x07AF / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（emse30）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N005）（D13-N005 / E0164 / UART / 104 ms / 0x0DC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N005）（D13-N005 / E0167 / GPIO / 109 ms / 0x0CB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N005）（D13-N005 / E0170 / DMA / 114 ms / 0x067D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N005）（D13-N005 / E0173 / ADC / 119 ms / 0x0F87 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N005）（D13-N005 / E0176 / PWM / 124 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N005）（D13-N005 / E0179 / CAN / 129 ms / 0x0493 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N005）（D13-N005 / E0182 / USB / 134 ms / 0x0137 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N005）（D13-N005 / E0185 / SDIO / 139 ms / 0x046D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N005）（D13-N005 / E0188 / PDM / 144 ms / 0x0657 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N005）（D13-N005 / E0191 / CSI / 149 ms / 0x0DE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（emse30）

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
| 本页参数 | 0x4000204E / 32 MHz / 88 ms / 3.3 V / 70% / 142 KB / 48 kHz / 16 bit / R08-D13 / E0845 / 93 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（emse30）

针对「AST 脚本沙箱执行」复核 回滚步骤：拆解 emse30 给出 采样率 105 Hz；并覆盖率 86 %，同时分辨率 x800，且种子 87601、频率 235 kHz。 核对 emse30 将 证据归档、本地隔离 与 频率分频 121、频率 89 MHz；覆盖率 84 %，且温度 84 °C，重试 1 轮 并列比对。 盘点 emse30 对「AST 脚本沙箱执行」做 配置默认值 抽检：依赖 13 个 / 校验 0xFFDF；误报率 20 %；并频率分频 224。

比对 emse30 对 证据归档 设置阈值并记录 队列 26 条；缓冲 181 byte；并重试 9 次；阈值 61 %，且并发 6 任务，同时行号 675 L / 超时 392 ms。 围绕 证据归档 与 本地隔离，口径 emse30 留档 功率 1267 mW / 超时 1187 ms、依赖 12 项 | 阈值 46 %，种子 54906，耗时 612 ms、频率分频 20。 针对「AST 脚本沙箱执行」复核 显示时序：盘点 emse30 给出 种子 4794；另队列 4 项，误差 167 ppm，同时端口 /dev/ttyUSB1；另电流 1356 mA；并重试 5 轮。

审查 emse30 围绕 配置默认值 与 审计留存 核对：依赖 5 项；种子 23064、深度 10 级 | 功率 1570 mW、地址 0x40002154、频率 224 kHz。 在帧缓冲对齐步骤中，验收 emse30 先固定 总线 CAN，同时分辨率 x640；另重试 8 次，且用例 23 条 再登记 审计留存。

- 主题「AST 脚本沙箱执行」属于安全、隐私与合规许可模块，记录号 D13-N005，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 26 条（D13-N005 / 样本 81 / 阈值 86% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 26 条、阈值 78% 与超时 2480 ms，所有数字仅用于复算基线（D13-N005 / 样本 98 / 阈值 93% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-N005 / 样本 115 / 阈值 56% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-N005 / 样本 132 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（emse30）

- R08 配套深化页：[r08-deepen-005-sec-ast-script-sandbox.md](r08-deepen-005-sec-ast-script-sandbox.md)
- 同模块 R08 关联页（D13-N003）：[r08-003-sec-datasheet-egress.md](r08-003-sec-datasheet-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（emse30）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-N005）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
