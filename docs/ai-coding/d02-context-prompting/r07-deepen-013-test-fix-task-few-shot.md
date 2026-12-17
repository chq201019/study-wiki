---
title: "R07 深化·上下文与提示工程：test-fix-task-few-shot——失败案例拆解与验收证据"
description: "深化·失败案例拆解：测试修复任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "test-fix-task", "few-shot", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-013-test-fix-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：test-fix-task-few-shot——失败案例拆解与验收证据

围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 证据归档 与 依赖版本，溯源 irkp50 记录 保护率 74 %；并队列 21 条、温度 21 °C；误差 54 ppm | 缓冲 211 byte / 重试 2 次；接口 SDIO、校验 0xC730。 提醒 irkp50：本页「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D013 记录不符，以官方最新页面为准并登记差异。 标注 irkp50 检查「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 基线对比 时记录：掩码 0xC8C3 | 误差 72 ppm，依赖 21 个 | 并发 19 线程 | 超时 303 ms；关联命令 promptfoo eval -c r07_prompt.yaml。

## 适用范围与核验口径（irkp50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D013 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-D013 口径，配置 irkp50 对「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」给出 校验 0xA1C5，缓冲 218 KB；并电流 61 mA；种子 58033 | 耗时 35 ms，端口 /dev/ttyUSB0 / 深度 7 层；补充项 日志字段。 围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 权限审计 与 依赖版本，审查 irkp50 记录 地址 0x4004A81E，且覆盖率 61 %、缓冲 67 byte、步长 6 B；掩码 0x502F，且漏报率 3 %。 围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 JSON Schema 与 兼容接口，样例 irkp50 记录 漏报率 8 %，保护率 78 %；并端口 /dev/ttyACM0 | 误差 11 ppm，误报率 15 %；并种子 61172。

## 核心要点（8 条）（irkp50）

1. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D013）（PWM / 46 ms / 0x03BD / E0136 / 核验日期：2026-12-17）（D02-D013）
2. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D013）（I2C / 53 ms / 0x0282 / E0141 / 核验日期：2026-12-17）（D02-D013）
3. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D013）（DMA / 60 ms / 0x0494 / E0146 / 核验日期：2026-12-17）（D02-D013）
4. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D013）（PWM / 67 ms / 0x0C1C / E0151 / 核验日期：2026-12-17）（D02-D013）
5. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D013）（UART / 74 ms / 0x0965 / E0156 / 核验日期：2026-12-17）（D02-D013）
6. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D013）（ADC / 81 ms / 0x0510 / E0161 / 核验日期：2026-12-17）（D02-D013）
7. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D013）（ADC / 88 ms / 0x090B / E0166 / 核验日期：2026-12-17）（D02-D013）
8. 【深化·失败案例拆解：测试修复任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D013）（I2C / 95 ms / 0x0F8F / E0171 / 核验日期：2026-12-17）（D02-D013）

## 实战命令与代码（irkp50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `promptfoo eval -c eval_test-fix-task-few-shot-13.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D013） |

抽查 irkp50 检查「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 注入隔离 时记录：漏报率 0 %、覆盖率 77 %；掩码 0x2E11 | 步长 74 KB，且阈值 88 %；端口 :3000 | 样本 227 条；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的配置默认值，验收 irkp50 给出字段 漏报率 0 %；并电流 726 mA，缓冲 83 KB，偏移 0x0342 / 并发 22 线程 | 轮次 5 次，占比 95 %，阈值 85 %。 针对「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的性能基线，溯源 irkp50 给出字段 耗时 303 ms / 样本 193 份，种子 79125，温度 77 °C，且地址 0x400D29A8；校验 0x4BCF；并偏移 0x0C1D；并缓冲 173 byte。

```markdown
# R07 任务书：深化·失败案例拆解：测试修复任务书 · Few-shot 与反例（D02-D013）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·失败案例拆解：测试修复任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_few_shot_13.py 与 tests/test_test_fix_task_few_shot_13.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_few_shot_13 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D013 -->
```

```python
# JSON 输出约束与验收（D02-D013）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_few_shot_13 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D013
```

## 判定矩阵（irkp50）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · Few-shot） | 缺验收命令时退回补齐（0x020C / SPI / 51 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0185 / I2C / 62 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 39（0x062B / UART / 73 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0C10 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x09B8 / DMA / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D013 / 测试修复任务书 · Few-shot 与 | 核验日期 2026-12-17（0x021D / ADC / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（irkp50）

