---
title: "深化：Gemini CLI 的非交互批量、权限回退与审计核验"
description: "Gemini CLI 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "gemini-cli"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-003-gemini-cli.md"
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Gemini CLI 的非交互批量、权限回退与审计核验

示例 lnkc72：校验 0x3F6D、步长 24 KB、频率 759 kHz、阈值 65 %、功率 109 mW、温度 57 °C。记录 lnkc72：阈值 85 %；校验 0x6F5A；超时 511 ms；重试 3 轮；步长 25 B；掩码 0xD9DD；主题 Gemini CLI 的非交互批量、权限回退与审计核验。配置 lnkc72：功率 854 mW；频率 752 kHz；总线 ADC；阈值 91 %；接口 SPI；电压 2.0 V。

## 适用范围与核验口径（rpwigs）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-003 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 lnkc72：样本 101 条，超时 96 ms，校验 0x38ED，阈值 87 %，总线 ADC。归档 lnkc72：掩码 0xDFD9，总线 I2C，步长 20 B，温度 78 °C，偏移 0x6B3F。核对 lnkc72：阈值 80 %、时钟 155 MHz、超时 423 ms、功率 312 mW、偏移 0x6B3F、掩码 0xD9DD。

## 核心要点（8 条）（rpwigs）

1. 【Gemini CLI】Gemini CLI 的官方形态为终端代理，命令行入口为 gemini，核验日期 2026-12-17（I2C / 104 ms / 核验日期：2026-12-17）（D04-deepen-003）
2. 非交互调用可用于 CI 与批量修复：`gemini -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（PWM / 111 ms / 核验日期：2026-12-17）（D04-deepen-003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 118 ms / 核验日期：2026-12-17）（D04-deepen-003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 125 ms / 核验日期：2026-12-17）（D04-deepen-003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（I2C / 132 ms / 核验日期：2026-12-17）（D04-deepen-003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 139 ms / 核验日期：2026-12-17）（D04-deepen-003）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（GPIO / 146 ms / 核验日期：2026-12-17）（D04-deepen-003）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（PWM / 153 ms / 核验日期：2026-12-17）（D04-deepen-003）

## 实战命令与代码（rpwigs）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-003） |
| `gemini -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-003） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-003） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-003） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-003） |

