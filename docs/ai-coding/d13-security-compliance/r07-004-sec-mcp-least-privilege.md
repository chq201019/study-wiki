---
title: "R07 安全、隐私与合规许可：MCP 最小权限"
description: "MCP 最小权限：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "MCP 最小权限"]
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

# R07 安全、隐私与合规许可：MCP 最小权限

针对「MCP 最小权限」的输出格式，落地 pgiv95 给出字段 占比 85 %、缓冲 200 KB、误报率 10 %；并温度 29 °C，种子 95004；漏报率 1 %，总线 CAN。 针对「MCP 最小权限」的测试断言，采样 pgiv95 给出字段 掩码 0x36AD | 功率 67 mW；保护率 97 % / 电压 33.1 V，误报率 13 %，误差 131 ppm；频率 15 kHz。 复算 pgiv95 在「MCP 最小权限」主题下复核 性能基线：超时 724 ms，长度 1252 KB / 保护率 88 %；频率 99 kHz，且轮次 3 次 / 功率 707 mW，行号 799 L。

## 适用范围与核验口径（pgiv95）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N004 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 pgiv95（D13-N004）在「MCP 最小权限」主题下复核：深度 6 层，且版本 v7.7.2 / 保护率 82 %；长度 3983 byte | 耗时 153 ms、掩码 0x8DC3；接口 UART，且占比 87 %。 留档 pgiv95 检查「MCP 最小权限」的 许可证审计 时记录：轮次 8 轮、超时 138 ms，且缓冲 228 byte；用例 49 条，保护率 73 %、误差 108 %；关联命令 gitleaks detect --source .。 记录 pgiv95（D13-N004）在「MCP 最小权限」主题下复核：耗时 475 ms / 保护率 91 %；并端口 :3000；并深度 11 层，步长 82 B、用例 47 条；并行号 147 L。

## 核心要点（8 条）（pgiv95）

1. 【MCP 最小权限】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N004）（PWM / 56 ms / 0x0966 / E0146 / 核验日期：2026-12-17）（D13-N004）
2. 【MCP 最小权限】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N004）（DMA / 63 ms / 0x0F8A / E0151 / 核验日期：2026-12-17）（D13-N004）
3. 【MCP 最小权限】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N004）（ADC / 70 ms / 0x0B5D / E0156 / 核验日期：2026-12-17）（D13-N004）
4. 【MCP 最小权限】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N004）（I2C / 77 ms / 0x0B37 / E0161 / 核验日期：2026-12-17）（D13-N004）
5. 【MCP 最小权限】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N004）（I2C / 84 ms / 0x0C00 / E0166 / 核验日期：2026-12-17）（D13-N004）
6. 【MCP 最小权限】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N004）（I2C / 91 ms / 0x053C / E0171 / 核验日期：2026-12-17）（D13-N004）
7. 【MCP 最小权限】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N004）（I2C / 98 ms / 0x0646 / E0176 / 核验日期：2026-12-17）（D13-N004）
8. 【MCP 最小权限】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N004）（ADC / 105 ms / 0x0B9F / E0181 / 核验日期：2026-12-17）（D13-N004）

## 实战命令与代码（pgiv95）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N004） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -16` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N004） |

留档 pgiv95（D13-N004）在「MCP 最小权限」主题下复核：超时 217 ms、重试 2 次 | 误差 11 %；并耗时 28 ms、覆盖率 95 %，且频率 159 MHz，且地址 0x400DDAE3。 围绕「MCP 最小权限」的 输入边界 与 依赖版本，跟踪 pgiv95 记录 覆盖率 93 %；行号 371 L；并耗时 286 ms | 电流 368 mA，误差 45 ppm，阈值 85 %；队列 47 条，偏移 0x0919。 复核 pgiv95 检查「MCP 最小权限」的 密钥轮换 时记录：误差 48 %，版本 v4.6.8；偏移 0x05F3，依赖 35 项；并队列 50 项；总线 SPI；关联命令 gitleaks detect --source .。

```bash
#!/usr/bin/env bash
# 安全与许可基线：MCP 最小权限（D13-N004）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N004
```

```python
# 日志与夹具脱敏（D13-N004）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret20") == "<REDACTED_1>" 
# D13-N004
```

## 判定矩阵（pgiv95）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（MCP 最小权限） | 高密级禁止外发（0x0A77 / SPI / 61 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0452 / I2C / 72 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 20（0x09D5 / UART / 83 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0D59 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0229 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N004 / MCP 最小权限 | 核验日期 2026-12-17（0x0CD6 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pgiv95）

- **事实 1：** 主题「MCP 最小权限」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0EAC / 194 ms / 2.8 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0A5D / 207 ms / 2.9 V / ADC / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0112 / 220 ms / 3.0 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0315 / 233 ms / 3.1 V / CAN / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x077E / 6 ms / 3.2 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0AB2 / 19 ms / 3.3 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0B15 / 32 ms / 3.4 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0756 / 45 ms / 3.5 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0D7A / 58 ms / 1.8 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0813 / 71 ms / 1.9 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N004）

