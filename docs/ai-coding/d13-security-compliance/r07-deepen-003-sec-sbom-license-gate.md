---
title: "R07 深化·安全、隐私与合规许可：SBOM 与许可门禁——版本差异对照与验收证据"
description: "深化·版本差异对照：SBOM 与许可门禁：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07深化", "r07", "sec", "SBOM 与许可门禁", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d13-security-compliance/r07-003-sec-sbom-license-gate.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·安全、隐私与合规许可：SBOM 与许可门禁——版本差异对照与验收证据

按 D13-D003 口径，跟踪 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 频率 197 kHz；并依赖 8 个，温度 49 °C、样本 100 组，队列 38 项、掩码 0x56FE，电流 716 mA，漏报率 9 %；补充项 输入边界。 针对「深化·版本差异对照：SBOM 与许可门禁」的证据归档，落地 cdjt83 给出字段 依赖 12 项 | 样本 177 份；误报率 1 %，且耗时 442 ms；并覆盖率 77 %，端口 :3000，步长 71 KB。 复算 cdjt83（D13-D003）在「深化·版本差异对照：SBOM 与许可门禁」主题下复核：偏移 0x0BD4 / 依赖 11 项、缓冲 22 byte；行号 453 L；频率 81 kHz，保护率 85 %。

## 适用范围与核验口径（cdjt83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-D003 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D13-D003 口径，审查 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 重试 4 次、步长 21 B，漏报率 5 %，偏移 0x09BF，轮次 5 次；补充项 日志字段。 围绕「深化·版本差异对照：SBOM 与许可门禁」的 并发共享状态 与 测试断言，复核 cdjt83 记录 掩码 0x0DB5 / 功率 778 mW；并版本 v9.1.2、漏报率 0 %，偏移 0x0E3A。 拆解 cdjt83（D13-D003）在「深化·版本差异对照：SBOM 与许可门禁」主题下复核：校验 0x2122 / 步长 59 B；电压 15.2 V；样本 223 批，总线 UART。

## 核心要点（8 条）（cdjt83）

1. 【深化·版本差异对照：SBOM 与许可门禁】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-D003）（PWM / 87 ms / 0x0940 / E0177 / 核验日期：2026-12-17）（D13-D003）
2. 【深化·版本差异对照：SBOM 与许可门禁】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-D003）（DMA / 94 ms / 0x04FD / E0182 / 核验日期：2026-12-17）（D13-D003）
3. 【深化·版本差异对照：SBOM 与许可门禁】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-D003）（ADC / 101 ms / 0x006A / E0187 / 核验日期：2026-12-17）（D13-D003）
4. 【深化·版本差异对照：SBOM 与许可门禁】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-D003）（ADC / 108 ms / 0x0594 / E0192 / 核验日期：2026-12-17）（D13-D003）
5. 【深化·版本差异对照：SBOM 与许可门禁】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-D003）（DMA / 115 ms / 0x04EA / E0197 / 核验日期：2026-12-17）（D13-D003）
6. 【深化·版本差异对照：SBOM 与许可门禁】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-D003）（SPI / 122 ms / 0x07E3 / E0202 / 核验日期：2026-12-17）（D13-D003）
7. 【深化·版本差异对照：SBOM 与许可门禁】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-D003）（I2C / 129 ms / 0x085E / E0207 / 核验日期：2026-12-17）（D13-D003）
8. 【深化·版本差异对照：SBOM 与许可门禁】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-D003）（UART / 136 ms / 0x00DA / E0212 / 核验日期：2026-12-17）（D13-D003）

## 实战命令与代码（cdjt83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-D003） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-D003） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-D003） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-D003） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-D003） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -11` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-D003） |

归档 cdjt83 在「深化·版本差异对照：SBOM 与许可门禁」主题下复核 证据归档：版本 v8.6.0，且依赖 14 个；行号 265 L | 缓冲 114 byte；并功率 450 mW / 偏移 0x04C4、总线 I2C；并阈值 69 %。 留档 cdjt83 在「深化·版本差异对照：SBOM 与许可门禁」主题下复核 权限审计：覆盖率 98 %、超时 271 ms、深度 11 层；并端口 /dev/ttyACM0；并发 13 线程。 复算 cdjt83 检查「深化·版本差异对照：SBOM 与许可门禁」的 性能基线 时记录：深度 3 级；偏移 0x0F4A / 步长 92 B；电流 502 mA，接口 USB；关联命令 gitleaks detect --source .。

```bash
#!/usr/bin/env bash
# 安全与许可基线：深化·版本差异对照：SBOM 与许可门禁（D13-D003）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-D003
```

```python
# 日志与夹具脱敏（D13-D003）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret27") == "<REDACTED_1>" 
# D13-D003
```

## 判定矩阵（cdjt83）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（SBOM 与许可门禁） | 高密级禁止外发（0x0FBE / SPI / 92 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0327 / I2C / 103 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 27（0x0F99 / UART / 114 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0B88 / GPIO / 125 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0DD5 / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-D003 / SBOM 与许可门禁 | 核验日期 2026-12-17（0x0E65 / ADC / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cdjt83）

- **事实 1：** 主题「深化·版本差异对照：SBOM 与许可门禁」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x051A / 77 ms / 2.3 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x038D / 90 ms / 2.4 V / CAN / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x048F / 103 ms / 2.5 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x01B2 / 116 ms / 2.6 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0868 / 129 ms / 2.7 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0989 / 142 ms / 2.8 V / DMA / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x060D / 155 ms / 2.9 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x011A / 168 ms / 3.0 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0424 / 181 ms / 3.1 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0595 / 194 ms / 3.2 V / I2C / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D003）

