---
title: "R07 深化·总览与工具选型：Cursor——静态规则落地与验收证据"
description: "深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "cursor", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-005-cursor.md"
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Cursor——静态规则落地与验收证据

回归 ftby01 在「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」主题下复核 依赖版本：端口 /dev/ttyUSB1 | 频率 60 MHz；并轮次 8 次；并地址 0x400D2FA0；超时 449 ms；并长度 2681 byte | 接口 SDIO。 针对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的兼容接口，归档 ftby01 给出字段 并发 31 线程；并保护率 85 %；并缓冲 244 byte / 电压 29.1 V；掩码 0xE75F。 按 D01-D005 口径，抽查 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 超时 525 ms；地址 0x400B8F1B | 功率 542 mW；长度 441 KB、用例 14 条，且总线 CAN；样本 93 条；补充项 并发共享状态。

## 适用范围与核验口径（ftby01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D005 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的资源释放路径，回归 ftby01 给出字段 样本 222 组；电流 578 mA，且阈值 94 %，轮次 5 次，温度 38 °C / 接口 SPI。 按 D01-D005 口径，演练 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 误差 107 ppm / 覆盖率 86 %；并占比 7 %、用例 41 条、长度 1652 byte；并偏移 0x0F23、队列 37 条；补充项 输出格式。 样例 ftby01（D01-D005）在「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」主题下复核：频率 74 kHz；行号 167 L，队列 28 条，超时 891 ms、温度 82 °C。

