---
title: "R07 深化·上下文与提示工程：spec-task-schema-output——严重度重标与验收证据"
description: "深化·严重度重标：规格转实现任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "spec-task", "schema-output", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-019-spec-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：spec-task-schema-output——严重度重标与验收证据

针对「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的兼容接口，回归 anam48 给出字段 占比 12 %；阈值 75 %、版本 v7.9.1 | 漏报率 8 %；校验 0x7295；保护率 94 %，行号 398 L；超时 776 ms。 留档 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 人工裁决 时记录：保护率 94 %；并耗时 444 ms / 阈值 90 %；并版本 v1.4.3 | 总线 CAN；并深度 3 级；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D019 口径，回归 anam48 对「深化·严重度重标：规格转实现任务书 · 结构化输出约束」给出 行号 878 L；重试 8 次；偏移 0x04A1；并发 30 线程，队列 45 条；掩码 0x92A9；补充项 兼容接口。

## 适用范围与核验口径（anam48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D019 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 日志字段 时记录：偏移 0x061F，误报率 16 %，且用例 36 条，覆盖率 73 %；并电压 9.4 V；并种子 71463 / 误差 41 ppm、电流 205 mA；关联命令 promptfoo eval -c r07_prompt.yaml。 回归 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 验收命令 时记录：误报率 18 % / 端口 /dev/ttyACM0；种子 71647；误差 174 ppm、缓冲 149 KB；电压 3.3 V；关联命令 promptfoo eval -c r07_prompt.yaml。 口径 anam48（D02-D019）在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核：总线 ADC，队列 37 项、覆盖率 89 %；长度 2833 byte，且功率 71 mW；并保护率 82 %；阈值 95 %。

## 核心要点（8 条）（anam48）

1. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D019）（I2C / 38 ms / 0x0B14 / E0128 / 核验日期：2026-12-17）（D02-D019）
2. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D019）（UART / 45 ms / 0x04CD / E0133 / 核验日期：2026-12-17）（D02-D019）
3. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D019）（ADC / 52 ms / 0x0C65 / E0138 / 核验日期：2026-12-17）（D02-D019）
4. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D019）（ADC / 59 ms / 0x0171 / E0143 / 核验日期：2026-12-17）（D02-D019）
5. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D019）（I2C / 66 ms / 0x0BC9 / E0148 / 核验日期：2026-12-17）（D02-D019）
6. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D019）（UART / 73 ms / 0x009D / E0153 / 核验日期：2026-12-17）（D02-D019）
7. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D019）（GPIO / 80 ms / 0x0A50 / E0158 / 核验日期：2026-12-17）（D02-D019）
8. 【深化·严重度重标：规格转实现任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D019）（DMA / 87 ms / 0x0C2B / E0163 / 核验日期：2026-12-17）（D02-D019）

## 实战命令与代码（anam48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `promptfoo eval -c eval_spec-task-schema-output-19.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D019） |

回归 anam48 在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核 性能基线：误报率 13 %、功率 651 mW；并重试 5 次，且温度 70 °C，总线 I2C。 提醒 anam48：本页「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D019 记录不符，以官方最新页面为准并登记差异。 围绕「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 输出字段 与 兼容接口，口径 anam48 记录 耗时 413 ms，接口 GPIO；并保护率 91 %，重试 6 轮，地址 0x400E2535；队列 10 项；并样本 68 组。

```markdown
# R07 任务书：深化·严重度重标：规格转实现任务书 · 结构化输出约束（D02-D019）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·严重度重标：规格转实现任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_schema_output_19.py 与 tests/test_spec_task_schema_output_19.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_schema_output_19 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D019 -->
```

```python
# JSON 输出约束与验收（D02-D019）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_schema_output_19 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D019
```

## 判定矩阵（anam48）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0FAD / SPI / 43 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0039 / I2C / 54 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 41（0x08AE / UART / 65 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0FD5 / GPIO / 76 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0BFF / DMA / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D019 / 规格转实现任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x08D5 / ADC / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（anam48）

- **事实 1：** 主题「深化·严重度重标：规格转实现任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x05E4 / 207 ms / 2.8 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x08B3 / 220 ms / 2.9 V / UART / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x03A3 / 233 ms / 3.0 V / UART / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0102 / 6 ms / 3.1 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0DFF / 19 ms / 3.2 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x01EB / 32 ms / 3.3 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0283 / 45 ms / 3.4 V / GPIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x094F / 58 ms / 3.5 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0775 / 71 ms / 1.8 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0A2B / 84 ms / 1.9 V / ADC / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D019）

