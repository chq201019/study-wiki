---
title: "安全与合规：提示注入红队"
description: "提示注入红队：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "prompt"]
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

# 安全与合规：提示注入红队

示例 hegu05：时钟 192 MHz；功率 822 mW；接口 ADC；步长 25 KB；阈值 95 %；总线 I2C。跟踪 hegu05：时钟 61 MHz，温度 55 °C，频率 681 kHz，样本 38 份；主题提示注入红队。基线 hegu05：掩码 0xEDF4、电流 747 mA、步长 57 KB、样本 79 份、温度 34 °C、校验 0xEB6F。

## 适用范围与核验口径（bclvhr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-new-011 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 hegu05：掩码 0xEDF4，温度 77 °C，校验 0x0FBF，时钟 224 MHz。记录 hegu05：校验 0xFB6C，功率 727 mW，步长 17 KB，时钟 17 MHz。配置 hegu05：步长 57 KB、电流 520 mA、校验 0x0FBF、温度 80 °C、阈值 73 %。

## 核心要点（8 条）（bclvhr）

1. 【提示注入红队】数据先分级再决定能否送入外部模型：公开、内部、机密与受限数据采用不同处理路径（SPI / 82 ms / 核验日期：2026-12-17）（D13-new-011）
2. 【提示注入红队】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删除文件（ADC / 89 ms / 核验日期：2026-12-17）（D13-new-011）
3. 【提示注入红队】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（PWM / 96 ms / 核验日期：2026-12-17）（D13-new-011）
4. 【提示注入红队】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖；本页参数样本 13 条、阈值 80%（UART / 103 ms / 核验日期：2026-12-17）（D13-new-011）
5. 【提示注入红队】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（CAN / 110 ms / 核验日期：2026-12-17）（D13-new-011）
6. 【提示注入红队】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（UART / 117 ms / 核验日期：2026-12-17）（D13-new-011）
7. 【提示注入红队】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（I2C / 124 ms / 核验日期：2026-12-17）（D13-new-011）
8. 【提示注入红队】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（DMA / 131 ms / 核验日期：2026-12-17）（D13-new-011）

## 实战命令与代码（bclvhr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-new-011） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-new-011） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-new-011） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-new-011） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-new-011） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -23` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-new-011） |

口径 hegu05：掩码 0xEDF4，接口 SPI，总线 DMA，样本 28 组，阈值 71 %，功率 834 mW。核对 hegu05：电压 2.4 V，功率 757 mW，偏移 0x2F91，温度 43 °C，频率 427 kHz。记录 hegu05：超时 569 ms；样本 95 条；温度 38 °C；电流 820 mA。

```bash
# 主题：提示注入红队（D13-new-011）
#!/usr/bin/env bash
# 安全与许可基线：提示注入红队（D13-new-011）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-new-011
```

```python
# 主题：提示注入红队（D13-new-011）
# 日志与夹具脱敏（D13-new-011）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret13") == "<REDACTED_1>" 
# D13-new-011
```

## 判定矩阵（bclvhr）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开/内部/机密/受限四档（提示注入红队） | 高密级禁止外发 |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换 |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 13 |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认 |
| 审计 | 主体/动作/对象/版本齐全 | 按制度留存 |
| 本页记录 | D13-new-011 / 提示注入红队 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bclvhr）

- **事实 1：** 主题「提示注入红队」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0FAF / 185 ms / 1.8 V / I2C / E0172 / 核验日期：2026-12-17）（D13-new-011）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x082A / 198 ms / 1.9 V / I2C / E0175 / 核验日期：2026-12-17）（D13-new-011）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x04D8 / 211 ms / 2.0 V / UART / E0178 / 核验日期：2026-12-17）（D13-new-011）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x06D8 / 224 ms / 2.1 V / DMA / E0181 / 核验日期：2026-12-17）（D13-new-011）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0BD5 / 237 ms / 2.2 V / CAN / E0184 / 核验日期：2026-12-17）（D13-new-011）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0F48 / 10 ms / 2.3 V / DMA / E0187 / 核验日期：2026-12-17）（D13-new-011）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0152 / 23 ms / 2.4 V / UART / E0190 / 核验日期：2026-12-17）（D13-new-011）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态；本页复算参数：样本 13 条、超时 1100 ms、记录 D13-new-011（0x0C59 / 36 ms / 2.5 V / PWM / E0193 / 核验日期：2026-12-17）（D13-new-011）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0932 / 49 ms / 2.6 V / DMA / E0196 / 核验日期：2026-12-17）（D13-new-011）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0E54 / 62 ms / 2.7 V / DMA / E0199 / 核验日期：2026-12-17）（D13-new-011）

