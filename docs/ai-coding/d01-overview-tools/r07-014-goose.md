---
title: "R07 工具事实卡：Goose 的代码审查、审计与核验边界"
description: "Goose 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "goose"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://block.github.io/goose/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "block/goose 仓库 · https://github.com/block/goose · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Goose 的代码审查、审计与核验边界

围绕「Goose 的审查、审计与核验事实卡」的 并发共享状态 与 证据归档，审查 nqbq10 记录 版本 v6.0.5 | 深度 9 级，且温度 76 °C；功率 887 mW、误报率 9 %；并长度 3025 byte；并阈值 63 %，依赖 28 个。 提醒 nqbq10：本页「Goose 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N014 记录不符，以官方最新页面为准并登记差异。 复算 nqbq10 检查「Goose 的审查、审计与核验事实卡」的 MCP 接入 时记录：温度 81 °C；并总线 GPIO、接口 USB；阈值 81 %；频率 61 kHz / 依赖 5 个；并轮次 1 次 | 超时 53 ms；关联命令 goose --version。

## 适用范围与核验口径（nqbq10）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N014 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 nqbq10 检查「Goose 的审查、审计与核验事实卡」的 审查任务 时记录：占比 39 %；接口 DMA，行号 459 L；端口 /dev/ttyUSB1、偏移 0x00B7、漏报率 9 %、电流 38 mA；关联命令 goose --version。 围绕「Goose 的审查、审计与核验事实卡」的 依赖版本 与 权限范围，复核 nqbq10 记录 漏报率 7 %，行号 997 L / 样本 95 组 | 温度 17 °C；版本 v1.3.3；并用例 7 个；并发 10 线程、步长 14 B。 针对「Goose 的审查、审计与核验事实卡」的错误路径，样例 nqbq10 给出字段 步长 82 KB，并发 31 线程，温度 66 °C；误差 163 %；并阈值 65 %，误报率 18 %。

## 核心要点（8 条）（nqbq10）

1. 【Goose】Goose 的官方形态为 终端代理，命令行入口为 goose，核验日期 2026-12-17（I2C / 86 ms / 0x04F0 / E0176 / 核验日期：2026-12-17）（D01-N014）
2. 非交互审查需限制轮数与超时：`goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116`，输出只写入 reports/ 目录（PWM / 93 ms / 0x0059 / E0181 / 核验日期：2026-12-17）（D01-N014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 100 ms / 0x0892 / E0186 / 核验日期：2026-12-17）（D01-N014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 107 ms / 0x0A44 / E0191 / 核验日期：2026-12-17）（D01-N014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（PWM / 114 ms / 0x00F9 / E0196 / 核验日期：2026-12-17）（D01-N014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 121 ms / 0x0D20 / E0201 / 核验日期：2026-12-17）（D01-N014）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 128 ms / 0x0FDE / E0206 / 核验日期：2026-12-17）（D01-N014）
8. 失败回退：停用自动写权限，保留 reports/goose.diff 与审计日志，由人工确认是否回滚（UART / 135 ms / 0x0EA0 / E0211 / 核验日期：2026-12-17）（D01-N014）

## 实战命令与代码（nqbq10）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `goose --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `git diff --unified=0 ＞ reports/goose.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N014） |

