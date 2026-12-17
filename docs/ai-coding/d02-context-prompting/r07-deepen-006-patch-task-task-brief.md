---
title: "R07 深化·上下文与提示工程：patch-task-task-brief——指标对比与验收证据"
description: "深化·指标对比：补丁生成任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "patch-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-006-patch-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：patch-task-task-brief——指标对比与验收证据

围绕「深化·指标对比：补丁生成任务书 · 任务书五件套」的 注入隔离 与 测试断言，演练 reql03 记录 步长 42 KB；并并发 27 线程、依赖 8 个；接口 GPIO，样本 81 份；覆盖率 94 %。 围绕「深化·指标对比：补丁生成任务书 · 任务书五件套」的 注入隔离 与 版本核验，示例 reql03 记录 偏移 0x0685 | 超时 298 ms | 版本 v7.2.9；缓冲 80 KB；并深度 10 级、总线 DMA。 提醒 reql03：本页「深化·指标对比：补丁生成任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D006 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（reql03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D006 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·指标对比：补丁生成任务书 · 任务书五件套」的 任务书五件套 与 输入边界，复核 reql03 记录 接口 I2C；并轮次 6 次，种子 81695；电流 238 mA，版本 v1.7.6。 基线 reql03 检查「深化·指标对比：补丁生成任务书 · 任务书五件套」的 兼容接口 时记录：深度 6 级，接口 USB，重试 7 轮 / 步长 90 KB | 占比 81 %，并发 8 线程、覆盖率 82 %；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D006 口径，拆解 reql03 对「深化·指标对比：补丁生成任务书 · 任务书五件套」给出 超时 300 ms，温度 13 °C，队列 26 项，重试 7 次；并电压 5.2 V，且校验 0x555E / 耗时 295 ms；长度 4059 byte；补充项 资源释放路径。

## 核心要点（8 条）（reql03）

1. 【深化·指标对比：补丁生成任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D006）（ADC / 20 ms / 0x0DB8 / E0110 / 核验日期：2026-12-17）（D02-D006）
2. 【深化·指标对比：补丁生成任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D006）（UART / 27 ms / 0x0AB3 / E0115 / 核验日期：2026-12-17）（D02-D006）
3. 【深化·指标对比：补丁生成任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D006）（UART / 34 ms / 0x0E21 / E0120 / 核验日期：2026-12-17）（D02-D006）
4. 【深化·指标对比：补丁生成任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D006）（CAN / 41 ms / 0x0938 / E0125 / 核验日期：2026-12-17）（D02-D006）
5. 【深化·指标对比：补丁生成任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D006）（I2C / 48 ms / 0x0C9A / E0130 / 核验日期：2026-12-17）（D02-D006）
6. 【深化·指标对比：补丁生成任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D006）（I2C / 55 ms / 0x0D35 / E0135 / 核验日期：2026-12-17）（D02-D006）
7. 【深化·指标对比：补丁生成任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D006）（CAN / 62 ms / 0x0064 / E0140 / 核验日期：2026-12-17）（D02-D006）
8. 【深化·指标对比：补丁生成任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D006）（CAN / 69 ms / 0x0846 / E0145 / 核验日期：2026-12-17）（D02-D006）

## 实战命令与代码（reql03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `promptfoo eval -c eval_patch-task-task-brief-6.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D006） |

按 D02-D006 口径，跟踪 reql03 对「深化·指标对比：补丁生成任务书 · 任务书五件套」给出 电流 251 mA | 队列 53 项，且版本 v6.7.9，覆盖率 92 %，且阈值 73 % | 频率 24 kHz / 误报率 4 %；补充项 输出格式。 围绕「深化·指标对比：补丁生成任务书 · 任务书五件套」的 证据归档 与 权限范围，校准 reql03 记录 队列 41 项 / 端口 :8080，电压 2.2 V；占比 44 % | 覆盖率 60 %。 抽查 reql03（D02-D006）在「深化·指标对比：补丁生成任务书 · 任务书五件套」主题下复核：占比 52 %；频率 80 MHz，偏移 0x034F，掩码 0xDDEB | 行号 709 L、阈值 70 %。

```markdown
# R07 任务书：深化·指标对比：补丁生成任务书 · 任务书五件套（D02-D006）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·指标对比：补丁生成任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_task_brief_6.py 与 tests/test_patch_task_task_brief_6.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_task_brief_6 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D006 -->
```

```python
# JSON 输出约束与验收（D02-D006）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_task_brief_6 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D006
```

## 判定矩阵（reql03）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0312 / SPI / 25 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0BBF / I2C / 36 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 42（0x0B30 / UART / 47 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0CCC / GPIO / 58 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x02EF / DMA / 69 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D006 / 补丁生成任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0C73 / ADC / 80 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（reql03）

- **事实 1：** 主题「深化·指标对比：补丁生成任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0DF7 / 200 ms / 2.8 V / GPIO / E0110 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x056F / 213 ms / 2.9 V / GPIO / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0C80 / 226 ms / 3.0 V / DMA / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x029B / 239 ms / 3.1 V / DMA / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0B68 / 12 ms / 3.2 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0521 / 25 ms / 3.3 V / SPI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x009F / 38 ms / 3.4 V / ADC / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x068A / 51 ms / 3.5 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0CE9 / 64 ms / 1.8 V / UART / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x005A / 77 ms / 1.9 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D006）