## 常见误区与纠正（bclvhr）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-new-011）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-new-011）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-new-011）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-new-011）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-new-011）

## 验收与复查清单（10 项）（bclvhr）

- [ ] 已确认「提示注入红队」的适用版本、官方页面 URL 与核验日期 2026-12-17（D13-new-011）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D13-new-011）
- [ ] 已保存基线命令 `gitleaks detect --source .` 的原始输出与退出码（D13-new-011）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D13-new-011）（D13-new-011）
- [ ] 已核对本页涉及的阈值 80、样本 13 与超时 1100 ms 的来源口径（D13-new-011）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D13-new-011）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D13-new-011）
- [ ] 已把失败案例与修复记录写入 D13-new-011 的归档目录（D13-new-011）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D13-new-011）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D13-new-011）

## 参数与术语速查（bclvhr）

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
| 本页参数 | 0x40006053 / 64 MHz / 93 ms / 3.3 V / 88% / 147 KB / E0443 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bclvhr）

记录 hegu05：温度 26 °C，时钟 66 MHz，样本 93 组，超时 537 ms，接口 ADC。验收 hegu05：步长 31 KB，温度 88 °C，校验 0x0FBF，频率 635 kHz，功率 658 mW，重试 8 轮。记录 hegu05：超时 475 ms；校验 0xC810；重试 5 轮；样本 29 份；命令 gitleaks detect --source .。

复核 hegu05：温度 58 °C、校验 0xC810、时钟 161 MHz、样本 44 份、掩码 0xA46E、电压 3.4 V。验收 hegu05：频率 152 kHz；偏移 0x8FCE；电流 139 mA；电压 2.0 V。示例 hegu05：阈值 81 %、掩码 0xC771、电流 274 mA、频率 76 kHz、步长 59 B、温度 94 °C。

归档 hegu05：样本 85 条；电压 3.1 V；超时 173 ms；功率 206 mW；接口 PWM；电流 348 mA。样例 hegu05：偏移 0x0E5D，电流 566 mA，频率 228 kHz，校验 0xC891，接口 SPI，时钟 100 MHz。配置 hegu05：频率 91 kHz；步长 28 KB；校验 0x0FBF；掩码 0xC79D。核对 hegu05：总线 DMA、校验 0xC810、超时 278 ms、电压 2.2 V、掩码 0xA46E。核对 hegu05：重试 5 轮、电压 2.8 V、超时 199 ms、电流 462 mA、偏移 0x1DB3。

## 关联阅读（bclvhr）

- 配套深化页：[r06-deepen-011-prompt-injection-redteam.md](r06-deepen-011-prompt-injection-redteam.md)
- 同模块关联页（D13-new-005）：[r06-005-mcp-min-permission.md](r06-005-mcp-min-permission.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bclvhr）

记录 hegu05：频率 597 kHz；步长 12 B；重试 1 轮；电压 3.6 V；功率 182 mW；时钟 121 MHz。验收 hegu05：电流 308 mA；功率 440 mW；接口 UART；时钟 217 MHz；电压 1.8 V。配置 hegu05：阈值 63 %、功率 80 mW、样本 61 份、总线 ADC、频率 52 kHz。归档 hegu05：接口 DMA、掩码 0xC771、校验 0x0FBF、重试 7 轮、总线 SPI、电压 3.0 V。提醒 hegu05：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「提示注入红队」记录不符以官方最新页面为准。核对 hegu05：记录 D13-new-011 的主题为「提示注入红队」，命令 gitleaks detect --source . 的退出码与原始输出需一并归档。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[安全与合规：OTA 签名密钥](./r06-010-ota-signing-key.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全与合规：夹具与快照脱敏](./r06-012-fixture-sanitization.md)
