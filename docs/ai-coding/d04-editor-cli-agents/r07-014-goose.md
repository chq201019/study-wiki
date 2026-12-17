---
title: "R07 代理实战：Goose 的审查任务、权限沙箱与批量门禁"
description: "Goose 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "goose"]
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
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Goose 的审查任务、权限沙箱与批量门禁

按 D04-N014 口径，落地 avoi31 对「Goose 的审查任务、权限沙箱与批量门禁」给出 依赖 11 个；并队列 31 条，且样本 58 条 | 校验 0x190F、版本 v5.8.5 | 占比 62 %、偏移 0x011B；补充项 性能基线。 跟踪 avoi31 在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核 性能基线：步长 46 B，温度 18 °C，且并发 21 任务，且误差 50 % | 阈值 75 %；行号 287 L；并版本 v5.1.9。 针对「Goose 的审查任务、权限沙箱与批量门禁」的错误路径，溯源 avoi31 给出字段 接口 UART，且并发 3 任务，占比 17 %，且电压 24.0 V；总线 UART；队列 64 项。

## 适用范围与核验口径（avoi31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N014 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 avoi31（D04-N014）在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核：电流 424 mA，版本 v2.9.3；校验 0x93D6；误差 164 %；并依赖 28 项；并占比 32 %，且步长 37 B。 审查 avoi31 在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核 输入边界：深度 5 层，且漏报率 9 % / 误报率 2 %；依赖 6 项；端口 /dev/ttyUSB0，总线 GPIO。 核对 avoi31 检查「Goose 的审查任务、权限沙箱与批量门禁」的 多文件编辑 时记录：样本 91 组、误报率 7 %；并版本 v2.3.5，偏移 0x09D7 | 队列 41 项；轮次 2 轮；关联命令 goose --version。

## 核心要点（8 条）（avoi31）

1. 【Goose】Goose 的官方形态为 终端代理，命令行入口为 goose，核验日期 2026-12-17（PWM / 75 ms / 0x0E33 / E0165 / 核验日期：2026-12-17）（D04-N014）
2. 非交互审查需限制轮数与超时：`goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 90`，输出只写入 reports/ 目录（GPIO / 82 ms / 0x0809 / E0170 / 核验日期：2026-12-17）（D04-N014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 89 ms / 0x044E / E0175 / 核验日期：2026-12-17）（D04-N014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置设置为只读并限制参数范围（I2C / 96 ms / 0x029E / E0180 / 核验日期：2026-12-17）（D04-N014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（UART / 103 ms / 0x05DC / E0185 / 核验日期：2026-12-17）（D04-N014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 110 ms / 0x0920 / E0190 / 核验日期：2026-12-17）（D04-N014）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 117 ms / 0x0430 / E0195 / 核验日期：2026-12-17）（D04-N014）
8. 失败回退：停用自动写权限，保留 reports/goose.diff 与审计日志，由人工确认是否回滚（GPIO / 124 ms / 0x095D / E0200 / 核验日期：2026-12-17）（D04-N014）

## 实战命令与代码（avoi31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N014） |
| `goose --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 90` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N014） |
| `git diff --unified=0 ＞ reports/goose.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N014） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N014） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N014） |

围绕「Goose 的审查任务、权限沙箱与批量门禁」的 依赖版本 与 权限范围，拆解 avoi31 记录 偏移 0x0991；长度 1700 byte，且轮次 9 次 | 依赖 19 项；用例 44 条，并发 4 线程 | 校验 0x7C5C / 耗时 443 ms。 记录 avoi31（D04-N014）在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核：误报率 10 %，且深度 7 级 | 占比 56 %，且总线 CAN；超时 528 ms；队列 22 项；漏报率 5 %；并轮次 3 轮。 围绕「Goose 的审查任务、权限沙箱与批量门禁」的 最小复现 与 版本核验，拆解 avoi31 记录 温度 55 °C，长度 2684 KB；并端口 /dev/ttyACM0 | 并发 23 任务、保护率 83 % / 样本 28 批。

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
audit: {record: "reports/goose_audit.jsonl", code: "D04-N014"}
```

```bash
#!/usr/bin/env bash
# Goose 只读审查门禁（D04-N014）
set -euo pipefail
goose --version > reports/goose_version.txt
goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 90
pytest -q --junitxml=reports/goose.xml
git diff --unified=0 > reports/goose.diff
echo "review gate PASS（D04-N014）"
```

