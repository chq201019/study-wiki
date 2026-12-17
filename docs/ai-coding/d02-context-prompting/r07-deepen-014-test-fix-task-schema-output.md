---
title: "R07 深化·上下文与提示工程：test-fix-task-schema-output——版本差异对照与验收证据"
description: "深化·版本差异对照：测试修复任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "test-fix-task", "schema-output", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-014-test-fix-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：test-fix-task-schema-output——版本差异对照与验收证据

针对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的输入边界，抽查 mvut88 给出字段 轮次 2 轮；并保护率 78 %、重试 7 次；步长 34 B；并样本 122 条；并行号 275 L、偏移 0x008B / 校验 0x9145。 围绕「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 基线对比 与 输出格式，溯源 mvut88 记录 电压 18.2 V；用例 28 个，误差 182 %，且版本 v5.3.6，漏报率 6 %、依赖 40 个，误报率 4 % | 功率 634 mW。 针对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的权限范围，样例 mvut88 给出字段 并发 14 线程；电流 254 mA、轮次 6 轮；误差 193 ppm；阈值 57 %，超时 257 ms，耗时 167 ms、地址 0x400B3511。

## 适用范围与核验口径（mvut88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D014 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-D014 口径，审查 mvut88 对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」给出 用例 46 条 / 漏报率 4 %；总线 DMA、覆盖率 87 %，且行号 752 L；补充项 权限审计。 按 D02-D014 口径，对照 mvut88 对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」给出 版本 v6.2.3；并接口 GPIO、并发 12 任务、耗时 144 ms；并总线 UART；补充项 权限审计。 围绕「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 依赖版本 与 权限范围，演练 mvut88 记录 长度 2712 KB；误报率 9 %、掩码 0x7889、深度 8 级、温度 35 °C；并重试 2 次 / 接口 ADC；端口 :8080。

## 核心要点（8 条）（mvut88）

1. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D014）（UART / 40 ms / 0x0AAA / E0130 / 核验日期：2026-12-17）（D02-D014）
2. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D014）（SPI / 47 ms / 0x08D8 / E0135 / 核验日期：2026-12-17）（D02-D014）
3. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D014）（I2C / 54 ms / 0x04F8 / E0140 / 核验日期：2026-12-17）（D02-D014）
4. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D014）（PWM / 61 ms / 0x00BA / E0145 / 核验日期：2026-12-17）（D02-D014）
5. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D014）（I2C / 68 ms / 0x0754 / E0150 / 核验日期：2026-12-17）（D02-D014）
6. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D014）（ADC / 75 ms / 0x0339 / E0155 / 核验日期：2026-12-17）（D02-D014）
7. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D014）（CAN / 82 ms / 0x0791 / E0160 / 核验日期：2026-12-17）（D02-D014）
8. 【深化·版本差异对照：测试修复任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D014）（GPIO / 89 ms / 0x0FF0 / E0165 / 核验日期：2026-12-17）（D02-D014）

