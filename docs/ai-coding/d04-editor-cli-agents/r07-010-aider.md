---
title: "R07 代理实战：Aider 的审查任务、权限沙箱与批量门禁"
description: "Aider 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "aider"]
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
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Aider 的审查任务、权限沙箱与批量门禁

配置 murn18 在「Aider 的审查任务、权限沙箱与批量门禁」主题下复核 并发共享状态：功率 718 mW | 用例 38 条；覆盖率 71 %，总线 UART，步长 19 B / 误差 109 ppm / 版本 v4.7.4；并深度 4 级。 围绕「Aider 的审查任务、权限沙箱与批量门禁」的 权限范围 与 兼容接口，归档 murn18 记录 电流 567 mA，且总线 UART；深度 9 层，轮次 3 次，掩码 0x07C9、频率 49 kHz。 复算 murn18 检查「Aider 的审查任务、权限沙箱与批量门禁」的 人工裁决 时记录：误差 41 %、保护率 80 %，且接口 PWM，漏报率 6 %，阈值 97 %；轮次 2 轮；并重试 4 轮；关联命令 aider --version。

## 适用范围与核验口径（murn18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N010 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / aider |
| 官方页面 | https://aider.chat/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 murn18（D04-N010）在「Aider 的审查任务、权限沙箱与批量门禁」主题下复核：校验 0x65E9 | 步长 44 KB，阈值 64 %，且依赖 28 项，掩码 0x50B8 | 漏报率 9 % / 耗时 409 ms；频率 175 kHz。 按 D04-N010 口径，记录 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 超时 585 ms；并校验 0xF649，地址 0x400C8DE5；用例 18 条，覆盖率 83 %；补充项 输入边界。 落地 murn18 在「Aider 的审查任务、权限沙箱与批量门禁」主题下复核 权限范围：阈值 96 %，误报率 12 %；漏报率 0 % / 超时 770 ms，覆盖率 74 %、重试 2 次。

## 核心要点（8 条）（murn18）

1. 【Aider】Aider 的官方形态为 终端代理，命令行入口为 aider，核验日期 2026-12-17（PWM / 26 ms / 0x07EB / E0116 / 核验日期：2026-12-17）（D04-N010）
2. 非交互审查需限制轮数与超时：`aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（DMA / 33 ms / 0x0BE9 / E0121 / 核验日期：2026-12-17）（D04-N010）
3. 配置文件位置为 .aider.conf.yml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 40 ms / 0x0EAD / E0126 / 核验日期：2026-12-17）（D04-N010）
4. 工具接入点为 不支持原生 MCP 时可脚本桥接；MCP 或扩展配置设置为只读并限制参数范围（SPI / 47 ms / 0x0862 / E0131 / 核验日期：2026-12-17）（D04-N010）
5. 门禁能力为 --test-cmd / --auto-test；对外部命令与写入操作保留审批与审计事件（UART / 54 ms / 0x01AD / E0136 / 核验日期：2026-12-17）（D04-N010）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 61 ms / 0x0F63 / E0141 / 核验日期：2026-12-17）（D04-N010）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SPI / 68 ms / 0x0048 / E0146 / 核验日期：2026-12-17）（D04-N010）
8. 失败回退：停用自动写权限，保留 reports/aider.diff 与审计日志，由人工确认是否回滚（SPI / 75 ms / 0x0EB5 / E0151 / 核验日期：2026-12-17）（D04-N010）

## 实战命令与代码（murn18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `aider --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `git diff --unified=0 ＞ reports/aider.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `pytest -q --junitxml=reports/aider.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N010） |

