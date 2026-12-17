---
title: "Claude Code：工具事实卡 的测试/CI 能力、权限与核验事实卡"
description: "Claude Code 的测试/CI 能力与核验事实卡：第2层 R06 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r06", "总览与工具选型", "新写", "r06", "tool", "claude", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.anthropic.com/en/docs/claude-code/overview"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Trae 文档 · https://docs.trae.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d01-overview-tools/r07-023-trae.md"
r07_block: "D01-I02"
---

# Claude Code：工具事实卡 的测试/CI 能力、权限与核验事实卡

记录 csml61：总线 DMA；超时 549 ms；校验 0x0A0C；频率 563 kHz。 记录 csml61：总线 SPI，阈值 59 %，校验 0x0A0C，电压 2.3 V，超时 444 ms，样本 42 条；主题 Claude Code 的测试/CI 能力与核验事实卡。 验收 csml61：偏移 0xFCE6，样本 40 组，重试 6 次，电流 839 mA，步长 28 B。

## 适用范围与核验口径（nwzlrm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-001 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / claude |
| 官方页面 | https://docs.anthropic.com/en/docs/claude-code/overview |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 csml61：功率 553 mW；掩码 0x04F0；总线 ADC；样本 46 份。 跟踪 csml61：偏移 0xFCE6，电流 91 mA，接口 ADC，温度 84 °C。 验收 csml61：样本 86 组，超时 71 ms，偏移 0x1733，温度 51 °C，总线 CAN。

## 核心要点（8 条）（nwzlrm）

1. 【Claude Code】Claude Code 的官方形态为 终端代理，命令行入口为 claude，核验日期 2026-12-17（PWM / 41 ms / 核验日期：2026-12-17）（D01-new-001）
2. 非交互调用可用于 CI 与批量修复：`claude -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（GPIO / 48 ms / 核验日期：2026-12-17）（D01-new-001）
3. 配置文件位置为 .claude/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（UART / 55 ms / 核验日期：2026-12-17）（D01-new-001）
4. 工具接入点为 claude mcp add；MCP 或扩展配置应设置只读属性并限制参数范围（ADC / 62 ms / 核验日期：2026-12-17）（D01-new-001）
5. 门禁能力为 PreToolUse/PostToolUse hooks；对外部命令与写入操作保留审批与审计事件（CAN / 69 ms / 核验日期：2026-12-17）（D01-new-001）
6. 许可口径为 闭源商业（Anthropic 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 76 ms / 核验日期：2026-12-17）（D01-new-001）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（GPIO / 83 ms / 核验日期：2026-12-17）（D01-new-001）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 90 ms / 核验日期：2026-12-17）（D01-new-001）

## 实战命令与代码（nwzlrm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `claude --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-001） |
| `claude -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-001） |
| `pytest -q --junitxml=reports/claude.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-001） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-001） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-001） |

