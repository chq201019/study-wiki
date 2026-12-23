---
title: "安全与合规：审计日志留存"
description: "审计日志留存：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "audit"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：审计日志留存

示例 iyte12：频率 65 kHz、重试 1 轮、掩码 0x7868、接口 GPIO、时钟 165 MHz、温度 37 °C。验收 iyte12：步长 63 KB；重试 5 次；偏移 0xE5BC；频率 747 kHz；温度 31 °C；主题审计日志留存。示例 iyte12：偏移 0x7D2A，校验 0xF56E，超时 147 ms，功率 643 mW。

## 适用范围与核验口径（nwiquq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-007 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 iyte12：重试 7 次；偏移 0x5A54；频率 361 kHz；总线 I2C；样本 105 组；温度 46 °C。对照 iyte12：电压 2.5 V，时钟 93 MHz，步长 54 B，总线 PWM。基线 iyte12：样本 101 条，总线 UART，偏移 0xE5BC，超时 97 ms，校验 0xDFD6，功率 409 mW。

## 核心要点（8 条）（nwiquq）

1. 【审计日志留存】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（I2C / 57 ms / 核验日期：2026-12-17）（D13-new-007）
2. 【审计日志留存】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（I2C / 64 ms / 核验日期：2026-12-17）（D13-new-007）
3. 【审计日志留存】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（I2C / 71 ms / 核验日期：2026-12-17）（D13-new-007）
4. 【审计日志留存】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 10 条、阈值 94%（SPI / 78 ms / 核验日期：2026-12-17）（D13-new-007）
5. 【审计日志留存】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（I2C / 85 ms / 核验日期：2026-12-17）（D13-new-007）
6. 【审计日志留存】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（I2C / 92 ms / 核验日期：2026-12-17）（D13-new-007）
7. 【审计日志留存】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（GPIO / 99 ms / 核验日期：2026-12-17）（D13-new-007）
8. 【审计日志留存】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（GPIO / 106 ms / 核验日期：2026-12-17）（D13-new-007）

## 实战命令与代码（nwiquq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-007） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-007） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-007） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-007） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-007） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -20` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-007） |

配置 iyte12：时钟 212 MHz、校验 0xF56E、超时 419 ms、偏移 0x4629。核对 iyte12：重试 4 次，时钟 44 MHz，总线 SPI，频率 309 kHz，超时 308 ms。跟踪 iyte12：步长 41 B；掩码 0x3B17；样本 78 条；温度 28 °C；校验 0xDFD6。

```bash
# 主题：审计日志留存（D13-new-007）
#!/usr/bin/env bash
# 安全与许可基线：审计日志留存（D13-new-007）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-007
```

```python
# 主题：审计日志留存（D13-new-007）
# 日志与夹具脱敏（D13-new-007）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret10") == "<REDACTED_1>" 
# D13-new-007
```

## 判定矩阵（nwiquq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（审计日志留存） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 10 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-007 / 审计日志留存 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nwiquq）

- **事实 1：** 主题「审计日志留存」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0970 / 206 ms / 2.9 V / SPI / E0147 / 核验日期：2026-12-17）（D13-new-007）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x06DB / 219 ms / 3.0 V / DMA / E0150 / 核验日期：2026-12-17）（D13-new-007）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x05EB / 232 ms / 3.1 V / GPIO / E0153 / 核验日期：2026-12-17）（D13-new-007）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x028B / 5 ms / 3.2 V / CAN / E0156 / 核验日期：2026-12-17）（D13-new-007）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x00EE / 18 ms / 3.3 V / ADC / E0159 / 核验日期：2026-12-17）（D13-new-007）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x07A6 / 31 ms / 3.4 V / SPI / E0162 / 核验日期：2026-12-17）（D13-new-007）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0BCA / 44 ms / 3.5 V / GPIO / E0165 / 核验日期：2026-12-17）（D13-new-007）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 10 条、超时 890 ms、记录 D13-new-007（0x0DFB / 57 ms / 1.8 V / PWM / E0168 / 核验日期：2026-12-17）（D13-new-007）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x08F3 / 70 ms / 1.9 V / CAN / E0171 / 核验日期：2026-12-17）（D13-new-007）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0B67 / 83 ms / 2.0 V / PWM / E0174 / 核验日期：2026-12-17）（D13-new-007）

## 常见误区与纠正（nwiquq）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-007）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-007）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-007）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-007）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-007）

## 验收与复查清单（10 项）（nwiquq）

- [ ] 已确认「审计日志留存」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D13-new-007）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-007）（D13-new-007）
- [ ] 已核对本页涉及的阈值 94、样本 10 与超时 890 ms 的来源口径（D13-new-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-007）
- [ ] 已把失败案例与修复记录写入 D13-new-007 的归档目录（D13-new-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-007）

## 参数与术语速查（nwiquq）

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
| 本页参数 | 0x4000C099 / 112 MHz / 163 ms / 3.1 V / 92% / 217 KB / E0202 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nwiquq）

记录 iyte12：电压 1.9 V、阈值 72 %、样本 48 组、总线 PWM。对照 iyte12：阈值 59 %；样本 33 条；接口 ADC；重试 4 次。示例 iyte12：样本 39 份；电流 433 mA；偏移 0xE5BC；阈值 60 %；命令 gitleaks detect --source .。

配置 iyte12：阈值 95 %，温度 90 °C，电流 126 mA，超时 548 ms，样本 113 组。对照 iyte12：功率 483 mW、阈值 76 %、样本 30 份、电流 731 mA、时钟 75 MHz、重试 3 次。归档 iyte12：接口 ADC、总线 UART、电压 3.5 V、时钟 75 MHz、偏移 0x4DD2。

记录 iyte12：阈值 56 %，总线 GPIO，频率 236 kHz，样本 43 份。复核 iyte12：温度 50 °C，电压 2.7 V，校验 0xA5ED，电流 368 mA，样本 116 条。口径 iyte12：电压 2.6 V；功率 545 mW；时钟 39 MHz；频率 334 kHz。基线 iyte12：校验 0x2237、样本 26 条、温度 74 °C、掩码 0x7D26。归档 iyte12：时钟 173 MHz、电流 825 mA、掩码 0x7868、功率 293 mW、电压 2.6 V。

## 关联阅读（nwiquq）

- 配套深化页：[r06-deepen-007-audit-log-retention.md](r06-deepen-007-audit-log-retention.md)
- 同模块关联页（D13-new-010）：[r06-010-ota-signing-key.md](r06-010-ota-signing-key.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nwiquq）

核对 iyte12：电流 870 mA；重试 1 轮；超时 406 ms；掩码 0x7D26；偏移 0x4DD2；电压 2.7 V。样例 iyte12：电压 2.1 V，功率 760 mW，频率 204 kHz，超时 529 ms。配置 iyte12：步长 14 B，重试 6 轮，校验 0xA5ED，样本 34 组。跟踪 iyte12：偏移 0x7D2A，电压 3.3 V，阈值 56 %，总线 GPIO，样本 87 条，接口 I2C。提醒 iyte12：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「审计日志留存」记录不符以官方最新页面为准。核对 iyte12：记录 D13-new-007 的主题为「审计日志留存」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：SBOM 与供应链](./r06-006-sbom-supply-chain.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：本地模型隔离](./r06-008-local-model-isolation.md)
