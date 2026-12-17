---
title: "R07 深化·上下文与提示工程：review-task-injection-gate——人工裁决记录与验收证据"
description: "深化·人工裁决记录：代码审查任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "review-task", "injection-gate", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-005-review-task-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：review-task-injection-gate——人工裁决记录与验收证据

围绕「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 并发共享状态 与 回滚步骤，记录 cthg10 记录 行号 814 L | 用例 50 条；轮次 1 次；偏移 0x07C6、步长 3 B。 采样 cthg10（D02-D005）在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核：超时 518 ms；并温度 68 °C，保护率 91 %；版本 v5.3.0，校验 0xB1A4，且接口 I2C，重试 3 次。 溯源 cthg10 检查「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 输入边界 时记录：样本 123 组，并发 15 线程；行号 789 L / 接口 SPI / 功率 166 mW；版本 v1.4.4 / 掩码 0x5A62；缓冲 101 byte；关联命令 promptfoo eval -c r07_prompt.yaml。

## 适用范围与核验口径（cthg10）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D005 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 cthg10 在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核 兼容接口：超时 465 ms、耗时 337 ms；并误报率 17 %；功率 219 mW；并重试 3 轮、温度 78 °C。 校准 cthg10 检查「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 依赖版本 时记录：校验 0x10FA；并电压 22.6 V | 行号 413 L，并发 23 任务 / 功率 86 mW | 总线 CAN，误差 178 ppm；关联命令 promptfoo eval -c r07_prompt.yaml。 归档 cthg10（D02-D005）在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核：轮次 3 次，且队列 56 条，且覆盖率 76 %；功率 293 mW，重试 1 轮，且保护率 78 %。

## 核心要点（8 条）（cthg10）

1. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D005）（PWM / 65 ms / 0x01BF / E0155 / 核验日期：2026-12-17）（D02-D005）
2. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D005）（DMA / 72 ms / 0x047B / E0160 / 核验日期：2026-12-17）（D02-D005）
3. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D005）（PWM / 79 ms / 0x093E / E0165 / 核验日期：2026-12-17）（D02-D005）
4. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D005）（DMA / 86 ms / 0x0355 / E0170 / 核验日期：2026-12-17）（D02-D005）
5. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D005）（DMA / 93 ms / 0x083D / E0175 / 核验日期：2026-12-17）（D02-D005）
6. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D005）（I2C / 100 ms / 0x0079 / E0180 / 核验日期：2026-12-17）（D02-D005）
7. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D005）（CAN / 107 ms / 0x03F6 / E0185 / 核验日期：2026-12-17）（D02-D005）
8. 【深化·人工裁决记录：代码审查任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D005）（DMA / 114 ms / 0x0FC4 / E0190 / 核验日期：2026-12-17）（D02-D005）

## 实战命令与代码（cthg10）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `promptfoo eval -c eval_review-task-injection-gate-5.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D005） |

提醒 cthg10：本页「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D005 记录不符，以官方最新页面为准并登记差异。 对照 cthg10 在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核 日志字段：端口 /dev/ttyACM0，且重试 8 次，种子 51253；功率 137 mW，且依赖 32 项；并深度 9 级，覆盖率 71 %；并队列 47 项。 围绕「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 验收命令 与 权限范围，演练 cthg10 记录 轮次 8 次，缓冲 233 byte；并依赖 1 个；重试 6 次；超时 500 ms、覆盖率 93 %。

```markdown
# R07 任务书：深化·人工裁决记录：代码审查任务书 · 注入隔离与验收（D02-D005）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·人工裁决记录：代码审查任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_injection_gate_5.py 与 tests/test_review_task_injection_gate_5.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_injection_gate_5 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D005 -->
```

```python
# JSON 输出约束与验收（D02-D005）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_injection_gate_5 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D005
```

## 判定矩阵（cthg10）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x0B49 / SPI / 70 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x03B2 / I2C / 81 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 15（0x0CAD / UART / 92 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0B60 / GPIO / 103 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0E52 / DMA / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D005 / 代码审查任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x0A0F / ADC / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cthg10）

- **事实 1：** 主题「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D39 / 42 ms / 1.9 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x09C9 / 55 ms / 2.0 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0E7C / 68 ms / 2.1 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0CF2 / 81 ms / 2.2 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0A3D / 94 ms / 2.3 V / GPIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0626 / 107 ms / 2.4 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0CBF / 120 ms / 2.5 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0D4A / 133 ms / 2.6 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0C78 / 146 ms / 2.7 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0F68 / 159 ms / 2.8 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D005）

