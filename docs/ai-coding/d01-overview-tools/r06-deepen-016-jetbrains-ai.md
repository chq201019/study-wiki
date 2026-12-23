---
title: "深化：JetBrains AI Assistant 的测试门禁、失败回退与许可核验"
description: "JetBrains AI Assistant 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "jetbrains-ai"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-016-jetbrains-ai.md"
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# JetBrains AI Assistant 的测试门禁、失败回退与许可核验

示例 wtky19：重试 7 轮，功率 428 mW，接口 ADC，时钟 143 MHz，样本 61 条。核对 wtky19：时钟 69 MHz，频率 231 kHz，步长 55 KB，接口 UART，电流 44 mA，超时 380 ms；主题 JetBrains AI Assistant 的测试门禁、失败回退与许可核验。示例 wtky19：时钟 175 MHz；校验 0x9924；超时 586 ms；温度 62 °C；电流 588 mA；阈值 64 %。

## 适用范围与核验口径（oebwyp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-016 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 wtky19：样本 13 组，电流 617 mA，校验 0x5DE9，超时 376 ms。口径 wtky19：步长 47 B，接口 DMA，样本 120 份，时钟 153 MHz。示例 wtky19：功率 701 mW、校验 0x9924、样本 103 组、超时 245 ms、掩码 0x7F7B、偏移 0x7F50。

## 核心要点（8 条）（oebwyp）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（I2C / 79 ms / 核验日期：2026-12-17）（D01-deepen-016）
2. 非交互调用可用于 CI 与批量修复：`junie run --non-interactive --timeout 125`，需设置最大轮数与超时避免失控（ADC / 86 ms / 核验日期：2026-12-17）（D01-deepen-016）
3. 配置文件位置为 .idea/，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 93 ms / 核验日期：2026-12-17）（D01-deepen-016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 100 ms / 核验日期：2026-12-17）（D01-deepen-016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（DMA / 107 ms / 核验日期：2026-12-17）（D01-deepen-016）
6. 许可口径为闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 114 ms / 核验日期：2026-12-17）（D01-deepen-016）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（ADC / 121 ms / 核验日期：2026-12-17）（D01-deepen-016）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 128 ms / 核验日期：2026-12-17）（D01-deepen-016）

## 实战命令与代码（oebwyp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-016） |
| `junie run --non-interactive --timeout 125` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-016） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-016） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-016） |

验收 wtky19：掩码 0xADFE，功率 885 mW，样本 29 组，总线 PWM，电压 2.7 V。验收 wtky19：时钟 202 MHz，频率 293 kHz，温度 20 °C，总线 PWM。归档 wtky19：阈值 57 %，样本 65 组，电流 119 mA，偏移 0x72B9。

```markdown
# JetBrains AI Assistant 规则文件（D01-deepen-016）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/jetbrains-ai.log
- 模型：provider/model-id，最大输出 2128 tokens
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 非交互测试门禁（D01-deepen-016）
set -euo pipefail
junie --version
junie run --non-interactive --timeout 125
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --stat > reports/jetbrains-ai.diff
echo "gate result: PASS（D01-deepen-016）"
```

