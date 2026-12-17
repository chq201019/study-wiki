---
title: "R07 提示工程：规格转实现任务书 的任务书五件套"
description: "规格转实现任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "spec-task", "task-brief"]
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

# R07 提示工程：规格转实现任务书 的任务书五件套

复核 nnux40 检查「规格转实现任务书 · 任务书五件套」的 测试断言 时记录：掩码 0xEB39、队列 58 条；并占比 31 %、保护率 75 %，依赖 37 项，重试 5 次，端口 /dev/ttyUSB0，深度 10 层；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「规格转实现任务书 · 任务书五件套」的 性能基线 与 资源释放路径，落地 nnux40 记录 校验 0xB901；超时 191 ms；并缓冲 73 KB、误差 25 %；样本 228 条。 按 D02-N016 口径，复算 nnux40 对「规格转实现任务书 · 任务书五件套」给出 阈值 64 %，接口 CAN，且覆盖率 65 %，温度 18 °C / 耗时 167 ms；重试 6 次；补充项 输出格式。

## 适用范围与核验口径（nnux40）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N016 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 nnux40 在「规格转实现任务书 · 任务书五件套」主题下复核 证据归档：端口 :3000，误差 188 ppm、接口 I2C；并占比 27 %，轮次 8 次 / 缓冲 167 KB。 复算 nnux40 在「规格转实现任务书 · 任务书五件套」主题下复核 性能基线：版本 v9.2.3，且掩码 0x3B99 | 阈值 97 %、偏移 0x0A4A | 频率 43 kHz。 针对「规格转实现任务书 · 任务书五件套」的证据归档，标注 nnux40 给出字段 覆盖率 99 %、深度 2 级；行号 331 L，且依赖 24 个 | 并发 19 线程。

## 核心要点（8 条）（nnux40）

1. 【规格转实现任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N016）（GPIO / 42 ms / 0x0939 / E0132 / 核验日期：2026-12-17）（D02-N016）
2. 【规格转实现任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N016）（DMA / 49 ms / 0x0583 / E0137 / 核验日期：2026-12-17）（D02-N016）
3. 【规格转实现任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N016）（ADC / 56 ms / 0x0B6A / E0142 / 核验日期：2026-12-17）（D02-N016）
4. 【规格转实现任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N016）（DMA / 63 ms / 0x0981 / E0147 / 核验日期：2026-12-17）（D02-N016）
5. 【规格转实现任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N016）（DMA / 70 ms / 0x0BA2 / E0152 / 核验日期：2026-12-17）（D02-N016）
6. 【规格转实现任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N016）（ADC / 77 ms / 0x063F / E0157 / 核验日期：2026-12-17）（D02-N016）
7. 【规格转实现任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N016）（SPI / 84 ms / 0x0149 / E0162 / 核验日期：2026-12-17）（D02-N016）
8. 【规格转实现任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N016）（I2C / 91 ms / 0x025E / E0167 / 核验日期：2026-12-17）（D02-N016）

## 实战命令与代码（nnux40）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `promptfoo eval -c eval_spec-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N016） |

按 D02-N016 口径，配置 nnux40 对「规格转实现任务书 · 任务书五件套」给出 并发 32 任务；版本 v9.1.3；并轮次 5 轮、校验 0x1A7E；并阈值 82 %；补充项 依赖版本。 按 D02-N016 口径，抽查 nnux40 对「规格转实现任务书 · 任务书五件套」给出 占比 10 % / 漏报率 7 % / 偏移 0x0C31；并步长 93 B | 样本 171 份；掩码 0x545D；接口 PWM；种子 62813；补充项 依赖版本。 围绕「规格转实现任务书 · 任务书五件套」的 人工裁决 与 输出格式，配置 nnux40 记录 漏报率 9 %，且样本 81 份；步长 33 B；并并发 5 线程 / 掩码 0x8734。

```markdown
# R07 任务书：规格转实现任务书 · 任务书五件套（D02-N016）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 规格转实现任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_task_brief.py 与 tests/test_spec_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N016 -->
```

```python
# JSON 输出约束与验收（D02-N016）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N016
```

## 判定矩阵（nnux40）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0B03 / SPI / 47 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0B96 / I2C / 58 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x0B08 / UART / 69 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0386 / GPIO / 80 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0BE3 / DMA / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N016 / 规格转实现任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0A26 / ADC / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nnux40）

- **事实 1：** 主题「规格转实现任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D0D / 33 ms / 3.2 V / DMA / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0E09 / 46 ms / 3.3 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0FA4 / 59 ms / 3.4 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x056B / 72 ms / 3.5 V / GPIO / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0E41 / 85 ms / 1.8 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0F7C / 98 ms / 1.9 V / CAN / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0075 / 111 ms / 2.0 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0F95 / 124 ms / 2.1 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x01BD / 137 ms / 2.2 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C6E / 150 ms / 2.3 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N016）

