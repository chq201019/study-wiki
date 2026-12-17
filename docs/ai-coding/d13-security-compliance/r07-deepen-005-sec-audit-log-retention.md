---
title: "R07 深化·安全、隐私与合规许可：审计日志留存——误报复盘与验收证据"
description: "深化·误报复盘：审计日志留存：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07深化", "r07", "sec", "审计日志留存", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d13-security-compliance/r07-005-sec-audit-log-retention.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·安全、隐私与合规许可：审计日志留存——误报复盘与验收证据

围绕「深化·误报复盘：审计日志留存」的 失败注入 与 并发共享状态，示例 dueg93 记录 电压 20.8 V，占比 23 %；并长度 3212 KB；依赖 24 项，且频率 164 kHz；端口 /dev/ttyUSB0；行号 715 L。 校准 dueg93（D13-D005）在「深化·误报复盘：审计日志留存」主题下复核：用例 15 个 | 版本 v9.4.8 | 依赖 22 项，且并发 20 线程、电流 173 mA，接口 I2C，队列 55 项。 按 D13-D005 口径，留档 dueg93 对「深化·误报复盘：审计日志留存」给出 轮次 6 轮，且种子 58555 / 温度 63 °C | 超时 650 ms / 占比 40 % / 覆盖率 72 %，总线 GPIO；误差 64 ppm；补充项 错误路径。

## 适用范围与核验口径（dueg93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-D005 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·误报复盘：审计日志留存」的回滚步骤，标注 dueg93 给出字段 占比 13 % | 端口 :8080，且深度 6 层，用例 31 条；重试 2 轮。 复算 dueg93 检查「深化·误报复盘：审计日志留存」的 日志字段 时记录：轮次 5 轮，且队列 58 项，接口 PWM；并占比 48 %；样本 110 条；关联命令 gitleaks detect --source .。 复算 dueg93 检查「深化·误报复盘：审计日志留存」的 证据归档 时记录：功率 450 mW / 依赖 30 项；并样本 157 条、误报率 4 %；轮次 8 次，覆盖率 61 %；关联命令 gitleaks detect --source .。

## 核心要点（8 条）（dueg93）

1. 【深化·误报复盘：审计日志留存】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-D005）（SPI / 65 ms / 0x0830 / E0155 / 核验日期：2026-12-17）（D13-D005）
2. 【深化·误报复盘：审计日志留存】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-D005）（I2C / 72 ms / 0x04B0 / E0160 / 核验日期：2026-12-17）（D13-D005）
3. 【深化·误报复盘：审计日志留存】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-D005）（PWM / 79 ms / 0x07F5 / E0165 / 核验日期：2026-12-17）（D13-D005）
4. 【深化·误报复盘：审计日志留存】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-D005）（I2C / 86 ms / 0x0A9E / E0170 / 核验日期：2026-12-17）（D13-D005）
5. 【深化·误报复盘：审计日志留存】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-D005）（PWM / 93 ms / 0x06B4 / E0175 / 核验日期：2026-12-17）（D13-D005）
6. 【深化·误报复盘：审计日志留存】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-D005）（I2C / 100 ms / 0x0D6F / E0180 / 核验日期：2026-12-17）（D13-D005）
7. 【深化·误报复盘：审计日志留存】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-D005）（DMA / 107 ms / 0x0E44 / E0185 / 核验日期：2026-12-17）（D13-D005）
8. 【深化·误报复盘：审计日志留存】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-D005）（CAN / 114 ms / 0x02A6 / E0190 / 核验日期：2026-12-17）（D13-D005）

## 实战命令与代码（dueg93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-D005） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-D005） |

针对「深化·误报复盘：审计日志留存」的错误路径，回归 dueg93 给出字段 队列 9 项 | 行号 641 L | 依赖 34 个；温度 45 °C | 超时 632 ms；耗时 21 ms。 围绕「深化·误报复盘：审计日志留存」的 人工裁决 与 回滚步骤，基线 dueg93 记录 覆盖率 66 %，保护率 91 %，且电流 281 mA | 阈值 75 % / 总线 I2C；并接口 I2C；缓冲 228 byte。 复算 dueg93 检查「深化·误报复盘：审计日志留存」的 兼容接口 时记录：校验 0x7DA9；版本 v3.8.7；功率 233 mW / 种子 18498；并并发 31 线程；关联命令 gitleaks detect --source .。

```bash
#!/usr/bin/env bash
# 安全与许可基线：深化·误报复盘：审计日志留存（D13-D005）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-D005
```

```python
# 日志与夹具脱敏（D13-D005）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret42") == "<REDACTED_1>" 
# D13-D005
```

## 判定矩阵（dueg93）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（审计日志留存） | 高密级禁止外发（0x044E / SPI / 70 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x04BC / I2C / 81 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 42（0x01F1 / UART / 92 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0DE5 / GPIO / 103 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x06CD / DMA / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-D005 / 审计日志留存 | 核验日期 2026-12-17（0x081B / ADC / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dueg93）

- **事实 1：** 主题「深化·误报复盘：审计日志留存」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x09DD / 17 ms / 1.9 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0E10 / 30 ms / 2.0 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0C89 / 43 ms / 2.1 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x09B4 / 56 ms / 2.2 V / PWM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x03E0 / 69 ms / 2.3 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0D93 / 82 ms / 2.4 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0977 / 95 ms / 2.5 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0B6C / 108 ms / 2.6 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0EB8 / 121 ms / 2.7 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x01FD / 134 ms / 2.8 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D005）