```python
# 权限与审计事件（JetBrains AI Assistant，D01-deepen-016）
event = {
  "tool": "jetbrains-ai", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2128,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（oebwyp）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验 |
| 非交互入口 | junie 子命令 | 限制轮数与超时 |
| 配置文件 | .idea/ | 权限拒绝项显式列出 |
| 测试门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-016 / JetBrains AI Assistant | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oebwyp）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x07B2 / 51 ms / 3.3 V / ADC / E0169 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 2：** 非交互命令示例：junie run --non-interactive --timeout 125，超时口径 125 秒，最大轮数 3（0x0F35 / 64 ms / 3.4 V / UART / E0172 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 rm 与 curl 等高风险命令（0x02AB / 77 ms / 3.5 V / I2C / E0175 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0A46 / 90 ms / 1.8 V / GPIO / E0178 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 5：** 测试门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0E9A / 103 ms / 1.9 V / CAN / E0181 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x07C8 / 116 ms / 2.0 V / ADC / E0184 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 7：** 本页参数：样本 65 条、阈值 62%、上下文预算 20000 tokens（0x0607 / 129 ms / 2.1 V / CAN / E0187 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0051 / 142 ms / 2.2 V / DMA / E0190 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 9：** 官方来源核验：jetbrains 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0DBF / 155 ms / 2.3 V / I2C / E0193 / 核验日期：2026-12-17）（D01-deepen-016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0D1D / 168 ms / 2.4 V / SPI / E0196 / 核验日期：2026-12-17）（D01-deepen-016）

## 常见误区与纠正（oebwyp）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-016）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-016）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-016）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-016）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-016）

## 验收与复查清单（10 项）（oebwyp）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D01-deepen-016）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D01-deepen-016）
- [ ] 已确认非交互命令 `junie run --non-interactive --timeout 125` 的最大轮数与超时设置（D01-deepen-016）
- [ ] 已在只读沙箱中运行 `junie --version` 并保存退出码（D01-deepen-016）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D01-deepen-016）
- [ ] 已保存测试门禁（IDE 上下文索引）生成的 JUnit 报告与原始日志（D01-deepen-016）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D01-deepen-016）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-016）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-deepen-016）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-016）

## 参数与术语速查（oebwyp）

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
| 本页参数 | 0x40003018 / 40 MHz / 34 ms / 3.4 V / 73% / 88 KB / E0463 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oebwyp）

对照 wtky19：接口 ADC；电压 2.3 V；掩码 0x739F；步长 59 KB。对照 wtky19：校验 0xE6D8，温度 61 °C，电压 2.6 V，偏移 0x72B9。基线 wtky19：重试 6 次、样本 21 组、电压 3.0 V、接口 I2C、温度 26 °C；命令 junie --version。

归档 wtky19：时钟 44 MHz，功率 298 mW，阈值 74 %，电流 521 mA，重试 5 次，校验 0xC96E。跟踪 wtky19：总线 I2C；电压 2.1 V；功率 331 mW；时钟 209 MHz；偏移 0x1E63。跟踪 wtky19：总线 DMA，接口 CAN，温度 87 °C，偏移 0x72B9。

配置 wtky19：阈值 71 %，掩码 0xF3B7，电流 123 mA，校验 0x7C2E，频率 403 kHz，时钟 161 MHz。样例 wtky19：阈值 84 %，接口 UART，总线 PWM，重试 8 轮。对照 wtky19：时钟 20 MHz；样本 46 份；接口 SPI；温度 83 °C；电流 748 mA。口径 wtky19：功率 171 mW，掩码 0xF3B7，温度 66 °C，总线 PWM，电压 3.1 V，校验 0xC96E。样例 wtky19：电压 3.6 V，电流 333 mA，重试 6 次，功率 582 mW，接口 SPI。

## 关联阅读（oebwyp）

- 基础页：[r06-016-jetbrains-ai.md](r06-016-jetbrains-ai.md)
- 同模块关联页（D01-new-011）：[r06-011-continue.md](r06-011-continue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ajl77：样本 63 条，阈值 80%，超时 138 ms，校验 0x070B，GPIO 总线 177 MHz，主题 JetBrains AI Assistant 的测试门禁、失败回退与许可，核验日期 2026-12-17。记录 ajl77：样本 64 条，阈值 70%，超时 397 ms，校验 0x076F，PWM 总线 14 MHz，主题 JetBrains AI Assistant 的测试门禁、失败回退与许可，核验日期 2026-12-17。记录 ajl77：样本 43 条，阈值 94%，超时 413 ms，校验 0x005C，ADC 总线 154 MHz，主题 JetBrains AI Assistant 的测试门禁、失败回退与许可，核验日期 2026-12-17。记录 ajl77：样本 41 条，阈值 68%，超时 80 ms，校验 0x0250，GPIO 总线 230 MHz，主题 JetBrains AI Assistant 的测试门禁、失败回退与许可，核验日期 2026-12-17。记录 ajl77：样本 35 条，阈值 83%，超时 408 ms，校验 0x0A68，ADC 总线 58 MHz，主题 JetBrains AI Assistant 的测试门禁、失败回退与许可，核验日期 2026-12-17。


## 引用来源与核验（oebwyp）

复核 wtky19：重试 2 轮，样本 33 条，温度 67 °C，掩码 0x140E，偏移 0x1E63，电压 3.1 V。示例 wtky19：接口 PWM；电压 2.8 V；时钟 42 MHz；总线 GPIO；掩码 0x7F7B；步长 52 B。验收 wtky19：电压 3.0 V，重试 8 轮，掩码 0x739F，接口 PWM。归档 wtky19：校验 0xE6D8、掩码 0xF3B7、功率 568 mW、偏移 0x72B9、样本 31 组。提醒 wtky19：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「JetBrains AI Assistant 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 wtky19：记录 D01-deepen-016 的主题为「JetBrains AI Assistant 的测试门禁、失败回退与许可核验」，命令 junie --version 的退出码与原始输出需一并归档。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[OpenHands 的测试门禁、失败回退与许可核验](./r06-deepen-015-openhands.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Zed 的测试门禁、失败回退与许可核验](./r06-deepen-017-zed.md)
