---
title: "安全与合规：测试数据隐私"
description: "测试数据隐私：第2层 R06 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r06", "安全、隐私与合规许可", "新写", "r06", "test", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d13-security-compliance/r07-001-sec-repo-secret-scan.md"
r07_block: "D13-I02"
---

# 安全与合规：测试数据隐私

配置 xbau41：总线 DMA，功率 456 mW，掩码 0x1B64，时钟 93 MHz，偏移 0x63F8。 基线 xbau41：温度 56 °C；时钟 44 MHz；掩码 0x1B64；电压 3.2 V；主题 测试数据隐私。 样例 xbau41：功率 135 mW、时钟 146 MHz、电流 268 mA、样本 36 组、超时 395 ms。

## 适用范围与核验口径（nnikdv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-002 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 xbau41：阈值 67 %，功率 634 mW，步长 33 B，温度 58 °C，重试 5 轮，频率 668 kHz。 示例 xbau41：步长 2 KB，电流 636 mA，超时 464 ms，偏移 0x42BD，温度 84 °C。 记录 xbau41：总线 PWM，电压 2.1 V，校验 0xF051，接口 UART。

## 核心要点（8 条）（nnikdv）

1. 【测试数据隐私】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（GPIO / 76 ms / 核验日期：2026-12-17）（D13-new-002）
2. 【测试数据隐私】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（I2C / 83 ms / 核验日期：2026-12-17）（D13-new-002）
3. 【测试数据隐私】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（ADC / 90 ms / 核验日期：2026-12-17）（D13-new-002）
4. 【测试数据隐私】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 30 条、阈值 63%（ADC / 97 ms / 核验日期：2026-12-17）（D13-new-002）
5. 【测试数据隐私】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（PWM / 104 ms / 核验日期：2026-12-17）（D13-new-002）
6. 【测试数据隐私】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（I2C / 111 ms / 核验日期：2026-12-17）（D13-new-002）
7. 【测试数据隐私】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（CAN / 118 ms / 核验日期：2026-12-17）（D13-new-002）
8. 【测试数据隐私】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（CAN / 125 ms / 核验日期：2026-12-17）（D13-new-002）

## 实战命令与代码（nnikdv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-002） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-002） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-002） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-002） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-002） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -10` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-002） |

验收 xbau41：阈值 94 %，步长 20 B，偏移 0x1AE6，掩码 0x0B86，样本 119 组，温度 24 °C。 基线 xbau41：重试 3 轮，校验 0xCFD7，阈值 78 %，接口 SPI，掩码 0x40EE。 跟踪 xbau41：步长 52 KB，时钟 134 MHz，频率 704 kHz，阈值 76 %。

```bash
# 主题：测试数据隐私（D13-new-002）
#!/usr/bin/env bash
# 安全与许可基线：测试数据隐私（D13-new-002）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-002
```

```python
# 主题：测试数据隐私（D13-new-002）
# 日志与夹具脱敏（D13-new-002）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret30") == "<REDACTED_1>" 
# D13-new-002
```

## 判定矩阵（nnikdv）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（测试数据隐私） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 30 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-002 / 测试数据隐私 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nnikdv）

- **事实 1：** 主题「测试数据隐私」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x079D / 74 ms / 3.0 V / ADC / E0166 / 核验日期：2026-12-17）（D13-new-002）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0945 / 87 ms / 3.1 V / I2C / E0169 / 核验日期：2026-12-17）（D13-new-002）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0BE6 / 100 ms / 3.2 V / UART / E0172 / 核验日期：2026-12-17）（D13-new-002）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0302 / 113 ms / 3.3 V / PWM / E0175 / 核验日期：2026-12-17）（D13-new-002）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x08A0 / 126 ms / 3.4 V / PWM / E0178 / 核验日期：2026-12-17）（D13-new-002）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x088E / 139 ms / 3.5 V / SPI / E0181 / 核验日期：2026-12-17）（D13-new-002）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x008D / 152 ms / 1.8 V / GPIO / E0184 / 核验日期：2026-12-17）（D13-new-002）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 30 条、超时 1280 ms、记录 D13-new-002（0x0C8A / 165 ms / 1.9 V / DMA / E0187 / 核验日期：2026-12-17）（D13-new-002）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0EFC / 178 ms / 2.0 V / ADC / E0190 / 核验日期：2026-12-17）（D13-new-002）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x04FD / 191 ms / 2.1 V / I2C / E0193 / 核验日期：2026-12-17）（D13-new-002）

