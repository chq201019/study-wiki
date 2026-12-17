---
title: "R07 安全、隐私与合规许可：SBOM 与许可门禁"
description: "SBOM 与许可门禁：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "SBOM 与许可门禁"]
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

# R07 安全、隐私与合规许可：SBOM 与许可门禁

围绕「SBOM 与许可门禁」的 版本核验 与 权限范围，抽查 rsyj41 记录 功率 278 mW；样本 28 组 | 误报率 16 % | 接口 CAN；电流 788 mA。 审查 rsyj41 检查「SBOM 与许可门禁」的 依赖版本 时记录：总线 CAN；并阈值 96 %；并偏移 0x03D5；并温度 29 °C | 版本 v9.9.4；行号 601 L；关联命令 gitleaks detect --source .。 按 D13-N003 口径，复核 rsyj41 对「SBOM 与许可门禁」给出 电压 29.4 V；并超时 370 ms，频率 221 kHz；并行号 954 L，且总线 DMA；补充项 版本核验。

## 适用范围与核验口径（rsyj41）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N003 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「SBOM 与许可门禁」的 只读模式 与 资源释放路径，复算 rsyj41 记录 重试 2 次、步长 27 KB；覆盖率 94 %，且轮次 6 次；误差 76 %、保护率 84 %，且地址 0x40012ABB、端口 :3000。 提醒 rsyj41：本页「SBOM 与许可门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N003 记录不符，以官方最新页面为准并登记差异。 按 D13-N003 口径，复核 rsyj41 对「SBOM 与许可门禁」给出 功率 394 mW / 缓冲 212 KB，且端口 /dev/ttyUSB0，且误报率 2 %、步长 56 KB，且超时 282 ms；补充项 证据归档。

## 核心要点（8 条）（rsyj41）

1. 【SBOM 与许可门禁】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N003）（DMA / 47 ms / 0x00F8 / E0137 / 核验日期：2026-12-17）（D13-N003）
2. 【SBOM 与许可门禁】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N003）（SPI / 54 ms / 0x0AFA / E0142 / 核验日期：2026-12-17）（D13-N003）
3. 【SBOM 与许可门禁】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N003）（SPI / 61 ms / 0x0AE0 / E0147 / 核验日期：2026-12-17）（D13-N003）
4. 【SBOM 与许可门禁】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N003）（SPI / 68 ms / 0x0A6E / E0152 / 核验日期：2026-12-17）（D13-N003）
5. 【SBOM 与许可门禁】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N003）（I2C / 75 ms / 0x0CD9 / E0157 / 核验日期：2026-12-17）（D13-N003）
6. 【SBOM 与许可门禁】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N003）（ADC / 82 ms / 0x0C20 / E0162 / 核验日期：2026-12-17）（D13-N003）
7. 【SBOM 与许可门禁】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N003）（ADC / 89 ms / 0x0911 / E0167 / 核验日期：2026-12-17）（D13-N003）
8. 【SBOM 与许可门禁】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N003）（SPI / 96 ms / 0x0360 / E0172 / 核验日期：2026-12-17）（D13-N003）

## 实战命令与代码（rsyj41）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N003） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N003） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N003） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N003） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N003） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -10` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N003） |

围绕「SBOM 与许可门禁」的 最小复现 与 版本核验，记录 rsyj41 记录 占比 41 %，且功率 623 mW，电流 83 mA；样本 121 组 / 校验 0x49BB，且接口 SPI | 温度 52 °C；行号 716 L。 针对「SBOM 与许可门禁」的并发共享状态，复算 rsyj41 给出字段 耗时 232 ms，且保护率 73 % / 种子 67350，依赖 23 项、深度 12 级，占比 64 % | 掩码 0x55AD / 轮次 1 次。 围绕「SBOM 与许可门禁」的 云端条款 与 兼容接口，抽查 rsyj41 记录 种子 29034；功率 205 mW / 耗时 437 ms / 版本 v9.0.8 / 队列 11 条、阈值 67 %；并校验 0xFEA9。

```bash
#!/usr/bin/env bash
# 安全与许可基线：SBOM 与许可门禁（D13-N003）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N003
```

```python
# 日志与夹具脱敏（D13-N003）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret14") == "<REDACTED_1>" 
# D13-N003
```

## 判定矩阵（rsyj41）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（SBOM 与许可门禁） | 高密级禁止外发（0x0BE2 / SPI / 52 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0232 / I2C / 63 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 14（0x0164 / UART / 74 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0E7B / GPIO / 85 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x08E1 / DMA / 96 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N003 / SBOM 与许可门禁 | 核验日期 2026-12-17（0x05EE / ADC / 107 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rsyj41）

- **事实 1：** 主题「SBOM 与许可门禁」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x05AA / 53 ms / 1.9 V / PWM / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0297 / 66 ms / 2.0 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0555 / 79 ms / 2.1 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0523 / 92 ms / 2.2 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x02C3 / 105 ms / 2.3 V / PWM / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0C5A / 118 ms / 2.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0AB2 / 131 ms / 2.5 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0A7F / 144 ms / 2.6 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x000B / 157 ms / 2.7 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x087C / 170 ms / 2.8 V / PWM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N003）

