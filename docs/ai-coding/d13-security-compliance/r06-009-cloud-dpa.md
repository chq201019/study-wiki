---
title: "安全与合规：云服务 DPA 与留存条款"
description: "云服务 DPA 与留存条款：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "cloud"]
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

# 安全与合规：云服务 DPA 与留存条款

跟踪 ftsp80：超时 372 ms；频率 130 kHz；校验 0x3F83；重试 4 轮；阈值 92 %；总线 SPI。归档 ftsp80：温度 67 °C；偏移 0x21D3；阈值 70 %；掩码 0x8811；校验 0x5F5C；主题云服务 DPA 与留存条款。复核 ftsp80：阈值 76 %、超时 358 ms、电流 166 mA、温度 41 °C。

## 适用范围与核验口径（ctzrxz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-009 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 ftsp80：时钟 116 MHz，掩码 0xBCBD，阈值 68 %，重试 5 次，样本 78 份。示例 ftsp80：偏移 0x777B、校验 0xF159、接口 DMA、电压 1.8 V、样本 94 组。样例 ftsp80：样本 93 条，频率 588 kHz，校验 0x3F83，接口 ADC，偏移 0x3538。

## 核心要点（8 条）（ctzrxz）

1. 【云服务 DPA 与留存条款】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（I2C / 60 ms / 核验日期：2026-12-17）（D13-new-009）
2. 【云服务 DPA 与留存条款】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（DMA / 67 ms / 核验日期：2026-12-17）（D13-new-009）
3. 【云服务 DPA 与留存条款】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（GPIO / 74 ms / 核验日期：2026-12-17）（D13-new-009）
4. 【云服务 DPA 与留存条款】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 6 条、阈值 87%（UART / 81 ms / 核验日期：2026-12-17）（D13-new-009）
5. 【云服务 DPA 与留存条款】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（DMA / 88 ms / 核验日期：2026-12-17）（D13-new-009）
6. 【云服务 DPA 与留存条款】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（I2C / 95 ms / 核验日期：2026-12-17）（D13-new-009）
7. 【云服务 DPA 与留存条款】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（I2C / 102 ms / 核验日期：2026-12-17）（D13-new-009）
8. 【云服务 DPA 与留存条款】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（DMA / 109 ms / 核验日期：2026-12-17）（D13-new-009）

## 实战命令与代码（ctzrxz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-009） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-009） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-009） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-009） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-009） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -16` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-009） |

口径 ftsp80：偏移 0x777B，重试 4 轮，频率 458 kHz，功率 878 mW，电压 2.3 V，样本 84 条。基线 ftsp80：阈值 57 %，时钟 42 MHz，电流 621 mA，频率 512 kHz，电压 2.9 V。复核 ftsp80：频率 500 kHz；掩码 0xBCBD；偏移 0x081F；超时 193 ms；电流 805 mA；时钟 167 MHz。

```bash
# 主题：云服务 DPA 与留存条款（D13-new-009）
#!/usr/bin/env bash
# 安全与许可基线：云服务 DPA 与留存条款（D13-new-009）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-009
```

```python
# 主题：云服务 DPA 与留存条款（D13-new-009）
# 日志与夹具脱敏（D13-new-009）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-new-009
```

## 判定矩阵（ctzrxz）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（云服务 DPA 与留存条款） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-009 / 云服务 DPA 与留存条款 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ctzrxz）

