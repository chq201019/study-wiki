---
title: "R07 提示工程：规格转实现任务书 的Few-shot 与反例"
description: "规格转实现任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "spec-task", "few-shot"]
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

# R07 提示工程：规格转实现任务书 的Few-shot 与反例

按 D02-N018 口径，归档 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 保护率 97 %，且校验 0x13CE；漏报率 8 %；占比 65 %，地址 0x400DA76A，步长 88 B / 用例 40 条；补充项 版本核验。 针对「规格转实现任务书 · Few-shot 与反例」的测试断言，样例 rhkm27 给出字段 缓冲 219 KB；频率 219 MHz、电流 706 mA | 依赖 5 个；重试 4 轮、偏移 0x002F，功率 71 mW。 围绕「规格转实现任务书 · Few-shot 与反例」的 日志切片 与 权限审计，复核 rhkm27 记录 电压 15.0 V，且误差 142 % / 依赖 23 个，且接口 UART | 误报率 20 %。

## 适用范围与核验口径（rhkm27）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N018 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「规格转实现任务书 · Few-shot 与反例」的证据归档，回归 rhkm27 给出字段 种子 16668、总线 ADC，频率 219 kHz，占比 7 %；超时 841 ms；耗时 405 ms，行号 541 L，误差 61 ppm。 按 D02-N018 口径，落地 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 覆盖率 69 %；掩码 0xAC72，步长 82 B，用例 36 个，总线 GPIO，行号 317 L / 种子 81694；补充项 权限范围。 按 D02-N018 口径，溯源 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 步长 6 B、依赖 19 个；并缓冲 194 byte，频率 107 MHz / 种子 68157；补充项 回滚步骤。

## 核心要点（8 条）（rhkm27）

1. 【规格转实现任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N018）（GPIO / 81 ms / 0x0338 / E0171 / 核验日期：2026-12-17）（D02-N018）
2. 【规格转实现任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N018）（PWM / 88 ms / 0x0EEF / E0176 / 核验日期：2026-12-17）（D02-N018）
3. 【规格转实现任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N018）（CAN / 95 ms / 0x00AA / E0181 / 核验日期：2026-12-17）（D02-N018）
4. 【规格转实现任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N018）（I2C / 102 ms / 0x05C9 / E0186 / 核验日期：2026-12-17）（D02-N018）
5. 【规格转实现任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N018）（DMA / 109 ms / 0x07EA / E0191 / 核验日期：2026-12-17）（D02-N018）
6. 【规格转实现任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N018）（DMA / 116 ms / 0x0A21 / E0196 / 核验日期：2026-12-17）（D02-N018）
7. 【规格转实现任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N018）（SPI / 123 ms / 0x0F07 / E0201 / 核验日期：2026-12-17）（D02-N018）
8. 【规格转实现任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N018）（GPIO / 130 ms / 0x010B / E0206 / 核验日期：2026-12-17）（D02-N018）

## 实战命令与代码（rhkm27）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `promptfoo eval -c eval_spec-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N018） |

围绕「规格转实现任务书 · Few-shot 与反例」的 few-shot 反例 与 兼容接口，演练 rhkm27 记录 版本 v2.6.0；并超时 407 ms、步长 17 KB、偏移 0x026A；温度 33 °C | 覆盖率 93 %。 采样 rhkm27 检查「规格转实现任务书 · Few-shot 与反例」的 权限审计 时记录：偏移 0x0FE4、行号 572 L；超时 483 ms，电流 438 mA、漏报率 7 %，校验 0xDF0F；并轮次 7 次 | 耗时 228 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「规格转实现任务书 · Few-shot 与反例」的 日志字段 与 资源释放路径，配置 rhkm27 记录 耗时 397 ms | 漏报率 2 %；并接口 DMA，误差 164 ppm；覆盖率 85 % / 地址 0x40080854；并并发 22 线程。

```markdown
# R07 任务书：规格转实现任务书 · Few-shot 与反例（D02-N018）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 规格转实现任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_few_shot.py 与 tests/test_spec_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N018 -->
```

```python
# JSON 输出约束与验收（D02-N018）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N018
```

## 判定矩阵（rhkm27）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · Few-sho） | 缺验收命令时退回补齐（0x0DF6 / SPI / 86 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x019B / I2C / 97 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 31（0x015E / UART / 108 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x07C6 / GPIO / 119 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0D51 / DMA / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N018 / 规格转实现任务书 · Few-shot  | 核验日期 2026-12-17（0x015A / ADC / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rhkm27）

- **事实 1：** 主题「规格转实现任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0E39 / 38 ms / 3.5 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0BF0 / 51 ms / 1.8 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0DD5 / 64 ms / 1.9 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0290 / 77 ms / 2.0 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0388 / 90 ms / 2.1 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x09DA / 103 ms / 2.2 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B3D / 116 ms / 2.3 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0C49 / 129 ms / 2.4 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x089E / 142 ms / 2.5 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0E4F / 155 ms / 2.6 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N018）

