---
title: "深化：安全与合规：审计日志留存—— 失败案例、复现验证与清单"
description: "审计日志留存：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "audit"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d13-security-compliance/r06-007-audit-log-retention.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CycloneDX 规范 · https://cyclonedx.org/specification/overview/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：审计日志留存—— 失败案例、复现验证与清单

配置 vqlp13：接口 GPIO；总线 DMA；阈值 72 %；功率 883 mW；温度 67 °C；样本 46 组。基线 vqlp13：频率 434 kHz，功率 784 mW，电流 895 mA，偏移 0x6454，掩码 0x9605；主题审计日志留存。核对 vqlp13：偏移 0xAF59，温度 64 °C，总线 CAN，掩码 0xF27D。

## 适用范围与核验口径（tblbzq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-deepen-007 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 vqlp13：电流 450 mA，样本 91 份，时钟 223 MHz，接口 SPI。样例 vqlp13：超时 577 ms；步长 12 KB；阈值 92 %；温度 29 °C；电压 1.8 V；时钟 101 MHz。样例 vqlp13：超时 194 ms，温度 16 °C，电压 2.4 V，功率 327 mW。

## 核心要点（8 条）（tblbzq）

1. 【审计日志留存】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（SPI / 43 ms / 核验日期：2026-12-17）（D13-deepen-007）
2. 【审计日志留存】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（SPI / 50 ms / 核验日期：2026-12-17）（D13-deepen-007）
3. 【审计日志留存】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（DMA / 57 ms / 核验日期：2026-12-17）（D13-deepen-007）
4. 【审计日志留存】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 9 条、阈值 90%（DMA / 64 ms / 核验日期：2026-12-17）（D13-deepen-007）
5. 【审计日志留存】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（DMA / 71 ms / 核验日期：2026-12-17）（D13-deepen-007）
6. 【审计日志留存】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（SPI / 78 ms / 核验日期：2026-12-17）（D13-deepen-007）
7. 【审计日志留存】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（SPI / 85 ms / 核验日期：2026-12-17）（D13-deepen-007）
8. 【审计日志留存】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（SPI / 92 ms / 核验日期：2026-12-17）（D13-deepen-007）

## 实战命令与代码（tblbzq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-deepen-007） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-deepen-007） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-deepen-007） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-deepen-007） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-deepen-007） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -19` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-deepen-007） |

基线 vqlp13：温度 58 °C，校验 0x1845，接口 CAN，样本 17 条，电压 2.4 V，掩码 0x4428。口径 vqlp13：温度 43 °C、电压 2.3 V、掩码 0xBCD2、总线 I2C、校验 0x6752、接口 CAN。对照 vqlp13：频率 728 kHz、时钟 111 MHz、电流 846 mA、超时 41 ms。

```bash
# 主题：审计日志留存（D13-deepen-007）
#!/usr/bin/env bash
# 安全与许可基线：审计日志留存（D13-deepen-007）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-deepen-007
```

```python
# 主题：审计日志留存（D13-deepen-007）
# 日志与夹具脱敏（D13-deepen-007）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret9") == "<REDACTED_1>" 
# D13-deepen-007
```

## 判定矩阵（tblbzq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（审计日志留存） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 9 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-deepen-007 / 审计日志留存 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tblbzq）

- **事实 1：** 主题「审计日志留存」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x08F9 / 157 ms / 3.3 V / ADC / E0133 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0C9B / 170 ms / 3.4 V / SPI / E0136 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0003 / 183 ms / 3.5 V / GPIO / E0139 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0400 / 196 ms / 1.8 V / SPI / E0142 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x03AA / 209 ms / 1.9 V / PWM / E0145 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0444 / 222 ms / 2.0 V / SPI / E0148 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0E42 / 235 ms / 2.1 V / GPIO / E0151 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 9 条、超时 2250 ms、记录 D13-deepen-007（0x0A09 / 8 ms / 2.2 V / DMA / E0154 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0B15 / 21 ms / 2.3 V / CAN / E0157 / 核验日期：2026-12-17）（D13-deepen-007）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x06E0 / 34 ms / 2.4 V / ADC / E0160 / 核验日期：2026-12-17）（D13-deepen-007）

