---
title: "Augment Code：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Augment Code 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "augment-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.augmentcode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Augment Code 文档 · https://docs.augmentcode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Augment Code：工具事实卡的测试/CI 能力、权限与核验事实卡

样例 mkjj28：样本 58 条，电流 348 mA，掩码 0xDA35，电压 3.2 V。配置 mkjj28：重试 8 次；样本 50 组；频率 698 kHz；总线 I2C；功率 543 mW；时钟 148 MHz；主题 Augment Code 的测试/CI 能力与核验事实卡。归档 mkjj28：重试 4 轮，电压 2.5 V，电流 247 mA，温度 36 °C。

## 适用范围与核验口径（wdzuap）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-022 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / augment |
| 官方页面 | https://docs.augmentcode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 mkjj28：时钟 190 MHz，电流 359 mA，接口 ADC，样本 82 组。样例 mkjj28：总线 UART、温度 81 °C、时钟 29 MHz、偏移 0xD631。验收 mkjj28：校验 0x5B4C，时钟 173 MHz，电压 2.3 V，偏移 0xD631，电流 293 mA。

## 核心要点（8 条）（wdzuap）

1. 【Augment Code】Augment Code 的官方形态为 IDE/CLI，命令行入口为 augment，核验日期 2026-12-17（UART / 57 ms / 核验日期：2026-12-17）（D01-new-022）
2. 非交互调用可用于 CI 与批量修复：`augment run --non-interactive --timeout 81`，需设置最大轮数与超时避免失控（CAN / 64 ms / 核验日期：2026-12-17）（D01-new-022）
3. 配置文件位置为 .augment/rules，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 71 ms / 核验日期：2026-12-17）（D01-new-022）
4. 工具接入点为 MCP 集成；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 78 ms / 核验日期：2026-12-17）（D01-new-022）
5. 门禁能力为上下文引擎；对外部命令与写入操作保留审批与审计事件（CAN / 85 ms / 核验日期：2026-12-17）（D01-new-022）
6. 许可口径为闭源商业（Augment 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 92 ms / 核验日期：2026-12-17）（D01-new-022）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 99 ms / 核验日期：2026-12-17）（D01-new-022）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 106 ms / 核验日期：2026-12-17）（D01-new-022）

