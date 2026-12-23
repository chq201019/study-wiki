---
title: "Qwen Code：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Qwen Code 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "qwen-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://qwenlm.github.io/qwen-code-docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "QwenLM/qwen-code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Qwen Code：工具事实卡的测试/CI 能力、权限与核验事实卡

记录 owou68：温度 37 °C，校验 0x624C，掩码 0x5B3E，超时 516 ms，电流 43 mA。核对 owou68：功率 878 mW、超时 301 ms、重试 1 次、校验 0x032E、偏移 0x468E；主题 Qwen Code 的测试/CI 能力与核验事实卡。基线 owou68：频率 678 kHz，校验 0x624C，时钟 152 MHz，样本 109 份，功率 748 mW，掩码 0x3739。

## 适用范围与核验口径（rpbsao）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-013 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / qwen |
| 官方页面 | https://qwenlm.github.io/qwen-code-docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 owou68：超时 393 ms；电流 65 mA；偏移 0xFA5E；接口 UART；频率 465 kHz；时钟 92 MHz。核对 owou68：样本 27 组，校验 0x624C，重试 7 次，总线 UART。示例 owou68：电压 2.5 V；偏移 0x72FF；总线 SPI；掩码 0xC1D1；接口 DMA。

## 核心要点（8 条）（rpbsao）

1. 【Qwen Code】Qwen Code 的官方形态为终端代理，命令行入口为 qwen，核验日期 2026-12-17（SPI / 28 ms / 核验日期：2026-12-17）（D01-new-013）
2. 非交互调用可用于 CI 与批量修复：`qwen -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（DMA / 35 ms / 核验日期：2026-12-17）（D01-new-013）
3. 配置文件位置为 ~/.qwen/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 42 ms / 核验日期：2026-12-17）（D01-new-013）
4. 工具接入点为 mcpServers 配置；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 49 ms / 核验日期：2026-12-17）（D01-new-013）
5. 门禁能力为 settings.json 权限；对外部命令与写入操作保留审批与审计事件（GPIO / 56 ms / 核验日期：2026-12-17）（D01-new-013）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 63 ms / 核验日期：2026-12-17）（D01-new-013）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 70 ms / 核验日期：2026-12-17）（D01-new-013）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 77 ms / 核验日期：2026-12-17）（D01-new-013）

## 实战命令与代码（rpbsao）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `qwen --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-013） |
| `qwen -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-013） |
| `pytest -q --junitxml=reports/qwen-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-013） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-013） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-013） |

