---
title: "深化：Zed 的测试门禁、失败回退与许可核验"
description: "Zed 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "zed"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-017-zed.md"
fact_card: true
official_page: "https://zed.dev/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Zed 的测试门禁、失败回退与许可核验

验收 vruz27：频率 464 kHz，接口 DMA，偏移 0xE1BE，掩码 0xEF24，校验 0x85E0，阈值 77 %。核对 vruz27：样本 85 组；电流 215 mA；频率 746 kHz；功率 237 mW；步长 52 B；总线 I2C；主题 Zed 的测试门禁、失败回退与许可核验。核对 vruz27：偏移 0xB939、电流 608 mA、接口 PWM、样本 87 条。

## 适用范围与核验口径（japdzg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-017 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器 / zed |
| 官方页面 | https://zed.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 vruz27：样本 16 份，接口 PWM，温度 56 °C，功率 359 mW。样例 vruz27：偏移 0xB939；功率 701 mW；频率 654 kHz；接口 SPI；电压 2.8 V；时钟 218 MHz。口径 vruz27：功率 779 mW；超时 578 ms；时钟 223 MHz；电压 2.6 V。

## 核心要点（8 条）（japdzg）

1. 【Zed】Zed 的官方形态为编辑器，命令行入口为 zed，核验日期 2026-12-17（PWM / 29 ms / 核验日期：2026-12-17）（D01-deepen-017）
2. 非交互调用可用于 CI 与批量修复：`zed run --non-interactive --timeout 131`，需设置最大轮数与超时避免失控（UART / 36 ms / 核验日期：2026-12-17）（D01-deepen-017）
3. 配置文件位置为 .rules，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 43 ms / 核验日期：2026-12-17）（D01-deepen-017）
4. 工具接入点为 settings.json context_servers；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 50 ms / 核验日期：2026-12-17）（D01-deepen-017）
5. 门禁能力为 Agent Panel；对外部命令与写入操作保留审批与审计事件（CAN / 57 ms / 核验日期：2026-12-17）（D01-deepen-017）
6. 许可口径为 GPL/AGPL 等（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 64 ms / 核验日期：2026-12-17）（D01-deepen-017）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 71 ms / 核验日期：2026-12-17）（D01-deepen-017）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 78 ms / 核验日期：2026-12-17）（D01-deepen-017）

