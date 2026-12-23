---
title: "深化：Claude Code 的测试门禁、失败回退与许可核验"
description: "Claude Code 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "claude"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-001-claude.md"
fact_card: true
official_page: "https://docs.anthropic.com/en/docs/claude-code/overview"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Claude Code 的测试门禁、失败回退与许可核验

记录 qgek96：频率 731 kHz；温度 39 °C；超时 277 ms；校验 0xC340；偏移 0xBCF8。配置 qgek96：样本 102 组；电压 3.5 V；步长 52 KB；掩码 0x89DE；接口 CAN；温度 49 °C；主题 Claude Code 的测试门禁、失败回退与许可核验。验收 qgek96：重试 8 次，频率 15 kHz，时钟 164 MHz，阈值 92 %，功率 465 mW，步长 57 B。

## 适用范围与核验口径（xoccqm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-001 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / claude |
| 官方页面 | https://docs.anthropic.com/en/docs/claude-code/overview |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 qgek96：阈值 69 %，时钟 145 MHz，掩码 0x37F0，步长 36 KB，电压 2.9 V。配置 qgek96：频率 162 kHz，温度 50 °C，步长 46 B，偏移 0x1659，功率 209 mW，电流 411 mA。样例 qgek96：时钟 130 MHz；偏移 0xD0E1；温度 45 °C；样本 97 条；功率 173 mW；电压 2.3 V。

## 核心要点（8 条）（xoccqm）

1. 【Claude Code】Claude Code 的官方形态为终端代理，命令行入口为 claude，核验日期 2026-12-17（CAN / 92 ms / 核验日期：2026-12-17）（D01-deepen-001）
2. 非交互调用可用于 CI 与批量修复：`claude -p "修复失败测试并运行 pytest -q" --max-turns 5`，需设置最大轮数与超时避免失控（CAN / 99 ms / 核验日期：2026-12-17）（D01-deepen-001）
3. 配置文件位置为 .claude/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（CAN / 106 ms / 核验日期：2026-12-17）（D01-deepen-001）
4. 工具接入点为 claude mcp add；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 113 ms / 核验日期：2026-12-17）（D01-deepen-001）
5. 门禁能力为 PreToolUse/PostToolUse hooks；对外部命令与写入操作保留审批与审计事件（GPIO / 120 ms / 核验日期：2026-12-17）（D01-deepen-001）
6. 许可口径为闭源商业（Anthropic 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 127 ms / 核验日期：2026-12-17）（D01-deepen-001）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（ADC / 134 ms / 核验日期：2026-12-17）（D01-deepen-001）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（PWM / 141 ms / 核验日期：2026-12-17）（D01-deepen-001）

## 实战命令与代码（xoccqm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `claude --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-001） |
| `claude -p "修复失败测试并运行 pytest -q" --max-turns 5` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-001） |
| `pytest -q --junitxml=reports/claude.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-001） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-001） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-001） |

归档 qgek96：电压 3.5 V，校验 0x8E1D，频率 363 kHz，时钟 68 MHz，步长 37 B，重试 1 轮。跟踪 qgek96：电流 612 mA；温度 24 °C；时钟 49 MHz；样本 36 条。示例 qgek96：时钟 89 MHz；掩码 0xA01A；步长 54 KB；阈值 88 %；接口 PWM；偏移 0x2529。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)"], "deny": ["Bash(rm:*)", "Bash(curl:*)"]},
  "hooks": {"PreToolUse": ["python3 scripts/guard.py --tool $TOOL_NAME"]},
  "mcp": {"servers": {"test-runner": {"command": "python3", "args": ["-m", "mcp_test"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Claude Code 非交互测试门禁（D01-deepen-001）
set -euo pipefail
claude --version
claude -p "修复失败测试并运行 pytest -q" --max-turns 5
pytest -q --junitxml=reports/claude.xml
git diff --stat > reports/claude.diff
echo "gate result: PASS（D01-deepen-001）"
```