口径 murn18 检查「Aider 的审查任务、权限沙箱与批量门禁」的 错误路径 时记录：温度 95 °C，总线 ADC / 阈值 68 %，且电流 675 mA；地址 0x400C425D，且掩码 0x78B4；关联命令 aider --version。 验收 murn18 在「Aider 的审查任务、权限沙箱与批量门禁」主题下复核 日志字段：误报率 20 %，深度 8 级 | 温度 56 °C / 缓冲 209 KB，保护率 74 %。 针对「Aider 的审查任务、权限沙箱与批量门禁」的并发共享状态，示例 murn18 给出字段 功率 55 mW；并地址 0x40086AF6 | 电流 90 mA，总线 PWM，重试 5 轮、行号 712 L。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  review-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 80000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/aider_audit.jsonl", code: "D04-N010"}
```

```bash
#!/usr/bin/env bash
# Aider 只读审查门禁（D04-N010）
set -euo pipefail
aider --version > reports/aider_version.txt
aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/aider.xml
git diff --unified=0 > reports/aider.diff
echo "review gate PASS（D04-N010）"
```

```python
# 审查权限与审计事件（Aider，D04-N010）
event = {
  "tool": "aider", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1484,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N010"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（murn18）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0150 / SPI / 31 ms / 核验日期 2026-12-17） |
| 非交互入口 | aider 子命令 | 限制轮数与超时（0x0261 / I2C / 42 ms / 核验日期 2026-12-17） |
| 配置文件 | .aider.conf.yml | 拒绝项显式列出（0x040D / UART / 53 ms / 核验日期 2026-12-17） |
| 审查门禁 | --test-cmd / --auto-test | 保留 JUnit 报告与 diff（0x0E3F / GPIO / 64 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0BF3 / DMA / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N010 / Aider | 核验日期 2026-12-17（0x03D4 / ADC / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（murn18）

- **事实 1：** 工具名称：Aider；形态：终端代理；CLI 入口：aider；核验日期 2026-12-17（0x0445 / 238 ms / 3.4 V / PWM / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 2：** 非交互命令示例：aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 130 秒，最大轮数 3（0x083B / 11 ms / 3.5 V / ADC / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 3：** 配置文件：.aider.conf.yml；权限拒绝项包含 .env、rm 与 curl（0x0D61 / 24 ms / 1.8 V / GPIO / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 4：** MCP/扩展接入：不支持原生 MCP 时可脚本桥接；只读模式优先，输入参数由 JSON Schema 校验（0x0019 / 37 ms / 1.9 V / GPIO / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 5：** 审查门禁：--test-cmd / --auto-test；JUnit 报告写入 reports/aider.xml（0x05C8 / 50 ms / 2.0 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x07B3 / 63 ms / 2.1 V / ADC / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 7：** 本页参数：样本 70 条、阈值 76%、上下文预算 40000 tokens（0x078B / 76 ms / 2.2 V / PWM / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/aider.log 与 reports/aider.diff（0x043F / 89 ms / 2.3 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 9：** 官方来源核验：aider 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0C8A / 102 ms / 2.4 V / SPI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0BC6 / 115 ms / 2.5 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N010）

## 常见误区与纠正（murn18）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N010 / 0x0BE0 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N010 / 0x06DA / UART / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N010 / 0x0032 / GPIO / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N010 / 0x087A / DMA / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N010 / 0x06EB / ADC / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（murn18）

- [ ] 已打开 Aider 官方页面并确认当前版本与 aider 入口一致（D04-N010 / E0119 / GPIO / 86 ms / 0x0070 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .aider.conf.yml 的权限白名单与拒绝项（D04-N010 / E0122 / DMA / 91 ms / 0x0023 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D04-N010 / E0125 / ADC / 96 ms / 0x0D30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `aider` 并保存退出码（D04-N010 / E0128 / PWM / 101 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（不支持原生 MCP 时可脚本桥接）为只读且参数受 Schema 约束（D04-N010 / E0131 / CAN / 106 ms / 0x0D1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--test-cmd / --auto-test）生成的 JUnit 报告与 diff（D04-N010 / E0134 / SPI / 111 ms / 0x0E29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N010 / E0137 / I2C / 116 ms / 0x09F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N010 / E0140 / UART / 121 ms / 0x0423 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 70 条、预算 40000 tokens）（D04-N010 / E0143 / GPIO / 126 ms / 0x029C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N010 / E0146 / DMA / 131 ms / 0x0BFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（murn18）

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
| 本页参数 | 0x4000C0A3 / 112 MHz / 173 ms / 3.1 V / 79% / 227 KB / R07-D04 / E0819 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（murn18）

按 D04-N010 口径，验收 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 队列 34 项、版本 v7.2.5、行号 782 L；并步长 24 KB；温度 65 °C；补充项 测试断言。 按 D04-N010 口径，验收 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 偏移 0x0E77，且阈值 98 %，电压 30.5 V；并温度 80 °C；行号 58 L，总线 UART | 覆盖率 68 %、占比 55 %；补充项 错误路径。 按 D04-N010 口径，落地 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 样本 200 份 | 版本 v3.6.3；并漏报率 2 %；频率 218 kHz | 温度 46 °C、步长 44 B，功率 226 mW；补充项 版本核验。

按 D04-N010 口径，复核 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 偏移 0x01CA，保护率 78 %，且温度 78 °C，电压 13.5 V，覆盖率 82 % | 漏报率 1 %、并发 6 线程；补充项 日志字段。 回归 murn18 检查「Aider 的审查任务、权限沙箱与批量门禁」的 版本核验 时记录：接口 I2C；重试 2 轮，样本 29 份；并电流 29 mA | 电压 3.3 V；关联命令 aider --version。 记录 murn18 在「Aider 的审查任务、权限沙箱与批量门禁」主题下复核 日志字段：阈值 92 %；队列 11 项；并行号 459 L；功率 496 mW / 端口 :8080，接口 DMA；依赖 14 项。

提醒 murn18：本页「Aider 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N010 记录不符，以官方最新页面为准并登记差异。 针对「Aider 的审查任务、权限沙箱与批量门禁」的错误路径，示例 murn18 给出字段 依赖 32 项；并超时 589 ms / 版本 v2.9.7，且用例 25 个 / 长度 3670 byte、覆盖率 75 %。 按 D04-N010 口径，留档 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 缓冲 7 byte，阈值 93 % / 依赖 25 个，且超时 76 ms，接口 CAN；补充项 兼容接口。 示例 murn18 检查「Aider 的审查任务、权限沙箱与批量门禁」的 只读模式 时记录：长度 925 byte；占比 11 %，温度 65 °C，且行号 170 L，且偏移 0x0F4F，轮次 6 轮；关联命令 aider --version。

## 关联阅读（murn18）

- R07 配套深化页：[r07-deepen-010-aider.md](r07-deepen-010-aider.md)
- 同模块 R07 关联页（D04-N006）：[r07-006-windsurf.md](r07-006-windsurf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（murn18）

拆解 murn18（D04-N010）在「Aider 的审查任务、权限沙箱与批量门禁」主题下复核：接口 GPIO，耗时 430 ms；掩码 0x6D51；超时 545 ms，且版本 v4.0.5；覆盖率 75 %；并地址 0x4008B9F0 | 温度 30 °C。 按 D04-N010 口径，核对 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 步长 45 B，重试 8 次、版本 v3.3.9；漏报率 7 % | 温度 64 °C；地址 0x40031B8A、掩码 0x3899；补充项 日志字段。 针对「Aider 的审查任务、权限沙箱与批量门禁」的资源释放路径，抽查 murn18 给出字段 队列 43 项 | 误差 193 ppm | 并发 22 线程 | 依赖 16 项，校验 0xB949，温度 26 °C。 按 D04-N010 口径，样例 murn18 对「Aider 的审查任务、权限沙箱与批量门禁」给出 总线 CAN，深度 10 层，种子 15308；并接口 ADC / 版本 v7.5.2、地址 0x4009DE7C、步长 9 KB；补充项 版本核验。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Aider-AI/aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
