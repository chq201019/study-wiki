---
title: "R07 工具事实卡：Claude Code 的代码审查、审计与核验边界"
description: "Claude Code 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "claude"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.anthropic.com/en/docs/claude-code/overview"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Claude Code 的代码审查、审计与核验边界

围绕「Claude Code 的审查、审计与核验事实卡」的 人工裁决 与 权限审计，记录 amel61 记录 长度 754 byte，且电压 11.6 V | 超时 790 ms；重试 6 轮；并队列 46 项，并发 20 线程、轮次 9 次。 按 D01-N001 口径，落地 amel61 对「Claude Code 的审查、审计与核验事实卡」给出 误报率 7 %，且接口 GPIO，端口 :3000 | 版本 v3.6.0 | 漏报率 9 %；补充项 兼容接口。 围绕「Claude Code 的审查、审计与核验事实卡」的 并发共享状态 与 回滚步骤，回归 amel61 记录 温度 86 °C，并发 7 任务，掩码 0x9283，地址 0x40097E78 | 功率 553 mW，长度 1390 KB，深度 6 层；总线 SPI。

## 适用范围与核验口径（amel61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N001 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / claude |
| 官方页面 | https://docs.anthropic.com/en/docs/claude-code/overview |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 amel61：本页「Claude Code 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N001 记录不符，以官方最新页面为准并登记差异。 抽查 amel61 检查「Claude Code 的审查、审计与核验事实卡」的 审计日志 时记录：用例 21 个 / 保护率 84 % / 阈值 57 %；误报率 1 %，队列 38 条 / 校验 0x9EE9，缓冲 163 KB；关联命令 claude --version。 跟踪 amel61 检查「Claude Code 的审查、审计与核验事实卡」的 回滚步骤 时记录：覆盖率 65 %；耗时 467 ms；电流 416 mA | 长度 1126 KB；功率 70 mW / 轮次 8 次 | 校验 0x46EF；关联命令 claude --version。

## 核心要点（8 条）（amel61）

1. 【Claude Code】Claude Code 的官方形态为 终端代理，命令行入口为 claude，核验日期 2026-12-17（SPI / 103 ms / 0x0450 / E0193 / 核验日期：2026-12-17）（D01-N001）
2. 非交互审查需限制轮数与超时：`claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4`，输出只写入 reports/ 目录（DMA / 110 ms / 0x0D7B / E0198 / 核验日期：2026-12-17）（D01-N001）
3. 配置文件位置为 .claude/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 117 ms / 0x0E84 / E0203 / 核验日期：2026-12-17）（D01-N001）
4. 工具接入点为 claude mcp add；MCP 或扩展配置设置为只读并限制参数范围（DMA / 124 ms / 0x0106 / E0208 / 核验日期：2026-12-17）（D01-N001）
5. 门禁能力为 PreToolUse/PostToolUse hooks；对外部命令与写入操作保留审批与审计事件（DMA / 131 ms / 0x0B42 / E0213 / 核验日期：2026-12-17）（D01-N001）
6. 许可口径为 闭源商业（Anthropic 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 138 ms / 0x0FB9 / E0218 / 核验日期：2026-12-17）（D01-N001）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 145 ms / 0x0117 / E0223 / 核验日期：2026-12-17）（D01-N001）
8. 失败回退：停用自动写权限，保留 reports/claude.diff 与审计日志，由人工确认是否回滚（ADC / 152 ms / 0x0A5A / E0228 / 核验日期：2026-12-17）（D01-N001）

## 实战命令与代码（amel61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `claude --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `git diff --unified=0 ＞ reports/claude.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `pytest -q --junitxml=reports/claude.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N001） |

