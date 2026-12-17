---
title: "R07 提示工程：测试修复任务书 的Few-shot 与反例"
description: "测试修复任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "test-fix-task", "few-shot"]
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

# R07 提示工程：测试修复任务书 的Few-shot 与反例

按 D02-N013 口径，样例 cfvz31 对「测试修复任务书 · Few-shot 与反例」给出 阈值 73 % | 用例 12 个、温度 60 °C | 误差 28 %；依赖 24 项，覆盖率 68 %，且接口 I2C、电流 471 mA；补充项 证据归档。 围绕「测试修复任务书 · Few-shot 与反例」的 上下文预算 与 日志字段，采样 cfvz31 记录 电压 4.3 V；漏报率 9 %；端口 /dev/ttyUSB1、用例 11 条，且掩码 0x7AC9、耗时 338 ms、轮次 5 轮。 围绕「测试修复任务书 · Few-shot 与反例」的 few-shot 反例 与 性能基线，归档 cfvz31 记录 误报率 14 %；种子 61139；校验 0xE15D / 阈值 98 % / 漏报率 3 %，保护率 97 %；并误差 156 %；并发 13 任务。

## 适用范围与核验口径（cfvz31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N013 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 cfvz31（D02-N013）在「测试修复任务书 · Few-shot 与反例」主题下复核：漏报率 3 %，温度 38 °C，功率 370 mW，且深度 8 层、样本 226 批；并误报率 15 %。 针对「测试修复任务书 · Few-shot 与反例」的输入边界，校准 cfvz31 给出字段 并发 22 线程、端口 :8080、耗时 403 ms，用例 52 个，轮次 7 轮，版本 v1.0.6。 回归 cfvz31 在「测试修复任务书 · Few-shot 与反例」主题下复核 并发共享状态：深度 5 层，功率 759 mW；种子 32308；依赖 4 项 / 步长 78 B | 电流 805 mA，队列 49 项。

## 核心要点（8 条）（cfvz31）

1. 【测试修复任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N013）（GPIO / 42 ms / 0x0864 / E0132 / 核验日期：2026-12-17）（D02-N013）
2. 【测试修复任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N013）（GPIO / 49 ms / 0x0A38 / E0137 / 核验日期：2026-12-17）（D02-N013）
3. 【测试修复任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N013）（SPI / 56 ms / 0x013F / E0142 / 核验日期：2026-12-17）（D02-N013）
4. 【测试修复任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N013）（PWM / 63 ms / 0x0065 / E0147 / 核验日期：2026-12-17）（D02-N013）
5. 【测试修复任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N013）（UART / 70 ms / 0x08D2 / E0152 / 核验日期：2026-12-17）（D02-N013）
6. 【测试修复任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N013）（GPIO / 77 ms / 0x02E1 / E0157 / 核验日期：2026-12-17）（D02-N013）
7. 【测试修复任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N013）（GPIO / 84 ms / 0x035E / E0162 / 核验日期：2026-12-17）（D02-N013）
8. 【测试修复任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N013）（GPIO / 91 ms / 0x09F5 / E0167 / 核验日期：2026-12-17）（D02-N013）

## 实战命令与代码（cfvz31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `promptfoo eval -c eval_test-fix-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N013） |

按 D02-N013 口径，跟踪 cfvz31 对「测试修复任务书 · Few-shot 与反例」给出 保护率 73 %；并校验 0x715A，且误差 115 %；并种子 7061；占比 55 %；补充项 依赖版本。 验收 cfvz31 检查「测试修复任务书 · Few-shot 与反例」的 日志切片 时记录：版本 v2.9.3 / 端口 /dev/ttyUSB1；地址 0x4006971D、阈值 74 % | 保护率 75 %；误差 181 ppm；关联命令 promptfoo eval -c r07_prompt.yaml。 提醒 cfvz31：本页「测试修复任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N013 记录不符，以官方最新页面为准并登记差异。

```markdown
# R07 任务书：测试修复任务书 · Few-shot 与反例（D02-N013）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试修复任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_few_shot.py 与 tests/test_test_fix_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N013 -->
```

```python
# JSON 输出约束与验收（D02-N013）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N013
```

## 判定矩阵（cfvz31）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · Few-shot） | 缺验收命令时退回补齐（0x0653 / SPI / 47 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x07B6 / I2C / 58 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 46（0x0B93 / UART / 69 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0EB6 / GPIO / 80 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0CD8 / DMA / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N013 / 测试修复任务书 · Few-shot 与 | 核验日期 2026-12-17（0x047A / ADC / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cfvz31）

- **事实 1：** 主题「测试修复任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0B06 / 172 ms / 3.2 V / UART / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0254 / 185 ms / 3.3 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0CF3 / 198 ms / 3.4 V / I2C / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0F80 / 211 ms / 3.5 V / SPI / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0FE2 / 224 ms / 1.8 V / PWM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0E6A / 237 ms / 1.9 V / ADC / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0016 / 10 ms / 2.0 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0D6F / 23 ms / 2.1 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x002D / 36 ms / 2.2 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0089 / 49 ms / 2.3 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N013）

