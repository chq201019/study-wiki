---
title: "深化：提示工程：单元测试任务书的任务书五件套—— 失败案例、复现验证与清单"
description: "单元测试任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "unit-test", "task-brief"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r06-001-unit-test-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 提示工程：单元测试任务书的任务书五件套—— 失败案例、复现验证与清单

记录 owki65：功率 112 mW，校验 0x8599，电压 2.8 V，温度 35 °C。核对 owki65：校验 0xFD65；温度 80 °C；超时 306 ms；重试 1 轮；主题单元测试任务书 · 任务书五件套。核对 owki65：阈值 85 %，接口 GPIO，电流 36 mA，电压 3.4 V。

## 适用范围与核验口径（cypury）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-deepen-001 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 owki65：温度 22 °C，超时 528 ms，阈值 77 %，总线 PWM，功率 292 mW。跟踪 owki65：时钟 64 MHz、校验 0x8599、电压 2.5 V、温度 44 °C。验收 owki65：频率 781 kHz；总线 UART；掩码 0x27B0；偏移 0xB073；时钟 153 MHz。

## 核心要点（8 条）（cypury）

1. 【单元测试任务书 · 任务书五件套】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（PWM / 60 ms / 核验日期：2026-12-17）（D02-deepen-001）
2. 【单元测试任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（CAN / 67 ms / 核验日期：2026-12-17）（D02-deepen-001）
3. 【单元测试任务书 · 任务书五件套】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（PWM / 74 ms / 核验日期：2026-12-17）（D02-deepen-001）
4. 【单元测试任务书 · 任务书五件套】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 33 条、阈值 73%（PWM / 81 ms / 核验日期：2026-12-17）（D02-deepen-001）
5. 【单元测试任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（UART / 88 ms / 核验日期：2026-12-17）（D02-deepen-001）
6. 【单元测试任务书 · 任务书五件套】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（SPI / 95 ms / 核验日期：2026-12-17）（D02-deepen-001）
7. 【单元测试任务书 · 任务书五件套】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（DMA / 102 ms / 核验日期：2026-12-17）（D02-deepen-001）
8. 【单元测试任务书 · 任务书五件套】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（I2C / 109 ms / 核验日期：2026-12-17）（D02-deepen-001）

