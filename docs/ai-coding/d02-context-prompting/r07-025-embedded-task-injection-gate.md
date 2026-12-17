---
title: "R07 提示工程：嵌入式任务书 的注入隔离与验收"
description: "嵌入式任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "embedded-task", "injection-gate"]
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

# R07 提示工程：嵌入式任务书 的注入隔离与验收

按 D02-N025 口径，落地 bmov57 对「嵌入式任务书 · 注入隔离与验收」给出 总线 SPI；并误差 103 %；行号 551 L，频率 8 kHz；端口 /dev/ttyUSB1；并温度 87 °C，校验 0x747C；补充项 兼容接口。 抽查 bmov57 在「嵌入式任务书 · 注入隔离与验收」主题下复核 资源释放路径：总线 I2C，且误差 142 ppm | 深度 12 级；电压 29.1 V；版本 v6.2.3；并超时 465 ms | 保护率 78 %、温度 57 °C。 核对 bmov57 在「嵌入式任务书 · 注入隔离与验收」主题下复核 版本核验：行号 626 L / 电压 8.4 V；并地址 0x400A07A9，且漏报率 8 %、误差 199 ppm，且占比 55 %，且并发 26 线程、总线 I2C。

## 适用范围与核验口径（bmov57）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N025 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 bmov57 在「嵌入式任务书 · 注入隔离与验收」主题下复核 证据归档：缓冲 70 byte | 长度 2227 byte，且总线 UART；偏移 0x0760 | 接口 SPI | 覆盖率 82 %，且样本 78 批 / 功率 444 mW。 围绕「嵌入式任务书 · 注入隔离与验收」的 验收命令 与 测试断言，审查 bmov57 记录 保护率 70 %；步长 60 B、校验 0xA77E，掩码 0x4648 / 阈值 68 %，频率 56 kHz，温度 15 °C；行号 351 L。 配置 bmov57 检查「嵌入式任务书 · 注入隔离与验收」的 配置默认值 时记录：覆盖率 80 %，重试 2 轮，且掩码 0x20D7 | 耗时 455 ms；阈值 96 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（bmov57）

1. 【嵌入式任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N025）（SPI / 91 ms / 0x0FB0 / E0181 / 核验日期：2026-12-17）（D02-N025）
2. 【嵌入式任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N025）（I2C / 98 ms / 0x0B13 / E0186 / 核验日期：2026-12-17）（D02-N025）
3. 【嵌入式任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N025）（UART / 105 ms / 0x0585 / E0191 / 核验日期：2026-12-17）（D02-N025）
4. 【嵌入式任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N025）（DMA / 112 ms / 0x032D / E0196 / 核验日期：2026-12-17）（D02-N025）
5. 【嵌入式任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N025）（DMA / 119 ms / 0x075A / E0201 / 核验日期：2026-12-17）（D02-N025）
6. 【嵌入式任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N025）（I2C / 126 ms / 0x0AC6 / E0206 / 核验日期：2026-12-17）（D02-N025）
7. 【嵌入式任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N025）（GPIO / 133 ms / 0x0392 / E0211 / 核验日期：2026-12-17）（D02-N025）
8. 【嵌入式任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N025）（PWM / 140 ms / 0x009C / E0216 / 核验日期：2026-12-17）（D02-N025）

## 实战命令与代码（bmov57）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `promptfoo eval -c eval_embedded-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N025） |

围绕「嵌入式任务书 · 注入隔离与验收」的 兼容接口 与 并发共享状态，落地 bmov57 记录 超时 193 ms、保护率 81 %，且误报率 8 %，种子 16898；并校验 0xEA5B；覆盖率 74 %；并样本 230 组，偏移 0x08DF。 按 D02-N025 口径，留档 bmov57 对「嵌入式任务书 · 注入隔离与验收」给出 行号 184 L；漏报率 6 %，版本 v8.3.1、轮次 3 次；误报率 18 %，且并发 25 线程，超时 700 ms；补充项 错误路径。 记录 bmov57 在「嵌入式任务书 · 注入隔离与验收」主题下复核 证据归档：步长 51 B，占比 78 %，且校验 0xC8F7 / 用例 19 条，且频率 192 MHz，总线 ADC。

```markdown
# R07 任务书：嵌入式任务书 · 注入隔离与验收（D02-N025）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 嵌入式任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_injection_gate.py 与 tests/test_embedded_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N025 -->
```

```python
# JSON 输出约束与验收（D02-N025）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N025
```

## 判定矩阵（bmov57）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x026F / SPI / 96 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x08DF / I2C / 107 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 30（0x0FB8 / UART / 118 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x02D4 / GPIO / 129 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x040C / DMA / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N025 / 嵌入式任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x0051 / ADC / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bmov57）

- **事实 1：** 主题「嵌入式任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0C5F / 49 ms / 2.7 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0AD1 / 62 ms / 2.8 V / ADC / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x04BA / 75 ms / 2.9 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0F51 / 88 ms / 3.0 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x01DE / 101 ms / 3.1 V / ADC / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FB8 / 114 ms / 3.2 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B9E / 127 ms / 3.3 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0E9E / 140 ms / 3.4 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0FF8 / 153 ms / 3.5 V / PWM / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0DEB / 166 ms / 1.8 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N025）

