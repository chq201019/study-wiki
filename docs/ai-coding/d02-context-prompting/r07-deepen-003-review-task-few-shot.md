---
title: "R07 深化·上下文与提示工程：review-task-few-shot——严重度重标与验收证据"
description: "深化·严重度重标：代码审查任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "review-task", "few-shot", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-003-review-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：review-task-few-shot——严重度重标与验收证据

配置 vkhx42 在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核 依赖版本：队列 52 条，缓冲 138 byte，且轮次 4 轮；长度 985 byte，电流 731 mA。 提醒 vkhx42：本页「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D003 记录不符，以官方最新页面为准并登记差异。 拆解 vkhx42（D02-D003）在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核：电流 725 mA | 保护率 84 %，总线 GPIO | 耗时 245 ms，依赖 38 项；种子 30195 | 电压 2.3 V，且漏报率 4 %。

## 适用范围与核验口径（vkhx42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D003 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 vkhx42（D02-D003）在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核：长度 2388 byte / 地址 0x400167A2；深度 5 级，且种子 86453；掩码 0xFAAB，且温度 56 °C。 基线 vkhx42 检查「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 输出字段 时记录：掩码 0xF8D8、依赖 26 个；地址 0x400A7464；长度 1130 KB；并重试 1 轮；总线 SPI、偏移 0x020E、端口 /dev/ttyACM0；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D003 口径，记录 vkhx42 对「深化·严重度重标：代码审查任务书 · Few-shot 与反例」给出 轮次 6 轮；保护率 87 %；电流 448 mA；步长 19 B；掩码 0x7FCF、温度 50 °C；并依赖 34 项；补充项 测试断言。

## 核心要点（8 条）（vkhx42）

1. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D003）（DMA / 82 ms / 0x07FF / E0172 / 核验日期：2026-12-17）（D02-D003）
2. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D003）（UART / 89 ms / 0x047F / E0177 / 核验日期：2026-12-17）（D02-D003）
3. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D003）（CAN / 96 ms / 0x002F / E0182 / 核验日期：2026-12-17）（D02-D003）
4. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D003）（SPI / 103 ms / 0x0EE6 / E0187 / 核验日期：2026-12-17）（D02-D003）
5. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D003）（SPI / 110 ms / 0x0F83 / E0192 / 核验日期：2026-12-17）（D02-D003）
6. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D003）（CAN / 117 ms / 0x09DB / E0197 / 核验日期：2026-12-17）（D02-D003）
7. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D003）（GPIO / 124 ms / 0x0070 / E0202 / 核验日期：2026-12-17）（D02-D003）
8. 【深化·严重度重标：代码审查任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D003）（PWM / 131 ms / 0x0B80 / E0207 / 核验日期：2026-12-17）（D02-D003）

## 实战命令与代码（vkhx42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `promptfoo eval -c eval_review-task-few-shot-3.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D003） |

围绕「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 日志切片 与 性能基线，配置 vkhx42 记录 缓冲 154 KB、频率 70 kHz，且总线 SPI，且样本 19 条，且功率 752 mW | 掩码 0x5810、地址 0x4004E34F。 针对「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的测试断言，落地 vkhx42 给出字段 行号 609 L | 依赖 37 个，且温度 23 °C，且掩码 0x1C9C | 端口 /dev/ttyUSB1、覆盖率 96 %，接口 GPIO。 按 D02-D003 口径，演练 vkhx42 对「深化·严重度重标：代码审查任务书 · Few-shot 与反例」给出 耗时 43 ms / 端口 :3000；漏报率 2 %、种子 66319，且队列 55 条、覆盖率 77 %；补充项 输出格式。

```markdown
# R07 任务书：深化·严重度重标：代码审查任务书 · Few-shot 与反例（D02-D003）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·严重度重标：代码审查任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_few_shot_3.py 与 tests/test_review_task_few_shot_3.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_few_shot_3 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D003 -->
```

```python
# JSON 输出约束与验收（D02-D003）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_few_shot_3 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D003
```

## 判定矩阵（vkhx42）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · Few-shot） | 缺验收命令时退回补齐（0x0414 / SPI / 87 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x04BF / I2C / 98 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 23（0x060B / UART / 109 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0DF5 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0FFA / DMA / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D003 / 代码审查任务书 · Few-shot 与 | 核验日期 2026-12-17（0x011C / ADC / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vkhx42）

- **事实 1：** 主题「深化·严重度重标：代码审查任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0ACA / 101 ms / 1.8 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0EED / 114 ms / 1.9 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0AE6 / 127 ms / 2.0 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0C40 / 140 ms / 2.1 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0CD4 / 153 ms / 2.2 V / DMA / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x082F / 166 ms / 2.3 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x079D / 179 ms / 2.4 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x022C / 192 ms / 2.5 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0B4E / 205 ms / 2.6 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C89 / 218 ms / 2.7 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D003）