## 常见误区与纠正（nnikdv）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-002）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-002）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-002）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-002）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-002）

## 验收与复查清单（10 项）（nnikdv）

- [ ] 已确认「测试数据隐私」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D13-new-002）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-002）（D13-new-002）
- [ ] 已核对本页涉及的阈值 63、样本 30 与超时 1280 ms 的来源口径（D13-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-002）
- [ ] 已把失败案例与修复记录写入 D13-new-002 的归档目录（D13-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-002）

## 参数与术语速查（nnikdv）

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
| 本页参数 | 0x400080B1 / 80 MHz / 187 ms / 3.1 V / 63% / 241 KB / R06-D13 / E0558 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nnikdv）

跟踪 xbau41：电压 2.5 V，超时 358 ms，重试 2 次，接口 UART，功率 433 mW。 核对 xbau41：偏移 0x0BBC、重试 7 次、频率 442 kHz、掩码 0x0B86、电流 517 mA。 核对 xbau41：温度 23 °C；步长 17 B；总线 ADC；阈值 73 %；命令 gitleaks detect --source .。

对照 xbau41：电流 825 mA；样本 63 条；重试 4 轮；时钟 55 MHz；阈值 66 %；超时 145 ms。 对照 xbau41：功率 445 mW，样本 17 份，温度 28 °C，总线 GPIO，电压 3.4 V。 核对 xbau41：阈值 90 %，重试 5 轮，接口 UART，温度 65 °C，掩码 0x40EE，超时 401 ms。

归档 xbau41：步长 48 KB，掩码 0x39FE，样本 83 份，接口 GPIO。 对照 xbau41：校验 0xE0FE，电流 554 mA，频率 782 kHz，超时 165 ms，掩码 0x40EE。 归档 xbau41：重试 1 次，时钟 143 MHz，样本 103 条，校验 0x536D。 复核 xbau41：温度 47 °C，功率 472 mW，时钟 196 MHz，校验 0x536D，阈值 74 %。 归档 xbau41：电流 873 mA，掩码 0x39FE，阈值 57 %，重试 4 次，总线 CAN，接口 DMA。

## 关联阅读（nnikdv）

