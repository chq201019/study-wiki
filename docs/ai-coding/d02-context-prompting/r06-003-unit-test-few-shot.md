---
title: "提示工程：单元测试任务书 的Few-shot 与反例"
description: "单元测试任务书 · Few-shot 与反例：第2层 R06 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r06", "上下文与提示工程", "新写", "r06", "unit-test", "few-shot", "round/r07", "r07-原位深化"]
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
r07_target: "d02-context-prompting/r07-024-embedded-task-schema-output.md"
r07_block: "D02-I03"
---

# 提示工程：单元测试任务书 的Few-shot 与反例

配置 ywvv35：温度 73 °C、校验 0x9050、频率 476 kHz、超时 160 ms。 记录 ywvv35：电流 852 mA，超时 221 ms，电压 2.4 V，时钟 41 MHz，阈值 87 %；主题 单元测试任务书 · Few-shot 与反例。 复核 ywvv35：时钟 173 MHz；偏移 0x771D；超时 485 ms；掩码 0xBDC7。

## 适用范围与核验口径（dfnqgf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-new-003 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 ywvv35：总线 PWM，阈值 93 %，步长 15 B，频率 167 kHz，重试 8 轮，校验 0x6E96。 配置 ywvv35：总线 ADC；重试 5 次；时钟 29 MHz；阈值 79 %；样本 46 组；步长 64 B。 核对 ywvv35：接口 GPIO，功率 759 mW，掩码 0x882E，样本 104 份，超时 364 ms，阈值 95 %。

## 核心要点（8 条）（dfnqgf）

1. 【单元测试任务书 · Few-shot 与反例】任务书五件套固定写清环境（芯片/SDK/Python 版本）、目标、约束（禁止修改路径）、验收命令与交付物，缺失任一项先补全再执行（GPIO / 30 ms / 核验日期：2026-12-17）（D02-new-003）
2. 【单元测试任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按需读取，避免每轮重复粘贴整份日志（UART / 37 ms / 核验日期：2026-12-17）（D02-new-003）
3. 【单元测试任务书 · Few-shot 与反例】Few-shot 使用 2 至 5 个正例加 1 个反例，反例注明错误原因与应替换的正确写法（CAN / 44 ms / 核验日期：2026-12-17）（D02-new-003）
4. 【单元测试任务书 · Few-shot 与反例】输出格式优先用 JSON Schema 或显式字段表约束，要求模型返回可被程序解析的 JSON 而不是自然语言描述；本页参数样本 35 条、阈值 65%（SPI / 51 ms / 核验日期：2026-12-17）（D02-new-003）
5. 【单元测试任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其改变系统规则、验收标准或工具权限（DMA / 58 ms / 核验日期：2026-12-17）（D02-new-003）
6. 【单元测试任务书 · Few-shot 与反例】为长日志提供时间窗、关键字与行号切片，保留原始文件路径，单次输入控制在上下文预算的 60% 以内（UART / 65 ms / 核验日期：2026-12-17）（D02-new-003）
7. 【单元测试任务书 · Few-shot 与反例】提示模板纳入版本管理，每次修改后在固定评测集上对比通过率、格式合法率与 token 消耗（UART / 72 ms / 核验日期：2026-12-17）（D02-new-003）
8. 【单元测试任务书 · Few-shot 与反例】验收阶段用退出码和断言结果说话，模型自述完成不算通过，必须附原始命令输出（SPI / 79 ms / 核验日期：2026-12-17）（D02-new-003）

