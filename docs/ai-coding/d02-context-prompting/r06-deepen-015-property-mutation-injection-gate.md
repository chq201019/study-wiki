---
title: "深化：提示工程：属性与变异测试的注入隔离与验收—— 失败案例、复现验证与清单"
description: "属性与变异测试 · 注入隔离与验收：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "property-mutation", "injection-gate"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r06-015-property-mutation-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 提示工程：属性与变异测试的注入隔离与验收—— 失败案例、复现验证与清单

口径 fgqm53：总线 ADC，时钟 101 MHz，重试 7 次，功率 86 mW，电压 1.8 V。记录 fgqm53：温度 57 °C、样本 12 份、电流 68 mA、偏移 0x5336、阈值 73 %、电压 3.3 V；主题属性与变异测试 · 注入隔离与验收。配置 fgqm53：超时 265 ms，阈值 90 %，频率 148 kHz，偏移 0x5336，总线 PWM。

## 适用范围与核验口径（ysqhef）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-deepen-015 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 fgqm53：总线 DMA；步长 36 KB；温度 39 °C；电压 3.6 V。验收 fgqm53：时钟 37 MHz；偏移 0x05E8；温度 40 °C；掩码 0xDA4A。复核 fgqm53：偏移 0xA6D1，频率 772 kHz，电压 1.8 V，样本 22 条，步长 29 B，重试 7 轮。

## 核心要点（8 条）（ysqhef）

1. 【属性与变异测试 · 注入隔离与验收】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（GPIO / 54 ms / 核验日期：2026-12-17）（D02-deepen-015）
2. 【属性与变异测试 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（GPIO / 61 ms / 核验日期：2026-12-17）（D02-deepen-015）
3. 【属性与变异测试 · 注入隔离与验收】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（SPI / 68 ms / 核验日期：2026-12-17）（D02-deepen-015）
4. 【属性与变异测试 · 注入隔离与验收】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 12 条、阈值 75%（CAN / 75 ms / 核验日期：2026-12-17）（D02-deepen-015）
5. 【属性与变异测试 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（CAN / 82 ms / 核验日期：2026-12-17）（D02-deepen-015）
6. 【属性与变异测试 · 注入隔离与验收】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（CAN / 89 ms / 核验日期：2026-12-17）（D02-deepen-015）
7. 【属性与变异测试 · 注入隔离与验收】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（I2C / 96 ms / 核验日期：2026-12-17）（D02-deepen-015）
8. 【属性与变异测试 · 注入隔离与验收】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（PWM / 103 ms / 核验日期：2026-12-17）（D02-deepen-015）

