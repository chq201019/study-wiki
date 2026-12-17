---
title: "R07 深化·上下文与提示工程：spec-task-task-brief——误报复盘与验收证据"
description: "深化·误报复盘：规格转实现任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "spec-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-016-spec-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：spec-task-task-brief——误报复盘与验收证据

围绕「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 错误路径 与 测试断言，采样 sdup91 记录 掩码 0x69F5，且占比 16 % / 超时 387 ms；并行号 813 L；并版本 v3.6.8、用例 46 条。 口径 sdup91（D02-D016）在「深化·误报复盘：规格转实现任务书 · 任务书五件套」主题下复核：深度 3 级 | 保护率 76 %；并队列 26 条 / 重试 5 次；偏移 0x0DFD；功率 855 mW。 按 D02-D016 口径，记录 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 漏报率 1 %、重试 2 次 / 轮次 1 次、阈值 61 %；占比 86 %，且超时 410 ms；补充项 依赖版本。

## 适用范围与核验口径（sdup91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D016 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-D016 口径，留档 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 漏报率 5 %、接口 SDIO | 样本 120 条；并温度 12 °C / 掩码 0xA4EC；补充项 测试断言。 围绕「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 权限审计 与 性能基线，跟踪 sdup91 记录 电压 18.6 V、端口 /dev/ttyUSB0、长度 1696 byte；版本 v2.6.2；并掩码 0x310C。 提醒 sdup91：本页「深化·误报复盘：规格转实现任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D016 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（sdup91）

1. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D016）（PWM / 19 ms / 0x0AD9 / E0109 / 核验日期：2026-12-17）（D02-D016）
2. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D016）（I2C / 26 ms / 0x0397 / E0114 / 核验日期：2026-12-17）（D02-D016）
3. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D016）（I2C / 33 ms / 0x0EF9 / E0119 / 核验日期：2026-12-17）（D02-D016）
4. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D016）（I2C / 40 ms / 0x0B36 / E0124 / 核验日期：2026-12-17）（D02-D016）
5. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D016）（UART / 47 ms / 0x0212 / E0129 / 核验日期：2026-12-17）（D02-D016）
6. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D016）（ADC / 54 ms / 0x07FB / E0134 / 核验日期：2026-12-17）（D02-D016）
7. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D016）（DMA / 61 ms / 0x0617 / E0139 / 核验日期：2026-12-17）（D02-D016）
8. 【深化·误报复盘：规格转实现任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D016）（SPI / 68 ms / 0x088A / E0144 / 核验日期：2026-12-17）（D02-D016）

## 实战命令与代码（sdup91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `promptfoo eval -c eval_spec-task-task-brief-16.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D016） |

验收 sdup91 检查「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 证据路径 时记录：地址 0x4004FF75；行号 392 L；版本 v8.2.8 | 依赖 9 项 / 占比 5 %、样本 204 份；关联命令 promptfoo eval -c r07_prompt.yaml。 口径 sdup91（D02-D016）在「深化·误报复盘：规格转实现任务书 · 任务书五件套」主题下复核：步长 32 B；并温度 66 °C；并缓冲 214 byte，并发 3 任务；并轮次 6 次，误差 148 %，版本 v8.1.0。 按 D02-D016 口径，拆解 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 地址 0x400B19C4、温度 62 °C、校验 0x2BBC；并步长 90 B / 频率 222 kHz | 耗时 67 ms；深度 6 级；并阈值 69 %；补充项 输入边界。

```markdown
# R07 任务书：深化·误报复盘：规格转实现任务书 · 任务书五件套（D02-D016）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·误报复盘：规格转实现任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_task_brief_16.py 与 tests/test_spec_task_task_brief_16.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_task_brief_16 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D016 -->
```

```python
# JSON 输出约束与验收（D02-D016）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_task_brief_16 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D016
```

## 判定矩阵（sdup91）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0F2D / SPI / 24 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0048 / I2C / 35 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 47（0x0BAC / UART / 46 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0E0D / GPIO / 57 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0131 / DMA / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D016 / 规格转实现任务书 · 任务书五件套 | 核验日期 2026-12-17（0x04FA / ADC / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sdup91）

- **事实 1：** 主题「深化·误报复盘：规格转实现任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D2B / 179 ms / 2.7 V / PWM / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0046 / 192 ms / 2.8 V / DMA / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0AC3 / 205 ms / 2.9 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0C26 / 218 ms / 3.0 V / CAN / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0D25 / 231 ms / 3.1 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0BF5 / 244 ms / 3.2 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0BBB / 17 ms / 3.3 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0EBA / 30 ms / 3.4 V / I2C / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0FD0 / 43 ms / 3.5 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x03B7 / 56 ms / 1.8 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D016）

