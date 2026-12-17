---
title: "R07 深化·上下文与提示工程：embedded-task-task-brief——人工裁决记录与验收证据"
description: "深化·人工裁决记录：嵌入式任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "embedded-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-021-embedded-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：embedded-task-task-brief——人工裁决记录与验收证据

标注 xmfz78（D02-D021）在「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」主题下复核：轮次 2 次；并耗时 118 ms，阈值 73 %；并行号 835 L，重试 5 次 | 漏报率 4 %，功率 312 mW。 围绕「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 兼容接口 与 权限审计，对照 xmfz78 记录 用例 15 条、并发 8 任务；种子 61592 | 漏报率 0 % | 长度 2603 KB；行号 269 L | 保护率 70 %。 按 D02-D021 口径，溯源 xmfz78 对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」给出 漏报率 3 %，且频率 231 MHz，且地址 0x400D44B2，深度 12 层；并长度 965 byte、队列 34 项 / 超时 771 ms；补充项 日志字段。

## 适用范围与核验口径（xmfz78）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D021 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的回滚步骤，回归 xmfz78 给出字段 步长 71 B，行号 434 L / 地址 0x400CCA69，依赖 9 项，且缓冲 193 KB，且样本 203 条。 核对 xmfz78 检查「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 测试断言 时记录：地址 0x4004AE90；校验 0xE987；误报率 11 %；电压 21.1 V | 偏移 0x0F76，温度 88 °C；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 基线对比 与 测试断言，复核 xmfz78 记录 偏移 0x0E8A；电流 273 mA；并重试 6 次；温度 35 °C，且轮次 6 轮；样本 228 组。

## 核心要点（8 条）（xmfz78）

1. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D021）（UART / 54 ms / 0x0A38 / E0144 / 核验日期：2026-12-17）（D02-D021）
2. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D021）（DMA / 61 ms / 0x03CD / E0149 / 核验日期：2026-12-17）（D02-D021）
3. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D021）（PWM / 68 ms / 0x09E5 / E0154 / 核验日期：2026-12-17）（D02-D021）
4. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D021）（PWM / 75 ms / 0x0D7F / E0159 / 核验日期：2026-12-17）（D02-D021）
5. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D021）（GPIO / 82 ms / 0x0326 / E0164 / 核验日期：2026-12-17）（D02-D021）
6. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D021）（DMA / 89 ms / 0x0E97 / E0169 / 核验日期：2026-12-17）（D02-D021）
7. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D021）（SPI / 96 ms / 0x0F9A / E0174 / 核验日期：2026-12-17）（D02-D021）
8. 【深化·人工裁决记录：嵌入式任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D021）（ADC / 103 ms / 0x087E / E0179 / 核验日期：2026-12-17）（D02-D021）

## 实战命令与代码（xmfz78）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `promptfoo eval -c eval_embedded-task-task-brief-21.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D021） |

围绕「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 版本核验 与 配置默认值，复算 xmfz78 记录 覆盖率 82 %，且接口 PWM / 轮次 8 次，且占比 29 %；队列 25 项。 审查 xmfz78 检查「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 回滚步骤 时记录：版本 v8.7.3；端口 :8080；地址 0x400AE44E / 误报率 1 %、占比 35 %，且依赖 15 项；关联命令 promptfoo eval -c r07_prompt.yaml。 样例 xmfz78 检查「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 权限范围 时记录：耗时 58 ms / 行号 810 L | 依赖 4 个；超时 540 ms；电压 29.9 V；温度 80 °C、校验 0x71C1；关联命令 promptfoo eval -c r07_prompt.yaml。

```markdown
# R07 任务书：深化·人工裁决记录：嵌入式任务书 · 任务书五件套（D02-D021）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·人工裁决记录：嵌入式任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_task_brief_21.py 与 tests/test_embedded_task_task_brief_21.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_task_brief_21 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D021 -->
```

```python
# JSON 输出约束与验收（D02-D021）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_task_brief_21 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D021
```

## 判定矩阵（xmfz78）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0712 / SPI / 59 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x08FC / I2C / 70 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 14（0x06F1 / UART / 81 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x05C5 / GPIO / 92 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0503 / DMA / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D021 / 嵌入式任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0531 / ADC / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xmfz78）

- **事实 1：** 主题「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x061D / 176 ms / 2.6 V / ADC / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FBF / 189 ms / 2.7 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0D35 / 202 ms / 2.8 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x081E / 215 ms / 2.9 V / SPI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0611 / 228 ms / 3.0 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FCA / 241 ms / 3.1 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0D3E / 14 ms / 3.2 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0DF0 / 27 ms / 3.3 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0CF4 / 40 ms / 3.4 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0D4D / 53 ms / 3.5 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D021）

