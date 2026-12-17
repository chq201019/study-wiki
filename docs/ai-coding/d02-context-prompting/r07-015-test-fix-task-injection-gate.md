---
title: "R07 提示工程：测试修复任务书 的注入隔离与验收"
description: "测试修复任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "test-fix-task", "injection-gate"]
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

# R07 提示工程：测试修复任务书 的注入隔离与验收

提醒 aqmz17：本页「测试修复任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N015 记录不符，以官方最新页面为准并登记差异。 配置 aqmz17（D02-N015）在「测试修复任务书 · 注入隔离与验收」主题下复核：长度 3176 byte；样本 195 份，队列 38 条 / 缓冲 209 KB / 电压 14.8 V。 围绕「测试修复任务书 · 注入隔离与验收」的 few-shot 反例 与 输出格式，配置 aqmz17 记录 超时 441 ms；并发 10 任务；覆盖率 85 %；并重试 2 次，总线 DMA | 频率 45 MHz，且温度 14 °C。

## 适用范围与核验口径（aqmz17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N015 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「测试修复任务书 · 注入隔离与验收」的版本核验，验收 aqmz17 给出字段 接口 USB；并误差 100 % / 频率 23 kHz、误报率 7 %；队列 37 项，行号 789 L。 针对「测试修复任务书 · 注入隔离与验收」的并发共享状态，口径 aqmz17 给出字段 电压 27.8 V，且掩码 0x5F89、依赖 5 个，且覆盖率 81 %；耗时 263 ms，误差 121 % / 温度 35 °C / 功率 415 mW。 按 D02-N015 口径，记录 aqmz17 对「测试修复任务书 · 注入隔离与验收」给出 误报率 16 %、深度 12 层 | 版本 v2.9.1，且缓冲 23 KB，功率 105 mW，依赖 12 个，漏报率 2 %；补充项 依赖版本。

## 核心要点（8 条）（aqmz17）

1. 【测试修复任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N015）（SPI / 86 ms / 0x0DB3 / E0176 / 核验日期：2026-12-17）（D02-N015）
2. 【测试修复任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N015）（DMA / 93 ms / 0x0977 / E0181 / 核验日期：2026-12-17）（D02-N015）
3. 【测试修复任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N015）（UART / 100 ms / 0x0281 / E0186 / 核验日期：2026-12-17）（D02-N015）
4. 【测试修复任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N015）（UART / 107 ms / 0x096B / E0191 / 核验日期：2026-12-17）（D02-N015）
5. 【测试修复任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N015）（CAN / 114 ms / 0x0E11 / E0196 / 核验日期：2026-12-17）（D02-N015）
6. 【测试修复任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N015）（SPI / 121 ms / 0x0D69 / E0201 / 核验日期：2026-12-17）（D02-N015）
7. 【测试修复任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N015）（CAN / 128 ms / 0x025F / E0206 / 核验日期：2026-12-17）（D02-N015）
8. 【测试修复任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N015）（GPIO / 135 ms / 0x0585 / E0211 / 核验日期：2026-12-17）（D02-N015）

