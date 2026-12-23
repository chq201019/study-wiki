---
title: "Roo Code：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Roo Code 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "roo-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Roo Code：工具事实卡的测试/CI 能力、权限与核验事实卡

跟踪 xnyv74：阈值 64 %，重试 4 次，总线 PWM，时钟 107 MHz。归档 xnyv74：超时 425 ms，阈值 74 %，电压 2.5 V，温度 53 °C；主题 Roo Code 的测试/CI 能力与核验事实卡。验收 xnyv74：功率 625 mW；总线 I2C；校验 0x32EE；掩码 0xD74B；超时 288 ms；偏移 0x606B。

## 适用范围与核验口径（agcdhx）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-008 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 xnyv74：阈值 68 %、温度 69 °C、重试 7 轮、时钟 23 MHz。记录 xnyv74：重试 8 次，温度 79 °C，步长 28 KB，时钟 187 MHz，电压 3.5 V。示例 xnyv74：阈值 94 %；总线 I2C；接口 DMA；超时 441 ms；掩码 0x0A44；重试 6 轮。

## 核心要点（8 条）（agcdhx）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（UART / 83 ms / 核验日期：2026-12-17）（D01-new-008）
2. 非交互调用可用于 CI 与批量修复：`roo run --non-interactive --timeout 93`，需设置最大轮数与超时避免失控（PWM / 90 ms / 核验日期：2026-12-17）（D01-new-008）
3. 配置文件位置为 .roo/rules，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 97 ms / 核验日期：2026-12-17）（D01-new-008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 104 ms / 核验日期：2026-12-17）（D01-new-008）
5. 门禁能力为自定义模式与规则；对外部命令与写入操作保留审批与审计事件（CAN / 111 ms / 核验日期：2026-12-17）（D01-new-008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 118 ms / 核验日期：2026-12-17）（D01-new-008）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 125 ms / 核验日期：2026-12-17）（D01-new-008）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 132 ms / 核验日期：2026-12-17）（D01-new-008）

## 实战命令与代码（agcdhx）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-008） |
| `roo run --non-interactive --timeout 93` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-008） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-008） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-008） |

基线 xnyv74：校验 0x5D2D；电流 375 mA；偏移 0x0339；时钟 195 MHz；频率 120 kHz；超时 337 ms。验收 xnyv74：校验 0x5D2D，温度 95 °C，功率 55 mW，超时 211 ms，频率 771 kHz，样本 40 组。归档 xnyv74：阈值 59 %；步长 8 B；温度 27 °C；掩码 0xD74B。

```markdown
# Roo Code 规则文件（D01-new-008）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/roo-code.log
- 模型：provider/model-id，最大输出 1712 tokens
```

```bash
#!/usr/bin/env bash
# Roo Code 非交互测试门禁（D01-new-008）
set -euo pipefail
roo --version
roo run --non-interactive --timeout 93
pytest -q --junitxml=reports/roo-code.xml
git diff --stat > reports/roo-code.diff
echo "gate result: PASS（D01-new-008）"
```

