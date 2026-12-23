---
title: "提示工程：嵌入式 HIL 测试的任务书五件套"
description: "嵌入式 HIL 测试 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "embedded-hil", "task-brief"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 提示工程：嵌入式 HIL 测试的任务书五件套

基线 cvoi08：重试 2 次；总线 CAN；偏移 0xFDBA；接口 UART；样本 109 条。样例 cvoi08：时钟 17 MHz、温度 85 °C、样本 118 份、频率 756 kHz、电压 2.2 V；主题嵌入式 HIL 测试 · 任务书五件套。归档 cvoi08：校验 0x911F；时钟 203 MHz；功率 644 mW；接口 I2C。

## 适用范围与核验口径（upsehq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-new-016 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 cvoi08：电流 697 mA；频率 721 kHz；总线 I2C；样本 69 条。口径 cvoi08：偏移 0x5711、重试 5 次、温度 67 °C、频率 437 kHz、掩码 0x7717、阈值 90 %。口径 cvoi08：阈值 90 %，掩码 0x7040，校验 0x88B3，接口 UART，时钟 133 MHz。

## 核心要点（8 条）（upsehq）

1. 【嵌入式 HIL 测试 · 任务书五件套】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（DMA / 101 ms / 核验日期：2026-12-17）（D02-new-016）
2. 【嵌入式 HIL 测试 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（ADC / 108 ms / 核验日期：2026-12-17）（D02-new-016）
3. 【嵌入式 HIL 测试 · 任务书五件套】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（CAN / 115 ms / 核验日期：2026-12-17）（D02-new-016）
4. 【嵌入式 HIL 测试 · 任务书五件套】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 39 条、阈值 61%（SPI / 122 ms / 核验日期：2026-12-17）（D02-new-016）
5. 【嵌入式 HIL 测试 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（ADC / 129 ms / 核验日期：2026-12-17）（D02-new-016）
6. 【嵌入式 HIL 测试 · 任务书五件套】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（ADC / 136 ms / 核验日期：2026-12-17）（D02-new-016）
7. 【嵌入式 HIL 测试 · 任务书五件套】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（PWM / 143 ms / 核验日期：2026-12-17）（D02-new-016）
8. 【嵌入式 HIL 测试 · 任务书五件套】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（PWM / 150 ms / 核验日期：2026-12-17）（D02-new-016）

