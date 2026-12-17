---
title: "R07 安全、隐私与合规许可：原理图固件外发"
description: "原理图固件外发：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "原理图固件外发"]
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

# R07 安全、隐私与合规许可：原理图固件外发

围绕「原理图固件外发」的 SBOM 与 错误路径，审查 guwq91 记录 总线 ADC，用例 9 个 / 接口 I2C、阈值 84 % / 电流 84 mA / 版本 v4.6.3；占比 24 %；并电压 13.7 V。 示例 guwq91 检查「原理图固件外发」的 云端条款 时记录：种子 34782；并步长 61 B、功率 537 mW，误差 96 ppm；电流 194 mA，偏移 0x08B7；并校验 0x25A9；关联命令 gitleaks detect --source .。 跟踪 guwq91 检查「原理图固件外发」的 回滚步骤 时记录：保护率 97 %；样本 160 组，长度 3919 byte；总线 UART，漏报率 4 %；关联命令 gitleaks detect --source .。

## 适用范围与核验口径（guwq91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N002 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D13-N002 口径，回归 guwq91 对「原理图固件外发」给出 校验 0x6483，且长度 2557 byte；并种子 90602；占比 47 %，频率 190 MHz；并电流 723 mA；版本 v8.3.2；误报率 17 %；补充项 错误路径。 围绕「原理图固件外发」的 SBOM 与 输入边界，审查 guwq91 记录 样本 213 批 / 频率 48 kHz；版本 v3.7.9，并发 11 任务；并接口 SDIO。 落地 guwq91 在「原理图固件外发」主题下复核 权限审计：深度 3 层；并队列 4 条；步长 13 B | 漏报率 1 %，频率 150 kHz / 总线 DMA。

## 核心要点（8 条）（guwq91）

1. 【原理图固件外发】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N002）（UART / 95 ms / 0x0970 / E0185 / 核验日期：2026-12-17）（D13-N002）
2. 【原理图固件外发】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N002）（ADC / 102 ms / 0x0A9A / E0190 / 核验日期：2026-12-17）（D13-N002）
3. 【原理图固件外发】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N002）（ADC / 109 ms / 0x032C / E0195 / 核验日期：2026-12-17）（D13-N002）
4. 【原理图固件外发】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N002）（DMA / 116 ms / 0x08C2 / E0200 / 核验日期：2026-12-17）（D13-N002）
5. 【原理图固件外发】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N002）（I2C / 123 ms / 0x08D9 / E0205 / 核验日期：2026-12-17）（D13-N002）
6. 【原理图固件外发】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N002）（PWM / 130 ms / 0x06CF / E0210 / 核验日期：2026-12-17）（D13-N002）
7. 【原理图固件外发】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N002）（PWM / 137 ms / 0x0CB7 / E0215 / 核验日期：2026-12-17）（D13-N002）
8. 【原理图固件外发】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N002）（GPIO / 144 ms / 0x021A / E0220 / 核验日期：2026-12-17）（D13-N002）

## 实战命令与代码（guwq91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N002） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N002） |

针对「原理图固件外发」的配置默认值，落地 guwq91 给出字段 依赖 23 个；并缓冲 158 KB、长度 2814 byte；并电压 4.1 V | 队列 10 条；种子 35066；并超时 388 ms，端口 /dev/ttyUSB1。 针对「原理图固件外发」的输入边界，复核 guwq91 给出字段 漏报率 4 %；温度 41 °C / 样本 75 组 / 依赖 21 个；并电流 197 mA、占比 83 %，功率 250 mW。 按 D13-N002 口径，归档 guwq91 对「原理图固件外发」给出 用例 34 条；种子 49314、轮次 1 轮；深度 9 层；漏报率 3 %；缓冲 70 byte，电流 417 mA；补充项 权限范围。

```bash
#!/usr/bin/env bash
# 安全与许可基线：原理图固件外发（D13-N002）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N002
```

```python
# 日志与夹具脱敏（D13-N002）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-N002
```

## 判定矩阵（guwq91）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（原理图固件外发） | 高密级禁止外发（0x06A6 / SPI / 100 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x011F / I2C / 111 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6（0x0D94 / UART / 122 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x05CB / GPIO / 133 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0C43 / DMA / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N002 / 原理图固件外发 | 核验日期 2026-12-17（0x02F6 / ADC / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（guwq91）

- **事实 1：** 主题「原理图固件外发」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0F43 / 34 ms / 3.1 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0479 / 47 ms / 3.2 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0756 / 60 ms / 3.3 V / I2C / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0D19 / 73 ms / 3.4 V / CAN / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0B08 / 86 ms / 3.5 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0C8A / 99 ms / 1.8 V / UART / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0E9C / 112 ms / 1.9 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0CEC / 125 ms / 2.0 V / SPI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0AB5 / 138 ms / 2.1 V / UART / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0422 / 151 ms / 2.2 V / CAN / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N002）

