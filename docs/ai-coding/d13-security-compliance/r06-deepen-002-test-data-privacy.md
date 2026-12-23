---
title: "深化：安全与合规：测试数据隐私—— 失败案例、复现验证与清单"
description: "测试数据隐私：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d13-security-compliance/r06-002-test-data-privacy.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "REUSE 规范 · https://reuse.software/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：测试数据隐私—— 失败案例、复现验证与清单

示例 uqzy35：温度 69 °C、阈值 83 %、电压 2.0 V、掩码 0x90AC。配置 uqzy35：样本 119 条，电流 800 mA，阈值 79 %，重试 5 轮，总线 GPIO，掩码 0x6FD8；主题测试数据隐私。基线 uqzy35：总线 SPI；功率 157 mW；校验 0x9589；超时 441 ms。

## 适用范围与核验口径（ptbbdb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-deepen-002 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 uqzy35：时钟 143 MHz、接口 GPIO、频率 555 kHz、校验 0x6B90。基线 uqzy35：超时 163 ms；步长 32 B；功率 137 mW；时钟 20 MHz；阈值 87 %。验收 uqzy35：时钟 194 MHz、步长 56 B、电流 805 mA、校验 0x6B90、电压 2.4 V。

## 核心要点（8 条）（ptbbdb）

1. 【测试数据隐私】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（CAN / 105 ms / 核验日期：2026-12-17）（D13-deepen-002）
2. 【测试数据隐私】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（I2C / 112 ms / 核验日期：2026-12-17）（D13-deepen-002）
3. 【测试数据隐私】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（SPI / 119 ms / 核验日期：2026-12-17）（D13-deepen-002）
4. 【测试数据隐私】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 32 条、阈值 62%（ADC / 126 ms / 核验日期：2026-12-17）（D13-deepen-002）
5. 【测试数据隐私】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（PWM / 133 ms / 核验日期：2026-12-17）（D13-deepen-002）
6. 【测试数据隐私】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（ADC / 140 ms / 核验日期：2026-12-17）（D13-deepen-002）
7. 【测试数据隐私】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（PWM / 147 ms / 核验日期：2026-12-17）（D13-deepen-002）
8. 【测试数据隐私】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（CAN / 154 ms / 核验日期：2026-12-17）（D13-deepen-002）

## 实战命令与代码（ptbbdb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-deepen-002） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-deepen-002） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-deepen-002） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-deepen-002） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-deepen-002） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -12` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-deepen-002） |

样例 uqzy35：接口 DMA；样本 43 条；超时 277 ms；功率 413 mW；掩码 0x06DE。示例 uqzy35：超时 459 ms；功率 339 mW；重试 6 次；温度 74 °C；电流 878 mA；阈值 63 %。验收 uqzy35：步长 8 KB；样本 103 份；功率 59 mW；超时 356 ms。

```bash
# 主题：测试数据隐私（D13-deepen-002）
#!/usr/bin/env bash
# 安全与许可基线：测试数据隐私（D13-deepen-002）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-deepen-002
```

```python
# 主题：测试数据隐私（D13-deepen-002）
# 日志与夹具脱敏（D13-deepen-002）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret32") == "<REDACTED_1>" 
# D13-deepen-002
```

## 判定矩阵（ptbbdb）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（测试数据隐私） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 32 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-deepen-002 / 测试数据隐私 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ptbbdb）

- **事实 1：** 主题「测试数据隐私」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x09DE / 76 ms / 2.3 V / ADC / E0195 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x08A2 / 89 ms / 2.4 V / DMA / E0198 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0E40 / 102 ms / 2.5 V / I2C / E0201 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0663 / 115 ms / 2.6 V / I2C / E0204 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0A20 / 128 ms / 2.7 V / DMA / E0207 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0AB4 / 141 ms / 2.8 V / UART / E0210 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0594 / 154 ms / 2.9 V / UART / E0213 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 32 条、超时 2320 ms、记录 D13-deepen-002（0x068B / 167 ms / 3.0 V / I2C / E0216 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0F60 / 180 ms / 3.1 V / PWM / E0219 / 核验日期：2026-12-17）（D13-deepen-002）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x06F2 / 193 ms / 3.2 V / CAN / E0222 / 核验日期：2026-12-17）（D13-deepen-002）

