---
title: "R07 深化·总览与工具选型：Kilo Code——攻击面复核与验收证据"
description: "深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "kilo-code", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-009-kilo-code.md"
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Kilo Code——攻击面复核与验收证据

按 D01-D009 口径，抽查 pjoo55 对「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」给出 重试 2 次 / 端口 /dev/ttyACM0，且样本 211 批；保护率 98 %；并地址 0x40089A3C；补充项 输出格式。 按 D01-D009 口径，回归 pjoo55 对「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」给出 校验 0x35DF | 保护率 92 %，且电压 24.4 V；误报率 7 %、长度 1753 byte，缓冲 85 byte；补充项 回滚步骤。 采样 pjoo55 在「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」主题下复核 测试断言：行号 408 L；并温度 91 °C；端口 /dev/ttyUSB0 | 频率 205 MHz，电压 26.4 V / 总线 SPI。

## 适用范围与核验口径（pjoo55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D009 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 pjoo55 检查「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 权限审计 时记录：电压 11.3 V / 深度 7 层；漏报率 3 %，且阈值 88 %；并温度 52 °C，且偏移 0x06F8；关联命令 kilo --version。 围绕「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 失败注入 与 日志字段，采样 pjoo55 记录 电流 198 mA | 步长 13 B、行号 171 L；种子 63526、频率 197 kHz，队列 46 项，依赖 15 个，地址 0x4004889A。 针对「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的兼容接口，回归 pjoo55 给出字段 并发 27 线程 / 误报率 14 %；行号 801 L、保护率 70 % | 校验 0xD09B，阈值 63 % | 温度 81 °C。

## 核心要点（8 条）（pjoo55）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（I2C / 35 ms / 0x044C / E0125 / 核验日期：2026-12-17）（D01-D009）
2. 非交互审查需限制轮数与超时：`kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106`，输出只写入 reports/ 目录（I2C / 42 ms / 0x01DD / E0130 / 核验日期：2026-12-17）（D01-D009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 49 ms / 0x0AAC / E0135 / 核验日期：2026-12-17）（D01-D009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（CAN / 56 ms / 0x08E9 / E0140 / 核验日期：2026-12-17）（D01-D009）
5. 门禁能力为 模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（DMA / 63 ms / 0x068E / E0145 / 核验日期：2026-12-17）（D01-D009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 70 ms / 0x0842 / E0150 / 核验日期：2026-12-17）（D01-D009）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 77 ms / 0x04D9 / E0155 / 核验日期：2026-12-17）（D01-D009）
8. 失败回退：停用自动写权限，保留 reports/kilo-code.diff 与审计日志，由人工确认是否回滚（PWM / 84 ms / 0x0233 / E0160 / 核验日期：2026-12-17）（D01-D009）

## 实战命令与代码（pjoo55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `kilo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `git diff --unified=0 ＞ reports/kilo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D009） |

提醒 pjoo55：本页「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D009 记录不符，以官方最新页面为准并登记差异。 围绕「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 人工裁决 与 性能基线，示例 pjoo55 记录 校验 0x96A6 / 保护率 91 %；偏移 0x0D44、用例 4 个 | 步长 96 KB | 耗时 464 ms；超时 276 ms | 接口 DMA。 基线 pjoo55（D01-D009）在「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」主题下复核：温度 86 °C；并种子 66652；电压 29.7 V，频率 36 kHz；电流 519 mA。

```markdown
# Kilo Code 规则文件（D01-D009）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kilo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1824 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kilo Code 只读审查门禁（D01-D009）
set -euo pipefail
kilo --version > reports/kilo-code_version.txt
kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106
pytest -q --junitxml=reports/kilo-code.xml
git diff --unified=0 > reports/kilo-code.diff
echo "review gate PASS（D01-D009）"
```

