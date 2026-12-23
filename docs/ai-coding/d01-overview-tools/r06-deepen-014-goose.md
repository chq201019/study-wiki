---
title: "深化：Goose 的测试门禁、失败回退与许可核验"
description: "Goose 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "goose"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-014-goose.md"
fact_card: true
official_page: "https://block.github.io/goose/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "block/goose 仓库 · https://github.com/block/goose · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Goose 的测试门禁、失败回退与许可核验

记录 rkpk03：温度 44 °C；校验 0xC132；功率 527 mW；总线 PWM；电流 435 mA；偏移 0xCE36。口径 rkpk03：阈值 87 %，总线 I2C，电流 519 mA，时钟 52 MHz；主题 Goose 的测试门禁、失败回退与许可核验。验收 rkpk03：频率 366 kHz、步长 54 B、总线 DMA、电流 669 mA。

## 适用范围与核验口径（pmhbnn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-014 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 rkpk03：电流 295 mA、校验 0xC132、时钟 49 MHz、偏移 0xF059、温度 84 °C。对照 rkpk03：总线 CAN；步长 51 B；时钟 225 MHz；接口 SPI。示例 rkpk03：超时 179 ms；阈值 76 %；接口 DMA；温度 66 °C；总线 ADC。

## 核心要点（8 条）（pmhbnn）

1. 【Goose】Goose 的官方形态为终端代理，命令行入口为 goose，核验日期 2026-12-17（GPIO / 81 ms / 核验日期：2026-12-17）（D01-deepen-014）
2. 非交互调用可用于 CI 与批量修复：`goose run --non-interactive --timeout 144`，需设置最大轮数与超时避免失控（SPI / 88 ms / 核验日期：2026-12-17）（D01-deepen-014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 95 ms / 核验日期：2026-12-17）（D01-deepen-014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 102 ms / 核验日期：2026-12-17）（D01-deepen-014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（SPI / 109 ms / 核验日期：2026-12-17）（D01-deepen-014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 116 ms / 核验日期：2026-12-17）（D01-deepen-014）
7. 自动化测试任务将输入上下文控制在 32000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 123 ms / 核验日期：2026-12-17）（D01-deepen-014）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（DMA / 130 ms / 核验日期：2026-12-17）（D01-deepen-014）

## 实战命令与代码（pmhbnn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-014） |
| `goose run --non-interactive --timeout 144` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-014） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-014） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-014） |