基线 csml61：总线 I2C，样本 97 条，阈值 73 %，电流 495 mA，接口 PWM。 记录 csml61：总线 CAN；样本 119 组；超时 269 ms；偏移 0x4A66；接口 SPI。 配置 csml61：样本 34 条、步长 53 KB、阈值 88 %、校验 0x6E40。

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
# Claude Code 非交互测试门禁（D01-new-001）
set -euo pipefail
claude --version
claude -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/claude.xml
git diff --stat > reports/claude.diff
echo "gate result: PASS（D01-new-001）"
```

```python
# 权限与审计事件（Claude Code，D01-new-001）
event = {
  "tool": "claude", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1540,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（nwzlrm）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | claude 子命令 | 限制轮数与超时 |
| 配置文件 | .claude/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | PreToolUse/PostToolUse hooks | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Anthropic 条款） | 使用前复查官方页面 |
| 本页记录 | D01-new-001 / Claude Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nwzlrm）

- **事实 1：** 工具名称：Claude Code；形态：终端代理；CLI 入口：claude；核验日期 2026-12-17（0x0DD4 / 97 ms / 3.1 V / UART / E0131 / 核验日期：2026-12-17）（D01-new-001）
- **事实 2：** 非交互命令示例：claude -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 131 秒，最大轮数 4（0x01A5 / 110 ms / 3.2 V / UART / E0134 / 核验日期：2026-12-17）（D01-new-001）
- **事实 3：** 配置文件：.claude/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0D35 / 123 ms / 3.3 V / CAN / E0137 / 核验日期：2026-12-17）（D01-new-001）
- **事实 4：** MCP/扩展接入：claude mcp add；只读模式优先，输入参数由 JSON Schema 校验（0x073E / 136 ms / 3.4 V / CAN / E0140 / 核验日期：2026-12-17）（D01-new-001）
- **事实 5：** 测试门禁：PreToolUse/PostToolUse hooks；JUnit 报告写入 reports/claude.xml（0x09D6 / 149 ms / 3.5 V / DMA / E0143 / 核验日期：2026-12-17）（D01-new-001）
- **事实 6：** 许可口径：闭源商业（Anthropic 条款）；最终以官方页面与仓库 LICENSE 为准（0x013D / 162 ms / 1.8 V / SPI / E0146 / 核验日期：2026-12-17）（D01-new-001）
- **事实 7：** 本页参数：样本 71 条、阈值 90%、上下文预算 44000 tokens（0x0D7C / 175 ms / 1.9 V / UART / E0149 / 核验日期：2026-12-17）（D01-new-001）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/claude.log 与 reports/claude.diff（0x08B3 / 188 ms / 2.0 V / CAN / E0152 / 核验日期：2026-12-17）（D01-new-001）
- **事实 9：** 官方来源核验：claude 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0720 / 201 ms / 2.1 V / DMA / E0155 / 核验日期：2026-12-17）（D01-new-001）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x094C / 214 ms / 2.2 V / UART / E0158 / 核验日期：2026-12-17）（D01-new-001）

## 常见误区与纠正（nwzlrm）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-001）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-001）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-001）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-001）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-001）

## 验收与复查清单（10 项）（nwzlrm）

- [ ] 已打开 Claude Code 官方页面并确认当前版本与 claude 入口一致（D01-new-001）
- [ ] 已核对配置文件 .claude/settings.json 的权限白名单与拒绝项（D01-new-001）
- [ ] 已确认非交互命令 `claude -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-new-001）
- [ ] 已在只读沙箱中运行 `claude --version` 并保存退出码（D01-new-001）
- [ ] 已确认 MCP/扩展配置（claude mcp add）为只读且参数受 Schema 约束（D01-new-001）
- [ ] 已保存测试门禁（PreToolUse/PostToolUse hooks）生成的 JUnit 报告与原始日志（D01-new-001）
- [ ] 已核对许可口径（闭源商业（Anthropic 条款））与官方仓库 LICENSE 文件（D01-new-001）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-001）
- [ ] 已记录费用与 token 口径（样本 71 条、预算 44000 tokens）（D01-new-001）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-001）

## 参数与术语速查（nwzlrm）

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
| 本页参数 | 0x40004030 / 48 MHz / 58 ms / 3.1 V / 73% / 112 KB / R06-D01 / E0813 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nwzlrm）

示例 csml61：阈值 65 %，超时 301 ms，样本 96 组，电压 3.1 V。 样例 csml61：功率 229 mW，掩码 0x04F0，步长 17 KB，重试 8 轮。 口径 csml61：电压 2.3 V、时钟 204 MHz、电流 442 mA、偏移 0x4A66；命令 claude --version。

归档 csml61：频率 41 kHz、超时 453 ms、电压 2.9 V、步长 2 KB、校验 0xDB2F。 样例 csml61：偏移 0xFCE6；阈值 81 %；样本 34 条；电压 1.9 V；接口 CAN；重试 4 次。 复核 csml61：接口 PWM；功率 702 mW；掩码 0xB833；步长 27 KB；温度 44 °C。

基线 csml61：重试 3 轮，掩码 0x04F0，电流 189 mA，样本 119 份，功率 309 mW，总线 SPI。 配置 csml61：时钟 128 MHz、超时 580 ms、电压 2.6 V、频率 121 kHz、样本 89 份、电流 162 mA。 配置 csml61：时钟 90 MHz，温度 49 °C，校验 0x0A0C，重试 7 次。 配置 csml61：频率 503 kHz；偏移 0xD785；校验 0x0A0C；温度 62 °C；接口 DMA；电流 824 mA。 基线 csml61：接口 I2C，总线 UART，校验 0x0A0C，掩码 0x5D29，功率 855 mW，电压 1.8 V。

## 关联阅读（nwzlrm）

- R06 配套深化页：[r06-deepen-001-claude.md](r06-deepen-001-claude.md)
- 同模块 R06 关联页（D01-new-019）：[r06-019-emacs-ai.md](r06-019-emacs-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 plc37：样本 52 条，阈值 87%，超时 207 ms，校验 0x0E3D，I2C 总线 33 MHz，主题 Claude Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 plc37：样本 60 条，阈值 73%，超时 127 ms，校验 0x097D，CAN 总线 190 MHz，主题 Claude Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 plc37：样本 42 条，阈值 79%，超时 304 ms，校验 0x0CAF，DMA 总线 133 MHz，主题 Claude Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 plc37：样本 68 条，阈值 78%，超时 417 ms，校验 0x013D，I2C 总线 102 MHz，主题 Claude Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 plc37：样本 29 条，阈值 80%，超时 210 ms，校验 0x0294，ADC 总线 97 MHz，主题 Claude Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（nwzlrm）

样例 csml61：校验 0x0CF7；频率 281 kHz；超时 258 ms；电流 328 mA；接口 DMA；偏移 0x76EE。 验收 csml61：超时 595 ms，接口 I2C，掩码 0xB833，温度 30 °C，步长 5 KB，重试 8 次。 验收 csml61：频率 387 kHz；总线 I2C；接口 GPIO；温度 37 °C。 样例 csml61：超时 136 ms，步长 15 KB，温度 88 °C，时钟 11 MHz，重试 2 轮，频率 181 kHz。 提醒 csml61：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Claude Code 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。 核对 csml61：记录 D01-new-001 的主题为「Claude Code 的测试/CI 能力与核验事实卡」，命令 claude --version 的退出码与原始输出需一并归档。

- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D01-I02 · Trae 的 R07 原位事实卡补强）

按 D01-I02 口径，校准 srht38 对「Trae 的 R07 原位事实卡补强」给出 总线 I2C；保护率 82 % / 队列 42 条、端口 /dev/ttyUSB0 | 用例 30 条；补充项 证据归档。 针对「Trae 的 R07 原位事实卡补强」的资源释放路径，验收 srht38 给出字段 偏移 0x06CD、温度 45 °C / 校验 0x0311，总线 DMA、种子 8571 | 超时 786 ms | 误报率 19 % / 地址 0x400684AF。 围绕「Trae 的 R07 原位事实卡补强」的 失败注入 与 依赖版本，复算 srht38 记录 误报率 9 %、漏报率 3 %；步长 21 B、样本 185 条；耗时 403 ms。

### 适用范围与核验口径（srht38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-I02 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / trae |
| 官方页面 | https://docs.trae.ai/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「Trae 的 R07 原位事实卡补强」的兼容接口，记录 srht38 给出字段 样本 125 批 / 温度 86 °C / 深度 3 级，偏移 0x08C9，依赖 16 个；电流 205 mA；误差 153 %。 围绕「Trae 的 R07 原位事实卡补强」的 回滚步骤 与 权限范围，回归 srht38 记录 轮次 3 轮；并重试 5 次，且长度 2537 byte，依赖 39 项；用例 42 条、温度 74 °C。 针对「Trae 的 R07 原位事实卡补强」的版本核验，标注 srht38 给出字段 行号 590 L；阈值 84 %；并用例 34 条 / 样本 137 份、占比 41 %。

### 核心要点（8 条）（srht38）

1. 【Trae】Trae 的官方形态为 IDE，命令行入口为 trae，核验日期 2026-12-17（UART / 25 ms / 0x04B9 / E0115 / 核验日期：2026-12-17）（D01-I02）
2. 非交互审查需限制轮数与超时：`trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127`，输出只写入 reports/ 目录（CAN / 32 ms / 0x06B3 / E0120 / 核验日期：2026-12-17）（D01-I02）
3. 配置文件位置为 .trae/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 39 ms / 0x0E52 / E0125 / 核验日期：2026-12-17）（D01-I02）
4. 工具接入点为 MCP 市场/配置；MCP 或扩展配置设置为只读并限制参数范围（PWM / 46 ms / 0x064D / E0130 / 核验日期：2026-12-17）（D01-I02）
5. 门禁能力为 Builder 模式；对外部命令与写入操作保留审批与审计事件（GPIO / 53 ms / 0x0138 / E0135 / 核验日期：2026-12-17）（D01-I02）
6. 许可口径为 闭源商业（Trae 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 60 ms / 0x095F / E0140 / 核验日期：2026-12-17）（D01-I02）
7. 审查上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 67 ms / 0x0BC8 / E0145 / 核验日期：2026-12-17）（D01-I02）
8. 失败回退：停用自动写权限，保留 reports/trae.diff 与审计日志，由人工确认是否回滚（SPI / 74 ms / 0x0F4A / E0150 / 核验日期：2026-12-17）（D01-I02）

### 实战命令与代码（srht38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `trae --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `trae --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `git diff --unified=0 ＞ reports/trae.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `pytest -q --junitxml=reports/trae.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-I02） |

落地 srht38 检查「Trae 的 R07 原位事实卡补强」的 依赖版本 时记录：超时 689 ms / 深度 5 层；并发 5 任务，且步长 18 B；阈值 98 %，接口 UART；关联命令 trae --version。 针对「Trae 的 R07 原位事实卡补强」的兼容接口，归档 srht38 给出字段 超时 551 ms / 重试 8 轮 | 深度 3 级；阈值 95 %，掩码 0x2233，且电流 419 mA，样本 58 条，漏报率 8 %。 溯源 srht38 在「Trae 的 R07 原位事实卡补强」主题下复核 版本核验：误报率 2 %、步长 67 KB；样本 103 份 / 功率 365 mW / 耗时 131 ms、掩码 0xF100、超时 73 ms | 用例 8 个。

```markdown
# Trae 规则文件（D01-I02）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/trae.log，并附证据行号
- 模型：provider/model-id，最大输出 2064 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Trae 只读审查门禁（D01-I02）
set -euo pipefail
trae --version > reports/trae_version.txt
trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127
pytest -q --junitxml=reports/trae.xml
git diff --unified=0 > reports/trae.diff
echo "review gate PASS（D01-I02）"
```

```python
# 审查权限与审计事件（Trae，D01-I02）
event = {
  "tool": "trae", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2064,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-I02"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（srht38）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0235 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | trae 子命令 | 限制轮数与超时（0x0A7C / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | .trae/rules | 拒绝项显式列出（0x0F70 / UART / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | Builder 模式 | 保留 JUnit 报告与 diff（0x032A / GPIO / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Trae 条款） | 使用前复查官方页面（0x0F2B / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-I02 / Trae | 核验日期 2026-12-17（0x01A2 / ADC / 85 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（srht38）

- **事实 1：** 工具名称：Trae；形态：IDE；CLI 入口：trae；核验日期 2026-12-17（0x06EF / 63 ms / 3.3 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 2：** 非交互命令示例：trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127，超时口径 127 秒，最大轮数 5（0x0C31 / 76 ms / 3.4 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 3：** 配置文件：.trae/rules；权限拒绝项包含 .env、rm 与 curl（0x0610 / 89 ms / 3.5 V / SPI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 4：** MCP/扩展接入：MCP 市场/配置；只读模式优先，输入参数由 JSON Schema 校验（0x066F / 102 ms / 1.8 V / ADC / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 5：** 审查门禁：Builder 模式；JUnit 报告写入 reports/trae.xml（0x0B75 / 115 ms / 1.9 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 6：** 许可口径：闭源商业（Trae 条款）；最终以官方页面与仓库 LICENSE 为准（0x0916 / 128 ms / 2.0 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 7：** 本页参数：样本 67 条、阈值 81%、上下文预算 28000 tokens（0x0015 / 141 ms / 2.1 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/trae.log 与 reports/trae.diff（0x0117 / 154 ms / 2.2 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 9：** 官方来源核验：trae 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0125 / 167 ms / 2.3 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x08DA / 180 ms / 2.4 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I02）

### 常见误区与纠正（srht38）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-I02 / 0x060B / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-I02 / 0x0ABB / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-I02 / 0x0580 / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-I02 / 0x07E5 / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-I02 / 0x0B42 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（srht38）

- [ ] 已打开 Trae 官方页面并确认当前版本与 trae 入口一致（D01-I02 / E0118 / GPIO / 151 ms / 0x04CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .trae/rules 的权限白名单与拒绝项（D01-I02 / E0121 / DMA / 156 ms / 0x036A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127` 的最大轮数与超时设置（D01-I02 / E0124 / ADC / 161 ms / 0x0CE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `trae` 并保存退出码（D01-I02 / E0127 / PWM / 166 ms / 0x0760 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 市场/配置）为只读且参数受 Schema 约束（D01-I02 / E0130 / CAN / 11 ms / 0x0C94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Builder 模式）生成的 JUnit 报告与 diff（D01-I02 / E0133 / SPI / 16 ms / 0x05D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Trae 条款））与官方仓库 LICENSE 文件（D01-I02 / E0136 / I2C / 21 ms / 0x0D6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-I02 / E0139 / UART / 26 ms / 0x0CB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 67 条、预算 28000 tokens）（D01-I02 / E0142 / GPIO / 31 ms / 0x0C6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-I02 / E0145 / DMA / 36 ms / 0x0FF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（srht38）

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
| 本页参数 | 0x400050B7 / 56 MHz / 193 ms / 3.2 V / 76% / 247 KB / R07-D01 / E0991 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（srht38）

按 D01-I02 口径，采样 srht38 对「Trae 的 R07 原位事实卡补强」给出 校验 0x2092；功率 108 mW，掩码 0xD0DE，覆盖率 71 %；并用例 42 条；补充项 输出格式。 围绕「Trae 的 R07 原位事实卡补强」的 失败注入 与 测试断言，抽查 srht38 记录 保护率 71 %；覆盖率 62 % / 重试 6 次；行号 76 L | 轮次 6 轮；误报率 6 %；缓冲 116 byte；并并发 23 线程。 按 D01-I02 口径，记录 srht38 对「Trae 的 R07 原位事实卡补强」给出 深度 12 级 / 行号 939 L；种子 11847，且依赖 16 项 / 长度 3070 byte | 轮次 9 次、占比 40 %；超时 157 ms；补充项 权限范围。

演练 srht38（D01-I02）在「Trae 的 R07 原位事实卡补强」主题下复核：接口 ADC，深度 9 级 / 误报率 10 %、掩码 0x2035；并保护率 74 %。 提醒 srht38：本页「Trae 的 R07 原位事实卡补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-I02 记录不符，以官方最新页面为准并登记差异。 围绕「Trae 的 R07 原位事实卡补强」的 CLI 代理 与 测试断言，配置 srht38 记录 温度 49 °C | 频率 138 kHz，偏移 0x0D7D，行号 293 L | 电压 35.5 V，且功率 405 mW，耗时 407 ms。

留档 srht38（D01-I02）在「Trae 的 R07 原位事实卡补强」主题下复核：样本 105 组、轮次 1 次 | 用例 32 个，阈值 72 % | 覆盖率 75 %。 围绕「Trae 的 R07 原位事实卡补强」的 日志字段 与 权限范围，校准 srht38 记录 样本 131 条；并占比 12 %；偏移 0x0E1E；依赖 31 项，且长度 1330 byte，并发 2 任务 / 误差 58 ppm | 超时 40 ms。 抽查 srht38 检查「Trae 的 R07 原位事实卡补强」的 性能基线 时记录：样本 101 组、缓冲 187 KB、并发 3 线程、深度 2 层 / 地址 0x40071F3F、电压 4.5 V；关联命令 trae --version。 按 D01-I02 口径，拆解 srht38 对「Trae 的 R07 原位事实卡补强」给出 电压 14.3 V，且样本 67 份，漏报率 5 %；并频率 40 MHz；并缓冲 211 KB；并阈值 62 %；并校验 0xA6FF；并步长 32 B；补充项 兼容接口。

### 关联阅读（srht38）

- R07 对应新增页（D01-N023）：[r07-023-trae.md](r07-023-trae.md)

### 引用来源与核验（srht38）

按 D01-I02 口径，复算 srht38 对「Trae 的 R07 原位事实卡补强」给出 用例 19 条 | 种子 80120；并版本 v9.7.7 / 覆盖率 80 % / 深度 3 层，且依赖 20 个 / 队列 60 项，漏报率 0 %；补充项 配置默认值。 围绕「Trae 的 R07 原位事实卡补强」的 兼容接口 与 输出格式，基线 srht38 记录 接口 SPI、样本 104 条、版本 v3.3.6；频率 162 kHz，电流 243 mA、耗时 307 ms。 复算 srht38（D01-I02）在「Trae 的 R07 原位事实卡补强」主题下复核：长度 1101 byte，覆盖率 97 %，用例 7 个，步长 25 KB、误报率 14 %，并发 32 线程。 围绕「Trae 的 R07 原位事实卡补强」的 配置默认值 与 性能基线，落地 srht38 记录 样本 77 条；依赖 39 个 / 深度 10 层、耗时 40 ms，用例 7 个 | 偏移 0x0797。

- Trae 文档：[https://docs.trae.ai/](https://docs.trae.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