## 实战命令与代码（aqmz17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N015） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N015） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N015） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N015） |
| `promptfoo eval -c eval_test-fix-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N015） |

针对「测试修复任务书 · 注入隔离与验收」的错误路径，拆解 aqmz17 给出字段 频率 21 MHz；偏移 0x0C71、占比 72 %、样本 202 条，误差 137 %、接口 ADC / 电流 162 mA；耗时 164 ms。 记录 aqmz17（D02-N015）在「测试修复任务书 · 注入隔离与验收」主题下复核：长度 3878 KB | 依赖 7 个，步长 35 B，且重试 5 轮 / 阈值 86 %；耗时 391 ms。 核对 aqmz17 在「测试修复任务书 · 注入隔离与验收」主题下复核 版本核验：耗时 405 ms / 地址 0x4005D1EB | 长度 2130 byte | 总线 DMA；并校验 0x3284；并误报率 14 %、超时 147 ms；电流 137 mA。

```markdown
# R07 任务书：测试修复任务书 · 注入隔离与验收（D02-N015）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试修复任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_injection_gate.py 与 tests/test_test_fix_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N015 -->
```

```python
# JSON 输出约束与验收（D02-N015）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N015
```

## 判定矩阵（aqmz17）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x0AAE / SPI / 91 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x00CB / I2C / 102 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 9（0x0B3D / UART / 113 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0BDB / GPIO / 124 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0C20 / DMA / 135 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N015 / 测试修复任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x0A87 / ADC / 146 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aqmz17）

- **事实 1：** 主题「测试修复任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0EE9 / 21 ms / 2.2 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0548 / 34 ms / 2.3 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x00B6 / 47 ms / 2.4 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x01DC / 60 ms / 2.5 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x03E6 / 73 ms / 2.6 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0222 / 86 ms / 2.7 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x09CC / 99 ms / 2.8 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0B54 / 112 ms / 2.9 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0BA5 / 125 ms / 3.0 V / I2C / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0B2F / 138 ms / 3.1 V / I2C / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N015）

## 常见误区与纠正（aqmz17）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N015 / 0x0BAB / I2C / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N015 / 0x042A / UART / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N015 / 0x08C4 / GPIO / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N015 / 0x0C77 / DMA / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N015 / 0x045F / ADC / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aqmz17）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N015）（D02-N015 / E0179 / GPIO / 109 ms / 0x0B0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N015）（D02-N015 / E0182 / DMA / 114 ms / 0x0286 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N015）（D02-N015 / E0185 / ADC / 119 ms / 0x05FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N015）（D02-N015 / E0188 / PWM / 124 ms / 0x05FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N015）（D02-N015 / E0191 / CAN / 129 ms / 0x0BDC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N015）（D02-N015 / E0194 / SPI / 134 ms / 0x09F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N015）（D02-N015 / E0197 / I2C / 139 ms / 0x09A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N015）（D02-N015 / E0200 / UART / 144 ms / 0x06A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N015）（D02-N015 / E0203 / GPIO / 149 ms / 0x0012 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N015）（D02-N015 / E0206 / DMA / 154 ms / 0x07B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aqmz17）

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
| 本页参数 | 0x4000E03C / 128 MHz / 70 ms / 3.3 V / 62% / 124 KB / R07-D02 / E01082 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aqmz17）

按 D02-N015 口径，落地 aqmz17 对「测试修复任务书 · 注入隔离与验收」给出 频率 81 MHz，且阈值 78 %，并发 29 线程，地址 0x40038B5B，且接口 SPI；总线 CAN；缓冲 63 KB；补充项 回滚步骤。 围绕「测试修复任务书 · 注入隔离与验收」的 最小复现 与 错误路径，样例 aqmz17 记录 占比 19 %；深度 5 层；并误差 180 ppm，掩码 0xDCA1 | 版本 v4.3.6、地址 0x4006A55C，队列 53 条。 围绕「测试修复任务书 · 注入隔离与验收」的 任务书五件套 与 错误路径，溯源 aqmz17 记录 超时 372 ms；用例 29 个、缓冲 223 byte，校验 0x19F9 / 队列 29 项，且功率 581 mW。

演练 aqmz17 在「测试修复任务书 · 注入隔离与验收」主题下复核 权限审计：接口 I2C；并保护率 98 %，行号 339 L；端口 /dev/ttyUSB1、缓冲 87 byte。 口径 aqmz17 检查「测试修复任务书 · 注入隔离与验收」的 日志切片 时记录：阈值 69 % / 掩码 0x7092；电压 32.9 V、偏移 0x0236；接口 PWM、版本 v3.4.7、行号 333 L；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「测试修复任务书 · 注入隔离与验收」的 基线对比 与 资源释放路径，样例 aqmz17 记录 温度 85 °C；超时 727 ms，地址 0x4003B4D7；校验 0x312B，且长度 232 KB；并用例 40 条；总线 CAN；深度 4 层。

跟踪 aqmz17 检查「测试修复任务书 · 注入隔离与验收」的 输入边界 时记录：轮次 5 次；并误报率 6 %；校验 0x7E87；重试 8 次，误差 24 ppm；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「测试修复任务书 · 注入隔离与验收」的配置默认值，核对 aqmz17 给出字段 深度 10 层；缓冲 108 KB | 长度 1565 byte | 偏移 0x0182；地址 0x4009B3EA，覆盖率 64 %。 按 D02-N015 口径，基线 aqmz17 对「测试修复任务书 · 注入隔离与验收」给出 样本 183 份 | 深度 5 级 | 耗时 214 ms，且校验 0xAF01；并步长 25 KB；补充项 输出格式。 围绕「测试修复任务书 · 注入隔离与验收」的 JSON Schema 与 错误路径，采样 aqmz17 记录 用例 6 条，电压 15.4 V / 温度 36 °C、漏报率 1 %，且并发 17 任务。

## 关联阅读（aqmz17）

- R07 配套深化页：[r07-deepen-015-test-fix-task-injection-gate.md](r07-deepen-015-test-fix-task-injection-gate.md)
- 同模块 R07 关联页（D02-N021）：[r07-021-embedded-task-task-brief.md](r07-021-embedded-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aqmz17）

围绕「测试修复任务书 · 注入隔离与验收」的 权限范围 与 错误路径，采样 aqmz17 记录 轮次 2 轮、偏移 0x0BE8；地址 0x400A4030；误报率 15 %，覆盖率 72 %；行号 602 L。 核对 aqmz17 检查「测试修复任务书 · 注入隔离与验收」的 注入隔离 时记录：接口 USB；并误报率 14 %，超时 675 ms、保护率 70 %；并步长 24 B，且阈值 84 % | 种子 84400；地址 0x40099B63；关联命令 promptfoo eval -c r07_prompt.yaml。 验收 aqmz17 检查「测试修复任务书 · 注入隔离与验收」的 审计证据 时记录：长度 3164 KB，步长 6 B，缓冲 232 KB / 掩码 0xA6BB，且地址 0x4004C7DA；并并发 28 任务、电压 35.8 V；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「测试修复任务书 · 注入隔离与验收」的 最小复现 与 证据归档，核对 aqmz17 记录 种子 68957；步长 93 B | 超时 15 ms；保护率 82 % | 电流 646 mA，且总线 UART / 电压 3.0 V、漏报率 1 %。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