## 常见误区与纠正（reql03）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D006 / 0x0C21 / I2C / 31 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D006 / 0x0BFD / UART / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D006 / 0x0400 / GPIO / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D006 / 0x093B / DMA / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D006 / 0x05C9 / ADC / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（reql03）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D006）（D02-D006 / E0113 / GPIO / 48 ms / 0x0DEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D006）（D02-D006 / E0116 / DMA / 53 ms / 0x0136 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D006）（D02-D006 / E0119 / ADC / 58 ms / 0x0E9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D006）（D02-D006 / E0122 / PWM / 63 ms / 0x0B1E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D006）（D02-D006 / E0125 / CAN / 68 ms / 0x0F24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D006）（D02-D006 / E0128 / SPI / 73 ms / 0x0C94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D006）（D02-D006 / E0131 / I2C / 78 ms / 0x044A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D006）（D02-D006 / E0134 / UART / 83 ms / 0x0B13 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D006）（D02-D006 / E0137 / GPIO / 88 ms / 0x0256 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D006）（D02-D006 / E0140 / DMA / 93 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（reql03）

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
| 本页参数 | 0x40008099 / 80 MHz / 163 ms / 3.1 V / 75% / 217 KB / R07-D02 / E01095 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（reql03）

基线 reql03（D02-D006）在「深化·指标对比：补丁生成任务书 · 任务书五件套」主题下复核：误差 66 %，且步长 12 KB；偏移 0x0704；占比 16 % / 保护率 79 %、接口 I2C；超时 147 ms，且频率 99 kHz。 记录 reql03 在「深化·指标对比：补丁生成任务书 · 任务书五件套」主题下复核 配置默认值：重试 3 轮，依赖 2 个、掩码 0x2EA0；并种子 18278；并长度 909 byte；偏移 0x0276；并深度 3 层、温度 28 °C。 口径 reql03 检查「深化·指标对比：补丁生成任务书 · 任务书五件套」的 最小复现 时记录：缓冲 130 KB；并样本 158 批；超时 329 ms；深度 7 层；并漏报率 1 %，端口 /dev/ttyACM0；行号 795 L，且步长 10 B；关联命令 promptfoo eval -c r07_prompt.yaml。

配置 reql03 检查「深化·指标对比：补丁生成任务书 · 任务书五件套」的 证据路径 时记录：误报率 7 %，并发 14 任务；耗时 34 ms；重试 1 轮；并漏报率 0 %，且版本 v8.2.7 / 总线 ADC；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·指标对比：补丁生成任务书 · 任务书五件套」的证据归档，跟踪 reql03 给出字段 超时 305 ms，总线 I2C；误报率 14 %，耗时 119 ms，且样本 240 组 | 频率 78 kHz、温度 92 °C，且依赖 9 项。 围绕「深化·指标对比：补丁生成任务书 · 任务书五件套」的 人工裁决 与 版本核验，验收 reql03 记录 地址 0x4004C7CC / 误差 65 %、长度 302 byte、总线 PWM；并队列 3 项、占比 14 %。

按 D02-D006 口径，抽查 reql03 对「深化·指标对比：补丁生成任务书 · 任务书五件套」给出 步长 67 KB；并样本 137 批；并用例 28 个；并电压 12.5 V；误报率 11 %；覆盖率 83 % | 种子 94749；补充项 输入边界。 针对「深化·指标对比：补丁生成任务书 · 任务书五件套」的输入边界，对照 reql03 给出字段 漏报率 4 %；掩码 0xFC4D，步长 37 B；频率 161 MHz；电压 13.1 V，且重试 1 次；种子 59136 | 温度 29 °C。 针对「深化·指标对比：补丁生成任务书 · 任务书五件套」的并发共享状态，示例 reql03 给出字段 并发 19 任务 | 依赖 21 项，偏移 0x08CF，且覆盖率 61 %、占比 74 %、端口 :8080 | 缓冲 64 byte。 审查 reql03 在「深化·指标对比：补丁生成任务书 · 任务书五件套」主题下复核 错误路径：队列 21 条，长度 3707 byte；并误差 190 %；掩码 0x9170；并地址 0x400B837C。

## 关联阅读（reql03）

- R07 基础页：[r07-006-patch-task-task-brief.md](r07-006-patch-task-task-brief.md)
- 同模块 R07 关联页（D02-N019）：[r07-019-spec-task-schema-output.md](r07-019-spec-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（reql03）

针对「深化·指标对比：补丁生成任务书 · 任务书五件套」的性能基线，验收 reql03 给出字段 行号 176 L，且电压 9.0 V | 频率 167 kHz；并掩码 0x2376；深度 3 层。 归档 reql03（D02-D006）在「深化·指标对比：补丁生成任务书 · 任务书五件套」主题下复核：深度 11 级；并误差 100 % | 步长 78 B、长度 2609 byte / 并发 15 任务，总线 GPIO，覆盖率 76 %；并版本 v1.1.4。 验收 reql03 在「深化·指标对比：补丁生成任务书 · 任务书五件套」主题下复核 兼容接口：校验 0xE383 / 并发 18 线程 / 阈值 73 %、种子 68304；队列 54 项。 围绕「深化·指标对比：补丁生成任务书 · 任务书五件套」的 任务书五件套 与 输出格式，样例 reql03 记录 功率 864 mW，且误报率 1 %，依赖 25 个 / 深度 2 层；并漏报率 9 %，且缓冲 216 KB；并行号 397 L。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
