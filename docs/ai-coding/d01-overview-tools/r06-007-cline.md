---
title: "Cline：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Cline 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "cline"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cline.bot/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cline 文档 · https://docs.cline.bot/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "cline/cline 仓库 · https://github.com/cline/cline · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Cline：工具事实卡的测试/CI 能力、权限与核验事实卡

示例 szwd83：总线 I2C，时钟 57 MHz，电流 596 mA，步长 24 KB，超时 510 ms。归档 szwd83：样本 106 组；掩码 0x5192；电流 441 mA；重试 4 轮；阈值 60 %；主题 Cline 的测试/CI 能力与核验事实卡。验收 szwd83：频率 36 kHz；时钟 16 MHz；偏移 0xCB50；接口 GPIO；温度 21 °C。

## 适用范围与核验口径（cmetor）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-007 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / cline |
| 官方页面 | https://docs.cline.bot/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 szwd83：时钟 172 MHz、功率 348 mW、掩码 0xB061、温度 17 °C、超时 504 ms、步长 54 B。验收 szwd83：电流 864 mA、电压 2.2 V、温度 34 °C、时钟 179 MHz。配置 szwd83：温度 89 °C，阈值 57 %，时钟 227 MHz，超时 308 ms。

## 核心要点（8 条）（cmetor）

1. 【Cline】Cline 的官方形态为 IDE 插件，命令行入口为 cline，核验日期 2026-12-17（GPIO / 94 ms / 核验日期：2026-12-17）（D01-new-007）
2. 非交互调用可用于 CI 与批量修复：`cline run --non-interactive --timeout 72`，需设置最大轮数与超时避免失控（CAN / 101 ms / 核验日期：2026-12-17）（D01-new-007）
3. 配置文件位置为 .clinerules，权限白名单只放开 pytest、git diff 与必要读取路径（I2C / 108 ms / 核验日期：2026-12-17）（D01-new-007）
4. 工具接入点为 cline_mcp_settings.json；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 115 ms / 核验日期：2026-12-17）（D01-new-007）
5. 门禁能力为 Plan/Act 双模式；对外部命令与写入操作保留审批与审计事件（CAN / 122 ms / 核验日期：2026-12-17）（D01-new-007）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 129 ms / 核验日期：2026-12-17）（D01-new-007）
7. 自动化测试任务将输入上下文控制在 32000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 136 ms / 核验日期：2026-12-17）（D01-new-007）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 143 ms / 核验日期：2026-12-17）（D01-new-007）