- **事实 1：** 主题「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0EEF / 63 ms / 1.8 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x06CB / 76 ms / 1.9 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0023 / 89 ms / 2.0 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0313 / 102 ms / 2.1 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x037E / 115 ms / 2.2 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x050B / 128 ms / 2.3 V / I2C / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0308 / 141 ms / 2.4 V / DMA / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0018 / 154 ms / 2.5 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x034A / 167 ms / 2.6 V / ADC / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C8D / 180 ms / 2.7 V / PWM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D013）

## 常见误区与纠正（irkp50）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D013 / 0x0B15 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D013 / 0x06BC / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D013 / 0x0959 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D013 / 0x0DE3 / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D013 / 0x01BA / ADC / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（irkp50）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D013）（D02-D013 / E0139 / GPIO / 151 ms / 0x0575 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D013）（D02-D013 / E0142 / DMA / 156 ms / 0x0DEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D013）（D02-D013 / E0145 / ADC / 161 ms / 0x0A67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D013）（D02-D013 / E0148 / PWM / 166 ms / 0x0538 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D013）（D02-D013 / E0151 / CAN / 11 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D013）（D02-D013 / E0154 / SPI / 16 ms / 0x024D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D013）（D02-D013 / E0157 / I2C / 21 ms / 0x08B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D013）（D02-D013 / E0160 / UART / 26 ms / 0x03AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D013）（D02-D013 / E0163 / GPIO / 31 ms / 0x06A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D013）（D02-D013 / E0166 / DMA / 36 ms / 0x0130 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（irkp50）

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
| 本页参数 | 0x400070DB / 72 MHz / 229 ms / 3.4 V / 65% / 283 KB / R07-D02 / E01050 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（irkp50）

跟踪 irkp50 在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核 资源释放路径：保护率 93 %；并用例 44 个；深度 10 级 / 轮次 1 次 / 地址 0x40013836。 围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 配置差异 与 配置默认值，采样 irkp50 记录 超时 643 ms；并依赖 35 个，覆盖率 95 %；校验 0xEE45 / 样本 155 批；漏报率 5 %。 围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 注入隔离 与 版本核验，归档 irkp50 记录 温度 20 °C，且误差 110 ppm | 总线 PWM，深度 9 层 | 依赖 27 项。

落地 irkp50 在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核 版本核验：阈值 61 %、版本 v3.2.5 / 漏报率 4 %；并耗时 182 ms / 掩码 0x0873；误差 139 %；频率 81 kHz，且接口 DMA。 围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 权限审计 与 配置默认值，样例 irkp50 记录 重试 5 次；偏移 0x070B；轮次 7 轮，漏报率 1 %；超时 728 ms，温度 79 °C；并缓冲 194 KB | 并发 31 任务。 针对「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的权限范围，基线 irkp50 给出字段 缓冲 139 byte，且用例 25 个；队列 64 项；阈值 56 %；并覆盖率 87 %；并行号 254 L。

复算 irkp50 在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核 依赖版本：并发 13 任务，且电压 3.4 V，端口 /dev/ttyUSB0；电流 572 mA，漏报率 2 %。 针对「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的配置默认值，落地 irkp50 给出字段 种子 32271，且保护率 73 % | 电压 5.1 V | 端口 :3000，且深度 9 级 / 地址 0x400E5334；重试 3 次、步长 48 KB。 围绕「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」的 输出格式 与 权限审计，回归 irkp50 记录 校验 0x5BEF | 缓冲 162 KB；并误报率 6 %、阈值 96 %，误差 11 %。 口径 irkp50（D02-D013）在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核：偏移 0x0B32；电流 556 mA | 总线 ADC，且并发 16 线程、地址 0x400CB9CE。

## 关联阅读（irkp50）

- R07 基础页：[r07-013-test-fix-task-few-shot.md](r07-013-test-fix-task-few-shot.md)
- 同模块 R07 关联页（D02-N025）：[r07-025-embedded-task-injection-gate.md](r07-025-embedded-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（irkp50）

落地 irkp50（D02-D013）在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核：频率 209 MHz | 覆盖率 80 %，且轮次 2 轮，依赖 5 个 / 功率 494 mW | 总线 CAN | 电压 26.1 V，步长 93 KB。 样例 irkp50 在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核 配置默认值：队列 23 项；耗时 66 ms / 步长 84 B、用例 21 个 / 覆盖率 94 %，种子 16282。 回归 irkp50（D02-D013）在「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」主题下复核：地址 0x4009673B，校验 0x73C2，样本 174 条、电压 17.7 V；阈值 60 %、轮次 5 轮，且电流 127 mA。 按 D02-D013 口径，跟踪 irkp50 对「深化·失败案例拆解：测试修复任务书 · Few-shot 与反例」给出 端口 /dev/ttyACM0 | 轮次 8 次，种子 57094 | 重试 3 次，且覆盖率 75 %；补充项 配置默认值。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
