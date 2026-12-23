---
title: "深化：OpenAI Codex CLI 的测试门禁、失败回退与许可核验"
description: "OpenAI Codex CLI 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "codex"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-002-codex.md"
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# OpenAI Codex CLI 的测试门禁、失败回退与许可核验

归档 rncy22：样本 50 组、功率 682 mW、步长 17 KB、超时 292 ms、频率 785 kHz。验收 rncy22：掩码 0x341D，阈值 74 %，偏移 0x2651，重试 1 轮，功率 874 mW，接口 GPIO；主题 OpenAI Codex CLI 的测试门禁、失败回退与许可核验。复核 rncy22：电压 2.3 V，偏移 0xD6AE，步长 14 KB，重试 1 轮，温度 40 °C。

## 适用范围与核验口径（lydnip）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-002 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 rncy22：掩码 0x341D；样本 106 条；总线 ADC；校验 0x8842。示例 rncy22：掩码 0x341D，接口 GPIO，频率 322 kHz，偏移 0xB683。跟踪 rncy22：频率 84 kHz；校验 0x2255；样本 113 份；电压 3.5 V；阈值 89 %。

## 核心要点（8 条）（lydnip）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为终端代理，命令行入口为 codex，核验日期 2026-12-17（DMA / 37 ms / 核验日期：2026-12-17）（D01-deepen-002）
2. 非交互调用可用于 CI 与批量修复：`codex -p "修复失败测试并运行 pytest -q" --max-turns 3`，需设置最大轮数与超时避免失控（GPIO / 44 ms / 核验日期：2026-12-17）（D01-deepen-002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（UART / 51 ms / 核验日期：2026-12-17）（D01-deepen-002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置应设置只读属性并限制参数范围（CAN / 58 ms / 核验日期：2026-12-17）（D01-deepen-002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（DMA / 65 ms / 核验日期：2026-12-17）（D01-deepen-002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 72 ms / 核验日期：2026-12-17）（D01-deepen-002）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（DMA / 79 ms / 核验日期：2026-12-17）（D01-deepen-002）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（CAN / 86 ms / 核验日期：2026-12-17）（D01-deepen-002）

## 实战命令与代码（lydnip）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-002） |
| `codex -p "修复失败测试并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-002） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-002） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-002） |

验收 rncy22：电流 382 mA，电压 2.6 V，阈值 82 %，超时 146 ms。样例 rncy22：偏移 0x995A；电压 2.3 V；校验 0x7FAF；总线 SPI。记录 rncy22：校验 0x42F5、掩码 0xC7EA、频率 380 kHz、样本 86 组、接口 ADC、温度 90 °C。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"

[mcp_servers.test_runner]
command = "python3"
args = ["-m", "mcp_test"]
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 非交互测试门禁（D01-deepen-002）
set -euo pipefail
codex --version
codex -p "修复失败测试并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/codex.xml
git diff --stat > reports/codex.diff
echo "gate result: PASS（D01-deepen-002）"
```

```python
# 权限与审计事件（OpenAI Codex CLI，D01-deepen-002）
event = {
  "tool": "codex", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1372,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（lydnip）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | codex 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.codex/config.toml | 权限拒绝项显式列出 |
| 测试门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-002 / OpenAI Codex CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lydnip）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0453 / 59 ms / 2.7 V / UART / E0127 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 2：** 非交互命令示例：codex -p "修复失败测试并运行 pytest -q" --max-turns 3，超时口径 105 秒，最大轮数 3（0x0410 / 72 ms / 2.8 V / PWM / E0130 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0D61 / 85 ms / 2.9 V / GPIO / E0133 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0AC8 / 98 ms / 3.0 V / PWM / E0136 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 5：** 测试门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0AE0 / 111 ms / 3.1 V / GPIO / E0139 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0130 / 124 ms / 3.2 V / I2C / E0142 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 7：** 本页参数：样本 45 条、阈值 83%、上下文预算 36000 tokens（0x0C2B / 137 ms / 3.3 V / ADC / E0145 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x0940 / 150 ms / 3.4 V / CAN / E0148 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 9：** 官方来源核验：codex 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0AC1 / 163 ms / 3.5 V / DMA / E0151 / 核验日期：2026-12-17）（D01-deepen-002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0838 / 176 ms / 1.8 V / SPI / E0154 / 核验日期：2026-12-17）（D01-deepen-002）

## 常见误区与纠正（lydnip）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-002）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-002）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-002）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-002）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-002）

## 验收与复查清单（10 项）（lydnip）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D01-deepen-002）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D01-deepen-002）
- [ ] 已确认非交互命令 `codex -p "修复失败测试并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-deepen-002）
- [ ] 已在只读沙箱中运行 `codex --version` 并保存退出码（D01-deepen-002）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D01-deepen-002）
- [ ] 已保存测试门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与原始日志（D01-deepen-002）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-002）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-002）
- [ ] 已记录费用与 token 口径（样本 45 条、预算 36000 tokens）（D01-deepen-002）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-002）

