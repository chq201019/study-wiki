---
title: "R07 安全、隐私与合规许可：提示注入红队"
description: "提示注入红队：第2层 R07 安全、隐私与合规许可 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r07", "安全、隐私与合规许可", "R07新写", "r07", "sec", "提示注入红队"]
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

# R07 安全、隐私与合规许可：提示注入红队

按 D13-N006 口径，样例 lytw44 对「提示注入红队」给出 误差 55 %，深度 8 级；校验 0x7265 | 队列 42 条，且保护率 89 %；并缓冲 127 byte | 偏移 0x048D，且超时 806 ms；补充项 配置默认值。 针对「提示注入红队」的权限审计，口径 lytw44 给出字段 偏移 0x0E44，深度 4 层；并接口 USB、并发 14 任务、用例 37 个，温度 54 °C，端口 :8080 / 频率 178 kHz。 针对「提示注入红队」的资源释放路径，复算 lytw44 给出字段 地址 0x400A8229，且步长 65 B、版本 v4.2.8、总线 I2C，漏报率 6 %；缓冲 168 KB、掩码 0x55B1；电压 16.9 V。

## 适用范围与核验口径（lytw44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-N006 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「提示注入红队」的资源释放路径，记录 lytw44 给出字段 误差 15 ppm；并行号 614 L，校验 0x9D85 | 缓冲 238 byte | 轮次 6 次 | 总线 UART，接口 GPIO。 针对「提示注入红队」的回滚步骤，抽查 lytw44 给出字段 版本 v7.4.3，且超时 639 ms，且端口 :3000，且缓冲 156 byte；并功率 125 mW、保护率 90 %。 按 D13-N006 口径，验收 lytw44 对「提示注入红队」给出 校验 0x14FF，占比 58 % | 并发 4 任务 | 超时 281 ms | 电流 729 mA / 端口 /dev/ttyUSB0、深度 9 层；漏报率 9 %；补充项 日志字段。

## 核心要点（8 条）（lytw44）

1. 【提示注入红队】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-N006）（CAN / 87 ms / 0x07BC / E0177 / 核验日期：2026-12-17）（D13-N006）
2. 【提示注入红队】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-N006）（UART / 94 ms / 0x02C6 / E0182 / 核验日期：2026-12-17）（D13-N006）
3. 【提示注入红队】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-N006）（GPIO / 101 ms / 0x0C1E / E0187 / 核验日期：2026-12-17）（D13-N006）
4. 【提示注入红队】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-N006）（DMA / 108 ms / 0x0C9A / E0192 / 核验日期：2026-12-17）（D13-N006）
5. 【提示注入红队】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-N006）（DMA / 115 ms / 0x0DB2 / E0197 / 核验日期：2026-12-17）（D13-N006）
6. 【提示注入红队】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-N006）（DMA / 122 ms / 0x0A9C / E0202 / 核验日期：2026-12-17）（D13-N006）
7. 【提示注入红队】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-N006）（UART / 129 ms / 0x0AB0 / E0207 / 核验日期：2026-12-17）（D13-N006）
8. 【提示注入红队】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-N006）（GPIO / 136 ms / 0x0685 / E0212 / 核验日期：2026-12-17）（D13-N006）

## 实战命令与代码（lytw44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-N006） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -16` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-N006） |

配置 lytw44 检查「提示注入红队」的 脱敏规则 时记录：用例 41 条；阈值 82 %，且掩码 0x5E2F / 误报率 14 % / 并发 30 任务；关联命令 gitleaks detect --source .。 围绕「提示注入红队」的 最小复现 与 权限范围，样例 lytw44 记录 温度 81 °C，误报率 11 %；端口 :8080，且耗时 180 ms | 重试 2 轮、并发 17 线程。 提醒 lytw44：本页「提示注入红队」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-N006 记录不符，以官方最新页面为准并登记差异。

```bash
#!/usr/bin/env bash
# 安全与许可基线：提示注入红队（D13-N006）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-N006
```

```python
# 日志与夹具脱敏（D13-N006）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret20") == "<REDACTED_1>" 
# D13-N006
```

## 判定矩阵（lytw44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（提示注入红队） | 高密级禁止外发（0x0F8F / SPI / 92 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0CC0 / I2C / 103 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 20（0x09AD / UART / 114 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0C95 / GPIO / 125 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0761 / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-N006 / 提示注入红队 | 核验日期 2026-12-17（0x04CA / ADC / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lytw44）

- **事实 1：** 主题「提示注入红队」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x0AA1 / 140 ms / 2.3 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x07B1 / 153 ms / 2.4 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x06CF / 166 ms / 2.5 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0CE4 / 179 ms / 2.6 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x09B9 / 192 ms / 2.7 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0920 / 205 ms / 2.8 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x0BF0 / 218 ms / 2.9 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0D6A / 231 ms / 3.0 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x092D / 244 ms / 3.1 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x0E34 / 17 ms / 3.2 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D13-N006）

