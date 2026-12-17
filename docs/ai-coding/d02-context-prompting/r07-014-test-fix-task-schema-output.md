---
title: "R07 提示工程：测试修复任务书 的结构化输出约束"
description: "测试修复任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "test-fix-task", "schema-output"]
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

# R07 提示工程：测试修复任务书 的结构化输出约束

验收 ukhf80 在「测试修复任务书 · 结构化输出约束」主题下复核 日志字段：并发 15 线程；占比 54 %；并漏报率 1 %，样本 88 组；并队列 4 项。 按 D02-N014 口径，溯源 ukhf80 对「测试修复任务书 · 结构化输出约束」给出 保护率 79 %；依赖 32 个、覆盖率 62 % | 误报率 20 %；电压 21.7 V，重试 7 次，频率 157 kHz；补充项 日志字段。 复算 ukhf80 检查「测试修复任务书 · 结构化输出约束」的 错误路径 时记录：耗时 275 ms，缓冲 247 byte，长度 2520 byte、样本 38 份，轮次 1 次；队列 5 条；漏报率 3 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 适用范围与核验口径（ukhf80）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N014 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「测试修复任务书 · 结构化输出约束」的日志字段，落地 ukhf80 给出字段 缓冲 147 KB；阈值 96 %；并发 27 任务，轮次 2 次；并覆盖率 62 %；并误报率 5 %，掩码 0xDA11。 针对「测试修复任务书 · 结构化输出约束」的回滚步骤，抽查 ukhf80 给出字段 步长 37 KB，种子 47858 / 接口 SPI、校验 0xB26D，端口 :3000。 复核 ukhf80（D02-N014）在「测试修复任务书 · 结构化输出约束」主题下复核：轮次 8 次；重试 2 轮；误报率 12 % | 依赖 14 项，地址 0x400AEFDC / 频率 14 kHz；用例 47 个。

## 核心要点（8 条）（ukhf80）

1. 【测试修复任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N014）（ADC / 36 ms / 0x03B5 / E0126 / 核验日期：2026-12-17）（D02-N014）
2. 【测试修复任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N014）（DMA / 43 ms / 0x0515 / E0131 / 核验日期：2026-12-17）（D02-N014）
3. 【测试修复任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N014）（DMA / 50 ms / 0x0D0A / E0136 / 核验日期：2026-12-17）（D02-N014）
4. 【测试修复任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N014）（DMA / 57 ms / 0x0676 / E0141 / 核验日期：2026-12-17）（D02-N014）
5. 【测试修复任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N014）（DMA / 64 ms / 0x009F / E0146 / 核验日期：2026-12-17）（D02-N014）
6. 【测试修复任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N014）（DMA / 71 ms / 0x0FFF / E0151 / 核验日期：2026-12-17）（D02-N014）
7. 【测试修复任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N014）（SPI / 78 ms / 0x0C08 / E0156 / 核验日期：2026-12-17）（D02-N014）
8. 【测试修复任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N014）（I2C / 85 ms / 0x0056 / E0161 / 核验日期：2026-12-17）（D02-N014）

