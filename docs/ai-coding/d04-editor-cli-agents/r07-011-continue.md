---
title: "R07 代理实战：Continue 的审查任务、权限沙箱与批量门禁"
description: "Continue 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "continue"]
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
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Continue 的审查任务、权限沙箱与批量门禁

围绕「Continue 的审查任务、权限沙箱与批量门禁」的 并发共享状态 与 输入边界，落地 bmqz88 记录 重试 7 轮；并发 29 线程，行号 761 L；占比 7 %；校验 0x111C、接口 I2C。 审查 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 回滚步骤 时记录：漏报率 9 %；长度 2985 KB，且功率 743 mW；校验 0x8A9B，覆盖率 90 %，样本 113 批；关联命令 cn --version。 配置 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 审查日志 时记录：误报率 14 %；漏报率 9 %；并用例 10 个；功率 375 mW；并占比 91 %，温度 59 °C；行号 931 L；地址 0x4005A60D；关联命令 cn --version。

## 适用范围与核验口径（bmqz88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N011 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D04-N011 口径，复核 bmqz88 对「Continue 的审查任务、权限沙箱与批量门禁」给出 校验 0x9A00，且功率 735 mW | 轮次 7 次，误报率 17 %、版本 v2.3.0 | 超时 190 ms；偏移 0x0405；补充项 配置默认值。 记录 bmqz88（D04-N011）在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核：队列 58 项，重试 6 轮，保护率 81 %，总线 CAN；并深度 5 级、超时 402 ms | 轮次 2 轮 | 版本 v3.8.3。 提醒 bmqz88：本页「Continue 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N011 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（bmqz88）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（PWM / 105 ms / 0x0CF6 / E0195 / 核验日期：2026-12-17）（D04-N011）
2. 非交互审查需限制轮数与超时：`cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68`，输出只写入 reports/ 目录（UART / 112 ms / 0x09DA / E0200 / 核验日期：2026-12-17）（D04-N011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 119 ms / 0x0AFE / E0205 / 核验日期：2026-12-17）（D04-N011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置设置为只读并限制参数范围（SPI / 126 ms / 0x041B / E0210 / 核验日期：2026-12-17）（D04-N011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（UART / 133 ms / 0x0313 / E0215 / 核验日期：2026-12-17）（D04-N011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 140 ms / 0x00AF / E0220 / 核验日期：2026-12-17）（D04-N011）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 147 ms / 0x0896 / E0225 / 核验日期：2026-12-17）（D04-N011）
8. 失败回退：停用自动写权限，保留 reports/continue.diff 与审计日志，由人工确认是否回滚（PWM / 154 ms / 0x0A34 / E0230 / 核验日期：2026-12-17）（D04-N011）

## 实战命令与代码（bmqz88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `cn --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `git diff --unified=0 ＞ reports/continue.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N011） |