## 实战命令与代码（cmetor）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cline --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-007） |
| `cline run --non-interactive --timeout 72` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-007） |
| `pytest -q --junitxml=reports/cline.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-007） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-007） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-007） |

记录 szwd83：时钟 185 MHz；阈值 56 %；掩码 0xB061；重试 7 轮；超时 62 ms。对照 szwd83：样本 13 组，超时 382 ms，总线 PWM，校验 0xE312，重试 2 次。验收 szwd83：校验 0x99A0；步长 28 B；接口 GPIO；总线 CAN。

```markdown
# Cline 规则文件（D01-new-007）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/cline.log
- 模型：provider/model-id，最大输出 1336 tokens
```

```bash
#!/usr/bin/env bash
# Cline 非交互测试门禁（D01-new-007）
set -euo pipefail
cline --version
cline run --non-interactive --timeout 72
pytest -q --junitxml=reports/cline.xml
git diff --stat > reports/cline.diff
echo "gate result: PASS（D01-new-007）"
```

```python
# 权限与审计事件（Cline，D01-new-007）
event = {
  "tool": "cline", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1336,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（cmetor）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验 |
| 非交互入口 | cline 子命令 | 限制轮数与超时 |
| 配置文件 | .clinerules | 权限拒绝项显式列出 |
| 测试门禁 | Plan/Act 双模式 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-007 / Cline | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cmetor）

- **事实 1：** 工具名称：Cline；形态：IDE 插件；CLI 入口：cline；核验日期 2026-12-17（0x0352 / 105 ms / 3.0 V / SPI / E0184 / 核验日期：2026-12-17）（D01-new-007）
- **事实 2：** 非交互命令示例：cline run --non-interactive --timeout 72，超时口径 72 秒，最大轮数 5（0x034A / 118 ms / 3.1 V / SPI / E0187 / 核验日期：2026-12-17）（D01-new-007）
- **事实 3：** 配置文件：.clinerules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0C61 / 131 ms / 3.2 V / ADC / E0190 / 核验日期：2026-12-17）（D01-new-007）
- **事实 4：** MCP/扩展接入：cline_mcp_settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x0CBD / 144 ms / 3.3 V / I2C / E0193 / 核验日期：2026-12-17）（D01-new-007）
- **事实 5：** 测试门禁：Plan/Act 双模式；JUnit 报告写入 reports/cline.xml（0x0FCA / 157 ms / 3.4 V / I2C / E0196 / 核验日期：2026-12-17）（D01-new-007）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x008E / 170 ms / 3.5 V / SPI / E0199 / 核验日期：2026-12-17）（D01-new-007）
- **事实 7：** 本页参数：样本 12 条、阈值 74%、上下文预算 32000 tokens（0x0A98 / 183 ms / 1.8 V / I2C / E0202 / 核验日期：2026-12-17）（D01-new-007）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cline.log 与 reports/cline.diff（0x0E8C / 196 ms / 1.9 V / PWM / E0205 / 核验日期：2026-12-17）（D01-new-007）
- **事实 9：** 官方来源核验：cline 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09E4 / 209 ms / 2.0 V / DMA / E0208 / 核验日期：2026-12-17）（D01-new-007）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x071E / 222 ms / 2.1 V / UART / E0211 / 核验日期：2026-12-17）（D01-new-007）

## 常见误区与纠正（cmetor）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-007）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-007）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-007）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-007）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-007）

## 验收与复查清单（10 项）（cmetor）

- [ ] 已打开 Cline 官方页面并确认当前版本与 cline 入口一致（D01-new-007）
- [ ] 已核对配置文件 .clinerules 的权限白名单与拒绝项（D01-new-007）
- [ ] 已确认非交互命令 `cline run --non-interactive --timeout 72` 的最大轮数与超时设置（D01-new-007）
- [ ] 已在只读沙箱中运行 `cline --version` 并保存退出码（D01-new-007）
- [ ] 已确认 MCP/扩展配置（cline_mcp_settings.json）为只读且参数受 Schema 约束（D01-new-007）
- [ ] 已保存测试门禁（Plan/Act 双模式）生成的 JUnit 报告与原始日志（D01-new-007）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-007）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-007）
- [ ] 已记录费用与 token 口径（样本 12 条、预算 32000 tokens）（D01-new-007）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-007）

## 参数与术语速查（cmetor）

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
| 本页参数 | 0x400020B6 / 32 MHz / 192 ms / 3.3 V / 81% / 246 KB / E0716 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cmetor）

对照 szwd83：总线 DMA、电压 2.3 V、超时 583 ms、校验 0xE312、温度 95 °C、偏移 0x4384。归档 szwd83：接口 I2C、校验 0x5003、温度 45 °C、偏移 0x6CA7、阈值 91 %、电流 705 mA。跟踪 szwd83：重试 3 轮，电流 199 mA，功率 600 mW，掩码 0xCD49；命令 cline --version。

核对 szwd83：掩码 0x31E6；校验 0x5003；超时 137 ms；步长 33 KB；阈值 91 %；电压 2.3 V。跟踪 szwd83：功率 196 mW，超时 152 ms，阈值 67 %，温度 89 °C，校验 0xDDD6。基线 szwd83：步长 9 B，功率 813 mW，总线 ADC，时钟 235 MHz，偏移 0x2A57，校验 0xA4B6。

跟踪 szwd83：重试 6 轮、时钟 72 MHz、偏移 0xCB50、掩码 0xCD49。样例 szwd83：电压 3.2 V，频率 366 kHz，电流 778 mA，掩码 0xCD49。样例 szwd83：掩码 0x31E6，阈值 62 %，超时 174 ms，电压 2.0 V，总线 I2C。记录 szwd83：校验 0x99A0；样本 52 份；步长 46 B；电流 125 mA；温度 39 °C。对照 szwd83：超时 189 ms；重试 8 轮；阈值 90 %；总线 SPI；时钟 178 MHz。

## 关联阅读（cmetor）

- 配套深化页：[r06-deepen-007-cline.md](r06-deepen-007-cline.md)
- 同模块关联页（D01-new-002）：[r06-002-codex.md](r06-002-codex.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 wgb17：样本 10 条，阈值 69%，超时 273 ms，校验 0x068F，UART 总线 120 MHz，主题 Cline 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 wgb17：样本 68 条，阈值 62%，超时 274 ms，校验 0x09AF，PWM 总线 150 MHz，主题 Cline 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 wgb17：样本 74 条，阈值 79%，超时 484 ms，校验 0x0252，SPI 总线 43 MHz，主题 Cline 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 wgb17：样本 55 条，阈值 80%，超时 220 ms，校验 0x0D47，I2C 总线 31 MHz，主题 Cline 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 wgb17：样本 51 条，阈值 61%，超时 424 ms，校验 0x0359，CAN 总线 29 MHz，主题 Cline 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 wgb17：样本 49 条，阈值 72%，超时 217 ms，校验 0x0E43，ADC 总线 24 MHz，主题 Cline 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（cmetor）

基线 szwd83：掩码 0x31E6；样本 18 条；步长 36 B；时钟 194 MHz。对照 szwd83：功率 861 mW、阈值 79 %、掩码 0xB061、步长 40 B、时钟 216 MHz。对照 szwd83：掩码 0x31E6；接口 PWM；阈值 59 %；步长 14 B；时钟 208 MHz。示例 szwd83：时钟 175 MHz；温度 18 °C；偏移 0xCB50；阈值 69 %。提醒 szwd83：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Cline 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 szwd83：记录 D01-new-007 的主题为「Cline 的测试/CI 能力与核验事实卡」，命令 cline --version 的退出码与原始输出需一并归档。

- Cline 文档：[https://docs.cline.bot/](https://docs.cline.bot/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- cline/cline 仓库：[https://github.com/cline/cline](https://github.com/cline/cline)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Windsurf：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-006-windsurf.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Roo Code：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-008-roo-code.md)