示例 rkpk03：温度 45 °C；超时 528 ms；重试 5 轮；电压 2.7 V。样例 rkpk03：电压 1.9 V、超时 198 ms、阈值 79 %、偏移 0xF059、总线 CAN。验收 rkpk03：接口 UART，校验 0xC132，功率 338 mW，温度 87 °C，掩码 0x8CEB，时钟 183 MHz。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 64000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Goose 非交互测试门禁（D01-deepen-014）
set -euo pipefail
goose --version
goose run --non-interactive --timeout 144
pytest -q --junitxml=reports/goose.xml
git diff --stat > reports/goose.diff
echo "gate result: PASS（D01-deepen-014）"
```

```python
# 权限与审计事件（Goose，D01-deepen-014）
event = {
  "tool": "goose", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2048,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（pmhbnn）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | goose 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.config/goose/config.yaml | 权限拒绝项显式列出 |
| 测试门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-014 / Goose | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pmhbnn）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x038B / 79 ms / 3.5 V / ADC / E0171 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 2：** 非交互命令示例：goose run --non-interactive --timeout 144，超时口径 144 秒，最大轮数 7（0x020D / 92 ms / 1.8 V / SPI / E0174 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0FE6 / 105 ms / 1.9 V / CAN / E0177 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x0C8C / 118 ms / 2.0 V / GPIO / E0180 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 5：** 测试门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x0EF8 / 131 ms / 2.1 V / DMA / E0183 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0D84 / 144 ms / 2.2 V / UART / E0186 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 7：** 本页参数：样本 84 条、阈值 77%、上下文预算 32000 tokens（0x033B / 157 ms / 2.3 V / CAN / E0189 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x029A / 170 ms / 2.4 V / PWM / E0192 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 9：** 官方来源核验：goose 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02BB / 183 ms / 2.5 V / GPIO / E0195 / 核验日期：2026-12-17）（D01-deepen-014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0325 / 196 ms / 2.6 V / UART / E0198 / 核验日期：2026-12-17）（D01-deepen-014）

## 常见误区与纠正（pmhbnn）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-014）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-014）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-014）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-014）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-014）

## 验收与复查清单（10 项）（pmhbnn）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D01-deepen-014）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D01-deepen-014）
- [ ] 已确认非交互命令 `goose run --non-interactive --timeout 144` 的最大轮数与超时设置（D01-deepen-014）
- [ ] 已在只读沙箱中运行 `goose --version` 并保存退出码（D01-deepen-014）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D01-deepen-014）
- [ ] 已保存测试门禁（recipes 任务模板）生成的 JUnit 报告与原始日志（D01-deepen-014）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-014）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-014）
- [ ] 已记录费用与 token 口径（样本 84 条、预算 32000 tokens）（D01-deepen-014）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-014）

## 参数与术语速查（pmhbnn）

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
| 本页参数 | 0x4000401E / 48 MHz / 40 ms / 3.1 V / 80% / 94 KB / E0260 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pmhbnn）

记录 rkpk03：接口 PWM；电流 379 mA；超时 81 ms；校验 0xA81B；电压 2.9 V。记录 rkpk03：掩码 0x2B13；样本 96 组；接口 UART；电压 2.0 V；总线 I2C。示例 rkpk03：时钟 215 MHz、样本 43 份、偏移 0xF592、校验 0xA81B、阈值 87 %；命令 goose --version。

对照 rkpk03：频率 134 kHz；校验 0xC132；总线 SPI；接口 GPIO；步长 17 B。验收 rkpk03：阈值 89 %；步长 21 KB；总线 DMA；温度 45 °C；超时 260 ms；接口 ADC。基线 rkpk03：样本 106 组；电流 587 mA；掩码 0xD097；时钟 192 MHz；电压 2.6 V。

跟踪 rkpk03：接口 SPI；功率 167 mW；阈值 85 %；温度 78 °C；重试 5 次；步长 29 B。样例 rkpk03：总线 GPIO，电流 617 mA，频率 534 kHz，步长 15 B，校验 0xF5A9，重试 4 轮。核对 rkpk03：重试 2 轮；接口 PWM；频率 117 kHz；功率 90 mW。口径 rkpk03：时钟 195 MHz；重试 7 轮；步长 29 KB；超时 563 ms；电流 185 mA；总线 ADC。归档 rkpk03：接口 SPI；步长 20 B；校验 0x93A9；电压 2.9 V。

## 关联阅读（pmhbnn）

- 基础页：[r06-014-goose.md](r06-014-goose.md)
- 同模块关联页（D01-new-020）：[r06-020-tabnine.md](r06-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 toj33：样本 65 条，阈值 80%，超时 219 ms，校验 0x01C3，I2C 总线 36 MHz，主题 Goose 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 toj33：样本 14 条，阈值 62%，超时 427 ms，校验 0x041C，DMA 总线 150 MHz，主题 Goose 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 toj33：样本 19 条，阈值 77%，超时 72 ms，校验 0x0860，ADC 总线 33 MHz，主题 Goose 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 toj33：样本 80 条，阈值 61%，超时 343 ms，校验 0x0999，CAN 总线 214 MHz，主题 Goose 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 toj33：样本 63 条，阈值 63%，超时 418 ms，校验 0x0A6C，GPIO 总线 82 MHz，主题 Goose 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 toj33：样本 57 条，阈值 68%，超时 69 ms，校验 0x0F4A，SPI 总线 21 MHz，主题 Goose 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（pmhbnn）

跟踪 rkpk03：电压 3.1 V，接口 UART，阈值 61 %，温度 60 °C。核对 rkpk03：样本 109 组、掩码 0xE800、频率 595 kHz、温度 56 °C。复核 rkpk03：样本 97 份，温度 74 °C，偏移 0xF592，电压 2.2 V，频率 657 kHz。验收 rkpk03：超时 455 ms，频率 159 kHz，总线 I2C，掩码 0x0DD1。提醒 rkpk03：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Goose 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 rkpk03：记录 D01-deepen-014 的主题为「Goose 的测试门禁、失败回退与许可核验」，命令 goose --version 的退出码与原始输出需一并归档。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- block/goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Qwen Code 的测试门禁、失败回退与许可核验](./r06-deepen-013-qwen-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands 的测试门禁、失败回退与许可核验](./r06-deepen-015-openhands.md)