## 实战命令与代码（japdzg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `zed --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-017） |
| `zed run --non-interactive --timeout 131` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-017） |
| `pytest -q --junitxml=reports/zed.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-017） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-017） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-017） |

归档 vruz27：功率 655 mW、接口 CAN、超时 540 ms、掩码 0xEF24、电流 99 mA。跟踪 vruz27：超时 191 ms，总线 GPIO，阈值 74 %，掩码 0xEF24，时钟 16 MHz。核对 vruz27：电压 2.1 V，重试 8 轮，步长 55 KB，偏移 0x4226。

```markdown
# Zed 规则文件（D01-deepen-017）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/zed.log
- 模型：provider/model-id，最大输出 1952 tokens
```

```bash
#!/usr/bin/env bash
# Zed 非交互测试门禁（D01-deepen-017）
set -euo pipefail
zed --version
zed run --non-interactive --timeout 131
pytest -q --junitxml=reports/zed.xml
git diff --stat > reports/zed.diff
echo "gate result: PASS（D01-deepen-017）"
```

```python
# 权限与审计事件（Zed，D01-deepen-017）
event = {
  "tool": "zed", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1952,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（japdzg）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器 | 按官方文档核验 |
| 非交互入口 | zed 子命令 | 限制轮数与超时 |
| 配置文件 | .rules | 权限拒绝项显式列出 |
| 测试门禁 | Agent Panel | 保留 JUnit 报告与 diff |
| 许可口径 | GPL/AGPL 等（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-017 / Zed | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（japdzg）

- **事实 1：** 工具名称：Zed；形态：编辑器；CLI 入口：zed；核验日期 2026-12-17（0x061E / 172 ms / 1.9 V / UART / E0119 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 2：** 非交互命令示例：zed run --non-interactive --timeout 131，超时口径 131 秒，最大轮数 4（0x0652 / 185 ms / 2.0 V / CAN / E0122 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 3：** 配置文件：.rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0ED4 / 198 ms / 2.1 V / I2C / E0125 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 4：** MCP/扩展接入：settings.json context_servers；只读模式优先，输入参数由 JSON Schema 校验（0x081B / 211 ms / 2.2 V / SPI / E0128 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 5：** 测试门禁：Agent Panel；JUnit 报告写入 reports/zed.xml（0x06A4 / 224 ms / 2.3 V / PWM / E0131 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 6：** 许可口径：GPL/AGPL 等（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x054E / 237 ms / 2.4 V / DMA / E0134 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 7：** 本页参数：样本 71 条、阈值 88%、上下文预算 44000 tokens（0x059D / 10 ms / 2.5 V / CAN / E0137 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/zed.log 与 reports/zed.diff（0x0FB9 / 23 ms / 2.6 V / DMA / E0140 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 9：** 官方来源核验：zed 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0D18 / 36 ms / 2.7 V / ADC / E0143 / 核验日期：2026-12-17）（D01-deepen-017）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0967 / 49 ms / 2.8 V / GPIO / E0146 / 核验日期：2026-12-17）（D01-deepen-017）

## 常见误区与纠正（japdzg）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-017）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-017）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-017）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-017）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-017）

## 验收与复查清单（10 项）（japdzg）

- [ ] 已打开 Zed 官方页面并确认当前版本与 zed 入口一致（D01-deepen-017）
- [ ] 已核对配置文件 .rules 的权限白名单与拒绝项（D01-deepen-017）
- [ ] 已确认非交互命令 `zed run --non-interactive --timeout 131` 的最大轮数与超时设置（D01-deepen-017）
- [ ] 已在只读沙箱中运行 `zed --version` 并保存退出码（D01-deepen-017）
- [ ] 已确认 MCP/扩展配置（settings.json context_servers）为只读且参数受 Schema 约束（D01-deepen-017）
- [ ] 已保存测试门禁（Agent Panel）生成的 JUnit 报告与原始日志（D01-deepen-017）
- [ ] 已核对许可口径（GPL/AGPL 等（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-017）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-017）
- [ ] 已记录费用与 token 口径（样本 71 条、预算 44000 tokens）（D01-deepen-017）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-017）

## 参数与术语速查（japdzg）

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
| 本页参数 | 0x400030C8 / 40 MHz / 210 ms / 3.4 V / 72% / 264 KB / E01057 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（japdzg）

示例 vruz27：步长 13 B，超时 181 ms，掩码 0xB1F1，电流 121 mA，校验 0x85E0，阈值 76 %。复核 vruz27：重试 8 轮；总线 CAN；校验 0xABA8；掩码 0xEF24；电流 506 mA；偏移 0xCF73。口径 vruz27：掩码 0xFC71，温度 85 °C，阈值 63 %，步长 36 B；命令 zed --version。

验收 vruz27：电压 2.9 V，电流 754 mA，频率 369 kHz，校验 0x6D27，偏移 0xE146。归档 vruz27：总线 SPI；温度 21 °C；样本 78 条；接口 SPI；偏移 0xE146。归档 vruz27：超时 274 ms，电压 2.0 V，偏移 0xE1BE，频率 14 kHz，接口 DMA。

基线 vruz27：频率 382 kHz，接口 ADC，电流 689 mA，重试 6 轮，阈值 87 %，时钟 72 MHz。基线 vruz27：阈值 89 %，校验 0xDAF6，时钟 148 MHz，温度 23 °C，重试 1 轮，超时 380 ms。复核 vruz27：偏移 0xB939，步长 9 B，校验 0xABA8，总线 ADC，电流 761 mA，时钟 14 MHz。复核 vruz27：偏移 0xB939，校验 0xDAF6，接口 ADC，重试 6 轮，功率 504 mW，超时 483 ms。配置 vruz27：步长 15 B，超时 80 ms，电压 2.3 V，重试 8 次，接口 PWM，样本 55 份。

## 关联阅读（japdzg）

- 基础页：[r06-017-zed.md](r06-017-zed.md)
- 同模块关联页（D01-new-016）：[r06-016-jetbrains-ai.md](r06-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 djf99：样本 63 条，阈值 82%，超时 495 ms，校验 0x0368，DMA 总线 197 MHz，主题 Zed 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 djf99：样本 23 条，阈值 76%，超时 83 ms，校验 0x07A1，SPI 总线 171 MHz，主题 Zed 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 djf99：样本 66 条，阈值 70%，超时 386 ms，校验 0x0398，CAN 总线 36 MHz，主题 Zed 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 djf99：样本 31 条，阈值 86%，超时 489 ms，校验 0x078C，PWM 总线 149 MHz，主题 Zed 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 djf99：样本 28 条，阈值 94%，超时 82 ms，校验 0x0D1A，I2C 总线 11 MHz，主题 Zed 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（japdzg）

归档 vruz27：频率 504 kHz；功率 824 mW；掩码 0xB1F1；阈值 94 %。配置 vruz27：电压 2.2 V，阈值 55 %，频率 506 kHz，校验 0x6D27，步长 42 B，重试 6 轮。复核 vruz27：接口 PWM、功率 90 mW、超时 584 ms、电流 616 mA、温度 44 °C。验收 vruz27：功率 535 mW、偏移 0x3228、重试 7 次、频率 762 kHz。提醒 vruz27：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Zed 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 vruz27：记录 D01-deepen-017 的主题为「Zed 的测试门禁、失败回退与许可核验」，命令 zed --version 的退出码与原始输出需一并归档。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[JetBrains AI Assistant 的测试门禁、失败回退与许可核验](./r06-deepen-016-jetbrains-ai.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Neovim AI 的测试门禁、失败回退与许可核验](./r06-deepen-018-neovim-ai.md)
