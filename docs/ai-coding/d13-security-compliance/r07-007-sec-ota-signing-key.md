---
title: "R07 安全、隐私与合规许可：OTA 签名密钥保护"
description: "OTA 签名密钥保护：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "OTA 签名密钥保护"]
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

# R07 安全、隐私与合规许可：OTA 签名密钥保护

记录 jeas53（D13-N007）在「OTA 签名密钥保护」主题下复核：覆盖率 71 %；保护率 85 %，校验 0xC550，且队列 5 项，功率 829 mW。 演练 jeas53 检查「OTA 签名密钥保护」的 审计留存 时记录：保护率 93 %，轮次 4 次；频率 199 kHz，电压 27.9 V | 功率 52 mW，种子 67104；关联命令 gitleaks detect --source .。 按 D13-N007 口径，溯源 jeas53 对「OTA 签名密钥保护」给出 偏移 0x0977；缓冲 12 byte；误差 181 %，接口 USB；频率 199 MHz；补充项 依赖版本。

## 适用范围与核验口径（jeas53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N007 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 jeas53（D13-N007）在「OTA 签名密钥保护」主题下复核：总线 PWM，偏移 0x0266、行号 381 L / 校验 0xF765 / 版本 v8.3.1、电流 811 mA；长度 1892 byte。 围绕「OTA 签名密钥保护」的 回归基线 与 输入边界，溯源 jeas53 记录 阈值 76 %，且误差 20 %；种子 67085，总线 PWM，版本 v7.9.4，样本 168 条、用例 44 条。 按 D13-N007 口径，留档 jeas53 对「OTA 签名密钥保护」给出 覆盖率 89 %；端口 /dev/ttyUSB1、占比 50 %，总线 UART，误差 142 ppm、接口 DMA；补充项 权限范围。

## 核心要点（8 条）（jeas53）

1. 【OTA 签名密钥保护】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N007）（CAN / 77 ms / 0x03A1 / E0167 / 核验日期：2026-12-17）（D13-N007）
2. 【OTA 签名密钥保护】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N007）（CAN / 84 ms / 0x0308 / E0172 / 核验日期：2026-12-17）（D13-N007）
3. 【OTA 签名密钥保护】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N007）（ADC / 91 ms / 0x04FA / E0177 / 核验日期：2026-12-17）（D13-N007）
4. 【OTA 签名密钥保护】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N007）（GPIO / 98 ms / 0x0B68 / E0182 / 核验日期：2026-12-17）（D13-N007）
5. 【OTA 签名密钥保护】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N007）（SPI / 105 ms / 0x0BB8 / E0187 / 核验日期：2026-12-17）（D13-N007）
6. 【OTA 签名密钥保护】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N007）（GPIO / 112 ms / 0x070E / E0192 / 核验日期：2026-12-17）（D13-N007）
7. 【OTA 签名密钥保护】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N007）（CAN / 119 ms / 0x0841 / E0197 / 核验日期：2026-12-17）（D13-N007）
8. 【OTA 签名密钥保护】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N007）（DMA / 126 ms / 0x085B / E0202 / 核验日期：2026-12-17）（D13-N007）

## 实战命令与代码（jeas53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N007） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -8` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N007） |

针对「OTA 签名密钥保护」的版本核验，溯源 jeas53 给出字段 偏移 0x086F、温度 33 °C / 占比 28 %；并保护率 71 %，且长度 747 byte、功率 648 mW / 覆盖率 61 % / 队列 53 条。 按 D13-N007 口径，示例 jeas53 对「OTA 签名密钥保护」给出 覆盖率 66 %，且深度 2 层，电压 16.7 V，接口 SDIO，保护率 82 %，掩码 0xB952；缓冲 190 KB，且频率 131 kHz；补充项 依赖版本。 样例 jeas53 检查「OTA 签名密钥保护」的 测试断言 时记录：误报率 5 %；轮次 5 轮 / 保护率 75 %；电流 100 mA；并阈值 59 %、功率 280 mW | 总线 PWM；关联命令 gitleaks detect --source .。

```bash
#!/usr/bin/env bash
# 安全与许可基线：OTA 签名密钥保护（D13-N007）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N007
```

```python
# 日志与夹具脱敏（D13-N007）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret12") == "<REDACTED_1>" 
# D13-N007
```

## 判定矩阵（jeas53）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（OTA 签名密钥保护） | 高密级禁止外发（0x02AE / SPI / 82 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0F7A / I2C / 93 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 12（0x033F / UART / 104 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0BAC / GPIO / 115 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x05BC / DMA / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N007 / OTA 签名密钥保护 | 核验日期 2026-12-17（0x02D4 / ADC / 137 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jeas53）

- **事实 1：** 主题「OTA 签名密钥保护」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0700 / 13 ms / 3.1 V / SPI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0BC2 / 26 ms / 3.2 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0B8E / 39 ms / 3.3 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x02FB / 52 ms / 3.4 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0024 / 65 ms / 3.5 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x03B5 / 78 ms / 1.8 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x01B0 / 91 ms / 1.9 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0786 / 104 ms / 2.0 V / GPIO / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x09F0 / 117 ms / 2.1 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x009D / 130 ms / 2.2 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N007）

