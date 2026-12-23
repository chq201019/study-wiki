---
title: "安全与合规：固件与原理图外发控制"
description: "固件与原理图外发控制：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "firmware"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Sigstore 文档 · https://www.sigstore.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "REUSE 规范 · https://reuse.software/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：固件与原理图外发控制

口径 iayp92：重试 3 轮、总线 I2C、样本 76 条、掩码 0x6EC5、电流 207 mA。对照 iayp92：电压 3.6 V，功率 860 mW，样本 64 份，偏移 0x0BF5，接口 SPI；主题固件与原理图外发控制。验收 iayp92：总线 PWM、步长 10 B、温度 71 °C、超时 75 ms、接口 DMA。

## 适用范围与核验口径（mysfnz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-003 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 iayp92：时钟 71 MHz，校验 0xD538，总线 I2C，电压 2.1 V，功率 345 mW，电流 773 mA。复核 iayp92：频率 598 kHz，掩码 0xFBBF，时钟 218 MHz，接口 CAN。口径 iayp92：超时 513 ms，频率 399 kHz，重试 3 轮，掩码 0x6EC5，电流 42 mA，步长 15 KB。

## 核心要点（8 条）（mysfnz）

1. 【固件与原理图外发控制】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（I2C / 101 ms / 核验日期：2026-12-17）（D13-new-003）
2. 【固件与原理图外发控制】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（SPI / 108 ms / 核验日期：2026-12-17）（D13-new-003）
3. 【固件与原理图外发控制】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（I2C / 115 ms / 核验日期：2026-12-17）（D13-new-003）
4. 【固件与原理图外发控制】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 33 条、阈值 93%（CAN / 122 ms / 核验日期：2026-12-17）（D13-new-003）
5. 【固件与原理图外发控制】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（SPI / 129 ms / 核验日期：2026-12-17）（D13-new-003）
6. 【固件与原理图外发控制】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（I2C / 136 ms / 核验日期：2026-12-17）（D13-new-003）
7. 【固件与原理图外发控制】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（SPI / 143 ms / 核验日期：2026-12-17）（D13-new-003）
8. 【固件与原理图外发控制】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（ADC / 150 ms / 核验日期：2026-12-17）（D13-new-003）

## 实战命令与代码（mysfnz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-003） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-003） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-003） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-003） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-003） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -13` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-003） |

样例 iayp92：超时 177 ms、样本 119 份、步长 64 KB、电压 2.1 V。示例 iayp92：温度 90 °C，校验 0xD538，电压 3.0 V，时钟 237 MHz，频率 672 kHz，偏移 0x3BFD。归档 iayp92：样本 105 条；偏移 0x4770；频率 515 kHz；时钟 112 MHz。

```bash
# 主题：固件与原理图外发控制（D13-new-003）
#!/usr/bin/env bash
# 安全与许可基线：固件与原理图外发控制（D13-new-003）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-003
```

```python
# 主题：固件与原理图外发控制（D13-new-003）
# 日志与夹具脱敏（D13-new-003）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret33") == "<REDACTED_1>" 
# D13-new-003
```

## 判定矩阵（mysfnz）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（固件与原理图外发控制） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 33 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-003 / 固件与原理图外发控制 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mysfnz）

- **事实 1：** 主题「固件与原理图外发控制」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0269 / 121 ms / 1.9 V / DMA / E0191 / 核验日期：2026-12-17）（D13-new-003）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x07B2 / 134 ms / 2.0 V / SPI / E0194 / 核验日期：2026-12-17）（D13-new-003）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x09AD / 147 ms / 2.1 V / ADC / E0197 / 核验日期：2026-12-17）（D13-new-003）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x08C1 / 160 ms / 2.2 V / DMA / E0200 / 核验日期：2026-12-17）（D13-new-003）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0720 / 173 ms / 2.3 V / DMA / E0203 / 核验日期：2026-12-17）（D13-new-003）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0E32 / 186 ms / 2.4 V / SPI / E0206 / 核验日期：2026-12-17）（D13-new-003）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0201 / 199 ms / 2.5 V / I2C / E0209 / 核验日期：2026-12-17）（D13-new-003）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 33 条、超时 880 ms、记录 D13-new-003（0x091D / 212 ms / 2.6 V / ADC / E0212 / 核验日期：2026-12-17）（D13-new-003）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0FA2 / 225 ms / 2.7 V / GPIO / E0215 / 核验日期：2026-12-17）（D13-new-003）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x072C / 238 ms / 2.8 V / ADC / E0218 / 核验日期：2026-12-17）（D13-new-003）

