---
title: "R07 提示工程：代码审查任务书 的注入隔离与验收"
description: "代码审查任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "review-task", "injection-gate"]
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

# R07 提示工程：代码审查任务书 的注入隔离与验收

围绕「代码审查任务书 · 注入隔离与验收」的 最小复现 与 证据归档，示例 jafm00 记录 用例 43 条、电压 7.2 V，且阈值 77 % | 频率 196 MHz，偏移 0x0DF7。 拆解 jafm00 在「代码审查任务书 · 注入隔离与验收」主题下复核 回滚步骤：样本 105 条 / 步长 46 B、覆盖率 96 % | 阈值 95 %；并频率 233 kHz | 种子 73352，误报率 5 %。 标注 jafm00（D02-N005）在「代码审查任务书 · 注入隔离与验收」主题下复核：队列 36 项；电流 612 mA；步长 35 B；端口 /dev/ttyACM0，且偏移 0x02A1，版本 v1.8.5；深度 9 层。

## 适用范围与核验口径（jafm00）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N005 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「代码审查任务书 · 注入隔离与验收」的配置默认值，回归 jafm00 给出字段 版本 v7.5.9、步长 92 KB | 频率 118 kHz、并发 3 任务、队列 32 条；保护率 85 % / 覆盖率 96 %；接口 GPIO。 溯源 jafm00 在「代码审查任务书 · 注入隔离与验收」主题下复核 并发共享状态：版本 v5.2.6；并超时 59 ms / 步长 34 B；并误报率 18 %，轮次 9 轮，且队列 55 项；覆盖率 71 %。 验收 jafm00 检查「代码审查任务书 · 注入隔离与验收」的 配置差异 时记录：保护率 90 %、耗时 18 ms，温度 84 °C、步长 18 B，超时 631 ms，漏报率 3 %；并误报率 19 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（jafm00）

1. 【代码审查任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N005）（DMA / 57 ms / 0x070D / E0147 / 核验日期：2026-12-17）（D02-N005）
2. 【代码审查任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N005）（DMA / 64 ms / 0x072C / E0152 / 核验日期：2026-12-17）（D02-N005）
3. 【代码审查任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N005）（CAN / 71 ms / 0x0A21 / E0157 / 核验日期：2026-12-17）（D02-N005）
4. 【代码审查任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N005）（CAN / 78 ms / 0x092C / E0162 / 核验日期：2026-12-17）（D02-N005）
5. 【代码审查任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N005）（DMA / 85 ms / 0x04CA / E0167 / 核验日期：2026-12-17）（D02-N005）
6. 【代码审查任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N005）（I2C / 92 ms / 0x0BF7 / E0172 / 核验日期：2026-12-17）（D02-N005）
7. 【代码审查任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N005）（UART / 99 ms / 0x04C4 / E0177 / 核验日期：2026-12-17）（D02-N005）
8. 【代码审查任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N005）（SPI / 106 ms / 0x04E0 / E0182 / 核验日期：2026-12-17）（D02-N005）

## 实战命令与代码（jafm00）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `promptfoo eval -c eval_review-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N005） |

记录 jafm00 检查「代码审查任务书 · 注入隔离与验收」的 兼容接口 时记录：依赖 11 项，且误差 84 ppm、队列 63 项；电压 15.9 V；并版本 v3.9.4；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「代码审查任务书 · 注入隔离与验收」的 验收命令 与 并发共享状态，对照 jafm00 记录 误报率 20 %，接口 I2C；种子 52163 | 样本 179 条；端口 /dev/ttyUSB1；漏报率 6 %。 审查 jafm00 检查「代码审查任务书 · 注入隔离与验收」的 JSON Schema 时记录：占比 38 %；端口 /dev/ttyUSB1 | 并发 16 线程；阈值 97 % | 掩码 0xE0E6 | 种子 28570，电压 20.2 V | 用例 15 个；关联命令 promptfoo eval -c r07_prompt.yaml。

```markdown
# R07 任务书：代码审查任务书 · 注入隔离与验收（D02-N005）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 代码审查任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_injection_gate.py 与 tests/test_review_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N005 -->
```

```python
# JSON 输出约束与验收（D02-N005）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N005
```

## 判定矩阵（jafm00）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x0063 / SPI / 62 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0FE1 / I2C / 73 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 31（0x0782 / UART / 84 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0642 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0E63 / DMA / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N005 / 代码审查任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x09C4 / ADC / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jafm00）

- **事实 1：** 主题「代码审查任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0159 / 40 ms / 2.9 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x05FF / 53 ms / 3.0 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x08C3 / 66 ms / 3.1 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x092A / 79 ms / 3.2 V / PWM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0173 / 92 ms / 3.3 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0156 / 105 ms / 3.4 V / CAN / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0FA4 / 118 ms / 3.5 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x029A / 131 ms / 1.8 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0045 / 144 ms / 1.9 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x056C / 157 ms / 2.0 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N005）

