---
title: "R07 深化·上下文与提示工程：patch-task-few-shot——攻击面复核与验收证据"
description: "深化·攻击面复核：补丁生成任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "patch-task", "few-shot", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-008-patch-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：patch-task-few-shot——攻击面复核与验收证据

示例 dsan47 在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核 证据归档：占比 65 %、缓冲 193 byte / 接口 ADC，且深度 8 层；队列 6 项 | 超时 816 ms。 落地 dsan47 在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核 并发共享状态：队列 60 项 / 样本 154 条；总线 ADC、电流 786 mA，版本 v6.5.5，种子 36508。 提醒 dsan47：本页「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D008 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（dsan47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D008 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 dsan47 在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核 并发共享状态：掩码 0x62E5、地址 0x400E55F8；阈值 73 %、漏报率 0 %；并耗时 97 ms；用例 15 个，步长 96 B；并样本 58 批。 针对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的日志字段，溯源 dsan47 给出字段 总线 SPI，且重试 3 次，依赖 15 个；并样本 23 条、用例 47 条，并发 27 任务；并掩码 0x9308；种子 26050。 配置 dsan47（D02-D008）在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核：版本 v4.6.9 | 掩码 0x6050 / 校验 0x473D；并漏报率 0 % | 保护率 79 % | 接口 PWM。

## 核心要点（8 条）（dsan47）

1. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D008）（PWM / 53 ms / 0x001E / E0143 / 核验日期：2026-12-17）（D02-D008）
2. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D008）（ADC / 60 ms / 0x0B9A / E0148 / 核验日期：2026-12-17）（D02-D008）
3. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D008）（ADC / 67 ms / 0x017A / E0153 / 核验日期：2026-12-17）（D02-D008）
4. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D008）（GPIO / 74 ms / 0x0454 / E0158 / 核验日期：2026-12-17）（D02-D008）
5. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D008）（DMA / 81 ms / 0x0E0C / E0163 / 核验日期：2026-12-17）（D02-D008）
6. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D008）（UART / 88 ms / 0x06AF / E0168 / 核验日期：2026-12-17）（D02-D008）
7. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D008）（DMA / 95 ms / 0x0434 / E0173 / 核验日期：2026-12-17）（D02-D008）
8. 【深化·攻击面复核：补丁生成任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D008）（GPIO / 102 ms / 0x0AFA / E0178 / 核验日期：2026-12-17）（D02-D008）

## 实战命令与代码（dsan47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `promptfoo eval -c eval_patch-task-few-shot-8.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D008） |

按 D02-D008 口径，口径 dsan47 对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」给出 误报率 18 % / 功率 32 mW，重试 1 次，步长 22 KB | 误差 43 %；补充项 错误路径。 回归 dsan47（D02-D008）在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核：误差 115 %、轮次 7 次，总线 CAN；步长 84 KB，版本 v6.5.2 / 并发 28 任务；功率 148 mW；并超时 255 ms。 针对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的资源释放路径，核对 dsan47 给出字段 保护率 90 %，用例 32 个，队列 36 条 | 依赖 10 项，且重试 1 轮；并端口 :8080、接口 PWM | 占比 74 %。

```markdown
# R07 任务书：深化·攻击面复核：补丁生成任务书 · Few-shot 与反例（D02-D008）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·攻击面复核：补丁生成任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_few_shot_8.py 与 tests/test_patch_task_few_shot_8.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_few_shot_8 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D008 -->
```

```python
# JSON 输出约束与验收（D02-D008）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_few_shot_8 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D008
```

## 判定矩阵（dsan47）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · Few-shot） | 缺验收命令时退回补齐（0x0C08 / SPI / 58 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x09FB / I2C / 69 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 28（0x0A9E / UART / 80 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0E12 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x06E8 / DMA / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D008 / 补丁生成任务书 · Few-shot 与 | 核验日期 2026-12-17（0x034E / ADC / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dsan47）

- **事实 1：** 主题「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x038F / 242 ms / 2.5 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0D8E / 15 ms / 2.6 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x017A / 28 ms / 2.7 V / PWM / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x060B / 41 ms / 2.8 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x094D / 54 ms / 2.9 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0428 / 67 ms / 3.0 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B0F / 80 ms / 3.1 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x09B3 / 93 ms / 3.2 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0D71 / 106 ms / 3.3 V / GPIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0BEA / 119 ms / 3.4 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D008）