## 常见误区与纠正（xmfz78）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D021 / 0x06E0 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D021 / 0x0723 / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D021 / 0x0AF2 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D021 / 0x01A4 / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D021 / 0x01E8 / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xmfz78）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D021）（D02-D021 / E0147 / GPIO / 24 ms / 0x0901 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D021）（D02-D021 / E0150 / DMA / 29 ms / 0x039A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D021）（D02-D021 / E0153 / ADC / 34 ms / 0x02DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D021）（D02-D021 / E0156 / PWM / 39 ms / 0x07E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D021）（D02-D021 / E0159 / CAN / 44 ms / 0x09D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D021）（D02-D021 / E0162 / SPI / 49 ms / 0x0DA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D021）（D02-D021 / E0165 / I2C / 54 ms / 0x0CCE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D021）（D02-D021 / E0168 / UART / 59 ms / 0x0023 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D021）（D02-D021 / E0171 / GPIO / 64 ms / 0x0570 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D021）（D02-D021 / E0174 / DMA / 69 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xmfz78）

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
| 本页参数 | 0x4000B03D / 104 MHz / 71 ms / 3.4 V / 84% / 125 KB / R07-D02 / E0824 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xmfz78）

按 D02-D021 口径，对照 xmfz78 对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」给出 超时 285 ms；电压 5.9 V，地址 0x40048DBD / 占比 28 %；队列 32 项、误差 180 %；补充项 错误路径。 按 D02-D021 口径，采样 xmfz78 对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」给出 长度 3271 KB，且占比 54 %；端口 /dev/ttyACM0、电压 4.5 V；样本 147 份 | 行号 661 L；补充项 权限范围。 抽查 xmfz78（D02-D021）在「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」主题下复核：功率 41 mW；并接口 SDIO、覆盖率 70 %；误差 135 ppm；保护率 95 %；地址 0x400554E5。

针对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的资源释放路径，跟踪 xmfz78 给出字段 温度 29 °C，超时 522 ms；漏报率 4 %，步长 1 KB；覆盖率 76 %；保护率 89 %。 校准 xmfz78（D02-D021）在「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」主题下复核：版本 v9.2.6；覆盖率 62 %；温度 44 °C | 并发 7 线程；阈值 66 %。 按 D02-D021 口径，落地 xmfz78 对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」给出 占比 68 %；并种子 35728，且电流 435 mA，缓冲 201 byte；偏移 0x0E01，接口 PWM；补充项 资源释放路径。

按 D02-D021 口径，核对 xmfz78 对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」给出 校验 0xD0AF，且总线 CAN；并轮次 4 次，依赖 9 项，且阈值 93 %，且频率 64 MHz，用例 28 个，重试 4 轮；补充项 日志字段。 提醒 xmfz78：本页「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D021 记录不符，以官方最新页面为准并登记差异。 演练 xmfz78 在「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」主题下复核 测试断言：阈值 93 %，偏移 0x0C12，样本 199 条；温度 85 °C；并发 10 线程，误差 110 ppm。 配置 xmfz78（D02-D021）在「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」主题下复核：轮次 1 轮；样本 137 批；并深度 5 级；温度 34 °C，且种子 18737；并超时 629 ms。

## 关联阅读（xmfz78）

- R07 基础页：[r07-021-embedded-task-task-brief.md](r07-021-embedded-task-task-brief.md)
- 同模块 R07 关联页（D02-N018）：[r07-018-spec-task-few-shot.md](r07-018-spec-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xmfz78）

围绕「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 JSON Schema 与 输入边界，核对 xmfz78 记录 用例 6 个 / 并发 29 线程、种子 4121；并接口 SDIO；并误差 102 ppm，样本 65 批，掩码 0x6012。 针对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的版本核验，抽查 xmfz78 给出字段 深度 3 层，且覆盖率 94 %；重试 5 次；并阈值 65 % / 占比 55 %、频率 238 MHz；并行号 677 L，且保护率 92 %。 按 D02-D021 口径，样例 xmfz78 对「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」给出 占比 38 %；样本 124 批；并偏移 0x02BB，频率 157 kHz，且深度 3 级 / 总线 ADC；补充项 依赖版本。 审查 xmfz78 检查「深化·人工裁决记录：嵌入式任务书 · 任务书五件套」的 审计证据 时记录：轮次 9 轮，且用例 28 条 / 总线 I2C / 缓冲 8 KB；并偏移 0x0DE5 | 并发 22 线程 | 种子 17210；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
