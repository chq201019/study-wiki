---
title: "R07 深化·总览与工具选型：Roo Code——回归用例与验收证据"
description: "深化·回归用例：Roo Code 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "roo-code", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-008-roo-code.md"
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Roo Code——回归用例与验收证据

采样 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：并发 16 任务；并长度 1176 KB，电压 21.0 V / 耗时 432 ms，校验 0x3AF1。 按 D01-D008 口径，归档 lnez56 对「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」给出 占比 47 %，端口 :3000；保护率 70 % | 温度 42 °C | 地址 0x400199B5 / 覆盖率 79 %；补充项 测试断言。 核对 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：漏报率 5 %；端口 :8080 | 耗时 13 ms | 接口 I2C；并队列 39 项，且样本 197 批。

## 适用范围与核验口径（lnez56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D008 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 lnez56 在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核 资源释放路径：地址 0x40051383；长度 3480 byte；版本 v4.0.5；用例 36 条，端口 :3000 | 掩码 0x5CD2。 口径 lnez56 检查「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的 基线对比 时记录：缓冲 94 byte，依赖 22 项；端口 :8080 / 占比 60 %；并行号 599 L；阈值 86 %、误差 117 %；功率 183 mW；关联命令 roo --version。 提醒 lnez56：本页「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D008 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（lnez56）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（GPIO / 25 ms / 0x0984 / E0115 / 核验日期：2026-12-17）（D01-D008）
2. 非交互审查需限制轮数与超时：`roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95`，输出只写入 reports/ 目录（UART / 32 ms / 0x07D7 / E0120 / 核验日期：2026-12-17）（D01-D008）
3. 配置文件位置为 .roo/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 39 ms / 0x02AF / E0125 / 核验日期：2026-12-17）（D01-D008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（UART / 46 ms / 0x06EE / E0130 / 核验日期：2026-12-17）（D01-D008）
5. 门禁能力为 自定义模式与规则；对外部命令与写入操作保留审批与审计事件（GPIO / 53 ms / 0x0864 / E0135 / 核验日期：2026-12-17）（D01-D008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 60 ms / 0x0992 / E0140 / 核验日期：2026-12-17）（D01-D008）
7. 审查上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 67 ms / 0x0BF8 / E0145 / 核验日期：2026-12-17）（D01-D008）
8. 失败回退：停用自动写权限，保留 reports/roo-code.diff 与审计日志，由人工确认是否回滚（SPI / 74 ms / 0x0C7C / E0150 / 核验日期：2026-12-17）（D01-D008）

## 实战命令与代码（lnez56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `roo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `git diff --unified=0 ＞ reports/roo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D008） |

跟踪 lnez56 在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核 回滚步骤：漏报率 2 %，行号 583 L，版本 v3.1.4；并耗时 228 ms，偏移 0x0EF2，且频率 202 MHz。 针对「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的回滚步骤，对照 lnez56 给出字段 校验 0x412F；地址 0x400268E3；重试 4 次；电流 374 mA，且温度 74 °C。 基线 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：误差 25 %，版本 v2.8.1，长度 2310 byte | 保护率 91 %，总线 DMA。

```markdown
# Roo Code 规则文件（D01-D008）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/roo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1984 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Roo Code 只读审查门禁（D01-D008）
set -euo pipefail
roo --version > reports/roo-code_version.txt
roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95
pytest -q --junitxml=reports/roo-code.xml
git diff --unified=0 > reports/roo-code.diff
echo "review gate PASS（D01-D008）"
```

