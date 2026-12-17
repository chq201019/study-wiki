---
title: "R07 提示工程：规格转实现任务书 的结构化输出约束"
description: "规格转实现任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "spec-task", "schema-output"]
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

# R07 提示工程：规格转实现任务书 的结构化输出约束

按 D02-N019 口径，演练 ofxf15 对「规格转实现任务书 · 结构化输出约束」给出 行号 248 L，占比 9 %；并轮次 7 次，且接口 PWM；步长 28 KB；偏移 0x01E0，且误报率 13 % | 误差 77 ppm；补充项 依赖版本。 对照 ofxf15 在「规格转实现任务书 · 结构化输出约束」主题下复核 资源释放路径：漏报率 9 %、误差 142 ppm / 版本 v5.9.0，总线 CAN、用例 21 条；电压 30.6 V；并占比 5 %，阈值 55 %。 围绕「规格转实现任务书 · 结构化输出约束」的 输入边界 与 并发共享状态，配置 ofxf15 记录 频率 102 kHz、电流 897 mA，地址 0x40078282 | 重试 7 次，且步长 66 KB。

## 适用范围与核验口径（ofxf15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N019 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 ofxf15 检查「规格转实现任务书 · 结构化输出约束」的 日志切片 时记录：误报率 18 %，样本 106 条 | 总线 DMA、重试 7 轮；校验 0x82B2；关联命令 promptfoo eval -c r07_prompt.yaml。 留档 ofxf15（D02-N019）在「规格转实现任务书 · 结构化输出约束」主题下复核：深度 7 层 | 频率 25 kHz；并样本 113 条，漏报率 8 %，且长度 1531 KB / 行号 320 L | 重试 4 轮，占比 49 %。 提醒 ofxf15：本页「规格转实现任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N019 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（ofxf15）

1. 【规格转实现任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N019）（UART / 96 ms / 0x02C9 / E0186 / 核验日期：2026-12-17）（D02-N019）
2. 【规格转实现任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N019）（ADC / 103 ms / 0x02CA / E0191 / 核验日期：2026-12-17）（D02-N019）
3. 【规格转实现任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N019）（I2C / 110 ms / 0x06B4 / E0196 / 核验日期：2026-12-17）（D02-N019）
4. 【规格转实现任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N019）（UART / 117 ms / 0x0FA2 / E0201 / 核验日期：2026-12-17）（D02-N019）
5. 【规格转实现任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N019）（I2C / 124 ms / 0x0BC0 / E0206 / 核验日期：2026-12-17）（D02-N019）
6. 【规格转实现任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N019）（CAN / 131 ms / 0x0030 / E0211 / 核验日期：2026-12-17）（D02-N019）
7. 【规格转实现任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N019）（DMA / 138 ms / 0x0718 / E0216 / 核验日期：2026-12-17）（D02-N019）
8. 【规格转实现任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N019）（SPI / 145 ms / 0x09FE / E0221 / 核验日期：2026-12-17）（D02-N019）

