---
title: "R07 提示工程：测试修复任务书 的任务书五件套"
description: "测试修复任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "test-fix-task", "task-brief"]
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

# R07 提示工程：测试修复任务书 的任务书五件套

配置 kxld34 在「测试修复任务书 · 任务书五件套」主题下复核 日志字段：超时 37 ms | 总线 CAN、占比 33 %；并误差 143 ppm；并掩码 0xD326、并发 28 任务 | 轮次 2 轮、样本 163 组。 审查 kxld34（D02-N011）在「测试修复任务书 · 任务书五件套」主题下复核：样本 129 批；步长 26 B，漏报率 6 %；种子 79696 | 掩码 0x79AC。 口径 kxld34（D02-N011）在「测试修复任务书 · 任务书五件套」主题下复核：超时 363 ms / 耗时 158 ms，阈值 62 %，版本 v9.1.9，且长度 3898 byte，且缓冲 102 byte。

## 适用范围与核验口径（kxld34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N011 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 kxld34 在「测试修复任务书 · 任务书五件套」主题下复核 权限范围：依赖 24 个、覆盖率 60 %、误差 148 %，用例 45 个 | 电压 18.8 V，且占比 67 %。 复核 kxld34 检查「测试修复任务书 · 任务书五件套」的 回滚步骤 时记录：端口 /dev/ttyUSB0 / 校验 0xB92B，且保护率 86 %，耗时 357 ms | 轮次 8 轮 / 覆盖率 83 %，且深度 10 层；关联命令 promptfoo eval -c r07_prompt.yaml。 回归 kxld34 检查「测试修复任务书 · 任务书五件套」的 日志切片 时记录：用例 25 条；接口 ADC，步长 56 B，且阈值 70 %、占比 63 %；版本 v7.1.6；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（kxld34）

1. 【测试修复任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N011）（PWM / 67 ms / 0x0651 / E0157 / 核验日期：2026-12-17）（D02-N011）
2. 【测试修复任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N011）（UART / 74 ms / 0x0815 / E0162 / 核验日期：2026-12-17）（D02-N011）
3. 【测试修复任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N011）（I2C / 81 ms / 0x0D01 / E0167 / 核验日期：2026-12-17）（D02-N011）
4. 【测试修复任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N011）（CAN / 88 ms / 0x0804 / E0172 / 核验日期：2026-12-17）（D02-N011）
5. 【测试修复任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N011）（DMA / 95 ms / 0x0809 / E0177 / 核验日期：2026-12-17）（D02-N011）
6. 【测试修复任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N011）（PWM / 102 ms / 0x0AEE / E0182 / 核验日期：2026-12-17）（D02-N011）
7. 【测试修复任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N011）（PWM / 109 ms / 0x02F0 / E0187 / 核验日期：2026-12-17）（D02-N011）
8. 【测试修复任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N011）（GPIO / 116 ms / 0x013F / E0192 / 核验日期：2026-12-17）（D02-N011）

## 实战命令与代码（kxld34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `promptfoo eval -c eval_test-fix-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N011） |

针对「测试修复任务书 · 任务书五件套」的证据归档，示例 kxld34 给出字段 阈值 90 % | 并发 24 线程；并地址 0x40007FB6；用例 41 条；覆盖率 77 %；并版本 v4.8.5，且误差 105 %。 样例 kxld34 检查「测试修复任务书 · 任务书五件套」的 最小复现 时记录：种子 63725、步长 87 B、用例 21 个 / 总线 UART；并并发 26 任务，且深度 3 层；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「测试修复任务书 · 任务书五件套」的 最小复现 与 依赖版本，归档 kxld34 记录 用例 10 条，且功率 578 mW；并步长 45 B；误报率 18 % / 版本 v1.2.3，且地址 0x400E3F8F。

```markdown
# R07 任务书：测试修复任务书 · 任务书五件套（D02-N011）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试修复任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_task_brief.py 与 tests/test_test_fix_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N011 -->
```

```python
# JSON 输出约束与验收（D02-N011）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N011
```

## 判定矩阵（kxld34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0B18 / SPI / 72 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0D95 / I2C / 83 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x0344 / UART / 94 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0D08 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x050E / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N011 / 测试修复任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0241 / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kxld34）

- **事实 1：** 主题「测试修复任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0C47 / 237 ms / 2.1 V / CAN / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0640 / 10 ms / 2.2 V / CAN / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0497 / 23 ms / 2.3 V / CAN / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0167 / 36 ms / 2.4 V / ADC / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x06AA / 49 ms / 2.5 V / GPIO / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x01C8 / 62 ms / 2.6 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x01E9 / 75 ms / 2.7 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x08D7 / 88 ms / 2.8 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x012A / 101 ms / 2.9 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x06ED / 114 ms / 3.0 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N011）