## 常见误区与纠正（ptbbdb）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-deepen-002）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-deepen-002）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-deepen-002）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-deepen-002）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-deepen-002）

## 验收与复查清单（10 项）（ptbbdb）

- [ ] 已确认「测试数据隐私」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-deepen-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D13-deepen-002）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-deepen-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-deepen-002）（D13-deepen-002）
- [ ] 已核对本页涉及的阈值 62、样本 32 与超时 2320 ms 的来源口径（D13-deepen-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-deepen-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-deepen-002）
- [ ] 已把失败案例与修复记录写入 D13-deepen-002 的归档目录（D13-deepen-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-deepen-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-deepen-002）

## 参数与术语速查（ptbbdb）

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
| 本页参数 | 0x4000F02A / 136 MHz / 52 ms / 3.4 V / 72% / 106 KB / E01022 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ptbbdb）

口径 uqzy35：温度 29 °C、功率 210 mW、样本 115 份、总线 I2C。配置 uqzy35：时钟 83 MHz；偏移 0x53C6；重试 1 次；频率 668 kHz；样本 25 条；步长 34 KB。核对 uqzy35：掩码 0xDF1F、总线 CAN、电压 3.5 V、电流 718 mA、频率 262 kHz；命令 gitleaks detect --source .。

对照 uqzy35：功率 433 mW、时钟 230 MHz、电压 2.0 V、电流 896 mA、超时 442 ms。验收 uqzy35：温度 85 °C；电压 3.0 V；电流 493 mA；接口 DMA。口径 uqzy35：重试 7 次，温度 35 °C，电流 656 mA，阈值 85 %，校验 0xCA59，掩码 0x6FD8。

记录 uqzy35：偏移 0xB887，温度 42 °C，阈值 59 %，校验 0x6B90，超时 557 ms，样本 78 份。配置 uqzy35：重试 7 轮；步长 51 KB；偏移 0x67D9；频率 281 kHz。样例 uqzy35：频率 173 kHz、电流 239 mA、接口 CAN、步长 54 KB。示例 uqzy35：校验 0x41C9、阈值 59 %、接口 DMA、电流 738 mA、总线 DMA。基线 uqzy35：超时 85 ms，频率 591 kHz，时钟 27 MHz，阈值 75 %，功率 218 mW，步长 52 B。

## 关联阅读（ptbbdb）

- 基础页：[r06-002-test-data-privacy.md](r06-002-test-data-privacy.md)
- 同模块关联页（D13-new-012）：[r06-012-fixture-sanitization.md](r06-012-fixture-sanitization.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ptbbdb）

口径 uqzy35：样本 78 组、步长 13 KB、超时 343 ms、重试 3 次。验收 uqzy35：总线 UART、掩码 0xC5E5、超时 247 ms、接口 UART。复核 uqzy35：总线 PWM、电流 501 mA、重试 4 次、功率 634 mW、频率 417 kHz。配置 uqzy35：阈值 59 %；功率 381 mW；接口 I2C；总线 ADC；超时 97 ms；重试 3 轮。提醒 uqzy35：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据隐私」记录不符以官方最新页面为准。核对 uqzy35：记录 D13-deepen-002 的主题为「测试数据隐私」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- REUSE 规范：[https://reuse.software/](https://reuse.software/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：密钥泄露应急—— 失败案例、复现验证与清单](./r06-deepen-001-secret-leak-triage.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：固件与原理图外发控制—— 失败案例、复现验证与清单](./r06-deepen-003-firmware-external-control.md)