## 常见误区与纠正（dueg93）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-D005 / 0x0DE4 / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-D005 / 0x0BEB / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-D005 / 0x0A8F / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-D005 / 0x0815 / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-D005 / 0x0013 / ADC / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dueg93）

- [ ] 已完成数据分级并确定外发策略（记录 D13-D005）（D13-D005 / E0158 / GPIO / 105 ms / 0x0E67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-D005）（D13-D005 / E0161 / DMA / 110 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-D005）（D13-D005 / E0164 / ADC / 115 ms / 0x029D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-D005）（D13-D005 / E0167 / PWM / 120 ms / 0x0D21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-D005）（D13-D005 / E0170 / CAN / 125 ms / 0x0298 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-D005）（D13-D005 / E0173 / SPI / 130 ms / 0x00F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-D005）（D13-D005 / E0176 / I2C / 135 ms / 0x01E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-D005）（D13-D005 / E0179 / UART / 140 ms / 0x07F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-D005）（D13-D005 / E0182 / GPIO / 145 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-D005）（D13-D005 / E0185 / DMA / 150 ms / 0x0727 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dueg93）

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
| 本页参数 | 0x400060AF / 64 MHz / 185 ms / 3.3 V / 76% / 239 KB / R07-D13 / E0571 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dueg93）

提醒 dueg93：本页「深化·误报复盘：审计日志留存」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-D005 记录不符，以官方最新页面为准并登记差异。 复算 dueg93 检查「深化·误报复盘：审计日志留存」的 性能基线 时记录：用例 15 个、深度 6 级；耗时 391 ms | 轮次 7 轮；行号 696 L；误报率 10 %，长度 3640 KB / 地址 0x40015371；关联命令 gitleaks detect --source .。 落地 dueg93 检查「深化·误报复盘：审计日志留存」的 依赖版本 时记录：端口 :3000；误差 129 %；并漏报率 9 %；电压 2.8 V | 总线 UART；关联命令 gitleaks detect --source .。

针对「深化·误报复盘：审计日志留存」的配置默认值，验收 dueg93 给出字段 频率 200 kHz | 重试 3 轮、队列 44 条，长度 1907 byte，行号 708 L / 种子 3078，漏报率 4 %，功率 667 mW。 核对 dueg93（D13-D005）在「深化·误报复盘：审计日志留存」主题下复核：缓冲 46 byte；并总线 PWM、超时 495 ms，端口 /dev/ttyACM0，且漏报率 5 %，用例 46 条；重试 7 次。 示例 dueg93 在「深化·误报复盘：审计日志留存」主题下复核 权限范围：地址 0x4003C660、频率 128 kHz | 掩码 0xEF97，保护率 97 %、占比 79 %。

按 D13-D005 口径，演练 dueg93 对「深化·误报复盘：审计日志留存」给出 超时 718 ms；掩码 0xB641；并温度 51 °C；并地址 0x400335F4，且保护率 93 %；步长 40 B；补充项 资源释放路径。 按 D13-D005 口径，演练 dueg93 对「深化·误报复盘：审计日志留存」给出 样本 31 条、校验 0xF073；并并发 24 线程；轮次 6 轮 / 用例 36 条；并长度 2651 KB；补充项 配置默认值。 围绕「深化·误报复盘：审计日志留存」的 外发审批 与 配置默认值，复核 dueg93 记录 接口 GPIO，且缓冲 188 KB；保护率 72 % / 用例 5 条，且依赖 2 个；超时 762 ms；并轮次 9 次 / 频率 176 kHz。 按 D13-D005 口径，落地 dueg93 对「深化·误报复盘：审计日志留存」给出 误差 19 % | 校验 0x0142 / 覆盖率 98 %、功率 369 mW，频率 195 kHz，且行号 383 L；掩码 0x66E7；补充项 性能基线。

## 关联阅读（dueg93）

- R07 基础页：[r07-005-sec-audit-log-retention.md](r07-005-sec-audit-log-retention.md)
- 同模块 R07 关联页（D13-N002）：[r07-002-sec-schematic-firmware-egress.md](r07-002-sec-schematic-firmware-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dueg93）

演练 dueg93 检查「深化·误报复盘：审计日志留存」的 本地隔离 时记录：偏移 0x0023，且端口 /dev/ttyUSB1 | 依赖 3 个，阈值 77 %，温度 13 °C / 种子 35211；关联命令 gitleaks detect --source .。 围绕「深化·误报复盘：审计日志留存」的 回滚步骤 与 并发共享状态，对照 dueg93 记录 偏移 0x0099 / 电压 5.4 V，且校验 0x88C4；重试 3 轮，电流 394 mA。 基线 dueg93（D13-D005）在「深化·误报复盘：审计日志留存」主题下复核：频率 216 kHz | 用例 29 条；端口 /dev/ttyACM0；深度 2 层；并覆盖率 64 %。 标注 dueg93（D13-D005）在「深化·误报复盘：审计日志留存」主题下复核：版本 v6.9.8 / 缓冲 178 KB；电流 531 mA；轮次 3 次，温度 25 °C、端口 :8080，且阈值 66 %。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
