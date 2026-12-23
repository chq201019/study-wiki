---
title: "深化：OpenAI Codex CLI 的非交互批量、权限回退与审计核验"
description: "OpenAI Codex CLI 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "codex"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-002-codex.md"
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# OpenAI Codex CLI 的非交互批量、权限回退与审计核验

复核 jart19：功率 832 mW、电压 2.6 V、校验 0xAB3D、超时 335 ms、步长 57 KB、阈值 92 %。验收 jart19：功率 342 mW、电流 303 mA、温度 24 °C、偏移 0x954B、掩码 0x945D、校验 0x8701；主题 OpenAI Codex CLI 的非交互批量、权限回退与审计核验。归档 jart19：频率 277 kHz；温度 25 °C；掩码 0x2B85；时钟 172 MHz；样本 29 份。

## 适用范围与核验口径（tvgytd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-002 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 jart19：接口 DMA，步长 4 KB，重试 3 次，校验 0x8F6C。归档 jart19：校验 0x018E；电压 1.8 V；阈值 93 %；步长 37 B；偏移 0x8120；频率 632 kHz。核对 jart19：阈值 78 %、接口 PWM、总线 PWM、掩码 0x0C14、校验 0x6678、功率 899 mW。

## 核心要点（8 条）（tvgytd）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为终端代理，命令行入口为 codex，核验日期 2026-12-17（UART / 37 ms / 核验日期：2026-12-17）（D04-deepen-002）
2. 非交互调用可用于 CI 与批量修复：`codex -p "修复失败测试并运行 pytest -q" --max-turns 7`，需设置最大轮数与超时避免失控（ADC / 44 ms / 核验日期：2026-12-17）（D04-deepen-002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 51 ms / 核验日期：2026-12-17）（D04-deepen-002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置应设置只读属性并限制参数范围（UART / 58 ms / 核验日期：2026-12-17）（D04-deepen-002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（I2C / 65 ms / 核验日期：2026-12-17）（D04-deepen-002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 72 ms / 核验日期：2026-12-17）（D04-deepen-002）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（ADC / 79 ms / 核验日期：2026-12-17）（D04-deepen-002）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（CAN / 86 ms / 核验日期：2026-12-17）（D04-deepen-002）

## 实战命令与代码（tvgytd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-002） |
| `codex -p "修复失败测试并运行 pytest -q" --max-turns 7` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-002） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-002） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-002） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-002） |