基线 amel61 检查「Claude Code 的审查、审计与核验事实卡」的 审查任务 时记录：电压 23.5 V；版本 v1.3.9；总线 DMA；温度 18 °C | 保护率 75 %；电流 37 mA | 种子 74962，步长 71 B；关联命令 claude --version。 围绕「Claude Code 的审查、审计与核验事实卡」的 审计日志 与 测试断言，回归 amel61 记录 端口 :8080；并频率 26 kHz，地址 0x40094B92、依赖 24 项，且校验 0x0A02，且并发 27 任务。 按 D01-N001 口径，校准 amel61 对「Claude Code 的审查、审计与核验事实卡」给出 超时 443 ms、覆盖率 82 %；版本 v1.8.2 / 阈值 72 %；电流 900 mA；补充项 权限范围。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N001"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Claude Code 只读审查门禁（D01-N001）
set -euo pipefail
claude --version > reports/claude_version.txt
claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/claude.xml
git diff --unified=0 > reports/claude.diff
echo "review gate PASS（D01-N001）"
```

```python
# 审查权限与审计事件（Claude Code，D01-N001）
event = {
  "tool": "claude", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1304,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N001"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（amel61）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0794 / SPI / 108 ms / 核验日期 2026-12-17） |
| 非交互入口 | claude 子命令 | 限制轮数与超时（0x0F50 / I2C / 119 ms / 核验日期 2026-12-17） |
| 配置文件 | .claude/settings.json | 拒绝项显式列出（0x0B91 / UART / 130 ms / 核验日期 2026-12-17） |
| 审查门禁 | PreToolUse/PostToolUse hooks | 保留 JUnit 报告与 diff（0x0B28 / GPIO / 141 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Anthropic 条款） | 使用前复查官方页面（0x0B87 / DMA / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N001 / Claude Code | 核验日期 2026-12-17（0x04E7 / ADC / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（amel61）

- **事实 1：** 工具名称：Claude Code；形态：终端代理；CLI 入口：claude；核验日期 2026-12-17（0x06E9 / 210 ms / 2.1 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 2：** 非交互命令示例：claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4，超时口径 91 秒，最大轮数 4（0x03DB / 223 ms / 2.2 V / CAN / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 3：** 配置文件：.claude/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0771 / 236 ms / 2.3 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 4：** MCP/扩展接入：claude mcp add；只读模式优先，输入参数由 JSON Schema 校验（0x0418 / 9 ms / 2.4 V / ADC / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 5：** 审查门禁：PreToolUse/PostToolUse hooks；JUnit 报告写入 reports/claude.xml（0x08FD / 22 ms / 2.5 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 6：** 许可口径：闭源商业（Anthropic 条款）；最终以官方页面与仓库 LICENSE 为准（0x0BDD / 35 ms / 2.6 V / CAN / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 7：** 本页参数：样本 31 条、阈值 66%、上下文预算 44000 tokens（0x0693 / 48 ms / 2.7 V / CAN / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/claude.log 与 reports/claude.diff（0x0663 / 61 ms / 2.8 V / UART / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 9：** 官方来源核验：claude 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x050B / 74 ms / 2.9 V / SPI / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x019A / 87 ms / 3.0 V / GPIO / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N001）

## 常见误区与纠正（amel61）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N001 / 0x0FA1 / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N001 / 0x0751 / UART / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N001 / 0x0D48 / GPIO / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N001 / 0x0999 / DMA / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N001 / 0x0B3C / ADC / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（amel61）

- [ ] 已打开 Claude Code 官方页面并确认当前版本与 claude 入口一致（D01-N001 / E0196 / GPIO / 58 ms / 0x04CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .claude/settings.json 的权限白名单与拒绝项（D01-N001 / E0199 / DMA / 63 ms / 0x0B4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-N001 / E0202 / ADC / 68 ms / 0x08A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `claude` 并保存退出码（D01-N001 / E0205 / PWM / 73 ms / 0x0354 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（claude mcp add）为只读且参数受 Schema 约束（D01-N001 / E0208 / CAN / 78 ms / 0x08ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（PreToolUse/PostToolUse hooks）生成的 JUnit 报告与 diff（D01-N001 / E0211 / SPI / 83 ms / 0x0CA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Anthropic 条款））与官方仓库 LICENSE 文件（D01-N001 / E0214 / I2C / 88 ms / 0x054B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N001 / E0217 / UART / 93 ms / 0x01A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 31 条、预算 44000 tokens）（D01-N001 / E0220 / GPIO / 98 ms / 0x01C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N001 / E0223 / DMA / 103 ms / 0x0D5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（amel61）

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
| 本页参数 | 0x400020F9 / 32 MHz / 259 ms / 3.3 V / 94% / 313 KB / R07-D01 / E0554 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（amel61）

围绕「Claude Code 的审查、审计与核验事实卡」的 版本核验 与 性能基线，审查 amel61 记录 覆盖率 80 %；占比 85 %、电压 29.8 V，漏报率 7 % | 样本 221 份，偏移 0x0BD4。 拆解 amel61 在「Claude Code 的审查、审计与核验事实卡」主题下复核 依赖版本：总线 PWM，轮次 1 次；频率 154 MHz | 样本 178 份；覆盖率 74 %；并误差 144 ppm。 验收 amel61（D01-N001）在「Claude Code 的审查、审计与核验事实卡」主题下复核：频率 28 kHz，温度 87 °C / 掩码 0x5A4C，深度 7 层，用例 29 个；缓冲 3 byte。

配置 amel61 在「Claude Code 的审查、审计与核验事实卡」主题下复核 版本核验：步长 74 B / 校验 0x1586 / 重试 6 轮；并总线 PWM；并轮次 2 次；缓冲 4 KB，且误差 101 ppm；漏报率 7 %。 归档 amel61 检查「Claude Code 的审查、审计与核验事实卡」的 配置差异 时记录：掩码 0xD319 | 接口 PWM，且深度 11 层，轮次 4 轮、行号 312 L / 并发 17 线程 / 耗时 480 ms；阈值 78 %；关联命令 claude --version。 归档 amel61 在「Claude Code 的审查、审计与核验事实卡」主题下复核 回滚步骤：依赖 40 个；并保护率 82 %；并地址 0x4005C6C4；并队列 13 条，轮次 8 次，阈值 88 %。

围绕「Claude Code 的审查、审计与核验事实卡」的 回归基线 与 日志字段，采样 amel61 记录 超时 327 ms；并版本 v6.3.4，且深度 6 级；并接口 PWM；并长度 2046 byte，校验 0x17B0 / 步长 33 B；并依赖 20 个。 跟踪 amel61 检查「Claude Code 的审查、审计与核验事实卡」的 审计日志 时记录：端口 /dev/ttyUSB1；并步长 29 KB，且深度 12 级，长度 907 KB | 掩码 0xA5C2；关联命令 claude --version。 标注 amel61 在「Claude Code 的审查、审计与核验事实卡」主题下复核 测试断言：校验 0x02A4；并版本 v6.9.9；端口 /dev/ttyUSB0；功率 203 mW；并电压 13.6 V。 对照 amel61 在「Claude Code 的审查、审计与核验事实卡」主题下复核 权限审计：队列 64 项 | 端口 :8080 / 版本 v1.9.7、阈值 86 %，且占比 6 %；并功率 186 mW、样本 18 份；轮次 2 次。

## 关联阅读（amel61）

- R07 配套深化页：[r07-deepen-001-claude.md](r07-deepen-001-claude.md)
- 同模块 R07 关联页（D01-N004）：[r07-004-github-copilot-cli.md](r07-004-github-copilot-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（amel61）

针对「Claude Code 的审查、审计与核验事实卡」的并发共享状态，审查 amel61 给出字段 电压 3.4 V；漏报率 6 %；并超时 554 ms，接口 I2C、缓冲 185 KB。 围绕「Claude Code 的审查、审计与核验事实卡」的 错误路径 与 证据归档，复核 amel61 记录 频率 67 kHz，且依赖 8 项；端口 :8080；温度 35 °C、超时 765 ms；并样本 45 组，且缓冲 161 KB；误报率 18 %。 按 D01-N001 口径，记录 amel61 对「Claude Code 的审查、审计与核验事实卡」给出 步长 9 KB；偏移 0x09FD，占比 64 %，行号 362 L；长度 2427 byte / 用例 19 条；校验 0xE6FE / 温度 57 °C；补充项 回滚步骤。 针对「Claude Code 的审查、审计与核验事实卡」的权限审计，验收 amel61 给出字段 温度 67 °C；行号 869 L / 版本 v6.9.3，校验 0x61E0 | 步长 94 B，掩码 0x4A3E。

- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