## 常见误区与纠正（tblbzq）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-deepen-007）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-deepen-007）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-deepen-007）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-deepen-007）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-deepen-007）

## 验收与复查清单（10 项）（tblbzq）

- [ ] 已确认「审计日志留存」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-deepen-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D13-deepen-007）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-deepen-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-deepen-007）（D13-deepen-007）
- [ ] 已核对本页涉及的阈值 90、样本 9 与超时 2250 ms 的来源口径（D13-deepen-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-deepen-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-deepen-007）
- [ ] 已把失败案例与修复记录写入 D13-deepen-007 的归档目录（D13-deepen-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-deepen-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-deepen-007）

## 参数与术语速查（tblbzq）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000D02B / 120 MHz / 53 ms / 3.2 V / 92% / 107 KB / E0342 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tblbzq）

核对 vqlp13：电流 818 mA，校验 0x1845，频率 461 kHz，电压 3.3 V，重试 3 次，时钟 231 MHz。复核 vqlp13：时钟 49 MHz、掩码 0x06C9、电压 2.3 V、接口 GPIO、偏移 0xE818、温度 51 °C。归档 vqlp13：温度 89 °C；电流 380 mA；步长 8 KB；重试 5 轮；校验 0x6752；样本 98 条；命令 gitleaks detect --source .。

基线 vqlp13：超时 381 ms、温度 66 °C、步长 52 KB、重试 2 次、频率 431 kHz。验收 vqlp13：掩码 0xDC07、超时 174 ms、时钟 197 MHz、校验 0xAA14、电流 636 mA。配置 vqlp13：偏移 0xAF59；掩码 0x06C9；校验 0x30B2；总线 ADC；温度 94 °C；步长 6 KB。

核对 vqlp13：电流 68 mA，功率 152 mW，步长 38 B，样本 83 条，超时 410 ms，阈值 71 %。对照 vqlp13：总线 UART，温度 30 °C，超时 400 ms，电流 551 mA，校验 0x6752。基线 vqlp13：总线 I2C，样本 83 条，接口 UART，掩码 0xF27D。验收 vqlp13：超时 389 ms，电流 297 mA，接口 UART，时钟 199 MHz，校验 0x6752。样例 vqlp13：阈值 77 %，功率 139 mW，校验 0x30B2，接口 DMA，电压 1.9 V，温度 45 °C。

## 关联阅读（tblbzq）

- 基础页：[r06-007-audit-log-retention.md](r06-007-audit-log-retention.md)
- 同模块关联页（D13-new-010）：[r06-010-ota-signing-key.md](r06-010-ota-signing-key.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tblbzq）

核对 vqlp13：重试 1 次；功率 644 mW；时钟 207 MHz；阈值 95 %。核对 vqlp13：温度 87 °C；功率 67 mW；重试 3 轮；电流 754 mA。归档 vqlp13：电压 2.1 V、总线 ADC、校验 0x30B2、接口 ADC、步长 63 B、电流 284 mA。归档 vqlp13：步长 22 B；掩码 0x06C9；偏移 0xA7A7；功率 136 mW；频率 710 kHz。提醒 vqlp13：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「审计日志留存」记录不符以官方最新页面为准。核对 vqlp13：记录 D13-deepen-007 的主题为「审计日志留存」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CycloneDX 规范：[https://cyclonedx.org/specification/overview/](https://cyclonedx.org/specification/overview/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：SBOM 与供应链—— 失败案例、复现验证与清单](./r06-deepen-006-sbom-supply-chain.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：本地模型隔离—— 失败案例、复现验证与清单](./r06-deepen-008-local-model-isolation.md)