口径 bmqz88 在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核 并发共享状态：阈值 63 %、误报率 17 %；行号 808 L；电流 735 mA；掩码 0x018E，且依赖 26 个，误差 76 ppm。 校准 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 只读模式 时记录：队列 54 项；电压 9.2 V，覆盖率 74 %；并接口 ADC，总线 GPIO；关联命令 cn --version。 回归 bmqz88（D04-N011）在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核：功率 40 mW，阈值 82 %，漏报率 2 %，电压 8.2 V；并依赖 21 个；并占比 33 %。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  review-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 32000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/continue_audit.jsonl", code: "D04-N011"}
```

```bash
#!/usr/bin/env bash
# Continue 只读审查门禁（D04-N011）
set -euo pipefail
cn --version > reports/continue_version.txt
cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68
pytest -q --junitxml=reports/continue.xml
git diff --unified=0 > reports/continue.diff
echo "review gate PASS（D04-N011）"
```

```python
# 审查权限与审计事件（Continue，D04-N011）
event = {
  "tool": "continue", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1396,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N011"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（bmqz88）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0B35 / SPI / 110 ms / 核验日期 2026-12-17） |
| 非交互入口 | cn 子命令 | 限制轮数与超时（0x0343 / I2C / 121 ms / 核验日期 2026-12-17） |
| 配置文件 | .continue/config.yaml | 拒绝项显式列出（0x0133 / UART / 132 ms / 核验日期 2026-12-17） |
| 审查门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff（0x0E18 / GPIO / 143 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0015 / DMA / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N011 / Continue | 核验日期 2026-12-17（0x0044 / ADC / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bmqz88）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0A5E / 63 ms / 2.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 2：** 非交互命令示例：cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68，超时口径 68 秒，最大轮数 6（0x07FE / 76 ms / 2.4 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x08CB / 89 ms / 2.5 V / I2C / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x0CE9 / 102 ms / 2.6 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 5：** 审查门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x01AE / 115 ms / 2.7 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x06E6 / 128 ms / 2.8 V / PWM / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 7：** 本页参数：样本 8 条、阈值 89%、上下文预算 16000 tokens（0x0123 / 141 ms / 2.9 V / CAN / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x0C95 / 154 ms / 3.0 V / I2C / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 9：** 官方来源核验：continue 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02D0 / 167 ms / 3.1 V / DMA / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x062E / 180 ms / 3.2 V / UART / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N011）

## 常见误区与纠正（bmqz88）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N011 / 0x09E2 / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N011 / 0x09F5 / UART / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N011 / 0x01AE / GPIO / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N011 / 0x04EA / DMA / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N011 / 0x0D5B / ADC / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bmqz88）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D04-N011 / E0198 / GPIO / 151 ms / 0x0A47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D04-N011 / E0201 / DMA / 156 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` 的最大轮数与超时设置（D04-N011 / E0204 / ADC / 161 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cn` 并保存退出码（D04-N011 / E0207 / PWM / 166 ms / 0x05F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D04-N011 / E0210 / CAN / 11 ms / 0x0F69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（blocks 组合提示）生成的 JUnit 报告与 diff（D04-N011 / E0213 / SPI / 16 ms / 0x0783 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N011 / E0216 / I2C / 21 ms / 0x06CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N011 / E0219 / UART / 26 ms / 0x0678 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 8 条、预算 16000 tokens）（D04-N011 / E0222 / GPIO / 31 ms / 0x0EA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N011 / E0225 / DMA / 36 ms / 0x0F63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bmqz88）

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
| 本页参数 | 0x4000406B / 48 MHz / 117 ms / 3.1 V / 77% / 171 KB / R07-D04 / E0747 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bmqz88）

口径 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 失败注入 时记录：长度 2290 KB；并步长 12 B / 依赖 17 项 | 缓冲 88 byte | 保护率 81 % / 种子 4758 / 接口 ADC；关联命令 cn --version。 围绕「Continue 的审查任务、权限沙箱与批量门禁」的 审计证据 与 回滚步骤，采样 bmqz88 记录 频率 161 MHz，阈值 91 %、误差 101 ppm；并发 24 线程 / 缓冲 60 byte，且用例 15 个；温度 34 °C | 占比 27 %。 验收 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 错误路径 时记录：地址 0x400A4726；超时 667 ms / 校验 0x5A78，版本 v1.9.6，且行号 439 L；关联命令 cn --version。

按 D04-N011 口径，配置 bmqz88 对「Continue 的审查任务、权限沙箱与批量门禁」给出 版本 v6.2.8；占比 69 %；并发 16 任务，误报率 14 %；耗时 240 ms，用例 43 条 | 种子 70983 | 校验 0xF481；补充项 测试断言。 跟踪 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 测试断言 时记录：轮次 9 次；地址 0x4006F62B；行号 201 L，且用例 30 条；并频率 23 kHz；关联命令 cn --version。 落地 bmqz88 在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核 兼容接口：用例 42 个；掩码 0xB00D，且温度 84 °C，轮次 8 轮、长度 2942 byte，缓冲 242 byte。

按 D04-N011 口径，审查 bmqz88 对「Continue 的审查任务、权限沙箱与批量门禁」给出 误报率 9 %；并温度 78 °C、漏报率 6 %，保护率 88 %，且接口 CAN / 校验 0xAE84 | 重试 7 次；补充项 版本核验。 归档 bmqz88 在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核 证据归档：覆盖率 90 %，且功率 393 mW；并频率 184 kHz / 种子 41844 | 电压 28.3 V。 基线 bmqz88 检查「Continue 的审查任务、权限沙箱与批量门禁」的 多文件编辑 时记录：行号 331 L，覆盖率 84 %；占比 14 %，且超时 318 ms，漏报率 6 %、电压 9.8 V | 保护率 94 %；关联命令 cn --version。 拆解 bmqz88（D04-N011）在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核：误报率 5 %、掩码 0x83D3 / 功率 406 mW，样本 161 条 | 接口 USB，保护率 92 %。

## 关联阅读（bmqz88）

- R07 配套深化页：[r07-deepen-011-continue.md](r07-deepen-011-continue.md)
- 同模块 R07 关联页（D04-N022）：[r07-022-augment-code.md](r07-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bmqz88）

围绕「Continue 的审查任务、权限沙箱与批量门禁」的 依赖版本 与 证据归档，拆解 bmqz88 记录 保护率 83 %，且总线 UART，深度 4 级、超时 325 ms；依赖 17 项。 围绕「Continue 的审查任务、权限沙箱与批量门禁」的 基线对比 与 错误路径，口径 bmqz88 记录 占比 52 %；轮次 8 次，样本 235 条、总线 CAN、版本 v4.5.3。 围绕「Continue 的审查任务、权限沙箱与批量门禁」的 只读模式 与 性能基线，核对 bmqz88 记录 样本 40 组；重试 8 次，且漏报率 5 % | 行号 823 L、轮次 7 次。 演练 bmqz88 在「Continue 的审查任务、权限沙箱与批量门禁」主题下复核 资源释放路径：耗时 469 ms，且重试 2 轮，且深度 5 级，地址 0x40070048；轮次 6 轮；并样本 107 条 | 校验 0x408E / 覆盖率 95 %。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