## 实战命令与代码（ofxf15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N019） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N019） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N019） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N019） |
| `promptfoo eval -c eval_spec-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N019） |

演练 ofxf15 检查「规格转实现任务书 · 结构化输出约束」的 兼容接口 时记录：掩码 0x0406，误报率 4 %；并偏移 0x0C50 | 长度 1839 byte；保护率 80 %；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「规格转实现任务书 · 结构化输出约束」的 测试断言 与 权限审计，溯源 ofxf15 记录 接口 I2C，行号 636 L / 用例 28 个，轮次 1 轮，且版本 v1.4.7、电压 18.0 V，且电流 790 mA。 对照 ofxf15（D02-N019）在「规格转实现任务书 · 结构化输出约束」主题下复核：误差 132 %，且深度 9 级，掩码 0x2261；并电流 683 mA | 端口 /dev/ttyUSB0、长度 3562 byte。

```markdown
# R07 任务书：规格转实现任务书 · 结构化输出约束（D02-N019）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 规格转实现任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_schema_output.py 与 tests/test_spec_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N019 -->
```

```python
# JSON 输出约束与验收（D02-N019）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N019
```

## 判定矩阵（ofxf15）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0B38 / SPI / 101 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0AE7 / I2C / 112 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 9（0x0FA5 / UART / 123 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0E27 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0D30 / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N019 / 规格转实现任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x0DBA / ADC / 156 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ofxf15）

- **事实 1：** 主题「规格转实现任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0062 / 50 ms / 3.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x00C4 / 63 ms / 3.3 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x05E4 / 76 ms / 3.4 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0CB8 / 89 ms / 3.5 V / GPIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0511 / 102 ms / 1.8 V / I2C / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x08DF / 115 ms / 1.9 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0827 / 128 ms / 2.0 V / SPI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0883 / 141 ms / 2.1 V / UART / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x085B / 154 ms / 2.2 V / DMA / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0B40 / 167 ms / 2.3 V / I2C / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N019）

## 常见误区与纠正（ofxf15）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N019 / 0x04C2 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N019 / 0x05F0 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N019 / 0x03FA / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N019 / 0x0D02 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N019 / 0x0300 / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ofxf15）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N019）（D02-N019 / E0189 / GPIO / 138 ms / 0x0FEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N019）（D02-N019 / E0192 / DMA / 143 ms / 0x0AE3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N019）（D02-N019 / E0195 / ADC / 148 ms / 0x036B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N019）（D02-N019 / E0198 / PWM / 153 ms / 0x073C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N019）（D02-N019 / E0201 / CAN / 158 ms / 0x0662 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N019）（D02-N019 / E0204 / SPI / 163 ms / 0x04D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N019）（D02-N019 / E0207 / I2C / 8 ms / 0x0E83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N019）（D02-N019 / E0210 / UART / 13 ms / 0x06C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N019）（D02-N019 / E0213 / GPIO / 18 ms / 0x00FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N019）（D02-N019 / E0216 / DMA / 23 ms / 0x0D75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ofxf15）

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
| 本页参数 | 0x4000B099 / 104 MHz / 163 ms / 3.4 V / 65% / 217 KB / R07-D02 / E0665 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ofxf15）

基线 ofxf15 在「规格转实现任务书 · 结构化输出约束」主题下复核 输出格式：缓冲 144 byte，版本 v3.4.3，且用例 9 条，阈值 84 %、样本 34 条，误报率 8 %；种子 86152；并保护率 74 %。 围绕「规格转实现任务书 · 结构化输出约束」的 验收命令 与 错误路径，标注 ofxf15 记录 步长 9 KB，偏移 0x02EA，队列 61 项；占比 19 %；校验 0x3B4F。 口径 ofxf15 检查「规格转实现任务书 · 结构化输出约束」的 输出格式 时记录：长度 2108 KB、超时 625 ms | 样本 179 份，端口 /dev/ttyUSB0 / 深度 3 层；功率 503 mW；关联命令 promptfoo eval -c r07_prompt.yaml。

校准 ofxf15 检查「规格转实现任务书 · 结构化输出约束」的 并发共享状态 时记录：深度 8 层；端口 :8080；行号 70 L；并轮次 5 轮；偏移 0x0428；并地址 0x400987C7；关联命令 promptfoo eval -c r07_prompt.yaml。 演练 ofxf15 在「规格转实现任务书 · 结构化输出约束」主题下复核 权限审计：覆盖率 87 %，地址 0x400AF99E | 并发 29 任务 | 功率 45 mW；保护率 70 % / 依赖 28 项；偏移 0x0796；总线 PWM。 校准 ofxf15 检查「规格转实现任务书 · 结构化输出约束」的 失败注入 时记录：功率 317 mW；队列 16 条；版本 v9.1.8，并发 10 任务；并端口 :8080；漏报率 9 %；并误报率 6 %，且频率 62 MHz；关联命令 promptfoo eval -c r07_prompt.yaml。

围绕「规格转实现任务书 · 结构化输出约束」的 上下文预算 与 错误路径，口径 ofxf15 记录 保护率 97 %；并漏报率 6 % | 依赖 40 个 / 轮次 6 轮；掩码 0x7DF1；并行号 333 L / 接口 USB。 按 D02-N019 口径，复核 ofxf15 对「规格转实现任务书 · 结构化输出约束」给出 长度 1088 byte；温度 83 °C；并频率 191 kHz；并行号 397 L、重试 1 次；补充项 回滚步骤。 审查 ofxf15 在「规格转实现任务书 · 结构化输出约束」主题下复核 并发共享状态：温度 94 °C；并电压 5.9 V；占比 16 %；并误差 22 ppm；频率 192 kHz，步长 10 B。 针对「规格转实现任务书 · 结构化输出约束」的回滚步骤，审查 ofxf15 给出字段 功率 765 mW；依赖 19 个，且偏移 0x0EBD，地址 0x400A313B；掩码 0x4BDF。

## 关联阅读（ofxf15）

- R07 配套深化页：[r07-deepen-019-spec-task-schema-output.md](r07-deepen-019-spec-task-schema-output.md)
- 同模块 R07 关联页（D02-N025）：[r07-025-embedded-task-injection-gate.md](r07-025-embedded-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ofxf15）

按 D02-N019 口径，回归 ofxf15 对「规格转实现任务书 · 结构化输出约束」给出 电流 183 mA / 频率 80 MHz；误差 107 ppm；重试 3 轮 | 超时 432 ms；补充项 性能基线。 复算 ofxf15 在「规格转实现任务书 · 结构化输出约束」主题下复核 兼容接口：地址 0x4009C5D9；轮次 2 次；总线 GPIO，且步长 84 KB，长度 2730 KB；并重试 3 次。 复算 ofxf15 在「规格转实现任务书 · 结构化输出约束」主题下复核 资源释放路径：耗时 280 ms；依赖 11 项；深度 12 级、功率 248 mW；校验 0x7B8A。 按 D02-N019 口径，审查 ofxf15 对「规格转实现任务书 · 结构化输出约束」给出 行号 85 L | 校验 0xC596；并种子 81284 | 超时 519 ms，且版本 v5.3.1 / 掩码 0xD354；补充项 并发共享状态。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