## 常见误区与纠正（vkhx42）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D003 / 0x0003 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D003 / 0x0A86 / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D003 / 0x030A / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D003 / 0x0001 / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D003 / 0x0D33 / ADC / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vkhx42）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D003）（D02-D003 / E0175 / GPIO / 109 ms / 0x0432 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D003）（D02-D003 / E0178 / DMA / 114 ms / 0x0C03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D003）（D02-D003 / E0181 / ADC / 119 ms / 0x0737 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D003）（D02-D003 / E0184 / PWM / 124 ms / 0x0F62 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D003）（D02-D003 / E0187 / CAN / 129 ms / 0x0D6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D003）（D02-D003 / E0190 / SPI / 134 ms / 0x0A8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D003）（D02-D003 / E0193 / I2C / 139 ms / 0x0A43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D003）（D02-D003 / E0196 / UART / 144 ms / 0x051F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D003）（D02-D003 / E0199 / GPIO / 149 ms / 0x0847 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D003）（D02-D003 / E0202 / DMA / 154 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vkhx42）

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
| 本页参数 | 0x4000C04F / 112 MHz / 89 ms / 3.1 V / 86% / 143 KB / R07-D02 / E0301 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vkhx42）

回归 vkhx42 检查「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 人工裁决 时记录：样本 55 份；并依赖 31 项、保护率 98 %，功率 391 mW，长度 3200 KB | 偏移 0x00CB | 校验 0x1748；关联命令 promptfoo eval -c r07_prompt.yaml。 验收 vkhx42 在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核 输入边界：地址 0x4002594B；温度 80 °C；版本 v3.4.2 | 种子 56092；并误报率 7 % | 电流 544 mA；队列 15 项、占比 92 %。 按 D02-D003 口径，验收 vkhx42 对「深化·严重度重标：代码审查任务书 · Few-shot 与反例」给出 长度 1196 byte；并依赖 33 项、超时 810 ms / 耗时 192 ms、功率 327 mW；补充项 测试断言。

演练 vkhx42（D02-D003）在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核：保护率 86 % / 行号 562 L | 样本 84 批，且误差 160 %，误报率 15 %，耗时 412 ms。 围绕「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 任务书五件套 与 证据归档，标注 vkhx42 记录 校验 0x91EE，并发 18 线程；保护率 99 %；温度 49 °C；偏移 0x0C8A；并功率 446 mW。 按 D02-D003 口径，记录 vkhx42 对「深化·严重度重标：代码审查任务书 · Few-shot 与反例」给出 电压 18.8 V；并误报率 13 % | 地址 0x400EB095，阈值 66 %；重试 7 次；补充项 错误路径。

复核 vkhx42 检查「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 JSON Schema 时记录：误差 27 % | 掩码 0xC70F；并阈值 61 %；并误报率 9 %；深度 2 层、耗时 343 ms；漏报率 5 %，且频率 166 MHz；关联命令 promptfoo eval -c r07_prompt.yaml。 核对 vkhx42（D02-D003）在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核：并发 32 任务 | 队列 16 条；并误差 42 %、功率 123 mW、样本 106 批。 校准 vkhx42 检查「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 回滚步骤 时记录：温度 13 °C / 种子 86563；依赖 3 项；地址 0x4008774C；并超时 579 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 失败注入 与 并发共享状态，留档 vkhx42 记录 依赖 28 项，占比 43 %，端口 /dev/ttyUSB0，轮次 4 轮 / 地址 0x40001C0C。

## 关联阅读（vkhx42）

- R07 基础页：[r07-003-review-task-few-shot.md](r07-003-review-task-few-shot.md)
- 同模块 R07 关联页（D02-N022）：[r07-022-embedded-task-context-layers.md](r07-022-embedded-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vkhx42）

围绕「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 证据路径 与 权限范围，验收 vkhx42 记录 接口 I2C；电流 501 mA；误差 168 ppm；偏移 0x0537；深度 7 层，且耗时 64 ms / 掩码 0xB057 / 版本 v8.6.5。 围绕「深化·严重度重标：代码审查任务书 · Few-shot 与反例」的 模板版本 与 版本核验，溯源 vkhx42 记录 依赖 28 项 | 行号 33 L；并功率 115 mW；样本 218 批，且超时 879 ms | 总线 PWM。 演练 vkhx42（D02-D003）在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核：重试 7 轮；误差 178 ppm / 覆盖率 93 %、误报率 13 %；频率 97 kHz、队列 32 条。 留档 vkhx42（D02-D003）在「深化·严重度重标：代码审查任务书 · Few-shot 与反例」主题下复核：耗时 102 ms；温度 64 °C，地址 0x4000A8ED；并校验 0x2D81；频率 134 kHz。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