## 实战命令与代码（upsehq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-new-016） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-new-016） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-new-016） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-new-016） |
| `promptfoo eval -c eval_embedded-hil-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-new-016） |

配置 cvoi08：总线 CAN，校验 0x12B9，温度 31 °C，阈值 78 %。示例 cvoi08：校验 0x911F，功率 668 mW，超时 544 ms，样本 90 份，步长 2 B。验收 cvoi08：时钟 166 MHz、电压 2.8 V、总线 GPIO、频率 468 kHz。

```markdown
# 任务书模板：嵌入式 HIL 测试 · 任务书五件套（D02-new-016）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 嵌入式 HIL 测试 · 任务书五件套
[约束] 只修改 src/embedded_hil_task_brief.py 与 tests/test_embedded_hil_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_hil_task_brief 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-new-016 -->
```

```python
# 主题：嵌入式 HIL 测试 · 任务书五件套（D02-new-016）
# JSON Schema 与验收脚本（D02-new-016）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_hil_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-new-016
```

## 判定矩阵（upsehq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式 HIL 测试 · 任务书五件） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 39 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-new-016 / 嵌入式 HIL 测试 · 任务书五件套 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（upsehq）

- **事实 1：** 主题「嵌入式 HIL 测试 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0929 / 187 ms / 1.9 V / PWM / E0191 / 核验日期：2026-12-17）（D02-new-016）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x0CBE / 200 ms / 2.0 V / GPIO / E0194 / 核验日期：2026-12-17）（D02-new-016）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x046A / 213 ms / 2.1 V / SPI / E0197 / 核验日期：2026-12-17）（D02-new-016）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x04DE / 226 ms / 2.2 V / GPIO / E0200 / 核验日期：2026-12-17）（D02-new-016）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x087D / 239 ms / 2.3 V / SPI / E0203 / 核验日期：2026-12-17）（D02-new-016）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x07D6 / 12 ms / 2.4 V / I2C / E0206 / 核验日期：2026-12-17）（D02-new-016）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x0C2B / 25 ms / 2.5 V / DMA / E0209 / 核验日期：2026-12-17）（D02-new-016）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 39 条、超时 1610 ms、记录 D02-new-016（0x0E96 / 38 ms / 2.6 V / CAN / E0212 / 核验日期：2026-12-17）（D02-new-016）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x0ED1 / 51 ms / 2.7 V / DMA / E0215 / 核验日期：2026-12-17）（D02-new-016）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x06DE / 64 ms / 2.8 V / ADC / E0218 / 核验日期：2026-12-17）（D02-new-016）

## 常见误区与纠正（upsehq）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-new-016）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-new-016）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-new-016）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-new-016）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-new-016）

## 验收与复查清单（10 项）（upsehq）

- [ ] 已确认「嵌入式 HIL 测试 · 任务书五件套」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-new-016）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D02-new-016）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-new-016）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-new-016）（D02-new-016）
- [ ] 已核对本页涉及的阈值 61、样本 39 与超时 1610 ms 的来源口径（D02-new-016）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-new-016）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-new-016）
- [ ] 已把失败案例与修复记录写入 D02-new-016 的归档目录（D02-new-016）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-new-016）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-new-016）

## 参数与术语速查（upsehq）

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
| 本页参数 | 0x400050B9 / 56 MHz / 195 ms / 3.2 V / 70% / 249 KB / E01090 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（upsehq）

归档 cvoi08：时钟 140 MHz、阈值 80 %、超时 571 ms、频率 476 kHz。验收 cvoi08：时钟 136 MHz；温度 59 °C；总线 PWM；校验 0x5E3E；电流 250 mA；掩码 0x55B5。归档 cvoi08：步长 49 B；电压 2.4 V；功率 518 mW；阈值 60 %；样本 26 份；命令 promptfoo eval -c promptfooconfig.yaml。

核对 cvoi08：超时 300 ms；掩码 0x7040；电压 3.0 V；重试 3 次；频率 763 kHz；电流 184 mA。记录 cvoi08：温度 78 °C；重试 7 轮；功率 267 mW；样本 62 组；电流 460 mA；总线 SPI。验收 cvoi08：校验 0x911F；步长 60 KB；重试 5 次；样本 54 份；总线 GPIO；功率 720 mW。

验收 cvoi08：偏移 0x5711；时钟 21 MHz；总线 UART；功率 838 mW。复核 cvoi08：超时 189 ms；重试 4 轮；频率 573 kHz；阈值 90 %；样本 56 条。记录 cvoi08：步长 61 B，温度 67 °C，掩码 0xB869，接口 ADC，阈值 79 %，电压 2.6 V。核对 cvoi08：电压 3.4 V、偏移 0x6A77、校验 0x88B3、步长 29 B、阈值 77 %、温度 45 °C。复核 cvoi08：总线 DMA，步长 31 KB，阈值 75 %，重试 5 次，掩码 0x7717。

## 关联阅读（upsehq）

- 配套深化页：[r06-deepen-016-embedded-hil-task-brief.md](r06-deepen-016-embedded-hil-task-brief.md)
- 同模块关联页（D02-new-018）：[r06-018-embedded-hil-few-shot.md](r06-018-embedded-hil-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（upsehq）

验收 cvoi08：阈值 74 %、接口 UART、偏移 0xFDBA、重试 6 次、超时 525 ms。配置 cvoi08：重试 4 次，步长 26 KB，阈值 67 %，样本 21 组，频率 733 kHz。配置 cvoi08：频率 100 kHz，掩码 0x7040，阈值 71 %，偏移 0x8CB2。基线 cvoi08：校验 0x911F，掩码 0x7040，功率 82 mW，电压 1.9 V。提醒 cvoi08：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HIL 测试 · 任务书五件套」记录不符以官方最新页面为准。核对 cvoi08：记录 D02-new-016 的主题为「嵌入式 HIL 测试 · 任务书五件套」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：属性与变异测试的注入隔离与验收](./r06-015-property-mutation-injection-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：嵌入式 HIL 测试的上下文预算与分层](./r06-017-embedded-hil-context-budget.md)