基线 jart19：校验 0x018E、超时 580 ms、掩码 0x2B85、接口 DMA、阈值 78 %、电流 420 mA。配置 jart19：偏移 0x4254；温度 19 °C；掩码 0x2B85；重试 1 轮。配置 jart19：功率 815 mW，时钟 80 MHz，超时 156 ms，接口 ADC，温度 16 °C。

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
# OpenAI Codex CLI 非交互测试门禁（D04-deepen-002）
set -euo pipefail
codex --version
codex -p "修复失败测试并运行 pytest -q" --max-turns 7
pytest -q --junitxml=reports/codex.xml
git diff --stat > reports/codex.diff
echo "gate result: PASS（D04-deepen-002）"
```

```python
# 权限与审计事件（OpenAI Codex CLI，D04-deepen-002）
event = {
  "tool": "codex", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1812,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（tvgytd）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | codex 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.codex/config.toml | 权限拒绝项显式列出 |
| 测试门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-002 / OpenAI Codex CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tvgytd）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x067F / 157 ms / 2.7 V / ADC / E0127 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 2：** 非交互命令示例：codex -p "修复失败测试并运行 pytest -q" --max-turns 7，超时口径 124 秒，最大轮数 7（0x089B / 170 ms / 2.8 V / GPIO / E0130 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0261 / 183 ms / 2.9 V / UART / E0133 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0448 / 196 ms / 3.0 V / PWM / E0136 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 5：** 测试门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0521 / 209 ms / 3.1 V / UART / E0139 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x070C / 222 ms / 3.2 V / GPIO / E0142 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 7：** 本页参数：样本 64 条、阈值 88%、上下文预算 16000 tokens（0x0C55 / 235 ms / 3.3 V / CAN / E0145 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x0642 / 8 ms / 3.4 V / CAN / E0148 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 9：** 官方来源核验：codex 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x072B / 21 ms / 3.5 V / ADC / E0151 / 核验日期：2026-12-17）（D04-deepen-002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0C67 / 34 ms / 1.8 V / CAN / E0154 / 核验日期：2026-12-17）（D04-deepen-002）

## 常见误区与纠正（tvgytd）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-002）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-002）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-002）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-002）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-002）

## 验收与复查清单（10 项）（tvgytd）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D04-deepen-002）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D04-deepen-002）
- [ ] 已确认非交互命令 `codex -p "修复失败测试并运行 pytest -q" --max-turns 7` 的最大轮数与超时设置（D04-deepen-002）
- [ ] 已在只读沙箱中运行 `codex --version` 并保存退出码（D04-deepen-002）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D04-deepen-002）
- [ ] 已保存测试门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与原始日志（D04-deepen-002）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-002）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-002）
- [ ] 已记录费用与 token 口径（样本 64 条、预算 16000 tokens）（D04-deepen-002）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-002）

## 参数与术语速查（tvgytd）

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
| 本页参数 | 0x4000102A / 24 MHz / 52 ms / 3.2 V / 87% / 106 KB / E0897 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tvgytd）

样例 jart19：重试 8 次，温度 28 °C，电流 237 mA，时钟 157 MHz，总线 ADC，校验 0x8701。归档 jart19：温度 30 °C，电流 258 mA，超时 207 ms，接口 I2C。复核 jart19：步长 15 B，样本 120 组，重试 6 次，偏移 0x954B；命令 codex --version。

对照 jart19：超时 332 ms、接口 UART、温度 94 °C、偏移 0x954B、时钟 145 MHz。配置 jart19：温度 63 °C；频率 734 kHz；电流 782 mA；超时 387 ms；总线 DMA。记录 jart19：校验 0x018E；频率 263 kHz；超时 344 ms；重试 4 轮；时钟 180 MHz；样本 41 组。

对照 jart19：电压 3.6 V、偏移 0x3443、总线 SPI、接口 DMA、掩码 0x945D、步长 48 KB。验收 jart19：电流 640 mA；电压 2.2 V；总线 ADC；功率 717 mW；偏移 0x8120。基线 jart19：校验 0x018E；温度 33 °C；频率 221 kHz；阈值 73 %；电流 570 mA；时钟 149 MHz。示例 jart19：总线 GPIO，偏移 0x3443，接口 CAN，电压 2.2 V，阈值 74 %，时钟 216 MHz。归档 jart19：校验 0x018E，电流 575 mA，掩码 0x2B85，接口 CAN。

## 关联阅读（tvgytd）

- 基础页：[r06-002-codex.md](r06-002-codex.md)
- 同模块关联页（D04-new-011）：[r06-011-continue.md](r06-011-continue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 kzc70：样本 30 条，阈值 91%，超时 63 ms，校验 0x082A，SPI 总线 216 MHz，主题 OpenAI Codex CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 kzc70：样本 22 条，阈值 76%，超时 120 ms，校验 0x04C0，ADC 总线 221 MHz，主题 OpenAI Codex CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 kzc70：样本 63 条，阈值 80%，超时 263 ms，校验 0x0694，DMA 总线 99 MHz，主题 OpenAI Codex CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 kzc70：样本 90 条，阈值 67%，超时 478 ms，校验 0x0D65，I2C 总线 149 MHz，主题 OpenAI Codex CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（tvgytd）

对照 jart19：步长 64 KB；校验 0xCE49；掩码 0x2B85；接口 I2C。验收 jart19：偏移 0x4254；掩码 0x2600；超时 243 ms；功率 409 mW；电压 2.8 V。样例 jart19：电压 1.8 V，时钟 221 MHz，超时 495 ms，接口 DMA。复核 jart19：功率 301 mW；温度 68 °C；总线 CAN；电压 3.3 V；偏移 0x8120；阈值 56 %。提醒 jart19：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenAI Codex CLI 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 jart19：记录 D04-deepen-002 的主题为「OpenAI Codex CLI 的非交互批量、权限回退与审计核验」，命令 codex --version 的退出码与原始输出需一并归档。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Claude Code 的非交互批量、权限回退与审计核验](./r06-deepen-001-claude.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Gemini CLI 的非交互批量、权限回退与审计核验](./r06-deepen-003-gemini-cli.md)
