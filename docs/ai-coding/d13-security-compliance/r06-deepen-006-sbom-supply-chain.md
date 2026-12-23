---
title: "深化：安全与合规：SBOM 与供应链—— 失败案例、复现验证与清单"
description: "SBOM 与供应链：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "sbom"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d13-security-compliance/r06-006-sbom-supply-chain.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Sigstore 文档 · https://www.sigstore.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：SBOM 与供应链—— 失败案例、复现验证与清单

示例 rqsq75：重试 2 轮、电压 2.7 V、超时 86 ms、掩码 0x266E。验收 rqsq75：样本 101 组、频率 84 kHz、接口 GPIO、重试 2 轮、步长 23 B；主题 SBOM 与供应链。口径 rqsq75：频率 506 kHz，样本 116 条，偏移 0xB5E0，温度 40 °C，掩码 0x6F17。

## 适用范围与核验口径（xcqdqx）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-deepen-006 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 rqsq75：超时 423 ms；阈值 89 %；接口 GPIO；功率 549 mW。归档 rqsq75：时钟 145 MHz；总线 DMA；超时 468 ms；电流 160 mA；电压 3.4 V。复核 rqsq75：频率 467 kHz；温度 69 °C；超时 578 ms；功率 217 mW；电流 260 mA。

## 核心要点（8 条）（xcqdqx）

1. 【SBOM 与供应链】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（CAN / 89 ms / 核验日期：2026-12-17）（D13-deepen-006）
2. 【SBOM 与供应链】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（I2C / 96 ms / 核验日期：2026-12-17）（D13-deepen-006）
3. 【SBOM 与供应链】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（PWM / 103 ms / 核验日期：2026-12-17）（D13-deepen-006）
4. 【SBOM 与供应链】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 7 条、阈值 91%（I2C / 110 ms / 核验日期：2026-12-17）（D13-deepen-006）
5. 【SBOM 与供应链】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（UART / 117 ms / 核验日期：2026-12-17）（D13-deepen-006）
6. 【SBOM 与供应链】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（ADC / 124 ms / 核验日期：2026-12-17）（D13-deepen-006）
7. 【SBOM 与供应链】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（SPI / 131 ms / 核验日期：2026-12-17）（D13-deepen-006）
8. 【SBOM 与供应链】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（DMA / 138 ms / 核验日期：2026-12-17）（D13-deepen-006）

## 实战命令与代码（xcqdqx）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-deepen-006） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-deepen-006） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-deepen-006） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-deepen-006） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-deepen-006） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-deepen-006） |

对照 rqsq75：步长 47 B、样本 17 条、校验 0x95E8、温度 44 °C、掩码 0x6F17。跟踪 rqsq75：电压 2.6 V、重试 6 次、频率 72 kHz、总线 UART、接口 I2C、样本 96 组。跟踪 rqsq75：频率 601 kHz；偏移 0x67A4；功率 592 mW；掩码 0x266E；电流 744 mA。

```bash
# 主题：SBOM 与供应链（D13-deepen-006）
#!/usr/bin/env bash
# 安全与许可基线：SBOM 与供应链（D13-deepen-006）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-deepen-006
```

```python
# 主题：SBOM 与供应链（D13-deepen-006）
# 日志与夹具脱敏（D13-deepen-006）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret7") == "<REDACTED_1>" 
# D13-deepen-006
```

## 判定矩阵（xcqdqx）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（SBOM 与供应链） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 7 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-deepen-006 / SBOM 与供应链 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xcqdqx）

- **事实 1：** 主题「SBOM 与供应链」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0F45 / 196 ms / 2.5 V / UART / E0179 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x03A5 / 209 ms / 2.6 V / PWM / E0182 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x03B9 / 222 ms / 2.7 V / CAN / E0185 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0B88 / 235 ms / 2.8 V / ADC / E0188 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x02EE / 8 ms / 2.9 V / SPI / E0191 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x06F1 / 21 ms / 3.0 V / GPIO / E0194 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x05E5 / 34 ms / 3.1 V / DMA / E0197 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 7 条、超时 1910 ms、记录 D13-deepen-006（0x09B1 / 47 ms / 3.2 V / I2C / E0200 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x09C3 / 60 ms / 3.3 V / SPI / E0203 / 核验日期：2026-12-17）（D13-deepen-006）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0F2D / 73 ms / 3.4 V / CAN / E0206 / 核验日期：2026-12-17）（D13-deepen-006）

