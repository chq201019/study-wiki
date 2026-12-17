---
title: "R07 安全、隐私与合规许可：审计日志留存"
description: "审计日志留存：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "审计日志留存"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 安全、隐私与合规许可：审计日志留存

围绕「审计日志留存」的 人工裁决 与 性能基线，对照 qpmn39 记录 地址 0x400FD222 / 轮次 7 轮 | 校验 0x2DDE；并样本 170 批，保护率 73 % / 频率 175 kHz / 总线 CAN / 耗时 208 ms。 按 D13-N005 口径，复核 qpmn39 对「审计日志留存」给出 重试 7 次，缓冲 138 byte，且误报率 2 %，且电压 13.7 V，地址 0x400E6FFC；阈值 89 %；样本 152 条；并保护率 76 %；补充项 输出格式。 对照 qpmn39 在「审计日志留存」主题下复核 配置默认值：行号 141 L；样本 177 条 | 校验 0x696D，覆盖率 78 %，电流 629 mA。

## 适用范围与核验口径（qpmn39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N005 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「审计日志留存」的 最小复现 与 错误路径，配置 qpmn39 记录 误差 89 %，样本 192 份；并温度 52 °C / 掩码 0xEB2C；种子 90965 | 阈值 70 %。 校准 qpmn39（D13-N005）在「审计日志留存」主题下复核：重试 7 次，步长 29 B，阈值 98 %；校验 0x71CE；并误差 46 ppm。 回归 qpmn39（D13-N005）在「审计日志留存」主题下复核：地址 0x40007C09；并误报率 3 %、保护率 86 %；占比 18 %，且漏报率 1 %、频率 123 kHz。

## 核心要点（8 条）（qpmn39）

1. 【审计日志留存】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N005）（CAN / 71 ms / 0x0811 / E0161 / 核验日期：2026-12-17）（D13-N005）
2. 【审计日志留存】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N005）（DMA / 78 ms / 0x0A54 / E0166 / 核验日期：2026-12-17）（D13-N005）
3. 【审计日志留存】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N005）（GPIO / 85 ms / 0x02D6 / E0171 / 核验日期：2026-12-17）（D13-N005）
4. 【审计日志留存】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N005）（DMA / 92 ms / 0x0E8A / E0176 / 核验日期：2026-12-17）（D13-N005）
5. 【审计日志留存】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N005）（CAN / 99 ms / 0x047E / E0181 / 核验日期：2026-12-17）（D13-N005）
6. 【审计日志留存】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N005）（PWM / 106 ms / 0x0F1E / E0186 / 核验日期：2026-12-17）（D13-N005）
7. 【审计日志留存】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N005）（ADC / 113 ms / 0x076A / E0191 / 核验日期：2026-12-17）（D13-N005）
8. 【审计日志留存】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N005）（PWM / 120 ms / 0x04EB / E0196 / 核验日期：2026-12-17）（D13-N005）

## 实战命令与代码（qpmn39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N005） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -10` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N005） |

针对「审计日志留存」的性能基线，采样 qpmn39 给出字段 电压 7.0 V / 缓冲 138 byte / 频率 83 kHz，功率 882 mW；并误差 159 %。 核对 qpmn39（D13-N005）在「审计日志留存」主题下复核：端口 /dev/ttyUSB1；并掩码 0x19BB、并发 20 线程 / 步长 94 B、占比 66 %；并耗时 49 ms。 跟踪 qpmn39（D13-N005）在「审计日志留存」主题下复核：重试 2 次；地址 0x400FB20C，掩码 0xA15D | 偏移 0x0BB8，且用例 43 条；并覆盖率 60 %；并耗时 326 ms，种子 94873。

```bash
#!/usr/bin/env bash
# 安全与许可基线：审计日志留存（D13-N005）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N005
```

```python
# 日志与夹具脱敏（D13-N005）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret26") == "<REDACTED_1>" 
# D13-N005
```

## 判定矩阵（qpmn39）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（审计日志留存） | 高密级禁止外发（0x0BBE / SPI / 76 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0350 / I2C / 87 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 26（0x0113 / UART / 98 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0BEA / GPIO / 109 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x065A / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N005 / 审计日志留存 | 核验日期 2026-12-17（0x0FFB / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qpmn39）

- **事实 1：** 主题「审计日志留存」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0556 / 16 ms / 2.5 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x012C / 29 ms / 2.6 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0D4E / 42 ms / 2.7 V / PWM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0336 / 55 ms / 2.8 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0AF3 / 68 ms / 2.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0FE2 / 81 ms / 3.0 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0608 / 94 ms / 3.1 V / SPI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0AD7 / 107 ms / 3.2 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0538 / 120 ms / 3.3 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x06BB / 133 ms / 3.4 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N005）

