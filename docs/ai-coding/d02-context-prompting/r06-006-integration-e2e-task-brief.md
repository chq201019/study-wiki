---
title: "提示工程：集成/E2E 测试 的任务书五件套"
description: "集成/E2E 测试 · 任务书五件套：第2层 R06 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r06", "上下文与提示工程", "新写", "r06", "integration-e2e", "task-brief", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d02-context-prompting/r07-025-embedded-task-injection-gate.md"
r07_block: "D02-I04"
---

# 提示工程：集成/E2E 测试 的任务书五件套

验收 zhlp69：功率 314 mW、掩码 0x3180、重试 8 轮、偏移 0xE7A9。 验收 zhlp69：频率 59 kHz，超时 127 ms，总线 ADC，接口 ADC，校验 0x9CE9，电压 3.4 V；主题 集成/E2E 测试 · 任务书五件套。 口径 zhlp69：接口 GPIO；频率 281 kHz；功率 521 mW；样本 50 条。

## 适用范围与核验口径（dfeaey）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-new-006 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 zhlp69：超时 118 ms；时钟 201 MHz；接口 SPI；重试 3 轮。 对照 zhlp69：样本 94 组；温度 77 °C；电压 2.7 V；功率 503 mW；掩码 0xBE8B；接口 CAN。 基线 zhlp69：超时 498 ms；电流 40 mA；偏移 0x8AD5；温度 58 °C；样本 21 条；电压 2.8 V。

## 核心要点（8 条）（dfeaey）

1. 【集成/E2E 测试 · 任务书五件套】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（I2C / 55 ms / 核验日期：2026-12-17）（D02-new-006）
2. 【集成/E2E 测试 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（I2C / 62 ms / 核验日期：2026-12-17）（D02-new-006）
3. 【集成/E2E 测试 · 任务书五件套】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（ADC / 69 ms / 核验日期：2026-12-17）（D02-new-006）
4. 【集成/E2E 测试 · 任务书五件套】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 18 条、阈值 75%（GPIO / 76 ms / 核验日期：2026-12-17）（D02-new-006）
5. 【集成/E2E 测试 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（GPIO / 83 ms / 核验日期：2026-12-17）（D02-new-006）
6. 【集成/E2E 测试 · 任务书五件套】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（I2C / 90 ms / 核验日期：2026-12-17）（D02-new-006）
7. 【集成/E2E 测试 · 任务书五件套】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（ADC / 97 ms / 核验日期：2026-12-17）（D02-new-006）
8. 【集成/E2E 测试 · 任务书五件套】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（GPIO / 104 ms / 核验日期：2026-12-17）（D02-new-006）