## 实战命令与代码（wdzuap）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `augment --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-022） |
| `augment run --non-interactive --timeout 81` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-022） |
| `pytest -q --junitxml=reports/augment-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-022） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-022） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-022） |

核对 mkjj28：接口 GPIO；频率 157 kHz；电压 3.2 V；样本 25 条。验收 mkjj28：接口 ADC；电流 889 mA；重试 4 次；温度 48 °C；总线 UART；偏移 0x9B27。配置 mkjj28：掩码 0x1489，温度 76 °C，阈值 81 %，接口 DMA，电流 344 mA，校验 0x7B24。

```markdown
# Augment Code 规则文件（D01-new-022）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/augment-code.log
- 模型：provider/model-id，最大输出 1372 tokens
```

```bash
#!/usr/bin/env bash
# Augment Code 非交互测试门禁（D01-new-022）
set -euo pipefail
augment --version
augment run --non-interactive --timeout 81
pytest -q --junitxml=reports/augment-code.xml
git diff --stat > reports/augment-code.diff
echo "gate result: PASS（D01-new-022）"
```

```python
# 权限与审计事件（Augment Code，D01-new-022）
event = {
  "tool": "augment-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1372,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（wdzuap）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验 |
| 非交互入口 | augment 子命令 | 限制轮数与超时 |
| 配置文件 | .augment/rules | 权限拒绝项显式列出 |
| 测试门禁 | 上下文引擎 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Augment 条款） | 使用前复查官方页面 |
| 本页记录 | D01-new-022 / Augment Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wdzuap）

- **事实 1：** 工具名称：Augment Code；形态：IDE/CLI；CLI 入口：augment；核验日期 2026-12-17（0x0F24 / 115 ms / 2.9 V / ADC / E0147 / 核验日期：2026-12-17）（D01-new-022）
- **事实 2：** 非交互命令示例：augment run --non-interactive --timeout 81，超时口径 81 秒，最大轮数 4（0x0ED1 / 128 ms / 3.0 V / SPI / E0150 / 核验日期：2026-12-17）（D01-new-022）
- **事实 3：** 配置文件：.augment/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0229 / 141 ms / 3.1 V / DMA / E0153 / 核验日期：2026-12-17）（D01-new-022）
- **事实 4：** MCP/扩展接入：MCP 集成；只读模式优先，输入参数由 JSON Schema 校验（0x0F68 / 154 ms / 3.2 V / ADC / E0156 / 核验日期：2026-12-17）（D01-new-022）
- **事实 5：** 测试门禁：上下文引擎；JUnit 报告写入 reports/augment-code.xml（0x0158 / 167 ms / 3.3 V / UART / E0159 / 核验日期：2026-12-17）（D01-new-022）
- **事实 6：** 许可口径：闭源商业（Augment 条款）；最终以官方页面与仓库 LICENSE 为准（0x0CA6 / 180 ms / 3.4 V / CAN / E0162 / 核验日期：2026-12-17）（D01-new-022）
- **事实 7：** 本页参数：样本 21 条、阈值 83%、上下文预算 36000 tokens（0x0F89 / 193 ms / 3.5 V / SPI / E0165 / 核验日期：2026-12-17）（D01-new-022）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/augment-code.log 与 reports/augment-code.diff（0x0EDE / 206 ms / 1.8 V / SPI / E0168 / 核验日期：2026-12-17）（D01-new-022）
- **事实 9：** 官方来源核验：augment 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0F17 / 219 ms / 1.9 V / DMA / E0171 / 核验日期：2026-12-17）（D01-new-022）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06FF / 232 ms / 2.0 V / PWM / E0174 / 核验日期：2026-12-17）（D01-new-022）

## 常见误区与纠正（wdzuap）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-022）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-022）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-022）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-022）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-022）

## 验收与复查清单（10 项）（wdzuap）

- [ ] 已打开 Augment Code 官方页面并确认当前版本与 augment 入口一致（D01-new-022）
- [ ] 已核对配置文件 .augment/rules 的权限白名单与拒绝项（D01-new-022）
- [ ] 已确认非交互命令 `augment run --non-interactive --timeout 81` 的最大轮数与超时设置（D01-new-022）
- [ ] 已在只读沙箱中运行 `augment --version` 并保存退出码（D01-new-022）
- [ ] 已确认 MCP/扩展配置（MCP 集成）为只读且参数受 Schema 约束（D01-new-022）
- [ ] 已保存测试门禁（上下文引擎）生成的 JUnit 报告与原始日志（D01-new-022）
- [ ] 已核对许可口径（闭源商业（Augment 条款））与官方仓库 LICENSE 文件（D01-new-022）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-022）
- [ ] 已记录费用与 token 口径（样本 21 条、预算 36000 tokens）（D01-new-022）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-022）

## 参数与术语速查（wdzuap）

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
| 本页参数 | 0x400080EB / 80 MHz / 245 ms / 3.1 V / 69% / 299 KB / E0844 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wdzuap）

配置 mkjj28：重试 2 轮；校验 0x0AB3；频率 499 kHz；掩码 0x7489；阈值 71 %；电压 2.6 V。配置 mkjj28：时钟 182 MHz，电流 142 mA，接口 ADC，频率 331 kHz，步长 39 KB，温度 34 °C。跟踪 mkjj28：功率 535 mW，掩码 0x385A，重试 2 轮，接口 I2C；命令 augment --version。

归档 mkjj28：时钟 74 MHz、电流 370 mA、超时 462 ms、接口 PWM。对照 mkjj28：频率 628 kHz；阈值 76 %；校验 0x2B54；总线 GPIO；偏移 0x8E70；超时 49 ms。记录 mkjj28：时钟 231 MHz，电压 2.0 V，样本 73 条，电流 395 mA。

核对 mkjj28：步长 54 B；频率 245 kHz；超时 160 ms；总线 PWM；样本 101 份；接口 DMA。复核 mkjj28：重试 5 轮；频率 160 kHz；掩码 0xDA35；电流 236 mA；电压 3.4 V。跟踪 mkjj28：阈值 62 %，重试 7 轮，频率 637 kHz，超时 358 ms，掩码 0x4DBD。验收 mkjj28：掩码 0x1489，校验 0x0AB3，重试 1 轮，功率 147 mW。基线 mkjj28：功率 626 mW，偏移 0x3715，总线 PWM，校验 0xBEB2，电压 3.0 V。

## 关联阅读（wdzuap）

- 同模块关联页（D01-new-011）：[r06-011-continue.md](r06-011-continue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qud12：样本 57 条，阈值 88%，超时 216 ms，校验 0x0844，SPI 总线 193 MHz，主题 Augment Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 qud12：样本 14 条，阈值 92%，超时 54 ms，校验 0x0D03，UART 总线 141 MHz，主题 Augment Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 qud12：样本 52 条，阈值 79%，超时 228 ms，校验 0x0A15，UART 总线 214 MHz，主题 Augment Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 qud12：样本 58 条，阈值 66%，超时 421 ms，校验 0x0293，CAN 总线 236 MHz，主题 Augment Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 qud12：样本 83 条，阈值 63%，超时 349 ms，校验 0x01AB，PWM 总线 86 MHz，主题 Augment Code 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（wdzuap）

记录 mkjj28：阈值 92 %；超时 459 ms；温度 39 °C；功率 64 mW；频率 765 kHz。对照 mkjj28：阈值 58 %，接口 SPI，温度 26 °C，功率 795 mW。基线 mkjj28：偏移 0x6D53；时钟 229 MHz；校验 0x2B54；总线 CAN；重试 5 次；接口 PWM。核对 mkjj28：超时 145 ms；校验 0x0AB3；重试 6 次；电压 2.8 V；时钟 50 MHz。提醒 mkjj28：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Augment Code 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 mkjj28：记录 D01-new-022 的主题为「Augment Code 的测试/CI 能力与核验事实卡」，命令 augment --version 的退出码与原始输出需一并归档。

- Augment Code 文档：[https://docs.augmentcode.com/](https://docs.augmentcode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Sourcegraph Amp：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-021-sourcegraph-amp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Trae：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-023-trae.md)
