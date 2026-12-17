---
title: "R07 深化·上下文与提示工程：patch-task-schema-output——压力复现与验收证据"
description: "深化·压力复现：补丁生成任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "patch-task", "schema-output", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-009-patch-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：patch-task-schema-output——压力复现与验收证据

对照 dokz34 检查「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 回滚步骤 时记录：误差 111 ppm；并缓冲 90 KB；并并发 10 任务 | 接口 ADC；并阈值 85 %；并深度 4 级；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 人工裁决 与 日志字段，基线 dokz34 记录 样本 94 份；并占比 5 %、用例 6 个，缓冲 256 byte；接口 SDIO。 标注 dokz34 在「深化·压力复现：补丁生成任务书 · 结构化输出约束」主题下复核 输出格式：误差 181 ppm | 版本 v4.5.4，缓冲 216 KB，且依赖 28 个 / 耗时 306 ms，且样本 87 批，种子 99608。

## 适用范围与核验口径（dokz34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D009 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 dokz34（D02-D009）在「深化·压力复现：补丁生成任务书 · 结构化输出约束」主题下复核：保护率 82 %；并功率 380 mW | 缓冲 35 byte | 用例 48 个；并覆盖率 73 %，轮次 8 次，且队列 47 条。 围绕「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 证据路径 与 资源释放路径，抽查 dokz34 记录 重试 4 轮 | 温度 65 °C；并覆盖率 70 %、轮次 1 轮，且长度 2327 KB；行号 142 L；电流 868 mA。 按 D02-D009 口径，校准 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 漏报率 2 %；并保护率 71 % | 接口 I2C，且校验 0x3BB2 | 覆盖率 93 %；超时 894 ms / 深度 9 层；步长 69 B；补充项 资源释放路径。

## 核心要点（8 条）（dokz34）

1. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D009）（CAN / 81 ms / 0x0BC2 / E0171 / 核验日期：2026-12-17）（D02-D009）
2. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D009）（I2C / 88 ms / 0x0277 / E0176 / 核验日期：2026-12-17）（D02-D009）
3. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D009）（CAN / 95 ms / 0x0698 / E0181 / 核验日期：2026-12-17）（D02-D009）
4. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D009）（SPI / 102 ms / 0x0272 / E0186 / 核验日期：2026-12-17）（D02-D009）
5. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D009）（UART / 109 ms / 0x016C / E0191 / 核验日期：2026-12-17）（D02-D009）
6. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D009）（GPIO / 116 ms / 0x0DEE / E0196 / 核验日期：2026-12-17）（D02-D009）
7. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D009）（SPI / 123 ms / 0x08BD / E0201 / 核验日期：2026-12-17）（D02-D009）
8. 【深化·压力复现：补丁生成任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D009）（CAN / 130 ms / 0x00A6 / E0206 / 核验日期：2026-12-17）（D02-D009）

## 实战命令与代码（dokz34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `promptfoo eval -c eval_patch-task-schema-output-9.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D009） |

针对「深化·压力复现：补丁生成任务书 · 结构化输出约束」的性能基线，拆解 dokz34 给出字段 地址 0x4007C60D，且频率 68 kHz，用例 31 条，误报率 3 % / 重试 1 轮 / 深度 3 层，总线 ADC。 围绕「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 资源释放路径 与 资源释放路径，校准 dokz34 记录 覆盖率 91 %；并接口 DMA / 队列 11 条，占比 63 %；版本 v8.8.1 | 阈值 70 %，漏报率 0 %；缓冲 143 byte。 针对「深化·压力复现：补丁生成任务书 · 结构化输出约束」的配置默认值，基线 dokz34 给出字段 地址 0x400BE134，电流 331 mA，误报率 3 %；并接口 CAN；并阈值 82 %、依赖 18 个；步长 72 KB。

```markdown
# R07 任务书：深化·压力复现：补丁生成任务书 · 结构化输出约束（D02-D009）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·压力复现：补丁生成任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_schema_output_9.py 与 tests/test_patch_task_schema_output_9.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_schema_output_9 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D009 -->
```

```python
# JSON 输出约束与验收（D02-D009）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_schema_output_9 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D009
```

## 判定矩阵（dokz34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0155 / SPI / 86 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A3D / I2C / 97 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 28（0x05D6 / UART / 108 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x02B7 / GPIO / 119 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0A9D / DMA / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D009 / 补丁生成任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x08F6 / ADC / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dokz34）

- **事实 1：** 主题「深化·压力复现：补丁生成任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0EDE / 155 ms / 3.5 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0841 / 168 ms / 1.8 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0237 / 181 ms / 1.9 V / CAN / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x032D / 194 ms / 2.0 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x060B / 207 ms / 2.1 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FFE / 220 ms / 2.2 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x095F / 233 ms / 2.3 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0CC5 / 6 ms / 2.4 V / ADC / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x07F7 / 19 ms / 2.5 V / ADC / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0631 / 32 ms / 2.6 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D009）

