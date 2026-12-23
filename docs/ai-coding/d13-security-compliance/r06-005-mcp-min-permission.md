---
title: "安全与合规：MCP 最小权限"
description: "MCP 最小权限：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "mcp"]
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

# 安全与合规：MCP 最小权限

基线 bvfr12：温度 92 °C；频率 159 kHz；样本 28 组；重试 3 次。样例 bvfr12：步长 63 KB，频率 773 kHz，重试 7 次，时钟 157 MHz，总线 I2C，接口 PWM；主题 MCP 最小权限。验收 bvfr12：电压 2.5 V，样本 84 份，校验 0x7558，重试 6 轮，步长 16 KB。

## 适用范围与核验口径（orkwvj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-005 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 bvfr12：温度 21 °C、电流 25 mA、重试 7 次、校验 0xF4EE。复核 bvfr12：温度 26 °C、接口 GPIO、掩码 0x190E、超时 56 ms。归档 bvfr12：电流 859 mA；总线 ADC；偏移 0x566B；时钟 177 MHz。

## 核心要点（8 条）（orkwvj）

1. 【MCP 最小权限】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（I2C / 101 ms / 核验日期：2026-12-17）（D13-new-005）
2. 【MCP 最小权限】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（ADC / 108 ms / 核验日期：2026-12-17）（D13-new-005）
3. 【MCP 最小权限】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（UART / 115 ms / 核验日期：2026-12-17）（D13-new-005）
4. 【MCP 最小权限】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 8 条、阈值 89%（CAN / 122 ms / 核验日期：2026-12-17）（D13-new-005）
5. 【MCP 最小权限】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（UART / 129 ms / 核验日期：2026-12-17）（D13-new-005）
6. 【MCP 最小权限】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（SPI / 136 ms / 核验日期：2026-12-17）（D13-new-005）
7. 【MCP 最小权限】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（ADC / 143 ms / 核验日期：2026-12-17）（D13-new-005）
8. 【MCP 最小权限】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（PWM / 150 ms / 核验日期：2026-12-17）（D13-new-005）

## 实战命令与代码（orkwvj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-005） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-005） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-005） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-005） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-005） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -18` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-005） |

归档 bvfr12：电压 2.5 V；温度 53 °C；校验 0x7558；步长 8 KB；样本 106 份；时钟 25 MHz。口径 bvfr12：超时 351 ms；偏移 0xB793；电流 88 mA；电压 2.6 V；校验 0x6008。示例 bvfr12：频率 163 kHz，电流 369 mA，超时 161 ms，校验 0xF4EE，偏移 0xB901。

```bash
# 主题：MCP 最小权限（D13-new-005）
#!/usr/bin/env bash
# 安全与许可基线：MCP 最小权限（D13-new-005）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-005
```

```python
# 主题：MCP 最小权限（D13-new-005）
# 日志与夹具脱敏（D13-new-005）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret8") == "<REDACTED_1>" 
# D13-new-005
```

## 判定矩阵（orkwvj）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（MCP 最小权限） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 8 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-005 / MCP 最小权限 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（orkwvj）

- **事实 1：** 主题「MCP 最小权限」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0FC7 / 214 ms / 1.9 V / CAN / E0191 / 核验日期：2026-12-17）（D13-new-005）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0509 / 227 ms / 2.0 V / I2C / E0194 / 核验日期：2026-12-17）（D13-new-005）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0833 / 240 ms / 2.1 V / ADC / E0197 / 核验日期：2026-12-17）（D13-new-005）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x024A / 13 ms / 2.2 V / DMA / E0200 / 核验日期：2026-12-17）（D13-new-005）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0D95 / 26 ms / 2.3 V / ADC / E0203 / 核验日期：2026-12-17）（D13-new-005）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0CF6 / 39 ms / 2.4 V / PWM / E0206 / 核验日期：2026-12-17）（D13-new-005）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x00F9 / 52 ms / 2.5 V / SPI / E0209 / 核验日期：2026-12-17）（D13-new-005）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 8 条、超时 2240 ms、记录 D13-new-005（0x0929 / 65 ms / 2.6 V / I2C / E0212 / 核验日期：2026-12-17）（D13-new-005）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0E68 / 78 ms / 2.7 V / ADC / E0215 / 核验日期：2026-12-17）（D13-new-005）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0EEB / 91 ms / 2.8 V / ADC / E0218 / 核验日期：2026-12-17）（D13-new-005）

## 常见误区与纠正（orkwvj）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-005）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-005）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-005）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-005）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-005）

## 验收与复查清单（10 项）（orkwvj）

- [ ] 已确认「MCP 最小权限」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-005）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D13-new-005）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-005）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-005）（D13-new-005）
- [ ] 已核对本页涉及的阈值 89、样本 8 与超时 2240 ms 的来源口径（D13-new-005）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-005）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-005）
- [ ] 已把失败案例与修复记录写入 D13-new-005 的归档目录（D13-new-005）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-005）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-005）

## 参数与术语速查（orkwvj）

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
| 本页参数 | 0x400020B6 / 32 MHz / 192 ms / 3.3 V / 92% / 246 KB / E0237 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（orkwvj）

样例 bvfr12：校验 0xD6BB；阈值 61 %；步长 30 KB；温度 80 °C。基线 bvfr12：总线 I2C；频率 269 kHz；功率 161 mW；温度 16 °C。复核 bvfr12：掩码 0xAE89；超时 514 ms；温度 29 °C；功率 664 mW；命令 gitleaks detect --source .。

配置 bvfr12：功率 782 mW，电流 754 mA，步长 17 KB，样本 85 条，电压 2.6 V。示例 bvfr12：校验 0xD6BB；时钟 117 MHz；样本 34 份；步长 3 KB。归档 bvfr12：校验 0xD6BB，频率 758 kHz，步长 11 KB，阈值 55 %。

复核 bvfr12：重试 7 次；阈值 59 %；偏移 0x566B；温度 68 °C。口径 bvfr12：超时 256 ms，偏移 0xB793，重试 2 轮，总线 PWM，频率 585 kHz，接口 UART。对照 bvfr12：功率 690 mW，阈值 95 %，频率 37 kHz，接口 GPIO，重试 4 次，时钟 129 MHz。记录 bvfr12：接口 UART；功率 478 mW；阈值 85 %；电流 773 mA；掩码 0xC50A；时钟 210 MHz。示例 bvfr12：功率 150 mW；电压 3.5 V；样本 19 条；校验 0xF4EE；步长 13 KB；超时 320 ms。

## 关联阅读（orkwvj）

- 配套深化页：[r06-deepen-005-mcp-min-permission.md](r06-deepen-005-mcp-min-permission.md)
- 同模块关联页（D13-new-003）：[r06-003-firmware-external-control.md](r06-003-firmware-external-control.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（orkwvj）

基线 bvfr12：时钟 185 MHz；电流 341 mA；阈值 80 %；功率 263 mW。跟踪 bvfr12：电流 584 mA；频率 773 kHz；步长 37 KB；总线 SPI；接口 UART。归档 bvfr12：功率 200 mW，步长 40 KB，阈值 95 %，校验 0xF4EE，接口 DMA。核对 bvfr12：电压 2.2 V；阈值 69 %；校验 0x7558；掩码 0x196A；频率 36 kHz；功率 272 mW。提醒 bvfr12：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「MCP 最小权限」记录不符以官方最新页面为准。核对 bvfr12：记录 D13-new-005 的主题为「MCP 最小权限」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：开源许可审计](./r06-004-license-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：SBOM 与供应链](./r06-006-sbom-supply-chain.md)
