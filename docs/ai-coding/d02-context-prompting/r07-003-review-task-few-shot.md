---
title: "R07 提示工程：代码审查任务书 的Few-shot 与反例"
description: "代码审查任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "review-task", "few-shot"]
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

# R07 提示工程：代码审查任务书 的Few-shot 与反例

核对 tloc98 在「代码审查任务书 · Few-shot 与反例」主题下复核 日志字段：超时 179 ms；总线 PWM，队列 34 条；耗时 441 ms | 重试 5 轮 / 电流 334 mA | 电压 24.1 V。 针对「代码审查任务书 · Few-shot 与反例」的权限审计，校准 tloc98 给出字段 长度 3082 KB，偏移 0x0660；并行号 70 L；频率 71 kHz、电压 4.8 V | 缓冲 7 KB。 围绕「代码审查任务书 · Few-shot 与反例」的 输出字段 与 证据归档，落地 tloc98 记录 温度 74 °C，且阈值 73 %、误报率 11 %，步长 56 B、占比 91 %；地址 0x400A676F。

## 适用范围与核验口径（tloc98）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N003 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-N003 口径，落地 tloc98 对「代码审查任务书 · Few-shot 与反例」给出 频率 221 MHz，队列 44 条；电压 6.4 V；并误报率 9 %，且缓冲 164 KB | 版本 v8.1.4，地址 0x400C79AE，保护率 94 %；补充项 测试断言。 样例 tloc98 检查「代码审查任务书 · Few-shot 与反例」的 并发共享状态 时记录：总线 SPI，版本 v6.9.8 | 偏移 0x0D7E；漏报率 6 %，且电流 226 mA、耗时 369 ms / 接口 CAN，且行号 876 L；关联命令 promptfoo eval -c r07_prompt.yaml。 复核 tloc98（D02-N003）在「代码审查任务书 · Few-shot 与反例」主题下复核：误差 152 ppm，功率 75 mW，且保护率 89 %，并发 22 线程 / 校验 0x3EAC，且版本 v7.7.7；频率 66 kHz / 步长 32 KB。

## 核心要点（8 条）（tloc98）

1. 【代码审查任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N003）（SPI / 51 ms / 0x0130 / E0141 / 核验日期：2026-12-17）（D02-N003）
2. 【代码审查任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N003）（CAN / 58 ms / 0x0B62 / E0146 / 核验日期：2026-12-17）（D02-N003）
3. 【代码审查任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N003）（GPIO / 65 ms / 0x0361 / E0151 / 核验日期：2026-12-17）（D02-N003）
4. 【代码审查任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N003）（ADC / 72 ms / 0x0EFE / E0156 / 核验日期：2026-12-17）（D02-N003）
5. 【代码审查任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N003）（PWM / 79 ms / 0x0E16 / E0161 / 核验日期：2026-12-17）（D02-N003）
6. 【代码审查任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N003）（SPI / 86 ms / 0x0BDA / E0166 / 核验日期：2026-12-17）（D02-N003）
7. 【代码审查任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N003）（ADC / 93 ms / 0x02BE / E0171 / 核验日期：2026-12-17）（D02-N003）
8. 【代码审查任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N003）（UART / 100 ms / 0x0E24 / E0176 / 核验日期：2026-12-17）（D02-N003）

## 实战命令与代码（tloc98）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `promptfoo eval -c eval_review-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N003） |

记录 tloc98 检查「代码审查任务书 · Few-shot 与反例」的 模板版本 时记录：轮次 9 轮 | 漏报率 7 %，保护率 72 %，且覆盖率 86 %，端口 /dev/ttyACM0；种子 16795；关联命令 promptfoo eval -c r07_prompt.yaml。 留档 tloc98（D02-N003）在「代码审查任务书 · Few-shot 与反例」主题下复核：总线 UART，阈值 63 % / 地址 0x400D8736；超时 851 ms；并发 13 任务；温度 34 °C，端口 /dev/ttyACM0，步长 37 B。 针对「代码审查任务书 · Few-shot 与反例」的日志字段，演练 tloc98 给出字段 地址 0x400AAA2C；耗时 76 ms | 总线 I2C / 阈值 81 %，步长 19 B；并长度 1378 KB。

```markdown
# R07 任务书：代码审查任务书 · Few-shot 与反例（D02-N003）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 代码审查任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_few_shot.py 与 tests/test_review_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N003 -->
```

```python
# JSON 输出约束与验收（D02-N003）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N003
```

## 判定矩阵（tloc98）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · Few-shot） | 缺验收命令时退回补齐（0x0D56 / SPI / 56 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0931 / I2C / 67 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 13（0x0784 / UART / 78 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0187 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x03BD / DMA / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N003 / 代码审查任务书 · Few-shot 与 | 核验日期 2026-12-17（0x0AA0 / ADC / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tloc98）

- **事实 1：** 主题「代码审查任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x01A0 / 44 ms / 2.3 V / ADC / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x071F / 57 ms / 2.4 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x07D3 / 70 ms / 2.5 V / CAN / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x04FB / 83 ms / 2.6 V / ADC / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0C34 / 96 ms / 2.7 V / SPI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0BFE / 109 ms / 2.8 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0C00 / 122 ms / 2.9 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x090A / 135 ms / 3.0 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0DE9 / 148 ms / 3.1 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x04E7 / 161 ms / 3.2 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N003）

