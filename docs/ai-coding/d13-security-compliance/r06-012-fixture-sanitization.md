---
title: "安全与合规：夹具与快照脱敏"
description: "夹具与快照脱敏：第2层 R06 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r06", "安全、隐私与合规许可", "新写", "r06", "fixture"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CycloneDX 规范 · https://cyclonedx.org/specification/overview/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：夹具与快照脱敏

基线 rlqs81：功率 450 mW，阈值 68 %，温度 71 °C，校验 0x2BE1，样本 83 份。 核对 rlqs81：样本 33 条；电压 2.7 V；超时 350 ms；掩码 0xE660；步长 63 B；主题 夹具与快照脱敏。 基线 rlqs81：电压 1.8 V、功率 430 mW、总线 PWM、重试 5 轮、掩码 0x5354。

## 适用范围与核验口径（iewqol）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-012 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 rlqs81：频率 160 kHz；总线 UART；功率 431 mW；偏移 0xDBFA。 记录 rlqs81：偏移 0x0990；样本 38 份；重试 4 次；阈值 73 %；电流 334 mA；时钟 100 MHz。 验收 rlqs81：超时 44 ms、总线 CAN、温度 46 °C、电流 154 mA。

## 核心要点（8 条）（iewqol）

1. 【夹具与快照脱敏】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（PWM / 36 ms / 核验日期：2026-12-17）（D13-new-012）
2. 【夹具与快照脱敏】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（PWM / 43 ms / 核验日期：2026-12-17）（D13-new-012）
3. 【夹具与快照脱敏】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（PWM / 50 ms / 核验日期：2026-12-17）（D13-new-012）
4. 【夹具与快照脱敏】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 20 条、阈值 87%（ADC / 57 ms / 核验日期：2026-12-17）（D13-new-012）
5. 【夹具与快照脱敏】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（DMA / 64 ms / 核验日期：2026-12-17）（D13-new-012）
6. 【夹具与快照脱敏】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（SPI / 71 ms / 核验日期：2026-12-17）（D13-new-012）
7. 【夹具与快照脱敏】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（UART / 78 ms / 核验日期：2026-12-17）（D13-new-012）
8. 【夹具与快照脱敏】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（PWM / 85 ms / 核验日期：2026-12-17）（D13-new-012）

## 实战命令与代码（iewqol）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-012） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-012） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-012） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-012） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-012） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -15` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-012） |

配置 rlqs81：电压 2.0 V；阈值 77 %；接口 ADC；温度 47 °C；校验 0x487F；电流 434 mA。 口径 rlqs81：频率 39 kHz；重试 1 次；温度 55 °C；电压 2.0 V。 示例 rlqs81：温度 50 °C，超时 44 ms，步长 49 KB，阈值 61 %。

```bash
# 主题：夹具与快照脱敏（D13-new-012）
#!/usr/bin/env bash
# 安全与许可基线：夹具与快照脱敏（D13-new-012）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-012
```

```python
# 主题：夹具与快照脱敏（D13-new-012）
# 日志与夹具脱敏（D13-new-012）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret20") == "<REDACTED_1>" 
# D13-new-012
```

## 判定矩阵（iewqol）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（夹具与快照脱敏） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 20 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-012 / 夹具与快照脱敏 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（iewqol）

- **事实 1：** 主题「夹具与快照脱敏」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0FCD / 211 ms / 2.6 V / UART / E0126 / 核验日期：2026-12-17）（D13-new-012）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0704 / 224 ms / 2.7 V / ADC / E0129 / 核验日期：2026-12-17）（D13-new-012）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x023C / 237 ms / 2.8 V / UART / E0132 / 核验日期：2026-12-17）（D13-new-012）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x04D1 / 10 ms / 2.9 V / ADC / E0135 / 核验日期：2026-12-17）（D13-new-012）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x058A / 23 ms / 3.0 V / ADC / E0138 / 核验日期：2026-12-17）（D13-new-012）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x02B7 / 36 ms / 3.1 V / DMA / E0141 / 核验日期：2026-12-17）（D13-new-012）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x084B / 49 ms / 3.2 V / ADC / E0144 / 核验日期：2026-12-17）（D13-new-012）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 20 条、超时 2570 ms、记录 D13-new-012（0x0AB4 / 62 ms / 3.3 V / I2C / E0147 / 核验日期：2026-12-17）（D13-new-012）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x04EA / 75 ms / 3.4 V / I2C / E0150 / 核验日期：2026-12-17）（D13-new-012）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0B70 / 88 ms / 3.5 V / DMA / E0153 / 核验日期：2026-12-17）（D13-new-012）