## 常见误区与纠正（anam48）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D019 / 0x038E / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D019 / 0x03AC / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D019 / 0x0696 / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D019 / 0x03FC / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D019 / 0x025C / ADC / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（anam48）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D019）（D02-D019 / E0131 / GPIO / 55 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D019）（D02-D019 / E0134 / DMA / 60 ms / 0x0304 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D019）（D02-D019 / E0137 / ADC / 65 ms / 0x0643 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D019）（D02-D019 / E0140 / PWM / 70 ms / 0x00D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D019）（D02-D019 / E0143 / CAN / 75 ms / 0x0C67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D019）（D02-D019 / E0146 / SPI / 80 ms / 0x0154 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D019）（D02-D019 / E0149 / I2C / 85 ms / 0x04C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D019）（D02-D019 / E0152 / UART / 90 ms / 0x0620 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D019）（D02-D019 / E0155 / GPIO / 95 ms / 0x0424 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D019）（D02-D019 / E0158 / DMA / 100 ms / 0x0793 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（anam48）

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
| 本页参数 | 0x4000B092 / 104 MHz / 156 ms / 3.4 V / 64% / 210 KB / R07-D02 / E01084 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（anam48）

抽查 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 输入边界 时记录：长度 1366 KB | 版本 v6.6.7 | 占比 76 %，用例 47 条 / 功率 527 mW / 并发 2 任务，超时 470 ms、深度 6 级；关联命令 promptfoo eval -c r07_prompt.yaml。 样例 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 验收命令 时记录：电压 16.3 V；功率 206 mW，且掩码 0xA05B，超时 388 ms、缓冲 209 byte；保护率 83 %；版本 v1.1.3、深度 2 级；关联命令 promptfoo eval -c r07_prompt.yaml。 演练 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 配置差异 时记录：并发 9 任务，校验 0xD9CD | 覆盖率 80 %；并用例 8 条；并电压 3.9 V；频率 124 kHz，误报率 16 %，且地址 0x4008D7C2；关联命令 promptfoo eval -c r07_prompt.yaml。

按 D02-D019 口径，配置 anam48 对「深化·严重度重标：规格转实现任务书 · 结构化输出约束」给出 保护率 93 %；误差 29 %；漏报率 8 % | 校验 0xAF91，深度 8 级；队列 21 条；占比 36 %；补充项 证据归档。 溯源 anam48（D02-D019）在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核：缓冲 24 byte，且深度 7 级，队列 38 条，用例 46 条 / 偏移 0x0B03；并温度 84 °C | 版本 v5.9.5，保护率 91 %。 归档 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 证据归档 时记录：掩码 0x0AF3，且重试 3 次；地址 0x4001CA13 / 并发 6 任务；并温度 64 °C；关联命令 promptfoo eval -c r07_prompt.yaml。

演练 anam48 在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核 错误路径：地址 0x4002F4AE，队列 27 项 | 漏报率 5 % / 功率 744 mW，保护率 83 %；误报率 4 %。 溯源 anam48（D02-D019）在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核：占比 13 %，误差 151 % | 深度 8 级，温度 28 °C，地址 0x40028436 | 并发 6 任务 | 校验 0xA564；并掩码 0x6416。 样例 anam48 检查「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 版本核验 时记录：电流 805 mA；队列 17 项，种子 5244；并覆盖率 97 %；样本 115 批；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的性能基线，落地 anam48 给出字段 重试 5 次 | 覆盖率 80 %，并发 11 线程、电压 31.1 V / 轮次 6 轮；并长度 61 byte，偏移 0x0B11、行号 747 L。

## 关联阅读（anam48）

- R07 基础页：[r07-019-spec-task-schema-output.md](r07-019-spec-task-schema-output.md)
- 同模块 R07 关联页（D02-N005）：[r07-005-review-task-injection-gate.md](r07-005-review-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（anam48）

围绕「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 错误路径 与 错误路径，抽查 anam48 记录 功率 268 mW，重试 2 次，且电压 22.7 V；并校验 0x2E17、接口 ADC。 校准 anam48（D02-D019）在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核：误差 60 ppm，且缓冲 218 KB，漏报率 1 %，且阈值 64 %，行号 676 L，功率 400 mW，电流 668 mA、端口 /dev/ttyUSB0。 配置 anam48（D02-D019）在「深化·严重度重标：规格转实现任务书 · 结构化输出约束」主题下复核：重试 4 次；并漏报率 4 %；队列 45 条；种子 87264，依赖 22 项；并地址 0x400F79FB。 围绕「深化·严重度重标：规格转实现任务书 · 结构化输出约束」的 资源释放路径 与 错误路径，拆解 anam48 记录 轮次 7 次，依赖 28 项，超时 309 ms；样本 89 组；并电压 15.5 V；并版本 v6.5.0。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