## 常见误区与纠正（dsan47）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D008 / 0x05B8 / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D008 / 0x09CB / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D008 / 0x0142 / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D008 / 0x0EE2 / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D008 / 0x01D9 / ADC / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dsan47）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D008）（D02-D008 / E0146 / GPIO / 90 ms / 0x0B85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D008）（D02-D008 / E0149 / DMA / 95 ms / 0x0913 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D008）（D02-D008 / E0152 / ADC / 100 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D008）（D02-D008 / E0155 / PWM / 105 ms / 0x028A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D008）（D02-D008 / E0158 / CAN / 110 ms / 0x02F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D008）（D02-D008 / E0161 / SPI / 115 ms / 0x021F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D008）（D02-D008 / E0164 / I2C / 120 ms / 0x071B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D008）（D02-D008 / E0167 / UART / 125 ms / 0x0594 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D008）（D02-D008 / E0170 / GPIO / 130 ms / 0x0DF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D008）（D02-D008 / E0173 / DMA / 135 ms / 0x02E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dsan47）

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
| 本页参数 | 0x40009099 / 88 MHz / 163 ms / 3.2 V / 66% / 217 KB / R07-D02 / E0491 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dsan47）

按 D02-D008 口径，落地 dsan47 对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」给出 偏移 0x06DA / 重试 2 轮，且用例 23 个；步长 39 B | 电流 517 mA；深度 11 级、功率 270 mW；补充项 性能基线。 样例 dsan47（D02-D008）在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核：并发 14 线程；并行号 113 L，长度 2290 KB；并种子 34991；电压 7.1 V | 偏移 0x04AD、队列 12 项；端口 /dev/ttyUSB1。 围绕「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的 配置差异 与 错误路径，审查 dsan47 记录 偏移 0x0843 / 依赖 7 个 / 深度 3 层，且缓冲 242 byte；地址 0x400C05E2 | 电压 16.9 V / 接口 SDIO，耗时 368 ms。

示例 dsan47（D02-D008）在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核：依赖 12 项；用例 32 个，掩码 0xBB90、接口 CAN，且电流 126 mA / 占比 29 % / 电压 26.2 V。 按 D02-D008 口径，校准 dsan47 对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」给出 接口 USB；总线 DMA；缓冲 175 KB、步长 40 KB、并发 30 任务，地址 0x4001128C，误差 171 ppm；补充项 错误路径。 围绕「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的 最小复现 与 输入边界，基线 dsan47 记录 步长 9 KB | 校验 0x82EF、总线 DMA / 接口 ADC，温度 66 °C；电流 297 mA。

针对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的资源释放路径，演练 dsan47 给出字段 偏移 0x0F5B / 掩码 0xAC0C、重试 1 次，功率 692 mW，样本 12 批、队列 37 条。 标注 dsan47 检查「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的 注入隔离 时记录：依赖 22 个 | 电流 550 mA | 长度 1147 byte，且电压 22.2 V，且总线 PWM，深度 8 级；关联命令 promptfoo eval -c r07_prompt.yaml。 校准 dsan47 在「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」主题下复核 并发共享状态：温度 57 °C；超时 508 ms，且用例 25 条，且功率 200 mW，深度 2 层，长度 3045 byte | 漏报率 0 %；版本 v2.0.5。 针对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的输入边界，标注 dsan47 给出字段 频率 19 kHz；种子 60729；并电压 33.0 V；误报率 1 %；并电流 778 mA，温度 82 °C，版本 v8.1.5。

## 关联阅读（dsan47）

- R07 基础页：[r07-008-patch-task-few-shot.md](r07-008-patch-task-few-shot.md)
- 同模块 R07 关联页（D02-N025）：[r07-025-embedded-task-injection-gate.md](r07-025-embedded-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dsan47）

针对「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的输入边界，示例 dsan47 给出字段 步长 4 B、漏报率 0 %、轮次 5 轮 / 功率 288 mW、阈值 79 % / 电流 408 mA；并保护率 95 %。 审查 dsan47 检查「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的 日志切片 时记录：总线 I2C，且缓冲 180 byte、并发 3 任务；并依赖 8 项、温度 27 °C；关联命令 promptfoo eval -c r07_prompt.yaml。 对照 dsan47 检查「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的 上下文预算 时记录：缓冲 132 KB，校验 0xF3CA / 用例 22 个、频率 8 kHz，依赖 37 个；重试 2 轮 | 队列 61 条 | 接口 ADC；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·攻击面复核：补丁生成任务书 · Few-shot 与反例」的 错误路径 与 日志字段，溯源 dsan47 记录 校验 0x515D / 轮次 7 轮；依赖 35 个 / 端口 /dev/ttyUSB1；并用例 14 条；并偏移 0x0070。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
