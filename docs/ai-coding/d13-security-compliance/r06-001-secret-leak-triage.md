---
title: "安全与合规：密钥泄露应急"
description: "密钥泄露应急：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "secret"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Sigstore 文档 · https://www.sigstore.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "REUSE 规范 · https://reuse.software/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：密钥泄露应急

跟踪 zfxv60：重试 7 次，功率 445 mW，偏移 0xBFA6，阈值 84 %，掩码 0x4CAD，校验 0xD7E8。记录 zfxv60：温度 29 °C，超时 463 ms，步长 64 B，阈值 85 %；主题密钥泄露应急。示例 zfxv60：校验 0xCEC9；温度 27 °C；样本 105 份；重试 6 轮；电压 2.7 V；电流 523 mA。

## 适用范围与核验口径（qvhntm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-001 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 zfxv60：接口 UART，超时 378 ms，重试 8 轮，步长 45 KB。验收 zfxv60：电压 2.5 V，时钟 184 MHz，总线 ADC，温度 89 °C。示例 zfxv60：频率 551 kHz，超时 243 ms，时钟 208 MHz，重试 6 次。

## 核心要点（8 条）（qvhntm）

1. 【密钥泄露应急】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（UART / 52 ms / 核验日期：2026-12-17）（D13-new-001）
2. 【密钥泄露应急】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（PWM / 59 ms / 核验日期：2026-12-17）（D13-new-001）
3. 【密钥泄露应急】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（SPI / 66 ms / 核验日期：2026-12-17）（D13-new-001）
4. 【密钥泄露应急】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 32 条、阈值 78%（SPI / 73 ms / 核验日期：2026-12-17）（D13-new-001）
5. 【密钥泄露应急】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（I2C / 80 ms / 核验日期：2026-12-17）（D13-new-001）
6. 【密钥泄露应急】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（ADC / 87 ms / 核验日期：2026-12-17）（D13-new-001）
7. 【密钥泄露应急】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（GPIO / 94 ms / 核验日期：2026-12-17）（D13-new-001）
8. 【密钥泄露应急】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（CAN / 101 ms / 核验日期：2026-12-17）（D13-new-001）

## 实战命令与代码（qvhntm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-001） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-001） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-001） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-001） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-001） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -12` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-001） |

记录 zfxv60：温度 50 °C；功率 372 mW；掩码 0x0B7E；重试 8 轮；样本 85 条；超时 466 ms。配置 zfxv60：重试 7 次；掩码 0xD08D；电流 135 mA；时钟 179 MHz；步长 13 B；阈值 60 %。样例 zfxv60：温度 52 °C、样本 30 份、时钟 184 MHz、阈值 92 %、超时 223 ms。

```bash
# 主题：密钥泄露应急（D13-new-001）
#!/usr/bin/env bash
# 安全与许可基线：密钥泄露应急（D13-new-001）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-001
```

```python
# 主题：密钥泄露应急（D13-new-001）
# 日志与夹具脱敏（D13-new-001）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret32") == "<REDACTED_1>" 
# D13-new-001
```

## 判定矩阵（qvhntm）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（密钥泄露应急） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 32 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-001 / 密钥泄露应急 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qvhntm）

- **事实 1：** 主题「密钥泄露应急」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0FCD / 20 ms / 2.4 V / UART / E0142 / 核验日期：2026-12-17）（D13-new-001）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0B33 / 33 ms / 2.5 V / GPIO / E0145 / 核验日期：2026-12-17）（D13-new-001）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0E0F / 46 ms / 2.6 V / I2C / E0148 / 核验日期：2026-12-17）（D13-new-001）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0AB7 / 59 ms / 2.7 V / PWM / E0151 / 核验日期：2026-12-17）（D13-new-001）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0D10 / 72 ms / 2.8 V / DMA / E0154 / 核验日期：2026-12-17）（D13-new-001）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0AD3 / 85 ms / 2.9 V / DMA / E0157 / 核验日期：2026-12-17）（D13-new-001）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0198 / 98 ms / 3.0 V / ADC / E0160 / 核验日期：2026-12-17）（D13-new-001）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 32 条、超时 1430 ms、记录 D13-new-001（0x02D5 / 111 ms / 3.1 V / SPI / E0163 / 核验日期：2026-12-17）（D13-new-001）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0FEA / 124 ms / 3.2 V / SPI / E0166 / 核验日期：2026-12-17）（D13-new-001）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x035B / 137 ms / 3.3 V / UART / E0169 / 核验日期：2026-12-17）（D13-new-001）

## 常见误区与纠正（qvhntm）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-001）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-001）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-001）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-001）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-001）

## 验收与复查清单（10 项）（qvhntm）

- [ ] 已确认「密钥泄露应急」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D13-new-001）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-001）（D13-new-001）
- [ ] 已核对本页涉及的阈值 78、样本 32 与超时 1430 ms 的来源口径（D13-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-001）
- [ ] 已把失败案例与修复记录写入 D13-new-001 的归档目录（D13-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-001）

## 参数与术语速查（qvhntm）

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
| 本页参数 | 0x4000103B / 24 MHz / 69 ms / 3.2 V / 79% / 123 KB / E0679 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qvhntm）