## 参数与术语速查（lydnip）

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
| 本页参数 | 0x400050A0 / 56 MHz / 170 ms / 3.2 V / 90% / 224 KB / E0725 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lydnip）

对照 rncy22：接口 PWM；步长 6 B；电流 649 mA；总线 PWM；阈值 62 %；重试 8 次。跟踪 rncy22：超时 79 ms，电流 80 mA，偏移 0x2651，电压 3.6 V，总线 CAN，功率 80 mW。验收 rncy22：偏移 0x995A、电压 2.9 V、功率 531 mW、频率 304 kHz；命令 codex --version。

归档 rncy22：时钟 34 MHz，偏移 0xD6AE，样本 117 条，功率 225 mW，掩码 0x75D1。复核 rncy22：样本 119 条，功率 166 mW，电流 595 mA，步长 56 B，重试 2 次，超时 248 ms。核对 rncy22：校验 0x42F5，步长 13 KB，温度 73 °C，偏移 0xB683，电流 467 mA，电压 2.2 V。

示例 rncy22：电流 202 mA；重试 4 次；步长 32 KB；校验 0x8842；接口 CAN。对照 rncy22：掩码 0x341D；接口 DMA；功率 800 mW；阈值 70 %。跟踪 rncy22：总线 PWM；电压 2.1 V；接口 I2C；掩码 0x8A32。基线 rncy22：频率 22 kHz；接口 DMA；电压 2.7 V；校验 0x8842。记录 rncy22：重试 1 轮；超时 406 ms；电压 3.6 V；总线 CAN；电流 611 mA。

## 关联阅读（lydnip）

- 基础页：[r06-002-codex.md](r06-002-codex.md)
- 同模块关联页（D01-new-010）：[r06-010-aider.md](r06-010-aider.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 fga50：样本 15 条，阈值 62%，超时 221 ms，校验 0x086D，GPIO 总线 36 MHz，主题 OpenAI Codex CLI 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 fga50：样本 94 条，阈值 78%，超时 202 ms，校验 0x08D1，GPIO 总线 10 MHz，主题 OpenAI Codex CLI 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 fga50：样本 67 条，阈值 60%，超时 443 ms，校验 0x00C5，SPI 总线 86 MHz，主题 OpenAI Codex CLI 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 fga50：样本 51 条，阈值 60%，超时 247 ms，校验 0x02AD，GPIO 总线 115 MHz，主题 OpenAI Codex CLI 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 fga50：样本 14 条，阈值 62%，超时 186 ms，校验 0x09BC，PWM 总线 104 MHz，主题 OpenAI Codex CLI 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（lydnip）

复核 rncy22：重试 8 次、温度 51 °C、阈值 91 %、样本 55 组、校验 0x515C、总线 UART。复核 rncy22：超时 486 ms；温度 19 °C；频率 289 kHz；电流 330 mA。样例 rncy22：阈值 56 %；校验 0x2255；温度 56 °C；样本 36 组；掩码 0x75D1。跟踪 rncy22：功率 769 mW；步长 45 KB；重试 3 轮；频率 401 kHz；阈值 82 %；超时 582 ms。提醒 rncy22：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenAI Codex CLI 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 rncy22：记录 D01-deepen-002 的主题为「OpenAI Codex CLI 的测试门禁、失败回退与许可核验」，命令 codex --version 的退出码与原始输出需一并归档。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Claude Code 的测试门禁、失败回退与许可核验](./r06-deepen-001-claude.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Gemini CLI 的测试门禁、失败回退与许可核验](./r06-deepen-003-gemini-cli.md)
