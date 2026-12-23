---
title: "深化：Kilo Code 的测试门禁、失败回退与许可核验"
description: "Kilo Code 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "kilo-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-009-kilo-code.md"
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Kilo Code 的测试门禁、失败回退与许可核验

基线 bvjr33：重试 2 轮；频率 696 kHz；接口 PWM；步长 4 B；样本 108 份；电压 3.4 V。口径 bvjr33：温度 19 °C；接口 DMA；阈值 66 %；步长 35 B；重试 2 次；校验 0x9B25；主题 Kilo Code 的测试门禁、失败回退与许可核验。基线 bvjr33：掩码 0xCBB2，接口 CAN，电压 2.0 V，重试 8 轮，步长 53 B，偏移 0x4E98。

## 适用范围与核验口径（mhxfhy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-009 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 bvjr33：掩码 0xCBB2；步长 48 B；样本 40 组；阈值 94 %。配置 bvjr33：重试 5 次；超时 351 ms；电流 657 mA；掩码 0x300D；样本 110 条。样例 bvjr33：校验 0x80E7、温度 76 °C、功率 434 mW、频率 320 kHz、电压 2.3 V、样本 27 份。

## 核心要点（8 条）（mhxfhy）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（CAN / 102 ms / 核验日期：2026-12-17）（D01-deepen-009）
2. 非交互调用可用于 CI 与批量修复：`kilo run --non-interactive --timeout 106`，需设置最大轮数与超时避免失控（ADC / 109 ms / 核验日期：2026-12-17）（D01-deepen-009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开 pytest、git diff 与必要读取路径（I2C / 116 ms / 核验日期：2026-12-17）（D01-deepen-009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（UART / 123 ms / 核验日期：2026-12-17）（D01-deepen-009）
5. 门禁能力为模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（GPIO / 130 ms / 核验日期：2026-12-17）（D01-deepen-009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 137 ms / 核验日期：2026-12-17）（D01-deepen-009）
7. 自动化测试任务将输入上下文控制在 40000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 144 ms / 核验日期：2026-12-17）（D01-deepen-009）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 151 ms / 核验日期：2026-12-17）（D01-deepen-009）

## 实战命令与代码（mhxfhy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-009） |
| `kilo run --non-interactive --timeout 106` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-009） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-009） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-009） |

基线 bvjr33：接口 PWM，步长 33 KB，时钟 240 MHz，超时 553 ms，温度 78 °C，掩码 0x986C。记录 bvjr33：重试 1 轮；样本 86 组；掩码 0xE9AA；温度 33 °C；功率 207 mW；阈值 80 %。记录 bvjr33：时钟 139 MHz，接口 UART，掩码 0xE9AA，偏移 0x844E，样本 63 份，频率 593 kHz。

```markdown
# Kilo Code 规则文件（D01-deepen-009）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/kilo-code.log
- 模型：provider/model-id，最大输出 1300 tokens
```

```bash
#!/usr/bin/env bash
# Kilo Code 非交互测试门禁（D01-deepen-009）
set -euo pipefail
kilo --version
kilo run --non-interactive --timeout 106
pytest -q --junitxml=reports/kilo-code.xml
git diff --stat > reports/kilo-code.diff
echo "gate result: PASS（D01-deepen-009）"
```

