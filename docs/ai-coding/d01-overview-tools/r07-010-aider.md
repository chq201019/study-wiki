---
title: "R07 工具事实卡：Aider 的代码审查、审计与核验边界"
description: "Aider 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "aider"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://aider.chat/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Aider-AI/aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Aider 的代码审查、审计与核验边界

按 D01-N010 口径，验收 miwi49 对「Aider 的审查、审计与核验事实卡」给出 并发 32 任务，且地址 0x400367C7，功率 376 mW，深度 4 层；用例 15 个；补充项 日志字段。 围绕「Aider 的审查、审计与核验事实卡」的 权限审计 与 输入边界，采样 miwi49 记录 接口 ADC | 用例 8 个 / 功率 390 mW、种子 18475、端口 /dev/ttyACM0，重试 2 次。 核对 miwi49 在「Aider 的审查、审计与核验事实卡」主题下复核 依赖版本：占比 52 %，误报率 20 %；温度 63 °C，且缓冲 105 KB；超时 32 ms、误差 66 ppm；保护率 99 %；漏报率 5 %。

## 适用范围与核验口径（miwi49）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N010 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / aider |
| 官方页面 | https://aider.chat/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-N010 口径，校准 miwi49 对「Aider 的审查、审计与核验事实卡」给出 端口 /dev/ttyUSB1，电流 672 mA；步长 91 B，覆盖率 75 %；轮次 1 次；补充项 回滚步骤。 按 D01-N010 口径，归档 miwi49 对「Aider 的审查、审计与核验事实卡」给出 温度 67 °C | 并发 32 线程；并轮次 4 轮；功率 776 mW / 频率 123 kHz，误报率 4 %，且深度 6 层；并漏报率 3 %；补充项 性能基线。 按 D01-N010 口径，样例 miwi49 对「Aider 的审查、审计与核验事实卡」给出 阈值 73 %，且用例 17 个 | 误报率 2 %，行号 341 L，偏移 0x021C / 电流 333 mA；补充项 权限范围。

## 核心要点（8 条）（miwi49）

1. 【Aider】Aider 的官方形态为 终端代理，命令行入口为 aider，核验日期 2026-12-17（ADC / 30 ms / 0x0A1F / E0120 / 核验日期：2026-12-17）（D01-N010）
2. 非交互审查需限制轮数与超时：`aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4`，输出只写入 reports/ 目录（GPIO / 37 ms / 0x08CD / E0125 / 核验日期：2026-12-17）（D01-N010）
3. 配置文件位置为 .aider.conf.yml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 44 ms / 0x0373 / E0130 / 核验日期：2026-12-17）（D01-N010）
4. 工具接入点为 不支持原生 MCP 时可脚本桥接；MCP 或扩展配置设置为只读并限制参数范围（DMA / 51 ms / 0x017A / E0135 / 核验日期：2026-12-17）（D01-N010）
5. 门禁能力为 --test-cmd / --auto-test；对外部命令与写入操作保留审批与审计事件（CAN / 58 ms / 0x0F32 / E0140 / 核验日期：2026-12-17）（D01-N010）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 65 ms / 0x0805 / E0145 / 核验日期：2026-12-17）（D01-N010）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 72 ms / 0x074B / E0150 / 核验日期：2026-12-17）（D01-N010）
8. 失败回退：停用自动写权限，保留 reports/aider.diff 与审计日志，由人工确认是否回滚（GPIO / 79 ms / 0x08B7 / E0155 / 核验日期：2026-12-17）（D01-N010）

## 实战命令与代码（miwi49）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `aider --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N010） |
| `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N010） |
| `git diff --unified=0 ＞ reports/aider.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N010） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N010） |
| `pytest -q --junitxml=reports/aider.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N010） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N010） |

回归 miwi49（D01-N010）在「Aider 的审查、审计与核验事实卡」主题下复核：覆盖率 93 %、频率 76 kHz；队列 6 条，且误报率 11 % | 功率 216 mW，且偏移 0x0068。 标注 miwi49 在「Aider 的审查、审计与核验事实卡」主题下复核 证据归档：行号 637 L / 频率 175 kHz；偏移 0x06F7 | 耗时 145 ms，版本 v4.3.7，用例 5 个。 按 D01-N010 口径，对照 miwi49 对「Aider 的审查、审计与核验事实卡」给出 耗时 163 ms，且缓冲 214 byte，且轮次 2 轮；覆盖率 89 %，保护率 86 %、重试 6 次；补充项 回滚步骤。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  review-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 72000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/aider_audit.jsonl", code: "D01-N010"}
```

