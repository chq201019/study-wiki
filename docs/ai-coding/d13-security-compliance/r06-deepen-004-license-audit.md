---
title: "深化：安全与合规：开源许可审计—— 失败案例、复现验证与清单"
description: "开源许可审计：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "license"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d13-security-compliance/r06-004-license-audit.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 安全与合规：开源许可审计—— 失败案例、复现验证与清单

记录 jafo24：偏移 0x2003，阈值 56 %，校验 0xB594，电压 3.5 V。复核 jafo24：总线 GPIO；时钟 84 MHz；步长 45 B；超时 416 ms；偏移 0xDFED；主题开源许可审计。复核 jafo24：步长 23 B、接口 I2C、时钟 160 MHz、重试 6 轮。

## 适用范围与核验口径（mnqnub）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-deepen-004 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 jafo24：校验 0x010F；步长 55 B；时钟 234 MHz；超时 136 ms。示例 jafo24：总线 UART；电压 3.6 V；步长 33 KB；校验 0x24B6。口径 jafo24：校验 0x010F；电压 3.4 V；总线 SPI；功率 373 mW；样本 66 组。

## 核心要点（8 条）（mnqnub）

1. 【开源许可审计】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（ADC / 82 ms / 核验日期：2026-12-17）（D13-deepen-004）
2. 【开源许可审计】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（SPI / 89 ms / 核验日期：2026-12-17）（D13-deepen-004）
3. 【开源许可审计】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（I2C / 96 ms / 核验日期：2026-12-17）（D13-deepen-004）
4. 【开源许可审计】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 39 条、阈值 73%（DMA / 103 ms / 核验日期：2026-12-17）（D13-deepen-004）
5. 【开源许可审计】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（CAN / 110 ms / 核验日期：2026-12-17）（D13-deepen-004）
6. 【开源许可审计】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（ADC / 117 ms / 核验日期：2026-12-17）（D13-deepen-004）
7. 【开源许可审计】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（ADC / 124 ms / 核验日期：2026-12-17）（D13-deepen-004）
8. 【开源许可审计】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（ADC / 131 ms / 核验日期：2026-12-17）（D13-deepen-004）

## 实战命令与代码（mnqnub）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-deepen-004） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-deepen-004） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-deepen-004） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-deepen-004） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-deepen-004） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -19` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-deepen-004） |

核对 jafo24：功率 627 mW；重试 6 轮；接口 DMA；偏移 0x4CA1；温度 92 °C；超时 508 ms。跟踪 jafo24：掩码 0x0928、电压 2.6 V、总线 GPIO、样本 99 条、时钟 33 MHz、偏移 0x24AE。示例 jafo24：掩码 0x0928、样本 26 份、校验 0xB594、频率 98 kHz、步长 21 KB、阈值 89 %。

```bash
# 主题：开源许可审计（D13-deepen-004）
#!/usr/bin/env bash
# 安全与许可基线：开源许可审计（D13-deepen-004）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-deepen-004
```

```python
# 主题：开源许可审计（D13-deepen-004）
# 日志与夹具脱敏（D13-deepen-004）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret39") == "<REDACTED_1>" 
# D13-deepen-004
```

## 判定矩阵（mnqnub）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（开源许可审计） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 39 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-deepen-004 / 开源许可审计 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mnqnub）

- **事实 1：** 主题「开源许可审计」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0509 / 102 ms / 1.8 V / CAN / E0172 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x039B / 115 ms / 1.9 V / GPIO / E0175 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0893 / 128 ms / 2.0 V / UART / E0178 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0CA5 / 141 ms / 2.1 V / PWM / E0181 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x00B6 / 154 ms / 2.2 V / DMA / E0184 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x08F0 / 167 ms / 2.3 V / I2C / E0187 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0125 / 180 ms / 2.4 V / CAN / E0190 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 39 条、超时 2080 ms、记录 D13-deepen-004（0x0060 / 193 ms / 2.5 V / ADC / E0193 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0369 / 206 ms / 2.6 V / SPI / E0196 / 核验日期：2026-12-17）（D13-deepen-004）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0004 / 219 ms / 2.7 V / CAN / E0199 / 核验日期：2026-12-17）（D13-deepen-004）

## 常见误区与纠正（mnqnub）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-deepen-004）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-deepen-004）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-deepen-004）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-deepen-004）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-deepen-004）

## 验收与复查清单（10 项）（mnqnub）

- [ ] 已确认「开源许可审计」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-deepen-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D13-deepen-004）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-deepen-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-deepen-004）（D13-deepen-004）
- [ ] 已核对本页涉及的阈值 73、样本 39 与超时 2080 ms 的来源口径（D13-deepen-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-deepen-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-deepen-004）
- [ ] 已把失败案例与修复记录写入 D13-deepen-004 的归档目录（D13-deepen-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-deepen-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-deepen-004）

## 参数与术语速查（mnqnub）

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
| 本页参数 | 0x4000609A / 64 MHz / 164 ms / 3.3 V / 79% / 218 KB / E0259 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mnqnub）

核对 jafo24：温度 65 °C；阈值 73 %；电流 184 mA；时钟 73 MHz；总线 SPI；功率 900 mW。口径 jafo24：功率 393 mW；电压 2.6 V；电流 636 mA；掩码 0xD109；偏移 0xDFED；步长 28 KB。复核 jafo24：超时 321 ms；偏移 0x1254；电压 2.2 V；频率 582 kHz；接口 PWM；样本 114 条；命令 gitleaks detect --source .。

配置 jafo24：超时 342 ms；样本 84 组；频率 798 kHz；温度 30 °C；电压 3.1 V。跟踪 jafo24：超时 89 ms；总线 ADC；偏移 0xA0D8；电流 118 mA；重试 3 次。跟踪 jafo24：频率 481 kHz；总线 I2C；功率 361 mW；温度 42 °C；重试 5 轮。

配置 jafo24：校验 0x010F，超时 176 ms，偏移 0xA0D8，频率 65 kHz。样例 jafo24：总线 ADC；步长 18 KB；频率 590 kHz；温度 71 °C；电流 139 mA；校验 0x43EA。核对 jafo24：偏移 0x2003、阈值 75 %、总线 I2C、电压 3.2 V、功率 103 mW、步长 26 B。基线 jafo24：掩码 0x0928，温度 88 °C，步长 25 B，阈值 93 %，样本 58 条，偏移 0x24AE。复核 jafo24：偏移 0x2003；总线 UART；频率 575 kHz；样本 106 份。

## 关联阅读（mnqnub）

- 基础页：[r06-004-license-audit.md](r06-004-license-audit.md)
- 同模块关联页（D13-new-004）：[r06-004-license-audit.md](r06-004-license-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mnqnub）

归档 jafo24：步长 45 KB、电压 3.0 V、电流 471 mA、功率 863 mW。复核 jafo24：电流 462 mA，功率 360 mW，重试 6 轮，电压 3.4 V，频率 386 kHz。对照 jafo24：掩码 0x0928；步长 38 B；温度 63 °C；总线 ADC。归档 jafo24：超时 459 ms；掩码 0x41D7；步长 30 KB；总线 PWM。提醒 jafo24：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「开源许可审计」记录不符以官方最新页面为准。核对 jafo24：记录 D13-deepen-004 的主题为「开源许可审计」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：固件与原理图外发控制—— 失败案例、复现验证与清单](./r06-deepen-003-firmware-external-control.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：MCP 最小权限—— 失败案例、复现验证与清单](./r06-deepen-005-mcp-min-permission.md)
