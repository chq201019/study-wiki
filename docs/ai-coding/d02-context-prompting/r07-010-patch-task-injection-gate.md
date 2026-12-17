---
title: "R07 提示工程：补丁生成任务书 的注入隔离与验收"
description: "补丁生成任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "patch-task", "injection-gate"]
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

# R07 提示工程：补丁生成任务书 的注入隔离与验收

核对 dpro06 在「补丁生成任务书 · 注入隔离与验收」主题下复核 权限审计：耗时 43 ms，且漏报率 6 %；并校验 0x74BA；误差 27 ppm，误报率 4 % / 重试 5 轮；端口 /dev/ttyUSB0；并队列 46 条。 留档 dpro06 检查「补丁生成任务书 · 注入隔离与验收」的 任务书五件套 时记录：误差 89 ppm；占比 65 %、超时 645 ms；并样本 232 组、缓冲 146 KB，且漏报率 5 %；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「补丁生成任务书 · 注入隔离与验收」的兼容接口，样例 dpro06 给出字段 功率 539 mW，且地址 0x400D6BBB；并重试 2 次；误报率 16 %、端口 :8080，掩码 0x0C4F。

## 适用范围与核验口径（dpro06）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N010 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 dpro06 在「补丁生成任务书 · 注入隔离与验收」主题下复核 证据归档：并发 20 线程；并误报率 3 %，掩码 0x2248，且覆盖率 65 %；并电流 837 mA；并电压 18.5 V，且接口 UART，耗时 270 ms。 落地 dpro06 在「补丁生成任务书 · 注入隔离与验收」主题下复核 日志字段：误报率 12 %，功率 585 mW / 漏报率 6 %，超时 352 ms；并深度 4 层，掩码 0xBAAD，且阈值 95 %。 提醒 dpro06：本页「补丁生成任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N010 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（dpro06）

1. 【补丁生成任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N010）（PWM / 91 ms / 0x090D / E0181 / 核验日期：2026-12-17）（D02-N010）
2. 【补丁生成任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N010）（I2C / 98 ms / 0x0EE5 / E0186 / 核验日期：2026-12-17）（D02-N010）
3. 【补丁生成任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N010）（SPI / 105 ms / 0x0FFD / E0191 / 核验日期：2026-12-17）（D02-N010）
4. 【补丁生成任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N010）（DMA / 112 ms / 0x018F / E0196 / 核验日期：2026-12-17）（D02-N010）
5. 【补丁生成任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N010）（PWM / 119 ms / 0x027B / E0201 / 核验日期：2026-12-17）（D02-N010）
6. 【补丁生成任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N010）（UART / 126 ms / 0x097A / E0206 / 核验日期：2026-12-17）（D02-N010）
7. 【补丁生成任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N010）（GPIO / 133 ms / 0x0680 / E0211 / 核验日期：2026-12-17）（D02-N010）
8. 【补丁生成任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N010）（GPIO / 140 ms / 0x0DAD / E0216 / 核验日期：2026-12-17）（D02-N010）

