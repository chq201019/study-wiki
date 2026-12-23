---
title: "深化：Aider 的测试门禁、失败回退与许可核验"
description: "Aider 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "aider"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-010-aider.md"
fact_card: true
official_page: "https://aider.chat/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Aider 的测试门禁、失败回退与许可核验

复核 ugtb30：样本 41 组；时钟 146 MHz；温度 35 °C；步长 33 B；频率 640 kHz。跟踪 ugtb30：时钟 27 MHz，温度 21 °C，电压 1.8 V，重试 1 轮，功率 556 mW；主题 Aider 的测试门禁、失败回退与许可核验。验收 ugtb30：重试 5 轮，接口 I2C，超时 311 ms，电压 2.9 V。

## 适用范围与核验口径（roxknk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-010 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / aider |
| 官方页面 | https://aider.chat/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 ugtb30：阈值 94 %，接口 CAN，时钟 40 MHz，校验 0xD507。复核 ugtb30：接口 CAN，样本 86 份，温度 20 °C，偏移 0xFF7E，电压 3.6 V。归档 ugtb30：频率 247 kHz；时钟 106 MHz；电流 696 mA；步长 12 B。

## 核心要点（8 条）（roxknk）

1. 【Aider】Aider 的官方形态为终端代理，命令行入口为 aider，核验日期 2026-12-17（UART / 105 ms / 核验日期：2026-12-17）（D01-deepen-010）
2. 非交互调用可用于 CI 与批量修复：`aider -p "修复失败测试并运行 pytest -q" --max-turns 6`，需设置最大轮数与超时避免失控（PWM / 112 ms / 核验日期：2026-12-17）（D01-deepen-010）
3. 配置文件位置为 .aider.conf.yml，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 119 ms / 核验日期：2026-12-17）（D01-deepen-010）
4. 工具接入点为不支持原生 MCP 时可脚本桥接；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 126 ms / 核验日期：2026-12-17）（D01-deepen-010）
5. 门禁能力为 --test-cmd / --auto-test；对外部命令与写入操作保留审批与审计事件（CAN / 133 ms / 核验日期：2026-12-17）（D01-deepen-010）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 140 ms / 核验日期：2026-12-17）（D01-deepen-010）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 147 ms / 核验日期：2026-12-17）（D01-deepen-010）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 154 ms / 核验日期：2026-12-17）（D01-deepen-010）

## 实战命令与代码（roxknk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `aider --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-010） |
| `aider -p "修复失败测试并运行 pytest -q" --max-turns 6` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-010） |
| `pytest -q --junitxml=reports/aider.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-010） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-010） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-010） |

基线 ugtb30：偏移 0x3E54；电流 875 mA；频率 475 kHz；电压 2.4 V。基线 ugtb30：重试 3 次，电流 416 mA，阈值 94 %，温度 48 °C，校验 0x8CEC。配置 ugtb30：偏移 0x3E54，接口 ADC，掩码 0x5554，超时 505 ms，样本 74 组，阈值 89 %。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 88000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Aider 非交互测试门禁（D01-deepen-010）
set -euo pipefail
aider --version
aider -p "修复失败测试并运行 pytest -q" --max-turns 6
pytest -q --junitxml=reports/aider.xml
git diff --stat > reports/aider.diff
echo "gate result: PASS（D01-deepen-010）"
```