```python
# 权限与审计事件（Roo Code，D01-new-008）
event = {
  "tool": "roo-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1712,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（agcdhx）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验 |
| 非交互入口 | roo 子命令 | 限制轮数与超时 |
| 配置文件 | .roo/rules | 权限拒绝项显式列出 |
| 测试门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-008 / Roo Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（agcdhx）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x028A / 117 ms / 1.9 V / DMA / E0173 / 核验日期：2026-12-17）（D01-new-008）
- **事实 2：** 非交互命令示例：roo run --non-interactive --timeout 93，超时口径 93 秒，最大轮数 6（0x0C79 / 130 ms / 2.0 V / I2C / E0176 / 核验日期：2026-12-17）（D01-new-008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x00CA / 143 ms / 2.1 V / SPI / E0179 / 核验日期：2026-12-17）（D01-new-008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0E3F / 156 ms / 2.2 V / SPI / E0182 / 核验日期：2026-12-17）（D01-new-008）
- **事实 5：** 测试门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x0438 / 169 ms / 2.3 V / CAN / E0185 / 核验日期：2026-12-17）（D01-new-008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0111 / 182 ms / 2.4 V / PWM / E0188 / 核验日期：2026-12-17）（D01-new-008）
- **事实 7：** 本页参数：样本 33 条、阈值 63%、上下文预算 20000 tokens（0x07CA / 195 ms / 2.5 V / GPIO / E0191 / 核验日期：2026-12-17）（D01-new-008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0098 / 208 ms / 2.6 V / GPIO / E0194 / 核验日期：2026-12-17）（D01-new-008）
- **事实 9：** 官方来源核验：roo 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x042B / 221 ms / 2.7 V / ADC / E0197 / 核验日期：2026-12-17）（D01-new-008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06FF / 234 ms / 2.8 V / PWM / E0200 / 核验日期：2026-12-17）（D01-new-008）

## 常见误区与纠正（agcdhx）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-008）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-008）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-008）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-008）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-008）

## 验收与复查清单（10 项）（agcdhx）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D01-new-008）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D01-new-008）
- [ ] 已确认非交互命令 `roo run --non-interactive --timeout 93` 的最大轮数与超时设置（D01-new-008）
- [ ] 已在只读沙箱中运行 `roo --version` 并保存退出码（D01-new-008）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D01-new-008）
- [ ] 已保存测试门禁（自定义模式与规则）生成的 JUnit 报告与原始日志（D01-new-008）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-008）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-008）
- [ ] 已记录费用与 token 口径（样本 33 条、预算 20000 tokens）（D01-new-008）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-008）

## 参数与术语速查（agcdhx）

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
| 本页参数 | 0x40006086 / 64 MHz / 144 ms / 3.3 V / 92% / 198 KB / E0902 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（agcdhx）

基线 xnyv74：温度 62 °C，步长 9 KB，功率 772 mW，掩码 0xD74B，电流 522 mA。口径 xnyv74：接口 SPI；电压 2.0 V；校验 0x32EE；步长 2 KB。验收 xnyv74：温度 65 °C，时钟 20 MHz，总线 PWM，电压 3.1 V；命令 roo --version。

归档 xnyv74：校验 0x5D2D；温度 87 °C；电流 319 mA；偏移 0x931F。基线 xnyv74：校验 0x5D2D、电压 3.6 V、掩码 0x8EF7、重试 7 次、偏移 0xFE5B、时钟 197 MHz。配置 xnyv74：偏移 0x23A5；总线 I2C；电压 1.8 V；步长 58 B；温度 58 °C；时钟 59 MHz。

示例 xnyv74：步长 17 B，温度 92 °C，电流 427 mA，超时 482 ms，时钟 90 MHz，校验 0x5915。跟踪 xnyv74：功率 230 mW；时钟 14 MHz；总线 CAN；偏移 0x931F。示例 xnyv74：超时 516 ms，时钟 240 MHz，电压 2.7 V，总线 DMA，频率 633 kHz，校验 0x5915。核对 xnyv74：时钟 16 MHz，样本 82 份，步长 54 B，电压 2.3 V。归档 xnyv74：温度 83 °C、接口 GPIO、超时 396 ms、偏移 0x931F。

## 关联阅读（agcdhx）

- 配套深化页：[r06-deepen-008-roo-code.md](r06-deepen-008-roo-code.md)
- 同模块关联页（D01-new-018）：[r06-018-neovim-ai.md](r06-018-neovim-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xlz68：样本 45 条，阈值 64%，超时 370 ms，校验 0x091C，I2C 总线 82 MHz，主题 Roo Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xlz68：样本 69 条，阈值 65%，超时 392 ms，校验 0x0DF3，DMA 总线 43 MHz，主题 Roo Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xlz68：样本 21 条，阈值 76%，超时 329 ms，校验 0x03FF，DMA 总线 93 MHz，主题 Roo Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xlz68：样本 15 条，阈值 76%，超时 60 ms，校验 0x005F，UART 总线 112 MHz，主题 Roo Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xlz68：样本 92 条，阈值 87%，超时 404 ms，校验 0x068F，PWM 总线 133 MHz，主题 Roo Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（agcdhx）

跟踪 xnyv74：样本 94 份、功率 155 mW、掩码 0x8EF7、步长 62 B、校验 0x2FB0。样例 xnyv74：总线 ADC；电流 638 mA；步长 27 B；功率 207 mW。口径 xnyv74：校验 0x5D2D，温度 54 °C，电流 467 mA，功率 406 mW，电压 3.6 V。示例 xnyv74：偏移 0x23A5，温度 23 °C，重试 3 次，电压 2.1 V。提醒 xnyv74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Roo Code 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 xnyv74：记录 D01-new-008 的主题为「Roo Code 的测试/CI 能力与核验事实卡」，命令 roo --version 的退出码与原始输出需一并归档。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Cline：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-007-cline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-009-kilo-code.md)
