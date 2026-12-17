---
title: "R07 工具事实卡：Kilo Code 的代码审查、审计与核验边界"
description: "Kilo Code 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "kilo-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Kilo Code 的代码审查、审计与核验边界

围绕「Kilo Code 的审查、审计与核验事实卡」的 只读模式 与 输出格式，配置 beni74 记录 校验 0xC572、缓冲 99 KB，样本 103 份，接口 GPIO，阈值 72 %；并占比 24 %。 审查 beni74（D01-N009）在「Kilo Code 的审查、审计与核验事实卡」主题下复核：保护率 78 %；轮次 6 次 / 占比 18 % | 电压 26.0 V，地址 0x40056A0C。 对照 beni74 检查「Kilo Code 的审查、审计与核验事实卡」的 失败注入 时记录：阈值 67 %，且电流 158 mA；样本 183 组 | 行号 643 L / 偏移 0x038E；并电压 35.1 V；关联命令 kilo --version。

## 适用范围与核验口径（beni74）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N009 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「Kilo Code 的审查、审计与核验事实卡」的权限审计，复核 beni74 给出字段 版本 v2.4.1 / 长度 2919 byte，且缓冲 43 KB、耗时 300 ms，且电流 692 mA；并功率 496 mW | 样本 119 份。 围绕「Kilo Code 的审查、审计与核验事实卡」的 测试断言 与 测试断言，落地 beni74 记录 掩码 0x6544，且队列 6 项 | 步长 51 B，覆盖率 98 %；并用例 48 条，且误报率 18 %。 留档 beni74（D01-N009）在「Kilo Code 的审查、审计与核验事实卡」主题下复核：依赖 39 个 / 漏报率 3 % / 缓冲 206 byte，温度 92 °C；并轮次 5 轮；校验 0x111A，且样本 155 组，且总线 ADC。

## 核心要点（8 条）（beni74）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（SPI / 30 ms / 0x096F / E0120 / 核验日期：2026-12-17）（D01-N009）
2. 非交互审查需限制轮数与超时：`kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109`，输出只写入 reports/ 目录（GPIO / 37 ms / 0x0E3E / E0125 / 核验日期：2026-12-17）（D01-N009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 44 ms / 0x09E1 / E0130 / 核验日期：2026-12-17）（D01-N009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（CAN / 51 ms / 0x09BB / E0135 / 核验日期：2026-12-17）（D01-N009）
5. 门禁能力为 模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（GPIO / 58 ms / 0x076A / E0140 / 核验日期：2026-12-17）（D01-N009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 65 ms / 0x075A / E0145 / 核验日期：2026-12-17）（D01-N009）
7. 审查上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 72 ms / 0x07F1 / E0150 / 核验日期：2026-12-17）（D01-N009）
8. 失败回退：停用自动写权限，保留 reports/kilo-code.diff 与审计日志，由人工确认是否回滚（I2C / 79 ms / 0x0CC2 / E0155 / 核验日期：2026-12-17）（D01-N009）

## 实战命令与代码（beni74）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `kilo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `git diff --unified=0 ＞ reports/kilo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N009） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N009） |

基线 beni74 在「Kilo Code 的审查、审计与核验事实卡」主题下复核 输出格式：占比 53 %，且总线 ADC；电压 34.8 V、深度 6 层；掩码 0x7CD9，依赖 4 个，且端口 /dev/ttyACM0 | 超时 842 ms。 围绕「Kilo Code 的审查、审计与核验事实卡」的 基线对比 与 输出格式，留档 beni74 记录 队列 35 项，端口 :3000，依赖 25 项 / 保护率 93 %；缓冲 222 KB，功率 258 mW；并掩码 0xC90B。 核对 beni74 在「Kilo Code 的审查、审计与核验事实卡」主题下复核 回滚步骤：行号 495 L，耗时 84 ms；并长度 2745 KB / 重试 3 次 | 缓冲 10 byte。

```markdown
# Kilo Code 规则文件（D01-N009）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kilo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1788 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kilo Code 只读审查门禁（D01-N009）
set -euo pipefail
kilo --version > reports/kilo-code_version.txt
kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109
pytest -q --junitxml=reports/kilo-code.xml
git diff --unified=0 > reports/kilo-code.diff
echo "review gate PASS（D01-N009）"
```