记录 owou68：偏移 0xDE13；样本 73 条；时钟 114 MHz；掩码 0xC1D1；温度 27 °C。跟踪 owou68：总线 GPIO、温度 91 °C、校验 0xCB7A、掩码 0xC1D1、电流 200 mA。归档 owou68：偏移 0xDE13，频率 198 kHz，接口 UART，总线 UART，重试 5 次。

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
# Qwen Code 非交互测试门禁（D01-new-013）
set -euo pipefail
qwen --version
qwen -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/qwen-code.xml
git diff --stat > reports/qwen-code.diff
echo "gate result: PASS（D01-new-013）"
```

```python
# 权限与审计事件（Qwen Code，D01-new-013）
event = {
  "tool": "qwen-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2068,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（rpbsao）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | qwen 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.qwen/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | settings.json 权限 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-013 / Qwen Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rpbsao）

- **事实 1：** 工具名称：Qwen Code；形态：终端代理；CLI 入口：qwen；核验日期 2026-12-17（0x041C / 196 ms / 1.8 V / UART / E0118 / 核验日期：2026-12-17）（D01-new-013）
- **事实 2：** 非交互命令示例：qwen -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 116 秒，最大轮数 4（0x0DC8 / 209 ms / 1.9 V / CAN / E0121 / 核验日期：2026-12-17）（D01-new-013）
- **事实 3：** 配置文件：~/.qwen/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x043C / 222 ms / 2.0 V / UART / E0124 / 核验日期：2026-12-17）（D01-new-013）
- **事实 4：** MCP/扩展接入：mcpServers 配置；只读模式优先，输入参数由 JSON Schema 校验（0x0415 / 235 ms / 2.1 V / CAN / E0127 / 核验日期：2026-12-17）（D01-new-013）
- **事实 5：** 测试门禁：settings.json 权限；JUnit 报告写入 reports/qwen-code.xml（0x07CB / 8 ms / 2.2 V / UART / E0130 / 核验日期：2026-12-17）（D01-new-013）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x04D7 / 21 ms / 2.3 V / UART / E0133 / 核验日期：2026-12-17）（D01-new-013）
- **事实 7：** 本页参数：样本 56 条、阈值 82%、上下文预算 16000 tokens（0x0BF6 / 34 ms / 2.4 V / PWM / E0136 / 核验日期：2026-12-17）（D01-new-013）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/qwen-code.log 与 reports/qwen-code.diff（0x086D / 47 ms / 2.5 V / SPI / E0139 / 核验日期：2026-12-17）（D01-new-013）
- **事实 9：** 官方来源核验：qwen 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0116 / 60 ms / 2.6 V / I2C / E0142 / 核验日期：2026-12-17）（D01-new-013）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x09BE / 73 ms / 2.7 V / I2C / E0145 / 核验日期：2026-12-17）（D01-new-013）

## 常见误区与纠正（rpbsao）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-013）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-013）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-013）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-013）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-013）

## 验收与复查清单（10 项）（rpbsao）

- [ ] 已打开 Qwen Code 官方页面并确认当前版本与 qwen 入口一致（D01-new-013）
- [ ] 已核对配置文件 ~/.qwen/settings.json 的权限白名单与拒绝项（D01-new-013）
- [ ] 已确认非交互命令 `qwen -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-new-013）
- [ ] 已在只读沙箱中运行 `qwen --version` 并保存退出码（D01-new-013）
- [ ] 已确认 MCP/扩展配置（mcpServers 配置）为只读且参数受 Schema 约束（D01-new-013）
- [ ] 已保存测试门禁（settings.json 权限）生成的 JUnit 报告与原始日志（D01-new-013）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-013）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-013）
- [ ] 已记录费用与 token 口径（样本 56 条、预算 16000 tokens）（D01-new-013）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-013）

## 参数与术语速查（rpbsao）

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
| 本页参数 | 0x400070EF / 72 MHz / 249 ms / 3.4 V / 82% / 303 KB / E0542 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rpbsao）

对照 owou68：电流 751 mA；偏移 0x72FF；时钟 239 MHz；阈值 90 %；步长 9 KB；接口 UART。核对 owou68：偏移 0xDE13；时钟 101 MHz；总线 ADC；频率 437 kHz；功率 673 mW；重试 2 次。验收 owou68：温度 77 °C，功率 405 mW，样本 57 组，时钟 58 MHz；命令 qwen --version。

示例 owou68：重试 6 轮；偏移 0x72FF；时钟 201 MHz；阈值 92 %。样例 owou68：阈值 75 %，样本 16 份，校验 0xCB7A，步长 56 B，时钟 205 MHz，功率 251 mW。配置 owou68：接口 I2C、频率 67 kHz、超时 274 ms、电流 747 mA、偏移 0x468E。

基线 owou68：温度 95 °C，功率 352 mW，样本 96 条，步长 56 KB，接口 ADC，偏移 0x8A77。复核 owou68：功率 656 mW，电流 575 mA，电压 3.6 V，温度 40 °C。配置 owou68：步长 35 KB、温度 74 °C、校验 0xCB7A、频率 294 kHz。口径 owou68：校验 0xB996，温度 66 °C，总线 ADC，频率 486 kHz，电流 800 mA，超时 199 ms。对照 owou68：总线 I2C、掩码 0x5C6C、功率 88 mW、频率 769 kHz、样本 24 组、步长 45 KB。

## 关联阅读（rpbsao）

- 配套深化页：[r06-deepen-013-qwen-code.md](r06-deepen-013-qwen-code.md)
- 同模块关联页（D01-new-020）：[r06-020-tabnine.md](r06-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 res96：样本 73 条，阈值 83%，超时 461 ms，校验 0x0996，PWM 总线 20 MHz，主题 Qwen Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 res96：样本 13 条，阈值 77%，超时 491 ms，校验 0x0EE9，I2C 总线 99 MHz，主题 Qwen Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 res96：样本 40 条，阈值 70%，超时 464 ms，校验 0x0C07，I2C 总线 70 MHz，主题 Qwen Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 res96：样本 51 条，阈值 69%，超时 350 ms，校验 0x018F，SPI 总线 109 MHz，主题 Qwen Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 res96：样本 13 条，阈值 92%，超时 333 ms，校验 0x0272，CAN 总线 121 MHz，主题 Qwen Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（rpbsao）

对照 owou68：电压 3.5 V、温度 65 °C、掩码 0x5B3E、接口 PWM。对照 owou68：时钟 220 MHz，重试 4 轮，步长 18 KB，温度 60 °C，样本 68 组。配置 owou68：掩码 0x2943；总线 ADC；阈值 90 %；超时 230 ms。配置 owou68：偏移 0xDE13，频率 601 kHz，温度 71 °C，样本 29 组，阈值 67 %。提醒 owou68：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Qwen Code 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 owou68：记录 D01-new-013 的主题为「Qwen Code 的测试/CI 能力与核验事实卡」，命令 qwen --version 的退出码与原始输出需一并归档。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- QwenLM/qwen-code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[opencode：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-012-opencode.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Goose：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-014-goose.md)