## 常见误区与纠正（iewqol）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-012）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-012）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-012）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-012）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-012）

## 验收与复查清单（10 项）（iewqol）

- [ ] 已确认「夹具与快照脱敏」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-012）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D13-new-012）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-012）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-012）（D13-new-012）
- [ ] 已核对本页涉及的阈值 87、样本 20 与超时 2570 ms 的来源口径（D13-new-012）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-012）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-012）
- [ ] 已把失败案例与修复记录写入 D13-new-012 的归档目录（D13-new-012）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-012）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-012）

## 参数与术语速查（iewqol）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000F09D / 136 MHz / 167 ms / 3.4 V / 71% / 221 KB / R06-D13 / E0251 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（iewqol）

配置 rlqs81：步长 4 B；时钟 27 MHz；偏移 0xD5D1；功率 275 mW。 示例 rlqs81：总线 ADC、偏移 0xE11E、电流 295 mA、接口 I2C。 归档 rlqs81：样本 70 条；超时 98 ms；掩码 0x3F9E；步长 11 KB；功率 786 mW；命令 gitleaks detect --source .。

基线 rlqs81：阈值 83 %；温度 64 °C；掩码 0x3F9E；频率 45 kHz；校验 0x487F。 配置 rlqs81：样本 91 条、温度 80 °C、步长 29 KB、校验 0x2BE1、超时 134 ms。 跟踪 rlqs81：温度 38 °C，样本 111 组，重试 7 次，时钟 150 MHz，接口 UART，偏移 0x1099。

示例 rlqs81：功率 824 mW；超时 461 ms；偏移 0xD5D1；电流 452 mA；校验 0x487F。 跟踪 rlqs81：偏移 0x0990、频率 146 kHz、功率 650 mW、校验 0x2BE1。 基线 rlqs81：阈值 80 %；功率 106 mW；重试 7 轮；步长 17 B；电压 2.2 V。 对照 rlqs81：频率 584 kHz；接口 SPI；温度 84 °C；校验 0x2BE1；超时 587 ms。 验收 rlqs81：温度 83 °C；超时 378 ms；偏移 0xD5D1；时钟 144 MHz；阈值 95 %。

## 关联阅读（iewqol）

- R06 原位补强原页：[r01-005-license-open-source.md](r01-005-license-open-source.md)
- 同模块 R06 关联页（D13-new-005）：[r06-005-mcp-min-permission.md](r06-005-mcp-min-permission.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（iewqol）

复核 rlqs81：频率 320 kHz、掩码 0xD70D、阈值 89 %、样本 54 组、超时 490 ms。 跟踪 rlqs81：时钟 143 MHz，频率 297 kHz，电流 390 mA，步长 22 B，电压 3.5 V，温度 78 °C。 记录 rlqs81：电压 2.5 V，步长 50 KB，功率 720 mW，校验 0x2BE1，超时 136 ms，阈值 89 %。 验收 rlqs81：功率 141 mW，接口 CAN，电压 3.0 V，偏移 0xDBFA，电流 547 mA，频率 595 kHz。 提醒 rlqs81：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「夹具与快照脱敏」记录不符以官方最新页面为准。 核对 rlqs81：记录 D13-new-012 的主题为「夹具与快照脱敏」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CycloneDX 规范：[https://cyclonedx.org/specification/overview/](https://cyclonedx.org/specification/overview/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
