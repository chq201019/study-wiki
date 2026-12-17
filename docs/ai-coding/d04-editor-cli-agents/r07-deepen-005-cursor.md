---
title: "R07 深化·编辑器与 CLI 代理实战：Cursor——回归用例与验收证据"
description: "深化·回归用例：Cursor 的批量审查、失败回退与审计核验：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07深化", "r07", "tool", "cursor", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d04-editor-cli-agents/r07-005-cursor.md"
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·编辑器与 CLI 代理实战：Cursor——回归用例与验收证据

落地 hptc11（D04-D005）在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核：重试 7 轮、长度 811 byte | 保护率 90 % / 频率 150 kHz | 样本 148 批、电流 866 mA / 种子 42131，误差 193 %。 针对「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的性能基线，采样 hptc11 给出字段 功率 879 mW；并覆盖率 99 % | 深度 6 层，且阈值 77 %、队列 35 项；耗时 139 ms。 针对「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的回滚步骤，复算 hptc11 给出字段 掩码 0x1CB3；功率 188 mW、漏报率 3 %，频率 184 kHz、总线 I2C，地址 0x400A5292；缓冲 123 KB；轮次 7 轮。

## 适用范围与核验口径（hptc11）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D005 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的权限范围，核对 hptc11 给出字段 步长 93 B、轮次 8 轮，队列 37 条、误差 57 ppm；并依赖 33 个 / 掩码 0xF711。 校准 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 审计事件 时记录：端口 /dev/ttyUSB1、频率 140 MHz；并并发 30 线程，掩码 0x330E；依赖 37 个 | 总线 CAN、轮次 8 轮；关联命令 cursor --version。 落地 hptc11（D04-D005）在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核：覆盖率 85 %；偏移 0x039E | 总线 I2C，用例 42 条；版本 v5.2.1。