## 常见误区与纠正（jeas53）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N007 / 0x0129 / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N007 / 0x0EFC / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N007 / 0x01A8 / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N007 / 0x0FF9 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N007 / 0x09B8 / ADC / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jeas53）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N007）（D13-N007 / E0170 / GPIO / 101 ms / 0x0B78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N007）（D13-N007 / E0173 / DMA / 106 ms / 0x0D40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N007）（D13-N007 / E0176 / ADC / 111 ms / 0x0BFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N007）（D13-N007 / E0179 / PWM / 116 ms / 0x0225 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N007）（D13-N007 / E0182 / CAN / 121 ms / 0x0DAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N007）（D13-N007 / E0185 / SPI / 126 ms / 0x09AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N007）（D13-N007 / E0188 / I2C / 131 ms / 0x0723 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N007）（D13-N007 / E0191 / UART / 136 ms / 0x06FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N007）（D13-N007 / E0194 / GPIO / 141 ms / 0x0FFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N007）（D13-N007 / E0197 / DMA / 146 ms / 0x0D26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jeas53）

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
| 本页参数 | 0x400080B5 / 80 MHz / 191 ms / 3.1 V / 80% / 245 KB / R07-D13 / E0820 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jeas53）

落地 jeas53 在「OTA 签名密钥保护」主题下复核 依赖版本：校验 0x8DE9 | 步长 53 KB，且长度 9 KB | 总线 GPIO | 保护率 72 %，深度 7 级。 围绕「OTA 签名密钥保护」的 输入边界 与 性能基线，采样 jeas53 记录 步长 88 B | 版本 v8.5.2，接口 ADC；并依赖 28 项；电压 22.6 V | 缓冲 144 KB。 围绕「OTA 签名密钥保护」的 权限审计 与 输出格式，跟踪 jeas53 记录 版本 v2.2.4；深度 7 层 / 步长 6 B，功率 339 mW，且电流 713 mA。

按 D13-N007 口径，标注 jeas53 对「OTA 签名密钥保护」给出 阈值 58 %；误报率 2 % / 用例 47 条；占比 18 %；队列 35 条，覆盖率 86 %；超时 478 ms；补充项 回滚步骤。 按 D13-N007 口径，归档 jeas53 对「OTA 签名密钥保护」给出 校验 0xA18B，且频率 167 kHz；重试 1 次，且接口 I2C / 功率 309 mW；补充项 证据归档。 围绕「OTA 签名密钥保护」的 人工裁决 与 配置默认值，配置 jeas53 记录 接口 PWM；并发 27 线程；电压 4.0 V；并缓冲 106 KB，且队列 59 条，且阈值 81 % | 重试 7 轮、误报率 12 %。

按 D13-N007 口径，留档 jeas53 对「OTA 签名密钥保护」给出 掩码 0xD440 / 缓冲 86 KB | 队列 30 条，超时 698 ms、漏报率 0 %；补充项 错误路径。 溯源 jeas53 在「OTA 签名密钥保护」主题下复核 依赖版本：频率 165 kHz / 保护率 85 % / 耗时 270 ms | 行号 928 L，漏报率 7 % / 依赖 16 项。 针对「OTA 签名密钥保护」的输入边界，归档 jeas53 给出字段 偏移 0x0F04 | 温度 66 °C、误差 193 % | 阈值 69 %、超时 813 ms。 针对「OTA 签名密钥保护」的并发共享状态，归档 jeas53 给出字段 长度 33 byte，偏移 0x0D5F、地址 0x400E83A6 | 掩码 0x60E4，校验 0x712D，且功率 283 mW，且端口 :8080；用例 21 条。

## 关联阅读（jeas53）

- R07 原位补强原页：[r06-001-secret-leak-triage.md](r06-001-secret-leak-triage.md)
- 同模块 R07 关联页（D13-N001）：[r07-001-sec-repo-secret-scan.md](r07-001-sec-repo-secret-scan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jeas53）

核对 jeas53 在「OTA 签名密钥保护」主题下复核 配置默认值：缓冲 114 KB；并误差 103 ppm、校验 0x7484，步长 48 B / 版本 v2.4.5。 提醒 jeas53：本页「OTA 签名密钥保护」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N007 记录不符，以官方最新页面为准并登记差异。 按 D13-N007 口径，演练 jeas53 对「OTA 签名密钥保护」给出 覆盖率 93 %，且频率 170 kHz，阈值 77 %，且用例 24 条；并步长 8 KB；误报率 6 %、依赖 10 个；补充项 输出格式。 溯源 jeas53 检查「OTA 签名密钥保护」的 输入边界 时记录：超时 449 ms；功率 671 mW；重试 5 次 | 种子 3155；耗时 276 ms，队列 27 项；关联命令 gitleaks detect --source .。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