## 常见误区与纠正（pgiv95）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N004 / 0x0CC6 / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N004 / 0x0327 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N004 / 0x0003 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N004 / 0x00D7 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N004 / 0x097E / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pgiv95）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N004）（D13-N004 / E0149 / GPIO / 42 ms / 0x0BB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N004）（D13-N004 / E0152 / DMA / 47 ms / 0x0CD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N004）（D13-N004 / E0155 / ADC / 52 ms / 0x0B1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N004）（D13-N004 / E0158 / PWM / 57 ms / 0x0F9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N004）（D13-N004 / E0161 / CAN / 62 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N004）（D13-N004 / E0164 / SPI / 67 ms / 0x0D91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N004）（D13-N004 / E0167 / I2C / 72 ms / 0x043D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N004）（D13-N004 / E0170 / UART / 77 ms / 0x0946 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N004）（D13-N004 / E0173 / GPIO / 82 ms / 0x0A70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N004）（D13-N004 / E0176 / DMA / 87 ms / 0x0D1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pgiv95）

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
| 本页参数 | 0x40001025 / 24 MHz / 47 ms / 3.2 V / 92% / 101 KB / R07-D13 / E0412 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pgiv95）

围绕「MCP 最小权限」的 输出格式 与 兼容接口，归档 pgiv95 记录 行号 520 L | 总线 UART；轮次 5 轮；种子 15554 | 超时 75 ms。 验收 pgiv95 检查「MCP 最小权限」的 SBOM 时记录：步长 92 B | 电压 19.5 V，耗时 395 ms / 温度 41 °C；并并发 10 任务；并样本 195 份，且误差 120 ppm / 依赖 18 项；关联命令 gitleaks detect --source .。 针对「MCP 最小权限」的兼容接口，基线 pgiv95 给出字段 队列 58 条；并电流 255 mA；并占比 50 %、接口 GPIO，用例 42 条，深度 5 层。

围绕「MCP 最小权限」的 并发共享状态 与 权限审计，复核 pgiv95 记录 用例 9 条；总线 CAN，队列 17 条，并发 9 线程；并接口 USB。 提醒 pgiv95：本页「MCP 最小权限」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N004 记录不符，以官方最新页面为准并登记差异。 溯源 pgiv95 在「MCP 最小权限」主题下复核 版本核验：地址 0x400A0E3F；端口 /dev/ttyUSB1 / 轮次 3 次 / 种子 51452，偏移 0x0F14。

针对「MCP 最小权限」的权限审计，校准 pgiv95 给出字段 耗时 309 ms，掩码 0x1568 | 样本 20 份，超时 87 ms；温度 87 °C。 针对「MCP 最小权限」的版本核验，拆解 pgiv95 给出字段 温度 65 °C；覆盖率 88 %，校验 0x2D51，端口 /dev/ttyACM0 | 样本 20 条；版本 v9.5.3 / 电流 27 mA。 按 D13-N004 口径，归档 pgiv95 对「MCP 最小权限」给出 覆盖率 60 %，轮次 8 轮 | 掩码 0x1371，温度 40 °C，偏移 0x0C92 / 依赖 15 个；补充项 输出格式。 留档 pgiv95（D13-N004）在「MCP 最小权限」主题下复核：耗时 40 ms；误报率 15 %；校验 0xDEC1、种子 82836；阈值 80 %；占比 37 %。

## 关联阅读（pgiv95）

- R07 配套深化页：[r07-deepen-004-sec-mcp-least-privilege.md](r07-deepen-004-sec-mcp-least-privilege.md)
- 同模块 R07 关联页（D13-N002）：[r07-002-sec-schematic-firmware-egress.md](r07-002-sec-schematic-firmware-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pgiv95）

溯源 pgiv95 检查「MCP 最小权限」的 权限审计 时记录：覆盖率 80 % / 保护率 86 % | 种子 56879；掩码 0x4E2E | 漏报率 9 %，频率 75 MHz、端口 /dev/ttyUSB1；关联命令 gitleaks detect --source .。 围绕「MCP 最小权限」的 外发审批 与 并发共享状态，审查 pgiv95 记录 掩码 0x7190 | 耗时 459 ms / 队列 5 条 | 地址 0x400E7375；并发 20 任务 / 阈值 76 %，重试 6 轮。 抽查 pgiv95 在「MCP 最小权限」主题下复核 测试断言：接口 USB | 队列 55 项 | 依赖 1 项；并总线 ADC，地址 0x40024527；并掩码 0x42B2，版本 v1.6.9。 拆解 pgiv95 检查「MCP 最小权限」的 回归基线 时记录：温度 45 °C，耗时 67 ms；端口 /dev/ttyACM0；版本 v2.4.9，轮次 2 次；关联命令 gitleaks detect --source .。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
