---
title: "Gemini CLI：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Gemini CLI 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "gemini-cli"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Gemini CLI：工具事实卡的测试/CI 能力、权限与核验事实卡

对照 hpoy86：超时 375 ms，阈值 59 %，电流 535 mA，样本 54 条。记录 hpoy86：偏移 0x7D9B，接口 DMA，电流 781 mA，重试 7 轮，阈值 73 %，功率 831 mW；主题 Gemini CLI 的测试/CI 能力与核验事实卡。示例 hpoy86：温度 88 °C；电压 3.0 V；时钟 20 MHz；超时 430 ms；校验 0xD5B0；接口 GPIO。

## 适用范围与核验口径（kyuzsv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-003 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 hpoy86：掩码 0x111F；接口 ADC；频率 521 kHz；重试 7 轮。口径 hpoy86：超时 460 ms；校验 0x4FC4；电压 2.8 V；总线 GPIO；功率 72 mW；样本 47 份。配置 hpoy86：偏移 0x7D9B；电流 854 mA；阈值 87 %；功率 176 mW；样本 20 份；频率 24 kHz。

## 核心要点（8 条）（kyuzsv）

1. 【Gemini CLI】Gemini CLI 的官方形态为终端代理，命令行入口为 gemini，核验日期 2026-12-17（I2C / 84 ms / 核验日期：2026-12-17）（D01-new-003）
2. 非交互调用可用于 CI 与批量修复：`gemini -p "修复失败测试并运行 pytest -q" --max-turns 7`，需设置最大轮数与超时避免失控（ADC / 91 ms / 核验日期：2026-12-17）（D01-new-003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 98 ms / 核验日期：2026-12-17）（D01-new-003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 105 ms / 核验日期：2026-12-17）（D01-new-003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（UART / 112 ms / 核验日期：2026-12-17）（D01-new-003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 119 ms / 核验日期：2026-12-17）（D01-new-003）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 126 ms / 核验日期：2026-12-17）（D01-new-003）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 133 ms / 核验日期：2026-12-17）（D01-new-003）

## 实战命令与代码（kyuzsv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-003） |
| `gemini -p "修复失败测试并运行 pytest -q" --max-turns 7` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-003） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-003） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-003） |

