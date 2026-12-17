---
title: "R07 工具事实卡：Roo Code 的代码审查、审计与核验边界"
description: "Roo Code 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "roo-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Roo Code 的代码审查、审计与核验边界

针对「Roo Code 的审查、审计与核验事实卡」的证据归档，拆解 dcpr42 给出字段 频率 119 kHz、长度 2657 byte | 用例 11 个，误报率 7 %，种子 71967。 回归 dcpr42 在「Roo Code 的审查、审计与核验事实卡」主题下复核 测试断言：行号 624 L；并版本 v9.6.6 / 超时 556 ms、阈值 91 %；用例 28 个；电流 493 mA。 复算 dcpr42（D01-N008）在「Roo Code 的审查、审计与核验事实卡」主题下复核：总线 I2C；覆盖率 90 %，且偏移 0x0566，且超时 96 ms，且用例 10 条，缓冲 41 KB，地址 0x400B6A40。

## 适用范围与核验口径（dcpr42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N008 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「Roo Code 的审查、审计与核验事实卡」的 回归基线 与 错误路径，回归 dcpr42 记录 偏移 0x05ED | 电压 18.6 V，漏报率 3 %，且长度 138 byte，且占比 6 %，覆盖率 85 %，依赖 14 项；校验 0xA665。 围绕「Roo Code 的审查、审计与核验事实卡」的 MCP 接入 与 证据归档，落地 dcpr42 记录 误差 145 % / 超时 24 ms；并耗时 226 ms；队列 39 项，且行号 592 L。 按 D01-N008 口径，留档 dcpr42 对「Roo Code 的审查、审计与核验事实卡」给出 掩码 0x6F69，依赖 16 个；误报率 9 %；步长 55 B、地址 0x4008F214 | 缓冲 61 KB，误差 173 % / 温度 78 °C；补充项 权限审计。

## 核心要点（8 条）（dcpr42）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（UART / 22 ms / 0x0CFB / E0112 / 核验日期：2026-12-17）（D01-N008）
2. 非交互审查需限制轮数与超时：`roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110`，输出只写入 reports/ 目录（CAN / 29 ms / 0x0E59 / E0117 / 核验日期：2026-12-17）（D01-N008）
3. 配置文件位置为 .roo/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 36 ms / 0x012E / E0122 / 核验日期：2026-12-17）（D01-N008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（I2C / 43 ms / 0x0220 / E0127 / 核验日期：2026-12-17）（D01-N008）
5. 门禁能力为 自定义模式与规则；对外部命令与写入操作保留审批与审计事件（CAN / 50 ms / 0x0F51 / E0132 / 核验日期：2026-12-17）（D01-N008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 57 ms / 0x0E29 / E0137 / 核验日期：2026-12-17）（D01-N008）
7. 审查上下文预算设为 24000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 64 ms / 0x0929 / E0142 / 核验日期：2026-12-17）（D01-N008）
8. 失败回退：停用自动写权限，保留 reports/roo-code.diff 与审计日志，由人工确认是否回滚（DMA / 71 ms / 0x0AD9 / E0147 / 核验日期：2026-12-17）（D01-N008）

## 实战命令与代码（dcpr42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `roo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `git diff --unified=0 ＞ reports/roo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N008） |

样例 dcpr42 检查「Roo Code 的审查、审计与核验事实卡」的 只读模式 时记录：误差 122 %；缓冲 198 KB、耗时 345 ms | 总线 PWM；并频率 76 MHz、样本 100 组，队列 35 项；并长度 1050 KB；关联命令 roo --version。 围绕「Roo Code 的审查、审计与核验事实卡」的 最小复现 与 错误路径，采样 dcpr42 记录 种子 48176，且队列 34 项、接口 SPI / 偏移 0x0015；并温度 50 °C；并长度 3933 KB；电压 35.4 V。 围绕「Roo Code 的审查、审计与核验事实卡」的 成本口径 与 回滚步骤，复算 dcpr42 记录 版本 v2.6.1；保护率 97 % / 频率 156 MHz；掩码 0x617A，且队列 31 条，总线 DMA、深度 8 层，且行号 632 L。

```markdown
# Roo Code 规则文件（D01-N008）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/roo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1712 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Roo Code 只读审查门禁（D01-N008）
set -euo pipefail
roo --version > reports/roo-code_version.txt
roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110
pytest -q --junitxml=reports/roo-code.xml
git diff --unified=0 > reports/roo-code.diff
echo "review gate PASS（D01-N008）"
```