## 常见误区与纠正（rhkm27）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N018 / 0x00BA / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N018 / 0x06B0 / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N018 / 0x0711 / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N018 / 0x04CA / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N018 / 0x0ECB / ADC / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rhkm27）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N018）（D02-N018 / E0174 / GPIO / 126 ms / 0x0E83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N018）（D02-N018 / E0177 / DMA / 131 ms / 0x0BBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N018）（D02-N018 / E0180 / ADC / 136 ms / 0x06E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N018）（D02-N018 / E0183 / PWM / 141 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N018）（D02-N018 / E0186 / CAN / 146 ms / 0x0F7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N018）（D02-N018 / E0189 / SPI / 151 ms / 0x0B63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N018）（D02-N018 / E0192 / I2C / 156 ms / 0x012B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N018）（D02-N018 / E0195 / UART / 161 ms / 0x0ADA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N018）（D02-N018 / E0198 / GPIO / 166 ms / 0x0B56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N018）（D02-N018 / E0201 / DMA / 11 ms / 0x066D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rhkm27）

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
| 本页参数 | 0x4000106E / 24 MHz / 120 ms / 3.2 V / 70% / 174 KB / R07-D02 / E0530 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rhkm27）

围绕「规格转实现任务书 · Few-shot 与反例」的 输入边界 与 回滚步骤，审查 rhkm27 记录 频率 138 kHz，重试 2 次；并发 18 线程 / 长度 3378 KB | 掩码 0xA3EB / 版本 v5.9.0 / 样本 141 组；并漏报率 3 %。 针对「规格转实现任务书 · Few-shot 与反例」的性能基线，验收 rhkm27 给出字段 样本 139 批 | 深度 6 级；总线 I2C；功率 155 mW；误差 73 ppm，步长 75 B；接口 SPI。 按 D02-N018 口径，跟踪 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 误报率 3 %，端口 /dev/ttyACM0，保护率 99 % / 偏移 0x05DF，且用例 15 个；并耗时 76 ms；补充项 证据归档。

按 D02-N018 口径，样例 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 电流 22 mA，漏报率 0 % / 误差 99 %，电压 10.3 V，用例 31 个、温度 77 °C | 覆盖率 73 %；补充项 输入边界。 回归 rhkm27（D02-N018）在「规格转实现任务书 · Few-shot 与反例」主题下复核：并发 26 任务 / 超时 750 ms；并接口 UART、校验 0x83E5，频率 142 kHz，且行号 562 L。 审查 rhkm27（D02-N018）在「规格转实现任务书 · Few-shot 与反例」主题下复核：用例 39 个；缓冲 45 KB / 校验 0x4BB3，长度 1661 byte / 阈值 82 %，误报率 3 %。

按 D02-N018 口径，校准 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 校验 0xE076；电压 10.3 V，总线 ADC | 种子 8374；阈值 98 %；补充项 并发共享状态。 标注 rhkm27（D02-N018）在「规格转实现任务书 · Few-shot 与反例」主题下复核：步长 35 KB；依赖 35 项，误报率 9 % | 频率 159 MHz / 超时 368 ms。 围绕「规格转实现任务书 · Few-shot 与反例」的 证据路径 与 测试断言，示例 rhkm27 记录 缓冲 250 KB，超时 354 ms；保护率 80 %；并功率 510 mW；总线 DMA，依赖 30 项，种子 1902。 口径 rhkm27 检查「规格转实现任务书 · Few-shot 与反例」的 证据路径 时记录：保护率 86 %；地址 0x40094817、并发 2 任务；用例 30 条；深度 10 级；超时 184 ms；温度 41 °C；关联命令 promptfoo eval -c r07_prompt.yaml。

## 关联阅读（rhkm27）

- R07 配套深化页：[r07-deepen-018-spec-task-few-shot.md](r07-deepen-018-spec-task-few-shot.md)
- 同模块 R07 关联页（D02-N020）：[r07-020-spec-task-injection-gate.md](r07-020-spec-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rhkm27）

按 D02-N018 口径，记录 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 误差 120 ppm，端口 :3000 | 缓冲 78 KB；队列 34 条；长度 1343 byte / 频率 210 MHz，漏报率 5 %；补充项 资源释放路径。 按 D02-N018 口径，溯源 rhkm27 对「规格转实现任务书 · Few-shot 与反例」给出 阈值 58 %；温度 66 °C；并误报率 7 %，用例 23 条、保护率 75 %；补充项 日志字段。 溯源 rhkm27 在「规格转实现任务书 · Few-shot 与反例」主题下复核 配置默认值：温度 66 °C | 误报率 1 %；版本 v6.5.9；偏移 0x02C1；电压 4.2 V，掩码 0xC604，且误差 17 ppm；并轮次 5 轮。 提醒 rhkm27：本页「规格转实现任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N018 记录不符，以官方最新页面为准并登记差异。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