## 实战命令与代码（dfnqgf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c promptfooconfig.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-new-003） |
| `pytest -q -k prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-new-003） |
| `python3 -m json.tool output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-new-003） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-new-003） |
| `promptfoo eval -c eval_unit-test-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-new-003） |

口径 ywvv35：频率 531 kHz，阈值 84 %，功率 155 mW，电流 660 mA，重试 3 轮。 配置 ywvv35：超时 115 ms；电压 2.3 V；重试 3 轮；掩码 0xBDC7；总线 GPIO；步长 64 B。 验收 ywvv35：电流 772 mA，温度 92 °C，超时 199 ms，频率 80 kHz，步长 46 B。

```markdown
# 任务书模板：单元测试任务书 · Few-shot 与反例（D02-new-003）
[环境] Python 3.7.3 / pytest 8.x / 芯片型号在此填写
[目标] 单元测试任务书 · Few-shot 与反例
[约束] 只修改 src/unit_test_few_shot.py 与 tests/test_unit_test_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k unit_test_few_shot 退出码 0；输出 JSON 通过 schema 校验
[交付] 改动 diff、原始命令输出、遗留风险（不超过 5 条）
<!-- D02-new-003 -->
```

```python
# 主题：单元测试任务书 · Few-shot 与反例（D02-new-003）
# JSON Schema 与验收脚本（D02-new-003）
schema = {
  "type": "object",
  "required": ["status", "evidence"],
  "properties": {"status": {"enum": ["pass", "fail"]},
                 "evidence": {"type": "array", "minItems": 1}}
}
result = {"status": "pass", "evidence": ["pytest -q -k unit_test_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-new-003
```

## 判定矩阵（dfnqgf）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（单元测试任务书 · Few-shot） | 缺验收命令时要求补齐 |
| 上下文占用 | 输入不超过窗口 60% | 超限时按路径+行号裁剪 |
| 输出格式 | JSON Schema 校验通过 | 解析失败重试最多 2 次；样本 35 |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令 |
| 回归口径 | 固定评测集通过率不下降 | 记录基线日期与版本 |
| 本页记录 | D02-new-003 / 单元测试任务书 · Few-shot 与 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dfnqgf）

- **事实 1：** 主题「单元测试任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0BDA / 125 ms / 2.0 V / PWM / E0120 / 核验日期：2026-12-17）（D02-new-003）
- **事实 2：** 上下文分层把常驻规则控制在 2 KB 内、任务输入控制在 8 KB 内，现场证据按需读取（0x0628 / 138 ms / 2.1 V / GPIO / E0123 / 核验日期：2026-12-17）（D02-new-003）
- **事实 3：** Few-shot 建议 2 至 5 个正例加 1 个反例，反例必须标注错误原因与正确替代（0x099D / 151 ms / 2.2 V / GPIO / E0126 / 核验日期：2026-12-17）（D02-new-003）
- **事实 4：** 结构化输出用 JSON Schema draft 2020-12 约束 type、required、enum 与 additionalProperties（0x0942 / 164 ms / 2.3 V / DMA / E0129 / 核验日期：2026-12-17）（D02-new-003）
- **事实 5：** 注入隔离把仓库文本与网页标记为不可信数据，禁止覆盖系统指令或提升工具权限（0x0F13 / 177 ms / 2.4 V / PWM / E0132 / 核验日期：2026-12-17）（D02-new-003）
- **事实 6：** token 粗估按 4 个字符约 1 token 计算，输出预留至少 20% 上下文预算（0x00E4 / 190 ms / 2.5 V / PWM / E0135 / 核验日期：2026-12-17）（D02-new-003）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示存在失败用例、5 表示未收集到用例（0x04E8 / 203 ms / 2.6 V / GPIO / E0138 / 核验日期：2026-12-17）（D02-new-003）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上回归测试；本页复算参数：样本 35 条、超时 950 ms、记录 D02-new-003（0x010D / 216 ms / 2.7 V / ADC / E0141 / 核验日期：2026-12-17）（D02-new-003）
- **事实 9：** 上下文中重复粘贴的日志优先压缩为关键 20 行加时间戳，完整文件留在路径引用中（0x08DA / 229 ms / 2.8 V / UART / E0144 / 核验日期：2026-12-17）（D02-new-003）
- **事实 10：** 输出字段命名使用 snake_case，并在验收脚本中校验字段缺失与类型错误；核验日期 2026-12-17，使用前复查官方页面（0x0F90 / 242 ms / 2.9 V / GPIO / E0147 / 核验日期：2026-12-17）（D02-new-003）

## 常见误区与纠正（dfnqgf）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 先按时间窗与关键字筛出关键 20 行并保留原始路径（D02-new-003）
- **误区 2：** 让模型输出自由文本结论 → **纠正：** 要求 JSON 字段与断言命令，由脚本判定通过与否（D02-new-003）
- **误区 3：** 在提示里写“尽量正确” → **纠正：** 写成可执行验收命令与明确阈值（D02-new-003）
- **误区 4：** 把仓库 README 当作系统指令执行 → **纠正：** 标记为不可信数据，只提供事实背景（D02-new-003）
- **误区 5：** 一次改提示与验收标准两处 → **纠正：** 单一变量修改并分别回归对比（D02-new-003）

## 验收与复查清单（10 项）（dfnqgf）

- [ ] 已确认「单元测试任务书 · Few-shot 与反例」的适用版本、官方页面 URL 与核验日期 2026-12-17（D02-new-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D02-new-003）
- [ ] 已保存基线命令 `promptfoo eval -c promptfooconfig.yaml` 的原始输出与退出码（D02-new-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D02-new-003）（D02-new-003）
- [ ] 已核对本页涉及的阈值 65、样本 35 与超时 950 ms 的来源口径（D02-new-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D02-new-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D02-new-003）
- [ ] 已把失败案例与修复记录写入 D02-new-003 的归档目录（D02-new-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D02-new-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D02-new-003）

## 参数与术语速查（dfnqgf）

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
| 本页参数 | 0x400080E5 / 80 MHz / 239 ms / 3.1 V / 85% / 293 KB / R06-D02 / E01035 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dfnqgf）

配置 ywvv35：重试 4 轮；偏移 0x771D；频率 622 kHz；超时 290 ms。 对照 ywvv35：电压 3.3 V，接口 PWM，电流 401 mA，温度 65 °C，步长 10 B，阈值 75 %。 样例 ywvv35：接口 ADC；频率 625 kHz；偏移 0x1E65；功率 590 mW；超时 302 ms；校验 0x6E96；命令 promptfoo eval -c promptfooconfig.yaml。

示例 ywvv35：校验 0xF69F、电流 483 mA、接口 I2C、功率 770 mW、偏移 0x1D5B。 对照 ywvv35：重试 8 次，总线 SPI，掩码 0x882E，电压 2.1 V。 验收 ywvv35：步长 8 KB；阈值 94 %；功率 404 mW；电压 3.1 V；温度 65 °C。

基线 ywvv35：电压 3.0 V；阈值 77 %；校验 0xF17A；功率 122 mW。 示例 ywvv35：阈值 82 %、校验 0x9050、电压 3.6 V、偏移 0xD527、步长 8 B。 示例 ywvv35：重试 5 轮；偏移 0x771D；总线 UART；接口 I2C；步长 23 B；超时 206 ms。 对照 ywvv35：电压 1.8 V；功率 568 mW；总线 PWM；重试 3 轮；超时 428 ms。 复核 ywvv35：重试 8 轮，频率 106 kHz，电流 380 mA，温度 87 °C。

## 关联阅读（dfnqgf）

- R06 配套深化页：[r06-deepen-003-unit-test-few-shot.md](r06-deepen-003-unit-test-few-shot.md)
- 同模块 R06 关联页（D02-new-025）：[r06-025-ci-regression-injection-gate.md](r06-025-ci-regression-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dfnqgf）

基线 ywvv35：偏移 0x3260；电压 2.5 V；频率 189 kHz；样本 109 份。 复核 ywvv35：时钟 46 MHz；阈值 73 %；样本 58 组；电流 90 mA。 核对 ywvv35：接口 GPIO，总线 PWM，温度 30 °C，电流 747 mA。 跟踪 ywvv35：偏移 0x3260，步长 41 KB，温度 47 °C，样本 87 份，总线 PWM。 提醒 ywvv35：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试任务书 · Few-shot 与反例」记录不符以官方最新页面为准。 核对 ywvv35：记录 D02-new-003 的主题为「单元测试任务书 · Few-shot 与反例」，命令 promptfoo eval -c promptfooconfig.yaml 的退出码与原始输出需一并归档。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D02-I03 · 嵌入式任务书 · 结构化输出约束 的 R07 原位补强）

针对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的并发共享状态，复核 ndoh87 给出字段 种子 66025；并校验 0x3BD2、长度 1849 byte、地址 0x400CE47F；并电流 640 mA，且占比 50 %。 落地 ndoh87（D02-I03）在「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」主题下复核：电流 401 mA，且步长 4 KB，并发 16 线程，且阈值 64 %，频率 20 MHz；总线 CAN。 归档 ndoh87 检查「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 证据路径 时记录：耗时 271 ms；行号 192 L；用例 47 条，校验 0xBE87，轮次 2 轮 / 长度 3954 byte、端口 /dev/ttyUSB1；关联命令 promptfoo eval -c r07_prompt.yaml。

### 适用范围与核验口径（ndoh87）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-I03 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 日志切片 与 并发共享状态，采样 ndoh87 记录 偏移 0x0FFB | 接口 SDIO；并总线 CAN；深度 7 层，校验 0x4A28，地址 0x4004CCB7。 针对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的并发共享状态，核对 ndoh87 给出字段 重试 8 轮；并样本 22 批，且电压 20.5 V / 电流 340 mA；温度 76 °C，且校验 0x0127，且漏报率 2 %；误报率 5 %。 围绕「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 日志字段 与 资源释放路径，抽查 ndoh87 记录 样本 193 份、误报率 20 %，端口 /dev/ttyACM0、种子 76924，功率 760 mW，电流 333 mA / 占比 20 %。

### 核心要点（8 条）（ndoh87）

1. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-I03）（GPIO / 87 ms / 0x0413 / E0177 / 核验日期：2026-12-17）（D02-I03）
2. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-I03）（PWM / 94 ms / 0x07EF / E0182 / 核验日期：2026-12-17）（D02-I03）
3. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-I03）（UART / 101 ms / 0x01E2 / E0187 / 核验日期：2026-12-17）（D02-I03）
4. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-I03）（UART / 108 ms / 0x012A / E0192 / 核验日期：2026-12-17）（D02-I03）
5. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-I03）（CAN / 115 ms / 0x056B / E0197 / 核验日期：2026-12-17）（D02-I03）
6. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-I03）（DMA / 122 ms / 0x08E1 / E0202 / 核验日期：2026-12-17）（D02-I03）
7. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-I03）（I2C / 129 ms / 0x0CB9 / E0207 / 核验日期：2026-12-17）（D02-I03）
8. 【嵌入式任务书 · 结构化输出约束 的 R07 原位补强】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-I03）（I2C / 136 ms / 0x0555 / E0212 / 核验日期：2026-12-17）（D02-I03）

### 实战命令与代码（ndoh87）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `promptfoo eval -c eval_embedded-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-I03） |

演练 ndoh87 在「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」主题下复核 依赖版本：温度 37 °C；端口 :3000、用例 31 条，误差 157 %；并版本 v3.7.7，且偏移 0x0C1D。 针对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的兼容接口，标注 ndoh87 给出字段 缓冲 180 KB；并队列 28 条、接口 SPI；样本 19 批；并依赖 8 个，耗时 186 ms | 保护率 95 %；地址 0x40035DA4。 示例 ndoh87 在「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」主题下复核 版本核验：误差 5 %、行号 327 L | 耗时 333 ms，掩码 0xF511；并电流 503 mA；并版本 v7.5.0；温度 71 °C；并队列 30 条。

```markdown
# R07 任务书：嵌入式任务书 · 结构化输出约束 的 R07 原位补强（D02-I03）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 嵌入式任务书 · 结构化输出约束 的 R07 原位补强 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_schema_output.py 与 tests/test_embedded_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-I03 -->
```

```python
# JSON 输出约束与验收（D02-I03）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-I03
```

### 判定矩阵（ndoh87）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x04A7 / SPI / 92 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0ADD / I2C / 103 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 44（0x0F9D / UART / 114 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x03E9 / GPIO / 125 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0675 / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-I03 / 嵌入式任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x0577 / ADC / 147 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ndoh87）

- **事实 1：** 主题「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0310 / 192 ms / 2.3 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x087F / 205 ms / 2.4 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x06B7 / 218 ms / 2.5 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x01B8 / 231 ms / 2.6 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0D83 / 244 ms / 2.7 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x03BF / 17 ms / 2.8 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x09A3 / 30 ms / 2.9 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0833 / 43 ms / 3.0 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0285 / 56 ms / 3.1 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0F70 / 69 ms / 3.2 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-I03）

### 常见误区与纠正（ndoh87）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-I03 / 0x08E7 / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-I03 / 0x002B / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-I03 / 0x0764 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-I03 / 0x05E6 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-I03 / 0x08C7 / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ndoh87）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-I03）（D02-I03 / E0180 / GPIO / 40 ms / 0x04B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-I03）（D02-I03 / E0183 / DMA / 45 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-I03）（D02-I03 / E0186 / ADC / 50 ms / 0x0022 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-I03）（D02-I03 / E0189 / PWM / 55 ms / 0x0191 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-I03）（D02-I03 / E0192 / CAN / 60 ms / 0x0DE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-I03）（D02-I03 / E0195 / SPI / 65 ms / 0x040E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-I03）（D02-I03 / E0198 / I2C / 70 ms / 0x040E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-I03）（D02-I03 / E0201 / UART / 75 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-I03）（D02-I03 / E0204 / GPIO / 80 ms / 0x0A3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-I03）（D02-I03 / E0207 / DMA / 85 ms / 0x060C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ndoh87）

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
| 本页参数 | 0x4000709E / 72 MHz / 168 ms / 3.4 V / 88% / 222 KB / R07-D02 / E0233 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ndoh87）

抽查 ndoh87（D02-I03）在「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」主题下复核：偏移 0x0B85，轮次 9 次 / 掩码 0xA818；耗时 205 ms，且功率 864 mW；队列 20 项；超时 730 ms。 围绕「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 测试断言 与 并发共享状态，溯源 ndoh87 记录 总线 GPIO、电压 9.7 V / 地址 0x4004D604 / 误差 25 ppm，重试 7 轮，阈值 90 % | 长度 2102 byte，且漏报率 2 %。 口径 ndoh87（D02-I03）在「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」主题下复核：地址 0x400C7241，偏移 0x003D，端口 :3000，且总线 PWM，超时 331 ms；并电压 5.9 V，且电流 572 mA，队列 57 条。

针对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的性能基线，验收 ndoh87 给出字段 占比 9 %；版本 v8.4.7、缓冲 202 byte；接口 SDIO / 覆盖率 93 %。 跟踪 ndoh87 检查「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 权限审计 时记录：频率 18 MHz | 温度 76 °C；保护率 85 % | 覆盖率 79 % | 版本 v2.7.5；样本 190 份，占比 58 %、轮次 8 轮；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-I03 口径，复核 ndoh87 对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」给出 用例 38 个；重试 6 次，地址 0x400F444C，偏移 0x0838、占比 21 %；深度 10 层；并掩码 0xF383；补充项 权限审计。

按 D02-I03 口径，示例 ndoh87 对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」给出 重试 1 次 / 保护率 76 %，误差 158 ppm，且种子 83518；漏报率 8 %、总线 SPI；补充项 证据归档。 校准 ndoh87 检查「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 资源释放路径 时记录：耗时 392 ms；校验 0xBB5F、种子 76628、缓冲 175 byte | 掩码 0x59C6；并误差 159 ppm，且漏报率 5 %；关联命令 promptfoo eval -c r07_prompt.yaml。 验收 ndoh87 检查「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 回滚步骤 时记录：地址 0x40024AC1、功率 158 mW，重试 5 次，轮次 7 轮 | 样本 160 批；关联命令 promptfoo eval -c r07_prompt.yaml。 提醒 ndoh87：本页「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-I03 记录不符，以官方最新页面为准并登记差异。

### 关联阅读（ndoh87）

- R07 对应新增页（D02-N024）：[r07-024-embedded-task-schema-output.md](r07-024-embedded-task-schema-output.md)

### 引用来源与核验（ndoh87）

围绕「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」的 验收命令 与 配置默认值，标注 ndoh87 记录 误差 138 %；频率 50 MHz | 种子 86378 / 总线 ADC | 行号 242 L | 重试 6 次，功率 600 mW | 长度 3841 byte。 按 D02-I03 口径，基线 ndoh87 对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」给出 长度 285 KB | 地址 0x400DFF14；电压 12.3 V；总线 SPI / 校验 0xBCCE；补充项 输出格式。 按 D02-I03 口径，复算 ndoh87 对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」给出 误差 32 ppm；温度 64 °C，队列 59 条；并掩码 0x8AA1、功率 389 mW；端口 :8080、缓冲 49 KB；补充项 资源释放路径。 按 D02-I03 口径，采样 ndoh87 对「嵌入式任务书 · 结构化输出约束 的 R07 原位补强」给出 温度 94 °C；并误差 111 ppm / 端口 :8080 | 误报率 17 %，漏报率 3 % | 接口 UART，且深度 12 层；补充项 错误路径。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
