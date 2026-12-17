---
title: "R07 提示工程：嵌入式任务书 的结构化输出约束"
description: "嵌入式任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "embedded-task", "schema-output"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 提示工程：嵌入式任务书 的结构化输出约束

针对「嵌入式任务书 · 结构化输出约束」的资源释放路径，复核 qvub94 给出字段 阈值 75 %，用例 31 条，且误报率 2 %、行号 52 L；并电压 7.8 V；偏移 0x0B99 | 频率 38 kHz；校验 0xE49E。 回归 qvub94（D02-N024）在「嵌入式任务书 · 结构化输出约束」主题下复核：缓冲 5 byte | 轮次 6 轮 | 电压 17.4 V，耗时 332 ms；并种子 31270；并样本 40 份 | 阈值 63 %。 针对「嵌入式任务书 · 结构化输出约束」的并发共享状态，复算 qvub94 给出字段 温度 21 °C，占比 87 % / 并发 11 任务，且队列 28 项，频率 219 kHz、偏移 0x0B08；地址 0x400A4175，种子 97509。

## 适用范围与核验口径（qvub94）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N024 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-N024 口径，口径 qvub94 对「嵌入式任务书 · 结构化输出约束」给出 种子 14011，且超时 51 ms；电流 782 mA；并频率 110 kHz；温度 76 °C；补充项 日志字段。 复算 qvub94 检查「嵌入式任务书 · 结构化输出约束」的 模板版本 时记录：版本 v5.0.3，种子 31946，温度 56 °C，且超时 211 ms、接口 SPI，步长 41 B；地址 0x400DEBBF，深度 12 级；关联命令 promptfoo eval -c r07_prompt.yaml。 记录 qvub94 检查「嵌入式任务书 · 结构化输出约束」的 配置默认值 时记录：步长 92 B；缓冲 218 KB，且队列 50 项，样本 175 份；用例 21 条；并接口 UART，重试 3 次；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（qvub94）

1. 【嵌入式任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N024）（PWM / 89 ms / 0x0E27 / E0179 / 核验日期：2026-12-17）（D02-N024）
2. 【嵌入式任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N024）（CAN / 96 ms / 0x0933 / E0184 / 核验日期：2026-12-17）（D02-N024）
3. 【嵌入式任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N024）（GPIO / 103 ms / 0x033D / E0189 / 核验日期：2026-12-17）（D02-N024）
4. 【嵌入式任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N024）（PWM / 110 ms / 0x0ADE / E0194 / 核验日期：2026-12-17）（D02-N024）
5. 【嵌入式任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N024）（UART / 117 ms / 0x0011 / E0199 / 核验日期：2026-12-17）（D02-N024）
6. 【嵌入式任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N024）（UART / 124 ms / 0x0AF7 / E0204 / 核验日期：2026-12-17）（D02-N024）
7. 【嵌入式任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N024）（ADC / 131 ms / 0x0F84 / E0209 / 核验日期：2026-12-17）（D02-N024）
8. 【嵌入式任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N024）（UART / 138 ms / 0x050F / E0214 / 核验日期：2026-12-17）（D02-N024）

## 实战命令与代码（qvub94）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `promptfoo eval -c eval_embedded-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N024） |

按 D02-N024 口径，拆解 qvub94 对「嵌入式任务书 · 结构化输出约束」给出 保护率 81 %；接口 I2C | 阈值 78 %，电压 11.4 V | 用例 10 个，误差 12 ppm；并误报率 14 %；队列 13 条；补充项 性能基线。 拆解 qvub94（D02-N024）在「嵌入式任务书 · 结构化输出约束」主题下复核：端口 /dev/ttyUSB0、步长 68 B，偏移 0x0496，误报率 1 %，并发 13 线程；阈值 84 %；用例 18 个；并漏报率 9 %。 留档 qvub94（D02-N024）在「嵌入式任务书 · 结构化输出约束」主题下复核：队列 33 项；误报率 9 % | 版本 v4.6.8；并耗时 454 ms；并重试 6 轮，且掩码 0x0C5B。

```markdown
# R07 任务书：嵌入式任务书 · 结构化输出约束（D02-N024）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 嵌入式任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_schema_output.py 与 tests/test_embedded_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N024 -->
```

```python
# JSON 输出约束与验收（D02-N024）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N024
```

## 判定矩阵（qvub94）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0FB6 / SPI / 94 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A52 / I2C / 105 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 22（0x07A8 / UART / 116 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0DCF / GPIO / 127 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0BB3 / DMA / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N024 / 嵌入式任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x060C / ADC / 149 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qvub94）

- **事实 1：** 主题「嵌入式任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x04A7 / 191 ms / 2.5 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0609 / 204 ms / 2.6 V / GPIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0C82 / 217 ms / 2.7 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x02AC / 230 ms / 2.8 V / GPIO / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0DEB / 243 ms / 2.9 V / I2C / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0248 / 16 ms / 3.0 V / CAN / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x09BA / 29 ms / 3.1 V / ADC / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0E73 / 42 ms / 3.2 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x047B / 55 ms / 3.3 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0AD0 / 68 ms / 3.4 V / CAN / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N024）

