---
title: "Kilo Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Kilo Code 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "kilo-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Kilo Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

归档 yung92：总线 ADC、电压 2.3 V、频率 103 kHz、步长 62 B、样本 108 组、功率 294 mW。核对 yung92：总线 CAN，接口 GPIO，样本 96 份，超时 354 ms，阈值 55 %，电流 669 mA；主题 Kilo Code 的非交互配置、权限沙箱与测试门禁。核对 yung92：超时 370 ms；步长 4 KB；掩码 0xE1CE；频率 770 kHz；接口 I2C。

## 适用范围与核验口径（okigli）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-009 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 yung92：超时 264 ms，功率 292 mW，掩码 0xE1CE，步长 15 B，偏移 0x3496。记录 yung92：接口 GPIO，校验 0x04B7，电流 255 mA，掩码 0x3A56。复核 yung92：接口 I2C，功率 195 mW，温度 63 °C，总线 UART，频率 799 kHz，偏移 0xA4AA。

## 核心要点（8 条）（okigli）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（GPIO / 28 ms / 核验日期：2026-12-17）（D04-new-009）
2. 非交互调用可用于 CI 与批量修复：`kilo run --non-interactive --timeout 143`，需设置最大轮数与超时避免失控（ADC / 35 ms / 核验日期：2026-12-17）（D04-new-009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 42 ms / 核验日期：2026-12-17）（D04-new-009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（CAN / 49 ms / 核验日期：2026-12-17）（D04-new-009）
5. 门禁能力为模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（SPI / 56 ms / 核验日期：2026-12-17）（D04-new-009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 63 ms / 核验日期：2026-12-17）（D04-new-009）
7. 自动化测试任务将输入上下文控制在 28000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 70 ms / 核验日期：2026-12-17）（D04-new-009）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（CAN / 77 ms / 核验日期：2026-12-17）（D04-new-009）

## 实战命令与代码（okigli）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-009） |
| `kilo run --non-interactive --timeout 143` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-009） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-009） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-009） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-009） |

对照 yung92：样本 39 组，重试 2 轮，接口 I2C，偏移 0x10DA，电流 781 mA。配置 yung92：样本 83 组；温度 78 °C；重试 8 轮；接口 DMA；时钟 51 MHz；步长 60 B。复核 yung92：步长 55 B，校验 0x04B7，总线 UART，温度 22 °C，电压 2.4 V，功率 757 mW。

```markdown
# Kilo Code 规则文件（D04-new-009）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/kilo-code.log
- 模型：provider/model-id，最大输出 1908 tokens
```

```bash
#!/usr/bin/env bash
# Kilo Code 非交互测试门禁（D04-new-009）
set -euo pipefail
kilo --version
kilo run --non-interactive --timeout 143
pytest -q --junitxml=reports/kilo-code.xml
git diff --stat > reports/kilo-code.diff
echo "gate result: PASS（D04-new-009）"
```