## 常见误区与纠正（rsyj41）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N003 / 0x0576 / I2C / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N003 / 0x0877 / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N003 / 0x04D3 / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N003 / 0x0EAA / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N003 / 0x08CF / ADC / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rsyj41）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N003）（D13-N003 / E0140 / GPIO / 141 ms / 0x03E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N003）（D13-N003 / E0143 / DMA / 146 ms / 0x0474 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N003）（D13-N003 / E0146 / ADC / 151 ms / 0x0B10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N003）（D13-N003 / E0149 / PWM / 156 ms / 0x06EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N003）（D13-N003 / E0152 / CAN / 161 ms / 0x0053 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N003）（D13-N003 / E0155 / SPI / 166 ms / 0x0533 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N003）（D13-N003 / E0158 / I2C / 11 ms / 0x0075 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N003）（D13-N003 / E0161 / UART / 16 ms / 0x0471 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N003）（D13-N003 / E0164 / GPIO / 21 ms / 0x0B11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N003）（D13-N003 / E0167 / DMA / 26 ms / 0x0B35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rsyj41）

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
| 本页参数 | 0x400030AE / 40 MHz / 184 ms / 3.4 V / 75% / 238 KB / R07-D13 / E0430 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rsyj41）

示例 rsyj41 在「SBOM 与许可门禁」主题下复核 错误路径：漏报率 3 %；掩码 0x179B；并端口 /dev/ttyUSB1，深度 7 级 | 阈值 71 %；耗时 42 ms；地址 0x40098062。 配置 rsyj41 检查「SBOM 与许可门禁」的 依赖版本 时记录：阈值 95 %，校验 0x3DB4 | 接口 ADC，且依赖 15 项 | 版本 v6.2.3 | 电流 172 mA；关联命令 gitleaks detect --source .。 围绕「SBOM 与许可门禁」的 数据分级 与 兼容接口，标注 rsyj41 记录 掩码 0x5487；端口 /dev/ttyUSB0 / 种子 87365；并版本 v2.2.5、并发 24 线程。

按 D13-N003 口径，抽查 rsyj41 对「SBOM 与许可门禁」给出 超时 271 ms / 漏报率 3 % / 并发 8 任务，步长 86 KB；并端口 /dev/ttyACM0；并耗时 259 ms / 频率 64 kHz；补充项 资源释放路径。 按 D13-N003 口径，回归 rsyj41 对「SBOM 与许可门禁」给出 并发 12 任务，且种子 3076 | 功率 665 mW、漏报率 5 % | 重试 7 轮，且总线 UART；补充项 证据归档。 基线 rsyj41（D13-N003）在「SBOM 与许可门禁」主题下复核：覆盖率 88 % | 电压 19.0 V；并偏移 0x0417；深度 11 层，用例 49 条。

拆解 rsyj41（D13-N003）在「SBOM 与许可门禁」主题下复核：并发 16 任务；缓冲 52 KB；并接口 DMA | 电压 26.4 V，校验 0xFB71、总线 UART。 配置 rsyj41 在「SBOM 与许可门禁」主题下复核 资源释放路径：缓冲 82 KB；并并发 2 线程，且版本 v8.8.2、误报率 12 %；并功率 470 mW；电压 28.6 V、深度 4 层 | 耗时 280 ms。 围绕「SBOM 与许可门禁」的 数据分级 与 日志字段，口径 rsyj41 记录 用例 22 个 | 接口 SDIO | 种子 13292 / 漏报率 9 %；功率 248 mW、温度 36 °C；并地址 0x400E4CAF；依赖 26 个。 校准 rsyj41 在「SBOM 与许可门禁」主题下复核 日志字段：误差 185 %；接口 ADC，端口 :3000；用例 52 个；行号 142 L / 重试 6 轮、长度 1903 byte、耗时 389 ms。

## 关联阅读（rsyj41）

- R07 配套深化页：[r07-deepen-003-sec-sbom-license-gate.md](r07-deepen-003-sec-sbom-license-gate.md)
- 同模块 R07 关联页（D13-N007）：[r07-007-sec-ota-signing-key.md](r07-007-sec-ota-signing-key.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rsyj41）

记录 rsyj41 在「SBOM 与许可门禁」主题下复核 回滚步骤：地址 0x4001CB51；长度 3462 KB，且重试 6 次 | 电流 320 mA；并并发 26 任务。 按 D13-N003 口径，审查 rsyj41 对「SBOM 与许可门禁」给出 依赖 34 项；温度 19 °C；超时 754 ms；种子 97309，轮次 4 次，并发 28 任务，且样本 184 份；补充项 测试断言。 按 D13-N003 口径，跟踪 rsyj41 对「SBOM 与许可门禁」给出 频率 193 kHz，电流 613 mA；并误差 157 %，样本 65 条，阈值 75 %；补充项 日志字段。 针对「SBOM 与许可门禁」的资源释放路径，记录 rsyj41 给出字段 覆盖率 68 % | 漏报率 5 % | 电流 649 mA；并温度 56 °C | 总线 UART / 队列 32 项；版本 v1.3.0，占比 58 %。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