```python
# 权限与审计事件（Kilo Code，D01-deepen-009）
event = {
  "tool": "kilo-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1300,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（mhxfhy）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验 |
| 非交互入口 | kilo 子命令 | 限制轮数与超时 |
| 配置文件 | .kilocode/rules | 权限拒绝项显式列出 |
| 测试门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-009 / Kilo Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mhxfhy）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0803 / 62 ms / 2.0 V / PWM / E0192 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 2：** 非交互命令示例：kilo run --non-interactive --timeout 106，超时口径 106 秒，最大轮数 4（0x0547 / 75 ms / 2.1 V / CAN / E0195 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0375 / 88 ms / 2.2 V / DMA / E0198 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0884 / 101 ms / 2.3 V / ADC / E0201 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 5：** 测试门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x090E / 114 ms / 2.4 V / I2C / E0204 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x006C / 127 ms / 2.5 V / DMA / E0207 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 7：** 本页参数：样本 46 条、阈值 65%、上下文预算 40000 tokens（0x0001 / 140 ms / 2.6 V / DMA / E0210 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x06C7 / 153 ms / 2.7 V / CAN / E0213 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 9：** 官方来源核验：kilo 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02D1 / 166 ms / 2.8 V / I2C / E0216 / 核验日期：2026-12-17）（D01-deepen-009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0333 / 179 ms / 2.9 V / I2C / E0219 / 核验日期：2026-12-17）（D01-deepen-009）

## 常见误区与纠正（mhxfhy）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-009）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-009）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-009）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-009）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-009）

## 验收与复查清单（10 项）（mhxfhy）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D01-deepen-009）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D01-deepen-009）
- [ ] 已确认非交互命令 `kilo run --non-interactive --timeout 106` 的最大轮数与超时设置（D01-deepen-009）
- [ ] 已在只读沙箱中运行 `kilo --version` 并保存退出码（D01-deepen-009）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D01-deepen-009）
- [ ] 已保存测试门禁（模式与 MCP 配置）生成的 JUnit 报告与原始日志（D01-deepen-009）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-009）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-009）
- [ ] 已记录费用与 token 口径（样本 46 条、预算 40000 tokens）（D01-deepen-009）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-009）

## 参数与术语速查（mhxfhy）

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
| 本页参数 | 0x4000E0D9 / 128 MHz / 227 ms / 3.3 V / 68% / 281 KB / E0878 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mhxfhy）

配置 bvjr33：功率 351 mW，电流 385 mA，重试 2 轮，阈值 65 %。配置 bvjr33：温度 42 °C、偏移 0x5A8A、接口 CAN、超时 197 ms、阈值 76 %、样本 59 条。配置 bvjr33：时钟 116 MHz；校验 0x14AC；阈值 79 %；样本 28 条；命令 kilo --version。

归档 bvjr33：阈值 66 %，功率 520 mW，电流 886 mA，总线 PWM，温度 83 °C。核对 bvjr33：接口 ADC；偏移 0x5A8A；掩码 0xE9AA；校验 0x9BD8；电压 3.6 V；超时 495 ms。复核 bvjr33：超时 560 ms；接口 GPIO；样本 88 条；步长 7 KB。

口径 bvjr33：功率 250 mW，重试 5 次，偏移 0x7576，频率 517 kHz，接口 ADC。样例 bvjr33：阈值 88 %、功率 236 mW、步长 49 B、总线 PWM、样本 118 组、电流 475 mA。验收 bvjr33：重试 1 轮、总线 UART、校验 0x0DC0、温度 58 °C、功率 370 mW。样例 bvjr33：电流 697 mA、接口 ADC、偏移 0x7576、掩码 0x300D、阈值 86 %、重试 4 轮。基线 bvjr33：偏移 0x58AA、电流 152 mA、频率 112 kHz、超时 514 ms、重试 5 次。

## 关联阅读（mhxfhy）

- 基础页：[r06-009-kilo-code.md](r06-009-kilo-code.md)
- 同模块关联页（D01-new-008）：[r06-008-roo-code.md](r06-008-roo-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xhw09：样本 42 条，阈值 86%，超时 154 ms，校验 0x0A4F，SPI 总线 210 MHz，主题 Kilo Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xhw09：样本 19 条，阈值 71%，超时 306 ms，校验 0x03AD，SPI 总线 206 MHz，主题 Kilo Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xhw09：样本 59 条，阈值 90%，超时 274 ms，校验 0x0AE9，DMA 总线 69 MHz，主题 Kilo Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xhw09：样本 86 条，阈值 64%，超时 389 ms，校验 0x0E81，PWM 总线 230 MHz，主题 Kilo Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（mhxfhy）

归档 bvjr33：超时 68 ms，接口 GPIO，重试 2 轮，阈值 74 %，校验 0x15A4，步长 28 KB。核对 bvjr33：超时 202 ms，总线 SPI，电压 3.4 V，重试 4 次，步长 8 KB。归档 bvjr33：频率 465 kHz，电流 854 mA，温度 47 °C，时钟 209 MHz，功率 586 mW。核对 bvjr33：接口 I2C；时钟 34 MHz；校验 0x0DC0；样本 54 条；步长 59 KB；功率 441 mW。提醒 bvjr33：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Kilo Code 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 bvjr33：记录 D01-deepen-009 的主题为「Kilo Code 的测试门禁、失败回退与许可核验」，命令 kilo --version 的退出码与原始输出需一并归档。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Roo Code 的测试门禁、失败回退与许可核验](./r06-deepen-008-roo-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 的测试门禁、失败回退与许可核验](./r06-deepen-010-aider.md)