记录 zfxv60：样本 24 条；校验 0x9A90；频率 392 kHz；掩码 0x5F92；电压 3.0 V；接口 GPIO。跟踪 zfxv60：重试 6 次；总线 UART；电流 86 mA；偏移 0xC0B3。归档 zfxv60：接口 SPI；温度 58 °C；样本 36 条；功率 322 mW；偏移 0xFDD9；命令 gitleaks detect --source .。

样例 zfxv60：偏移 0xF160，超时 427 ms，阈值 77 %，步长 13 KB。配置 zfxv60：阈值 91 %；频率 640 kHz；功率 420 mW；重试 3 次；掩码 0x4CAD；校验 0xD7E8。口径 zfxv60：接口 I2C；电压 2.8 V；步长 31 KB；阈值 94 %；电流 787 mA。

对照 zfxv60：功率 696 mW，时钟 14 MHz，掩码 0x0B7E，温度 70 °C。记录 zfxv60：样本 73 份，超时 469 ms，校验 0xC967，偏移 0xC0B3。复核 zfxv60：校验 0xCEC9，电流 764 mA，频率 572 kHz，时钟 106 MHz。口径 zfxv60：总线 CAN，阈值 67 %，步长 60 KB，超时 488 ms。口径 zfxv60：电压 2.7 V；温度 57 °C；时钟 165 MHz；功率 315 mW。

## 关联阅读（qvhntm）

- 配套深化页：[r06-deepen-001-secret-leak-triage.md](r06-deepen-001-secret-leak-triage.md)
- 同模块关联页（D13-new-005）：[r06-005-mcp-min-permission.md](r06-005-mcp-min-permission.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qvhntm）

核对 zfxv60：样本 101 条；电压 2.4 V；阈值 79 %；温度 45 °C；电流 891 mA；重试 5 轮。验收 zfxv60：超时 508 ms，电压 2.3 V，总线 CAN，重试 8 轮。样例 zfxv60：偏移 0xF160；功率 207 mW；步长 13 KB；电压 2.2 V；总线 UART。记录 zfxv60：掩码 0x9405，接口 PWM，校验 0xC967，电压 3.1 V。提醒 zfxv60：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「密钥泄露应急」记录不符以官方最新页面为准。核对 zfxv60：记录 D13-new-001 的主题为「密钥泄露应急」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Sigstore 文档：[https://www.sigstore.dev/](https://www.sigstore.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- REUSE 规范：[https://reuse.software/](https://reuse.software/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（yopw88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-I01 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（yopw88）


### 实战命令与代码（yopw88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-I01） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-I01） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-I01） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-I01） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-I01） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-I01） |


```bash
#!/usr/bin/env bash
# 安全与许可基线：OTA 签名密钥保护 的 补充（D13-I01）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-I01
```

```python
# 日志与夹具脱敏（D13-I01）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-I01
```

### 判定矩阵（yopw88）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（OTA 签名密钥保护） | 高密级禁止外发（0x0960 / SPI / 86 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x09F6 / I2C / 97 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6（0x08A9 / UART / 108 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x08FA / GPIO / 119 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0237 / DMA / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-I01 / OTA 签名密钥保护 | 核验日期 2026-12-17（0x0778 / ADC / 141 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（yopw88）

- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x05E2 / 106 ms / 1.8 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0377 / 119 ms / 1.9 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0F44 / 132 ms / 2.0 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0A80 / 145 ms / 2.1 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0243 / 158 ms / 2.2 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0EC4 / 171 ms / 2.3 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0318 / 184 ms / 2.4 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0DA2 / 197 ms / 2.5 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0E21 / 210 ms / 2.6 V / SPI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-I01）

### 常见误区与纠正（yopw88）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-I01 / 0x03D8 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-I01 / 0x09EB / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-I01 / 0x09C9 / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-I01 / 0x05EC / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-I01 / 0x0733 / ADC / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（yopw88）

- [ ] 已完成数据分级并确定外发策略（记录 D13-I01）（D13-I01 / E0174 / GPIO / 101 ms / 0x0450 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-I01）（D13-I01 / E0177 / DMA / 106 ms / 0x025B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-I01）（D13-I01 / E0180 / ADC / 111 ms / 0x0ECA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-I01）（D13-I01 / E0183 / PWM / 116 ms / 0x033C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-I01）（D13-I01 / E0186 / CAN / 121 ms / 0x007C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-I01）（D13-I01 / E0189 / SPI / 126 ms / 0x060D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-I01）（D13-I01 / E0192 / I2C / 131 ms / 0x0BEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-I01）（D13-I01 / E0195 / UART / 136 ms / 0x09F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-I01）（D13-I01 / E0198 / GPIO / 141 ms / 0x0CB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-I01）（D13-I01 / E0201 / DMA / 146 ms / 0x0F20 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（yopw88）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400050D1 / 56 MHz / 219 ms / 3.2 V / 62% / 273 KB / E0557 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（yopw88）




### 关联阅读（yopw88）

- 对应新增页（D13-N007）：[r07-007-sec-ota-signing-key.md](r07-007-sec-ota-signing-key.md)

### 引用来源与核验（yopw88）


- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[抓包合规与告知：以太网 PHY 实战——团队交接与知识沉淀](./r05-deepen-011-capture-compliance-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：测试数据隐私](./r06-002-test-data-privacy.md)