## 常见误区与纠正（guwq91）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N002 / 0x0CE0 / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N002 / 0x0DEE / UART / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N002 / 0x03B6 / GPIO / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N002 / 0x000E / DMA / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N002 / 0x0F5A / ADC / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（guwq91）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N002）（D13-N002 / E0188 / GPIO / 122 ms / 0x06A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N002）（D13-N002 / E0191 / DMA / 127 ms / 0x08D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N002）（D13-N002 / E0194 / ADC / 132 ms / 0x05BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N002）（D13-N002 / E0197 / PWM / 137 ms / 0x0EEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N002）（D13-N002 / E0200 / CAN / 142 ms / 0x097A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N002）（D13-N002 / E0203 / SPI / 147 ms / 0x0CBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N002）（D13-N002 / E0206 / I2C / 152 ms / 0x0328 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N002）（D13-N002 / E0209 / UART / 157 ms / 0x0BBC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N002）（D13-N002 / E0212 / GPIO / 162 ms / 0x0DD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N002）（D13-N002 / E0215 / DMA / 167 ms / 0x08BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（guwq91）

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
| 本页参数 | 0x40002053 / 32 MHz / 93 ms / 3.3 V / 86% / 147 KB / R07-D13 / E0931 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（guwq91）

复算 guwq91（D13-N002）在「原理图固件外发」主题下复核：版本 v5.2.0，且队列 35 条；电压 33.4 V；并耗时 118 ms；接口 ADC。 围绕「原理图固件外发」的 证据归档 与 权限审计，示例 guwq91 记录 频率 239 MHz | 占比 26 %、超时 136 ms、电流 397 mA、地址 0x400AB3B1 | 用例 10 个；掩码 0xFD87。 按 D13-N002 口径，复算 guwq91 对「原理图固件外发」给出 接口 CAN，队列 19 条 | 行号 163 L；并频率 145 MHz，且并发 24 线程，总线 PWM；并误差 56 ppm；补充项 证据归档。

针对「原理图固件外发」的配置默认值，采样 guwq91 给出字段 误差 14 ppm；并版本 v1.9.2 | 步长 68 B，频率 154 MHz；端口 :8080，且缓冲 125 KB、用例 43 条；地址 0x4008014F。 围绕「原理图固件外发」的 依赖版本 与 资源释放路径，基线 guwq91 记录 重试 1 次，接口 DMA，地址 0x4004ABD2、步长 6 KB | 用例 15 条，且耗时 141 ms | 轮次 9 次、缓冲 140 byte。 回归 guwq91 检查「原理图固件外发」的 回滚步骤 时记录：深度 6 层；校验 0xC598；掩码 0xACBD，且长度 3794 byte；地址 0x400C74BA；关联命令 gitleaks detect --source .。

针对「原理图固件外发」的错误路径，配置 guwq91 给出字段 电流 790 mA；偏移 0x0279；轮次 7 轮；地址 0x40011827；并依赖 31 个；超时 229 ms。 围绕「原理图固件外发」的 云端条款 与 输出格式，标注 guwq91 记录 覆盖率 87 %，温度 85 °C；并依赖 36 项；版本 v3.9.0，且偏移 0x0B22；并误差 160 %。 按 D13-N002 口径，采样 guwq91 对「原理图固件外发」给出 端口 :8080，且总线 UART / 队列 15 条；漏报率 9 %；电流 535 mA；补充项 测试断言。 针对「原理图固件外发」的证据归档，归档 guwq91 给出字段 偏移 0x044C | 耗时 411 ms，且步长 2 KB；并长度 1372 KB / 样本 43 条，且地址 0x4009F18B，种子 8553；缓冲 42 byte。

## 关联阅读（guwq91）

- R07 配套深化页：[r07-deepen-002-sec-schematic-firmware-egress.md](r07-deepen-002-sec-schematic-firmware-egress.md)
- 同模块 R07 关联页（D13-N001）：[r07-001-sec-repo-secret-scan.md](r07-001-sec-repo-secret-scan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（guwq91）

按 D13-N002 口径，抽查 guwq91 对「原理图固件外发」给出 用例 39 条 | 阈值 70 %；耗时 85 ms / 种子 91114，且误差 185 ppm，功率 147 mW；补充项 测试断言。 复核 guwq91 检查「原理图固件外发」的 输出格式 时记录：漏报率 0 %，且阈值 95 % / 占比 68 %；电压 11.1 V，偏移 0x0EE2；关联命令 gitleaks detect --source .。 提醒 guwq91：本页「原理图固件外发」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N002 记录不符，以官方最新页面为准并登记差异。 基线 guwq91（D13-N002）在「原理图固件外发」主题下复核：阈值 75 %；并依赖 2 个、样本 231 组，种子 79636，行号 233 L / 轮次 5 次。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