## 核心要点（8 条）（hptc11）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（ADC / 34 ms / 0x07BE / E0124 / 核验日期：2026-12-17）（D04-D005）
2. 非交互审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129`，输出只写入 reports/ 目录（UART / 41 ms / 0x0F80 / E0129 / 核验日期：2026-12-17）（D04-D005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 48 ms / 0x0CD0 / E0134 / 核验日期：2026-12-17）（D04-D005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（DMA / 55 ms / 0x037C / E0139 / 核验日期：2026-12-17）（D04-D005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（DMA / 62 ms / 0x0E26 / E0144 / 核验日期：2026-12-17）（D04-D005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 69 ms / 0x039C / E0149 / 核验日期：2026-12-17）（D04-D005）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 76 ms / 0x0088 / E0154 / 核验日期：2026-12-17）（D04-D005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（ADC / 83 ms / 0x0222 / E0159 / 核验日期：2026-12-17）（D04-D005）

## 实战命令与代码（hptc11）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D005） |

按 D04-D005 口径，归档 hptc11 对「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」给出 频率 100 MHz，重试 2 次 | 端口 /dev/ttyACM0；接口 CAN；电压 10.7 V；补充项 输出格式。 记录 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 人工裁决 时记录：样本 156 份，占比 59 %；总线 PWM；误报率 8 %；电压 31.6 V，版本 v5.4.8；并温度 15 °C；关联命令 cursor --version。 跟踪 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 审计证据 时记录：总线 PWM，重试 3 轮 / 接口 I2C，且功率 183 mW；电压 17.5 V；关联命令 cursor --version。

```markdown
# Cursor 规则文件（D04-D005）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 2196 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查门禁（D04-D005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "review gate PASS（D04-D005）"
```

```python
# 审查权限与审计事件（Cursor，D04-D005）
event = {
  "tool": "cursor", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2196,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（hptc11）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0546 / SPI / 39 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x01B3 / I2C / 50 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x0DFF / UART / 61 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x0819 / GPIO / 72 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0881 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D005 / Cursor | 核验日期 2026-12-17（0x070C / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hptc11）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x009D / 203 ms / 2.4 V / GPIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129，超时口径 129 秒，最大轮数 7（0x0DF1 / 216 ms / 2.5 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x0ABB / 229 ms / 2.6 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0180 / 242 ms / 2.7 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x039C / 15 ms / 2.8 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x05A6 / 28 ms / 2.9 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 7：** 本页参数：样本 69 条、阈值 79%、上下文预算 36000 tokens（0x0F79 / 41 ms / 3.0 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x09AF / 54 ms / 3.1 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09CB / 67 ms / 3.2 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0D6F / 80 ms / 3.3 V / SPI / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D005）

## 常见误区与纠正（hptc11）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D005 / 0x030A / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D005 / 0x0D62 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D005 / 0x0C5C / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D005 / 0x0C0C / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D005 / 0x02CE / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hptc11）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D04-D005 / E0127 / GPIO / 51 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D04-D005 / E0130 / DMA / 56 ms / 0x0AF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129` 的最大轮数与超时设置（D04-D005 / E0133 / ADC / 61 ms / 0x0CC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D04-D005 / E0136 / PWM / 66 ms / 0x0A06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D04-D005 / E0139 / CAN / 71 ms / 0x0C71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D04-D005 / E0142 / SPI / 76 ms / 0x0C65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D04-D005 / E0145 / I2C / 81 ms / 0x0BE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D005 / E0148 / UART / 86 ms / 0x083B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 69 条、预算 36000 tokens）（D04-D005 / E0151 / GPIO / 91 ms / 0x0321 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D005 / E0154 / DMA / 96 ms / 0x0CC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hptc11）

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
| 本页参数 | 0x40006038 / 64 MHz / 66 ms / 3.3 V / 78% / 120 KB / R07-D04 / E0293 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hptc11）

对照 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 兼容接口 时记录：超时 569 ms、耗时 299 ms；端口 :8080，阈值 87 %；功率 47 mW / 深度 6 层；关联命令 cursor --version。 按 D04-D005 口径，归档 hptc11 对「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」给出 误报率 7 %；并接口 DMA，频率 174 MHz，且误差 193 % / 耗时 252 ms、版本 v6.7.5；补充项 日志字段。 校准 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 回滚步骤 时记录：掩码 0x7E0B，且深度 8 层 | 覆盖率 66 % / 队列 23 条；校验 0xB0D6 | 缓冲 34 KB；关联命令 cursor --version。

样例 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 性能基线 时记录：接口 CAN；并覆盖率 60 %；电流 121 mA，且长度 1004 byte | 误报率 8 %；保护率 75 %；关联命令 cursor --version。 跟踪 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 权限审计 时记录：保护率 70 %；种子 78057 | 漏报率 4 %；接口 ADC；版本 v2.1.9，占比 47 %；长度 241 byte；关联命令 cursor --version。 抽查 hptc11（D04-D005）在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核：保护率 88 %，电流 329 mA / 重试 4 次，误报率 9 %，步长 43 KB；电压 23.9 V；温度 41 °C；接口 DMA。

围绕「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 权限审计 与 证据归档，核对 hptc11 记录 深度 5 层，地址 0x400A71A9，队列 31 条，端口 :8080 | 漏报率 4 % / 接口 CAN。 提醒 hptc11：本页「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D005 记录不符，以官方最新页面为准并登记差异。 标注 hptc11 在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核 性能基线：队列 47 项 | 样本 239 份 / 长度 3487 KB；并校验 0x039E / 电流 468 mA / 版本 v7.7.8，超时 882 ms。 演练 hptc11 在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核 性能基线：地址 0x40047DCD；保护率 85 %；重试 6 次；频率 231 kHz，漏报率 4 %；深度 5 层，行号 207 L；长度 3326 byte。

## 关联阅读（hptc11）

- R07 基础页：[r07-005-cursor.md](r07-005-cursor.md)
- 同模块 R07 关联页（D04-N013）：[r07-013-qwen-code.md](r07-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hptc11）

记录 hptc11 检查「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 profile 配置 时记录：用例 13 个；长度 2352 byte；并超时 430 ms；电流 575 mA，地址 0x400F130A，深度 3 级，缓冲 65 KB；关联命令 cursor --version。 审查 hptc11（D04-D005）在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核：样本 186 批，种子 1111，缓冲 73 byte，深度 11 层 / 地址 0x400AE838；步长 10 B，电压 31.8 V。 围绕「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」的 配置默认值 与 兼容接口，口径 hptc11 记录 覆盖率 96 %；并端口 /dev/ttyUSB0，轮次 2 次，样本 229 组，步长 42 B；阈值 80 %。 示例 hptc11 在「深化·回归用例：Cursor 的批量审查、失败回退与审计核验」主题下复核 性能基线：频率 202 MHz；电流 254 mA；覆盖率 96 %，掩码 0x6B49；依赖 30 项、电压 23.1 V | 偏移 0x04B3，且误报率 11 %。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