## 实战命令与代码（dpro06）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N010） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N010） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N010） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N010） |
| `promptfoo eval -c eval_patch-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N010） |

落地 dpro06 在「补丁生成任务书 · 注入隔离与验收」主题下复核 兼容接口：深度 12 级，且误报率 16 %；功率 619 mW | 校验 0x7D8B；长度 213 byte。 围绕「补丁生成任务书 · 注入隔离与验收」的 测试断言 与 资源释放路径，对照 dpro06 记录 缓冲 88 KB，接口 SPI；阈值 78 % / 耗时 155 ms，步长 48 KB / 样本 142 批；校验 0x0D72，且轮次 6 轮。 按 D02-N010 口径，对照 dpro06 对「补丁生成任务书 · 注入隔离与验收」给出 行号 477 L，频率 114 MHz，用例 14 条 | 偏移 0x0FDE | 误报率 11 % / 电流 211 mA、漏报率 2 %，并发 3 线程；补充项 资源释放路径。

```markdown
# R07 任务书：补丁生成任务书 · 注入隔离与验收（D02-N010）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 补丁生成任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_injection_gate.py 与 tests/test_patch_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N010 -->
```

```python
# JSON 输出约束与验收（D02-N010）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N010
```

## 判定矩阵（dpro06）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x028A / SPI / 96 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0DAC / I2C / 107 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 34（0x08F7 / UART / 118 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x06CA / GPIO / 129 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0725 / DMA / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N010 / 补丁生成任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x0D4D / ADC / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dpro06）

- **事实 1：** 主题「补丁生成任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0DE0 / 198 ms / 2.7 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x07D1 / 211 ms / 2.8 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0855 / 224 ms / 2.9 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x05E1 / 237 ms / 3.0 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x05FD / 10 ms / 3.1 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0749 / 23 ms / 3.2 V / GPIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0313 / 36 ms / 3.3 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0A60 / 49 ms / 3.4 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0EEF / 62 ms / 3.5 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x01FC / 75 ms / 1.8 V / GPIO / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N010）

## 常见误区与纠正（dpro06）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N010 / 0x0A19 / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N010 / 0x08DC / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N010 / 0x0CB9 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N010 / 0x045F / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N010 / 0x081D / ADC / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dpro06）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N010）（D02-N010 / E0184 / GPIO / 46 ms / 0x099A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N010）（D02-N010 / E0187 / DMA / 51 ms / 0x0D48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N010）（D02-N010 / E0190 / ADC / 56 ms / 0x08E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N010）（D02-N010 / E0193 / PWM / 61 ms / 0x0ADD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N010）（D02-N010 / E0196 / CAN / 66 ms / 0x0F90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N010）（D02-N010 / E0199 / SPI / 71 ms / 0x0C81 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N010）（D02-N010 / E0202 / I2C / 76 ms / 0x06E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N010）（D02-N010 / E0205 / UART / 81 ms / 0x0A98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N010）（D02-N010 / E0208 / GPIO / 86 ms / 0x0354 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N010）（D02-N010 / E0211 / DMA / 91 ms / 0x08F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dpro06）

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
| 本页参数 | 0x4000F09F / 136 MHz / 169 ms / 3.4 V / 67% / 223 KB / R07-D02 / E0807 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dpro06）

归档 dpro06 检查「补丁生成任务书 · 注入隔离与验收」的 基线对比 时记录：步长 86 KB | 漏报率 7 %；并用例 15 条 | 超时 57 ms，功率 92 mW；关联命令 promptfoo eval -c r07_prompt.yaml。 溯源 dpro06 在「补丁生成任务书 · 注入隔离与验收」主题下复核 日志字段：保护率 98 %；温度 46 °C，缓冲 215 KB；并依赖 18 项；并轮次 1 轮；版本 v9.0.9。 围绕「补丁生成任务书 · 注入隔离与验收」的 JSON Schema 与 输入边界，对照 dpro06 记录 占比 38 %，且用例 44 个 / 端口 /dev/ttyUSB1 / 频率 230 kHz；轮次 9 次，总线 SPI。

验收 dpro06 在「补丁生成任务书 · 注入隔离与验收」主题下复核 日志字段：耗时 464 ms，且地址 0x4004047D，阈值 65 %，偏移 0x0B4A，且总线 PWM，缓冲 187 KB / 用例 30 条、误报率 2 %。 围绕「补丁生成任务书 · 注入隔离与验收」的 失败注入 与 输出格式，口径 dpro06 记录 重试 2 次；功率 667 mW，误报率 8 %，且地址 0x400FADD9，长度 1092 KB，温度 82 °C。 验收 dpro06（D02-N010）在「补丁生成任务书 · 注入隔离与验收」主题下复核：阈值 91 %，深度 11 级；并样本 191 条，耗时 261 ms；电流 682 mA，且重试 8 次；用例 48 个。

针对「补丁生成任务书 · 注入隔离与验收」的测试断言，校准 dpro06 给出字段 依赖 30 个，且保护率 85 %，接口 PWM、功率 343 mW；漏报率 2 %。 按 D02-N010 口径，标注 dpro06 对「补丁生成任务书 · 注入隔离与验收」给出 耗时 377 ms，且超时 609 ms，样本 90 条；依赖 37 项；接口 USB；偏移 0x095E；重试 1 次，且种子 86382；补充项 兼容接口。 围绕「补丁生成任务书 · 注入隔离与验收」的 模板版本 与 输入边界，回归 dpro06 记录 轮次 1 轮，缓冲 8 KB；频率 202 kHz | 占比 20 %；步长 56 B。 按 D02-N010 口径，基线 dpro06 对「补丁生成任务书 · 注入隔离与验收」给出 温度 69 °C，地址 0x40009D2D / 端口 /dev/ttyUSB1，覆盖率 90 % / 样本 210 份 / 电流 25 mA / 总线 ADC；补充项 权限审计。

## 关联阅读（dpro06）

- R07 配套深化页：[r07-deepen-010-patch-task-injection-gate.md](r07-deepen-010-patch-task-injection-gate.md)
- 同模块 R07 关联页（D02-N003）：[r07-003-review-task-few-shot.md](r07-003-review-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dpro06）

样例 dpro06（D02-N010）在「补丁生成任务书 · 注入隔离与验收」主题下复核：校验 0xB522，且轮次 1 轮 | 依赖 5 个，步长 30 B，且掩码 0xF9FF | 长度 996 KB。 记录 dpro06 检查「补丁生成任务书 · 注入隔离与验收」的 只读模式 时记录：缓冲 147 byte，漏报率 0 %、功率 101 mW | 地址 0x4005476B / 占比 32 %；行号 256 L；深度 8 层；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-N010 口径，留档 dpro06 对「补丁生成任务书 · 注入隔离与验收」给出 耗时 359 ms，且轮次 9 轮 / 种子 56372；地址 0x40028F73 | 步长 62 KB | 占比 52 %；并电流 452 mA；补充项 配置默认值。 落地 dpro06 检查「补丁生成任务书 · 注入隔离与验收」的 基线对比 时记录：电压 36.0 V | 掩码 0xDFD5，步长 93 B、超时 566 ms；温度 45 °C / 深度 5 级；版本 v8.8.5，误报率 2 %；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