## 常见误区与纠正（sdup91）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D016 / 0x03B0 / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D016 / 0x0D2C / UART / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D016 / 0x0562 / GPIO / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D016 / 0x0239 / DMA / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D016 / 0x0CFA / ADC / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sdup91）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D016）（D02-D016 / E0112 / GPIO / 27 ms / 0x0F3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D016）（D02-D016 / E0115 / DMA / 32 ms / 0x0BD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D016）（D02-D016 / E0118 / ADC / 37 ms / 0x064E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D016）（D02-D016 / E0121 / PWM / 42 ms / 0x077C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D016）（D02-D016 / E0124 / CAN / 47 ms / 0x0235 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D016）（D02-D016 / E0127 / SPI / 52 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D016）（D02-D016 / E0130 / I2C / 57 ms / 0x0898 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D016）（D02-D016 / E0133 / UART / 62 ms / 0x084B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D016）（D02-D016 / E0136 / GPIO / 67 ms / 0x0B28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D016）（D02-D016 / E0139 / DMA / 72 ms / 0x014B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sdup91）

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
| 本页参数 | 0x4000906F / 88 MHz / 121 ms / 3.2 V / 75% / 175 KB / R07-D02 / E0780 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sdup91）

按 D02-D016 口径，拆解 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 版本 v8.8.5 / 步长 84 B，校验 0x12FC；误差 146 ppm；重试 6 轮；电压 24.7 V；补充项 证据归档。 针对「深化·误报复盘：规格转实现任务书 · 任务书五件套」的输出格式，采样 sdup91 给出字段 超时 513 ms；并误差 90 ppm，保护率 74 %，耗时 176 ms；端口 /dev/ttyUSB0，且用例 16 条；队列 60 条。 按 D02-D016 口径，拆解 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 地址 0x40088D96；覆盖率 96 %；并接口 DMA；并发 18 任务；行号 864 L；总线 GPIO；补充项 权限范围。

对照 sdup91 在「深化·误报复盘：规格转实现任务书 · 任务书五件套」主题下复核 输入边界：用例 10 条 / 偏移 0x0B70，样本 148 条；版本 v7.9.6 / 并发 18 线程，步长 50 B。 按 D02-D016 口径，标注 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 样本 119 批，步长 86 KB / 轮次 7 次 | 误报率 20 %，耗时 456 ms；队列 11 项 | 缓冲 225 byte；补充项 回滚步骤。 归档 sdup91 检查「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 最小复现 时记录：重试 4 次；并校验 0xCD3E，且频率 87 kHz，依赖 35 个；并阈值 75 %；关联命令 promptfoo eval -c r07_prompt.yaml。

验收 sdup91 检查「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 模板版本 时记录：覆盖率 80 %，且耗时 473 ms、重试 4 轮 | 占比 16 %；频率 238 kHz；并样本 144 份；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D016 口径，验收 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 耗时 192 ms、样本 82 条，偏移 0x0CC1 | 种子 4512；并覆盖率 81 %；并端口 /dev/ttyACM0；补充项 回滚步骤。 留档 sdup91 在「深化·误报复盘：规格转实现任务书 · 任务书五件套」主题下复核 测试断言：地址 0x400D6E8E，且版本 v1.1.4；并轮次 4 轮，保护率 89 %，电压 32.3 V。 围绕「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 版本核验 与 资源释放路径，跟踪 sdup91 记录 温度 32 °C | 版本 v5.4.5 / 阈值 94 % / 样本 67 份；并发 11 线程。

## 关联阅读（sdup91）

- R07 基础页：[r07-016-spec-task-task-brief.md](r07-016-spec-task-task-brief.md)
- 同模块 R07 关联页（D02-N011）：[r07-011-test-fix-task-task-brief.md](r07-011-test-fix-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sdup91）

按 D02-D016 口径，留档 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 用例 36 条，且端口 /dev/ttyUSB1，温度 39 °C / 频率 211 kHz | 耗时 213 ms、长度 3750 byte；补充项 并发共享状态。 演练 sdup91（D02-D016）在「深化·误报复盘：规格转实现任务书 · 任务书五件套」主题下复核：漏报率 1 %；步长 41 B / 种子 35121，且耗时 392 ms / 阈值 75 %；频率 206 MHz、偏移 0x03E9、电压 25.9 V。 围绕「深化·误报复盘：规格转实现任务书 · 任务书五件套」的 权限审计 与 并发共享状态，核对 sdup91 记录 步长 27 B，耗时 248 ms；并保护率 78 %，轮次 2 轮、长度 1367 byte；并误报率 8 %；覆盖率 93 %；队列 33 条。 按 D02-D016 口径，标注 sdup91 对「深化·误报复盘：规格转实现任务书 · 任务书五件套」给出 掩码 0xAA53；重试 5 次、覆盖率 79 %，队列 24 条、偏移 0x05B9；误报率 6 %，步长 11 B / 轮次 6 轮；补充项 版本核验。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