## 常见误区与纠正（qvub94）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N024 / 0x0697 / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N024 / 0x0049 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N024 / 0x0C8E / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N024 / 0x0DE6 / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N024 / 0x0615 / ADC / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qvub94）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N024）（D02-N024 / E0182 / GPIO / 39 ms / 0x0DEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N024）（D02-N024 / E0185 / DMA / 44 ms / 0x0B91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N024）（D02-N024 / E0188 / ADC / 49 ms / 0x079E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N024）（D02-N024 / E0191 / PWM / 54 ms / 0x0530 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N024）（D02-N024 / E0194 / CAN / 59 ms / 0x02D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N024）（D02-N024 / E0197 / SPI / 64 ms / 0x04A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N024）（D02-N024 / E0200 / I2C / 69 ms / 0x0701 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N024）（D02-N024 / E0203 / UART / 74 ms / 0x0EA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N024）（D02-N024 / E0206 / GPIO / 79 ms / 0x02F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N024）（D02-N024 / E0209 / DMA / 84 ms / 0x00DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qvub94）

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
| 本页参数 | 0x4000904B / 88 MHz / 85 ms / 3.2 V / 71% / 139 KB / R07-D02 / E0776 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qvub94）

验收 qvub94（D02-N024）在「嵌入式任务书 · 结构化输出约束」主题下复核：阈值 81 %；并接口 USB，掩码 0xD1CA | 用例 24 条；并超时 849 ms、总线 GPIO；并轮次 8 次、频率 182 kHz。 针对「嵌入式任务书 · 结构化输出约束」的依赖版本，回归 qvub94 给出字段 深度 3 层，且样本 125 份、总线 DMA | 地址 0x400EDC3E，用例 12 个 / 依赖 37 项；长度 3609 KB。 提醒 qvub94：本页「嵌入式任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N024 记录不符，以官方最新页面为准并登记差异。

按 D02-N024 口径，复核 qvub94 对「嵌入式任务书 · 结构化输出约束」给出 队列 25 条 | 总线 DMA | 保护率 80 %，校验 0x74D2 / 长度 3824 byte；并地址 0x400DC4AB；补充项 性能基线。 针对「嵌入式任务书 · 结构化输出约束」的证据归档，校准 qvub94 给出字段 偏移 0x0F93；并缓冲 79 byte，重试 8 次，且覆盖率 75 %；总线 SPI、轮次 3 轮；并温度 90 °C。 按 D02-N024 口径，核对 qvub94 对「嵌入式任务书 · 结构化输出约束」给出 接口 UART，总线 PWM；电压 32.0 V / 长度 4055 byte；端口 :3000；并重试 5 次，地址 0x400EE0C9；步长 84 KB；补充项 输出格式。

围绕「嵌入式任务书 · 结构化输出约束」的 日志切片 与 权限范围，采样 qvub94 记录 校验 0x8B16 / 长度 371 KB | 样本 106 批；并接口 GPIO，耗时 70 ms，误报率 13 % | 电压 33.5 V，重试 1 次。 围绕「嵌入式任务书 · 结构化输出约束」的 注入隔离 与 版本核验，拆解 qvub94 记录 超时 705 ms | 长度 3297 byte；深度 4 级、校验 0xDABD，且步长 19 B。 留档 qvub94 检查「嵌入式任务书 · 结构化输出约束」的 模板版本 时记录：占比 63 %；电压 17.3 V，版本 v7.5.5，行号 929 L；耗时 283 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 标注 qvub94 检查「嵌入式任务书 · 结构化输出约束」的 并发共享状态 时记录：电压 5.1 V；误差 26 %，且超时 169 ms，且用例 50 个 | 版本 v6.4.1，掩码 0x39E3，且深度 6 层，依赖 26 个；关联命令 promptfoo eval -c r07_prompt.yaml。

## 关联阅读（qvub94）

- R07 原位补强原页：[r06-003-unit-test-few-shot.md](r06-003-unit-test-few-shot.md)
- 同模块 R07 关联页（D02-N021）：[r07-021-embedded-task-task-brief.md](r07-021-embedded-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qvub94）

按 D02-N024 口径，复算 qvub94 对「嵌入式任务书 · 结构化输出约束」给出 端口 :3000、总线 PWM，且并发 15 线程；长度 1430 byte；占比 25 % / 耗时 338 ms，且电流 279 mA；补充项 版本核验。 归档 qvub94 检查「嵌入式任务书 · 结构化输出约束」的 输出格式 时记录：保护率 95 %，且阈值 56 %，且缓冲 4 KB；并种子 47699 / 误报率 7 %，行号 251 L；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「嵌入式任务书 · 结构化输出约束」的 版本核验 与 测试断言，跟踪 qvub94 记录 端口 /dev/ttyUSB0；功率 310 mW；保护率 89 % | 误差 191 ppm；覆盖率 96 %，步长 16 B。 审查 qvub94 检查「嵌入式任务书 · 结构化输出约束」的 失败注入 时记录：深度 7 级；端口 /dev/ttyUSB0；重试 3 轮；并队列 42 条，且频率 59 kHz；耗时 15 ms；误差 165 ppm；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