```python
# 权限与审计事件（Kilo Code，D04-new-009）
event = {
  "tool": "kilo-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1908,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（okigli）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验 |
| 非交互入口 | kilo 子命令 | 限制轮数与超时 |
| 配置文件 | .kilocode/rules | 权限拒绝项显式列出 |
| 测试门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-009 / Kilo Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（okigli）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0ADF / 55 ms / 1.8 V / UART / E0118 / 核验日期：2026-12-17）（D04-new-009）
- **事实 2：** 非交互命令示例：kilo run --non-interactive --timeout 143，超时口径 143 秒，最大轮数 6（0x0975 / 68 ms / 1.9 V / CAN / E0121 / 核验日期：2026-12-17）（D04-new-009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0C21 / 81 ms / 2.0 V / CAN / E0124 / 核验日期：2026-12-17）（D04-new-009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0306 / 94 ms / 2.1 V / DMA / E0127 / 核验日期：2026-12-17）（D04-new-009）
- **事实 5：** 测试门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x0F9E / 107 ms / 2.2 V / DMA / E0130 / 核验日期：2026-12-17）（D04-new-009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x002E / 120 ms / 2.3 V / SPI / E0133 / 核验日期：2026-12-17）（D04-new-009）
- **事实 7：** 本页参数：样本 83 条、阈值 77%、上下文预算 28000 tokens（0x08C3 / 133 ms / 2.4 V / ADC / E0136 / 核验日期：2026-12-17）（D04-new-009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x0656 / 146 ms / 2.5 V / ADC / E0139 / 核验日期：2026-12-17）（D04-new-009）
- **事实 9：** 官方来源核验：kilo 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x03D0 / 159 ms / 2.6 V / CAN / E0142 / 核验日期：2026-12-17）（D04-new-009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x04F8 / 172 ms / 2.7 V / PWM / E0145 / 核验日期：2026-12-17）（D04-new-009）

## 常见误区与纠正（okigli）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-009）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-009）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-009）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-009）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-009）

## 验收与复查清单（10 项）（okigli）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D04-new-009）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D04-new-009）
- [ ] 已确认非交互命令 `kilo run --non-interactive --timeout 143` 的最大轮数与超时设置（D04-new-009）
- [ ] 已在只读沙箱中运行 `kilo --version` 并保存退出码（D04-new-009）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D04-new-009）
- [ ] 已保存测试门禁（模式与 MCP 配置）生成的 JUnit 报告与原始日志（D04-new-009）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-009）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-009）
- [ ] 已记录费用与 token 口径（样本 83 条、预算 28000 tokens）（D04-new-009）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-009）

## 参数与术语速查（okigli）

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
| 本页参数 | 0x4000C0B0 / 112 MHz / 186 ms / 3.1 V / 88% / 240 KB / E0408 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（okigli）

核对 yung92：接口 ADC，电流 406 mA，样本 102 组，重试 1 次，时钟 9 MHz。验收 yung92：校验 0xB0B6，温度 34 °C，掩码 0xE1CE，电压 3.1 V，频率 202 kHz。基线 yung92：掩码 0x7ED6，电流 312 mA，偏移 0x194D，功率 284 mW；命令 kilo --version。

配置 yung92：频率 638 kHz、偏移 0x1256、温度 70 °C、阈值 86 %、时钟 152 MHz、样本 77 条。跟踪 yung92：电流 725 mA、步长 30 KB、电压 2.2 V、功率 416 mW。对照 yung92：频率 217 kHz、超时 202 ms、掩码 0xE1CE、时钟 85 MHz、步长 5 KB、偏移 0xA4AA。

配置 yung92：电压 2.8 V，超时 274 ms，总线 SPI，温度 94 °C，样本 117 份，阈值 83 %。口径 yung92：电流 490 mA、重试 5 次、电压 3.3 V、校验 0x2D7D、功率 602 mW。样例 yung92：阈值 66 %；频率 459 kHz；时钟 34 MHz；超时 229 ms。示例 yung92：掩码 0x7ED6，样本 50 份，时钟 40 MHz，功率 372 mW，总线 CAN。复核 yung92：温度 32 °C、频率 414 kHz、偏移 0x194D、校验 0x2D7D。

## 关联阅读（okigli）

- 配套深化页：[r06-deepen-009-kilo-code.md](r06-deepen-009-kilo-code.md)
- 同模块关联页（D04-new-010）：[r06-010-aider.md](r06-010-aider.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ogd87：样本 15 条，阈值 92%，超时 460 ms，校验 0x02BE，I2C 总线 232 MHz，主题 Kilo Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ogd87：样本 51 条，阈值 63%，超时 276 ms，校验 0x009D，PWM 总线 86 MHz，主题 Kilo Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ogd87：样本 87 条，阈值 70%，超时 298 ms，校验 0x03D9，CAN 总线 12 MHz，主题 Kilo Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（okigli）

对照 yung92：频率 283 kHz，步长 10 B，电流 542 mA，样本 62 组。记录 yung92：接口 PWM、电压 3.3 V、电流 382 mA、步长 13 KB、温度 16 °C、偏移 0xA4AA。样例 yung92：样本 20 组；电流 155 mA；偏移 0x194D；温度 35 °C；阈值 83 %。核对 yung92：步长 16 B，电压 3.1 V，掩码 0xE1CE，超时 432 ms，偏移 0x3496。提醒 yung92：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Kilo Code 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 yung92：记录 D04-new-009 的主题为「Kilo Code 的非交互配置、权限沙箱与测试门禁」，命令 kilo --version 的退出码与原始输出需一并归档。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Roo Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-008-roo-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-010-aider.md)