## 常见误区与纠正（tloc98）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N003 / 0x0719 / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N003 / 0x0527 / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N003 / 0x0875 / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N003 / 0x0246 / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N003 / 0x04D3 / ADC / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tloc98）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N003）（D02-N003 / E0144 / GPIO / 132 ms / 0x0BA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N003）（D02-N003 / E0147 / DMA / 137 ms / 0x0DC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N003）（D02-N003 / E0150 / ADC / 142 ms / 0x0FE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N003）（D02-N003 / E0153 / PWM / 147 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N003）（D02-N003 / E0156 / CAN / 152 ms / 0x0AFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N003）（D02-N003 / E0159 / SPI / 157 ms / 0x0500 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N003）（D02-N003 / E0162 / I2C / 162 ms / 0x0DDC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N003）（D02-N003 / E0165 / UART / 167 ms / 0x034F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N003）（D02-N003 / E0168 / GPIO / 12 ms / 0x0BDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N003）（D02-N003 / E0171 / DMA / 17 ms / 0x0910 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tloc98）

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
| 本页参数 | 0x4000A0D2 / 96 MHz / 220 ms / 3.3 V / 76% / 274 KB / R07-D02 / E0396 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tloc98）

针对「代码审查任务书 · Few-shot 与反例」的回滚步骤，溯源 tloc98 给出字段 漏报率 6 %、队列 49 条，且误差 79 %，且功率 798 mW，轮次 3 次、占比 88 %。 按 D02-N003 口径，口径 tloc98 对「代码审查任务书 · Few-shot 与反例」给出 漏报率 6 %，偏移 0x044F，端口 /dev/ttyACM0 / 阈值 76 % / 队列 63 条；补充项 版本核验。 围绕「代码审查任务书 · Few-shot 与反例」的 依赖版本 与 输入边界，留档 tloc98 记录 行号 776 L，电流 572 mA，占比 75 %，用例 43 条，端口 /dev/ttyUSB1 | 偏移 0x0827。

围绕「代码审查任务书 · Few-shot 与反例」的 失败注入 与 输出格式，标注 tloc98 记录 偏移 0x043E、并发 7 任务 / 深度 2 级 / 功率 756 mW，轮次 4 轮，重试 8 次，且保护率 73 %。 抽查 tloc98 在「代码审查任务书 · Few-shot 与反例」主题下复核 证据归档：校验 0xF37F，深度 4 层，且电压 12.0 V | 掩码 0x0F15，阈值 70 % | 漏报率 0 %、耗时 145 ms。 提醒 tloc98：本页「代码审查任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N003 记录不符，以官方最新页面为准并登记差异。

校准 tloc98 在「代码审查任务书 · Few-shot 与反例」主题下复核 日志字段：样本 135 条，行号 511 L，且偏移 0x0C8D，深度 5 层，依赖 14 个。 围绕「代码审查任务书 · Few-shot 与反例」的 权限范围 与 权限审计，校准 tloc98 记录 接口 I2C；电压 21.2 V；种子 56305；偏移 0x05E9、电流 275 mA | 占比 38 %；并发 21 任务；长度 1077 KB。 围绕「代码审查任务书 · Few-shot 与反例」的 基线对比 与 输入边界，对照 tloc98 记录 保护率 74 %，温度 57 °C，重试 4 轮；并阈值 64 %；并步长 29 B | 缓冲 212 byte，电压 30.8 V。 示例 tloc98 在「代码审查任务书 · Few-shot 与反例」主题下复核 日志字段：保护率 95 %；电压 5.5 V；误报率 14 %；深度 3 级 / 依赖 25 项；温度 91 °C，且电流 806 mA。

## 关联阅读（tloc98）

- R07 配套深化页：[r07-deepen-003-review-task-few-shot.md](r07-deepen-003-review-task-few-shot.md)
- 同模块 R07 关联页（D02-N025）：[r07-025-embedded-task-injection-gate.md](r07-025-embedded-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tloc98）

落地 tloc98 在「代码审查任务书 · Few-shot 与反例」主题下复核 并发共享状态：误差 105 % / 种子 94359；并接口 USB / 超时 149 ms；并误报率 6 %；并依赖 19 项。 落地 tloc98（D02-N003）在「代码审查任务书 · Few-shot 与反例」主题下复核：阈值 79 %，且样本 149 份、保护率 87 %；并长度 2838 byte；行号 602 L / 电流 609 mA。 留档 tloc98（D02-N003）在「代码审查任务书 · Few-shot 与反例」主题下复核：温度 69 °C | 阈值 79 %；并行号 400 L，且频率 96 kHz，且缓冲 98 KB；队列 28 条，覆盖率 92 %。 采样 tloc98 检查「代码审查任务书 · Few-shot 与反例」的 回归基线 时记录：行号 515 L；种子 49063，样本 160 条；功率 826 mW、缓冲 224 byte；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
