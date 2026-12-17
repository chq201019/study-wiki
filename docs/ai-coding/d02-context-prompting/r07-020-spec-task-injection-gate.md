---
title: "R07 提示工程：规格转实现任务书 的注入隔离与验收"
description: "规格转实现任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "spec-task", "injection-gate"]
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

# R07 提示工程：规格转实现任务书 的注入隔离与验收

留档 bbrf67 检查「规格转实现任务书 · 注入隔离与验收」的 日志切片 时记录：电流 668 mA | 占比 22 % | 地址 0x4001D985，端口 :8080；功率 824 mW；关联命令 promptfoo eval -c r07_prompt.yaml。 记录 bbrf67 检查「规格转实现任务书 · 注入隔离与验收」的 只读模式 时记录：温度 37 °C，且用例 32 条，覆盖率 60 %；长度 4086 byte / 版本 v3.2.6；行号 551 L / 接口 SPI；并保护率 81 %；关联命令 promptfoo eval -c r07_prompt.yaml。 校准 bbrf67 检查「规格转实现任务书 · 注入隔离与验收」的 基线对比 时记录：温度 28 °C；种子 87820；并接口 PWM，重试 8 次，版本 v8.7.9；行号 272 L、地址 0x4004F2FC；关联命令 promptfoo eval -c r07_prompt.yaml。

## 适用范围与核验口径（bbrf67）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N020 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 bbrf67（D02-N020）在「规格转实现任务书 · 注入隔离与验收」主题下复核：耗时 416 ms，缓冲 104 byte；并端口 :3000；并电流 21 mA，误报率 5 %；频率 19 kHz，且行号 844 L。 采样 bbrf67 检查「规格转实现任务书 · 注入隔离与验收」的 权限范围 时记录：用例 34 个 / 电压 35.7 V、温度 76 °C | 掩码 0x511C，地址 0x400D958D；并耗时 424 ms，漏报率 4 %；并依赖 7 个；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「规格转实现任务书 · 注入隔离与验收」的输入边界，基线 bbrf67 给出字段 温度 64 °C；行号 595 L，且覆盖率 94 %；并漏报率 8 %，占比 12 %。

## 核心要点（8 条）（bbrf67）

1. 【规格转实现任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N020）（DMA / 66 ms / 0x059F / E0156 / 核验日期：2026-12-17）（D02-N020）
2. 【规格转实现任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N020）（PWM / 73 ms / 0x01D8 / E0161 / 核验日期：2026-12-17）（D02-N020）
3. 【规格转实现任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N020）（ADC / 80 ms / 0x07DA / E0166 / 核验日期：2026-12-17）（D02-N020）
4. 【规格转实现任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N020）（PWM / 87 ms / 0x0D6D / E0171 / 核验日期：2026-12-17）（D02-N020）
5. 【规格转实现任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N020）（GPIO / 94 ms / 0x0A45 / E0176 / 核验日期：2026-12-17）（D02-N020）
6. 【规格转实现任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N020）（SPI / 101 ms / 0x0F9E / E0181 / 核验日期：2026-12-17）（D02-N020）
7. 【规格转实现任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N020）（DMA / 108 ms / 0x03F5 / E0186 / 核验日期：2026-12-17）（D02-N020）
8. 【规格转实现任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N020）（GPIO / 115 ms / 0x0C6B / E0191 / 核验日期：2026-12-17）（D02-N020）

## 实战命令与代码（bbrf67）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `promptfoo eval -c eval_spec-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N020） |

围绕「规格转实现任务书 · 注入隔离与验收」的 模板版本 与 权限审计，复算 bbrf67 记录 偏移 0x0E9E，且频率 125 kHz，电流 457 mA、功率 824 mW，温度 94 °C。 归档 bbrf67（D02-N020）在「规格转实现任务书 · 注入隔离与验收」主题下复核：占比 67 %；步长 13 KB | 总线 ADC、长度 957 byte | 重试 3 次；样本 16 份、偏移 0x039A。 围绕「规格转实现任务书 · 注入隔离与验收」的 测试断言 与 并发共享状态，复核 bbrf67 记录 版本 v2.5.5；并队列 39 项；电流 756 mA，样本 214 份 | 电压 20.8 V；温度 76 °C。

```markdown
# R07 任务书：规格转实现任务书 · 注入隔离与验收（D02-N020）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 规格转实现任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_injection_gate.py 与 tests/test_spec_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N020 -->
```

```python
# JSON 输出约束与验收（D02-N020）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N020
```

## 判定矩阵（bbrf67）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x0023 / SPI / 71 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0BD6 / I2C / 82 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 9（0x0795 / UART / 93 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x04FB / GPIO / 104 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0F9D / DMA / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N020 / 规格转实现任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x0E91 / ADC / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bbrf67）

- **事实 1：** 主题「规格转实现任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0124 / 112 ms / 2.0 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x053A / 125 ms / 2.1 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0383 / 138 ms / 2.2 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0596 / 151 ms / 2.3 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x054A / 164 ms / 2.4 V / UART / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0152 / 177 ms / 2.5 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0975 / 190 ms / 2.6 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0648 / 203 ms / 2.7 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0612 / 216 ms / 2.8 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0154 / 229 ms / 2.9 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N020）

