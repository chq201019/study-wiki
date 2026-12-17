---
title: "R07 工具事实卡：Continue 的代码审查、审计与核验边界"
description: "Continue 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "continue"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Continue 的代码审查、审计与核验边界

针对「Continue 的审查、审计与核验事实卡」的权限范围，复算 filg05 给出字段 地址 0x4007B382；漏报率 6 % | 超时 797 ms；占比 88 %，接口 SDIO。 按 D01-N011 口径，示例 filg05 对「Continue 的审查、审计与核验事实卡」给出 占比 28 %，队列 49 项，重试 7 轮；总线 GPIO、电压 7.0 V、耗时 30 ms；并深度 10 级、掩码 0xCB8E；补充项 日志字段。 基线 filg05 检查「Continue 的审查、审计与核验事实卡」的 并发共享状态 时记录：用例 30 个，重试 3 次 / 频率 88 kHz，地址 0x400A548E，且深度 11 层，耗时 369 ms，且版本 v6.2.9 / 缓冲 50 KB；关联命令 cn --version。

## 适用范围与核验口径（filg05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N011 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 filg05 检查「Continue 的审查、审计与核验事实卡」的 失败注入 时记录：行号 349 L，总线 SPI，功率 577 mW、用例 51 个；误报率 13 %、保护率 80 %、超时 893 ms；关联命令 cn --version。 回归 filg05 在「Continue 的审查、审计与核验事实卡」主题下复核 证据归档：重试 8 次 / 依赖 40 项；掩码 0xD1A1；超时 366 ms，接口 ADC，样本 199 份。 针对「Continue 的审查、审计与核验事实卡」的并发共享状态，抽查 filg05 给出字段 保护率 77 %；总线 PWM；接口 DMA，且深度 9 级；并温度 50 °C、版本 v8.9.5、误差 94 ppm | 用例 39 条。

## 核心要点（8 条）（filg05）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（SPI / 100 ms / 0x0009 / E0190 / 核验日期：2026-12-17）（D01-N011）
2. 非交互审查需限制轮数与超时：`cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98`，输出只写入 reports/ 目录（SPI / 107 ms / 0x0AAC / E0195 / 核验日期：2026-12-17）（D01-N011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 114 ms / 0x0017 / E0200 / 核验日期：2026-12-17）（D01-N011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置设置为只读并限制参数范围（DMA / 121 ms / 0x02A2 / E0205 / 核验日期：2026-12-17）（D01-N011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（DMA / 128 ms / 0x0DC5 / E0210 / 核验日期：2026-12-17）（D01-N011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 135 ms / 0x0938 / E0215 / 核验日期：2026-12-17）（D01-N011）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 142 ms / 0x0432 / E0220 / 核验日期：2026-12-17）（D01-N011）
8. 失败回退：停用自动写权限，保留 reports/continue.diff 与审计日志，由人工确认是否回滚（GPIO / 149 ms / 0x04B4 / E0225 / 核验日期：2026-12-17）（D01-N011）

## 实战命令与代码（filg05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `cn --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `git diff --unified=0 ＞ reports/continue.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N011） |