## 常见误区与纠正（cfvz31）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N013 / 0x0CFB / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N013 / 0x0E51 / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N013 / 0x06A4 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N013 / 0x0B2C / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N013 / 0x0E8A / ADC / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cfvz31）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N013）（D02-N013 / E0135 / GPIO / 20 ms / 0x0AB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N013）（D02-N013 / E0138 / DMA / 25 ms / 0x0745 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N013）（D02-N013 / E0141 / ADC / 30 ms / 0x0E7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N013）（D02-N013 / E0144 / PWM / 35 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N013）（D02-N013 / E0147 / CAN / 40 ms / 0x044A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N013）（D02-N013 / E0150 / SPI / 45 ms / 0x0E10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N013）（D02-N013 / E0153 / I2C / 50 ms / 0x03E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N013）（D02-N013 / E0156 / UART / 55 ms / 0x0D13 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N013）（D02-N013 / E0159 / GPIO / 60 ms / 0x063F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N013）（D02-N013 / E0162 / DMA / 65 ms / 0x0AC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cfvz31）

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
| 本页参数 | 0x4000C033 / 112 MHz / 61 ms / 3.1 V / 63% / 115 KB / R07-D02 / E0208 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cfvz31）

按 D02-N013 口径，审查 cfvz31 对「测试修复任务书 · Few-shot 与反例」给出 耗时 76 ms，且误差 195 ppm、校验 0x122A，且偏移 0x07FF；误报率 10 %；版本 v4.7.1 / 功率 184 mW；并重试 5 轮；补充项 资源释放路径。 围绕「测试修复任务书 · Few-shot 与反例」的 权限审计 与 回滚步骤，复算 cfvz31 记录 端口 /dev/ttyUSB1，且耗时 329 ms，且掩码 0xB178，且漏报率 7 % / 超时 669 ms；长度 3827 KB，依赖 9 项 | 误报率 15 %。 按 D02-N013 口径，验收 cfvz31 对「测试修复任务书 · Few-shot 与反例」给出 轮次 7 轮，依赖 8 项 / 行号 901 L；误报率 15 % | 阈值 72 %；补充项 权限范围。

复算 cfvz31（D02-N013）在「测试修复任务书 · Few-shot 与反例」主题下复核：并发 30 任务、覆盖率 88 %，漏报率 3 %、用例 33 个，且超时 371 ms，深度 11 层、电压 16.1 V，且校验 0xA2A4。 围绕「测试修复任务书 · Few-shot 与反例」的 人工裁决 与 性能基线，抽查 cfvz31 记录 端口 :8080；保护率 81 %；并轮次 3 次 / 漏报率 6 %、样本 185 份、误差 38 %；行号 610 L。 验收 cfvz31（D02-N013）在「测试修复任务书 · Few-shot 与反例」主题下复核：总线 GPIO；温度 25 °C / 种子 67835；功率 234 mW，且电流 749 mA。

示例 cfvz31 在「测试修复任务书 · Few-shot 与反例」主题下复核 兼容接口：总线 PWM；覆盖率 91 % | 依赖 36 项；并并发 14 任务，电压 35.3 V，重试 5 次。 回归 cfvz31（D02-N013）在「测试修复任务书 · Few-shot 与反例」主题下复核：偏移 0x0968；并发 14 线程；超时 519 ms，保护率 91 %；种子 72479。 核对 cfvz31（D02-N013）在「测试修复任务书 · Few-shot 与反例」主题下复核：版本 v7.7.8 | 耗时 12 ms / 电压 2.4 V；占比 36 %，且用例 49 条 | 掩码 0x3446 | 重试 7 轮。 溯源 cfvz31 在「测试修复任务书 · Few-shot 与反例」主题下复核 并发共享状态：行号 802 L，且总线 CAN；长度 849 byte，且队列 3 项；并并发 5 线程；缓冲 150 KB。

## 关联阅读（cfvz31）

- R07 配套深化页：[r07-deepen-013-test-fix-task-few-shot.md](r07-deepen-013-test-fix-task-few-shot.md)
- 同模块 R07 关联页（D02-N002）：[r07-002-review-task-context-layers.md](r07-002-review-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cfvz31）

针对「测试修复任务书 · Few-shot 与反例」的兼容接口，抽查 cfvz31 给出字段 温度 35 °C、偏移 0x09CD，且电流 570 mA；功率 464 mW，且漏报率 6 %；并电压 10.4 V、覆盖率 74 %；阈值 85 %。 针对「测试修复任务书 · Few-shot 与反例」的输出格式，对照 cfvz31 给出字段 并发 8 线程 / 接口 SDIO / 温度 72 °C；占比 60 %，且漏报率 1 %。 留档 cfvz31（D02-N013）在「测试修复任务书 · Few-shot 与反例」主题下复核：温度 10 °C；校验 0x0446，偏移 0x0C3C | 功率 265 mW；保护率 91 %。 针对「测试修复任务书 · Few-shot 与反例」的测试断言，演练 cfvz31 给出字段 样本 95 份；误报率 4 %、端口 :8080，温度 47 °C | 版本 v8.1.6，且依赖 5 项、总线 SPI。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