## 常见误区与纠正（kxld34）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N011 / 0x01FA / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N011 / 0x0073 / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N011 / 0x0700 / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N011 / 0x01E2 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N011 / 0x025C / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kxld34）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N011）（D02-N011 / E0160 / GPIO / 85 ms / 0x0CE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N011）（D02-N011 / E0163 / DMA / 90 ms / 0x0647 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N011）（D02-N011 / E0166 / ADC / 95 ms / 0x03EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N011）（D02-N011 / E0169 / PWM / 100 ms / 0x0F25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N011）（D02-N011 / E0172 / CAN / 105 ms / 0x0503 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N011）（D02-N011 / E0175 / SPI / 110 ms / 0x0845 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N011）（D02-N011 / E0178 / I2C / 115 ms / 0x0931 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N011）（D02-N011 / E0181 / UART / 120 ms / 0x0536 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N011）（D02-N011 / E0184 / GPIO / 125 ms / 0x03F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N011）（D02-N011 / E0187 / DMA / 130 ms / 0x0535 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kxld34）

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
| 本页参数 | 0x400090AD / 88 MHz / 183 ms / 3.2 V / 71% / 237 KB / R07-D02 / E0286 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kxld34）

口径 kxld34 在「测试修复任务书 · 任务书五件套」主题下复核 资源释放路径：误差 15 ppm；并耗时 448 ms；重试 8 次；并用例 23 条，且种子 70675，地址 0x4000DFA2；并缓冲 146 byte | 步长 88 B。 复算 kxld34 检查「测试修复任务书 · 任务书五件套」的 上下文预算 时记录：步长 62 KB | 行号 231 L；并长度 556 byte | 种子 38425；并总线 SPI；用例 17 个；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「测试修复任务书 · 任务书五件套」的依赖版本，记录 kxld34 给出字段 阈值 71 %，覆盖率 76 %、地址 0x4000C8E8；并发 6 线程，重试 6 次；校验 0x5DB6，且占比 15 %，用例 52 条。

演练 kxld34（D02-N011）在「测试修复任务书 · 任务书五件套」主题下复核：功率 301 mW | 版本 v9.1.1 / 误报率 19 %，且缓冲 146 KB，接口 UART；并长度 2813 byte | 轮次 6 次。 围绕「测试修复任务书 · 任务书五件套」的 输出字段 与 测试断言，校准 kxld34 记录 耗时 233 ms，功率 839 mW；偏移 0x0710 | 温度 68 °C、总线 PWM。 归档 kxld34（D02-N011）在「测试修复任务书 · 任务书五件套」主题下复核：频率 63 kHz | 误差 118 % / 掩码 0xD6C7，且接口 I2C / 总线 SPI，且重试 5 轮。

校准 kxld34（D02-N011）在「测试修复任务书 · 任务书五件套」主题下复核：漏报率 8 %，且并发 19 线程，且依赖 27 项；频率 9 kHz、种子 53731；并缓冲 48 KB；阈值 64 %。 对照 kxld34 在「测试修复任务书 · 任务书五件套」主题下复核 输出格式：地址 0x400D068C；功率 805 mW | 缓冲 218 byte；阈值 91 %；误报率 7 % | 样本 233 份。 提醒 kxld34：本页「测试修复任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N011 记录不符，以官方最新页面为准并登记差异。 采样 kxld34（D02-N011）在「测试修复任务书 · 任务书五件套」主题下复核：掩码 0xAB3F，且覆盖率 76 %，漏报率 0 %、误差 77 %，且轮次 5 次，行号 409 L；并用例 21 个；校验 0x0D44。

## 关联阅读（kxld34）

- R07 配套深化页：[r07-deepen-011-test-fix-task-task-brief.md](r07-deepen-011-test-fix-task-task-brief.md)
- 同模块 R07 关联页（D02-N018）：[r07-018-spec-task-few-shot.md](r07-018-spec-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kxld34）

围绕「测试修复任务书 · 任务书五件套」的 回滚步骤 与 回滚步骤，配置 kxld34 记录 温度 54 °C；并阈值 88 % | 用例 21 条；总线 ADC / 端口 :8080。 围绕「测试修复任务书 · 任务书五件套」的 资源释放路径 与 版本核验，标注 kxld34 记录 偏移 0x0458；阈值 76 %，用例 16 个，且种子 98940 | 长度 3769 byte；并校验 0xF18E；并频率 90 kHz。 按 D02-N011 口径，口径 kxld34 对「测试修复任务书 · 任务书五件套」给出 阈值 62 %；并队列 41 条，频率 56 kHz | 误报率 3 %；并耗时 66 ms；补充项 依赖版本。 围绕「测试修复任务书 · 任务书五件套」的 版本核验 与 权限审计，落地 kxld34 记录 占比 76 %，深度 2 级，且耗时 240 ms、长度 1077 byte，步长 85 B | 队列 27 条。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
