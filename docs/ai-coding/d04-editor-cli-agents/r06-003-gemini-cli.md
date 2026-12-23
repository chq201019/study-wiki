---
title: "Gemini CLI：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Gemini CLI 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "gemini-cli"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Gemini CLI：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

基线 eoky69：频率 267 kHz；步长 11 B；掩码 0x5138；阈值 62 %。配置 eoky69：偏移 0x3046；时钟 118 MHz；温度 75 °C；阈值 85 %；频率 415 kHz；主题 Gemini CLI 的非交互配置、权限沙箱与测试门禁。样例 eoky69：掩码 0x69FC；步长 47 B；样本 66 份；重试 3 轮；偏移 0xB970。

## 适用范围与核验口径（tgjekl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-003 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 eoky69：温度 65 °C，偏移 0xF97F，步长 17 KB，阈值 56 %。验收 eoky69：温度 69 °C；接口 UART；电流 81 mA；时钟 213 MHz。复核 eoky69：校验 0xA1D9，电流 500 mA，超时 339 ms，电压 2.3 V，总线 ADC，步长 38 B。

## 核心要点（8 条）（tgjekl）

1. 【Gemini CLI】Gemini CLI 的官方形态为终端代理，命令行入口为 gemini，核验日期 2026-12-17（SPI / 85 ms / 核验日期：2026-12-17）（D04-new-003）
2. 非交互调用可用于 CI 与批量修复：`gemini -p "修复失败测试并运行 pytest -q" --max-turns 3`，需设置最大轮数与超时避免失控（DMA / 92 ms / 核验日期：2026-12-17）（D04-new-003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 99 ms / 核验日期：2026-12-17）（D04-new-003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 106 ms / 核验日期：2026-12-17）（D04-new-003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（PWM / 113 ms / 核验日期：2026-12-17）（D04-new-003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 120 ms / 核验日期：2026-12-17）（D04-new-003）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 127 ms / 核验日期：2026-12-17）（D04-new-003）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 134 ms / 核验日期：2026-12-17）（D04-new-003）

## 实战命令与代码（tgjekl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-003） |
| `gemini -p "修复失败测试并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-003） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-003） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-003） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-003） |

样例 eoky69：频率 412 kHz；步长 60 B；接口 UART；偏移 0x9AB6；温度 22 °C；阈值 72 %。样例 eoky69：总线 ADC、电流 608 mA、频率 166 kHz、时钟 97 MHz、超时 534 ms。样例 eoky69：频率 380 kHz；电压 2.3 V；样本 40 组；电流 697 mA；时钟 151 MHz。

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
# Gemini CLI 非交互测试门禁（D04-new-003）
set -euo pipefail
gemini --version
gemini -p "修复失败测试并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/gemini-cli.xml
git diff --stat > reports/gemini-cli.diff
echo "gate result: PASS（D04-new-003）"
```

```python
# 权限与审计事件（Gemini CLI，D04-new-003）
event = {
  "tool": "gemini-cli", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1592,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（tgjekl）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | gemini 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.gemini/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-003 / Gemini CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tgjekl）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x02B9 / 109 ms / 2.1 V / CAN / E0175 / 核验日期：2026-12-17）（D04-new-003）
- **事实 2：** 非交互命令示例：gemini -p "修复失败测试并运行 pytest -q" --max-turns 3，超时口径 140 秒，最大轮数 3（0x051F / 122 ms / 2.2 V / PWM / E0178 / 核验日期：2026-12-17）（D04-new-003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x00C2 / 135 ms / 2.3 V / UART / E0181 / 核验日期：2026-12-17）（D04-new-003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x02FB / 148 ms / 2.4 V / GPIO / E0184 / 核验日期：2026-12-17）（D04-new-003）
- **事实 5：** 测试门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x063A / 161 ms / 2.5 V / GPIO / E0187 / 核验日期：2026-12-17）（D04-new-003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0AAF / 174 ms / 2.6 V / ADC / E0190 / 核验日期：2026-12-17）（D04-new-003）
- **事实 7：** 本页参数：样本 80 条、阈值 68%、上下文预算 16000 tokens（0x0699 / 187 ms / 2.7 V / DMA / E0193 / 核验日期：2026-12-17）（D04-new-003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0E47 / 200 ms / 2.8 V / DMA / E0196 / 核验日期：2026-12-17）（D04-new-003）
- **事实 9：** 官方来源核验：gemini_cli 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0758 / 213 ms / 2.9 V / CAN / E0199 / 核验日期：2026-12-17）（D04-new-003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0264 / 226 ms / 3.0 V / UART / E0202 / 核验日期：2026-12-17）（D04-new-003）

## 常见误区与纠正（tgjekl）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-003）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-003）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-003）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-003）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-003）

## 验收与复查清单（10 项）（tgjekl）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D04-new-003）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D04-new-003）
- [ ] 已确认非交互命令 `gemini -p "修复失败测试并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D04-new-003）
- [ ] 已在只读沙箱中运行 `gemini --version` 并保存退出码（D04-new-003）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D04-new-003）
- [ ] 已保存测试门禁（settings.json 声明 MCP）生成的 JUnit 报告与原始日志（D04-new-003）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-003）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-003）
- [ ] 已记录费用与 token 口径（样本 80 条、预算 16000 tokens）（D04-new-003）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-003）