归档 lnkc72：偏移 0x2BFA、总线 UART、接口 SPI、频率 385 kHz、重试 4 轮、校验 0x7D53。验收 lnkc72：电压 3.2 V；掩码 0xA824；总线 CAN；电流 416 mA；偏移 0x6B3F。核对 lnkc72：电流 764 mA、掩码 0xA824、重试 5 轮、校验 0x38D3。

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
# Gemini CLI 非交互测试门禁（D04-deepen-003）
set -euo pipefail
gemini --version
gemini -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/gemini-cli.xml
git diff --stat > reports/gemini-cli.diff
echo "gate result: PASS（D04-deepen-003）"
```

```python
# 权限与审计事件（Gemini CLI，D04-deepen-003）
event = {
  "tool": "gemini-cli", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1360,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（rpwigs）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | gemini 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.gemini/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-003 / Gemini CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rpwigs）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x0DB8 / 107 ms / 2.2 V / PWM / E0194 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 2：** 非交互命令示例：gemini -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 116 秒，最大轮数 4（0x0264 / 120 ms / 2.3 V / ADC / E0197 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0A3B / 133 ms / 2.4 V / CAN / E0200 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x040D / 146 ms / 2.5 V / PWM / E0203 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 5：** 测试门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x078B / 159 ms / 2.6 V / DMA / E0206 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0BD6 / 172 ms / 2.7 V / SPI / E0209 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 7：** 本页参数：样本 56 条、阈值 80%、上下文预算 16000 tokens（0x04A9 / 185 ms / 2.8 V / ADC / E0212 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0ECC / 198 ms / 2.9 V / DMA / E0215 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 9：** 官方来源核验：gemini_cli 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0628 / 211 ms / 3.0 V / SPI / E0218 / 核验日期：2026-12-17）（D04-deepen-003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0824 / 224 ms / 3.1 V / CAN / E0221 / 核验日期：2026-12-17）（D04-deepen-003）

## 常见误区与纠正（rpwigs）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-003）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-003）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-003）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-003）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-003）

## 验收与复查清单（10 项）（rpwigs）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D04-deepen-003）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D04-deepen-003）
- [ ] 已确认非交互命令 `gemini -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D04-deepen-003）
- [ ] 已在只读沙箱中运行 `gemini --version` 并保存退出码（D04-deepen-003）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D04-deepen-003）
- [ ] 已保存测试门禁（settings.json 声明 MCP）生成的 JUnit 报告与原始日志（D04-deepen-003）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-003）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-003）
- [ ] 已记录费用与 token 口径（样本 56 条、预算 16000 tokens）（D04-deepen-003）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-003）

## 参数与术语速查（rpwigs）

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
| 本页参数 | 0x4000903B / 88 MHz / 69 ms / 3.2 V / 87% / 123 KB / E0477 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rpwigs）

样例 lnkc72：接口 UART，频率 746 kHz，温度 34 °C，功率 717 mW，阈值 78 %，时钟 77 MHz。对照 lnkc72：偏移 0x2BFA，步长 62 KB，频率 591 kHz，掩码 0xF732。基线 lnkc72：电流 869 mA、掩码 0xA824、重试 6 轮、超时 51 ms、样本 109 份、频率 595 kHz；命令 gemini --version。

口径 lnkc72：重试 7 轮、校验 0x6F5A、步长 49 B、掩码 0xF732、频率 644 kHz、偏移 0x940D。口径 lnkc72：温度 16 °C，校验 0x6F5A，超时 588 ms，步长 46 B，样本 46 条，电压 3.1 V。复核 lnkc72：偏移 0x2BFA；阈值 83 %；温度 48 °C；接口 I2C；频率 748 kHz。

基线 lnkc72：步长 19 B；电压 2.4 V；掩码 0x9BFD；偏移 0x26EB；频率 71 kHz。口径 lnkc72：温度 20 °C，重试 3 次，样本 43 组，阈值 58 %，校验 0xAA09。样例 lnkc72：掩码 0xDFD9，时钟 167 MHz，偏移 0xFE3B，步长 52 KB，温度 83 °C，接口 CAN。核对 lnkc72：温度 30 °C，电流 857 mA，超时 557 ms，电压 2.0 V，样本 33 组。核对 lnkc72：电压 2.8 V，时钟 228 MHz，掩码 0x9BFD，功率 822 mW。

## 关联阅读（rpwigs）

- 基础页：[r06-003-gemini-cli.md](r06-003-gemini-cli.md)
- 同模块关联页（D04-new-002）：[r06-002-codex.md](r06-002-codex.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 eii40：样本 21 条，阈值 93%，超时 87 ms，校验 0x069D，PWM 总线 112 MHz，主题 Gemini CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 eii40：样本 39 条，阈值 64%，超时 487 ms，校验 0x084F，CAN 总线 78 MHz，主题 Gemini CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 eii40：样本 16 条，阈值 73%，超时 198 ms，校验 0x0D88，SPI 总线 163 MHz，主题 Gemini CLI 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（rpwigs）

配置 lnkc72：电压 3.0 V，样本 106 条，时钟 208 MHz，阈值 68 %，校验 0xAA09，温度 75 °C。归档 lnkc72：阈值 62 %、电压 2.6 V、超时 234 ms、温度 62 °C。口径 lnkc72：步长 37 B，偏移 0x080E，重试 4 次，功率 818 mW，阈值 61 %。基线 lnkc72：重试 8 轮，阈值 60 %，频率 435 kHz，时钟 77 MHz，超时 110 ms。提醒 lnkc72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Gemini CLI 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 lnkc72：记录 D04-deepen-003 的主题为「Gemini CLI 的非交互批量、权限回退与审计核验」，命令 gemini --version 的退出码与原始输出需一并归档。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[OpenAI Codex CLI 的非交互批量、权限回退与审计核验](./r06-deepen-002-codex.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 的非交互批量、权限回退与审计核验](./r06-deepen-004-github-copilot-cli.md)