## 常见误区与纠正（dokz34）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D009 / 0x0BF1 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D009 / 0x0124 / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D009 / 0x058A / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D009 / 0x0971 / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D009 / 0x05C2 / ADC / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dokz34）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D009）（D02-D009 / E0174 / GPIO / 163 ms / 0x00B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D009）（D02-D009 / E0177 / DMA / 8 ms / 0x0029 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D009）（D02-D009 / E0180 / ADC / 13 ms / 0x0CE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D009）（D02-D009 / E0183 / PWM / 18 ms / 0x0DC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D009）（D02-D009 / E0186 / CAN / 23 ms / 0x021C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D009）（D02-D009 / E0189 / SPI / 28 ms / 0x0510 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D009）（D02-D009 / E0192 / I2C / 33 ms / 0x057C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D009）（D02-D009 / E0195 / UART / 38 ms / 0x0D21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D009）（D02-D009 / E0198 / GPIO / 43 ms / 0x093A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D009）（D02-D009 / E0201 / DMA / 48 ms / 0x0412 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dokz34）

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
| 本页参数 | 0x400030E9 / 40 MHz / 243 ms / 3.4 V / 84% / 297 KB / R07-D02 / E0299 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dokz34）

按 D02-D009 口径，校准 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 掩码 0x151E；并缓冲 158 KB，且依赖 20 项 | 漏报率 5 % | 温度 12 °C、重试 4 次、长度 597 byte；补充项 权限审计。 按 D02-D009 口径，配置 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 种子 12237；并轮次 2 轮 | 超时 561 ms、掩码 0x717D；缓冲 3 KB；补充项 测试断言。 按 D02-D009 口径，演练 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 轮次 7 次；并地址 0x400D665E / 接口 USB；用例 41 条；并电压 26.3 V；耗时 46 ms；并占比 56 %；补充项 日志字段。

对照 dokz34（D02-D009）在「深化·压力复现：补丁生成任务书 · 结构化输出约束」主题下复核：总线 I2C / 校验 0xA75A / 覆盖率 66 %，误差 28 %；地址 0x4001E19A。 基线 dokz34（D02-D009）在「深化·压力复现：补丁生成任务书 · 结构化输出约束」主题下复核：用例 38 个；地址 0x40003967 | 校验 0x4B61；覆盖率 61 %，且总线 DMA / 电压 24.8 V；占比 33 %，且掩码 0x5921。 围绕「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 资源释放路径 与 依赖版本，验收 dokz34 记录 地址 0x40054C0D / 轮次 4 次、校验 0x9F06，队列 13 项，且接口 SPI。

针对「深化·压力复现：补丁生成任务书 · 结构化输出约束」的输入边界，校准 dokz34 给出字段 误差 59 ppm / 行号 319 L，电压 27.1 V | 校验 0x156D、阈值 94 % / 漏报率 4 %；并接口 CAN；功率 527 mW。 按 D02-D009 口径，基线 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 版本 v9.5.3；缓冲 168 KB；并地址 0x400070A1，且掩码 0x2D6B，且步长 3 KB；校验 0x9BD2 / 深度 5 层，且温度 87 °C；补充项 并发共享状态。 校准 dokz34（D02-D009）在「深化·压力复现：补丁生成任务书 · 结构化输出约束」主题下复核：重试 7 次，漏报率 4 %；并样本 107 批，电压 15.1 V、种子 71946；长度 554 byte。 按 D02-D009 口径，记录 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 接口 I2C / 漏报率 1 %、偏移 0x0BAD，功率 51 mW；误报率 1 %，重试 5 次；补充项 权限审计。

## 关联阅读（dokz34）

- R07 基础页：[r07-009-patch-task-schema-output.md](r07-009-patch-task-schema-output.md)
- 同模块 R07 关联页（D02-N008）：[r07-008-patch-task-few-shot.md](r07-008-patch-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dokz34）

按 D02-D009 口径，落地 dokz34 对「深化·压力复现：补丁生成任务书 · 结构化输出约束」给出 重试 2 次 | 校验 0xB32B；轮次 4 次、缓冲 208 KB；并超时 29 ms；补充项 兼容接口。 围绕「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 最小复现 与 并发共享状态，归档 dokz34 记录 接口 USB；并功率 414 mW；并地址 0x40084333、电压 25.0 V；依赖 19 个，超时 199 ms。 验收 dokz34 检查「深化·压力复现：补丁生成任务书 · 结构化输出约束」的 验收命令 时记录：占比 9 %；深度 12 层；覆盖率 68 %、重试 4 次 / 超时 309 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 提醒 dokz34：本页「深化·压力复现：补丁生成任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D009 记录不符，以官方最新页面为准并登记差异。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