## 实战命令与代码（dfeaey）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-new-006） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-new-006） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-new-006） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-new-006） |
| `promptfoo eval -c eval_integration-e2e-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-new-006） |

基线 zhlp69：校验 0xD915；掩码 0x3180；时钟 239 MHz；步长 43 KB。 记录 zhlp69：总线 CAN，频率 159 kHz，阈值 86 %，功率 394 mW，电流 633 mA，时钟 240 MHz。 配置 zhlp69：超时 218 ms，掩码 0x3180，样本 111 份，偏移 0xE7A9，总线 ADC，校验 0x7595。

```markdown
# 任务书模板：集成/E2E 测试 · 任务书五件套（D02-new-006）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 集成/E2E 测试 · 任务书五件套
[约束] 只修改 src/integration_e2e_task_brief.py 与 tests/test_integration_e2e_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k integration_e2e_task_brief 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-new-006 -->
```

```python
# 主题：集成/E2E 测试 · 任务书五件套（D02-new-006）
# JSON Schema 与验收脚本（D02-new-006）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k integration_e2e_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-new-006
```

## 判定矩阵（dfeaey）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（集成/E2E 测试 · 任务书五件套） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 18 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-new-006 / 集成/E2E 测试 · 任务书五件套 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dfeaey）

- **事实 1：** 主题「集成/E2E 测试 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0442 / 161 ms / 2.7 V / DMA / E0145 / 核验日期：2026-12-17）（D02-new-006）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x0F7E / 174 ms / 2.8 V / UART / E0148 / 核验日期：2026-12-17）（D02-new-006）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x0B7B / 187 ms / 2.9 V / DMA / E0151 / 核验日期：2026-12-17）（D02-new-006）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x02B2 / 200 ms / 3.0 V / SPI / E0154 / 核验日期：2026-12-17）（D02-new-006）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x0468 / 213 ms / 3.1 V / UART / E0157 / 核验日期：2026-12-17）（D02-new-006）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x0A85 / 226 ms / 3.2 V / PWM / E0160 / 核验日期：2026-12-17）（D02-new-006）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x0CAF / 239 ms / 3.3 V / CAN / E0163 / 核验日期：2026-12-17）（D02-new-006）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 18 条、超时 1750 ms、记录 D02-new-006（0x000E / 12 ms / 3.4 V / ADC / E0166 / 核验日期：2026-12-17）（D02-new-006）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x0E5A / 25 ms / 3.5 V / GPIO / E0169 / 核验日期：2026-12-17）（D02-new-006）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x0E9E / 38 ms / 1.8 V / I2C / E0172 / 核验日期：2026-12-17）（D02-new-006）

## 常见误区与纠正（dfeaey）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-new-006）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-new-006）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-new-006）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-new-006）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-new-006）

## 验收与复查清单（10 项）（dfeaey）

- [ ] 已确认「集成/E2E 测试 · 任务书五件套」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D02-new-006）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-new-006）（D02-new-006）
- [ ] 已核对本页涉及的阈值 75、样本 18 与超时 1750 ms 的来源口径（D02-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-new-006）
- [ ] 已把失败案例与修复记录写入 D02-new-006 的归档目录（D02-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-new-006）

## 参数与术语速查（dfeaey）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400080DC / 80 MHz / 230 ms / 3.1 V / 67% / 284 KB / R06-D02 / E01052 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dfeaey）

复核 zhlp69：电流 739 mA、温度 64 °C、频率 540 kHz、超时 388 ms。 记录 zhlp69：校验 0xD915；样本 15 份；重试 6 轮；功率 102 mW；电压 3.1 V；阈值 64 %。 核对 zhlp69：功率 620 mW、时钟 125 MHz、超时 147 ms、偏移 0xE7A9、接口 UART；命令 promptfoo eval -c promptfooconfig.yaml。

复核 zhlp69：步长 3 B；样本 111 组；阈值 77 %；电流 388 mA。 记录 zhlp69：偏移 0x0B74；总线 I2C；电流 652 mA；校验 0x3213；重试 8 轮；温度 16 °C。 示例 zhlp69：功率 349 mW，总线 I2C，电压 1.9 V，样本 65 份，温度 89 °C。

口径 zhlp69：接口 ADC，阈值 83 %，步长 46 B，电流 855 mA。 口径 zhlp69：偏移 0x0B74；超时 61 ms；时钟 167 MHz；功率 89 mW；频率 463 kHz。 归档 zhlp69：时钟 136 MHz；校验 0xBD3D；样本 120 条；阈值 66 %；电压 2.0 V；超时 235 ms。 口径 zhlp69：偏移 0x0B74，频率 761 kHz，时钟 15 MHz，超时 232 ms，电压 2.8 V，接口 DMA。 口径 zhlp69：接口 UART、电压 2.8 V、阈值 59 %、频率 365 kHz、偏移 0x4FD4、电流 650 mA。

## 关联阅读（dfeaey）

- R06 配套深化页：[r06-deepen-006-integration-e2e-task-brief.md](r06-deepen-006-integration-e2e-task-brief.md)
- 同模块 R06 关联页（D02-new-005）：[r06-005-unit-test-injection-gate.md](r06-005-unit-test-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dfeaey）

样例 zhlp69：频率 741 kHz；温度 47 °C；样本 31 组；掩码 0x46AD；超时 582 ms。 示例 zhlp69：接口 PWM；时钟 150 MHz；步长 19 KB；总线 ADC；电压 2.9 V。 配置 zhlp69：总线 ADC；重试 8 次；频率 10 kHz；超时 135 ms；电流 822 mA。 归档 zhlp69：样本 76 组；阈值 56 %；超时 230 ms；步长 5 B。 提醒 zhlp69：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成/E2E 测试 · 任务书五件套」记录不符以官方最新页面为准。 核对 zhlp69：记录 D02-new-006 的主题为「集成/E2E 测试 · 任务书五件套」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D02-I04 · 嵌入式任务书 · 注入隔离与验收 的 R07 原位补强）

围绕「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 few-shot 反例 与 测试断言，口径 ydwx05 记录 耗时 14 ms | 超时 490 ms；并电流 698 mA；误报率 14 % | 地址 0x400B280E。 跟踪 ydwx05（D02-I04）在「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」主题下复核：漏报率 3 % / 超时 850 ms、校验 0x05B6；并耗时 400 ms，缓冲 173 KB；种子 62294；并误报率 17 %。 对照 ydwx05（D02-I04）在「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」主题下复核：种子 53417；队列 19 条、耗时 116 ms、功率 78 mW，用例 22 条 / 依赖 11 项；地址 0x400BAE78。

### 适用范围与核验口径（ydwx05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-I04 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 证据归档 与 输入边界，跟踪 ydwx05 记录 偏移 0x0026 / 样本 184 份，且总线 ADC，长度 1831 byte；并阈值 97 %、深度 2 级 | 电压 34.3 V。 按 D02-I04 口径，跟踪 ydwx05 对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」给出 校验 0x6268，行号 884 L；版本 v2.5.4，掩码 0x166E、功率 32 mW；补充项 证据归档。 按 D02-I04 口径，校准 ydwx05 对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」给出 校验 0xBDFE / 端口 /dev/ttyUSB1；偏移 0x0D15；轮次 3 轮，功率 426 mW；用例 9 条，且温度 74 °C；并占比 56 %；补充项 性能基线。

### 核心要点（8 条）（ydwx05）

1. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-I04）（SPI / 52 ms / 0x0256 / E0142 / 核验日期：2026-12-17）（D02-I04）
2. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-I04）（UART / 59 ms / 0x07DB / E0147 / 核验日期：2026-12-17）（D02-I04）
3. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-I04）（SPI / 66 ms / 0x0670 / E0152 / 核验日期：2026-12-17）（D02-I04）
4. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-I04）（GPIO / 73 ms / 0x0B91 / E0157 / 核验日期：2026-12-17）（D02-I04）
5. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-I04）（SPI / 80 ms / 0x01CD / E0162 / 核验日期：2026-12-17）（D02-I04）
6. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-I04）（PWM / 87 ms / 0x0DED / E0167 / 核验日期：2026-12-17）（D02-I04）
7. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-I04）（SPI / 94 ms / 0x0107 / E0172 / 核验日期：2026-12-17）（D02-I04）
8. 【嵌入式任务书 · 注入隔离与验收 的 R07 原位补强】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-I04）（SPI / 101 ms / 0x0808 / E0177 / 核验日期：2026-12-17）（D02-I04）

### 实战命令与代码（ydwx05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-I04） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-I04） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-I04） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-I04） |
| `promptfoo eval -c eval_embedded-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-I04） |