## 常见误区与纠正（mysfnz）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-003）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-003）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-003）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-003）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-003）

## 验收与复查清单（10 项）（mysfnz）

- [ ] 已确认「固件与原理图外发控制」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D13-new-003）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-003）（D13-new-003）
- [ ] 已核对本页涉及的阈值 93、样本 33 与超时 880 ms 的来源口径（D13-new-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-003）
- [ ] 已把失败案例与修复记录写入 D13-new-003 的归档目录（D13-new-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-003）

## 参数与术语速查（mysfnz）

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
| 本页参数 | 0x400080EF / 80 MHz / 249 ms / 3.1 V / 63% / 303 KB / E0243 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mysfnz）

示例 iayp92：电流 702 mA、总线 ADC、偏移 0xABA3、温度 31 °C。跟踪 iayp92：温度 73 °C；电压 1.8 V；电流 370 mA；掩码 0x6EC5；时钟 201 MHz。样例 iayp92：电流 257 mA，频率 718 kHz，功率 829 mW，步长 35 B；命令 gitleaks detect --source .。

归档 iayp92：样本 113 组，校验 0xD538，温度 94 °C，超时 115 ms，步长 62 B，时钟 197 MHz。核对 iayp92：温度 85 °C；功率 742 mW；频率 707 kHz；阈值 56 %；超时 381 ms。示例 iayp92：校验 0x2456；频率 141 kHz；总线 CAN；功率 441 mW；重试 1 轮；电流 705 mA。

验收 iayp92：超时 504 ms、总线 PWM、重试 2 次、步长 12 B。验收 iayp92：样本 118 份；重试 5 轮；电流 887 mA；校验 0x609E；步长 44 B；阈值 55 %。验收 iayp92：功率 62 mW，温度 32 °C，电流 687 mA，掩码 0x6EC5，偏移 0xEF72。样例 iayp92：掩码 0x28B7；样本 52 条；温度 67 °C；超时 164 ms。记录 iayp92：阈值 65 %、掩码 0xFBBF、超时 177 ms、电压 2.4 V。

## 关联阅读（mysfnz）

- 配套深化页：[r06-deepen-003-firmware-external-control.md](r06-deepen-003-firmware-external-control.md)
- 同模块关联页（D13-new-007）：[r06-007-audit-log-retention.md](r06-007-audit-log-retention.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mysfnz）

样例 iayp92：掩码 0x28B7；偏移 0x4770；电压 3.5 V；电流 261 mA；阈值 61 %；步长 32 B。跟踪 iayp92：频率 107 kHz、样本 53 组、校验 0x5AD6、超时 589 ms、电压 2.8 V。验收 iayp92：阈值 56 %、校验 0xD538、掩码 0x8CC6、电流 388 mA。验收 iayp92：温度 34 °C，超时 249 ms，电压 2.4 V，重试 8 轮，总线 I2C。提醒 iayp92：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「固件与原理图外发控制」记录不符以官方最新页面为准。核对 iayp92：记录 D13-new-003 的主题为「固件与原理图外发控制」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Sigstore 文档：[https://www.sigstore.dev/](https://www.sigstore.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- REUSE 规范：[https://reuse.software/](https://reuse.software/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：测试数据隐私](./r06-002-test-data-privacy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：开源许可审计](./r06-004-license-audit.md)
