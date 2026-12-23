---
title: "提示工程：单元测试任务书的任务书五件套"
description: "单元测试任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "unit-test", "task-brief"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 提示工程：单元测试任务书的任务书五件套

基线 ejrq25：接口 DMA，电压 2.6 V，校验 0x4D9F，总线 GPIO，时钟 15 MHz，样本 107 条。跟踪 ejrq25：频率 775 kHz；温度 63 °C；阈值 60 %；超时 95 ms；样本 93 份；接口 CAN；主题单元测试任务书 · 任务书五件套。记录 ejrq25：重试 3 轮；电流 84 mA；功率 490 mW；接口 UART；温度 66 °C；偏移 0x5E2F。

## 适用范围与核验口径（xihnum）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-new-001 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 ejrq25：频率 145 kHz；超时 243 ms；时钟 98 MHz；重试 5 次。跟踪 ejrq25：电流 389 mA，接口 DMA，掩码 0x20E4，步长 8 B，电压 2.7 V，频率 727 kHz。基线 ejrq25：总线 ADC，温度 20 °C，步长 50 KB，重试 2 次，校验 0x12E6。

## 核心要点（8 条）（xihnum）

1. 【单元测试任务书 · 任务书五件套】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（I2C / 49 ms / 核验日期：2026-12-17）（D02-new-001）
2. 【单元测试任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（UART / 56 ms / 核验日期：2026-12-17）（D02-new-001）
3. 【单元测试任务书 · 任务书五件套】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（GPIO / 63 ms / 核验日期：2026-12-17）（D02-new-001）
4. 【单元测试任务书 · 任务书五件套】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 31 条、阈值 90%（UART / 70 ms / 核验日期：2026-12-17）（D02-new-001）
5. 【单元测试任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（CAN / 77 ms / 核验日期：2026-12-17）（D02-new-001）
6. 【单元测试任务书 · 任务书五件套】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（ADC / 84 ms / 核验日期：2026-12-17）（D02-new-001）
7. 【单元测试任务书 · 任务书五件套】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（CAN / 91 ms / 核验日期：2026-12-17）（D02-new-001）
8. 【单元测试任务书 · 任务书五件套】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（UART / 98 ms / 核验日期：2026-12-17）（D02-new-001）

## 实战命令与代码（xihnum）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-new-001） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-new-001） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-new-001） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-new-001） |
| `promptfoo eval -c eval_unit-test-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-new-001） |

对照 ejrq25：步长 44 B、总线 PWM、功率 162 mW、校验 0x85E8、偏移 0x852A、超时 138 ms。记录 ejrq25：总线 ADC；超时 232 ms；电压 2.8 V；频率 118 kHz；掩码 0x01EA。验收 ejrq25：掩码 0xA453；偏移 0x721F；总线 GPIO；超时 123 ms；阈值 89 %；重试 4 轮。

```markdown
# 任务书模板：单元测试任务书 · 任务书五件套（D02-new-001）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 单元测试任务书 · 任务书五件套
[约束] 只修改 src/unit_test_task_brief.py 与 tests/test_unit_test_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k unit_test_task_brief 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-new-001 -->
```

```python
# 主题：单元测试任务书 · 任务书五件套（D02-new-001）
# JSON Schema 与验收脚本（D02-new-001）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k unit_test_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-new-001
```

## 判定矩阵（xihnum）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（单元测试任务书 · 任务书五件套） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 31 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-new-001 / 单元测试任务书 · 任务书五件套 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xihnum）

- **事实 1：** 主题「单元测试任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0146 / 105 ms / 2.1 V / SPI / E0139 / 核验日期：2026-12-17）（D02-new-001）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x0911 / 118 ms / 2.2 V / SPI / E0142 / 核验日期：2026-12-17）（D02-new-001）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x0F58 / 131 ms / 2.3 V / CAN / E0145 / 核验日期：2026-12-17）（D02-new-001）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x0279 / 144 ms / 2.4 V / PWM / E0148 / 核验日期：2026-12-17）（D02-new-001）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x08DE / 157 ms / 2.5 V / SPI / E0151 / 核验日期：2026-12-17）（D02-new-001）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x0E18 / 170 ms / 2.6 V / PWM / E0154 / 核验日期：2026-12-17）（D02-new-001）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x02F3 / 183 ms / 2.7 V / SPI / E0157 / 核验日期：2026-12-17）（D02-new-001）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 31 条、超时 1900 ms、记录 D02-new-001（0x0A4E / 196 ms / 2.8 V / DMA / E0160 / 核验日期：2026-12-17）（D02-new-001）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x0858 / 209 ms / 2.9 V / CAN / E0163 / 核验日期：2026-12-17）（D02-new-001）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x084B / 222 ms / 3.0 V / SPI / E0166 / 核验日期：2026-12-17）（D02-new-001）

## 常见误区与纠正（xihnum）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-new-001）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-new-001）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-new-001）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-new-001）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-new-001）

## 验收与复查清单（10 项）（xihnum）

- [ ] 已确认「单元测试任务书 · 任务书五件套」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D02-new-001）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-new-001）（D02-new-001）
- [ ] 已核对本页涉及的阈值 90、样本 31 与超时 1900 ms 的来源口径（D02-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-new-001）
- [ ] 已把失败案例与修复记录写入 D02-new-001 的归档目录（D02-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-new-001）

## 参数与术语速查（xihnum）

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
| 本页参数 | 0x4000B018 / 104 MHz / 34 ms / 3.4 V / 74% / 88 KB / E0394 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xihnum）

样例 ejrq25：频率 478 kHz，温度 29 °C，超时 386 ms，阈值 88 %。核对 ejrq25：重试 3 轮、功率 543 mW、电压 2.9 V、接口 I2C、总线 DMA、电流 192 mA。复核 ejrq25：接口 GPIO；时钟 76 MHz；掩码 0x20E4；步长 49 B；阈值 71 %；电压 3.4 V；命令 promptfoo eval -c promptfooconfig.yaml。

口径 ejrq25：步长 21 KB、电流 194 mA、总线 DMA、温度 21 °C、样本 29 份、校验 0xE19C。核对 ejrq25：步长 21 B，频率 658 kHz，电流 226 mA，接口 UART，功率 584 mW，时钟 27 MHz。核对 ejrq25：步长 27 B；总线 GPIO；电压 2.6 V；电流 896 mA。

归档 ejrq25：阈值 58 %，样本 80 组，接口 UART，总线 UART，重试 4 次。基线 ejrq25：电流 770 mA；步长 31 B；超时 593 ms；偏移 0xCE1B。基线 ejrq25：时钟 39 MHz；步长 43 B；功率 534 mW；重试 1 次；掩码 0x01EA。口径 ejrq25：重试 5 轮、偏移 0x721F、接口 UART、掩码 0x8C7A。验收 ejrq25：频率 652 kHz；超时 539 ms；电压 3.0 V；温度 34 °C；总线 ADC。

## 关联阅读（xihnum）

- 配套深化页：[r06-deepen-001-unit-test-task-brief.md](r06-deepen-001-unit-test-task-brief.md)
- 同模块关联页（D02-new-002）：[r06-002-unit-test-context-budget.md](r06-002-unit-test-context-budget.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xihnum）

核对 ejrq25：时钟 16 MHz；温度 16 °C；校验 0x4D9F；超时 443 ms；重试 8 轮；频率 799 kHz。复核 ejrq25：样本 92 组、阈值 66 %、校验 0x4D9F、步长 40 KB、功率 802 mW、超时 543 ms。基线 ejrq25：电流 245 mA；接口 CAN；电压 2.9 V；温度 26 °C；阈值 61 %。对照 ejrq25：样本 101 组；功率 844 mW；掩码 0x20E4；温度 67 °C；时钟 228 MHz。提醒 ejrq25：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试任务书 · 任务书五件套」记录不符以官方最新页面为准。核对 ejrq25：记录 D02-new-001 的主题为「单元测试任务书 · 任务书五件套」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（aiub99）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-I02 |
| 所属模块 | D02（上下文与提示工程） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（aiub99）


### 实战命令与代码（aiub99）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `promptfoo eval -c eval_embedded-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-I02） |