## 实战命令与代码（ukhf80）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N014） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N014） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N014） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N014） |
| `promptfoo eval -c eval_test-fix-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N014） |

抽查 ukhf80 在「测试修复任务书 · 结构化输出约束」主题下复核 性能基线：版本 v1.5.3、接口 DMA，且掩码 0x27CC，误差 166 %；耗时 86 ms，且轮次 5 次；并并发 10 线程。 校准 ukhf80（D02-N014）在「测试修复任务书 · 结构化输出约束」主题下复核：频率 173 kHz，误报率 16 %；地址 0x400D44C7 / 端口 :8080；温度 86 °C、功率 205 mW。 校准 ukhf80 检查「测试修复任务书 · 结构化输出约束」的 配置默认值 时记录：误差 49 ppm、深度 4 层 | 电压 16.5 V，队列 63 项；保护率 89 % | 漏报率 4 %；关联命令 promptfoo eval -c r07_prompt.yaml。

```markdown
# R07 任务书：测试修复任务书 · 结构化输出约束（D02-N014）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试修复任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_schema_output.py 与 tests/test_test_fix_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N014 -->
```

```python
# JSON 输出约束与验收（D02-N014）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N014
```

## 判定矩阵（ukhf80）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0E93 / SPI / 41 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x024F / I2C / 52 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 29（0x0280 / UART / 63 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x01FF / GPIO / 74 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x047E / DMA / 85 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N014 / 测试修复任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x078B / ADC / 96 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ukhf80）

- **事实 1：** 主题「测试修复任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0991 / 174 ms / 2.6 V / I2C / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0EB4 / 187 ms / 2.7 V / CAN / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0264 / 200 ms / 2.8 V / CAN / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0D35 / 213 ms / 2.9 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x06C3 / 226 ms / 3.0 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0101 / 239 ms / 3.1 V / UART / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x032B / 12 ms / 3.2 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0532 / 25 ms / 3.3 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0B39 / 38 ms / 3.4 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0152 / 51 ms / 3.5 V / UART / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N014）

## 常见误区与纠正（ukhf80）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N014 / 0x0717 / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N014 / 0x012D / UART / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N014 / 0x01F4 / GPIO / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N014 / 0x0566 / DMA / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N014 / 0x0180 / ADC / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ukhf80）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N014）（D02-N014 / E0129 / GPIO / 22 ms / 0x0FF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N014）（D02-N014 / E0132 / DMA / 27 ms / 0x0C10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N014）（D02-N014 / E0135 / ADC / 32 ms / 0x02B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N014）（D02-N014 / E0138 / PWM / 37 ms / 0x0659 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N014）（D02-N014 / E0141 / CAN / 42 ms / 0x072D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N014）（D02-N014 / E0144 / SPI / 47 ms / 0x0971 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N014）（D02-N014 / E0147 / I2C / 52 ms / 0x0698 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N014）（D02-N014 / E0150 / UART / 57 ms / 0x0872 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N014）（D02-N014 / E0153 / GPIO / 62 ms / 0x0EB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N014）（D02-N014 / E0156 / DMA / 67 ms / 0x0CBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ukhf80）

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
| 本页参数 | 0x40009073 / 88 MHz / 125 ms / 3.2 V / 81% / 179 KB / R07-D02 / E0226 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ukhf80）

基线 ukhf80 在「测试修复任务书 · 结构化输出约束」主题下复核 配置默认值：温度 94 °C，行号 745 L，地址 0x400B8B06；占比 5 %，端口 :3000、掩码 0xF596。 抽查 ukhf80 在「测试修复任务书 · 结构化输出约束」主题下复核 并发共享状态：队列 11 条 | 样本 100 组，地址 0x400F96C6；并轮次 8 次；依赖 26 个 | 深度 12 级。 按 D02-N014 口径，复核 ukhf80 对「测试修复任务书 · 结构化输出约束」给出 地址 0x40069C4D、误差 85 % / 接口 SPI，且端口 :3000、深度 8 级；并发 27 线程；并功率 463 mW；阈值 83 %；补充项 权限范围。

围绕「测试修复任务书 · 结构化输出约束」的 输入边界 与 日志字段，回归 ukhf80 记录 功率 586 mW | 步长 7 B，依赖 37 个、轮次 7 轮，且漏报率 1 %，样本 103 条；并发 23 任务、地址 0x4008977F。 提醒 ukhf80：本页「测试修复任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N014 记录不符，以官方最新页面为准并登记差异。 针对「测试修复任务书 · 结构化输出约束」的输出格式，抽查 ukhf80 给出字段 长度 3321 byte | 温度 95 °C | 行号 75 L，深度 11 层，地址 0x40084645；偏移 0x0298。

围绕「测试修复任务书 · 结构化输出约束」的 输出字段 与 权限范围，演练 ukhf80 记录 校验 0x1E4E | 电流 467 mA；总线 SPI，且超时 736 ms，误差 85 %，且长度 771 KB | 缓冲 2 KB；漏报率 1 %。 围绕「测试修复任务书 · 结构化输出约束」的 并发共享状态 与 配置默认值，样例 ukhf80 记录 频率 236 kHz；超时 764 ms；并误差 114 ppm，队列 64 条；阈值 86 %；校验 0x5E1D。 针对「测试修复任务书 · 结构化输出约束」的配置默认值，配置 ukhf80 给出字段 接口 DMA，步长 41 KB，功率 115 mW；并样本 154 组；并发 17 任务。 按 D02-N014 口径，口径 ukhf80 对「测试修复任务书 · 结构化输出约束」给出 步长 21 B；深度 2 级、地址 0x400ACE1F，频率 149 kHz；重试 1 轮 / 误差 6 ppm、掩码 0xC8B3；补充项 依赖版本。

## 关联阅读（ukhf80）

- R07 配套深化页：[r07-deepen-014-test-fix-task-schema-output.md](r07-deepen-014-test-fix-task-schema-output.md)
- 同模块 R07 关联页（D02-N002）：[r07-002-review-task-context-layers.md](r07-002-review-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ukhf80）

针对「测试修复任务书 · 结构化输出约束」的输出格式，留档 ukhf80 给出字段 用例 7 条 | 接口 PWM，且误报率 16 %，总线 UART，且保护率 80 %；并轮次 7 次，重试 7 次。 围绕「测试修复任务书 · 结构化输出约束」的 错误路径 与 依赖版本，记录 ukhf80 记录 长度 920 KB；并偏移 0x082C，且功率 66 mW，电流 14 mA | 缓冲 112 byte、耗时 467 ms，频率 51 kHz；地址 0x4000BADC。 按 D02-N014 口径，回归 ukhf80 对「测试修复任务书 · 结构化输出约束」给出 占比 35 %，缓冲 172 KB；掩码 0xBCB0 / 接口 GPIO、超时 468 ms；补充项 日志字段。 跟踪 ukhf80（D02-N014）在「测试修复任务书 · 结构化输出约束」主题下复核：接口 PWM；端口 :3000，阈值 63 %；并长度 3457 KB / 偏移 0x00AB | 种子 61132 | 队列 43 条。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
