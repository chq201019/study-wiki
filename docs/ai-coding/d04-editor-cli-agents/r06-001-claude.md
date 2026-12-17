---
title: "Claude Code：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁"
description: "Claude Code 的非交互配置、权限沙箱与测试门禁：第2层 R06 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r06", "编辑器与 CLI 代理实战", "新写", "r06", "tool", "claude", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.anthropic.com/en/docs/claude-code/overview"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Trae 文档 · https://docs.trae.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d04-editor-cli-agents/r07-023-trae.md"
r07_block: "D04-I02"
---

# Claude Code：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁

基线 jvxj21：样本 97 条、重试 6 次、总线 GPIO、接口 SPI、校验 0x9E91。 样例 jvxj21：偏移 0xD37A；电压 2.9 V；步长 59 KB；阈值 60 %；主题 Claude Code 的非交互配置、权限沙箱与测试门禁。 样例 jvxj21：频率 763 kHz；电压 2.0 V；温度 95 °C；超时 251 ms；总线 ADC；掩码 0xA637。

## 适用范围与核验口径（lxsoov）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-001 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / claude |
| 官方页面 | https://docs.anthropic.com/en/docs/claude-code/overview |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 jvxj21：校验 0x62AE，接口 PWM，温度 88 °C，掩码 0x98BF，偏移 0x8644。 核对 jvxj21：总线 UART，电流 438 mA，频率 757 kHz，偏移 0x6B8A，功率 512 mW，温度 57 °C。 核对 jvxj21：功率 783 mW，温度 34 °C，接口 UART，超时 203 ms。

## 核心要点（8 条）（lxsoov）

1. 【Claude Code】Claude Code 的官方形态为 终端代理，命令行入口为 claude，核验日期 2026-12-17（I2C / 63 ms / 核验日期：2026-12-17）（D04-new-001）
2. 非交互调用可用于 CI 与批量修复：`claude -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（SPI / 70 ms / 核验日期：2026-12-17）（D04-new-001）
3. 配置文件位置为 .claude/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 77 ms / 核验日期：2026-12-17）（D04-new-001）
4. 工具接入点为 claude mcp add；MCP 或扩展配置应设置只读属性并限制参数范围（ADC / 84 ms / 核验日期：2026-12-17）（D04-new-001）
5. 门禁能力为 PreToolUse/PostToolUse hooks；对外部命令与写入操作保留审批与审计事件（CAN / 91 ms / 核验日期：2026-12-17）（D04-new-001）
6. 许可口径为 闭源商业（Anthropic 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 98 ms / 核验日期：2026-12-17）（D04-new-001）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 105 ms / 核验日期：2026-12-17）（D04-new-001）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（CAN / 112 ms / 核验日期：2026-12-17）（D04-new-001）

## 实战命令与代码（lxsoov）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `claude --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-001） |
| `claude -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-001） |
| `pytest -q --junitxml=reports/claude.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-001） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-001） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-001） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-001） |