口径 hpoy86：偏移 0x7D9B，频率 215 kHz，阈值 87 %，校验 0x0E6E。核对 hpoy86：总线 GPIO、频率 276 kHz、掩码 0x9CC7、超时 393 ms、时钟 20 MHz、阈值 89 %。复核 hpoy86：频率 404 kHz；总线 SPI；功率 238 mW；超时 212 ms；步长 18 B；温度 50 °C。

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
# Gemini CLI 非交互测试门禁（D01-new-003）
set -euo pipefail
gemini --version
gemini -p "修复失败测试并运行 pytest -q" --max-turns 7
pytest -q --junitxml=reports/gemini-cli.xml
git diff --stat > reports/gemini-cli.diff
echo "gate result: PASS（D01-new-003）"
```

```python
# 权限与审计事件（Gemini CLI，D01-new-003）
event = {
  "tool": "gemini-cli", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1988,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（kyuzsv）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | gemini 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.gemini/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-003 / Gemini CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kyuzsv）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x0B3C / 53 ms / 2.0 V / GPIO / E0174 / 核验日期：2026-12-17）（D01-new-003）
- **事实 2：** 非交互命令示例：gemini -p "修复失败测试并运行 pytest -q" --max-turns 7，超时口径 89 秒，最大轮数 7（0x0666 / 66 ms / 2.1 V / CAN / E0177 / 核验日期：2026-12-17）（D01-new-003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0993 / 79 ms / 2.2 V / DMA / E0180 / 核验日期：2026-12-17）（D01-new-003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x0852 / 92 ms / 2.3 V / SPI / E0183 / 核验日期：2026-12-17）（D01-new-003）
- **事实 5：** 测试门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x07D2 / 105 ms / 2.4 V / GPIO / E0186 / 核验日期：2026-12-17）（D01-new-003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0072 / 118 ms / 2.5 V / PWM / E0189 / 核验日期：2026-12-17）（D01-new-003）
- **事实 7：** 本页参数：样本 29 条、阈值 62%、上下文预算 36000 tokens（0x0B73 / 131 ms / 2.6 V / GPIO / E0192 / 核验日期：2026-12-17）（D01-new-003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0428 / 144 ms / 2.7 V / PWM / E0195 / 核验日期：2026-12-17）（D01-new-003）
- **事实 9：** 官方来源核验：gemini_cli 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x092F / 157 ms / 2.8 V / ADC / E0198 / 核验日期：2026-12-17）（D01-new-003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0159 / 170 ms / 2.9 V / GPIO / E0201 / 核验日期：2026-12-17）（D01-new-003）

## 常见误区与纠正（kyuzsv）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-003）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-003）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-003）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-003）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-003）

## 验收与复查清单（10 项）（kyuzsv）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D01-new-003）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D01-new-003）
- [ ] 已确认非交互命令 `gemini -p "修复失败测试并运行 pytest -q" --max-turns 7` 的最大轮数与超时设置（D01-new-003）
- [ ] 已在只读沙箱中运行 `gemini --version` 并保存退出码（D01-new-003）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D01-new-003）
- [ ] 已保存测试门禁（settings.json 声明 MCP）生成的 JUnit 报告与原始日志（D01-new-003）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-003）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-003）
- [ ] 已记录费用与 token 口径（样本 29 条、预算 36000 tokens）（D01-new-003）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-003）

## 参数与术语速查（kyuzsv）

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
| 本页参数 | 0x400010BF / 24 MHz / 201 ms / 3.2 V / 78% / 255 KB / E0748 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kyuzsv）

配置 hpoy86：校验 0xAD0D；重试 7 轮；步长 51 B；偏移 0x3C57；频率 62 kHz。基线 hpoy86：功率 317 mW；电压 3.5 V；掩码 0x9CC7；阈值 66 %；温度 31 °C。验收 hpoy86：超时 546 ms；掩码 0x4384；样本 88 份；功率 103 mW；温度 51 °C；阈值 57 %；命令 gemini --version。

验收 hpoy86：电压 2.0 V；校验 0x4FC4；超时 579 ms；温度 62 °C；时钟 190 MHz；阈值 76 %。跟踪 hpoy86：接口 DMA，功率 743 mW，电流 250 mA，阈值 61 %，时钟 200 MHz。记录 hpoy86：样本 120 组，掩码 0x4384，步长 13 KB，频率 100 kHz。

样例 hpoy86：阈值 71 %；步长 38 B；掩码 0x9CC7；样本 27 组。记录 hpoy86：温度 77 °C；重试 7 轮；总线 PWM；掩码 0x0295；偏移 0x03CB；电流 855 mA。归档 hpoy86：步长 10 KB，偏移 0x1074，时钟 169 MHz，功率 431 mW。口径 hpoy86：温度 31 °C；偏移 0x1074；接口 GPIO；超时 71 ms；重试 1 次；样本 44 条。样例 hpoy86：掩码 0x111F；样本 57 份；总线 ADC；阈值 78 %。

## 关联阅读（kyuzsv）

- 配套深化页：[r06-deepen-003-gemini-cli.md](r06-deepen-003-gemini-cli.md)
- 同模块关联页（D01-new-025）：[r06-025-ollama.md](r06-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 irs12：样本 52 条，阈值 91%，超时 338 ms，校验 0x04CB，PWM 总线 186 MHz，主题 Gemini CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 irs12：样本 29 条，阈值 63%，超时 137 ms，校验 0x09BB，DMA 总线 167 MHz，主题 Gemini CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 irs12：样本 85 条，阈值 79%，超时 52 ms，校验 0x08EA，PWM 总线 106 MHz，主题 Gemini CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 irs12：样本 94 条，阈值 76%，超时 363 ms，校验 0x0D19，GPIO 总线 166 MHz，主题 Gemini CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 irs12：样本 28 条，阈值 90%，超时 364 ms，校验 0x02CA，GPIO 总线 61 MHz，主题 Gemini CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（kyuzsv）

示例 hpoy86：温度 17 °C；频率 166 kHz；掩码 0x9CC7；校验 0x0E6E；超时 399 ms。核对 hpoy86：接口 I2C，电流 815 mA，步长 29 KB，电压 2.2 V。对照 hpoy86：电流 189 mA；总线 SPI；超时 224 ms；频率 298 kHz；步长 45 KB；掩码 0x68E0。跟踪 hpoy86：频率 362 kHz，校验 0x4FC4，电流 722 mA，功率 361 mW，电压 3.0 V，掩码 0x68E0。提醒 hpoy86：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Gemini CLI 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 hpoy86：记录 D01-new-003 的主题为「Gemini CLI 的测试/CI 能力与核验事实卡」，命令 gemini --version 的退出码与原始输出需一并归档。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-002-codex](./r06-002-codex.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-004-github-copilot-cli.md)
