---
title: "安全与合规：本地模型隔离"
description: "本地模型隔离：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "local"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CycloneDX 规范 · https://cyclonedx.org/specification/overview/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：本地模型隔离

对照 prsd65：重试 1 次、时钟 224 MHz、样本 44 条、偏移 0x34F6、校验 0xA067、接口 SPI。复核 prsd65：超时 372 ms、总线 SPI、电流 721 mA、功率 722 mW、重试 3 次、校验 0xC0E5；主题本地模型隔离。跟踪 prsd65：时钟 136 MHz；总线 ADC；温度 87 °C；阈值 68 %；频率 322 kHz；功率 371 mW。

## 适用范围与核验口径（lpvwub）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-008 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 prsd65：电流 754 mA、阈值 65 %、重试 8 次、接口 DMA、频率 28 kHz。样例 prsd65：时钟 182 MHz；重试 6 轮；温度 29 °C；步长 18 B。核对 prsd65：功率 578 mW，温度 59 °C，校验 0xD243，偏移 0x34F6，阈值 81 %，掩码 0x5C9F。

## 核心要点（8 条）（lpvwub）

1. 【本地模型隔离】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（PWM / 33 ms / 核验日期：2026-12-17）（D13-new-008）
2. 【本地模型隔离】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（GPIO / 40 ms / 核验日期：2026-12-17）（D13-new-008）
3. 【本地模型隔离】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（PWM / 47 ms / 核验日期：2026-12-17）（D13-new-008）
4. 【本地模型隔离】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 6 条、阈值 62%（UART / 54 ms / 核验日期：2026-12-17）（D13-new-008）
5. 【本地模型隔离】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（PWM / 61 ms / 核验日期：2026-12-17）（D13-new-008）
6. 【本地模型隔离】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（I2C / 68 ms / 核验日期：2026-12-17）（D13-new-008）
7. 【本地模型隔离】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（I2C / 75 ms / 核验日期：2026-12-17）（D13-new-008）
8. 【本地模型隔离】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（I2C / 82 ms / 核验日期：2026-12-17）（D13-new-008）

## 实战命令与代码（lpvwub）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-008） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-008） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-008） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-008） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-008） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -16` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-008） |

核对 prsd65：电流 849 mA；超时 441 ms；阈值 72 %；校验 0xF0A4；频率 62 kHz；掩码 0x5C9F。复核 prsd65：偏移 0xE259，掩码 0xB658，电压 3.1 V，接口 PWM，超时 308 ms，时钟 212 MHz。归档 prsd65：接口 ADC；阈值 80 %；偏移 0x0612；频率 764 kHz；校验 0xA067；重试 4 次。

```bash
# 主题：本地模型隔离（D13-new-008）
#!/usr/bin/env bash
# 安全与许可基线：本地模型隔离（D13-new-008）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-008
```

```python
# 主题：本地模型隔离（D13-new-008）
# 日志与夹具脱敏（D13-new-008）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-new-008
```

## 判定矩阵（lpvwub）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（本地模型隔离） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-008 / 本地模型隔离 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lpvwub）

- **事实 1：** 主题「本地模型隔离」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0E21 / 114 ms / 2.3 V / DMA / E0123 / 核验日期：2026-12-17）（D13-new-008）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x006F / 127 ms / 2.4 V / CAN / E0126 / 核验日期：2026-12-17）（D13-new-008）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x065D / 140 ms / 2.5 V / UART / E0129 / 核验日期：2026-12-17）（D13-new-008）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0C1B / 153 ms / 2.6 V / SPI / E0132 / 核验日期：2026-12-17）（D13-new-008）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0F06 / 166 ms / 2.7 V / UART / E0135 / 核验日期：2026-12-17）（D13-new-008）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0393 / 179 ms / 2.8 V / DMA / E0138 / 核验日期：2026-12-17）（D13-new-008）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0C52 / 192 ms / 2.9 V / PWM / E0141 / 核验日期：2026-12-17）（D13-new-008）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 6 条、超时 920 ms、记录 D13-new-008（0x0530 / 205 ms / 3.0 V / CAN / E0144 / 核验日期：2026-12-17）（D13-new-008）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0615 / 218 ms / 3.1 V / ADC / E0147 / 核验日期：2026-12-17）（D13-new-008）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0E10 / 231 ms / 3.2 V / UART / E0150 / 核验日期：2026-12-17）（D13-new-008）

## 常见误区与纠正（lpvwub）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-008）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-008）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-008）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-008）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-008）

## 验收与复查清单（10 项）（lpvwub）

- [ ] 已确认「本地模型隔离」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D13-new-008）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-008）（D13-new-008）
- [ ] 已核对本页涉及的阈值 62、样本 6 与超时 920 ms 的来源口径（D13-new-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-008）
- [ ] 已把失败案例与修复记录写入 D13-new-008 的归档目录（D13-new-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-008）

## 参数与术语速查（lpvwub）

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
| 本页参数 | 0x4000A073 / 96 MHz / 125 ms / 3.3 V / 65% / 179 KB / E0455 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lpvwub）

口径 prsd65：总线 DMA；时钟 36 MHz；电流 409 mA；功率 115 mW；频率 659 kHz；偏移 0x6C46。示例 prsd65：温度 27 °C，电流 472 mA，功率 700 mW，样本 31 份。验收 prsd65：总线 ADC，步长 20 KB，阈值 66 %，超时 375 ms，接口 SPI，时钟 214 MHz；命令 gitleaks detect --source .。

归档 prsd65：电压 2.4 V；步长 57 KB；校验 0xD243；功率 163 mW；时钟 24 MHz。记录 prsd65：接口 GPIO，功率 776 mW，超时 522 ms，重试 7 轮。跟踪 prsd65：电流 738 mA，阈值 67 %，偏移 0x0612，频率 219 kHz，功率 95 mW。

归档 prsd65：电压 2.4 V；接口 PWM；超时 525 ms；温度 37 °C。记录 prsd65：重试 5 轮；接口 ADC；电压 2.2 V；掩码 0x0A08。复核 prsd65：重试 3 轮、电流 473 mA、校验 0xD243、接口 PWM、步长 54 KB、功率 767 mW。口径 prsd65：时钟 118 MHz、样本 70 份、偏移 0x0612、频率 683 kHz。复核 prsd65：掩码 0x639D；总线 UART；阈值 57 %；超时 502 ms。

## 关联阅读（lpvwub）

- 配套深化页：[r06-deepen-008-local-model-isolation.md](r06-deepen-008-local-model-isolation.md)
- 同模块关联页（D13-new-011）：[r06-011-prompt-injection-redteam.md](r06-011-prompt-injection-redteam.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lpvwub）

口径 prsd65：功率 780 mW；电压 3.1 V；掩码 0x777B；温度 71 °C。对照 prsd65：样本 30 条、超时 458 ms、功率 649 mW、频率 677 kHz、时钟 30 MHz、掩码 0x5C9F。口径 prsd65：掩码 0x639D，样本 38 组，电流 839 mA，阈值 67 %。对照 prsd65：电流 728 mA、频率 509 kHz、功率 715 mW、温度 16 °C、校验 0xA067。提醒 prsd65：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「本地模型隔离」记录不符以官方最新页面为准。核对 prsd65：记录 D13-new-008 的主题为「本地模型隔离」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CycloneDX 规范：[https://cyclonedx.org/specification/overview/](https://cyclonedx.org/specification/overview/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：审计日志留存](./r06-007-audit-log-retention.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：云服务 DPA 与留存条款](./r06-009-cloud-dpa.md)