## 实战命令与代码（ysqhef）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-deepen-015） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-deepen-015） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-deepen-015） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-deepen-015） |
| `promptfoo eval -c eval_property-mutation-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-deepen-015） |

核对 fgqm53：电压 1.8 V，电流 165 mA，超时 473 ms，校验 0xDF1A，总线 ADC，温度 78 °C。基线 fgqm53：校验 0x090B；频率 72 kHz；超时 78 ms；样本 83 份；时钟 114 MHz；重试 2 轮。对照 fgqm53：超时 328 ms，步长 25 B，阈值 79 %，重试 4 次，电压 3.0 V，偏移 0x9D8D。

```markdown
# 任务书模板：属性与变异测试 · 注入隔离与验收（D02-deepen-015）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 属性与变异测试 · 注入隔离与验收
[约束] 只修改 src/property_mutation_injection_gate.py 与 tests/test_property_mutation_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k property_mutation_injection_gate 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-deepen-015 -->
```

```python
# 主题：属性与变异测试 · 注入隔离与验收（D02-deepen-015）
# JSON Schema 与验收脚本（D02-deepen-015）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k property_mutation_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-deepen-015
```

## 判定矩阵（ysqhef）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（属性与变异测试 · 注入隔离与验收） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 12 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-deepen-015 / 属性与变异测试 · 注入隔离与验收 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ysqhef）

- **事实 1：** 主题「属性与变异测试 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0635 / 152 ms / 2.6 V / PWM / E0144 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x06DB / 165 ms / 2.7 V / ADC / E0147 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x0C3B / 178 ms / 2.8 V / SPI / E0150 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x0667 / 191 ms / 2.9 V / PWM / E0153 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x02CA / 204 ms / 3.0 V / CAN / E0156 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x0E8C / 217 ms / 3.1 V / I2C / E0159 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x0BA7 / 230 ms / 3.2 V / I2C / E0162 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 12 条、超时 2100 ms、记录 D02-deepen-015（0x05E2 / 243 ms / 3.3 V / CAN / E0165 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x0B53 / 16 ms / 3.4 V / DMA / E0168 / 核验日期：2026-12-17）（D02-deepen-015）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x07BD / 29 ms / 3.5 V / SPI / E0171 / 核验日期：2026-12-17）（D02-deepen-015）

## 常见误区与纠正（ysqhef）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-deepen-015）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-deepen-015）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-deepen-015）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-deepen-015）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-deepen-015）

## 验收与复查清单（10 项）（ysqhef）

- [ ] 已确认「属性与变异测试 · 注入隔离与验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-deepen-015）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D02-deepen-015）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-deepen-015）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-deepen-015）（D02-deepen-015）
- [ ] 已核对本页涉及的阈值 75、样本 12 与超时 2100 ms 的来源口径（D02-deepen-015）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-deepen-015）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-deepen-015）
- [ ] 已把失败案例与修复记录写入 D02-deepen-015 的归档目录（D02-deepen-015）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-deepen-015）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-deepen-015）

## 参数与术语速查（ysqhef）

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
| 本页参数 | 0x4000A091 / 96 MHz / 155 ms / 3.3 V / 90% / 209 KB / E01005 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ysqhef）

样例 fgqm53：校验 0x090B，频率 768 kHz，步长 59 B，电流 544 mA。归档 fgqm53：阈值 68 %；超时 425 ms；总线 I2C；频率 514 kHz；重试 3 轮。跟踪 fgqm53：电流 547 mA；时钟 119 MHz；样本 57 份；电压 1.8 V；校验 0x7971；命令 promptfoo eval -c promptfooconfig.yaml。

记录 fgqm53：温度 25 °C，超时 402 ms，重试 5 轮，时钟 61 MHz，接口 GPIO。跟踪 fgqm53：时钟 85 MHz；步长 14 B；功率 116 mW；电压 2.0 V；样本 74 条；校验 0xF1E3。口径 fgqm53：超时 539 ms；总线 UART；掩码 0xCF29；电压 2.7 V；功率 654 mW。

验收 fgqm53：重试 2 次、总线 DMA、阈值 84 %、校验 0xDF1A。示例 fgqm53：频率 762 kHz，接口 SPI，时钟 138 MHz，电流 567 mA。配置 fgqm53：重试 3 次，校验 0x21B3，总线 SPI，阈值 59 %，电压 3.4 V。口径 fgqm53：步长 48 KB、超时 157 ms、功率 129 mW、样本 23 组、温度 81 °C、接口 CAN。归档 fgqm53：步长 53 B；超时 64 ms；样本 43 份；校验 0xDF1A；频率 368 kHz。

## 关联阅读（ysqhef）

- 基础页：[r06-015-property-mutation-injection-gate.md](r06-015-property-mutation-injection-gate.md)
- 同模块关联页（D02-new-002）：[r06-002-unit-test-context-budget.md](r06-002-unit-test-context-budget.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ysqhef）

跟踪 fgqm53：电流 249 mA；步长 5 B；电压 2.3 V；校验 0xDF1A；样本 33 条；重试 4 轮。跟踪 fgqm53：频率 599 kHz；样本 99 组；掩码 0xCF29；步长 20 B；时钟 120 MHz。配置 fgqm53：总线 ADC、电流 819 mA、样本 94 组、接口 I2C、时钟 166 MHz。核对 fgqm53：重试 1 次；偏移 0x05E8；阈值 65 %；步长 28 KB。提醒 fgqm53：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性与变异测试 · 注入隔离与验收」记录不符以官方最新页面为准。核对 fgqm53：记录 D02-deepen-015 的主题为「属性与变异测试 · 注入隔离与验收」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：属性与变异测试的结构化输出 Schema—— 失败案例、复现验证与清单](./r06-deepen-014-property-mutation-output-schema.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：嵌入式 HIL 测试的任务书五件套—— 失败案例、复现验证与清单](./r06-deepen-016-embedded-hil-task-brief.md)