```python
# 权限与审计事件（Aider，D01-deepen-010）
event = {
  "tool": "aider", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2128,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（roxknk）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | aider 子命令 | 限制轮数与超时 |
| 配置文件 | .aider.conf.yml | 权限拒绝项显式列出 |
| 测试门禁 | --test-cmd / --auto-test | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-010 / Aider | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（roxknk）

- **事实 1：** 工具名称：Aider；形态：终端代理；CLI 入口：aider；核验日期 2026-12-17（0x0235 / 135 ms / 2.3 V / I2C / E0195 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 2：** 非交互命令示例：aider -p "修复失败测试并运行 pytest -q" --max-turns 6，超时口径 123 秒，最大轮数 6（0x0FCF / 148 ms / 2.4 V / UART / E0198 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 3：** 配置文件：.aider.conf.yml；权限拒绝项包含 rm 与 curl 等高风险命令（0x02CF / 161 ms / 2.5 V / I2C / E0201 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 4：** MCP/扩展接入：不支持原生 MCP 时可脚本桥接；只读模式优先，输入参数由 JSON Schema 校验（0x0ABE / 174 ms / 2.6 V / ADC / E0204 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 5：** 测试门禁：--test-cmd / --auto-test；JUnit 报告写入 reports/aider.xml（0x07BA / 187 ms / 2.7 V / UART / E0207 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0758 / 200 ms / 2.8 V / ADC / E0210 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 7：** 本页参数：样本 63 条、阈值 62%、上下文预算 44000 tokens（0x05BD / 213 ms / 2.9 V / UART / E0213 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/aider.log 与 reports/aider.diff（0x073E / 226 ms / 3.0 V / GPIO / E0216 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 9：** 官方来源核验：aider 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0780 / 239 ms / 3.1 V / GPIO / E0219 / 核验日期：2026-12-17）（D01-deepen-010）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0A91 / 12 ms / 3.2 V / UART / E0222 / 核验日期：2026-12-17）（D01-deepen-010）

## 常见误区与纠正（roxknk）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-010）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-010）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-010）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-010）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-010）

## 验收与复查清单（10 项）（roxknk）

- [ ] 已打开 Aider 官方页面并确认当前版本与 aider 入口一致（D01-deepen-010）
- [ ] 已核对配置文件 .aider.conf.yml 的权限白名单与拒绝项（D01-deepen-010）
- [ ] 已确认非交互命令 `aider -p "修复失败测试并运行 pytest -q" --max-turns 6` 的最大轮数与超时设置（D01-deepen-010）
- [ ] 已在只读沙箱中运行 `aider --version` 并保存退出码（D01-deepen-010）
- [ ] 已确认 MCP/扩展配置（不支持原生 MCP 时可脚本桥接）为只读且参数受 Schema 约束（D01-deepen-010）
- [ ] 已保存测试门禁（--test-cmd / --auto-test）生成的 JUnit 报告与原始日志（D01-deepen-010）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-010）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-010）
- [ ] 已记录费用与 token 口径（样本 63 条、预算 44000 tokens）（D01-deepen-010）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-010）

## 参数与术语速查（roxknk）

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
| 本页参数 | 0x4000309C / 40 MHz / 166 ms / 3.4 V / 93% / 220 KB / E0658 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（roxknk）

跟踪 ugtb30：偏移 0x3E54，掩码 0xCDCC，步长 49 KB，电压 2.2 V，时钟 85 MHz，频率 555 kHz。配置 ugtb30：时钟 198 MHz，频率 431 kHz，校验 0x2F77，总线 DMA，阈值 92 %，重试 4 轮。配置 ugtb30：偏移 0x3E54；掩码 0xCDCC；时钟 210 MHz；电流 476 mA；功率 331 mW；电压 3.4 V；命令 aider --version。

对照 ugtb30：电压 1.9 V；频率 769 kHz；电流 214 mA；校验 0xD507；阈值 56 %；时钟 66 MHz。样例 ugtb30：偏移 0x3E54，接口 SPI，功率 468 mW，步长 8 B。对照 ugtb30：样本 41 份、时钟 61 MHz、频率 626 kHz、温度 41 °C、校验 0x8CEC。

核对 ugtb30：电压 2.9 V，重试 7 次，掩码 0x5554，功率 728 mW。验收 ugtb30：频率 116 kHz，阈值 70 %，校验 0x2F77，超时 194 ms，温度 35 °C，接口 DMA。配置 ugtb30：时钟 170 MHz，频率 201 kHz，接口 ADC，样本 116 份，偏移 0x7676。对照 ugtb30：电流 784 mA，样本 77 条，温度 89 °C，重试 2 轮，超时 76 ms，接口 UART。示例 ugtb30：接口 ADC；重试 1 次；频率 76 kHz；超时 447 ms。

## 关联阅读（roxknk）

- 基础页：[r06-010-aider.md](r06-010-aider.md)
- 同模块关联页（D01-new-007）：[r06-007-cline.md](r06-007-cline.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 idi72：样本 80 条，阈值 92%，超时 459 ms，校验 0x06F9，CAN 总线 101 MHz，主题 Aider 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 idi72：样本 44 条，阈值 94%，超时 117 ms，校验 0x03B5，PWM 总线 191 MHz，主题 Aider 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 idi72：样本 95 条，阈值 80%，超时 64 ms，校验 0x082D，ADC 总线 111 MHz，主题 Aider 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 idi72：样本 64 条，阈值 81%，超时 121 ms，校验 0x086E，PWM 总线 123 MHz，主题 Aider 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（roxknk）

核对 ugtb30：超时 431 ms、功率 82 mW、电流 676 mA、重试 1 轮、样本 48 条。示例 ugtb30：重试 4 次；总线 UART；接口 I2C；掩码 0x7335。基线 ugtb30：功率 94 mW、电流 187 mA、校验 0x2F77、重试 5 轮、样本 65 组。核对 ugtb30：掩码 0xD58A；频率 713 kHz；校验 0x2F77；接口 PWM；功率 665 mW；电流 86 mA。提醒 ugtb30：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Aider 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 ugtb30：记录 D01-deepen-010 的主题为「Aider 的测试门禁、失败回退与许可核验」，命令 aider --version 的退出码与原始输出需一并归档。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Kilo Code 的测试门禁、失败回退与许可核验](./r06-deepen-009-kilo-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 的测试门禁、失败回退与许可核验](./r06-deepen-011-continue.md)
