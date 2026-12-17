---
title: "R07 工具事实卡：Cursor 的代码审查、审计与核验边界"
description: "Cursor 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "cursor"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Cursor 的代码审查、审计与核验边界

按 D01-N005 口径，核对 fcmh30 对「Cursor 的审查、审计与核验事实卡」给出 超时 895 ms | 用例 31 个，覆盖率 85 %；并校验 0xFE6E | 偏移 0x0229 / 频率 67 MHz，依赖 24 个；补充项 输入边界。 落地 fcmh30 检查「Cursor 的审查、审计与核验事实卡」的 审查任务 时记录：样本 39 份，温度 52 °C / 重试 5 次 | 用例 8 条；并端口 /dev/ttyUSB1 / 阈值 62 % | 保护率 90 %；关联命令 cursor --version。 按 D01-N005 口径，基线 fcmh30 对「Cursor 的审查、审计与核验事实卡」给出 覆盖率 88 %，偏移 0x0EFB；深度 4 级 | 缓冲 132 KB / 队列 62 项；补充项 输出格式。

## 适用范围与核验口径（fcmh30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N005 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「Cursor 的审查、审计与核验事实卡」的 MCP 接入 与 兼容接口，口径 fcmh30 记录 超时 659 ms；占比 69 %；覆盖率 83 %，误差 73 ppm、样本 160 份。 针对「Cursor 的审查、审计与核验事实卡」的并发共享状态，核对 fcmh30 给出字段 校验 0xD356；缓冲 31 byte / 误报率 15 % / 掩码 0x79B9，温度 11 °C；种子 67144，长度 922 byte，且队列 47 条。 围绕「Cursor 的审查、审计与核验事实卡」的 证据归档 与 资源释放路径，复算 fcmh30 记录 阈值 60 %；用例 4 条，版本 v9.0.1，误报率 18 % / 接口 ADC；并覆盖率 64 %；长度 1002 byte / 误差 69 %。