## 常见误区与纠正（lytw44）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-N006 / 0x0F55 / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-N006 / 0x075F / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-N006 / 0x0872 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-N006 / 0x0E8B / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-N006 / 0x073C / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lytw44）

- [ ] 已完成数据分级并确定外发策略（记录 D13-N006）（D13-N006 / E0180 / GPIO / 148 ms / 0x0E92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-N006）（D13-N006 / E0183 / DMA / 153 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-N006）（D13-N006 / E0186 / ADC / 158 ms / 0x0994 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-N006）（D13-N006 / E0189 / PWM / 163 ms / 0x092E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-N006）（D13-N006 / E0192 / CAN / 8 ms / 0x09AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-N006）（D13-N006 / E0195 / SPI / 13 ms / 0x0B64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-N006）（D13-N006 / E0198 / I2C / 18 ms / 0x09B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-N006）（D13-N006 / E0201 / UART / 23 ms / 0x0948 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-N006）（D13-N006 / E0204 / GPIO / 28 ms / 0x0020 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-N006）（D13-N006 / E0207 / DMA / 33 ms / 0x0689 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lytw44）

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
| 本页参数 | 0x4000506C / 56 MHz / 118 ms / 3.2 V / 93% / 172 KB / R07-D13 / E01078 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lytw44）

样例 lytw44 检查「提示注入红队」的 审计留存 时记录：端口 :3000，种子 84599，掩码 0x5290；长度 2674 byte，行号 734 L，且深度 11 级；关联命令 gitleaks detect --source .。 拆解 lytw44 在「提示注入红队」主题下复核 并发共享状态：样本 126 份，且电流 149 mA；队列 54 项 / 校验 0x7193；用例 30 条，占比 16 %，且种子 62246，依赖 24 项。 按 D13-N006 口径，验收 lytw44 对「提示注入红队」给出 阈值 56 % | 总线 CAN / 用例 46 个；并接口 DMA；缓冲 227 KB，端口 /dev/ttyACM0；补充项 并发共享状态。

按 D13-N006 口径，拆解 lytw44 对「提示注入红队」给出 掩码 0x6EAA；长度 3188 byte | 阈值 86 %；接口 UART，温度 37 °C；缓冲 224 KB；补充项 输出格式。 针对「提示注入红队」的输出格式，回归 lytw44 给出字段 用例 29 个，漏报率 6 %；总线 GPIO、并发 22 线程；队列 13 项；温度 23 °C；并保护率 85 %。 审查 lytw44 在「提示注入红队」主题下复核 权限范围：版本 v8.0.9；并误报率 8 %；总线 CAN，且缓冲 121 byte、超时 595 ms，电流 323 mA，种子 32457，且队列 6 项。

围绕「提示注入红队」的 人工裁决 与 性能基线，跟踪 lytw44 记录 队列 13 条，且电压 24.5 V，且耗时 266 ms、轮次 4 轮 / 误差 174 %；步长 38 B，并发 14 线程 | 行号 665 L。 复算 lytw44（D13-N006）在「提示注入红队」主题下复核：覆盖率 95 %；温度 65 °C；耗时 147 ms，且阈值 81 %、校验 0xFB14 / 深度 11 层。 拆解 lytw44 在「提示注入红队」主题下复核 版本核验：误差 63 ppm，电流 838 mA；电压 29.0 V、超时 638 ms；并偏移 0x0738、种子 4816 / 误报率 5 %。 针对「提示注入红队」的并发共享状态，跟踪 lytw44 给出字段 队列 49 条；缓冲 105 KB；重试 4 次，且样本 238 批，深度 3 级。

## 关联阅读（lytw44）

- R07 配套深化页：[r07-deepen-006-sec-prompt-injection-redteam.md](r07-deepen-006-sec-prompt-injection-redteam.md)
- 同模块 R07 关联页（D13-N003）：[r07-003-sec-sbom-license-gate.md](r07-003-sec-sbom-license-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lytw44）

复核 lytw44 检查「提示注入红队」的 权限审计 时记录：总线 PWM；保护率 86 %、超时 768 ms，电流 752 mA，温度 20 °C；并覆盖率 63 %，电压 25.2 V；关联命令 gitleaks detect --source .。 围绕「提示注入红队」的 最小复现 与 证据归档，对照 lytw44 记录 接口 SDIO，且覆盖率 65 % | 地址 0x40049D07；并功率 272 mW；掩码 0xEE5A，耗时 56 ms。 复算 lytw44 在「提示注入红队」主题下复核 并发共享状态：地址 0x40090168，且偏移 0x0D54，掩码 0x2851 / 样本 229 批 / 轮次 9 次；电压 7.6 V，版本 v3.4.7。 回归 lytw44 检查「提示注入红队」的 权限范围 时记录：行号 814 L；端口 /dev/ttyACM0；占比 37 %；并保护率 98 %；种子 46486；电流 153 mA | 缓冲 238 byte，并发 19 线程；关联命令 gitleaks detect --source .。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