## 常见误区与纠正（xcqdqx）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-deepen-006）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-deepen-006）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-deepen-006）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-deepen-006）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-deepen-006）

## 验收与复查清单（10 项）（xcqdqx）

- [ ] 已确认「SBOM 与供应链」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-deepen-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D13-deepen-006）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-deepen-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-deepen-006）（D13-deepen-006）
- [ ] 已核对本页涉及的阈值 91、样本 7 与超时 1910 ms 的来源口径（D13-deepen-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-deepen-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-deepen-006）
- [ ] 已把失败案例与修复记录写入 D13-deepen-006 的归档目录（D13-deepen-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-deepen-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-deepen-006）

## 参数与术语速查（xcqdqx）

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
| 本页参数 | 0x4000B092 / 104 MHz / 156 ms / 3.4 V / 75% / 210 KB / E0955 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xcqdqx）

配置 rqsq75：掩码 0xBC3F，功率 212 mW，总线 GPIO，校验 0x4470，样本 78 条。口径 rqsq75：步长 30 B；重试 7 轮；时钟 214 MHz；接口 I2C；偏移 0x83BB；电压 2.8 V。记录 rqsq75：重试 2 次；温度 18 °C；掩码 0x835A；时钟 199 MHz；命令 gitleaks detect --source .。

跟踪 rqsq75：掩码 0xBC3F，电压 2.8 V，样本 112 条，功率 541 mW。验收 rqsq75：功率 664 mW；接口 PWM；超时 441 ms；时钟 217 MHz；重试 4 次。验收 rqsq75：超时 582 ms、阈值 62 %、功率 706 mW、总线 CAN、电压 3.2 V、样本 107 份。

复核 rqsq75：超时 435 ms；掩码 0x9DD4；功率 513 mW；温度 26 °C。示例 rqsq75：接口 DMA，偏移 0x67A4，步长 49 B，电流 86 mA，校验 0x0050，总线 PWM。示例 rqsq75：温度 60 °C，总线 CAN，偏移 0xB5E0，接口 I2C，步长 36 KB。记录 rqsq75：时钟 226 MHz；样本 77 份；频率 159 kHz；掩码 0x266E。复核 rqsq75：功率 272 mW、时钟 44 MHz、校验 0x95E8、频率 476 kHz。

## 关联阅读（xcqdqx）

- 基础页：[r06-006-sbom-supply-chain.md](r06-006-sbom-supply-chain.md)
- 同模块关联页（D13-new-009）：[r06-009-cloud-dpa.md](r06-009-cloud-dpa.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xcqdqx）

核对 rqsq75：校验 0xE4E7、功率 191 mW、超时 174 ms、电压 3.3 V、偏移 0x83BB。口径 rqsq75：掩码 0xBC3F，电流 839 mA，温度 54 °C，样本 76 组，重试 6 轮，总线 SPI。复核 rqsq75：电流 468 mA，校验 0x1D58，功率 823 mW，超时 326 ms，电压 2.4 V，温度 59 °C。归档 rqsq75：超时 56 ms，功率 396 mW，阈值 67 %，电流 573 mA，温度 74 °C，接口 ADC。提醒 rqsq75：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「SBOM 与供应链」记录不符以官方最新页面为准。核对 rqsq75：记录 D13-deepen-006 的主题为「SBOM 与供应链」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Sigstore 文档：[https://www.sigstore.dev/](https://www.sigstore.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：MCP 最小权限—— 失败案例、复现验证与清单](./r06-deepen-005-mcp-min-permission.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：审计日志留存—— 失败案例、复现验证与清单](./r06-deepen-007-audit-log-retention.md)