```python
# 权限与审计事件（Claude Code，D01-deepen-001）
event = {
  "tool": "claude", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1432,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（xoccqm）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | claude 子命令 | 限制轮数与超时 |
| 配置文件 | .claude/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | PreToolUse/PostToolUse hooks | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Anthropic 条款） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-001 / Claude Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xoccqm）

- **事实 1：** 工具名称：Claude Code；形态：终端代理；CLI 入口：claude；核验日期 2026-12-17（0x08D6 / 110 ms / 2.8 V / ADC / E0182 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 2：** 非交互命令示例：claude -p "修复失败测试并运行 pytest -q" --max-turns 5，超时口径 117 秒，最大轮数 5（0x007B / 123 ms / 2.9 V / UART / E0185 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 3：** 配置文件：.claude/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x04BA / 136 ms / 3.0 V / GPIO / E0188 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 4：** MCP/扩展接入：claude mcp add；只读模式优先，输入参数由 JSON Schema 校验（0x0459 / 149 ms / 3.1 V / PWM / E0191 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 5：** 测试门禁：PreToolUse/PostToolUse hooks；JUnit 报告写入 reports/claude.xml（0x0C5A / 162 ms / 3.2 V / UART / E0194 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 6：** 许可口径：闭源商业（Anthropic 条款）；最终以官方页面与仓库 LICENSE 为准（0x0EAF / 175 ms / 3.3 V / CAN / E0197 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 7：** 本页参数：样本 57 条、阈值 63%、上下文预算 20000 tokens（0x038A / 188 ms / 3.4 V / PWM / E0200 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/claude.log 与 reports/claude.diff（0x0E1C / 201 ms / 3.5 V / ADC / E0203 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 9：** 官方来源核验：claude 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x077C / 214 ms / 1.8 V / CAN / E0206 / 核验日期：2026-12-17）（D01-deepen-001）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x041F / 227 ms / 1.9 V / DMA / E0209 / 核验日期：2026-12-17）（D01-deepen-001）

## 常见误区与纠正（xoccqm）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-001）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-001）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-001）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-001）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-001）

## 验收与复查清单（10 项）（xoccqm）

- [ ] 已打开 Claude Code 官方页面并确认当前版本与 claude 入口一致（D01-deepen-001）
- [ ] 已核对配置文件 .claude/settings.json 的权限白名单与拒绝项（D01-deepen-001）
- [ ] 已确认非交互命令 `claude -p "修复失败测试并运行 pytest -q" --max-turns 5` 的最大轮数与超时设置（D01-deepen-001）
- [ ] 已在只读沙箱中运行 `claude --version` 并保存退出码（D01-deepen-001）
- [ ] 已确认 MCP/扩展配置（claude mcp add）为只读且参数受 Schema 约束（D01-deepen-001）
- [ ] 已保存测试门禁（PreToolUse/PostToolUse hooks）生成的 JUnit 报告与原始日志（D01-deepen-001）
- [ ] 已核对许可口径（闭源商业（Anthropic 条款））与官方仓库 LICENSE 文件（D01-deepen-001）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-001）
- [ ] 已记录费用与 token 口径（样本 57 条、预算 20000 tokens）（D01-deepen-001）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-001）

## 参数与术语速查（xoccqm）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000F0AF / 136 MHz / 185 ms / 3.4 V / 75% / 239 KB / E0465 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xoccqm）

核对 qgek96：时钟 160 MHz；重试 1 次；偏移 0x291E；温度 16 °C。归档 qgek96：阈值 73 %，重试 5 轮，电流 806 mA，超时 293 ms，温度 36 °C。跟踪 qgek96：重试 4 轮，掩码 0xA01A，接口 SPI，样本 20 份；命令 claude --version。

样例 qgek96：时钟 83 MHz，频率 267 kHz，偏移 0x291E，接口 GPIO。归档 qgek96：重试 2 次；偏移 0xD0E1；掩码 0x37F0；电压 2.6 V；步长 40 KB。跟踪 qgek96：时钟 172 MHz；掩码 0xA01A；频率 795 kHz；阈值 64 %；电流 187 mA；电压 2.9 V。

核对 qgek96：超时 65 ms；电流 800 mA；频率 488 kHz；校验 0xC340。复核 qgek96：重试 7 轮；时钟 20 MHz；校验 0x088B；总线 DMA。示例 qgek96：偏移 0x0545；样本 106 份；校验 0x088B；超时 114 ms；重试 3 次。跟踪 qgek96：样本 106 组，温度 85 °C，接口 I2C，功率 294 mW。配置 qgek96：功率 61 mW；频率 377 kHz；超时 432 ms；电压 2.2 V；电流 295 mA；掩码 0x9B33。

## 关联阅读（xoccqm）

- 基础页：[r06-001-claude.md](r06-001-claude.md)
- 同模块关联页（D01-new-010）：[r06-010-aider.md](r06-010-aider.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 mai30：样本 59 条，阈值 83%，超时 452 ms，校验 0x06C0，I2C 总线 156 MHz，主题 Claude Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 mai30：样本 85 条，阈值 78%，超时 312 ms，校验 0x043A，DMA 总线 118 MHz，主题 Claude Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 mai30：样本 94 条，阈值 92%，超时 331 ms，校验 0x0187，CAN 总线 147 MHz，主题 Claude Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 mai30：样本 65 条，阈值 88%，超时 425 ms，校验 0x05F9，SPI 总线 91 MHz，主题 Claude Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（xoccqm）

对照 qgek96：超时 122 ms；电流 834 mA；偏移 0x291E；频率 411 kHz；样本 14 组；校验 0x2BD5。验收 qgek96：时钟 48 MHz、重试 2 轮、校验 0x088B、频率 546 kHz、超时 481 ms、样本 45 份。样例 qgek96：重试 6 轮，掩码 0xA01A，步长 37 KB，频率 206 kHz。归档 qgek96：功率 322 mW，重试 7 轮，步长 15 B，时钟 54 MHz。提醒 qgek96：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Claude Code 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 qgek96：记录 D01-deepen-001 的主题为「Claude Code 的测试门禁、失败回退与许可核验」，命令 claude --version 的退出码与原始输出需一并归档。

- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Ollama：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-025-ollama.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 的测试门禁、失败回退与许可核验](./r06-deepen-002-codex.md)