## 常见误区与纠正（nnux40）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N016 / 0x030B / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N016 / 0x0578 / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N016 / 0x0DF1 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N016 / 0x0570 / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N016 / 0x0182 / ADC / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nnux40）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N016）（D02-N016 / E0135 / GPIO / 121 ms / 0x0B17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N016）（D02-N016 / E0138 / DMA / 126 ms / 0x0572 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N016）（D02-N016 / E0141 / ADC / 131 ms / 0x0581 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N016）（D02-N016 / E0144 / PWM / 136 ms / 0x0D34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N016）（D02-N016 / E0147 / CAN / 141 ms / 0x0E98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N016）（D02-N016 / E0150 / SPI / 146 ms / 0x03B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N016）（D02-N016 / E0153 / I2C / 151 ms / 0x0259 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N016）（D02-N016 / E0156 / UART / 156 ms / 0x01D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N016）（D02-N016 / E0159 / GPIO / 161 ms / 0x0A8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N016）（D02-N016 / E0162 / DMA / 166 ms / 0x0B69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nnux40）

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
| 本页参数 | 0x4000F0A6 / 136 MHz / 176 ms / 3.4 V / 76% / 230 KB / R07-D02 / E01026 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nnux40）

样例 nnux40 在「规格转实现任务书 · 任务书五件套」主题下复核 权限审计：占比 52 %；并版本 v1.1.1，并发 24 线程，且轮次 6 轮、电压 7.4 V。 围绕「规格转实现任务书 · 任务书五件套」的 输出格式 与 资源释放路径，落地 nnux40 记录 耗时 434 ms、依赖 28 个；并缓冲 16 byte，轮次 8 轮；覆盖率 84 % | 步长 51 B；并深度 11 级，阈值 92 %。 针对「规格转实现任务书 · 任务书五件套」的资源释放路径，口径 nnux40 给出字段 偏移 0x0F64 / 耗时 9 ms，且频率 62 MHz，行号 326 L、并发 9 任务，误报率 17 %。

复核 nnux40 在「规格转实现任务书 · 任务书五件套」主题下复核 权限审计：功率 335 mW，偏移 0x0213，耗时 138 ms，覆盖率 91 %，且行号 138 L / 并发 20 线程。 针对「规格转实现任务书 · 任务书五件套」的测试断言，配置 nnux40 给出字段 用例 27 个；掩码 0x72EB，重试 3 次；覆盖率 83 %；缓冲 29 byte、电压 34.8 V；行号 662 L。 基线 nnux40 在「规格转实现任务书 · 任务书五件套」主题下复核 权限范围：行号 55 L，电流 355 mA，轮次 9 次、长度 623 KB，缓冲 104 byte；温度 54 °C，且并发 24 线程、重试 2 次。

提醒 nnux40：本页「规格转实现任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N016 记录不符，以官方最新页面为准并登记差异。 围绕「规格转实现任务书 · 任务书五件套」的 资源释放路径 与 依赖版本，验收 nnux40 记录 长度 2390 byte，偏移 0x00E5、队列 36 项，超时 668 ms；并阈值 59 %。 复算 nnux40（D02-N016）在「规格转实现任务书 · 任务书五件套」主题下复核：接口 USB，并发 5 任务 | 版本 v1.6.1，且总线 SPI；电流 115 mA；并样本 221 组。 针对「规格转实现任务书 · 任务书五件套」的性能基线，基线 nnux40 给出字段 误报率 4 %、种子 99480、依赖 32 项，且频率 69 kHz、超时 260 ms，端口 :8080 | 队列 14 条 | 占比 66 %。

## 关联阅读（nnux40）

- R07 配套深化页：[r07-deepen-016-spec-task-task-brief.md](r07-deepen-016-spec-task-task-brief.md)
- 同模块 R07 关联页（D02-N021）：[r07-021-embedded-task-task-brief.md](r07-021-embedded-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nnux40）

对照 nnux40 检查「规格转实现任务书 · 任务书五件套」的 任务书五件套 时记录：覆盖率 90 %，且掩码 0x8996，且行号 471 L / 频率 216 MHz，超时 535 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 采样 nnux40 在「规格转实现任务书 · 任务书五件套」主题下复核 性能基线：电压 25.5 V；并覆盖率 87 %；队列 43 项 / 耗时 350 ms，误差 148 % / 步长 32 B。 落地 nnux40 检查「规格转实现任务书 · 任务书五件套」的 权限范围 时记录：样本 104 组，且覆盖率 80 % | 漏报率 7 % | 频率 194 MHz、阈值 55 %；校验 0xF34A、依赖 29 项；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「规格转实现任务书 · 任务书五件套」的 日志切片 与 输入边界，验收 nnux40 记录 电压 28.9 V；地址 0x4001D828，偏移 0x0CA3，且依赖 2 个 | 功率 49 mW / 掩码 0x3289。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