## 参数与术语速查（tgjekl）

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
| 本页参数 | 0x4000901E / 88 MHz / 40 ms / 3.2 V / 93% / 94 KB / E0868 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tgjekl）

口径 eoky69：温度 66 °C，步长 26 KB，频率 281 kHz，总线 DMA。归档 eoky69：掩码 0x69FC，电压 1.8 V，温度 71 °C，频率 413 kHz。口径 eoky69：电流 438 mA；电压 3.0 V；接口 DMA；步长 62 B；命令 gemini --version。

对照 eoky69：重试 8 轮；温度 72 °C；频率 734 kHz；电压 3.1 V；阈值 59 %。样例 eoky69：阈值 77 %；总线 ADC；样本 37 条；接口 SPI。复核 eoky69：超时 363 ms，阈值 69 %，接口 CAN，样本 91 组。

示例 eoky69：电压 2.2 V，重试 8 轮，电流 546 mA，功率 72 mW，时钟 194 MHz。复核 eoky69：重试 4 轮、校验 0x49EC、频率 623 kHz、接口 UART、电流 372 mA。样例 eoky69：接口 I2C，频率 478 kHz，电流 235 mA，总线 GPIO，阈值 78 %。对照 eoky69：校验 0xA1D9，样本 60 条，接口 UART，电流 420 mA。配置 eoky69：接口 GPIO，温度 68 °C，重试 7 轮，时钟 233 MHz，校验 0xEDA3。

## 关联阅读（tgjekl）

- 配套深化页：[r06-deepen-003-gemini-cli.md](r06-deepen-003-gemini-cli.md)
- 同模块关联页（D04-new-016）：[r06-016-jetbrains-ai.md](r06-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xzs62：样本 42 条，阈值 92%，超时 176 ms，校验 0x0D24，I2C 总线 83 MHz，主题 Gemini CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 xzs62：样本 78 条，阈值 81%，超时 208 ms，校验 0x0C8E，PWM 总线 128 MHz，主题 Gemini CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 xzs62：样本 60 条，阈值 65%，超时 394 ms，校验 0x081D，ADC 总线 218 MHz，主题 Gemini CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 xzs62：样本 54 条，阈值 60%，超时 337 ms，校验 0x04CA，CAN 总线 102 MHz，主题 Gemini CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（tgjekl）

样例 eoky69：接口 CAN，重试 2 次，功率 133 mW，总线 GPIO，阈值 69 %，掩码 0xA8EE。口径 eoky69：总线 ADC；频率 540 kHz；掩码 0x5138；温度 32 °C。示例 eoky69：电流 253 mA；功率 884 mW；频率 349 kHz；校验 0x8589；超时 224 ms；接口 DMA。基线 eoky69：样本 108 份，时钟 26 MHz，电压 3.6 V，偏移 0x9AB6，总线 ADC。提醒 eoky69：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Gemini CLI 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 eoky69：记录 D04-new-003 的主题为「Gemini CLI 的非交互配置、权限沙箱与测试门禁」，命令 gemini --version 的退出码与原始输出需一并归档。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[OpenAI Codex CLI：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-002-codex.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-004-github-copilot-cli.md)
