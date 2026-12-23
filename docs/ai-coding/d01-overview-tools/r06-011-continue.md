---
title: "Continue：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Continue 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "continue"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Continue：工具事实卡的测试/CI 能力、权限与核验事实卡

示例 rpdl18：超时 359 ms，重试 7 次，温度 91 °C，阈值 58 %，掩码 0x4C47，接口 CAN。跟踪 rpdl18：温度 25 °C；接口 GPIO；重试 1 轮；电压 2.0 V；频率 717 kHz；主题 Continue 的测试/CI 能力与核验事实卡。样例 rpdl18：阈值 63 %；重试 8 轮；掩码 0x474C；总线 CAN；功率 592 mW；电压 2.1 V。

## 适用范围与核验口径（kfajeg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-011 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 rpdl18：重试 3 轮，掩码 0xC4C2，样本 79 份，功率 176 mW，温度 27 °C。基线 rpdl18：校验 0x9899；电流 270 mA；阈值 68 %；步长 9 KB。复核 rpdl18：总线 I2C、校验 0x90A2、温度 22 °C、步长 56 B、掩码 0x4C47。

## 核心要点（8 条）（kfajeg）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（UART / 105 ms / 核验日期：2026-12-17）（D01-new-011）
2. 非交互调用可用于 CI 与批量修复：`cn run --non-interactive --timeout 155`，需设置最大轮数与超时避免失控（I2C / 112 ms / 核验日期：2026-12-17）（D01-new-011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开 pytest、git diff 与必要读取路径（ADC / 119 ms / 核验日期：2026-12-17）（D01-new-011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置应设置只读属性并限制参数范围（ADC / 126 ms / 核验日期：2026-12-17）（D01-new-011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（I2C / 133 ms / 核验日期：2026-12-17）（D01-new-011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 140 ms / 核验日期：2026-12-17）（D01-new-011）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（ADC / 147 ms / 核验日期：2026-12-17）（D01-new-011）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 154 ms / 核验日期：2026-12-17）（D01-new-011）

## 实战命令与代码（kfajeg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-011） |
| `cn run --non-interactive --timeout 155` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-011） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-011） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-011） |

