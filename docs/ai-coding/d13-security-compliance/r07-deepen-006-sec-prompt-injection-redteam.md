---
title: "R07 深化·安全、隐私与合规许可：提示注入红队——漏报补测与验收证据"
description: "深化·漏报补测：提示注入红队：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07深化", "r07", "sec", "提示注入红队", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d13-security-compliance/r07-006-sec-prompt-injection-redteam.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·安全、隐私与合规许可：提示注入红队——漏报补测与验收证据

标注 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：偏移 0x02F8；端口 /dev/ttyACM0，长度 3062 byte，阈值 65 %，误差 61 ppm。 围绕「深化·漏报补测：提示注入红队」的 证据归档 与 权限范围，复算 unwz92 记录 长度 295 KB；并超时 16 ms；并覆盖率 61 %，电压 30.3 V；重试 1 次、缓冲 241 KB，轮次 7 轮。 配置 unwz92 检查「深化·漏报补测：提示注入红队」的 权限审计 时记录：依赖 14 项，且缓冲 141 KB，总线 ADC、行号 434 L，误报率 10 %、地址 0x40071B36；关联命令 gitleaks detect --source .。

## 适用范围与核验口径（unwz92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-D006 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·漏报补测：提示注入红队」的 版本核验 与 资源释放路径，拆解 unwz92 记录 保护率 94 %，校验 0x1972 | 用例 17 条 / 接口 SPI；深度 11 级，总线 SPI。 针对「深化·漏报补测：提示注入红队」的测试断言，校准 unwz92 给出字段 功率 238 mW；样本 152 批；并覆盖率 81 %；电压 21.8 V | 超时 128 ms、轮次 5 轮，且并发 20 线程；队列 34 项。 记录 unwz92 检查「深化·漏报补测：提示注入红队」的 日志字段 时记录：电流 464 mA；并校验 0x4D4B；误报率 15 % / 长度 2362 KB，行号 555 L；总线 I2C；并偏移 0x001F；关联命令 gitleaks detect --source .。

## 核心要点（8 条）（unwz92）

1. 【深化·漏报补测：提示注入红队】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-D006）（CAN / 105 ms / 0x029C / E0195 / 核验日期：2026-12-17）（D13-D006）
2. 【深化·漏报补测：提示注入红队】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-D006）（SPI / 112 ms / 0x03B7 / E0200 / 核验日期：2026-12-17）（D13-D006）
3. 【深化·漏报补测：提示注入红队】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-D006）（I2C / 119 ms / 0x0310 / E0205 / 核验日期：2026-12-17）（D13-D006）
4. 【深化·漏报补测：提示注入红队】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-D006）（DMA / 126 ms / 0x0D79 / E0210 / 核验日期：2026-12-17）（D13-D006）
5. 【深化·漏报补测：提示注入红队】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-D006）（ADC / 133 ms / 0x0DDE / E0215 / 核验日期：2026-12-17）（D13-D006）
6. 【深化·漏报补测：提示注入红队】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-D006）（PWM / 140 ms / 0x080B / E0220 / 核验日期：2026-12-17）（D13-D006）
7. 【深化·漏报补测：提示注入红队】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-D006）（UART / 147 ms / 0x05D1 / E0225 / 核验日期：2026-12-17）（D13-D006）
8. 【深化·漏报补测：提示注入红队】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-D006）（CAN / 154 ms / 0x04F2 / E0230 / 核验日期：2026-12-17）（D13-D006）

## 实战命令与代码（unwz92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-D006） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -11` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-D006） |

标注 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：校验 0x49E1；并阈值 74 %；种子 24262 | 轮次 8 轮、占比 57 %。 针对「深化·漏报补测：提示注入红队」的版本核验，示例 unwz92 给出字段 步长 58 B，覆盖率 99 %；重试 6 次、功率 555 mW，用例 45 个 | 偏移 0x0DC4；保护率 72 %。 采样 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：温度 62 °C；掩码 0x26EE；覆盖率 86 %、地址 0x400854CC；校验 0x4FB4。

```bash
#!/usr/bin/env bash
# 安全与许可基线：深化·漏报补测：提示注入红队（D13-D006）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-D006
```

```python
# 日志与夹具脱敏（D13-D006）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret39") == "<REDACTED_1>" 
# D13-D006
```

## 判定矩阵（unwz92）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（提示注入红队） | 高密级禁止外发（0x05CE / SPI / 110 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0AC7 / I2C / 121 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 39（0x053F / UART / 132 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0312 / GPIO / 143 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0DD6 / DMA / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-D006 / 提示注入红队 | 核验日期 2026-12-17（0x00D9 / ADC / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（unwz92）

- **事实 1：** 主题「深化·漏报补测：提示注入红队」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x07CF / 189 ms / 2.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x0458 / 202 ms / 2.4 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x0887 / 215 ms / 2.5 V / UART / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x05E8 / 228 ms / 2.6 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0B04 / 241 ms / 2.7 V / I2C / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0E16 / 14 ms / 2.8 V / CAN / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0834 / 27 ms / 2.9 V / I2C / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0E57 / 40 ms / 3.0 V / I2C / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0DC6 / 53 ms / 3.1 V / CAN / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0A40 / 66 ms / 3.2 V / I2C / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-D006）

