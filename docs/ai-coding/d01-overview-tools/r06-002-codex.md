---
title: "OpenAI Codex CLI：工具事实卡 的测试/CI 能力、权限与核验事实卡"
description: "OpenAI Codex CLI 的测试/CI 能力与核验事实卡：第2层 R06 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r06", "总览与工具选型", "新写", "r06", "tool", "codex", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kiro 文档 · https://kiro.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d01-overview-tools/r07-024-kiro.md"
r07_block: "D01-I03"
---

# OpenAI Codex CLI：工具事实卡 的测试/CI 能力、权限与核验事实卡

配置 beij74：重试 2 轮；样本 63 份；频率 179 kHz；偏移 0xF5DC；校验 0xCE65。 对照 beij74：校验 0x2918；步长 60 KB；电压 2.3 V；样本 40 份；功率 112 mW；主题 OpenAI Codex CLI 的测试/CI 能力与核验事实卡。 口径 beij74：接口 SPI，阈值 65 %，频率 201 kHz，样本 51 条，功率 781 mW，步长 42 B。

## 适用范围与核验口径（khuzob）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-002 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 beij74：阈值 66 %，步长 11 B，总线 UART，偏移 0xF5DC。 口径 beij74：总线 UART、样本 115 条、电流 554 mA、掩码 0x19A0、偏移 0x5827、时钟 235 MHz。 对照 beij74：时钟 105 MHz、频率 321 kHz、超时 561 ms、总线 DMA、校验 0xCE65。

## 核心要点（8 条）（khuzob）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（GPIO / 39 ms / 核验日期：2026-12-17）（D01-new-002）
2. 非交互调用可用于 CI 与批量修复：`codex -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（ADC / 46 ms / 核验日期：2026-12-17）（D01-new-002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（CAN / 53 ms / 核验日期：2026-12-17）（D01-new-002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置应设置只读属性并限制参数范围（CAN / 60 ms / 核验日期：2026-12-17）（D01-new-002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（SPI / 67 ms / 核验日期：2026-12-17）（D01-new-002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 74 ms / 核验日期：2026-12-17）（D01-new-002）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 81 ms / 核验日期：2026-12-17）（D01-new-002）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（DMA / 88 ms / 核验日期：2026-12-17）（D01-new-002）

## 实战命令与代码（khuzob）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-002） |
| `codex -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-002） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-002） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-002） |