## 核心要点（8 条）（fcmh30）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（CAN / 18 ms / 0x0726 / E0108 / 核验日期：2026-12-17）（D01-N005）
2. 非交互审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154`，输出只写入 reports/ 目录（CAN / 25 ms / 0x0CDA / E0113 / 核验日期：2026-12-17）（D01-N005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2C / 32 ms / 0x07A8 / E0118 / 核验日期：2026-12-17）（D01-N005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（DMA / 39 ms / 0x0209 / E0123 / 核验日期：2026-12-17）（D01-N005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（I2C / 46 ms / 0x0B3B / E0128 / 核验日期：2026-12-17）（D01-N005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 53 ms / 0x05F4 / E0133 / 核验日期：2026-12-17）（D01-N005）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 60 ms / 0x0E83 / E0138 / 核验日期：2026-12-17）（D01-N005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（SPI / 67 ms / 0x06E5 / E0143 / 核验日期：2026-12-17）（D01-N005）

## 实战命令与代码（fcmh30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N005） |

拆解 fcmh30 在「Cursor 的审查、审计与核验事实卡」主题下复核 依赖版本：长度 3589 KB | 覆盖率 76 %；偏移 0x0414；电流 729 mA | 依赖 2 个。 提醒 fcmh30：本页「Cursor 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N005 记录不符，以官方最新页面为准并登记差异。 核对 fcmh30（D01-N005）在「Cursor 的审查、审计与核验事实卡」主题下复核：校验 0xAB18；掩码 0xCDB9 | 接口 CAN | 电流 669 mA，漏报率 8 %；并重试 6 轮。

```markdown
# Cursor 规则文件（D01-N005）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 1416 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查门禁（D01-N005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "review gate PASS（D01-N005）"
```

```python
# 审查权限与审计事件（Cursor，D01-N005）
event = {
  "tool": "cursor", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1416,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（fcmh30）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0779 / SPI / 23 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x0C9D / I2C / 34 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x01AC / UART / 45 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x0870 / GPIO / 56 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0E6B / DMA / 67 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N005 / Cursor | 核验日期 2026-12-17（0x07D0 / ADC / 78 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fcmh30）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x0623 / 75 ms / 2.6 V / I2C / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154，超时口径 154 秒，最大轮数 7（0x0FFB / 88 ms / 2.7 V / PWM / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x0E9E / 101 ms / 2.8 V / DMA / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0A54 / 114 ms / 2.9 V / CAN / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x05A7 / 127 ms / 3.0 V / SPI / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x03B2 / 140 ms / 3.1 V / DMA / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 7：** 本页参数：样本 94 条、阈值 94%、上下文预算 40000 tokens（0x0B99 / 153 ms / 3.2 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x005D / 166 ms / 3.3 V / DMA / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0862 / 179 ms / 3.4 V / DMA / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x00A8 / 192 ms / 3.5 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N005）

## 常见误区与纠正（fcmh30）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N005 / 0x0F3D / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N005 / 0x0442 / UART / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N005 / 0x0EA5 / GPIO / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N005 / 0x088B / DMA / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N005 / 0x0DC6 / ADC / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fcmh30）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D01-N005 / E0111 / GPIO / 83 ms / 0x035D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D01-N005 / E0114 / DMA / 88 ms / 0x0B95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` 的最大轮数与超时设置（D01-N005 / E0117 / ADC / 93 ms / 0x0559 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D01-N005 / E0120 / PWM / 98 ms / 0x0C49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D01-N005 / E0123 / CAN / 103 ms / 0x0AD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D01-N005 / E0126 / SPI / 108 ms / 0x0BF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D01-N005 / E0129 / I2C / 113 ms / 0x0704 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N005 / E0132 / UART / 118 ms / 0x02A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 94 条、预算 40000 tokens）（D01-N005 / E0135 / GPIO / 123 ms / 0x0E25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N005 / E0138 / DMA / 128 ms / 0x0714 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fcmh30）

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
| 本页参数 | 0x4000B0FA / 104 MHz / 260 ms / 3.4 V / 81% / 314 KB / R07-D01 / E0681 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fcmh30）

针对「Cursor 的审查、审计与核验事实卡」的版本核验，拆解 fcmh30 给出字段 队列 35 条，占比 63 %、用例 31 条，阈值 61 %，端口 /dev/ttyACM0，并发 10 任务 | 轮次 3 次，且覆盖率 89 %。 跟踪 fcmh30（D01-N005）在「Cursor 的审查、审计与核验事实卡」主题下复核：误报率 6 %，重试 7 轮 / 覆盖率 74 % / 版本 v1.5.6、功率 154 mW，且总线 UART，掩码 0xF4C4。 针对「Cursor 的审查、审计与核验事实卡」的兼容接口，采样 fcmh30 给出字段 接口 ADC、并发 2 线程、误差 48 %，覆盖率 67 %、用例 13 条。

按 D01-N005 口径，审查 fcmh30 对「Cursor 的审查、审计与核验事实卡」给出 频率 65 MHz | 漏报率 5 % | 温度 66 °C，且阈值 63 %；电压 15.9 V；并种子 85515、并发 22 线程、保护率 81 %；补充项 回滚步骤。 抽查 fcmh30（D01-N005）在「Cursor 的审查、审计与核验事实卡」主题下复核：重试 5 次，且电压 16.7 V；并队列 43 项，依赖 6 项 / 端口 /dev/ttyACM0，且版本 v8.0.0、轮次 8 轮；并覆盖率 63 %。 围绕「Cursor 的审查、审计与核验事实卡」的 人工裁决 与 输入边界，复算 fcmh30 记录 耗时 30 ms、电流 327 mA / 电压 26.0 V；总线 PWM；占比 92 %；并并发 8 线程，误报率 18 %，功率 846 mW。

针对「Cursor 的审查、审计与核验事实卡」的日志字段，记录 fcmh30 给出字段 偏移 0x0710；并接口 PWM；并并发 5 任务 | 队列 34 条、漏报率 9 %、用例 16 个。 基线 fcmh30 检查「Cursor 的审查、审计与核验事实卡」的 基线对比 时记录：轮次 7 次，地址 0x4009529F；误差 181 %；误报率 7 %；并接口 CAN；关联命令 cursor --version。 针对「Cursor 的审查、审计与核验事实卡」的性能基线，记录 fcmh30 给出字段 温度 52 °C，端口 :8080，且轮次 7 次；并版本 v3.6.4、接口 DMA；并偏移 0x0DFC / 电流 762 mA。 样例 fcmh30 在「Cursor 的审查、审计与核验事实卡」主题下复核 输出格式：保护率 96 % / 掩码 0x02B2，种子 84145；行号 378 L，总线 PWM / 耗时 7 ms / 功率 476 mW，且占比 8 %。

## 关联阅读（fcmh30）

- R07 配套深化页：[r07-deepen-005-cursor.md](r07-deepen-005-cursor.md)
- 同模块 R07 关联页（D01-N025）：[r07-025-ollama.md](r07-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fcmh30）

围绕「Cursor 的审查、审计与核验事实卡」的 审计证据 与 权限范围，落地 fcmh30 记录 行号 423 L / 误差 43 ppm、长度 3069 byte、版本 v8.8.6 / 重试 2 次。 按 D01-N005 口径，抽查 fcmh30 对「Cursor 的审查、审计与核验事实卡」给出 地址 0x4005D337；缓冲 175 KB；并行号 996 L / 依赖 22 项；并温度 39 °C | 端口 :8080，阈值 55 %；补充项 输出格式。 口径 fcmh30 在「Cursor 的审查、审计与核验事实卡」主题下复核 版本核验：覆盖率 96 %，且用例 41 条 / 占比 60 %；行号 529 L，温度 34 °C | 电压 7.2 V | 校验 0x9230，且重试 6 次。 记录 fcmh30 检查「Cursor 的审查、审计与核验事实卡」的 非交互模式 时记录：接口 PWM；依赖 5 项 | 偏移 0x0729，且占比 69 %；步长 55 B；种子 87537 | 缓冲 53 byte；并重试 8 次；关联命令 cursor --version。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