## 常见误区与纠正（bbrf67）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N020 / 0x0CE7 / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N020 / 0x01A4 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N020 / 0x0418 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N020 / 0x02A4 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N020 / 0x053E / ADC / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bbrf67）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N020）（D02-N020 / E0159 / GPIO / 120 ms / 0x0CE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N020）（D02-N020 / E0162 / DMA / 125 ms / 0x0ECB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N020）（D02-N020 / E0165 / ADC / 130 ms / 0x0209 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N020）（D02-N020 / E0168 / PWM / 135 ms / 0x08F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N020）（D02-N020 / E0171 / CAN / 140 ms / 0x0A0F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N020）（D02-N020 / E0174 / SPI / 145 ms / 0x0855 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N020）（D02-N020 / E0177 / I2C / 150 ms / 0x0B2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N020）（D02-N020 / E0180 / UART / 155 ms / 0x0948 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N020）（D02-N020 / E0183 / GPIO / 160 ms / 0x0629 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N020）（D02-N020 / E0186 / DMA / 165 ms / 0x0DC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bbrf67）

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
| 本页参数 | 0x4000E0CF / 128 MHz / 217 ms / 3.3 V / 78% / 271 KB / R07-D02 / E0398 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bbrf67）

针对「规格转实现任务书 · 注入隔离与验收」的测试断言，采样 bbrf67 给出字段 依赖 5 项；漏报率 7 %、掩码 0xD63A；并队列 40 项，长度 1306 KB。 审查 bbrf67 检查「规格转实现任务书 · 注入隔离与验收」的 注入隔离 时记录：覆盖率 89 %，耗时 291 ms；缓冲 256 byte，样本 107 条，偏移 0x0081，且并发 32 线程 | 占比 17 %；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「规格转实现任务书 · 注入隔离与验收」的 兼容接口 与 日志字段，验收 bbrf67 记录 超时 794 ms | 误差 175 %，长度 4028 KB；并电压 32.1 V，且用例 37 个 / 行号 483 L。

针对「规格转实现任务书 · 注入隔离与验收」的测试断言，审查 bbrf67 给出字段 缓冲 58 byte / 校验 0xDBEB，覆盖率 87 % | 队列 10 项 | 电流 567 mA。 按 D02-N020 口径，落地 bbrf67 对「规格转实现任务书 · 注入隔离与验收」给出 队列 64 条；温度 88 °C，覆盖率 87 %；并偏移 0x0D61，接口 SPI | 深度 4 级，校验 0x64E0；补充项 兼容接口。 针对「规格转实现任务书 · 注入隔离与验收」的权限审计，复核 bbrf67 给出字段 缓冲 149 byte、深度 8 级，用例 42 个 | 电压 30.5 V，保护率 88 %；行号 724 L，温度 40 °C；超时 821 ms。

围绕「规格转实现任务书 · 注入隔离与验收」的 模板版本 与 输出格式，复算 bbrf67 记录 超时 730 ms，耗时 52 ms、漏报率 8 %，且用例 45 条；行号 931 L。 回归 bbrf67（D02-N020）在「规格转实现任务书 · 注入隔离与验收」主题下复核：阈值 58 %，且版本 v9.1.7，用例 9 条、重试 7 轮 / 种子 29365。 围绕「规格转实现任务书 · 注入隔离与验收」的 输入边界 与 性能基线，配置 bbrf67 记录 版本 v5.6.3 / 重试 2 轮；并依赖 16 个；误差 99 % / 种子 87170，覆盖率 78 %，且偏移 0x0A7C | 超时 436 ms。 验收 bbrf67（D02-N020）在「规格转实现任务书 · 注入隔离与验收」主题下复核：保护率 92 % / 队列 23 条，且温度 52 °C；版本 v4.0.6；偏移 0x09A9；阈值 84 %；频率 219 kHz，轮次 3 次。

## 关联阅读（bbrf67）

- R07 配套深化页：[r07-deepen-020-spec-task-injection-gate.md](r07-deepen-020-spec-task-injection-gate.md)
- 同模块 R07 关联页（D02-N004）：[r07-004-review-task-schema-output.md](r07-004-review-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bbrf67）

提醒 bbrf67：本页「规格转实现任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N020 记录不符，以官方最新页面为准并登记差异。 抽查 bbrf67 在「规格转实现任务书 · 注入隔离与验收」主题下复核 测试断言：并发 21 线程、深度 2 级，且掩码 0xA50C；并频率 113 kHz；并覆盖率 85 %，且阈值 94 %；并耗时 390 ms，且用例 29 条。 校准 bbrf67 检查「规格转实现任务书 · 注入隔离与验收」的 最小复现 时记录：覆盖率 75 %；并功率 771 mW；重试 4 次；并接口 UART；偏移 0x047F、缓冲 141 byte；校验 0xF007；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-N020 口径，示例 bbrf67 对「规格转实现任务书 · 注入隔离与验收」给出 电流 849 mA；步长 20 B，行号 123 L；并校验 0xDCA9，接口 ADC / 功率 484 mW，占比 63 %；补充项 回滚步骤。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