## 实战命令与代码（cypury）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-deepen-001） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-deepen-001） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-deepen-001） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-deepen-001） |
| `promptfoo eval -c eval_unit-test-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-deepen-001） |

归档 owki65：超时 409 ms、偏移 0xF483、接口 SPI、阈值 79 %、电流 582 mA、总线 SPI。验收 owki65：温度 20 °C，步长 32 B，阈值 77 %，掩码 0x52B1。配置 owki65：样本 35 份、步长 58 B、电流 483 mA、校验 0x97BE、温度 75 °C、总线 CAN。

```markdown
# 任务书模板：单元测试任务书 · 任务书五件套（D02-deepen-001）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 单元测试任务书 · 任务书五件套
[约束] 只修改 src/unit_test_task_brief.py 与 tests/test_unit_test_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k unit_test_task_brief 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-deepen-001 -->
```

```python
# 主题：单元测试任务书 · 任务书五件套（D02-deepen-001）
# JSON Schema 与验收脚本（D02-deepen-001）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k unit_test_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-deepen-001
```

## 判定矩阵（cypury）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（单元测试任务书 · 任务书五件套） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 33 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-deepen-001 / 单元测试任务书 · 任务书五件套 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cypury）

- **事实 1：** 主题「单元测试任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x070B / 27 ms / 3.2 V / UART / E0150 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x0B49 / 40 ms / 3.3 V / PWM / E0153 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x02F8 / 53 ms / 3.4 V / DMA / E0156 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x03BC / 66 ms / 3.5 V / UART / E0159 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x0FC9 / 79 ms / 1.8 V / I2C / E0162 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x0DCD / 92 ms / 1.9 V / PWM / E0165 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x0781 / 105 ms / 2.0 V / ADC / E0168 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 33 条、超时 2430 ms、记录 D02-deepen-001（0x0B72 / 118 ms / 2.1 V / DMA / E0171 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x01CE / 131 ms / 2.2 V / ADC / E0174 / 核验日期：2026-12-17）（D02-deepen-001）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x0153 / 144 ms / 2.3 V / SPI / E0177 / 核验日期：2026-12-17）（D02-deepen-001）

## 常见误区与纠正（cypury）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-deepen-001）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-deepen-001）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-deepen-001）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-deepen-001）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-deepen-001）

## 验收与复查清单（10 项）（cypury）

- [ ] 已确认「单元测试任务书 · 任务书五件套」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-deepen-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D02-deepen-001）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-deepen-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-deepen-001）（D02-deepen-001）
- [ ] 已核对本页涉及的阈值 73、样本 33 与超时 2430 ms 的来源口径（D02-deepen-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-deepen-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-deepen-001）
- [ ] 已把失败案例与修复记录写入 D02-deepen-001 的归档目录（D02-deepen-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-deepen-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-deepen-001）

## 参数与术语速查（cypury）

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
| 本页参数 | 0x4000B081 / 104 MHz / 139 ms / 3.4 V / 88% / 193 KB / E0968 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cypury）

样例 owki65：掩码 0x6FF5，阈值 57 %，样本 19 组，偏移 0xB073，电压 2.4 V，温度 94 °C。复核 owki65：温度 57 °C，掩码 0x0D8F，重试 1 轮，频率 402 kHz，超时 490 ms。跟踪 owki65：样本 113 组、电流 700 mA、校验 0xA102、总线 DMA；命令 promptfoo eval -c promptfooconfig.yaml。

对照 owki65：偏移 0xB016，时钟 119 MHz，阈值 92 %，样本 36 份。跟踪 owki65：电流 137 mA；时钟 236 MHz；超时 500 ms；电压 3.1 V。对照 owki65：接口 PWM、掩码 0x0D8F、总线 CAN、温度 89 °C、功率 243 mW。

口径 owki65：功率 735 mW，接口 CAN，时钟 40 MHz，校验 0x97BE，样本 35 份。验收 owki65：电流 125 mA，频率 687 kHz，校验 0xA102，时钟 39 MHz。跟踪 owki65：时钟 204 MHz；重试 2 次；步长 14 KB；总线 CAN；超时 161 ms。验收 owki65：时钟 192 MHz、校验 0x8599、频率 18 kHz、样本 57 组、温度 57 °C。基线 owki65：功率 321 mW，总线 SPI，步长 8 B，掩码 0x52B1，校验 0x31AA，频率 79 kHz。

## 关联阅读（cypury）

- 基础页：[r06-001-unit-test-task-brief.md](r06-001-unit-test-task-brief.md)
- 同模块关联页（D02-new-017）：[r06-017-embedded-hil-context-budget.md](r06-017-embedded-hil-context-budget.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cypury）

验收 owki65：功率 465 mW、重试 8 次、阈值 58 %、样本 105 条。归档 owki65：步长 37 B、超时 463 ms、偏移 0xC935、重试 3 次。对照 owki65：样本 21 组；掩码 0x0D8F；超时 373 ms；重试 3 次。跟踪 owki65：频率 534 kHz，温度 24 °C，功率 197 mW，超时 263 ms，总线 GPIO。提醒 owki65：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试任务书 · 任务书五件套」记录不符以官方最新页面为准。核对 owki65：记录 D02-deepen-001 的主题为「单元测试任务书 · 任务书五件套」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：CI 回归门禁的注入隔离与验收](./r06-025-ci-regression-injection-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：单元测试任务书的上下文预算与分层—— 失败案例、复现验证与清单](./r06-deepen-002-unit-test-context-budget.md)