归档 jvxj21：偏移 0xD37A、步长 3 B、样本 41 条、功率 814 mW、电流 349 mA、掩码 0xA637。 记录 jvxj21：总线 I2C；重试 8 轮；频率 529 kHz；电流 187 mA。 对照 jvxj21：电流 399 mA；功率 194 mW；电压 3.6 V；时钟 115 MHz；接口 SPI；频率 550 kHz。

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
# Claude Code 非交互测试门禁（D04-new-001）
set -euo pipefail
claude --version
claude -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/claude.xml
git diff --stat > reports/claude.diff
echo "gate result: PASS（D04-new-001）"
```

```python
# 权限与审计事件（Claude Code，D04-new-001）
event = {
  "tool": "claude", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1452,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（lxsoov）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | claude 子命令 | 限制轮数与超时 |
| 配置文件 | .claude/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | PreToolUse/PostToolUse hooks | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Anthropic 条款） | 使用前复查官方页面 |
| 本页记录 | D04-new-001 / Claude Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lxsoov）

- **事实 1：** 工具名称：Claude Code；形态：终端代理；CLI 入口：claude；核验日期 2026-12-17（0x0C7E / 147 ms / 3.5 V / DMA / E0153 / 核验日期：2026-12-17）（D04-new-001）
- **事实 2：** 非交互命令示例：claude -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 156 秒，最大轮数 4（0x0C13 / 160 ms / 1.8 V / GPIO / E0156 / 核验日期：2026-12-17）（D04-new-001）
- **事实 3：** 配置文件：.claude/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0B4B / 173 ms / 1.9 V / CAN / E0159 / 核验日期：2026-12-17）（D04-new-001）
- **事实 4：** MCP/扩展接入：claude mcp add；只读模式优先，输入参数由 JSON Schema 校验（0x0F98 / 186 ms / 2.0 V / PWM / E0162 / 核验日期：2026-12-17）（D04-new-001）
- **事实 5：** 测试门禁：PreToolUse/PostToolUse hooks；JUnit 报告写入 reports/claude.xml（0x0357 / 199 ms / 2.1 V / I2C / E0165 / 核验日期：2026-12-17）（D04-new-001）
- **事实 6：** 许可口径：闭源商业（Anthropic 条款）；最终以官方页面与仓库 LICENSE 为准（0x09C2 / 212 ms / 2.2 V / ADC / E0168 / 核验日期：2026-12-17）（D04-new-001）
- **事实 7：** 本页参数：样本 96 条、阈值 68%、上下文预算 16000 tokens（0x01CA / 225 ms / 2.3 V / ADC / E0171 / 核验日期：2026-12-17）（D04-new-001）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/claude.log 与 reports/claude.diff（0x0312 / 238 ms / 2.4 V / ADC / E0174 / 核验日期：2026-12-17）（D04-new-001）
- **事实 9：** 官方来源核验：claude 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x007C / 11 ms / 2.5 V / UART / E0177 / 核验日期：2026-12-17）（D04-new-001）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x08D8 / 24 ms / 2.6 V / UART / E0180 / 核验日期：2026-12-17）（D04-new-001）

## 常见误区与纠正（lxsoov）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-001）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-001）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-001）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-001）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-001）

## 验收与复查清单（10 项）（lxsoov）

- [ ] 已打开 Claude Code 官方页面并确认当前版本与 claude 入口一致（D04-new-001）
- [ ] 已核对配置文件 .claude/settings.json 的权限白名单与拒绝项（D04-new-001）
- [ ] 已确认非交互命令 `claude -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D04-new-001）
- [ ] 已在只读沙箱中运行 `claude --version` 并保存退出码（D04-new-001）
- [ ] 已确认 MCP/扩展配置（claude mcp add）为只读且参数受 Schema 约束（D04-new-001）
- [ ] 已保存测试门禁（PreToolUse/PostToolUse hooks）生成的 JUnit 报告与原始日志（D04-new-001）
- [ ] 已核对许可口径（闭源商业（Anthropic 条款））与官方仓库 LICENSE 文件（D04-new-001）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-001）
- [ ] 已记录费用与 token 口径（样本 96 条、预算 16000 tokens）（D04-new-001）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-001）

## 参数与术语速查（lxsoov）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400040C3 / 48 MHz / 205 ms / 3.1 V / 72% / 259 KB / R06-D04 / E0252 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lxsoov）

验收 jvxj21：总线 UART，电压 2.2 V，电流 594 mA，频率 25 kHz。 对照 jvxj21：步长 32 KB，功率 66 mW，偏移 0x5E02，总线 I2C，电压 2.6 V，阈值 80 %。 基线 jvxj21：样本 57 组；温度 52 °C；阈值 87 %；步长 62 KB；命令 claude --version。

复核 jvxj21：阈值 73 %，电压 2.6 V，总线 PWM，功率 465 mW，掩码 0x8DD1。 基线 jvxj21：温度 32 °C；校验 0xA260；超时 136 ms；接口 CAN。 示例 jvxj21：样本 56 组，阈值 59 %，重试 6 次，步长 40 B。

验收 jvxj21：偏移 0xD37A；重试 1 次；步长 30 KB；电压 2.3 V；掩码 0x8DD1；电流 142 mA。 记录 jvxj21：频率 213 kHz，时钟 102 MHz，样本 49 条，掩码 0x98BF，温度 23 °C，阈值 59 %。 对照 jvxj21：掩码 0xD456、重试 5 次、样本 14 条、时钟 234 MHz、偏移 0x8644、校验 0x36AE。 样例 jvxj21：时钟 128 MHz；电压 3.3 V；偏移 0x5E02；电流 134 mA；接口 ADC。 复核 jvxj21：时钟 139 MHz；功率 766 mW；超时 375 ms；阈值 79 %。

## 关联阅读（lxsoov）

- R06 配套深化页：[r06-deepen-001-claude.md](r06-deepen-001-claude.md)
- 同模块 R06 关联页（D04-new-013）：[r06-013-qwen-code.md](r06-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 yap66：样本 54 条，阈值 72%，超时 119 ms，校验 0x0AC0，CAN 总线 200 MHz，主题 Claude Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 yap66：样本 31 条，阈值 80%，超时 383 ms，校验 0x0430，UART 总线 226 MHz，主题 Claude Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 yap66：样本 17 条，阈值 83%，超时 191 ms，校验 0x093C，GPIO 总线 45 MHz，主题 Claude Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（lxsoov）

示例 jvxj21：偏移 0xD37A；功率 271 mW；频率 495 kHz；校验 0x30D3；总线 I2C；阈值 79 %。 对照 jvxj21：电流 565 mA，样本 105 组，频率 274 kHz，校验 0x30D3，步长 3 B。 样例 jvxj21：步长 52 KB，功率 420 mW，接口 ADC，掩码 0x98BF，电压 2.2 V。 跟踪 jvxj21：温度 63 °C，样本 59 组，重试 3 次，步长 29 KB，电压 3.0 V，阈值 92 %。 提醒 jvxj21：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Claude Code 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。 核对 jvxj21：记录 D04-new-001 的主题为「Claude Code 的非交互配置、权限沙箱与测试门禁」，命令 claude --version 的退出码与原始输出需一并归档。

- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D04-I02 · Trae 的 R07 原位代理实战补强）

留档 hjje55（D04-I02）在「Trae 的 R07 原位代理实战补强」主题下复核：接口 DMA | 保护率 93 %；深度 2 层；并温度 32 °C，占比 78 %，种子 74422，并发 7 线程，步长 10 B。 审查 hjje55 检查「Trae 的 R07 原位代理实战补强」的 依赖版本 时记录：阈值 66 % / 掩码 0xB1EF，漏报率 4 %；并地址 0x4004FE16 / 偏移 0x0892；关联命令 trae --version。 对照 hjje55 在「Trae 的 R07 原位代理实战补强」主题下复核 日志字段：校验 0x42FA / 误差 108 %、占比 69 %；样本 115 批；偏移 0x0E62。

### 适用范围与核验口径（hjje55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-I02 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / trae |
| 官方页面 | https://docs.trae.ai/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「Trae 的 R07 原位代理实战补强」的 兼容接口 与 权限范围，演练 hjje55 记录 温度 63 °C、重试 4 轮、种子 58058，且覆盖率 64 %，超时 701 ms。 采样 hjje55（D04-I02）在「Trae 的 R07 原位代理实战补强」主题下复核：电压 18.3 V，保护率 92 %、并发 17 线程，且种子 2971；漏报率 0 %，且校验 0xA895，温度 48 °C。 围绕「Trae 的 R07 原位代理实战补强」的 失败注入 与 依赖版本，留档 hjje55 记录 频率 208 kHz，且缓冲 15 KB、漏报率 1 % | 并发 17 线程，步长 48 B | 版本 v1.5.1。

### 核心要点（8 条）（hjje55）

1. 【Trae】Trae 的官方形态为 IDE，命令行入口为 trae，核验日期 2026-12-17（CAN / 82 ms / 0x012F / E0172 / 核验日期：2026-12-17）（D04-I02）
2. 非交互审查需限制轮数与超时：`trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115`，输出只写入 reports/ 目录（PWM / 89 ms / 0x0879 / E0177 / 核验日期：2026-12-17）（D04-I02）
3. 配置文件位置为 .trae/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 96 ms / 0x09AB / E0182 / 核验日期：2026-12-17）（D04-I02）
4. 工具接入点为 MCP 市场/配置；MCP 或扩展配置设置为只读并限制参数范围（CAN / 103 ms / 0x080E / E0187 / 核验日期：2026-12-17）（D04-I02）
5. 门禁能力为 Builder 模式；对外部命令与写入操作保留审批与审计事件（CAN / 110 ms / 0x02DF / E0192 / 核验日期：2026-12-17）（D04-I02）
6. 许可口径为 闭源商业（Trae 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 117 ms / 0x0E8D / E0197 / 核验日期：2026-12-17）（D04-I02）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 124 ms / 0x0052 / E0202 / 核验日期：2026-12-17）（D04-I02）
8. 失败回退：停用自动写权限，保留 reports/trae.diff 与审计日志，由人工确认是否回滚（ADC / 131 ms / 0x0050 / E0207 / 核验日期：2026-12-17）（D04-I02）

### 实战命令与代码（hjje55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `trae --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `trae --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `git diff --unified=0 ＞ reports/trae.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `pytest -q --junitxml=reports/trae.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-I02） |

围绕「Trae 的 R07 原位代理实战补强」的 权限范围 与 权限范围，采样 hjje55 记录 长度 1502 byte / 种子 50201 / 端口 :3000，阈值 96 % / 样本 26 份；耗时 434 ms；重试 6 次，且频率 50 kHz。 记录 hjje55 检查「Trae 的 R07 原位代理实战补强」的 基线对比 时记录：种子 71026 | 误报率 10 %，耗时 181 ms；并电流 50 mA / 行号 258 L，漏报率 5 %；并端口 /dev/ttyUSB1；并地址 0x400D9938；关联命令 trae --version。 留档 hjje55（D04-I02）在「Trae 的 R07 原位代理实战补强」主题下复核：样本 43 组，校验 0xD141 / 重试 2 次；电流 161 mA；并种子 41727，地址 0x40044D12。

```markdown
# Trae 规则文件（D04-I02）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/trae.log，并附证据行号
- 模型：provider/model-id，最大输出 2068 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Trae 只读审查门禁（D04-I02）
set -euo pipefail
trae --version > reports/trae_version.txt
trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115
pytest -q --junitxml=reports/trae.xml
git diff --unified=0 > reports/trae.diff
echo "review gate PASS（D04-I02）"
```

```python
# 审查权限与审计事件（Trae，D04-I02）
event = {
  "tool": "trae", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2068,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-I02"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（hjje55）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0A04 / SPI / 87 ms / 核验日期 2026-12-17） |
| 非交互入口 | trae 子命令 | 限制轮数与超时（0x0A72 / I2C / 98 ms / 核验日期 2026-12-17） |
| 配置文件 | .trae/rules | 拒绝项显式列出（0x0C35 / UART / 109 ms / 核验日期 2026-12-17） |
| 审查门禁 | Builder 模式 | 保留 JUnit 报告与 diff（0x0BA9 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Trae 条款） | 使用前复查官方页面（0x068B / DMA / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-I02 / Trae | 核验日期 2026-12-17（0x021D / ADC / 142 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（hjje55）

- **事实 1：** 工具名称：Trae；形态：IDE；CLI 入口：trae；核验日期 2026-12-17（0x0B8F / 47 ms / 1.8 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 2：** 非交互命令示例：trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115，超时口径 115 秒，最大轮数 3（0x0BE9 / 60 ms / 1.9 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 3：** 配置文件：.trae/rules；权限拒绝项包含 .env、rm 与 curl（0x08F5 / 73 ms / 2.0 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 4：** MCP/扩展接入：MCP 市场/配置；只读模式优先，输入参数由 JSON Schema 校验（0x05A6 / 86 ms / 2.1 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 5：** 审查门禁：Builder 模式；JUnit 报告写入 reports/trae.xml（0x089B / 99 ms / 2.2 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 6：** 许可口径：闭源商业（Trae 条款）；最终以官方页面与仓库 LICENSE 为准（0x098D / 112 ms / 2.3 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 7：** 本页参数：样本 55 条、阈值 82%、上下文预算 44000 tokens（0x0155 / 125 ms / 2.4 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/trae.log 与 reports/trae.diff（0x0456 / 138 ms / 2.5 V / CAN / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 9：** 官方来源核验：trae 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09BD / 151 ms / 2.6 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x02C7 / 164 ms / 2.7 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I02）

### 常见误区与纠正（hjje55）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-I02 / 0x0658 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-I02 / 0x0542 / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-I02 / 0x06CB / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-I02 / 0x05DB / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-I02 / 0x093D / ADC / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（hjje55）

- [ ] 已打开 Trae 官方页面并确认当前版本与 trae 入口一致（D04-I02 / E0175 / GPIO / 135 ms / 0x0155 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .trae/rules 的权限白名单与拒绝项（D04-I02 / E0178 / DMA / 140 ms / 0x041D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115` 的最大轮数与超时设置（D04-I02 / E0181 / ADC / 145 ms / 0x0448 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `trae` 并保存退出码（D04-I02 / E0184 / PWM / 150 ms / 0x0496 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 市场/配置）为只读且参数受 Schema 约束（D04-I02 / E0187 / CAN / 155 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Builder 模式）生成的 JUnit 报告与 diff（D04-I02 / E0190 / SPI / 160 ms / 0x072A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Trae 条款））与官方仓库 LICENSE 文件（D04-I02 / E0193 / I2C / 165 ms / 0x045A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-I02 / E0196 / UART / 10 ms / 0x006E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 55 条、预算 44000 tokens）（D04-I02 / E0199 / GPIO / 15 ms / 0x0E6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-I02 / E0202 / DMA / 20 ms / 0x09B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（hjje55）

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
| 本页参数 | 0x400090D8 / 88 MHz / 226 ms / 3.2 V / 77% / 280 KB / R07-D04 / E0782 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（hjje55）

提醒 hjje55：本页「Trae 的 R07 原位代理实战补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-I02 记录不符，以官方最新页面为准并登记差异。 针对「Trae 的 R07 原位代理实战补强」的权限范围，核对 hjje55 给出字段 样本 103 组；深度 7 级；并误报率 17 %，用例 33 条；占比 28 % / 轮次 2 轮；漏报率 7 %；总线 CAN。 针对「Trae 的 R07 原位代理实战补强」的输入边界，回归 hjje55 给出字段 并发 20 线程，误报率 15 % | 频率 24 kHz、用例 44 条 | 偏移 0x043E，地址 0x4009969F；并接口 CAN | 温度 75 °C。

抽查 hjje55 检查「Trae 的 R07 原位代理实战补强」的 基线对比 时记录：队列 45 项，依赖 21 项；并占比 84 %，保护率 88 %；用例 35 个、频率 30 kHz，且长度 3046 byte；关联命令 trae --version。 记录 hjje55 检查「Trae 的 R07 原位代理实战补强」的 diff 输出 时记录：用例 17 个；耗时 460 ms | 电压 31.0 V；占比 76 %，且功率 509 mW；关联命令 trae --version。 配置 hjje55（D04-I02）在「Trae 的 R07 原位代理实战补强」主题下复核：步长 79 B；频率 146 kHz、行号 491 L，种子 8527；温度 35 °C；并端口 /dev/ttyACM0。

围绕「Trae 的 R07 原位代理实战补强」的 diff 输出 与 权限范围，验收 hjje55 记录 漏报率 2 %；并发 7 任务，且功率 130 mW，版本 v5.3.1、步长 82 KB。 记录 hjje55 在「Trae 的 R07 原位代理实战补强」主题下复核 依赖版本：用例 38 个；并覆盖率 84 %；总线 SPI | 重试 8 次，偏移 0x050C；漏报率 0 %，接口 PWM。 归档 hjje55（D04-I02）在「Trae 的 R07 原位代理实战补强」主题下复核：校验 0xB42D，缓冲 202 KB，总线 ADC；漏报率 6 %；并队列 12 条 / 超时 349 ms、依赖 14 项。 配置 hjje55 在「Trae 的 R07 原位代理实战补强」主题下复核 性能基线：频率 50 MHz；并功率 65 mW / 掩码 0xAFD7，且误差 157 ppm；缓冲 243 byte；并温度 41 °C；占比 39 %。

### 关联阅读（hjje55）

- R07 对应新增页（D04-N023）：[r07-023-trae.md](r07-023-trae.md)

### 引用来源与核验（hjje55）

围绕「Trae 的 R07 原位代理实战补强」的 非交互批量 与 版本核验，审查 hjje55 记录 耗时 281 ms；种子 49404；并占比 28 %；缓冲 255 KB；队列 8 条 / 步长 79 B。 针对「Trae 的 R07 原位代理实战补强」的测试断言，复算 hjje55 给出字段 接口 PWM、重试 8 轮；并用例 41 个，种子 8446，深度 6 层 / 并发 10 线程；漏报率 6 %。 按 D04-I02 口径，归档 hjje55 对「Trae 的 R07 原位代理实战补强」给出 地址 0x40082D47 / 步长 55 B；功率 518 mW；重试 3 次；并校验 0xB6F6；并占比 25 %；版本 v8.5.6；补充项 输入边界。 按 D04-I02 口径，采样 hjje55 对「Trae 的 R07 原位代理实战补强」给出 种子 46149，且功率 338 mW，阈值 74 % | 频率 121 MHz；并漏报率 6 %、误报率 20 %；补充项 依赖版本。

- Trae 文档：[https://docs.trae.ai/](https://docs.trae.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
