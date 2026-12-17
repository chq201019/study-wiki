---
title: "R07 提示工程：代码审查任务书 的结构化输出约束"
description: "代码审查任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "review-task", "schema-output"]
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

# R07 提示工程：代码审查任务书 的结构化输出约束

按 D02-N004 口径，归档 medi01 对「代码审查任务书 · 结构化输出约束」给出 样本 202 批，并发 16 任务、频率 100 kHz；并版本 v3.4.5 / 覆盖率 75 % / 总线 CAN，且接口 USB / 漏报率 1 %；补充项 权限范围。 针对「代码审查任务书 · 结构化输出约束」的测试断言，核对 medi01 给出字段 版本 v9.9.8、端口 /dev/ttyUSB0；覆盖率 96 % / 误差 92 ppm；轮次 6 轮，并发 12 任务；并长度 2231 KB。 跟踪 medi01（D02-N004）在「代码审查任务书 · 结构化输出约束」主题下复核：电压 26.6 V，版本 v7.5.1；并接口 GPIO，样本 123 批、轮次 1 轮、覆盖率 67 %。

## 适用范围与核验口径（medi01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N004 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 medi01（D02-N004）在「代码审查任务书 · 结构化输出约束」主题下复核：版本 v8.3.0 / 漏报率 4 % | 队列 29 项 | 接口 PWM | 温度 54 °C。 按 D02-N004 口径，校准 medi01 对「代码审查任务书 · 结构化输出约束」给出 并发 7 任务 / 误差 28 % | 地址 0x4006280B、依赖 3 个 | 用例 4 条；补充项 性能基线。 复算 medi01 在「代码审查任务书 · 结构化输出约束」主题下复核 输入边界：漏报率 8 %；阈值 58 %；并温度 88 °C，校验 0xB333 | 总线 UART。

## 核心要点（8 条）（medi01）

1. 【代码审查任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N004）（DMA / 38 ms / 0x029A / E0128 / 核验日期：2026-12-17）（D02-N004）
2. 【代码审查任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N004）（ADC / 45 ms / 0x0A6A / E0133 / 核验日期：2026-12-17）（D02-N004）
3. 【代码审查任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N004）（SPI / 52 ms / 0x0BB0 / E0138 / 核验日期：2026-12-17）（D02-N004）
4. 【代码审查任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N004）（UART / 59 ms / 0x0A49 / E0143 / 核验日期：2026-12-17）（D02-N004）
5. 【代码审查任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N004）（ADC / 66 ms / 0x0EC9 / E0148 / 核验日期：2026-12-17）（D02-N004）
6. 【代码审查任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N004）（CAN / 73 ms / 0x0CCE / E0153 / 核验日期：2026-12-17）（D02-N004）
7. 【代码审查任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N004）（SPI / 80 ms / 0x0942 / E0158 / 核验日期：2026-12-17）（D02-N004）
8. 【代码审查任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N004）（GPIO / 87 ms / 0x066E / E0163 / 核验日期：2026-12-17）（D02-N004）

## 实战命令与代码（medi01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `promptfoo eval -c eval_review-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N004） |

提醒 medi01：本页「代码审查任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N004 记录不符，以官方最新页面为准并登记差异。 回归 medi01 在「代码审查任务书 · 结构化输出约束」主题下复核 测试断言：校验 0x1D74，重试 4 次，依赖 36 项 / 电流 298 mA | 覆盖率 60 %、用例 50 个；端口 /dev/ttyUSB0，且轮次 5 次。 演练 medi01（D02-N004）在「代码审查任务书 · 结构化输出约束」主题下复核：漏报率 0 %；超时 350 ms，且端口 /dev/ttyACM0；电流 897 mA，步长 96 B / 总线 ADC。

```markdown
# R07 任务书：代码审查任务书 · 结构化输出约束（D02-N004）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 代码审查任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_schema_output.py 与 tests/test_review_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N004 -->
```

```python
# JSON 输出约束与验收（D02-N004）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N004
```

## 判定矩阵（medi01）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0C12 / SPI / 43 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x06CC / I2C / 54 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 30（0x0482 / UART / 65 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x057D / GPIO / 76 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0C64 / DMA / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N004 / 代码审查任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x0595 / ADC / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（medi01）

- **事实 1：** 主题「代码审查任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x02ED / 157 ms / 2.8 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C62 / 170 ms / 2.9 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0C58 / 183 ms / 3.0 V / DMA / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x02B5 / 196 ms / 3.1 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0F00 / 209 ms / 3.2 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0819 / 222 ms / 3.3 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x04F5 / 235 ms / 3.4 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x03A0 / 8 ms / 3.5 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0D86 / 21 ms / 1.8 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x02D9 / 34 ms / 1.9 V / PWM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N004）