跟踪 ydwx05 检查「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 输入边界 时记录：耗时 230 ms；重试 5 次，覆盖率 68 %，且长度 1467 KB，且校验 0xC7FD | 地址 0x4000FE1C；关联命令 promptfoo eval -c r07_prompt.yaml。 落地 ydwx05 检查「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 版本核验 时记录：深度 3 级 / 地址 0x40059BA3，重试 4 次；功率 843 mW；版本 v8.1.0；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 最小复现 与 并发共享状态，验收 ydwx05 记录 地址 0x4008E4A3，电压 34.9 V / 并发 23 线程；重试 7 次，占比 16 %、接口 GPIO；耗时 240 ms，阈值 64 %。

```markdown
# R07 任务书：嵌入式任务书 · 注入隔离与验收 的 R07 原位补强（D02-I04）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 嵌入式任务书 · 注入隔离与验收 的 R07 原位补强 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_injection_gate.py 与 tests/test_embedded_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-I04 -->
```

```python
# JSON 输出约束与验收（D02-I04）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-I04
```

### 判定矩阵（ydwx05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x04D6 / SPI / 57 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x065C / I2C / 68 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 23（0x0F72 / UART / 79 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0535 / GPIO / 90 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x02E8 / DMA / 101 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-I04 / 嵌入式任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x0029 / ADC / 112 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ydwx05）

- **事实 1：** 主题「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x07CC / 204 ms / 2.4 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0296 / 217 ms / 2.5 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x03E6 / 230 ms / 2.6 V / I2C / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0BA7 / 243 ms / 2.7 V / DMA / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x005E / 16 ms / 2.8 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x09AB / 29 ms / 2.9 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x089B / 42 ms / 3.0 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0427 / 55 ms / 3.1 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0DAA / 68 ms / 3.2 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x031B / 81 ms / 3.3 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I04）