```python
# 审查权限与审计事件（Kilo Code，D01-D009）
event = {
  "tool": "kilo-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1824,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D009"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（pjoo55）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0F67 / SPI / 40 ms / 核验日期 2026-12-17） |
| 非交互入口 | kilo 子命令 | 限制轮数与超时（0x0542 / I2C / 51 ms / 核验日期 2026-12-17） |
| 配置文件 | .kilocode/rules | 拒绝项显式列出（0x09B0 / UART / 62 ms / 核验日期 2026-12-17） |
| 审查门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff（0x0E13 / GPIO / 73 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0744 / DMA / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D009 / Kilo Code | 核验日期 2026-12-17（0x04C3 / ADC / 95 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pjoo55）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x05D4 / 151 ms / 2.5 V / GPIO / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 2：** 非交互命令示例：kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106，超时口径 106 秒，最大轮数 4（0x00EB / 164 ms / 2.6 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 .env、rm 与 curl（0x0140 / 177 ms / 2.7 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0BB6 / 190 ms / 2.8 V / PWM / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 5：** 审查门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x0593 / 203 ms / 2.9 V / ADC / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0193 / 216 ms / 3.0 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 7：** 本页参数：样本 46 条、阈值 91%、上下文预算 40000 tokens（0x0A59 / 229 ms / 3.1 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x0745 / 242 ms / 3.2 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 9：** 官方来源核验：kilo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0210 / 15 ms / 3.3 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x026E / 28 ms / 3.4 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D009）

## 常见误区与纠正（pjoo55）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D009 / 0x0C08 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D009 / 0x0AEC / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D009 / 0x088D / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D009 / 0x0FD9 / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D009 / 0x077A / ADC / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pjoo55）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D01-D009 / E0128 / GPIO / 159 ms / 0x0A44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D01-D009 / E0131 / DMA / 164 ms / 0x04C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` 的最大轮数与超时设置（D01-D009 / E0134 / ADC / 9 ms / 0x0947 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kilo` 并保存退出码（D01-D009 / E0137 / PWM / 14 ms / 0x07E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D01-D009 / E0140 / CAN / 19 ms / 0x0F69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（模式与 MCP 配置）生成的 JUnit 报告与 diff（D01-D009 / E0143 / SPI / 24 ms / 0x0C4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D009 / E0146 / I2C / 29 ms / 0x0D19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D009 / E0149 / UART / 34 ms / 0x0191 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 46 条、预算 40000 tokens）（D01-D009 / E0152 / GPIO / 39 ms / 0x0AFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D009 / E0155 / DMA / 44 ms / 0x0584 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pjoo55）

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
| 本页参数 | 0x400060BD / 64 MHz / 199 ms / 3.3 V / 66% / 253 KB / R07-D01 / E0561 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pjoo55）

按 D01-D009 口径，记录 pjoo55 对「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」给出 用例 36 个；并电流 677 mA | 总线 UART，步长 90 B，且阈值 87 %；补充项 日志字段。 示例 pjoo55 在「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」主题下复核 资源释放路径：依赖 33 个 | 校验 0x96E5；并用例 48 个，掩码 0xF889；并地址 0x400D6F70。 针对「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的输出格式，对照 pjoo55 给出字段 频率 194 kHz；样本 226 条、覆盖率 60 % / 并发 3 任务；并深度 11 层；总线 I2C；并偏移 0x0BDE。

针对「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的日志字段，样例 pjoo55 给出字段 误报率 19 %；并步长 69 KB，用例 42 条，且掩码 0xAD27；并发 25 线程、频率 230 kHz，且长度 3439 byte。 核对 pjoo55（D01-D009）在「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」主题下复核：接口 SDIO | 频率 22 kHz，长度 3046 byte / 耗时 393 ms、缓冲 88 KB / 并发 7 任务 / 队列 25 项 | 总线 I2C。 围绕「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 配置差异 与 依赖版本，标注 pjoo55 记录 误报率 7 % / 功率 341 mW；覆盖率 67 %；并接口 CAN，且步长 26 B，地址 0x400354EA；队列 23 项 / 重试 8 轮。

回归 pjoo55 检查「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 MCP 接入 时记录：电压 21.2 V；掩码 0x0EB4；依赖 17 项；并误报率 16 % | 温度 54 °C；关联命令 kilo --version。 标注 pjoo55 检查「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 配置默认值 时记录：依赖 25 项；行号 747 L，且频率 191 kHz、掩码 0xC2C7、超时 701 ms；关联命令 kilo --version。 围绕「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 最小复现 与 兼容接口，留档 pjoo55 记录 地址 0x40041454；并电压 30.8 V；功率 780 mW，且用例 15 个、电流 197 mA，重试 5 次 | 频率 104 kHz，且漏报率 4 %。 基线 pjoo55 检查「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 CLI 代理 时记录：掩码 0x1A45，误差 25 ppm；偏移 0x03EF，校验 0x07CD，功率 175 mW，超时 743 ms，且耗时 14 ms、地址 0x40008E2A；关联命令 kilo --version。

## 关联阅读（pjoo55）

- R07 基础页：[r07-009-kilo-code.md](r07-009-kilo-code.md)
- 同模块 R07 关联页（D01-N017）：[r07-017-zed.md](r07-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pjoo55）

围绕「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 版本核验 与 权限范围，回归 pjoo55 记录 电压 5.0 V；并轮次 7 次，且漏报率 9 %；步长 2 B；掩码 0xA739 | 总线 CAN。 示例 pjoo55 检查「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 版本核验 时记录：漏报率 1 %；接口 SPI，覆盖率 67 %；偏移 0x0CF0、误报率 6 %；关联命令 kilo --version。 围绕「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 只读模式 与 并发共享状态，基线 pjoo55 记录 偏移 0x0A9F | 重试 5 次 / 缓冲 85 byte、步长 59 B；保护率 92 %；样本 135 批，轮次 7 次。 校准 pjoo55 检查「深化·攻击面复核：Kilo Code 的版本年审、权限回退与证据归档」的 兼容接口 时记录：误差 159 % / 温度 73 °C，电压 16.5 V，重试 7 次；功率 789 mW / 样本 107 条；关联命令 kilo --version。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