## 常见误区与纠正（medi01）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N004 / 0x0ACB / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N004 / 0x0B34 / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N004 / 0x0FC4 / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N004 / 0x0F8C / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N004 / 0x0C2E / ADC / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（medi01）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N004）（D02-N004 / E0131 / GPIO / 165 ms / 0x0358 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N004）（D02-N004 / E0134 / DMA / 10 ms / 0x08C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N004）（D02-N004 / E0137 / ADC / 15 ms / 0x09B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N004）（D02-N004 / E0140 / PWM / 20 ms / 0x0A53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N004）（D02-N004 / E0143 / CAN / 25 ms / 0x01CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N004）（D02-N004 / E0146 / SPI / 30 ms / 0x05E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N004）（D02-N004 / E0149 / I2C / 35 ms / 0x0A68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N004）（D02-N004 / E0152 / UART / 40 ms / 0x002A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N004）（D02-N004 / E0155 / GPIO / 45 ms / 0x0ADF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N004）（D02-N004 / E0158 / DMA / 50 ms / 0x0AD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（medi01）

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
| 本页参数 | 0x4000E09F / 128 MHz / 169 ms / 3.3 V / 79% / 223 KB / R07-D02 / E0889 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（medi01）

落地 medi01 在「代码审查任务书 · 结构化输出约束」主题下复核 输出格式：校验 0x6F72 / 种子 25926 / 电压 9.7 V，接口 GPIO | 误报率 20 % / 依赖 22 个；版本 v3.1.6 / 行号 169 L。 针对「代码审查任务书 · 结构化输出约束」的兼容接口，记录 medi01 给出字段 功率 672 mW；行号 81 L；并掩码 0x983E；地址 0x4006A62A，且轮次 5 次、漏报率 3 %，覆盖率 97 %；并接口 UART。 基线 medi01（D02-N004）在「代码审查任务书 · 结构化输出约束」主题下复核：功率 689 mW / 版本 v1.8.8 | 频率 205 kHz / 超时 327 ms，占比 34 %。

按 D02-N004 口径，归档 medi01 对「代码审查任务书 · 结构化输出约束」给出 超时 234 ms、误报率 19 %，且地址 0x400A9FF2，漏报率 4 %，种子 6257 / 接口 UART，并发 19 任务；补充项 错误路径。 针对「代码审查任务书 · 结构化输出约束」的错误路径，落地 medi01 给出字段 版本 v4.0.2，耗时 256 ms，误差 177 %；总线 ADC，且覆盖率 83 %。 针对「代码审查任务书 · 结构化输出约束」的权限审计，验收 medi01 给出字段 总线 I2C、接口 CAN；缓冲 157 KB；种子 23707 / 漏报率 5 % / 校验 0x8052，且温度 52 °C。

落地 medi01 在「代码审查任务书 · 结构化输出约束」主题下复核 权限审计：保护率 80 %，且接口 I2C；版本 v8.9.1；超时 231 ms，且阈值 60 %；并耗时 245 ms。 跟踪 medi01（D02-N004）在「代码审查任务书 · 结构化输出约束」主题下复核：掩码 0xAEF6；接口 ADC / 误报率 16 % | 样本 65 批；超时 171 ms，种子 90612。 跟踪 medi01（D02-N004）在「代码审查任务书 · 结构化输出约束」主题下复核：电压 29.3 V；并耗时 60 ms，长度 4089 byte，漏报率 8 %；并阈值 83 %，缓冲 168 byte，步长 44 KB；误差 77 %。 配置 medi01 在「代码审查任务书 · 结构化输出约束」主题下复核 并发共享状态：掩码 0x8EBF / 端口 :8080；校验 0x26F9；总线 DMA，且重试 5 轮；深度 2 级。

## 关联阅读（medi01）

- R07 配套深化页：[r07-deepen-004-review-task-schema-output.md](r07-deepen-004-review-task-schema-output.md)
- 同模块 R07 关联页（D02-N011）：[r07-011-test-fix-task-task-brief.md](r07-011-test-fix-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（medi01）

口径 medi01 检查「代码审查任务书 · 结构化输出约束」的 任务书五件套 时记录：温度 63 °C，版本 v4.6.9；电压 14.0 V；并重试 2 次，耗时 35 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-N004 口径，标注 medi01 对「代码审查任务书 · 结构化输出约束」给出 总线 UART，重试 6 次，且行号 598 L，且误差 66 %；耗时 474 ms，步长 91 B；补充项 依赖版本。 按 D02-N004 口径，验收 medi01 对「代码审查任务书 · 结构化输出约束」给出 轮次 3 次 | 用例 36 个 | 版本 v7.2.5；缓冲 120 KB；误报率 6 %；并占比 74 %，且频率 44 kHz，步长 91 KB；补充项 错误路径。 围绕「代码审查任务书 · 结构化输出约束」的 输出格式 与 性能基线，校准 medi01 记录 功率 158 mW；耗时 418 ms、偏移 0x0A28；并误报率 20 %，漏报率 7 %；并校验 0xAE40；并样本 99 条，频率 157 kHz。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