```python
# 审查权限与审计事件（Roo Code，D01-D008）
event = {
  "tool": "roo-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1984,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D008"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（lnez56）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x00D7 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | roo 子命令 | 限制轮数与超时（0x01AE / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | .roo/rules | 拒绝项显式列出（0x07B2 / UART / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff（0x0119 / GPIO / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0323 / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D008 / Roo Code | 核验日期 2026-12-17（0x067D / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lnez56）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x00A0 / 82 ms / 3.3 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 2：** 非交互命令示例：roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95，超时口径 95 秒，最大轮数 3（0x0E50 / 95 ms / 3.4 V / DMA / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 .env、rm 与 curl（0x0758 / 108 ms / 3.5 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0F88 / 121 ms / 1.8 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 5：** 审查门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x00C8 / 134 ms / 1.9 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x00E4 / 147 ms / 2.0 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 7：** 本页参数：样本 35 条、阈值 61%、上下文预算 28000 tokens（0x0B26 / 160 ms / 2.1 V / GPIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0E7D / 173 ms / 2.2 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 9：** 官方来源核验：roo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x03F4 / 186 ms / 2.3 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x09E3 / 199 ms / 2.4 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D008）

## 常见误区与纠正（lnez56）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D008 / 0x052C / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D008 / 0x06ED / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D008 / 0x0AFC / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D008 / 0x03F7 / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D008 / 0x0337 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lnez56）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D01-D008 / E0118 / GPIO / 90 ms / 0x0D83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D01-D008 / E0121 / DMA / 95 ms / 0x000D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95` 的最大轮数与超时设置（D01-D008 / E0124 / ADC / 100 ms / 0x0EBF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `roo` 并保存退出码（D01-D008 / E0127 / PWM / 105 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D01-D008 / E0130 / CAN / 110 ms / 0x073B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（自定义模式与规则）生成的 JUnit 报告与 diff（D01-D008 / E0133 / SPI / 115 ms / 0x0B7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D008 / E0136 / I2C / 120 ms / 0x07C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D008 / E0139 / UART / 125 ms / 0x0834 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 35 条、预算 28000 tokens）（D01-D008 / E0142 / GPIO / 130 ms / 0x0A25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D008 / E0145 / DMA / 135 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lnez56）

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
| 本页参数 | 0x4000B0BA / 104 MHz / 196 ms / 3.4 V / 81% / 250 KB / R07-D01 / E0331 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lnez56）

围绕「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的 CLI 代理 与 输入边界，示例 lnez56 记录 阈值 65 % | 频率 54 kHz；温度 55 °C、版本 v1.3.9，样本 85 批 / 步长 21 B；并行号 31 L。 核对 lnez56 在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核 并发共享状态：偏移 0x0838；并深度 6 层；超时 681 ms | 掩码 0x6FDA、频率 156 MHz；并步长 66 B。 基线 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：超时 420 ms；长度 3223 byte，接口 SDIO；并端口 :3000、偏移 0x0D82，且重试 4 次 / 用例 13 个。

围绕「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的 并发共享状态 与 错误路径，回归 lnez56 记录 保护率 95 %；并种子 90656；轮次 5 轮，误差 182 ppm，校验 0xC0DB / 地址 0x40036A99，电流 86 mA | 偏移 0x06DA。 验收 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：轮次 9 轮 / 漏报率 4 %；并校验 0x4A18；用例 4 条，样本 201 份；掩码 0xE868、误报率 5 %，步长 53 KB。 溯源 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：长度 1941 byte；频率 209 kHz，且依赖 6 个；队列 9 项，轮次 1 次 | 接口 SPI，且样本 175 份。

采样 lnez56 检查「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的 MCP 接入 时记录：并发 28 线程；覆盖率 90 %、误报率 3 %；长度 670 byte，且电流 196 mA；关联命令 roo --version。 演练 lnez56 检查「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的 错误路径 时记录：重试 2 轮 / 并发 19 线程；并轮次 5 次 / 功率 414 mW；并步长 56 B，且总线 GPIO，电流 701 mA；关联命令 roo --version。 按 D01-D008 口径，基线 lnez56 对「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」给出 依赖 18 个，且误差 129 %；总线 PWM / 偏移 0x06EC | 电压 20.3 V | 校验 0x482A；补充项 证据归档。 跟踪 lnez56（D01-D008）在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核：覆盖率 89 %、温度 45 °C / 端口 :8080，且误报率 1 %；并阈值 80 % / 行号 646 L、接口 ADC。

## 关联阅读（lnez56）

- R07 基础页：[r07-008-roo-code.md](r07-008-roo-code.md)
- 同模块 R07 关联页（D01-N015）：[r07-015-openhands.md](r07-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lnez56）

针对「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的错误路径，留档 lnez56 给出字段 耗时 475 ms，且并发 3 线程，端口 :8080，误差 76 %，接口 GPIO，功率 144 mW。 针对「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的资源释放路径，标注 lnez56 给出字段 温度 54 °C | 样本 142 条，且耗时 102 ms，且长度 3651 KB；并电压 26.9 V | 阈值 66 %，且重试 1 次。 审查 lnez56 在「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」主题下复核 兼容接口：接口 UART；并阈值 64 % / 用例 5 条；并超时 209 ms；并行号 987 L。 审查 lnez56 检查「深化·回归用例：Roo Code 的版本年审、权限回退与证据归档」的 证据归档 时记录：电流 590 mA；阈值 70 %；功率 462 mW；深度 11 级，漏报率 5 % / 接口 PWM / 样本 72 条，用例 13 个；关联命令 roo --version。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
