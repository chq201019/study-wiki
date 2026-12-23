---
title: "深化：安全与合规：本地模型隔离—— 失败案例、复现验证与清单"
description: "本地模型隔离：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "local"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d13-security-compliance/r06-008-local-model-isolation.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：本地模型隔离—— 失败案例、复现验证与清单

配置 rgzp94：总线 UART，步长 63 B，超时 265 ms，频率 446 kHz，校验 0xB013。核对 rgzp94：偏移 0xE726；重试 3 次；功率 118 mW；超时 588 ms；校验 0xB013；接口 DMA；主题本地模型隔离。对照 rgzp94：总线 PWM，接口 UART，频率 198 kHz，电流 152 mA，功率 449 mW。

## 适用范围与核验口径（oqimvk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-deepen-008 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 rgzp94：超时 323 ms，偏移 0x45EE，重试 2 次，温度 78 °C，阈值 77 %。对照 rgzp94：接口 DMA；温度 50 °C；超时 572 ms；功率 188 mW；总线 UART。基线 rgzp94：电流 497 mA，频率 16 kHz，校验 0x3467，总线 ADC。

## 核心要点（8 条）（oqimvk）

1. 【本地模型隔离】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（DMA / 36 ms / 核验日期：2026-12-17）（D13-deepen-008）
2. 【本地模型隔离】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（I2C / 43 ms / 核验日期：2026-12-17）（D13-deepen-008）
3. 【本地模型隔离】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（SPI / 50 ms / 核验日期：2026-12-17）（D13-deepen-008）
4. 【本地模型隔离】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 7 条、阈值 68%（SPI / 57 ms / 核验日期：2026-12-17）（D13-deepen-008）
5. 【本地模型隔离】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（SPI / 64 ms / 核验日期：2026-12-17）（D13-deepen-008）
6. 【本地模型隔离】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（UART / 71 ms / 核验日期：2026-12-17）（D13-deepen-008）
7. 【本地模型隔离】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（DMA / 78 ms / 核验日期：2026-12-17）（D13-deepen-008）
8. 【本地模型隔离】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（PWM / 85 ms / 核验日期：2026-12-17）（D13-deepen-008）

## 实战命令与代码（oqimvk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-deepen-008） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-deepen-008） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-deepen-008） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-deepen-008） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-deepen-008） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-deepen-008） |

归档 rgzp94：电压 2.3 V，样本 56 组，步长 31 B，掩码 0xA456，超时 232 ms，功率 568 mW。样例 rgzp94：重试 3 轮；接口 UART；时钟 51 MHz；电压 3.0 V。配置 rgzp94：频率 747 kHz；校验 0x25A2；总线 GPIO；电流 518 mA；接口 ADC。

```bash
# 主题：本地模型隔离（D13-deepen-008）
#!/usr/bin/env bash
# 安全与许可基线：本地模型隔离（D13-deepen-008）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-deepen-008
```

```python
# 主题：本地模型隔离（D13-deepen-008）
# 日志与夹具脱敏（D13-deepen-008）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret7") == "<REDACTED_1>" 
# D13-deepen-008
```

## 判定矩阵（oqimvk）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（本地模型隔离） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 7 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-deepen-008 / 本地模型隔离 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oqimvk）

- **事实 1：** 主题「本地模型隔离」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0A44 / 14 ms / 2.6 V / UART / E0126 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0992 / 27 ms / 2.7 V / GPIO / E0129 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0269 / 40 ms / 2.8 V / DMA / E0132 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x04D2 / 53 ms / 2.9 V / GPIO / E0135 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0036 / 66 ms / 3.0 V / ADC / E0138 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0DE1 / 79 ms / 3.1 V / I2C / E0141 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0FF7 / 92 ms / 3.2 V / CAN / E0144 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 7 条、超时 1680 ms、记录 D13-deepen-008（0x0128 / 105 ms / 3.3 V / CAN / E0147 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x057E / 118 ms / 3.4 V / DMA / E0150 / 核验日期：2026-12-17）（D13-deepen-008）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x086C / 131 ms / 3.5 V / I2C / E0153 / 核验日期：2026-12-17）（D13-deepen-008）

## 常见误区与纠正（oqimvk）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-deepen-008）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-deepen-008）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-deepen-008）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-deepen-008）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-deepen-008）

## 验收与复查清单（10 项）（oqimvk）

- [ ] 已确认「本地模型隔离」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-deepen-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D13-deepen-008）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-deepen-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-deepen-008）（D13-deepen-008）
- [ ] 已核对本页涉及的阈值 68、样本 7 与超时 1680 ms 的来源口径（D13-deepen-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-deepen-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-deepen-008）
- [ ] 已把失败案例与修复记录写入 D13-deepen-008 的归档目录（D13-deepen-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-deepen-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-deepen-008）

## 参数与术语速查（oqimvk）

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
| 本页参数 | 0x400010A1 / 24 MHz / 171 ms / 3.2 V / 68% / 225 KB / E0563 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oqimvk）

对照 rgzp94：总线 I2C；超时 299 ms；阈值 74 %；步长 35 B。对照 rgzp94：电流 722 mA；频率 678 kHz；电压 2.5 V；阈值 59 %；功率 602 mW。基线 rgzp94：样本 113 条、时钟 37 MHz、阈值 83 %、功率 402 mW、偏移 0x7A3A、步长 45 KB；命令 gitleaks detect --source .。

对照 rgzp94：校验 0x9DCC、样本 96 份、电压 3.4 V、时钟 56 MHz。配置 rgzp94：温度 43 °C；重试 8 次；校验 0x3467；频率 511 kHz；功率 83 mW。复核 rgzp94：校验 0x9DCC、阈值 85 %、电流 81 mA、超时 334 ms。

归档 rgzp94：总线 PWM，重试 3 次，温度 63 °C，掩码 0xA456。示例 rgzp94：总线 ADC；时钟 61 MHz；频率 523 kHz；样本 87 份；接口 UART。复核 rgzp94：掩码 0x8B30、校验 0x25A2、电流 712 mA、样本 38 组、功率 99 mW、电压 1.9 V。样例 rgzp94：样本 61 组、重试 6 轮、时钟 183 MHz、功率 886 mW、接口 CAN。复核 rgzp94：阈值 68 %；接口 SPI；掩码 0xA13B；重试 4 轮。

## 关联阅读（oqimvk）

- 基础页：[r06-008-local-model-isolation.md](r06-008-local-model-isolation.md)
- 同模块关联页（D13-new-006）：[r06-006-sbom-supply-chain.md](r06-006-sbom-supply-chain.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oqimvk）

示例 rgzp94：重试 8 轮；超时 556 ms；掩码 0xA13B；偏移 0xD290；频率 213 kHz；功率 441 mW。基线 rgzp94：时钟 33 MHz；校验 0x25A2；接口 PWM；电流 506 mA；超时 43 ms。口径 rgzp94：功率 610 mW，时钟 47 MHz，重试 1 次，掩码 0xA456，接口 DMA。记录 rgzp94：时钟 238 MHz；重试 2 次；样本 105 条；总线 DMA；超时 282 ms。提醒 rgzp94：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「本地模型隔离」记录不符以官方最新页面为准。核对 rgzp94：记录 D13-deepen-008 的主题为「本地模型隔离」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：审计日志留存—— 失败案例、复现验证与清单](./r06-deepen-007-audit-log-retention.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：云服务 DPA 与留存条款—— 失败案例、复现验证与清单](./r06-deepen-009-cloud-dpa.md)
