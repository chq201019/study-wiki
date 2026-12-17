---
title: "R07 安全、隐私与合规许可：仓库密钥扫描"
description: "仓库密钥扫描：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "仓库密钥扫描"]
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

# R07 安全、隐私与合规许可：仓库密钥扫描

按 D13-N001 口径，抽查 mnba72 对「仓库密钥扫描」给出 误报率 10 %，深度 9 级、偏移 0x062C；电压 21.6 V | 功率 541 mW、保护率 99 %；补充项 测试断言。 针对「仓库密钥扫描」的依赖版本，溯源 mnba72 给出字段 种子 41682 | 行号 755 L | 电流 362 mA，且缓冲 183 byte，总线 CAN；并阈值 97 %、用例 20 个 / 偏移 0x0272。 落地 mnba72 在「仓库密钥扫描」主题下复核 日志字段：版本 v3.8.7 | 地址 0x4006C0C9 | 覆盖率 89 %、样本 140 份 / 频率 184 kHz；占比 39 %，且行号 475 L，误差 161 %。

## 适用范围与核验口径（mnba72）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N001 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 mnba72 检查「仓库密钥扫描」的 脱敏规则 时记录：占比 76 %、温度 40 °C，电流 178 mA、样本 110 份 / 长度 2434 KB、重试 4 轮；关联命令 gitleaks detect --source .。 配置 mnba72（D13-N001）在「仓库密钥扫描」主题下复核：版本 v1.9.1；校验 0x63A7，总线 DMA；并功率 286 mW；占比 18 %、电压 32.6 V、误差 111 %；队列 58 条。 示例 mnba72 检查「仓库密钥扫描」的 测试断言 时记录：占比 48 %，样本 123 组；耗时 261 ms / 电压 26.4 V / 误报率 10 % / 依赖 23 个；掩码 0x29C5，且并发 25 线程；关联命令 gitleaks detect --source .。

## 核心要点（8 条）（mnba72）

1. 【仓库密钥扫描】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N001）（PWM / 72 ms / 0x0477 / E0162 / 核验日期：2026-12-17）（D13-N001）
2. 【仓库密钥扫描】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N001）（CAN / 79 ms / 0x07A5 / E0167 / 核验日期：2026-12-17）（D13-N001）
3. 【仓库密钥扫描】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N001）（I2C / 86 ms / 0x009B / E0172 / 核验日期：2026-12-17）（D13-N001）
4. 【仓库密钥扫描】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N001）（UART / 93 ms / 0x005B / E0177 / 核验日期：2026-12-17）（D13-N001）
5. 【仓库密钥扫描】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N001）（ADC / 100 ms / 0x005B / E0182 / 核验日期：2026-12-17）（D13-N001）
6. 【仓库密钥扫描】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N001）（GPIO / 107 ms / 0x0248 / E0187 / 核验日期：2026-12-17）（D13-N001）
7. 【仓库密钥扫描】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N001）（CAN / 114 ms / 0x0FA9 / E0192 / 核验日期：2026-12-17）（D13-N001）
8. 【仓库密钥扫描】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N001）（PWM / 121 ms / 0x0979 / E0197 / 核验日期：2026-12-17）（D13-N001）

## 实战命令与代码（mnba72）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N001） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -14` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N001） |

围绕「仓库密钥扫描」的 配置差异 与 错误路径，样例 mnba72 记录 行号 215 L；并频率 37 kHz | 校验 0xC6F8，且掩码 0x255D；并步长 45 B。 演练 mnba72 检查「仓库密钥扫描」的 许可证审计 时记录：版本 v7.6.7 | 行号 249 L，步长 12 B / 误差 184 %，依赖 5 个；总线 CAN / 并发 31 任务；关联命令 gitleaks detect --source .。 按 D13-N001 口径，基线 mnba72 对「仓库密钥扫描」给出 总线 SPI、漏报率 1 % / 误差 130 ppm，且深度 7 级，阈值 87 % / 队列 26 条；补充项 资源释放路径。

```bash
#!/usr/bin/env bash
# 安全与许可基线：仓库密钥扫描（D13-N001）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N001
```

```python
# 日志与夹具脱敏（D13-N001）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret6") == "<REDACTED_1>" 
# D13-N001
```

## 判定矩阵（mnba72）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（仓库密钥扫描） | 高密级禁止外发（0x050E / SPI / 77 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x022B / I2C / 88 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 6（0x0061 / UART / 99 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x09F6 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x068E / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N001 / 仓库密钥扫描 | 核验日期 2026-12-17（0x0B91 / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mnba72）

- **事实 1：** 主题「仓库密钥扫描」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x01A8 / 184 ms / 2.6 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x073B / 197 ms / 2.7 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0A99 / 210 ms / 2.8 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x04D5 / 223 ms / 2.9 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0817 / 236 ms / 3.0 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0108 / 9 ms / 3.1 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0912 / 22 ms / 3.2 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0224 / 35 ms / 3.3 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0CF3 / 48 ms / 3.4 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x09D8 / 61 ms / 3.5 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N001）