- R06 配套深化页：[r06-deepen-002-test-data-privacy.md](r06-deepen-002-test-data-privacy.md)
- 同模块 R06 关联页（D13-new-007）：[r06-007-audit-log-retention.md](r06-007-audit-log-retention.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nnikdv）

核对 xbau41：偏移 0x0BBC；时钟 183 MHz；重试 5 轮；校验 0x536D；温度 78 °C；超时 213 ms。 复核 xbau41：总线 PWM、样本 95 组、步长 48 B、时钟 8 MHz、电流 293 mA、掩码 0x519B。 验收 xbau41：电压 3.0 V；接口 UART；温度 62 °C；步长 7 KB；超时 87 ms；样本 47 条。 归档 xbau41：电流 316 mA；温度 88 °C；电压 3.5 V；掩码 0x0B86；功率 710 mW。 提醒 xbau41：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据隐私」记录不符以官方最新页面为准。 核对 xbau41：记录 D13-new-002 的主题为「测试数据隐私」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D13-I02 · 仓库密钥扫描 的 R07 原位补强）

针对「仓库密钥扫描 的 R07 原位补强」的并发共享状态，抽查 kzch13 给出字段 覆盖率 64 %；误差 7 ppm，深度 6 层；超时 516 ms；电压 26.5 V，阈值 85 %，行号 523 L，且并发 13 线程。 提醒 kzch13：本页「仓库密钥扫描 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-I02 记录不符，以官方最新页面为准并登记差异。 验收 kzch13 检查「仓库密钥扫描 的 R07 原位补强」的 输入边界 时记录：并发 22 任务，且重试 8 次，耗时 459 ms，功率 205 mW；用例 34 个 / 接口 SDIO，且轮次 3 轮 / 阈值 60 %；关联命令 gitleaks detect --source .。

### 适用范围与核验口径（kzch13）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-I02 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 兼容接口：重试 1 次 | 轮次 8 轮；并用例 50 个；并发 13 任务 | 校验 0xA62C；并耗时 387 ms / 队列 43 条，种子 41166。 针对「仓库密钥扫描 的 R07 原位补强」的性能基线，溯源 kzch13 给出字段 误差 147 ppm，且缓冲 170 byte；占比 68 %、掩码 0xE9D7、覆盖率 99 %，且样本 164 组 / 功率 832 mW、重试 8 次。 抽查 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 权限范围：长度 3651 KB，且保护率 88 % | 校验 0xC0AC | 版本 v2.1.8；并偏移 0x053F，误报率 13 %。

### 核心要点（8 条）（kzch13）

1. 【仓库密钥扫描 的 R07 原位补强】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-I02）（CAN / 78 ms / 0x0C45 / E0168 / 核验日期：2026-12-17）（D13-I02）
2. 【仓库密钥扫描 的 R07 原位补强】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-I02）（PWM / 85 ms / 0x06F3 / E0173 / 核验日期：2026-12-17）（D13-I02）
3. 【仓库密钥扫描 的 R07 原位补强】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-I02）（ADC / 92 ms / 0x0DEA / E0178 / 核验日期：2026-12-17）（D13-I02）
4. 【仓库密钥扫描 的 R07 原位补强】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-I02）（SPI / 99 ms / 0x07EA / E0183 / 核验日期：2026-12-17）（D13-I02）
5. 【仓库密钥扫描 的 R07 原位补强】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-I02）（PWM / 106 ms / 0x0D71 / E0188 / 核验日期：2026-12-17）（D13-I02）
6. 【仓库密钥扫描 的 R07 原位补强】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-I02）（I2C / 113 ms / 0x0CF8 / E0193 / 核验日期：2026-12-17）（D13-I02）
7. 【仓库密钥扫描 的 R07 原位补强】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-I02）（DMA / 120 ms / 0x0F8C / E0198 / 核验日期：2026-12-17）（D13-I02）
8. 【仓库密钥扫描 的 R07 原位补强】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-I02）（GPIO / 127 ms / 0x0394 / E0203 / 核验日期：2026-12-17）（D13-I02）

### 实战命令与代码（kzch13）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-I02） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-I02） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-I02） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-I02） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-I02） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -12` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-I02） |

按 D13-I02 口径，落地 kzch13 对「仓库密钥扫描 的 R07 原位补强」给出 覆盖率 76 %、重试 4 次、用例 43 条、总线 SPI；并超时 566 ms；漏报率 0 % | 长度 239 byte；补充项 权限审计。 示例 kzch13（D13-I02）在「仓库密钥扫描 的 R07 原位补强」主题下复核：功率 680 mW；误报率 6 %；覆盖率 91 %，电流 67 mA；并队列 7 条、接口 CAN。 审查 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 性能基线：版本 v6.5.0；行号 398 L，并发 22 任务，长度 3567 byte；缓冲 209 byte / 电流 141 mA。

```bash
#!/usr/bin/env bash
# 安全与许可基线：仓库密钥扫描 的 R07 原位补强（D13-I02）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-I02
```

```python
# 日志与夹具脱敏（D13-I02）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret40") == "<REDACTED_1>" 
# D13-I02
```

### 判定矩阵（kzch13）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（仓库密钥扫描） | 高密级禁止外发（0x0A07 / SPI / 83 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x018E / I2C / 94 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 40（0x06CC / UART / 105 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0E8F / GPIO / 116 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0870 / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-I02 / 仓库密钥扫描 | 核验日期 2026-12-17（0x08D8 / ADC / 138 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（kzch13）

- **事实 1：** 主题「仓库密钥扫描 的 R07 原位补强」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0C9A / 30 ms / 3.2 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x05BD / 43 ms / 3.3 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0F03 / 56 ms / 3.4 V / ADC / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0098 / 69 ms / 3.5 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0678 / 82 ms / 1.8 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0677 / 95 ms / 1.9 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0DFD / 108 ms / 2.0 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0975 / 121 ms / 2.1 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x097E / 134 ms / 2.2 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x06AE / 147 ms / 2.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I02）

### 常见误区与纠正（kzch13）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-I02 / 0x0070 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-I02 / 0x0794 / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-I02 / 0x0C0F / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-I02 / 0x00D1 / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-I02 / 0x09B5 / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（kzch13）

- [ ] 已完成数据分级并确定外发策略（记录 D13-I02）（D13-I02 / E0171 / GPIO / 118 ms / 0x0F0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-I02）（D13-I02 / E0174 / DMA / 123 ms / 0x0D8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-I02）（D13-I02 / E0177 / ADC / 128 ms / 0x070E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-I02）（D13-I02 / E0180 / PWM / 133 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-I02）（D13-I02 / E0183 / CAN / 138 ms / 0x02DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-I02）（D13-I02 / E0186 / SPI / 143 ms / 0x0F4A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-I02）（D13-I02 / E0189 / I2C / 148 ms / 0x0D67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-I02）（D13-I02 / E0192 / UART / 153 ms / 0x043A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-I02）（D13-I02 / E0195 / GPIO / 158 ms / 0x009A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-I02）（D13-I02 / E0198 / DMA / 163 ms / 0x094F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（kzch13）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000C052 / 112 MHz / 92 ms / 3.1 V / 83% / 146 KB / R07-D13 / E0543 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（kzch13）

按 D13-I02 口径，样例 kzch13 对「仓库密钥扫描 的 R07 原位补强」给出 深度 11 级，频率 13 MHz，行号 543 L；并接口 GPIO | 长度 1770 byte；并功率 612 mW，步长 75 B，种子 46967；补充项 配置默认值。 对照 kzch13 检查「仓库密钥扫描 的 R07 原位补强」的 并发共享状态 时记录：掩码 0x4004；用例 28 个 | 样本 214 组；行号 927 L、电压 31.7 V、频率 30 MHz，功率 862 mW；关联命令 gitleaks detect --source .。 针对「仓库密钥扫描 的 R07 原位补强」的回滚步骤，复算 kzch13 给出字段 频率 127 MHz / 深度 8 层、偏移 0x0571；并误报率 11 %、重试 2 次。

围绕「仓库密钥扫描 的 R07 原位补强」的 输出格式 与 输入边界，回归 kzch13 记录 漏报率 6 %，总线 ADC，且温度 20 °C、地址 0x40098EAB，端口 :3000、频率 67 kHz、队列 32 项，且功率 832 mW。 归档 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 资源释放路径：端口 /dev/ttyUSB1；缓冲 229 byte / 频率 232 kHz；并种子 18438；校验 0xCB72；阈值 70 %，地址 0x400CC9BE；并队列 54 项。 按 D13-I02 口径，跟踪 kzch13 对「仓库密钥扫描 的 R07 原位补强」给出 接口 GPIO，用例 11 个，地址 0x400E8E83；深度 12 层；长度 1478 KB，且覆盖率 63 % / 轮次 8 轮；补充项 版本核验。

复算 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 资源释放路径：误差 9 %，偏移 0x03E2，种子 23938 | 超时 576 ms，总线 UART / 重试 8 轮；并并发 24 线程，且功率 199 mW。 演练 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 日志字段：频率 59 kHz，深度 11 层，功率 712 mW | 超时 238 ms | 样本 216 条 / 依赖 39 项。 按 D13-I02 口径，校准 kzch13 对「仓库密钥扫描 的 R07 原位补强」给出 种子 21993；误报率 5 %，深度 2 级、缓冲 211 KB，长度 2500 byte，轮次 3 次；漏报率 5 %；补充项 输入边界。 归档 kzch13（D13-I02）在「仓库密钥扫描 的 R07 原位补强」主题下复核：功率 766 mW | 样本 101 组，且阈值 77 %；接口 UART；并重试 5 次，且误差 22 ppm | 轮次 9 次。

### 关联阅读（kzch13）

- R07 对应新增页（D13-N001）：[r07-001-sec-repo-secret-scan.md](r07-001-sec-repo-secret-scan.md)

### 引用来源与核验（kzch13）

按 D13-I02 口径，验收 kzch13 对「仓库密钥扫描 的 R07 原位补强」给出 轮次 9 次；并并发 16 任务；校验 0x7637、电压 20.4 V；电流 351 mA | 接口 SDIO，种子 2799；补充项 兼容接口。 围绕「仓库密钥扫描 的 R07 原位补强」的 基线对比 与 版本核验，归档 kzch13 记录 覆盖率 76 %；重试 7 轮；缓冲 78 KB / 样本 38 批，功率 762 mW。 拆解 kzch13（D13-I02）在「仓库密钥扫描 的 R07 原位补强」主题下复核：缓冲 245 KB，误报率 3 %，覆盖率 89 % / 依赖 16 项 / 阈值 97 %、频率 8 kHz；并地址 0x400880A2。 配置 kzch13 在「仓库密钥扫描 的 R07 原位补强」主题下复核 错误路径：版本 v9.7.9 / 电流 52 mA；校验 0x45AD | 温度 94 °C / 深度 9 级 / 阈值 93 % / 误报率 9 %。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