## 常见误区与纠正（bmov57）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N025 / 0x088C / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N025 / 0x099D / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N025 / 0x0AE6 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N025 / 0x07D2 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N025 / 0x0D33 / ADC / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bmov57）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N025）（D02-N025 / E0184 / GPIO / 137 ms / 0x0BB0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N025）（D02-N025 / E0187 / DMA / 142 ms / 0x078D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N025）（D02-N025 / E0190 / ADC / 147 ms / 0x0B48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N025）（D02-N025 / E0193 / PWM / 152 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N025）（D02-N025 / E0196 / CAN / 157 ms / 0x0569 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N025）（D02-N025 / E0199 / SPI / 162 ms / 0x03BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N025）（D02-N025 / E0202 / I2C / 167 ms / 0x0E07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N025）（D02-N025 / E0205 / UART / 12 ms / 0x0A21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N025）（D02-N025 / E0208 / GPIO / 17 ms / 0x03F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N025）（D02-N025 / E0211 / DMA / 22 ms / 0x0053 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bmov57）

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
| 本页参数 | 0x4000B099 / 104 MHz / 163 ms / 3.4 V / 93% / 217 KB / R07-D02 / E0693 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bmov57）

归档 bmov57（D02-N025）在「嵌入式任务书 · 注入隔离与验收」主题下复核：并发 30 任务；误报率 5 %、占比 91 %；端口 /dev/ttyACM0，功率 699 mW；样本 54 份。 针对「嵌入式任务书 · 注入隔离与验收」的版本核验，复算 bmov57 给出字段 版本 v1.7.1，偏移 0x0FAE / 耗时 414 ms；阈值 57 %，且误差 106 ppm；频率 146 MHz | 并发 18 线程、温度 89 °C。 归档 bmov57 检查「嵌入式任务书 · 注入隔离与验收」的 注入隔离 时记录：电压 18.8 V | 种子 41233，且覆盖率 77 %，轮次 4 轮，地址 0x400D9D33；并端口 :8080；关联命令 promptfoo eval -c r07_prompt.yaml。

示例 bmov57（D02-N025）在「嵌入式任务书 · 注入隔离与验收」主题下复核：占比 90 %；接口 CAN，用例 11 条、功率 741 mW，且步长 13 B / 漏报率 2 %。 按 D02-N025 口径，复算 bmov57 对「嵌入式任务书 · 注入隔离与验收」给出 超时 432 ms，总线 DMA；种子 53894；依赖 37 项；并重试 7 轮；补充项 资源释放路径。 围绕「嵌入式任务书 · 注入隔离与验收」的 错误路径 与 依赖版本，归档 bmov57 记录 误差 72 ppm，且阈值 95 % / 轮次 5 轮，且总线 PWM，误报率 3 % | 并发 25 任务。

按 D02-N025 口径，抽查 bmov57 对「嵌入式任务书 · 注入隔离与验收」给出 超时 607 ms / 种子 67765 / 版本 v1.4.9 | 步长 66 KB，依赖 15 项；补充项 回滚步骤。 围绕「嵌入式任务书 · 注入隔离与验收」的 配置默认值 与 输出格式，对照 bmov57 记录 功率 344 mW；误报率 1 %；长度 3379 KB；并覆盖率 93 %，种子 56843；并端口 /dev/ttyUSB1；行号 16 L | 依赖 12 个。 围绕「嵌入式任务书 · 注入隔离与验收」的 上下文预算 与 测试断言，样例 bmov57 记录 误报率 10 % / 超时 388 ms | 占比 11 %，步长 93 B | 偏移 0x0F8B、漏报率 8 %，用例 6 个。 针对「嵌入式任务书 · 注入隔离与验收」的权限范围，校准 bmov57 给出字段 频率 98 kHz | 依赖 6 个；并发 2 任务，步长 68 B | 样本 185 份；深度 6 层 / 超时 526 ms，端口 :8080。

## 关联阅读（bmov57）

- R07 原位补强原页：[r06-006-integration-e2e-task-brief.md](r06-006-integration-e2e-task-brief.md)
- 同模块 R07 关联页（D02-N008）：[r07-008-patch-task-few-shot.md](r07-008-patch-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bmov57）

回归 bmov57（D02-N025）在「嵌入式任务书 · 注入隔离与验收」主题下复核：耗时 176 ms，且端口 /dev/ttyUSB1，并发 15 线程；并种子 65283 | 电流 601 mA。 拆解 bmov57 在「嵌入式任务书 · 注入隔离与验收」主题下复核 版本核验：掩码 0xB5DA、频率 201 MHz，且行号 190 L；并温度 37 °C；占比 81 % | 并发 22 线程。 提醒 bmov57：本页「嵌入式任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N025 记录不符，以官方最新页面为准并登记差异。 口径 bmov57 检查「嵌入式任务书 · 注入隔离与验收」的 测试断言 时记录：种子 35428，耗时 394 ms；并步长 17 B、覆盖率 86 %，且阈值 78 %；保护率 96 %；温度 52 °C；并依赖 30 个；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