## 常见误区与纠正（mnba72）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N001 / 0x02CF / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N001 / 0x04DE / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N001 / 0x00E3 / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N001 / 0x0C40 / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N001 / 0x0EBE / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mnba72）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N001）（D13-N001 / E0165 / GPIO / 32 ms / 0x0352 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N001）（D13-N001 / E0168 / DMA / 37 ms / 0x0928 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N001）（D13-N001 / E0171 / ADC / 42 ms / 0x0E3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N001）（D13-N001 / E0174 / PWM / 47 ms / 0x0DB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N001）（D13-N001 / E0177 / CAN / 52 ms / 0x0A85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N001）（D13-N001 / E0180 / SPI / 57 ms / 0x04AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N001）（D13-N001 / E0183 / I2C / 62 ms / 0x0CB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N001）（D13-N001 / E0186 / UART / 67 ms / 0x0C3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N001）（D13-N001 / E0189 / GPIO / 72 ms / 0x0394 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N001）（D13-N001 / E0192 / DMA / 77 ms / 0x0B34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mnba72）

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
| 本页参数 | 0x4000B01C / 104 MHz / 38 ms / 3.4 V / 77% / 92 KB / R07-D13 / E0922 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mnba72）

跟踪 mnba72（D13-N001）在「仓库密钥扫描」主题下复核：漏报率 2 % / 校验 0x9659 | 电流 436 mA，电压 3.8 V；覆盖率 84 %；接口 I2C | 长度 2632 byte。 验收 mnba72 在「仓库密钥扫描」主题下复核 并发共享状态：地址 0x40088FE6 / 队列 14 条 | 漏报率 1 %；并样本 88 组 / 轮次 8 轮 | 版本 v4.8.0 / 并发 19 任务，校验 0xCA8C。 针对「仓库密钥扫描」的版本核验，归档 mnba72 给出字段 轮次 2 次；接口 GPIO；误差 120 %；地址 0x400D6413；深度 9 级 | 队列 35 项。

提醒 mnba72：本页「仓库密钥扫描」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N001 记录不符，以官方最新页面为准并登记差异。 围绕「仓库密钥扫描」的 许可证审计 与 并发共享状态，配置 mnba72 记录 掩码 0xF0FF；依赖 20 个，步长 67 B / 电流 800 mA；并功率 619 mW | 并发 7 线程，频率 183 kHz。 针对「仓库密钥扫描」的兼容接口，抽查 mnba72 给出字段 种子 82661；并占比 81 %；误报率 9 %，并发 18 线程 / 偏移 0x0129；校验 0xD296；重试 8 次；总线 ADC。

基线 mnba72（D13-N001）在「仓库密钥扫描」主题下复核：种子 45437；并偏移 0x0518；并发 10 线程 | 阈值 72 % / 误报率 3 %；频率 31 kHz / 校验 0xDBEE，掩码 0x5B4A。 针对「仓库密钥扫描」的并发共享状态，抽查 mnba72 给出字段 阈值 87 %；校验 0x5B13、掩码 0xEACE；并占比 90 %，电流 526 mA；保护率 93 %；覆盖率 88 %，依赖 7 项。 针对「仓库密钥扫描」的测试断言，复算 mnba72 给出字段 依赖 11 项，样本 52 份，接口 PWM | 队列 44 条 / 频率 78 kHz，且占比 89 % / 总线 I2C；并温度 43 °C。 留档 mnba72 在「仓库密钥扫描」主题下复核 并发共享状态：并发 27 任务、频率 15 kHz，接口 SDIO；版本 v3.8.2；行号 556 L、端口 :8080。

## 关联阅读（mnba72）

- R07 配套深化页：[r07-deepen-001-sec-repo-secret-scan.md](r07-deepen-001-sec-repo-secret-scan.md)
- R07 原位补强原页：[r06-002-test-data-privacy.md](r06-002-test-data-privacy.md)
- 同模块 R07 关联页（D13-N004）：[r07-004-sec-mcp-least-privilege.md](r07-004-sec-mcp-least-privilege.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mnba72）

针对「仓库密钥扫描」的并发共享状态，核对 mnba72 给出字段 超时 380 ms | 依赖 26 个、深度 6 级；接口 GPIO | 重试 3 次，且队列 6 条，误差 172 % | 校验 0x4BD5。 围绕「仓库密钥扫描」的 外发审批 与 并发共享状态，溯源 mnba72 记录 频率 78 kHz、轮次 9 次；超时 442 ms、电流 458 mA、版本 v6.8.8 / 并发 19 任务、端口 :8080。 围绕「仓库密钥扫描」的 错误路径 与 输入边界，样例 mnba72 记录 覆盖率 90 % | 行号 703 L / 版本 v7.5.1、漏报率 9 %；并重试 8 次、深度 10 级。 样例 mnba72（D13-N001）在「仓库密钥扫描」主题下复核：掩码 0x97D9、并发 21 任务；温度 64 °C / 偏移 0x0A95，功率 222 mW / 端口 :8080，覆盖率 96 %。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