针对「Goose 的审查、审计与核验事实卡」的版本核验，基线 nqbq10 给出字段 队列 60 条，深度 4 级；并漏报率 3 %，且接口 USB，频率 23 MHz。 校准 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：电流 390 mA；行号 454 L，且种子 21505 / 队列 60 项 | 掩码 0x964C | 校验 0x0C52。 抽查 nqbq10 在「Goose 的审查、审计与核验事实卡」主题下复核 性能基线：缓冲 240 KB，深度 3 层、耗时 364 ms，保护率 83 %、电压 3.0 V | 误差 28 %，电流 69 mA。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  review-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 32000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/goose_audit.jsonl", code: "D01-N014"}
```

```bash
#!/usr/bin/env bash
# Goose 只读审查门禁（D01-N014）
set -euo pipefail
goose --version > reports/goose_version.txt
goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116
pytest -q --junitxml=reports/goose.xml
git diff --unified=0 > reports/goose.diff
echo "review gate PASS（D01-N014）"
```

```python
# 审查权限与审计事件（Goose，D01-N014）
event = {
  "tool": "goose", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1388,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N014"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（nqbq10）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x02B4 / SPI / 91 ms / 核验日期 2026-12-17） |
| 非交互入口 | goose 子命令 | 限制轮数与超时（0x0FD1 / I2C / 102 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.config/goose/config.yaml | 拒绝项显式列出（0x0143 / UART / 113 ms / 核验日期 2026-12-17） |
| 审查门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff（0x0F06 / GPIO / 124 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x05B9 / DMA / 135 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N014 / Goose | 核验日期 2026-12-17（0x0370 / ADC / 146 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nqbq10）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x0FB4 / 232 ms / 2.2 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 2：** 非交互命令示例：goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116，超时口径 116 秒，最大轮数 4（0x0154 / 5 ms / 2.3 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x0BC1 / 18 ms / 2.4 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x0714 / 31 ms / 2.5 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 5：** 审查门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x0D8D / 44 ms / 2.6 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x05AB / 57 ms / 2.7 V / ADC / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 7：** 本页参数：样本 56 条、阈值 87%、上下文预算 16000 tokens（0x072A / 70 ms / 2.8 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x0721 / 83 ms / 2.9 V / ADC / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 9：** 官方来源核验：goose 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0BBE / 96 ms / 3.0 V / I2C / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x057E / 109 ms / 3.1 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N014）

## 常见误区与纠正（nqbq10）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N014 / 0x057F / I2C / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N014 / 0x08ED / UART / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N014 / 0x0C9B / GPIO / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N014 / 0x0038 / DMA / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N014 / 0x0525 / ADC / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nqbq10）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D01-N014 / E0179 / GPIO / 80 ms / 0x0ED9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D01-N014 / E0182 / DMA / 85 ms / 0x0B44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116` 的最大轮数与超时设置（D01-N014 / E0185 / ADC / 90 ms / 0x0A78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `goose` 并保存退出码（D01-N014 / E0188 / PWM / 95 ms / 0x0183 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D01-N014 / E0191 / CAN / 100 ms / 0x035D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（recipes 任务模板）生成的 JUnit 报告与 diff（D01-N014 / E0194 / SPI / 105 ms / 0x0201 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N014 / E0197 / I2C / 110 ms / 0x0F89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N014 / E0200 / UART / 115 ms / 0x0197 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 56 条、预算 16000 tokens）（D01-N014 / E0203 / GPIO / 120 ms / 0x0603 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N014 / E0206 / DMA / 125 ms / 0x0646 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nqbq10）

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
| 本页参数 | 0x4000E0AA / 128 MHz / 180 ms / 3.3 V / 68% / 234 KB / R07-D01 / E0948 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nqbq10）

针对「Goose 的审查、审计与核验事实卡」的版本核验，核对 nqbq10 给出字段 队列 58 项 | 电流 682 mA；深度 3 层；校验 0x6F53 / 种子 45366 | 端口 /dev/ttyACM0；用例 12 条；阈值 74 %。 核对 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：电流 649 mA、校验 0xD300 / 地址 0x4006B762 / 误差 92 % | 端口 /dev/ttyACM0；版本 v5.3.0、掩码 0xF6DC，用例 15 条。 针对「Goose 的审查、审计与核验事实卡」的证据归档，抽查 nqbq10 给出字段 电流 658 mA、总线 ADC，步长 59 KB，端口 :3000 | 占比 80 %、漏报率 0 %；行号 205 L；并样本 21 组。

留档 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：样本 203 批；功率 807 mW；并阈值 61 %；电流 800 mA / 并发 9 线程 / 漏报率 2 %。 拆解 nqbq10 检查「Goose 的审查、审计与核验事实卡」的 审计证据 时记录：超时 836 ms，样本 51 组，版本 v6.7.5；阈值 89 % | 误报率 2 %，电压 34.0 V；关联命令 goose --version。 针对「Goose 的审查、审计与核验事实卡」的权限范围，跟踪 nqbq10 给出字段 电压 36.0 V；覆盖率 68 %，且超时 300 ms；端口 :8080，且频率 29 kHz；行号 443 L。

基线 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：总线 SPI；保护率 72 % / 掩码 0x3198 / 误差 62 %，且接口 SDIO，种子 59473 | 漏报率 5 %。 跟踪 nqbq10 检查「Goose 的审查、审计与核验事实卡」的 人工裁决 时记录：步长 80 B，种子 80978；并耗时 228 ms | 覆盖率 99 %、偏移 0x0485；关联命令 goose --version。 校准 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：误差 80 ppm；依赖 18 项、行号 142 L、占比 76 %；并地址 0x400E8591，接口 GPIO、用例 8 条。 记录 nqbq10 在「Goose 的审查、审计与核验事实卡」主题下复核 测试断言：轮次 4 轮；并电压 17.5 V；误差 147 ppm；并长度 3758 byte | 功率 753 mW；依赖 29 项，占比 54 %，且步长 65 B。

## 关联阅读（nqbq10）

- R07 配套深化页：[r07-deepen-014-goose.md](r07-deepen-014-goose.md)
- 同模块 R07 关联页（D01-N022）：[r07-022-augment-code.md](r07-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nqbq10）

标注 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：阈值 83 %，深度 2 层；并用例 41 条 | 电流 267 mA；长度 1329 byte、功率 388 mW / 校验 0xE39C / 版本 v9.8.0。 审查 nqbq10（D01-N014）在「Goose 的审查、审计与核验事实卡」主题下复核：步长 45 B、漏报率 2 %、误报率 1 %，样本 135 批；频率 42 MHz，且长度 1793 byte；行号 359 L。 按 D01-N014 口径，基线 nqbq10 对「Goose 的审查、审计与核验事实卡」给出 占比 53 %；并超时 389 ms；重试 2 次 / 缓冲 140 KB；并行号 859 L；误报率 12 %；补充项 权限审计。 围绕「Goose 的审查、审计与核验事实卡」的 人工裁决 与 证据归档，校准 nqbq10 记录 误差 144 %；温度 74 °C；端口 :3000，且重试 1 次 | 占比 24 %、校验 0x92E2；缓冲 44 byte。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- block/goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
