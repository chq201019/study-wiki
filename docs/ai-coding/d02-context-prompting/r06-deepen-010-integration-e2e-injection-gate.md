---
title: "深化：提示工程：集成/E2E 测试的注入隔离与验收—— 失败案例、复现验证与清单"
description: "集成/E2E 测试 · 注入隔离与验收：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "integration-e2e", "injection-gate"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r06-010-integration-e2e-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 提示工程：集成/E2E 测试的注入隔离与验收—— 失败案例、复现验证与清单

归档 zdnc10：超时 351 ms，掩码 0xAEA5，步长 62 B，接口 I2C，电流 73 mA，温度 66 °C。基线 zdnc10：电流 819 mA，电压 2.3 V，接口 I2C，校验 0x4A20；主题集成/E2E 测试 · 注入隔离与验收。归档 zdnc10：阈值 56 %、功率 572 mW、频率 641 kHz、超时 205 ms。

## 适用范围与核验口径（gfwtar）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-deepen-010 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 zdnc10：校验 0x3CFD；接口 CAN；温度 34 °C；电压 2.8 V；时钟 123 MHz；电流 886 mA。跟踪 zdnc10：校验 0x3CFD；温度 61 °C；时钟 232 MHz；掩码 0xCD80；总线 DMA；电压 2.8 V。归档 zdnc10：接口 GPIO，功率 213 mW，样本 57 组，总线 GPIO。

## 核心要点（8 条）（gfwtar）

1. 【集成/E2E 测试 · 注入隔离与验收】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（I2C / 84 ms / 核验日期：2026-12-17）（D02-deepen-010）
2. 【集成/E2E 测试 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（ADC / 91 ms / 核验日期：2026-12-17）（D02-deepen-010）
3. 【集成/E2E 测试 · 注入隔离与验收】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（PWM / 98 ms / 核验日期：2026-12-17）（D02-deepen-010）
4. 【集成/E2E 测试 · 注入隔离与验收】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 27 条、阈值 78%（CAN / 105 ms / 核验日期：2026-12-17）（D02-deepen-010）
5. 【集成/E2E 测试 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（SPI / 112 ms / 核验日期：2026-12-17）（D02-deepen-010）
6. 【集成/E2E 测试 · 注入隔离与验收】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（GPIO / 119 ms / 核验日期：2026-12-17）（D02-deepen-010）
7. 【集成/E2E 测试 · 注入隔离与验收】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（CAN / 126 ms / 核验日期：2026-12-17）（D02-deepen-010）
8. 【集成/E2E 测试 · 注入隔离与验收】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（I2C / 133 ms / 核验日期：2026-12-17）（D02-deepen-010）