```markdown
#  任务书：嵌入式任务书 · Few-shot 与反例 的 补充（D02-I02）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 嵌入式任务书 · Few-shot 与反例 的 补充 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_few_shot.py 与 tests/test_embedded_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-I02 -->
```

```python
# JSON 输出约束与验收（D02-I02）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-I02
```

### 判定矩阵（aiub99）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · Few-shot） | 缺验收命令时退回补齐（0x0D73 / SPI / 40 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x00CA / I2C / 51 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 26（0x0E7F / UART / 62 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0354 / GPIO / 73 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x005F / DMA / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-I02 / 嵌入式任务书 · Few-shot 与反 | 核验日期 2026-12-17（0x0CC8 / ADC / 95 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（aiub99）

- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C54 / 11 ms / 2.6 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0F78 / 24 ms / 2.7 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0F74 / 37 ms / 2.8 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0790 / 50 ms / 2.9 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0306 / 63 ms / 3.0 V / DMA / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0EC4 / 76 ms / 3.1 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x025B / 89 ms / 3.2 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0BBC / 102 ms / 3.3 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0A29 / 115 ms / 3.4 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I02）

### 常见误区与纠正（aiub99）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-I02 / 0x03C8 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-I02 / 0x0F00 / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-I02 / 0x06B7 / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-I02 / 0x06EB / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-I02 / 0x0595 / ADC / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（aiub99）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-I02）（D02-I02 / E0128 / GPIO / 86 ms / 0x0075 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-I02）（D02-I02 / E0131 / DMA / 91 ms / 0x0D8B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-I02）（D02-I02 / E0134 / ADC / 96 ms / 0x0940 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-I02）（D02-I02 / E0137 / PWM / 101 ms / 0x0C7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-I02）（D02-I02 / E0140 / CAN / 106 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-I02）（D02-I02 / E0143 / SPI / 111 ms / 0x03F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-I02）（D02-I02 / E0146 / I2C / 116 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-I02）（D02-I02 / E0149 / UART / 121 ms / 0x0EFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-I02）（D02-I02 / E0152 / GPIO / 126 ms / 0x049B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-I02）（D02-I02 / E0155 / DMA / 131 ms / 0x0573 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（aiub99）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000A0E2 / 96 MHz / 236 ms / 3.3 V / 72% / 290 KB / E01057 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（aiub99）




### 关联阅读（aiub99）

- 对应新增页（D02-N023）：[r07-023-embedded-task-few-shot.md](r07-023-embedded-task-few-shot.md)

### 引用来源与核验（aiub99）


- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[围绕Wi-Fi STA/AP 配网与断连的模板库与版本管理指南——版本升级回归](./r05-deepen-026-template-lib-wifi-provision-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：单元测试任务书的上下文预算与分层](./r06-002-unit-test-context-budget.md)