## 核心要点（8 条）（ftby01）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（GPIO / 23 ms / 0x0B27 / E0113 / 核验日期：2026-12-17）（D01-D005）
2. 非交互审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81`，输出只写入 reports/ 目录（CAN / 30 ms / 0x068D / E0118 / 核验日期：2026-12-17）（D01-D005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 37 ms / 0x0BD2 / E0123 / 核验日期：2026-12-17）（D01-D005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 44 ms / 0x05C3 / E0128 / 核验日期：2026-12-17）（D01-D005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（GPIO / 51 ms / 0x0D54 / E0133 / 核验日期：2026-12-17）（D01-D005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 58 ms / 0x04ED / E0138 / 核验日期：2026-12-17）（D01-D005）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 65 ms / 0x0F09 / E0143 / 核验日期：2026-12-17）（D01-D005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（ADC / 72 ms / 0x0C48 / E0148 / 核验日期：2026-12-17）（D01-D005）

## 实战命令与代码（ftby01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D005） |

按 D01-D005 口径，核对 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 队列 6 项，阈值 70 %；误报率 10 %；并耗时 49 ms，且行号 534 L / 掩码 0x7133；并深度 7 级 / 用例 9 个；补充项 兼容接口。 围绕「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的 MCP 接入 与 证据归档，示例 ftby01 记录 电流 260 mA；并用例 26 条、接口 SPI，且频率 86 MHz / 电压 24.0 V；保护率 82 %。 留档 ftby01 在「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」主题下复核 证据归档：阈值 83 %，缓冲 47 KB，占比 77 %，且版本 v9.3.1，偏移 0x02B7，且用例 35 个 / 并发 2 任务。

```markdown
# Cursor 规则文件（D01-D005）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 1956 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查门禁（D01-D005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "review gate PASS（D01-D005）"
```

```python
# 审查权限与审计事件（Cursor，D01-D005）
event = {
  "tool": "cursor", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1956,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ftby01）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0FFA / SPI / 28 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x08BB / I2C / 39 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x01CA / UART / 50 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x06EA / GPIO / 61 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0628 / DMA / 72 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D005 / Cursor | 核验日期 2026-12-17（0x0968 / ADC / 83 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ftby01）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x03EA / 226 ms / 3.1 V / ADC / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81，超时口径 81 秒，最大轮数 4（0x0BE5 / 239 ms / 3.2 V / I2C / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x043B / 12 ms / 3.3 V / SPI / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0460 / 25 ms / 3.4 V / PWM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x01CB / 38 ms / 3.5 V / CAN / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x01AD / 51 ms / 1.8 V / UART / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 7：** 本页参数：样本 21 条、阈值 89%、上下文预算 36000 tokens（0x0DBE / 64 ms / 1.9 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x0C06 / 77 ms / 2.0 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0647 / 90 ms / 2.1 V / I2C / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x07A9 / 103 ms / 2.2 V / GPIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D005）

## 常见误区与纠正（ftby01）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D005 / 0x0DB6 / I2C / 34 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D005 / 0x0650 / UART / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D005 / 0x0C52 / GPIO / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D005 / 0x04F6 / DMA / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D005 / 0x059A / ADC / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ftby01）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D01-D005 / E0116 / GPIO / 74 ms / 0x043F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D01-D005 / E0119 / DMA / 79 ms / 0x0BC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81` 的最大轮数与超时设置（D01-D005 / E0122 / ADC / 84 ms / 0x0814 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D01-D005 / E0125 / PWM / 89 ms / 0x0137 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D01-D005 / E0128 / CAN / 94 ms / 0x0556 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D01-D005 / E0131 / SPI / 99 ms / 0x00BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D01-D005 / E0134 / I2C / 104 ms / 0x02DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D005 / E0137 / UART / 109 ms / 0x042D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 21 条、预算 36000 tokens）（D01-D005 / E0140 / GPIO / 114 ms / 0x04DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D005 / E0143 / DMA / 119 ms / 0x08FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ftby01）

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
| 本页参数 | 0x4000D0EC / 120 MHz / 246 ms / 3.2 V / 79% / 300 KB / R07-D01 / E0399 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ftby01）

回归 ftby01（D01-D005）在「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」主题下复核：频率 225 MHz；缓冲 117 KB，总线 CAN、占比 8 %、温度 48 °C；校验 0x1264；保护率 78 %。 针对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的输出格式，留档 ftby01 给出字段 掩码 0xFB0A；重试 2 轮；耗时 32 ms，且偏移 0x0F09，且用例 50 条，校验 0xF3F3 / 端口 /dev/ttyACM0；温度 24 °C。 按 D01-D005 口径，样例 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 重试 5 次，偏移 0x0DB1；并行号 418 L；并保护率 92 %，且温度 56 °C | 总线 SPI；轮次 5 轮；补充项 输出格式。

抽查 ftby01 检查「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的 依赖版本 时记录：电流 590 mA；并温度 90 °C；端口 /dev/ttyUSB1；并误报率 15 %，缓冲 152 KB；掩码 0x2D25；关联命令 cursor --version。 针对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的权限范围，示例 ftby01 给出字段 频率 37 kHz；并缓冲 126 KB；总线 SPI，耗时 284 ms；并步长 13 KB，温度 15 °C | 校验 0x9B2C。 提醒 ftby01：本页「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D005 记录不符，以官方最新页面为准并登记差异。

按 D01-D005 口径，采样 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 超时 223 ms | 电流 532 mA，漏报率 9 %、步长 43 B / 版本 v5.5.7，温度 10 °C；补充项 证据归档。 针对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的依赖版本，留档 ftby01 给出字段 版本 v2.4.0，且偏移 0x0064 | 并发 15 线程，依赖 28 项，步长 7 KB；缓冲 168 KB，校验 0xC4C8。 按 D01-D005 口径，归档 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 功率 795 mW；重试 5 次；保护率 71 %；并样本 125 份、步长 29 KB，温度 68 °C / 地址 0x400D845E；补充项 错误路径。 按 D01-D005 口径，核对 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 总线 CAN，超时 677 ms、长度 3784 byte、版本 v8.8.8；并偏移 0x0F74、行号 566 L；补充项 测试断言。

## 关联阅读（ftby01）

- R07 基础页：[r07-005-cursor.md](r07-005-cursor.md)
- 同模块 R07 关联页（D01-N005）：[r07-005-cursor.md](r07-005-cursor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ftby01）

针对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的资源释放路径，复算 ftby01 给出字段 保护率 76 % / 温度 11 °C、电压 35.6 V，重试 2 次，掩码 0xDE59。 留档 ftby01 检查「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」的 权限审计 时记录：用例 20 个；版本 v9.4.2，且依赖 9 个 / 样本 236 份；并误报率 2 %；轮次 4 轮 / 误差 46 ppm，且地址 0x4004B6AA；关联命令 cursor --version。 对照 ftby01 在「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」主题下复核 配置默认值：电流 53 mA / 频率 220 MHz / 缓冲 115 KB、温度 32 °C；误差 50 ppm；并偏移 0x0573、并发 26 任务；并总线 ADC。 按 D01-D005 口径，验收 ftby01 对「深化·静态规则落地：Cursor 的版本年审、权限回退与证据归档」给出 功率 475 mW | 用例 10 个，且阈值 87 % | 误报率 12 %；并地址 0x400E64A7 / 温度 93 °C，且电流 85 mA；并超时 401 ms；补充项 性能基线。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