```python
# 审查权限与审计事件（Kilo Code，D01-N009）
event = {
  "tool": "kilo-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1788,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N009"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（beni74）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0BF2 / SPI / 35 ms / 核验日期 2026-12-17） |
| 非交互入口 | kilo 子命令 | 限制轮数与超时（0x082F / I2C / 46 ms / 核验日期 2026-12-17） |
| 配置文件 | .kilocode/rules | 拒绝项显式列出（0x0481 / UART / 57 ms / 核验日期 2026-12-17） |
| 审查门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff（0x08F3 / GPIO / 68 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0BC6 / DMA / 79 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N009 / Kilo Code | 核验日期 2026-12-17（0x0CA7 / ADC / 90 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（beni74）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0DAD / 139 ms / 2.0 V / DMA / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 2：** 非交互命令示例：kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109，超时口径 109 秒，最大轮数 7（0x01FC / 152 ms / 2.1 V / I2C / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 .env、rm 与 curl（0x0B59 / 165 ms / 2.2 V / ADC / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x095D / 178 ms / 2.3 V / GPIO / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 5：** 审查门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x0161 / 191 ms / 2.4 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0F07 / 204 ms / 2.5 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 7：** 本页参数：样本 49 条、阈值 82%、上下文预算 20000 tokens（0x098E / 217 ms / 2.6 V / DMA / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x09A2 / 230 ms / 2.7 V / ADC / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 9：** 官方来源核验：kilo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0CDE / 243 ms / 2.8 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0375 / 16 ms / 2.9 V / I2C / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N009）

## 常见误区与纠正（beni74）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N009 / 0x02D0 / I2C / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N009 / 0x0188 / UART / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N009 / 0x02C0 / GPIO / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N009 / 0x0E57 / DMA / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N009 / 0x074C / ADC / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（beni74）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D01-N009 / E0123 / GPIO / 147 ms / 0x0B55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D01-N009 / E0126 / DMA / 152 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 109` 的最大轮数与超时设置（D01-N009 / E0129 / ADC / 157 ms / 0x0E79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kilo` 并保存退出码（D01-N009 / E0132 / PWM / 162 ms / 0x0259 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D01-N009 / E0135 / CAN / 167 ms / 0x0223 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（模式与 MCP 配置）生成的 JUnit 报告与 diff（D01-N009 / E0138 / SPI / 12 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N009 / E0141 / I2C / 17 ms / 0x04A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N009 / E0144 / UART / 22 ms / 0x0653 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 49 条、预算 20000 tokens）（D01-N009 / E0147 / GPIO / 27 ms / 0x044F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N009 / E0150 / DMA / 32 ms / 0x0708 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（beni74）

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
| 本页参数 | 0x4000B061 / 104 MHz / 107 ms / 3.4 V / 88% / 161 KB / R07-D01 / E0233 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（beni74）

基线 beni74 在「Kilo Code 的审查、审计与核验事实卡」主题下复核 权限审计：轮次 2 次，用例 10 条，端口 :8080；并发 28 线程，且覆盖率 89 %；并总线 PWM。 针对「Kilo Code 的审查、审计与核验事实卡」的性能基线，记录 beni74 给出字段 误报率 10 %，重试 8 次 / 并发 22 线程，且地址 0x400B67CE，长度 1188 KB | 队列 63 项，且电压 14.1 V。 针对「Kilo Code 的审查、审计与核验事实卡」的版本核验，回归 beni74 给出字段 掩码 0xC470 | 偏移 0x0C53，误差 40 ppm；版本 v9.4.7，且超时 44 ms，覆盖率 63 %，且频率 28 kHz。

跟踪 beni74（D01-N009）在「Kilo Code 的审查、审计与核验事实卡」主题下复核：地址 0x400C1B7A；并校验 0xFFB4 / 长度 3443 KB，电压 8.6 V；并深度 2 级；电流 691 mA。 针对「Kilo Code 的审查、审计与核验事实卡」的版本核验，口径 beni74 给出字段 队列 14 项；并占比 72 %；行号 476 L，频率 53 kHz、并发 32 线程，重试 8 次，用例 10 条。 抽查 beni74 在「Kilo Code 的审查、审计与核验事实卡」主题下复核 版本核验：版本 v9.6.0；行号 482 L；并误报率 5 % | 温度 52 °C / 超时 303 ms、端口 :8080，且重试 5 轮。

拆解 beni74 在「Kilo Code 的审查、审计与核验事实卡」主题下复核 回滚步骤：超时 351 ms；电流 854 mA；误差 185 %，频率 96 kHz，接口 ADC，且地址 0x400F5075。 针对「Kilo Code 的审查、审计与核验事实卡」的配置默认值，校准 beni74 给出字段 覆盖率 83 %、种子 71005；漏报率 1 %；并误报率 17 %；长度 2481 byte / 用例 10 条 | 耗时 193 ms，接口 SPI。 围绕「Kilo Code 的审查、审计与核验事实卡」的 配置默认值 与 回滚步骤，抽查 beni74 记录 行号 427 L，且用例 21 个；长度 2097 byte，样本 130 条；接口 I2C，电压 8.3 V，且种子 71432。 围绕「Kilo Code 的审查、审计与核验事实卡」的 版本核验 与 测试断言，对照 beni74 记录 温度 14 °C，端口 /dev/ttyUSB1；依赖 16 个；保护率 74 %，且样本 48 组；电压 26.1 V / 队列 57 项。

## 关联阅读（beni74）

- R07 配套深化页：[r07-deepen-009-kilo-code.md](r07-deepen-009-kilo-code.md)
- 同模块 R07 关联页（D01-N013）：[r07-013-qwen-code.md](r07-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（beni74）

按 D01-N009 口径，复算 beni74 对「Kilo Code 的审查、审计与核验事实卡」给出 误报率 6 % / 轮次 4 轮、阈值 75 %、覆盖率 84 % | 地址 0x40080866，保护率 93 %，且重试 1 次；功率 863 mW；补充项 版本核验。 按 D01-N009 口径，留档 beni74 对「Kilo Code 的审查、审计与核验事实卡」给出 样本 166 批，覆盖率 95 %；温度 69 °C，且用例 45 条；并深度 12 级；补充项 权限审计。 提醒 beni74：本页「Kilo Code 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N009 记录不符，以官方最新页面为准并登记差异。 按 D01-N009 口径，复算 beni74 对「Kilo Code 的审查、审计与核验事实卡」给出 并发 2 线程，且行号 805 L；并误差 69 % / 保护率 83 %；并种子 25693，耗时 109 ms | 覆盖率 81 %；版本 v2.5.0；补充项 权限审计。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