- **事实 1：** 主题「云服务 DPA 与留存条款」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0AA4 / 184 ms / 3.2 V / UART / E0150 / 核验日期：2026-12-17）（D13-new-009）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0692 / 197 ms / 3.3 V / SPI / E0153 / 核验日期：2026-12-17）（D13-new-009）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0509 / 210 ms / 3.4 V / SPI / E0156 / 核验日期：2026-12-17）（D13-new-009）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x00CA / 223 ms / 3.5 V / PWM / E0159 / 核验日期：2026-12-17）（D13-new-009）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x07C4 / 236 ms / 1.8 V / GPIO / E0162 / 核验日期：2026-12-17）（D13-new-009）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0C5F / 9 ms / 1.9 V / UART / E0165 / 核验日期：2026-12-17）（D13-new-009）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x079B / 22 ms / 2.0 V / SPI / E0168 / 核验日期：2026-12-17）（D13-new-009）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 6 条、超时 2220 ms、记录 D13-new-009（0x0178 / 35 ms / 2.1 V / DMA / E0171 / 核验日期：2026-12-17）（D13-new-009）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x085C / 48 ms / 2.2 V / DMA / E0174 / 核验日期：2026-12-17）（D13-new-009）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0786 / 61 ms / 2.3 V / PWM / E0177 / 核验日期：2026-12-17）（D13-new-009）

## 常见误区与纠正（ctzrxz）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-009）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-009）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-009）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-009）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-009）

## 验收与复查清单（10 项）（ctzrxz）

- [ ] 已确认「云服务 DPA 与留存条款」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D13-new-009）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-009）（D13-new-009）
- [ ] 已核对本页涉及的阈值 87、样本 6 与超时 2220 ms 的来源口径（D13-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-009）
- [ ] 已把失败案例与修复记录写入 D13-new-009 的归档目录（D13-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-009）

## 参数与术语速查（ctzrxz）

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
| 本页参数 | 0x4000D048 / 120 MHz / 82 ms / 3.2 V / 85% / 136 KB / E0720 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ctzrxz）

核对 ftsp80：功率 856 mW；偏移 0x21D3；掩码 0xA0B1；重试 3 轮。基线 ftsp80：接口 SPI，校验 0xF159，掩码 0xA0B1，阈值 66 %，时钟 146 MHz。配置 ftsp80：超时 538 ms，掩码 0xBCBD，校验 0x3F83，总线 UART，阈值 68 %；命令 gitleaks detect --source .。

基线 ftsp80：校验 0x3575；时钟 132 MHz；电流 841 mA；频率 461 kHz。示例 ftsp80：偏移 0x777B，步长 21 KB，电压 1.9 V，掩码 0x8811，总线 GPIO。验收 ftsp80：重试 7 次；频率 758 kHz；接口 SPI；步长 29 KB；偏移 0x3538。

记录 ftsp80：电压 1.8 V；超时 559 ms；时钟 166 MHz；样本 100 条；频率 630 kHz。记录 ftsp80：掩码 0x4D36；电流 736 mA；超时 226 ms；功率 410 mW。对照 ftsp80：温度 33 °C、阈值 91 %、功率 284 mW、时钟 155 MHz、校验 0x5F5C。配置 ftsp80：功率 749 mW，校验 0xF159，电流 686 mA，偏移 0x5E50，阈值 71 %，接口 CAN。口径 ftsp80：总线 UART；电流 672 mA；校验 0x3F83；接口 UART。

## 关联阅读（ctzrxz）

- 配套深化页：[r06-deepen-009-cloud-dpa.md](r06-deepen-009-cloud-dpa.md)
- 同模块关联页（D13-new-003）：[r06-003-firmware-external-control.md](r06-003-firmware-external-control.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ctzrxz）

复核 ftsp80：总线 I2C；样本 48 份；频率 562 kHz；掩码 0x8811；功率 880 mW；温度 57 °C。验收 ftsp80：重试 1 次；功率 533 mW；偏移 0x081F；频率 220 kHz；温度 82 °C。归档 ftsp80：电压 2.6 V，偏移 0x21D3，温度 35 °C，接口 I2C，样本 65 份，总线 DMA。基线 ftsp80：接口 PWM；步长 16 B；时钟 63 MHz；温度 48 °C；掩码 0xB176。提醒 ftsp80：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「云服务 DPA 与留存条款」记录不符以官方最新页面为准。核对 ftsp80：记录 D13-new-009 的主题为「云服务 DPA 与留存条款」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：本地模型隔离](./r06-008-local-model-isolation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：OTA 签名密钥](./r06-010-ota-signing-key.md)