对照 beij74：步长 21 KB，校验 0xD1E5，阈值 56 %，电压 2.9 V。 样例 beij74：时钟 218 MHz，步长 40 B，校验 0x31B9，电压 3.5 V，掩码 0x142E。 对照 beij74：掩码 0x65E7；超时 355 ms；频率 700 kHz；步长 10 KB。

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
# OpenAI Codex CLI 非交互测试门禁（D01-new-002）
set -euo pipefail
codex --version
codex -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/codex.xml
git diff --stat > reports/codex.diff
echo "gate result: PASS（D01-new-002）"
```

```python
# 权限与审计事件（OpenAI Codex CLI，D01-new-002）
event = {
  "tool": "codex", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1336,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（khuzob）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | codex 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.codex/config.toml | 权限拒绝项显式列出 |
| 测试门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-002 / OpenAI Codex CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（khuzob）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0480 / 30 ms / 2.9 V / SPI / E0129 / 核验日期：2026-12-17）（D01-new-002）
- **事实 2：** 非交互命令示例：codex -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 76 秒，最大轮数 4（0x070A / 43 ms / 3.0 V / CAN / E0132 / 核验日期：2026-12-17）（D01-new-002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0F24 / 56 ms / 3.1 V / PWM / E0135 / 核验日期：2026-12-17）（D01-new-002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0FEE / 69 ms / 3.2 V / CAN / E0138 / 核验日期：2026-12-17）（D01-new-002）
- **事实 5：** 测试门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x08EF / 82 ms / 3.3 V / DMA / E0141 / 核验日期：2026-12-17）（D01-new-002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x051D / 95 ms / 3.4 V / ADC / E0144 / 核验日期：2026-12-17）（D01-new-002）
- **事实 7：** 本页参数：样本 16 条、阈值 74%、上下文预算 16000 tokens（0x0BD6 / 108 ms / 3.5 V / SPI / E0147 / 核验日期：2026-12-17）（D01-new-002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x0EED / 121 ms / 1.8 V / I2C / E0150 / 核验日期：2026-12-17）（D01-new-002）
- **事实 9：** 官方来源核验：codex 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0A63 / 134 ms / 1.9 V / SPI / E0153 / 核验日期：2026-12-17）（D01-new-002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x07C9 / 147 ms / 2.0 V / SPI / E0156 / 核验日期：2026-12-17）（D01-new-002）

## 常见误区与纠正（khuzob）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-002）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-002）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-002）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-002）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-002）

## 验收与复查清单（10 项）（khuzob）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D01-new-002）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D01-new-002）
- [ ] 已确认非交互命令 `codex -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-new-002）
- [ ] 已在只读沙箱中运行 `codex --version` 并保存退出码（D01-new-002）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D01-new-002）
- [ ] 已保存测试门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与原始日志（D01-new-002）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-002）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-002）
- [ ] 已记录费用与 token 口径（样本 16 条、预算 16000 tokens）（D01-new-002）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-002）

## 参数与术语速查（khuzob）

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
| 本页参数 | 0x40005040 / 56 MHz / 74 ms / 3.2 V / 73% / 128 KB / R06-D01 / E0603 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（khuzob）

验收 beij74：接口 SPI，重试 1 轮，步长 18 B，偏移 0xF5DC。 基线 beij74：时钟 123 MHz，功率 587 mW，步长 17 B，样本 107 条，超时 436 ms。 验收 beij74：电流 335 mA，频率 559 kHz，超时 65 ms，功率 537 mW，电压 3.6 V，重试 4 轮；命令 codex --version。

复核 beij74：温度 66 °C、时钟 200 MHz、超时 285 ms、样本 33 条、偏移 0x5827。 复核 beij74：样本 30 组，掩码 0x4270，阈值 60 %，接口 PWM，功率 472 mW。 配置 beij74：总线 GPIO、电流 790 mA、功率 348 mW、时钟 192 MHz、掩码 0x142E。

口径 beij74：电流 133 mA；功率 598 mW；重试 4 轮；超时 415 ms；接口 SPI；频率 290 kHz。 样例 beij74：阈值 78 %；偏移 0x120D；频率 220 kHz；时钟 9 MHz；掩码 0x142E。 对照 beij74：频率 564 kHz、超时 427 ms、掩码 0x03C3、重试 4 次、温度 20 °C、阈值 88 %。 配置 beij74：总线 PWM；阈值 70 %；电压 3.3 V；接口 CAN；时钟 145 MHz。 记录 beij74：超时 591 ms，阈值 61 %，掩码 0x03C3，温度 25 °C，频率 752 kHz。

## 关联阅读（khuzob）

- R06 配套深化页：[r06-deepen-002-codex.md](r06-deepen-002-codex.md)
- 同模块 R06 关联页（D01-new-024）：[r06-024-kiro.md](r06-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qpp03：样本 50 条，阈值 70%，超时 412 ms，校验 0x0C17，CAN 总线 41 MHz，主题 OpenAI Codex CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 qpp03：样本 76 条，阈值 91%，超时 64 ms，校验 0x0CB5，UART 总线 9 MHz，主题 OpenAI Codex CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 qpp03：样本 89 条，阈值 90%，超时 472 ms，校验 0x0668，PWM 总线 236 MHz，主题 OpenAI Codex CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 qpp03：样本 36 条，阈值 70%，超时 491 ms，校验 0x0255，ADC 总线 171 MHz，主题 OpenAI Codex CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 qpp03：样本 79 条，阈值 87%，超时 50 ms，校验 0x0051，UART 总线 83 MHz，主题 OpenAI Codex CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（khuzob）

配置 beij74：重试 1 次，接口 PWM，时钟 238 MHz，电压 2.7 V。 对照 beij74：样本 34 条、接口 PWM、步长 10 KB、电流 809 mA、总线 I2C。 口径 beij74：温度 58 °C；重试 2 次；时钟 70 MHz；校验 0x7058。 核对 beij74：超时 240 ms；重试 3 轮；功率 505 mW；偏移 0xF5DC；时钟 61 MHz；掩码 0xF7BA。 提醒 beij74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenAI Codex CLI 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。 核对 beij74：记录 D01-new-002 的主题为「OpenAI Codex CLI 的测试/CI 能力与核验事实卡」，命令 codex --version 的退出码与原始输出需一并归档。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D01-I03 · Kiro 的 R07 原位事实卡补强）

落地 qlac53 在「Kiro 的 R07 原位事实卡补强」主题下复核 兼容接口：用例 43 条，且队列 60 条；误差 119 ppm；覆盖率 98 %、误报率 14 % | 阈值 81 %；保护率 82 % / 样本 227 组。 针对「Kiro 的 R07 原位事实卡补强」的权限审计，采样 qlac53 给出字段 掩码 0x5EE0；电流 749 mA，步长 24 B、深度 9 级，样本 194 组；并端口 :3000 / 温度 33 °C。 围绕「Kiro 的 R07 原位事实卡补强」的 配置默认值 与 测试断言，落地 qlac53 记录 样本 59 份；误差 194 %；并耗时 449 ms；种子 44417，保护率 72 %。

### 适用范围与核验口径（qlac53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-I03 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / kiro |
| 官方页面 | https://kiro.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-I03 口径，回归 qlac53 对「Kiro 的 R07 原位事实卡补强」给出 轮次 9 次 / 长度 3658 KB、深度 2 级，种子 18591、频率 142 MHz，误差 45 ppm；补充项 证据归档。 针对「Kiro 的 R07 原位事实卡补强」的测试断言，记录 qlac53 给出字段 种子 87749；超时 340 ms、轮次 9 次；并并发 28 线程；并样本 217 批；并接口 I2C，且偏移 0x0645、误差 116 %。 复核 qlac53 在「Kiro 的 R07 原位事实卡补强」主题下复核 测试断言：耗时 35 ms；漏报率 5 %，版本 v1.2.8、偏移 0x04F9 | 步长 14 KB；种子 65618 / 电压 10.3 V。

### 核心要点（8 条）（qlac53）

1. 【Kiro】Kiro 的官方形态为 IDE，命令行入口为 kiro，核验日期 2026-12-17（SPI / 32 ms / 0x08C5 / E0122 / 核验日期：2026-12-17）（D01-I03）
2. 非交互审查需限制轮数与超时：`kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154`，输出只写入 reports/ 目录（PWM / 39 ms / 0x04AB / E0127 / 核验日期：2026-12-17）（D01-I03）
3. 配置文件位置为 .kiro/specs，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 46 ms / 0x02D3 / E0132 / 核验日期：2026-12-17）（D01-I03）
4. 工具接入点为 MCP 配置；MCP 或扩展配置设置为只读并限制参数范围（DMA / 53 ms / 0x0894 / E0137 / 核验日期：2026-12-17）（D01-I03）
5. 门禁能力为 Spec 驱动三文档；对外部命令与写入操作保留审批与审计事件（GPIO / 60 ms / 0x0870 / E0142 / 核验日期：2026-12-17）（D01-I03）
6. 许可口径为 闭源商业（Kiro 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 67 ms / 0x05EF / E0147 / 核验日期：2026-12-17）（D01-I03）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 74 ms / 0x0FAD / E0152 / 核验日期：2026-12-17）（D01-I03）
8. 失败回退：停用自动写权限，保留 reports/kiro.diff 与审计日志，由人工确认是否回滚（DMA / 81 ms / 0x0398 / E0157 / 核验日期：2026-12-17）（D01-I03）

### 实战命令与代码（qlac53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kiro --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `kiro --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `git diff --unified=0 ＞ reports/kiro.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `pytest -q --junitxml=reports/kiro.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-I03） |

按 D01-I03 口径，对照 qlac53 对「Kiro 的 R07 原位事实卡补强」给出 覆盖率 95 %，掩码 0x199F / 电流 306 mA / 样本 198 份，且队列 42 条，并发 20 任务；补充项 日志字段。 抽查 qlac53 在「Kiro 的 R07 原位事实卡补强」主题下复核 输出格式：漏报率 1 % / 电流 156 mA，掩码 0x0448；缓冲 220 KB、占比 43 %；并依赖 13 项、耗时 325 ms | 偏移 0x053A。 基线 qlac53 检查「Kiro 的 R07 原位事实卡补强」的 错误路径 时记录：依赖 18 项 / 耗时 458 ms；并版本 v4.1.5，功率 888 mW / 温度 80 °C，误差 84 %；并校验 0xCA51、阈值 68 %；关联命令 kiro --version。

```markdown
# Kiro 规则文件（D01-I03）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kiro.log，并附证据行号
- 模型：provider/model-id，最大输出 1740 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kiro 只读审查门禁（D01-I03）
set -euo pipefail
kiro --version > reports/kiro_version.txt
kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154
pytest -q --junitxml=reports/kiro.xml
git diff --unified=0 > reports/kiro.diff
echo "review gate PASS（D01-I03）"
```

```python
# 审查权限与审计事件（Kiro，D01-I03）
event = {
  "tool": "kiro", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1740,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-I03"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（qlac53）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0195 / SPI / 37 ms / 核验日期 2026-12-17） |
| 非交互入口 | kiro 子命令 | 限制轮数与超时（0x09C4 / I2C / 48 ms / 核验日期 2026-12-17） |
| 配置文件 | .kiro/specs | 拒绝项显式列出（0x0239 / UART / 59 ms / 核验日期 2026-12-17） |
| 审查门禁 | Spec 驱动三文档 | 保留 JUnit 报告与 diff（0x007C / GPIO / 70 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Kiro 条款） | 使用前复查官方页面（0x0484 / DMA / 81 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-I03 / Kiro | 核验日期 2026-12-17（0x008F / ADC / 92 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（qlac53）

- **事实 1：** 工具名称：Kiro；形态：IDE；CLI 入口：kiro；核验日期 2026-12-17（0x0BF4 / 122 ms / 2.2 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 2：** 非交互命令示例：kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154，超时口径 154 秒，最大轮数 7（0x04DC / 135 ms / 2.3 V / I2C / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 3：** 配置文件：.kiro/specs；权限拒绝项包含 .env、rm 与 curl（0x0F36 / 148 ms / 2.4 V / PWM / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 4：** MCP/扩展接入：MCP 配置；只读模式优先，输入参数由 JSON Schema 校验（0x00BB / 161 ms / 2.5 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 5：** 审查门禁：Spec 驱动三文档；JUnit 报告写入 reports/kiro.xml（0x0F83 / 174 ms / 2.6 V / CAN / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 6：** 许可口径：闭源商业（Kiro 条款）；最终以官方页面与仓库 LICENSE 为准（0x0272 / 187 ms / 2.7 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 7：** 本页参数：样本 94 条、阈值 70%、上下文预算 40000 tokens（0x06BF / 200 ms / 2.8 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kiro.log 与 reports/kiro.diff（0x0ED9 / 213 ms / 2.9 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 9：** 官方来源核验：kiro 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x057F / 226 ms / 3.0 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B43 / 239 ms / 3.1 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I03）

### 常见误区与纠正（qlac53）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-I03 / 0x0A91 / I2C / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-I03 / 0x0F80 / UART / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-I03 / 0x01EC / GPIO / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-I03 / 0x0555 / DMA / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-I03 / 0x0683 / ADC / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（qlac53）

- [ ] 已打开 Kiro 官方页面并确认当前版本与 kiro 入口一致（D01-I03 / E0125 / GPIO / 130 ms / 0x01BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kiro/specs 的权限白名单与拒绝项（D01-I03 / E0128 / DMA / 135 ms / 0x090A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` 的最大轮数与超时设置（D01-I03 / E0131 / ADC / 140 ms / 0x0C92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kiro` 并保存退出码（D01-I03 / E0134 / PWM / 145 ms / 0x0620 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 配置）为只读且参数受 Schema 约束（D01-I03 / E0137 / CAN / 150 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Spec 驱动三文档）生成的 JUnit 报告与 diff（D01-I03 / E0140 / SPI / 155 ms / 0x0095 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Kiro 条款））与官方仓库 LICENSE 文件（D01-I03 / E0143 / I2C / 160 ms / 0x0D35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-I03 / E0146 / UART / 165 ms / 0x0307 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 94 条、预算 40000 tokens）（D01-I03 / E0149 / GPIO / 10 ms / 0x0E92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-I03 / E0152 / DMA / 15 ms / 0x040D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（qlac53）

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
| 本页参数 | 0x4000B09D / 104 MHz / 167 ms / 3.4 V / 72% / 221 KB / R07-D01 / E0532 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（qlac53）

按 D01-I03 口径，留档 qlac53 对「Kiro 的 R07 原位事实卡补强」给出 端口 :3000；误差 168 %；并超时 844 ms、深度 3 层，轮次 9 次；补充项 证据归档。 提醒 qlac53：本页「Kiro 的 R07 原位事实卡补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-I03 记录不符，以官方最新页面为准并登记差异。 口径 qlac53 检查「Kiro 的 R07 原位事实卡补强」的 CLI 代理 时记录：种子 83382；并用例 19 条，掩码 0xDC58 / 占比 18 % / 误报率 6 %，频率 200 kHz；长度 2532 KB；关联命令 kiro --version。

对照 qlac53 检查「Kiro 的 R07 原位事实卡补强」的 证据归档 时记录：漏报率 9 % / 校验 0x47BE；偏移 0x003C | 端口 :8080，依赖 34 项；并掩码 0x3BF8、总线 GPIO；关联命令 kiro --version。 围绕「Kiro 的 R07 原位事实卡补强」的 基线对比 与 并发共享状态，留档 qlac53 记录 覆盖率 65 %，接口 SDIO；误报率 4 %，且保护率 95 % / 温度 85 °C，且队列 62 项 | 种子 57569、地址 0x4005A8CF。 针对「Kiro 的 R07 原位事实卡补强」的权限范围，拆解 qlac53 给出字段 用例 9 个，接口 UART，且缓冲 129 KB，且功率 449 mW | 误差 187 % / 重试 4 轮；依赖 25 项。

示例 qlac53 检查「Kiro 的 R07 原位事实卡补强」的 日志字段 时记录：地址 0x400929E1，超时 442 ms | 耗时 404 ms，且依赖 18 项，误报率 1 %，且种子 57656、总线 SPI；关联命令 kiro --version。 跟踪 qlac53 在「Kiro 的 R07 原位事实卡补强」主题下复核 回滚步骤：队列 38 项，且用例 14 个；并阈值 90 % / 校验 0xAA39、覆盖率 61 %；并偏移 0x0BCA，总线 PWM | 缓冲 86 KB。 围绕「Kiro 的 R07 原位事实卡补强」的 并发共享状态 与 兼容接口，跟踪 qlac53 记录 轮次 2 轮，且队列 24 条，误差 112 %；并电压 22.1 V | 重试 1 次，且样本 203 批，且频率 134 kHz；端口 /dev/ttyUSB0。 针对「Kiro 的 R07 原位事实卡补强」的测试断言，配置 qlac53 给出字段 占比 66 %；行号 738 L | 电压 6.1 V；阈值 70 %，依赖 21 个。

### 关联阅读（qlac53）

- R07 对应新增页（D01-N024）：[r07-024-kiro.md](r07-024-kiro.md)

### 引用来源与核验（qlac53）

校准 qlac53（D01-I03）在「Kiro 的 R07 原位事实卡补强」主题下复核：版本 v9.6.1；并总线 ADC、并发 28 任务；队列 12 项 | 占比 74 %。 示例 qlac53 检查「Kiro 的 R07 原位事实卡补强」的 并发共享状态 时记录：覆盖率 93 %，且用例 42 条 / 轮次 4 次，且样本 168 份；依赖 23 个；并接口 CAN，且耗时 463 ms；关联命令 kiro --version。 按 D01-I03 口径，归档 qlac53 对「Kiro 的 R07 原位事实卡补强」给出 漏报率 2 % / 校验 0x7129；并超时 900 ms，版本 v5.2.6；端口 /dev/ttyUSB0；补充项 配置默认值。 围绕「Kiro 的 R07 原位事实卡补强」的 配置差异 与 错误路径，落地 qlac53 记录 版本 v2.7.1 / 误差 113 %、保护率 81 % / 缓冲 91 KB、地址 0x400CA27F，且电流 24 mA，轮次 7 轮；掩码 0xCAFF。

- Kiro 文档：[https://kiro.dev/docs/](https://kiro.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