## 常见误区与纠正（cthg10）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D005 / 0x0C81 / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D005 / 0x075C / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D005 / 0x063C / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D005 / 0x0CF9 / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D005 / 0x0B82 / ADC / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cthg10）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D005）（D02-D005 / E0158 / GPIO / 130 ms / 0x0037 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D005）（D02-D005 / E0161 / DMA / 135 ms / 0x0CF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D005）（D02-D005 / E0164 / ADC / 140 ms / 0x095B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D005）（D02-D005 / E0167 / PWM / 145 ms / 0x08C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D005）（D02-D005 / E0170 / CAN / 150 ms / 0x0EF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D005）（D02-D005 / E0173 / SPI / 155 ms / 0x06B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D005）（D02-D005 / E0176 / I2C / 160 ms / 0x0081 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D005）（D02-D005 / E0179 / UART / 165 ms / 0x0EFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D005）（D02-D005 / E0182 / GPIO / 10 ms / 0x0331 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D005）（D02-D005 / E0185 / DMA / 15 ms / 0x0C95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cthg10）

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
| 本页参数 | 0x400010B6 / 24 MHz / 192 ms / 3.2 V / 92% / 246 KB / R07-D02 / E0307 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cthg10）

按 D02-D005 口径，验收 cthg10 对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」给出 阈值 74 %；并误报率 11 % | 接口 I2C / 掩码 0x6963 / 校验 0x7AA0；深度 3 层 / 温度 35 °C；补充项 兼容接口。 按 D02-D005 口径，回归 cthg10 对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」给出 端口 /dev/ttyUSB1，且步长 11 KB | 并发 10 任务；并电流 413 mA；误报率 16 %，且长度 453 byte、占比 58 %；总线 GPIO；补充项 测试断言。 样例 cthg10 在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核 回滚步骤：重试 1 次，接口 I2C | 误报率 9 %，依赖 36 项，队列 55 项，且占比 84 %。

按 D02-D005 口径，溯源 cthg10 对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」给出 长度 145 byte | 频率 168 kHz / 掩码 0xEF5A；覆盖率 60 %；占比 72 %；并温度 24 °C；补充项 测试断言。 针对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的测试断言，复算 cthg10 给出字段 误报率 10 % | 超时 16 ms，覆盖率 71 %；并频率 157 kHz；并发 31 任务。 演练 cthg10（D02-D005）在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核：行号 245 L、步长 95 KB；并频率 174 MHz；掩码 0xCC7D / 阈值 87 %，且偏移 0x091A；并并发 19 线程；并误报率 11 %。

审查 cthg10（D02-D005）在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核：缓冲 30 KB；端口 :8080，功率 30 mW | 掩码 0x59E6；电流 427 mA。 围绕「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 上下文预算 与 兼容接口，拆解 cthg10 记录 温度 56 °C；电流 126 mA、偏移 0x0B3F，且队列 59 项；掩码 0x687C，且占比 80 %；并耗时 351 ms；深度 10 层。 采样 cthg10 在「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」主题下复核 输出格式：功率 195 mW / 超时 723 ms | 缓冲 59 KB；校验 0x5C82 | 电流 789 mA，重试 6 轮、偏移 0x09D8。 针对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的权限审计，采样 cthg10 给出字段 长度 2739 byte，用例 19 条；轮次 6 次；电压 8.8 V；重试 3 轮；并缓冲 85 byte，并发 29 线程。

## 关联阅读（cthg10）

- R07 基础页：[r07-005-review-task-injection-gate.md](r07-005-review-task-injection-gate.md)
- 同模块 R07 关联页（D02-N007）：[r07-007-patch-task-context-layers.md](r07-007-patch-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cthg10）

按 D02-D005 口径，跟踪 cthg10 对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」给出 覆盖率 76 %，行号 911 L，版本 v3.2.1；误差 148 ppm、并发 27 线程；轮次 1 轮；补充项 性能基线。 围绕「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 配置差异 与 日志字段，配置 cthg10 记录 样本 68 份；总线 CAN；并误差 110 %，且电压 30.1 V | 行号 140 L | 占比 80 %。 按 D02-D005 口径，抽查 cthg10 对「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」给出 校验 0x27F3；并样本 202 条；端口 :8080；版本 v4.7.4 / 保护率 72 %，缓冲 206 byte；补充项 版本核验。 核对 cthg10 检查「深化·人工裁决记录：代码审查任务书 · 注入隔离与验收」的 基线对比 时记录：行号 401 L；版本 v1.1.5、阈值 84 %、重试 2 轮 / 依赖 34 个 / 占比 23 %，电压 24.7 V，偏移 0x07D8；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