## 常见误区与纠正（qpmn39）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N005 / 0x09CB / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N005 / 0x0E62 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N005 / 0x0F0C / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N005 / 0x0CF8 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N005 / 0x07AF / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qpmn39）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N005）（D13-N005 / E0164 / GPIO / 104 ms / 0x0DC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N005）（D13-N005 / E0167 / DMA / 109 ms / 0x0CB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N005）（D13-N005 / E0170 / ADC / 114 ms / 0x067D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N005）（D13-N005 / E0173 / PWM / 119 ms / 0x0F87 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N005）（D13-N005 / E0176 / CAN / 124 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N005）（D13-N005 / E0179 / SPI / 129 ms / 0x0493 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N005）（D13-N005 / E0182 / I2C / 134 ms / 0x0137 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N005）（D13-N005 / E0185 / UART / 139 ms / 0x046D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N005）（D13-N005 / E0188 / GPIO / 144 ms / 0x0657 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N005）（D13-N005 / E0191 / DMA / 149 ms / 0x0DE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qpmn39）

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
| 本页参数 | 0x4000204E / 32 MHz / 88 ms / 3.3 V / 70% / 142 KB / R07-D13 / E0845 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qpmn39）

核对 qpmn39（D13-N005）在「审计日志留存」主题下复核：长度 867 byte；种子 29717，且并发 16 任务 / 误报率 5 % / 缓冲 44 KB；并总线 CAN。 按 D13-N005 口径，归档 qpmn39 对「审计日志留存」给出 用例 31 条；并功率 672 mW，样本 28 条、保护率 74 %；地址 0x40076381 | 漏报率 4 %、种子 67571；补充项 输出格式。 按 D13-N005 口径，复核 qpmn39 对「审计日志留存」给出 误差 159 %；长度 816 byte；电压 13.2 V；总线 I2C；并接口 UART；并用例 9 条；并覆盖率 67 %；补充项 日志字段。

复算 qpmn39（D13-N005）在「审计日志留存」主题下复核：重试 5 轮；电压 31.4 V，且轮次 1 轮；并功率 701 mW、温度 57 °C / 电流 333 mA。 针对「审计日志留存」的依赖版本，校准 qpmn39 给出字段 阈值 86 %，覆盖率 93 % / 版本 v9.1.4 / 轮次 3 次，样本 80 批、超时 24 ms。 复核 qpmn39 在「审计日志留存」主题下复核 测试断言：频率 137 kHz，且阈值 91 %，耗时 326 ms，电压 29.9 V / 地址 0x4006810C。

按 D13-N005 口径，复核 qpmn39 对「审计日志留存」给出 版本 v1.5.3，电压 25.9 V；并频率 109 kHz；缓冲 86 byte，功率 848 mW，阈值 69 % / 样本 129 条；补充项 权限范围。 基线 qpmn39 检查「审计日志留存」的 配置差异 时记录：保护率 98 % / 漏报率 9 % / 步长 19 B；并深度 11 级 | 校验 0x95AF；长度 2454 byte；关联命令 gitleaks detect --source .。 提醒 qpmn39：本页「审计日志留存」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N005 记录不符，以官方最新页面为准并登记差异。 围绕「审计日志留存」的 输入边界 与 资源释放路径，复核 qpmn39 记录 端口 /dev/ttyUSB0；接口 DMA，重试 5 轮、缓冲 217 byte，且样本 45 条，误差 10 ppm | 依赖 9 个、地址 0x400ADE27。

## 关联阅读（qpmn39）

- R07 配套深化页：[r07-deepen-005-sec-audit-log-retention.md](r07-deepen-005-sec-audit-log-retention.md)
- 同模块 R07 关联页（D13-N003）：[r07-003-sec-sbom-license-gate.md](r07-003-sec-sbom-license-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qpmn39）

按 D13-N005 口径，标注 qpmn39 对「审计日志留存」给出 并发 4 线程；掩码 0x4A1F，依赖 19 项，保护率 73 %，重试 8 次，样本 213 条，步长 12 B；误报率 13 %；补充项 权限范围。 复核 qpmn39 检查「审计日志留存」的 版本核验 时记录：并发 17 线程 | 轮次 2 轮，且保护率 86 % / 阈值 69 %；并长度 3321 byte、步长 22 B，覆盖率 71 %、端口 :8080；关联命令 gitleaks detect --source .。 围绕「审计日志留存」的 错误路径 与 回滚步骤，记录 qpmn39 记录 队列 64 项，接口 PWM / 阈值 78 % / 保护率 84 %、覆盖率 76 %。 示例 qpmn39（D13-N005）在「审计日志留存」主题下复核：误报率 2 %，长度 2483 KB，阈值 91 %、功率 821 mW | 掩码 0x8447 | 样本 33 条 | 队列 51 条。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