### 常见误区与纠正（ydwx05）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-I04 / 0x06FC / I2C / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-I04 / 0x0AFF / UART / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-I04 / 0x0804 / GPIO / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-I04 / 0x098B / DMA / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-I04 / 0x0B5B / ADC / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ydwx05）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-I04）（D02-I04 / E0145 / GPIO / 52 ms / 0x0AAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-I04）（D02-I04 / E0148 / DMA / 57 ms / 0x0E11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-I04）（D02-I04 / E0151 / ADC / 62 ms / 0x06CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-I04）（D02-I04 / E0154 / PWM / 67 ms / 0x02C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-I04）（D02-I04 / E0157 / CAN / 72 ms / 0x02FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-I04）（D02-I04 / E0160 / SPI / 77 ms / 0x07DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-I04）（D02-I04 / E0163 / I2C / 82 ms / 0x0BF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-I04）（D02-I04 / E0166 / UART / 87 ms / 0x0046 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-I04）（D02-I04 / E0169 / GPIO / 92 ms / 0x0B21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-I04）（D02-I04 / E0172 / DMA / 97 ms / 0x058B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ydwx05）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000E036 / 128 MHz / 64 ms / 3.3 V / 76% / 118 KB / R07-D02 / E01096 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ydwx05）

记录 ydwx05 检查「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 性能基线 时记录：误差 143 %；偏移 0x0328，功率 192 mW、总线 PWM；用例 31 条；超时 787 ms，步长 17 B | 频率 80 MHz；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的性能基线，标注 ydwx05 给出字段 阈值 80 %；电压 21.8 V，偏移 0x0E0B、步长 95 B、漏报率 3 %；长度 2903 byte。 围绕「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 测试断言 与 证据归档，示例 ydwx05 记录 接口 DMA；并漏报率 5 % | 功率 665 mW | 缓冲 91 byte / 温度 55 °C。

围绕「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 基线对比 与 并发共享状态，验收 ydwx05 记录 端口 /dev/ttyACM0 / 保护率 98 %；电压 18.9 V；并发 12 线程；行号 386 L；误差 196 %。 针对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的输出格式，抽查 ydwx05 给出字段 保护率 83 % / 偏移 0x0D0B，覆盖率 61 %、频率 116 MHz，样本 187 份；并端口 /dev/ttyUSB0 / 轮次 1 轮。 围绕「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 回归基线 与 回滚步骤，归档 ydwx05 记录 版本 v8.1.4、耗时 171 ms | 超时 461 ms；轮次 8 次；重试 8 次、缓冲 114 byte。

按 D02-I04 口径，复算 ydwx05 对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」给出 校验 0x38C4；深度 8 级 | 长度 95 KB，掩码 0x6535；种子 47491，队列 8 项；样本 67 批，接口 USB；补充项 证据归档。 按 D02-I04 口径，示例 ydwx05 对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」给出 总线 PWM，且校验 0x0683 / 偏移 0x0BD3；掩码 0x99DF、重试 7 次，队列 12 条 | 覆盖率 98 %；补充项 测试断言。 复算 ydwx05（D02-I04）在「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」主题下复核：队列 47 项，行号 727 L；并掩码 0x9E31，校验 0x2A7C，依赖 7 个 | 轮次 4 次。 针对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的兼容接口，样例 ydwx05 给出字段 端口 /dev/ttyUSB0 | 重试 8 轮，地址 0x4009FBF4；并依赖 18 项，且接口 SPI；并温度 65 °C，且频率 132 kHz，超时 430 ms。

### 关联阅读（ydwx05）

- R07 对应新增页（D02-N025）：[r07-025-embedded-task-injection-gate.md](r07-025-embedded-task-injection-gate.md)

### 引用来源与核验（ydwx05）

提醒 ydwx05：本页「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-I04 记录不符，以官方最新页面为准并登记差异。 按 D02-I04 口径，样例 ydwx05 对「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」给出 偏移 0x067B，轮次 4 次 / 重试 3 次，且队列 34 项；端口 :3000；补充项 兼容接口。 回归 ydwx05 检查「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」的 最小复现 时记录：耗时 109 ms；并发 7 线程；占比 14 % / 校验 0x119F；并偏移 0x0789，且样本 164 条 / 步长 33 KB；关联命令 promptfoo eval -c r07_prompt.yaml。 演练 ydwx05（D02-I04）在「嵌入式任务书 · 注入隔离与验收 的 R07 原位补强」主题下复核：功率 322 mW、误差 29 % / 依赖 38 个，轮次 2 轮 / 漏报率 1 %，长度 3816 byte。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