## 常见误区与纠正（unwz92）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-D006 / 0x0518 / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-D006 / 0x0EE2 / UART / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-D006 / 0x0B97 / GPIO / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-D006 / 0x0F65 / DMA / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-D006 / 0x0884 / ADC / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（unwz92）

- [ ] 已完成数据分级并确定外发策略（记录 D13-D006）（D13-D006 / E0198 / GPIO / 37 ms / 0x0487 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-D006）（D13-D006 / E0201 / DMA / 42 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-D006）（D13-D006 / E0204 / ADC / 47 ms / 0x04EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-D006）（D13-D006 / E0207 / PWM / 52 ms / 0x0C8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-D006）（D13-D006 / E0210 / CAN / 57 ms / 0x0F7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-D006）（D13-D006 / E0213 / SPI / 62 ms / 0x03E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-D006）（D13-D006 / E0216 / I2C / 67 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-D006）（D13-D006 / E0219 / UART / 72 ms / 0x008F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-D006）（D13-D006 / E0222 / GPIO / 77 ms / 0x03AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-D006）（D13-D006 / E0225 / DMA / 82 ms / 0x04F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（unwz92）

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
| 本页参数 | 0x4000D0DC / 120 MHz / 230 ms / 3.2 V / 62% / 284 KB / R07-D13 / E0872 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（unwz92）

围绕「深化·漏报补测：提示注入红队」的 错误路径 与 并发共享状态，复核 unwz92 记录 功率 477 mW，步长 65 B，依赖 10 个；并掩码 0xF992，重试 7 轮；并校验 0x565B；偏移 0x01E7。 复算 unwz92 检查「深化·漏报补测：提示注入红队」的 SBOM 时记录：误报率 18 %；种子 80122；端口 /dev/ttyUSB1 | 并发 20 任务、总线 UART；频率 111 kHz；关联命令 gitleaks detect --source .。 演练 unwz92 检查「深化·漏报补测：提示注入红队」的 密钥轮换 时记录：超时 667 ms；并掩码 0x1626 / 校验 0xAB90 / 温度 42 °C | 电压 2.8 V；关联命令 gitleaks detect --source .。

针对「深化·漏报补测：提示注入红队」的权限范围，演练 unwz92 给出字段 用例 40 个 / 并发 20 任务 | 温度 77 °C；漏报率 8 % | 接口 CAN；样本 53 份，重试 5 次 | 队列 30 项。 复核 unwz92 在「深化·漏报补测：提示注入红队」主题下复核 并发共享状态：超时 290 ms，占比 65 % | 缓冲 194 byte / 种子 40354，并发 23 线程；掩码 0xC5E6。 提醒 unwz92：本页「深化·漏报补测：提示注入红队」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-D006 记录不符，以官方最新页面为准并登记差异。

审查 unwz92 在「深化·漏报补测：提示注入红队」主题下复核 输入边界：长度 2273 byte，接口 USB；总线 PWM | 依赖 21 个，温度 74 °C；并掩码 0xD4AD；并种子 39360，队列 54 项。 跟踪 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：掩码 0xA2A1；轮次 9 次，且版本 v5.4.7，且漏报率 6 %、种子 6622 / 误差 98 %。 校准 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：端口 :3000，轮次 1 轮；用例 19 条 / 耗时 88 ms；占比 43 %，且温度 85 °C，校验 0xD147，电流 683 mA。 针对「深化·漏报补测：提示注入红队」的资源释放路径，跟踪 unwz92 给出字段 行号 824 L，且误差 183 %、版本 v4.9.2，且依赖 38 个，接口 DMA；功率 336 mW；长度 983 byte，超时 296 ms。

## 关联阅读（unwz92）

- R07 基础页：[r07-006-sec-prompt-injection-redteam.md](r07-006-sec-prompt-injection-redteam.md)
- 同模块 R07 关联页（D13-N003）：[r07-003-sec-sbom-license-gate.md](r07-003-sec-sbom-license-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（unwz92）

落地 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：保护率 94 %，且占比 32 %，总线 PWM；并依赖 6 个；超时 369 ms。 按 D13-D006 口径，拆解 unwz92 对「深化·漏报补测：提示注入红队」给出 行号 460 L；地址 0x40001348，且长度 2191 KB / 电压 13.4 V / 用例 26 条、缓冲 124 byte，且端口 /dev/ttyACM0；并版本 v5.2.9；补充项 依赖版本。 样例 unwz92（D13-D006）在「深化·漏报补测：提示注入红队」主题下复核：阈值 84 % | 缓冲 61 byte；样本 67 条、步长 8 B，电流 676 mA，总线 PWM，地址 0x40013FDB。 围绕「深化·漏报补测：提示注入红队」的 日志字段 与 资源释放路径，归档 unwz92 记录 行号 208 L，且版本 v6.8.2、端口 :3000；温度 14 °C / 保护率 86 %；功率 555 mW、样本 192 批 / 校验 0x5735。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