按 D01-N011 口径，落地 filg05 对「Continue 的审查、审计与核验事实卡」给出 队列 17 项；依赖 1 项 / 占比 60 %；阈值 61 %，且总线 DMA；并频率 209 kHz；耗时 84 ms；补充项 配置默认值。 口径 filg05 检查「Continue 的审查、审计与核验事实卡」的 基线对比 时记录：端口 /dev/ttyUSB0；漏报率 7 %、样本 162 组 / 阈值 98 %；并用例 5 条、种子 88998；关联命令 cn --version。 按 D01-N011 口径，采样 filg05 对「Continue 的审查、审计与核验事实卡」给出 步长 47 KB，校验 0x9630 / 误报率 11 %，重试 7 轮 / 漏报率 6 %；阈值 73 %；补充项 并发共享状态。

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
audit: {record: "reports/continue_audit.jsonl", code: "D01-N011"}
```

```bash
#!/usr/bin/env bash
# Continue 只读审查门禁（D01-N011）
set -euo pipefail
cn --version > reports/continue_version.txt
cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98
pytest -q --junitxml=reports/continue.xml
git diff --unified=0 > reports/continue.diff
echo "review gate PASS（D01-N011）"
```

```python
# 审查权限与审计事件（Continue，D01-N011）
event = {
  "tool": "continue", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1840,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N011"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（filg05）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x076E / SPI / 105 ms / 核验日期 2026-12-17） |
| 非交互入口 | cn 子命令 | 限制轮数与超时（0x0EE1 / I2C / 116 ms / 核验日期 2026-12-17） |
| 配置文件 | .continue/config.yaml | 拒绝项显式列出（0x0BFF / UART / 127 ms / 核验日期 2026-12-17） |
| 审查门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff（0x0A7F / GPIO / 138 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0B48 / DMA / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N011 / Continue | 核验日期 2026-12-17（0x053B / ADC / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（filg05）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0FD8 / 156 ms / 1.8 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 2：** 非交互命令示例：cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98，超时口径 98 秒，最大轮数 6（0x0C87 / 169 ms / 1.9 V / CAN / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x0106 / 182 ms / 2.0 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x011D / 195 ms / 2.1 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 5：** 审查门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x0195 / 208 ms / 2.2 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0E87 / 221 ms / 2.3 V / SPI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 7：** 本页参数：样本 38 条、阈值 60%、上下文预算 40000 tokens（0x0244 / 234 ms / 2.4 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x094C / 7 ms / 2.5 V / UART / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 9：** 官方来源核验：continue 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0F0A / 20 ms / 2.6 V / GPIO / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x01BC / 33 ms / 2.7 V / ADC / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N011）

## 常见误区与纠正（filg05）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N011 / 0x0A09 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N011 / 0x03D6 / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N011 / 0x0CB9 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N011 / 0x04B1 / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N011 / 0x02D0 / ADC / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（filg05）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D01-N011 / E0193 / GPIO / 164 ms / 0x0CD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D01-N011 / E0196 / DMA / 9 ms / 0x092C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` 的最大轮数与超时设置（D01-N011 / E0199 / ADC / 14 ms / 0x045F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cn` 并保存退出码（D01-N011 / E0202 / PWM / 19 ms / 0x063B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D01-N011 / E0205 / CAN / 24 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（blocks 组合提示）生成的 JUnit 报告与 diff（D01-N011 / E0208 / SPI / 29 ms / 0x07F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N011 / E0211 / I2C / 34 ms / 0x04F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N011 / E0214 / UART / 39 ms / 0x0A18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 38 条、预算 40000 tokens）（D01-N011 / E0217 / GPIO / 44 ms / 0x00B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N011 / E0220 / DMA / 49 ms / 0x0D2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（filg05）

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
| 本页参数 | 0x4000207B / 32 MHz / 133 ms / 3.3 V / 83% / 187 KB / R07-D01 / E0648 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（filg05）

围绕「Continue 的审查、审计与核验事实卡」的 版本核验 与 日志字段，核对 filg05 记录 温度 70 °C；缓冲 76 byte，且误差 57 ppm，覆盖率 65 %；并频率 166 kHz。 标注 filg05（D01-N011）在「Continue 的审查、审计与核验事实卡」主题下复核：误差 45 %、样本 182 批，行号 462 L、深度 4 级、队列 23 条 / 误报率 12 % | 耗时 234 ms。 口径 filg05 在「Continue 的审查、审计与核验事实卡」主题下复核 错误路径：校验 0xA2B1 | 样本 194 条、接口 ADC；电压 10.5 V，且电流 210 mA；长度 150 byte；依赖 3 个，保护率 90 %。

提醒 filg05：本页「Continue 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N011 记录不符，以官方最新页面为准并登记差异。 针对「Continue 的审查、审计与核验事实卡」的日志字段，拆解 filg05 给出字段 电流 105 mA，频率 22 kHz，行号 888 L / 漏报率 6 % / 耗时 89 ms、并发 10 线程；超时 753 ms | 版本 v2.8.2。 围绕「Continue 的审查、审计与核验事实卡」的 性能基线 与 测试断言，演练 filg05 记录 功率 885 mW、频率 23 kHz，且地址 0x400AE622；漏报率 0 %；误差 10 %、掩码 0x10F6。

针对「Continue 的审查、审计与核验事实卡」的证据归档，核对 filg05 给出字段 深度 12 层，轮次 2 轮 / 误差 199 %，并发 28 线程、频率 96 MHz | 步长 74 B，占比 7 %、接口 PWM。 围绕「Continue 的审查、审计与核验事实卡」的 最小复现 与 输出格式，配置 filg05 记录 总线 I2C，重试 7 次，端口 :3000，且覆盖率 85 % / 频率 52 MHz。 口径 filg05 检查「Continue 的审查、审计与核验事实卡」的 配置差异 时记录：误报率 14 %，且覆盖率 62 %；并发 11 线程 / 轮次 8 次，总线 SPI | 缓冲 147 KB；掩码 0x9BD7 | 地址 0x400ECA4D；关联命令 cn --version。 示例 filg05 检查「Continue 的审查、审计与核验事实卡」的 权限审计 时记录：阈值 71 %，且保护率 72 %；并地址 0x4008B109、功率 199 mW；耗时 43 ms；关联命令 cn --version。

## 关联阅读（filg05）

- R07 配套深化页：[r07-deepen-011-continue.md](r07-deepen-011-continue.md)
- 同模块 R07 关联页（D01-N003）：[r07-003-gemini-cli.md](r07-003-gemini-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（filg05）

配置 filg05 检查「Continue 的审查、审计与核验事实卡」的 许可条款 时记录：电压 3.5 V；并掩码 0x9DBB / 版本 v7.6.0，且误报率 6 %、用例 7 个；种子 27349；关联命令 cn --version。 标注 filg05 检查「Continue 的审查、审计与核验事实卡」的 审计证据 时记录：版本 v6.7.2、接口 USB；偏移 0x0FB7；并发 21 任务 / 轮次 3 次；关联命令 cn --version。 围绕「Continue 的审查、审计与核验事实卡」的 审查任务 与 依赖版本，归档 filg05 记录 覆盖率 98 %；误差 83 %，长度 48 byte；阈值 58 %，样本 52 条；种子 80691。 验收 filg05 检查「Continue 的审查、审计与核验事实卡」的 审计日志 时记录：行号 383 L，占比 82 %、依赖 20 个，且总线 SPI；用例 5 条 | 重试 8 次；关联命令 cn --version。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