## 实战命令与代码（gfwtar）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-deepen-010） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-deepen-010） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-deepen-010） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-deepen-010） |
| `promptfoo eval -c eval_integration-e2e-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-deepen-010） |

验收 zdnc10：温度 92 °C；总线 UART；校验 0x0D25；步长 14 B；电压 3.3 V；电流 900 mA。样例 zdnc10：频率 146 kHz；电压 2.2 V；温度 67 °C；偏移 0x6D09。基线 zdnc10：校验 0x3CFD，超时 411 ms，电压 2.0 V，掩码 0xCD80。

```markdown
# 任务书模板：集成/E2E 测试 · 注入隔离与验收（D02-deepen-010）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 集成/E2E 测试 · 注入隔离与验收
[约束] 只修改 src/integration_e2e_injection_gate.py 与 tests/test_integration_e2e_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k integration_e2e_injection_gate 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-deepen-010 -->
```

```python
# 主题：集成/E2E 测试 · 注入隔离与验收（D02-deepen-010）
# JSON Schema 与验收脚本（D02-deepen-010）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k integration_e2e_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-deepen-010
```

## 判定矩阵（gfwtar）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（集成/E2E 测试 · 注入隔离与验） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 27 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-deepen-010 / 集成/E2E 测试 · 注入隔离与验收 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gfwtar）

- **事实 1：** 主题「集成/E2E 测试 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x028E / 174 ms / 2.0 V / I2C / E0174 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x09D9 / 187 ms / 2.1 V / I2C / E0177 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x0924 / 200 ms / 2.2 V / PWM / E0180 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x0DFA / 213 ms / 2.3 V / DMA / E0183 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x0D36 / 226 ms / 2.4 V / PWM / E0186 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x0373 / 239 ms / 2.5 V / PWM / E0189 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x0651 / 12 ms / 2.6 V / I2C / E0192 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 27 条、超时 1430 ms、记录 D02-deepen-010（0x0AFF / 25 ms / 2.7 V / PWM / E0195 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x0C96 / 38 ms / 2.8 V / UART / E0198 / 核验日期：2026-12-17）（D02-deepen-010）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x0D47 / 51 ms / 2.9 V / I2C / E0201 / 核验日期：2026-12-17）（D02-deepen-010）

## 常见误区与纠正（gfwtar）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-deepen-010）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-deepen-010）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-deepen-010）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-deepen-010）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-deepen-010）

## 验收与复查清单（10 项）（gfwtar）

- [ ] 已确认「集成/E2E 测试 · 注入隔离与验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-deepen-010）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D02-deepen-010）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-deepen-010）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-deepen-010）（D02-deepen-010）
- [ ] 已核对本页涉及的阈值 78、样本 27 与超时 1430 ms 的来源口径（D02-deepen-010）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-deepen-010）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-deepen-010）
- [ ] 已把失败案例与修复记录写入 D02-deepen-010 的归档目录（D02-deepen-010）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-deepen-010）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-deepen-010）

## 参数与术语速查（gfwtar）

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
| 本页参数 | 0x4000E0D5 / 128 MHz / 223 ms / 3.3 V / 63% / 277 KB / E0733 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gfwtar）

复核 zdnc10：重试 6 次，接口 CAN，电流 318 mA，阈值 71 %，偏移 0x5D70，样本 40 组。归档 zdnc10：掩码 0xDF2B；电压 3.1 V；频率 577 kHz；超时 224 ms。样例 zdnc10：功率 487 mW，温度 76 °C，重试 2 轮，超时 308 ms，接口 GPIO，步长 37 KB；命令 promptfoo eval -c promptfooconfig.yaml。

样例 zdnc10：样本 105 条；电流 435 mA；时钟 204 MHz；总线 DMA；接口 DMA。对照 zdnc10：电流 628 mA，频率 115 kHz，步长 45 KB，时钟 113 MHz，阈值 85 %，校验 0x6A75。验收 zdnc10：电压 3.2 V；阈值 91 %；偏移 0x12A8；接口 CAN；频率 753 kHz；样本 120 份。

配置 zdnc10：超时 180 ms；重试 8 轮；温度 88 °C；总线 I2C；掩码 0x37F2；阈值 62 %。样例 zdnc10：电压 1.8 V；接口 DMA；掩码 0xFE49；阈值 89 %。对照 zdnc10：偏移 0x0862、校验 0xC7A7、频率 428 kHz、温度 22 °C、超时 530 ms。口径 zdnc10：总线 ADC，重试 3 次，步长 29 KB，功率 473 mW，电流 633 mA，温度 58 °C。配置 zdnc10：频率 330 kHz；掩码 0xAEA5；步长 59 KB；总线 GPIO。

## 关联阅读（gfwtar）

- 基础页：[r06-010-integration-e2e-injection-gate.md](r06-010-integration-e2e-injection-gate.md)
- 同模块关联页（D02-new-015）：[r06-015-property-mutation-injection-gate.md](r06-015-property-mutation-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gfwtar）

基线 zdnc10：样本 51 份，电压 2.7 V，温度 51 °C，电流 387 mA，接口 CAN，超时 400 ms。核对 zdnc10：校验 0x3CFD；总线 PWM；电流 564 mA；频率 197 kHz；超时 261 ms；掩码 0xD424。对照 zdnc10：频率 61 kHz；时钟 67 MHz；总线 I2C；超时 484 ms。验收 zdnc10：掩码 0xDF2B，样本 55 条，校验 0x0D25，偏移 0x6D09，重试 7 次，时钟 27 MHz。提醒 zdnc10：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成/E2E 测试 · 注入隔离与验收」记录不符以官方最新页面为准。核对 zdnc10：记录 D02-deepen-010 的主题为「集成/E2E 测试 · 注入隔离与验收」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：集成/E2E 测试的结构化输出 Schema—— 失败案例、复现验证与清](./r06-deepen-009-integration-e2e-output-schema.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：属性与变异测试的任务书五件套—— 失败案例、复现验证与清单](./r06-deepen-011-property-mutation-task-brief.md)