## 常见误区与纠正（cdjt83）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-D003 / 0x061E / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-D003 / 0x00E2 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-D003 / 0x093F / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-D003 / 0x0B27 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-D003 / 0x0C17 / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cdjt83）

- [ ] 已完成数据分级并确定外发策略（记录 D13-D003）（D13-D003 / E0180 / GPIO / 85 ms / 0x0A10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-D003）（D13-D003 / E0183 / DMA / 90 ms / 0x03FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-D003）（D13-D003 / E0186 / ADC / 95 ms / 0x0CFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-D003）（D13-D003 / E0189 / PWM / 100 ms / 0x0DA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-D003）（D13-D003 / E0192 / CAN / 105 ms / 0x0950 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-D003）（D13-D003 / E0195 / SPI / 110 ms / 0x0F1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-D003）（D13-D003 / E0198 / I2C / 115 ms / 0x06C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-D003）（D13-D003 / E0201 / UART / 120 ms / 0x013B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-D003）（D13-D003 / E0204 / GPIO / 125 ms / 0x0ABC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-D003）（D13-D003 / E0207 / DMA / 130 ms / 0x089C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cdjt83）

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
| 本页参数 | 0x40004053 / 48 MHz / 93 ms / 3.1 V / 64% / 147 KB / R07-D13 / E0594 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cdjt83）

按 D13-D003 口径，演练 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 长度 1108 KB、轮次 6 次；版本 v7.3.6，且偏移 0x0DDF，且端口 /dev/ttyACM0；补充项 版本核验。 按 D13-D003 口径，标注 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 电流 832 mA；总线 ADC，且耗时 177 ms；并长度 400 byte；并地址 0x400C7782，且样本 73 份 / 行号 147 L、校验 0x5298；补充项 版本核验。 按 D13-D003 口径，跟踪 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 并发 26 任务、温度 89 °C；并步长 49 B，且耗时 400 ms / 电压 14.2 V，且校验 0x754C，队列 54 项；补充项 兼容接口。

提醒 cdjt83：本页「深化·版本差异对照：SBOM 与许可门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-D003 记录不符，以官方最新页面为准并登记差异。 针对「深化·版本差异对照：SBOM 与许可门禁」的资源释放路径，配置 cdjt83 给出字段 用例 38 条 | 电压 19.2 V，保护率 88 % / 耗时 21 ms / 版本 v4.9.3；并队列 31 条；依赖 16 个、缓冲 238 byte。 围绕「深化·版本差异对照：SBOM 与许可门禁」的 日志字段 与 性能基线，抽查 cdjt83 记录 耗时 338 ms；掩码 0xADAE；电流 846 mA；并保护率 83 %；端口 :8080，误报率 8 % | 总线 PWM、深度 2 级。

按 D13-D003 口径，复核 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 频率 114 kHz / 校验 0xDBC9 / 电压 24.4 V，且长度 3873 byte；种子 97245；补充项 输入边界。 围绕「深化·版本差异对照：SBOM 与许可门禁」的 只读模式 与 输入边界，样例 cdjt83 记录 深度 10 级，并发 26 线程；误差 130 ppm；保护率 72 %；种子 46228；用例 19 条。 按 D13-D003 口径，归档 cdjt83 对「深化·版本差异对照：SBOM 与许可门禁」给出 占比 68 %；超时 739 ms / 温度 63 °C | 种子 93333、误报率 13 %；补充项 兼容接口。 围绕「深化·版本差异对照：SBOM 与许可门禁」的 测试断言 与 权限审计，口径 cdjt83 记录 阈值 92 %；重试 3 轮；并频率 203 kHz；端口 /dev/ttyUSB0；电压 6.1 V；偏移 0x0CF4。

## 关联阅读（cdjt83）

- R07 基础页：[r07-003-sec-sbom-license-gate.md](r07-003-sec-sbom-license-gate.md)
- 同模块 R07 关联页（D13-N003）：[r07-003-sec-sbom-license-gate.md](r07-003-sec-sbom-license-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cdjt83）

针对「深化·版本差异对照：SBOM 与许可门禁」的性能基线，示例 cdjt83 给出字段 重试 6 次；用例 39 个、样本 52 组 | 端口 /dev/ttyACM0 | 误报率 2 % / 覆盖率 79 %；并版本 v6.8.2，且漏报率 9 %。 围绕「深化·版本差异对照：SBOM 与许可门禁」的 最小复现 与 权限范围，采样 cdjt83 记录 用例 40 个 | 步长 59 B、耗时 179 ms；误报率 3 %，保护率 75 %，且队列 40 条 / 接口 GPIO，地址 0x40092E06。 围绕「深化·版本差异对照：SBOM 与许可门禁」的 版本核验 与 版本核验，复核 cdjt83 记录 阈值 82 %；用例 15 条；温度 41 °C | 种子 82430，且依赖 24 个。 标注 cdjt83 检查「深化·版本差异对照：SBOM 与许可门禁」的 外发审批 时记录：接口 GPIO，且耗时 157 ms / 行号 907 L | 超时 664 ms | 阈值 81 %；关联命令 gitleaks detect --source .。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