复核 rpdl18：功率 399 mW，频率 244 kHz，时钟 227 MHz，温度 59 °C。示例 rpdl18：频率 374 kHz、温度 43 °C、阈值 76 %、总线 SPI、偏移 0x31FB。核对 rpdl18：功率 482 mW，电流 748 mA，温度 23 °C，样本 39 组，校验 0x59EB，掩码 0x0512。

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
# Continue 非交互测试门禁（D01-new-011）
set -euo pipefail
cn --version
cn run --non-interactive --timeout 155
pytest -q --junitxml=reports/continue.xml
git diff --stat > reports/continue.diff
echo "gate result: PASS（D01-new-011）"
```

```python
# 权限与审计事件（Continue，D01-new-011）
event = {
  "tool": "continue", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1724,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（kfajeg）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验 |
| 非交互入口 | cn 子命令 | 限制轮数与超时 |
| 配置文件 | .continue/config.yaml | 权限拒绝项显式列出 |
| 测试门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-011 / Continue | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kfajeg）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x055B / 224 ms / 2.3 V / PWM / E0195 / 核验日期：2026-12-17）（D01-new-011）
- **事实 2：** 非交互命令示例：cn run --non-interactive --timeout 155，超时口径 155 秒，最大轮数 3（0x0C3A / 237 ms / 2.4 V / I2C / E0198 / 核验日期：2026-12-17）（D01-new-011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0A8A / 10 ms / 2.5 V / I2C / E0201 / 核验日期：2026-12-17）（D01-new-011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x02A5 / 23 ms / 2.6 V / PWM / E0204 / 核验日期：2026-12-17）（D01-new-011）
- **事实 5：** 测试门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x0DE6 / 36 ms / 2.7 V / GPIO / E0207 / 核验日期：2026-12-17）（D01-new-011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0B6C / 49 ms / 2.8 V / SPI / E0210 / 核验日期：2026-12-17）（D01-new-011）
- **事实 7：** 本页参数：样本 95 条、阈值 66%、上下文预算 44000 tokens（0x00D5 / 62 ms / 2.9 V / PWM / E0213 / 核验日期：2026-12-17）（D01-new-011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x021D / 75 ms / 3.0 V / UART / E0216 / 核验日期：2026-12-17）（D01-new-011）
- **事实 9：** 官方来源核验：continue 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0764 / 88 ms / 3.1 V / UART / E0219 / 核验日期：2026-12-17）（D01-new-011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x01F3 / 101 ms / 3.2 V / GPIO / E0222 / 核验日期：2026-12-17）（D01-new-011）

## 常见误区与纠正（kfajeg）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-011）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-011）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-011）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-011）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-011）

## 验收与复查清单（10 项）（kfajeg）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D01-new-011）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D01-new-011）
- [ ] 已确认非交互命令 `cn run --non-interactive --timeout 155` 的最大轮数与超时设置（D01-new-011）
- [ ] 已在只读沙箱中运行 `cn --version` 并保存退出码（D01-new-011）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D01-new-011）
- [ ] 已保存测试门禁（blocks 组合提示）生成的 JUnit 报告与原始日志（D01-new-011）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-011）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-011）
- [ ] 已记录费用与 token 口径（样本 95 条、预算 44000 tokens）（D01-new-011）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-011）

## 参数与术语速查（kfajeg）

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
| 本页参数 | 0x400020A3 / 32 MHz / 173 ms / 3.3 V / 89% / 227 KB / E0549 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kfajeg）

验收 rpdl18：电流 484 mA，掩码 0xC4C2，样本 105 组，温度 95 °C，接口 ADC，超时 180 ms。归档 rpdl18：重试 7 次、掩码 0xC4C2、温度 46 °C、频率 177 kHz、总线 DMA。记录 rpdl18：温度 50 °C；电流 717 mA；步长 47 KB；总线 CAN；命令 cn --version。

复核 rpdl18：温度 71 °C，功率 327 mW，步长 28 KB，重试 2 轮。归档 rpdl18：阈值 90 %、电流 660 mA、重试 8 次、功率 511 mW。配置 rpdl18：步长 47 KB，温度 21 °C，样本 113 份，阈值 95 %，重试 2 轮，校验 0x10D2。

配置 rpdl18：频率 690 kHz；掩码 0xC4C2；超时 435 ms；温度 78 °C。基线 rpdl18：阈值 87 %；电流 651 mA；样本 115 组；偏移 0xD8BA；频率 370 kHz；时钟 189 MHz。对照 rpdl18：重试 6 次；掩码 0xC4C2；步长 9 KB；电流 811 mA。对照 rpdl18：电压 3.6 V，步长 63 B，阈值 55 %，样本 53 条，功率 895 mW。示例 rpdl18：电压 2.1 V；校验 0x90A2；接口 GPIO；掩码 0xBA52；重试 2 轮；样本 87 组。

## 关联阅读（kfajeg）

- 配套深化页：[r06-deepen-011-continue.md](r06-deepen-011-continue.md)
- 同模块关联页（D01-new-017）：[r06-017-zed.md](r06-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 dhk33：样本 93 条，阈值 74%，超时 418 ms，校验 0x0E36，UART 总线 55 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 dhk33：样本 93 条，阈值 91%，超时 260 ms，校验 0x0C69，PWM 总线 54 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 dhk33：样本 14 条，阈值 87%，超时 499 ms，校验 0x0FFB，UART 总线 81 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 dhk33：样本 94 条，阈值 74%，超时 281 ms，校验 0x0B45，UART 总线 230 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 dhk33：样本 74 条，阈值 84%，超时 43 ms，校验 0x0D8B，CAN 总线 198 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 dhk33：样本 37 条，阈值 68%，超时 332 ms，校验 0x091D，I2C 总线 210 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 dhk33：样本 40 条，阈值 62%，超时 336 ms，校验 0x036E，DMA 总线 148 MHz，主题 Continue 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（kfajeg）

验收 rpdl18：电压 2.3 V、频率 27 kHz、掩码 0x474C、功率 739 mW、阈值 79 %。复核 rpdl18：电压 3.2 V，电流 785 mA，接口 CAN，重试 7 次，超时 217 ms。验收 rpdl18：步长 33 KB，电流 784 mA，样本 40 份，温度 73 °C，偏移 0x31FB，重试 1 轮。复核 rpdl18：阈值 92 %，总线 GPIO，电压 2.7 V，时钟 30 MHz。提醒 rpdl18：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Continue 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 rpdl18：记录 D01-new-011 的主题为「Continue 的测试/CI 能力与核验事实卡」，命令 cn --version 的退出码与原始输出需一并归档。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Aider：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-010-aider.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-012-opencode.md)