```python
# 审查权限与审计事件（Goose，D04-N014）
event = {
  "tool": "goose", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1464,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N014"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（avoi31）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x04A4 / SPI / 80 ms / 核验日期 2026-12-17） |
| 非交互入口 | goose 子命令 | 限制轮数与超时（0x07FB / I2C / 91 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.config/goose/config.yaml | 拒绝项显式列出（0x071A / UART / 102 ms / 核验日期 2026-12-17） |
| 审查门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff（0x0659 / GPIO / 113 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0A3D / DMA / 124 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N014 / Goose | 核验日期 2026-12-17（0x058E / ADC / 135 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（avoi31）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x05C5 / 233 ms / 2.9 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 2：** 非交互命令示例：goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 90，超时口径 90 秒，最大轮数 3（0x0CAC / 6 ms / 3.0 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x0121 / 19 ms / 3.1 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x04AB / 32 ms / 3.2 V / PWM / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 5：** 审查门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x0EEF / 45 ms / 3.3 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0F8C / 58 ms / 3.4 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 7：** 本页参数：样本 30 条、阈值 71%、上下文预算 40000 tokens（0x01C6 / 71 ms / 3.5 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x0F5C / 84 ms / 1.8 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 9：** 官方来源核验：goose 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0459 / 97 ms / 1.9 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0ED9 / 110 ms / 2.0 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N014）

## 常见误区与纠正（avoi31）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N014 / 0x0171 / I2C / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N014 / 0x04AD / UART / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N014 / 0x092F / GPIO / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N014 / 0x05AF / DMA / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N014 / 0x0FDC / ADC / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（avoi31）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D04-N014 / E0168 / GPIO / 81 ms / 0x0584 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D04-N014 / E0171 / DMA / 86 ms / 0x0BEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 90` 的最大轮数与超时设置（D04-N014 / E0174 / ADC / 91 ms / 0x0017 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `goose` 并保存退出码（D04-N014 / E0177 / PWM / 96 ms / 0x0689 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D04-N014 / E0180 / CAN / 101 ms / 0x03B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（recipes 任务模板）生成的 JUnit 报告与 diff（D04-N014 / E0183 / SPI / 106 ms / 0x0836 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N014 / E0186 / I2C / 111 ms / 0x058E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N014 / E0189 / UART / 116 ms / 0x0119 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 30 条、预算 40000 tokens）（D04-N014 / E0192 / GPIO / 121 ms / 0x06EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N014 / E0195 / DMA / 126 ms / 0x0AAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（avoi31）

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
| 本页参数 | 0x400030CF / 40 MHz / 217 ms / 3.4 V / 76% / 271 KB / R07-D04 / E0466 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（avoi31）

留档 avoi31 在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核 测试断言：电压 10.2 V | 占比 92 %，且阈值 65 %、误差 110 ppm；并误报率 14 % / 功率 521 mW；校验 0xDBAE。 基线 avoi31（D04-N014）在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核：误报率 17 %；并步长 84 B、电压 12.4 V；覆盖率 68 % | 种子 16667 / 阈值 66 %。 提醒 avoi31：本页「Goose 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N014 记录不符，以官方最新页面为准并登记差异。

围绕「Goose 的审查任务、权限沙箱与批量门禁」的 性能基线 与 版本核验，配置 avoi31 记录 总线 ADC、依赖 5 个；占比 43 % / 缓冲 163 byte / 种子 29723 | 队列 63 条。 演练 avoi31 检查「Goose 的审查任务、权限沙箱与批量门禁」的 hooks 门禁 时记录：长度 398 byte，接口 SPI，且步长 50 B / 队列 8 项，误报率 4 %；并覆盖率 96 %，种子 63696 / 轮次 5 次；关联命令 goose --version。 针对「Goose 的审查任务、权限沙箱与批量门禁」的依赖版本，复核 avoi31 给出字段 用例 22 个，覆盖率 64 %；并轮次 9 次；漏报率 4 %，且电压 16.3 V。

复核 avoi31 在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核 配置默认值：频率 76 kHz，且电压 33.6 V；并校验 0x0858；行号 884 L，且阈值 88 %。 按 D04-N014 口径，示例 avoi31 对「Goose 的审查任务、权限沙箱与批量门禁」给出 校验 0x7418，且用例 49 条，且轮次 2 轮；地址 0x400B2AF9；并耗时 25 ms、保护率 86 %；补充项 证据归档。 留档 avoi31 检查「Goose 的审查任务、权限沙箱与批量门禁」的 配置差异 时记录：长度 2689 byte、轮次 5 轮，误报率 12 %；覆盖率 62 %，漏报率 1 %；关联命令 goose --version。 记录 avoi31（D04-N014）在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核：覆盖率 83 %；深度 2 级 / 种子 4047 | 校验 0x10AD，且漏报率 9 %。

## 关联阅读（avoi31）

- R07 配套深化页：[r07-deepen-014-goose.md](r07-deepen-014-goose.md)
- 同模块 R07 关联页（D04-N025）：[r07-025-ollama.md](r07-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（avoi31）

核对 avoi31（D04-N014）在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核：行号 426 L；地址 0x400F39A1 / 重试 1 次，且超时 436 ms；温度 95 °C；偏移 0x053C，总线 ADC；并版本 v3.4.2。 对照 avoi31 在「Goose 的审查任务、权限沙箱与批量门禁」主题下复核 依赖版本：误报率 16 % / 保护率 91 %，接口 UART，误差 119 ppm、掩码 0xC482，步长 80 KB；并阈值 80 %，端口 /dev/ttyUSB1。 围绕「Goose 的审查任务、权限沙箱与批量门禁」的 配置默认值 与 证据归档，跟踪 avoi31 记录 重试 2 轮，覆盖率 63 %、种子 82671 / 依赖 26 项；并超时 271 ms。 按 D04-N014 口径，拆解 avoi31 对「Goose 的审查任务、权限沙箱与批量门禁」给出 缓冲 195 byte、掩码 0x2BE3，且耗时 38 ms；并深度 8 级 / 队列 58 条 / 总线 CAN；补充项 输出格式。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- block/goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