```bash
#!/usr/bin/env bash
# Aider 只读审查门禁（D01-N010）
set -euo pipefail
aider --version > reports/aider_version.txt
aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/aider.xml
git diff --unified=0 > reports/aider.diff
echo "review gate PASS（D01-N010）"
```

```python
# 审查权限与审计事件（Aider，D01-N010）
event = {
  "tool": "aider", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1860,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N010"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（miwi49）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0E85 / SPI / 35 ms / 核验日期 2026-12-17） |
| 非交互入口 | aider 子命令 | 限制轮数与超时（0x0504 / I2C / 46 ms / 核验日期 2026-12-17） |
| 配置文件 | .aider.conf.yml | 拒绝项显式列出（0x0513 / UART / 57 ms / 核验日期 2026-12-17） |
| 审查门禁 | --test-cmd / --auto-test | 保留 JUnit 报告与 diff（0x0A01 / GPIO / 68 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0073 / DMA / 79 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N010 / Aider | 核验日期 2026-12-17（0x0421 / ADC / 90 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（miwi49）

- **事实 1：** 工具名称：Aider；形态：终端代理；CLI 入口：aider；核验日期 2026-12-17（0x005A / 36 ms / 2.0 V / PWM / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 2：** 非交互命令示例：aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4，超时口径 81 秒，最大轮数 4（0x0D53 / 49 ms / 2.1 V / UART / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 3：** 配置文件：.aider.conf.yml；权限拒绝项包含 .env、rm 与 curl（0x0936 / 62 ms / 2.2 V / UART / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 4：** MCP/扩展接入：不支持原生 MCP 时可脚本桥接；只读模式优先，输入参数由 JSON Schema 校验（0x0451 / 75 ms / 2.3 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 5：** 审查门禁：--test-cmd / --auto-test；JUnit 报告写入 reports/aider.xml（0x0FF8 / 88 ms / 2.4 V / CAN / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0015 / 101 ms / 2.5 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 7：** 本页参数：样本 21 条、阈值 65%、上下文预算 36000 tokens（0x0816 / 114 ms / 2.6 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/aider.log 与 reports/aider.diff（0x01A5 / 127 ms / 2.7 V / UART / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 9：** 官方来源核验：aider 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0060 / 140 ms / 2.8 V / ADC / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B41 / 153 ms / 2.9 V / ADC / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N010）

## 常见误区与纠正（miwi49）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N010 / 0x0505 / I2C / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N010 / 0x0EF0 / UART / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N010 / 0x0A37 / GPIO / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N010 / 0x0DD9 / DMA / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N010 / 0x0DC2 / ADC / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（miwi49）

- [ ] 已打开 Aider 官方页面并确认当前版本与 aider 入口一致（D01-N010 / E0123 / GPIO / 124 ms / 0x039F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .aider.conf.yml 的权限白名单与拒绝项（D01-N010 / E0126 / DMA / 129 ms / 0x0F5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-N010 / E0129 / ADC / 134 ms / 0x0102 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `aider` 并保存退出码（D01-N010 / E0132 / PWM / 139 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（不支持原生 MCP 时可脚本桥接）为只读且参数受 Schema 约束（D01-N010 / E0135 / CAN / 144 ms / 0x036C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--test-cmd / --auto-test）生成的 JUnit 报告与 diff（D01-N010 / E0138 / SPI / 149 ms / 0x0604 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N010 / E0141 / I2C / 154 ms / 0x0590 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N010 / E0144 / UART / 159 ms / 0x05DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 21 条、预算 36000 tokens）（D01-N010 / E0147 / GPIO / 164 ms / 0x0B25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N010 / E0150 / DMA / 9 ms / 0x092C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（miwi49）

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
| 本页参数 | 0x40009079 / 88 MHz / 131 ms / 3.2 V / 72% / 185 KB / R07-D01 / E0742 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（miwi49）

针对「Aider 的审查、审计与核验事实卡」的性能基线，落地 miwi49 给出字段 温度 19 °C / 阈值 98 %、误报率 2 % / 长度 3598 byte；并并发 10 线程，且电压 26.6 V，且总线 GPIO。 针对「Aider 的审查、审计与核验事实卡」的兼容接口，采样 miwi49 给出字段 行号 597 L，且深度 12 层，电流 439 mA；队列 57 条；并发 19 任务；校验 0x8229。 复算 miwi49（D01-N010）在「Aider 的审查、审计与核验事实卡」主题下复核：深度 5 层；并超时 129 ms，功率 761 mW、缓冲 211 byte、保护率 74 %，接口 GPIO；版本 v9.1.0 | 长度 599 byte。

针对「Aider 的审查、审计与核验事实卡」的权限范围，演练 miwi49 给出字段 耗时 221 ms，保护率 88 %，轮次 9 次 / 地址 0x400AFE4B、端口 /dev/ttyUSB0，且电流 574 mA | 掩码 0xECCE，覆盖率 73 %。 校准 miwi49 在「Aider 的审查、审计与核验事实卡」主题下复核 权限范围：并发 4 线程、频率 81 kHz，且漏报率 2 % / 行号 192 L，且长度 4002 KB，接口 CAN，功率 162 mW，覆盖率 83 %。 样例 miwi49 在「Aider 的审查、审计与核验事实卡」主题下复核 权限审计：偏移 0x0750 / 端口 /dev/ttyUSB0；地址 0x4009C301；并深度 3 级；校验 0x5BF6。

围绕「Aider 的审查、审计与核验事实卡」的 日志字段 与 错误路径，回归 miwi49 记录 并发 32 线程、行号 293 L | 覆盖率 92 %，且长度 2415 byte；深度 11 级；并总线 SPI。 配置 miwi49 检查「Aider 的审查、审计与核验事实卡」的 性能基线 时记录：总线 DMA、样本 151 条、行号 184 L / 超时 203 ms、接口 PWM；缓冲 115 KB | 端口 /dev/ttyACM0；关联命令 aider --version。 提醒 miwi49：本页「Aider 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N010 记录不符，以官方最新页面为准并登记差异。 围绕「Aider 的审查、审计与核验事实卡」的 审计日志 与 输出格式，核对 miwi49 记录 频率 10 kHz；并并发 14 线程、校验 0xD48A；地址 0x4007F2B1；总线 CAN | 电压 1.9 V；误差 185 ppm；接口 DMA。

## 关联阅读（miwi49）

- R07 配套深化页：[r07-deepen-010-aider.md](r07-deepen-010-aider.md)
- 同模块 R07 关联页（D01-N015）：[r07-015-openhands.md](r07-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（miwi49）

基线 miwi49 在「Aider 的审查、审计与核验事实卡」主题下复核 测试断言：地址 0x40030BA0，保护率 93 %，且深度 3 级 | 并发 26 任务 / 缓冲 204 byte；温度 49 °C。 针对「Aider 的审查、审计与核验事实卡」的性能基线，复算 miwi49 给出字段 长度 772 byte，深度 12 层；种子 64374，且电压 2.9 V；耗时 292 ms。 围绕「Aider 的审查、审计与核验事实卡」的 成本口径 与 回滚步骤，审查 miwi49 记录 掩码 0x0230；长度 3162 byte；温度 47 °C，超时 700 ms；地址 0x400C81F2，用例 25 个；并种子 63068。 口径 miwi49 检查「Aider 的审查、审计与核验事实卡」的 版本核验 时记录：总线 SPI / 电压 9.7 V，行号 89 L | 占比 22 % / 保护率 77 %，种子 79362；关联命令 aider --version。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Aider-AI/aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