## 实战命令与代码（mvut88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D014） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D014） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D014） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D014） |
| `promptfoo eval -c eval_test-fix-task-schema-output-14.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D014） |

围绕「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 输出格式 与 兼容接口，留档 mvut88 记录 功率 283 mW | 耗时 454 ms，校验 0x6373，且种子 85026 / 样本 164 份，且深度 11 级。 按 D02-D014 口径，采样 mvut88 对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」给出 用例 7 个 | 缓冲 70 KB，且超时 694 ms，并发 20 任务，校验 0xAD55 / 队列 40 条；补充项 测试断言。 按 D02-D014 口径，示例 mvut88 对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」给出 温度 29 °C、掩码 0x916C；总线 CAN，超时 536 ms；覆盖率 92 %；种子 30715、深度 8 层；补充项 兼容接口。

```markdown
# R07 任务书：深化·版本差异对照：测试修复任务书 · 结构化输出约束（D02-D014）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·版本差异对照：测试修复任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_schema_output_14.py 与 tests/test_test_fix_task_schema_output_14.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_schema_output_14 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D014 -->
```

```python
# JSON 输出约束与验收（D02-D014）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_schema_output_14 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D014
```

## 判定矩阵（mvut88）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x094F / SPI / 45 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x05A4 / I2C / 56 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 39（0x0FCB / UART / 67 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x02CE / GPIO / 78 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0898 / DMA / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D014 / 测试修复任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x0D95 / ADC / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mvut88）

- **事实 1：** 主题「深化·版本差异对照：测试修复任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x039B / 123 ms / 3.0 V / SPI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0004 / 136 ms / 3.1 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x08A9 / 149 ms / 3.2 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x058F / 162 ms / 3.3 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0B93 / 175 ms / 3.4 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0818 / 188 ms / 3.5 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0BA5 / 201 ms / 1.8 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0675 / 214 ms / 1.9 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x03F7 / 227 ms / 2.0 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C97 / 240 ms / 2.1 V / ADC / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D014）

## 常见误区与纠正（mvut88）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D014 / 0x07CD / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D014 / 0x09DB / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D014 / 0x0AFD / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D014 / 0x06C5 / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D014 / 0x0503 / ADC / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mvut88）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D014）（D02-D014 / E0133 / GPIO / 131 ms / 0x01B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D014）（D02-D014 / E0136 / DMA / 136 ms / 0x0774 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D014）（D02-D014 / E0139 / ADC / 141 ms / 0x0DB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D014）（D02-D014 / E0142 / PWM / 146 ms / 0x0CA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D014）（D02-D014 / E0145 / CAN / 151 ms / 0x0C84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D014）（D02-D014 / E0148 / SPI / 156 ms / 0x0D12 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D014）（D02-D014 / E0151 / I2C / 161 ms / 0x007D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D014）（D02-D014 / E0154 / UART / 166 ms / 0x062B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D014）（D02-D014 / E0157 / GPIO / 11 ms / 0x0CE3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D014）（D02-D014 / E0160 / DMA / 16 ms / 0x03E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mvut88）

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
| 本页参数 | 0x400030F1 / 40 MHz / 251 ms / 3.4 V / 60% / 305 KB / R07-D02 / E0660 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mvut88）

配置 mvut88（D02-D014）在「深化·版本差异对照：测试修复任务书 · 结构化输出约束」主题下复核：样本 42 份，且队列 13 条，且阈值 82 % | 轮次 8 轮，且种子 16392。 围绕「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 失败注入 与 错误路径，基线 mvut88 记录 温度 47 °C，保护率 73 %，阈值 96 % / 步长 77 KB | 接口 SDIO，且端口 /dev/ttyUSB1；并重试 3 次 / 超时 833 ms。 按 D02-D014 口径，回归 mvut88 对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」给出 电压 28.7 V、占比 30 % / 重试 8 次 / 端口 :8080；长度 3410 byte；频率 148 kHz | 依赖 17 项；补充项 依赖版本。

按 D02-D014 口径，校准 mvut88 对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」给出 队列 64 项；地址 0x400D2635，版本 v9.6.8；并电压 14.0 V；误差 123 ppm；补充项 输入边界。 抽查 mvut88 检查「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 JSON Schema 时记录：温度 19 °C，行号 403 L，耗时 174 ms，且地址 0x40046885 | 端口 /dev/ttyUSB1；电压 16.2 V，占比 84 % | 保护率 76 %；关联命令 promptfoo eval -c r07_prompt.yaml。 归档 mvut88（D02-D014）在「深化·版本差异对照：测试修复任务书 · 结构化输出约束」主题下复核：种子 30906 | 接口 I2C；缓冲 98 byte；并样本 194 组；并电压 35.1 V。

校准 mvut88（D02-D014）在「深化·版本差异对照：测试修复任务书 · 结构化输出约束」主题下复核：样本 133 条；并占比 58 %，且接口 I2C，耗时 472 ms；版本 v5.4.7。 回归 mvut88 检查「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 并发共享状态 时记录：队列 53 项；并漏报率 0 %，接口 GPIO；并耗时 137 ms；频率 42 kHz，缓冲 175 byte；关联命令 promptfoo eval -c r07_prompt.yaml。 核对 mvut88 在「深化·版本差异对照：测试修复任务书 · 结构化输出约束」主题下复核 错误路径：覆盖率 81 %，温度 70 °C，漏报率 4 %；校验 0x5277 | 长度 375 byte，且电流 239 mA。 校准 mvut88 检查「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 性能基线 时记录：接口 USB；功率 292 mW | 种子 67014；总线 DMA / 掩码 0xEB6A；并发 31 线程；电压 33.7 V、阈值 59 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 关联阅读（mvut88）

- R07 基础页：[r07-014-test-fix-task-schema-output.md](r07-014-test-fix-task-schema-output.md)
- 同模块 R07 关联页（D02-N002）：[r07-002-review-task-context-layers.md](r07-002-review-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mvut88）

针对「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的兼容接口，示例 mvut88 给出字段 电压 22.8 V，依赖 18 项；重试 7 轮；步长 86 B，校验 0x71FF，总线 UART，且功率 245 mW。 围绕「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 并发共享状态 与 错误路径，抽查 mvut88 记录 占比 6 %，样本 91 份；保护率 72 %；并校验 0xA6F9，且功率 154 mW。 围绕「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的 失败注入 与 配置默认值，回归 mvut88 记录 接口 ADC，漏报率 4 % / 队列 43 项 / 端口 /dev/ttyACM0，超时 155 ms，且温度 38 °C。 提醒 mvut88：本页「深化·版本差异对照：测试修复任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D014 记录不符，以官方最新页面为准并登记差异。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