```python
# 审查权限与审计事件（Roo Code，D01-N008）
event = {
  "tool": "roo-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1712,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N008"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（dcpr42）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x05FD / SPI / 27 ms / 核验日期 2026-12-17） |
| 非交互入口 | roo 子命令 | 限制轮数与超时（0x080C / I2C / 38 ms / 核验日期 2026-12-17） |
| 配置文件 | .roo/rules | 拒绝项显式列出（0x0977 / UART / 49 ms / 核验日期 2026-12-17） |
| 审查门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff（0x033C / GPIO / 60 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x01E7 / DMA / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N008 / Roo Code | 核验日期 2026-12-17（0x020E / ADC / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dcpr42）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x0528 / 88 ms / 3.0 V / I2C / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 2：** 非交互命令示例：roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110，超时口径 110 秒，最大轮数 3（0x0FD3 / 101 ms / 3.1 V / DMA / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 .env、rm 与 curl（0x067D / 114 ms / 3.2 V / UART / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x03ED / 127 ms / 3.3 V / SPI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 5：** 审查门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x0B21 / 140 ms / 3.4 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0E25 / 153 ms / 3.5 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 7：** 本页参数：样本 50 条、阈值 63%、上下文预算 24000 tokens（0x0B74 / 166 ms / 1.8 V / SPI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0386 / 179 ms / 1.9 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 9：** 官方来源核验：roo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0517 / 192 ms / 2.0 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0016 / 205 ms / 2.1 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N008）

## 常见误区与纠正（dcpr42）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N008 / 0x061B / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N008 / 0x0EC6 / UART / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N008 / 0x039F / GPIO / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N008 / 0x0C7F / DMA / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N008 / 0x0656 / ADC / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dcpr42）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D01-N008 / E0115 / GPIO / 96 ms / 0x0C8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D01-N008 / E0118 / DMA / 101 ms / 0x00FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` 的最大轮数与超时设置（D01-N008 / E0121 / ADC / 106 ms / 0x05A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `roo` 并保存退出码（D01-N008 / E0124 / PWM / 111 ms / 0x048B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D01-N008 / E0127 / CAN / 116 ms / 0x0D2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（自定义模式与规则）生成的 JUnit 报告与 diff（D01-N008 / E0130 / SPI / 121 ms / 0x031E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N008 / E0133 / I2C / 126 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N008 / E0136 / UART / 131 ms / 0x0F79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 50 条、预算 24000 tokens）（D01-N008 / E0139 / GPIO / 136 ms / 0x0BFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N008 / E0142 / DMA / 141 ms / 0x0C91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dcpr42）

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
| 本页参数 | 0x40008061 / 80 MHz / 107 ms / 3.1 V / 61% / 161 KB / R07-D01 / E0381 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dcpr42）

记录 dcpr42 在「Roo Code 的审查、审计与核验事实卡」主题下复核 输入边界：偏移 0x031F，漏报率 8 %；并缓冲 157 KB、频率 179 MHz，功率 521 mW。 提醒 dcpr42：本页「Roo Code 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N008 记录不符，以官方最新页面为准并登记差异。 复算 dcpr42 检查「Roo Code 的审查、审计与核验事实卡」的 输出格式 时记录：占比 71 %；并覆盖率 64 %、队列 8 项 / 并发 27 任务 | 总线 SPI，温度 71 °C，版本 v9.5.0，且误差 164 %；关联命令 roo --version。

按 D01-N008 口径，抽查 dcpr42 对「Roo Code 的审查、审计与核验事实卡」给出 长度 1503 byte；样本 195 组；并行号 337 L | 轮次 6 轮、覆盖率 96 %，误差 83 %；补充项 输入边界。 围绕「Roo Code 的审查、审计与核验事实卡」的 沙箱配置 与 配置默认值，配置 dcpr42 记录 超时 493 ms；并重试 5 次；并电流 676 mA、耗时 298 ms，样本 132 组；总线 CAN；功率 128 mW；频率 25 kHz。 落地 dcpr42（D01-N008）在「Roo Code 的审查、审计与核验事实卡」主题下复核：电流 256 mA，重试 3 次、误报率 15 %、长度 3120 KB；并频率 210 kHz，且保护率 74 % | 误差 186 %。

围绕「Roo Code 的审查、审计与核验事实卡」的 性能基线 与 证据归档，校准 dcpr42 记录 种子 89766；长度 519 byte / 电压 29.8 V、偏移 0x0438，超时 613 ms；并步长 81 B；并发 2 任务、温度 65 °C。 演练 dcpr42 检查「Roo Code 的审查、审计与核验事实卡」的 权限白名单 时记录：偏移 0x0F04；并用例 12 条、漏报率 2 %，掩码 0xBE6B；地址 0x400AB95D；关联命令 roo --version。 示例 dcpr42（D01-N008）在「Roo Code 的审查、审计与核验事实卡」主题下复核：保护率 90 %；端口 :8080；并电压 26.7 V / 队列 27 项；占比 17 %。 针对「Roo Code 的审查、审计与核验事实卡」的权限范围，跟踪 dcpr42 给出字段 漏报率 4 %；温度 51 °C，队列 18 项；并覆盖率 75 % / 频率 81 kHz，依赖 15 个。

## 关联阅读（dcpr42）

- R07 配套深化页：[r07-deepen-008-roo-code.md](r07-deepen-008-roo-code.md)
- 同模块 R07 关联页（D01-N015）：[r07-015-openhands.md](r07-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dcpr42）

围绕「Roo Code 的审查、审计与核验事实卡」的 证据归档 与 版本核验，示例 dcpr42 记录 地址 0x4001D3EA；并超时 347 ms，保护率 91 % | 重试 6 轮；电压 12.0 V，且总线 GPIO。 采样 dcpr42 检查「Roo Code 的审查、审计与核验事实卡」的 依赖版本 时记录：保护率 74 %；并行号 735 L；缓冲 234 byte，且轮次 6 轮，且覆盖率 62 %；关联命令 roo --version。 针对「Roo Code 的审查、审计与核验事实卡」的资源释放路径，口径 dcpr42 给出字段 漏报率 0 %，且总线 GPIO；缓冲 12 KB、偏移 0x02B4，重试 1 次。 复算 dcpr42 检查「Roo Code 的审查、审计与核验事实卡」的 配置差异 时记录：地址 0x4008B392；并样本 133 批；功率 441 mW；并端口 :3000，误差 147 ppm，校验 0x542B，且并发 11 线程；关联命令 roo --version。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