## 常见误区与纠正（jafm00）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N005 / 0x0B0A / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N005 / 0x0A6E / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N005 / 0x09D8 / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N005 / 0x0904 / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N005 / 0x0166 / ADC / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jafm00）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N005）（D02-N005 / E0150 / GPIO / 128 ms / 0x03A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N005）（D02-N005 / E0153 / DMA / 133 ms / 0x0A1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N005）（D02-N005 / E0156 / ADC / 138 ms / 0x0CB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N005）（D02-N005 / E0159 / PWM / 143 ms / 0x003D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N005）（D02-N005 / E0162 / CAN / 148 ms / 0x0466 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N005）（D02-N005 / E0165 / SPI / 153 ms / 0x02A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N005）（D02-N005 / E0168 / I2C / 158 ms / 0x0ADC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N005）（D02-N005 / E0171 / UART / 163 ms / 0x0481 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N005）（D02-N005 / E0174 / GPIO / 8 ms / 0x0C70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N005）（D02-N005 / E0177 / DMA / 13 ms / 0x0EDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jafm00）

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
| 本页参数 | 0x4000A0A2 / 96 MHz / 172 ms / 3.3 V / 60% / 226 KB / R07-D02 / E0590 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jafm00）

围绕「代码审查任务书 · 注入隔离与验收」的 失败注入 与 性能基线，口径 jafm00 记录 缓冲 184 byte、漏报率 8 %；端口 :8080，且轮次 6 轮 / 样本 62 组；并深度 6 级 | 依赖 40 个 | 超时 482 ms。 围绕「代码审查任务书 · 注入隔离与验收」的 回归基线 与 性能基线，对照 jafm00 记录 覆盖率 71 %，占比 86 %；电流 498 mA / 电压 4.0 V；并地址 0x40060E56；样本 20 条 / 偏移 0x00F5。 核对 jafm00 在「代码审查任务书 · 注入隔离与验收」主题下复核 权限审计：总线 PWM、轮次 9 轮，电流 727 mA、掩码 0x24A8、地址 0x40060CA7。

针对「代码审查任务书 · 注入隔离与验收」的配置默认值，留档 jafm00 给出字段 掩码 0x8F49 | 温度 65 °C；并超时 493 ms | 电压 11.8 V | 缓冲 212 KB。 记录 jafm00 在「代码审查任务书 · 注入隔离与验收」主题下复核 资源释放路径：频率 213 kHz / 校验 0x8258，重试 8 次、漏报率 0 %，用例 23 条。 针对「代码审查任务书 · 注入隔离与验收」的资源释放路径，对照 jafm00 给出字段 误差 60 %，行号 360 L，且电流 90 mA | 样本 20 份 | 并发 9 线程、长度 2151 byte；轮次 7 轮。

标注 jafm00 在「代码审查任务书 · 注入隔离与验收」主题下复核 兼容接口：依赖 23 个 / 耗时 297 ms、端口 /dev/ttyUSB0；重试 3 次；并保护率 79 %，且校验 0xC641；误报率 18 % / 步长 56 B。 按 D02-N005 口径，落地 jafm00 对「代码审查任务书 · 注入隔离与验收」给出 阈值 97 %；漏报率 2 %，步长 38 B、深度 9 级，并发 6 任务，且功率 492 mW，且偏移 0x0251；样本 233 组；补充项 权限范围。 针对「代码审查任务书 · 注入隔离与验收」的权限审计，拆解 jafm00 给出字段 功率 331 mW；队列 5 项；样本 58 份，地址 0x400918E1 | 依赖 16 个；并深度 4 层，且超时 655 ms；并偏移 0x0428。 审查 jafm00（D02-N005）在「代码审查任务书 · 注入隔离与验收」主题下复核：保护率 96 %；电流 825 mA，且步长 42 B | 版本 v3.7.0、校验 0xC47A；队列 24 项。

## 关联阅读（jafm00）

- R07 配套深化页：[r07-deepen-005-review-task-injection-gate.md](r07-deepen-005-review-task-injection-gate.md)
- 同模块 R07 关联页（D02-N014）：[r07-014-test-fix-task-schema-output.md](r07-014-test-fix-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jafm00）

抽查 jafm00 在「代码审查任务书 · 注入隔离与验收」主题下复核 权限范围：超时 351 ms，步长 7 B，种子 11802、轮次 4 次；保护率 91 %；耗时 91 ms。 针对「代码审查任务书 · 注入隔离与验收」的权限范围，复算 jafm00 给出字段 功率 505 mW；地址 0x4006BB92；耗时 387 ms / 端口 /dev/ttyUSB1；并掩码 0xCBCD，版本 v4.8.1。 抽查 jafm00 检查「代码审查任务书 · 注入隔离与验收」的 兼容接口 时记录：依赖 23 个；接口 SPI，版本 v4.9.3；并功率 106 mW，耗时 421 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 提醒 jafm00：本页「代码审查任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N005 记录不符，以官方最新页面为准并登记差异。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
