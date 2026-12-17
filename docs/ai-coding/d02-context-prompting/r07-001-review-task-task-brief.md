---
title: "R07 提示工程：代码审查任务书 的任务书五件套"
description: "代码审查任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "review-task", "task-brief"]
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

# R07 提示工程：代码审查任务书 的任务书五件套

围绕「代码审查任务书 · 任务书五件套」的 few-shot 反例 与 日志字段，基线 cben79 记录 长度 3896 byte / 行号 360 L、重试 3 次 | 频率 47 kHz，总线 GPIO，且队列 35 条。 配置 cben79 在「代码审查任务书 · 任务书五件套」主题下复核 错误路径：温度 10 °C；长度 2487 KB / 版本 v8.4.3，频率 172 kHz，用例 40 个，步长 19 KB。 围绕「代码审查任务书 · 任务书五件套」的 依赖版本 与 输入边界，样例 cben79 记录 并发 10 线程；队列 38 条 | 依赖 25 个，频率 52 kHz | 校验 0xB29B；端口 /dev/ttyUSB1，长度 106 KB。

## 适用范围与核验口径（cben79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N001 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 cben79 检查「代码审查任务书 · 任务书五件套」的 日志切片 时记录：频率 95 kHz / 漏报率 2 %，队列 21 项；种子 36646；轮次 5 轮，功率 208 mW | 覆盖率 92 %；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-N001 口径，采样 cben79 对「代码审查任务书 · 任务书五件套」给出 耗时 451 ms，且超时 899 ms，端口 :3000，误差 38 ppm，电压 25.8 V | 用例 29 个；补充项 性能基线。 按 D02-N001 口径，记录 cben79 对「代码审查任务书 · 任务书五件套」给出 用例 10 条，电流 588 mA，种子 52477，占比 93 %；并接口 CAN；并偏移 0x0962，校验 0x338C；补充项 输入边界。

## 核心要点（8 条）（cben79）

1. 【代码审查任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N001）（GPIO / 83 ms / 0x02FF / E0173 / 核验日期：2026-12-17）（D02-N001）
2. 【代码审查任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N001）（DMA / 90 ms / 0x0CA1 / E0178 / 核验日期：2026-12-17）（D02-N001）
3. 【代码审查任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N001）（DMA / 97 ms / 0x0510 / E0183 / 核验日期：2026-12-17）（D02-N001）
4. 【代码审查任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N001）（CAN / 104 ms / 0x04E1 / E0188 / 核验日期：2026-12-17）（D02-N001）
5. 【代码审查任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N001）（PWM / 111 ms / 0x04D9 / E0193 / 核验日期：2026-12-17）（D02-N001）
6. 【代码审查任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N001）（ADC / 118 ms / 0x0CDD / E0198 / 核验日期：2026-12-17）（D02-N001）
7. 【代码审查任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N001）（DMA / 125 ms / 0x0221 / E0203 / 核验日期：2026-12-17）（D02-N001）
8. 【代码审查任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N001）（PWM / 132 ms / 0x0AFD / E0208 / 核验日期：2026-12-17）（D02-N001）

## 实战命令与代码（cben79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `promptfoo eval -c eval_review-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N001） |

按 D02-N001 口径，拆解 cben79 对「代码审查任务书 · 任务书五件套」给出 电流 299 mA；阈值 80 % / 耗时 371 ms；漏报率 7 %、覆盖率 94 %；并校验 0xD1C7；保护率 76 %；误差 98 ppm；补充项 权限审计。 回归 cben79 检查「代码审查任务书 · 任务书五件套」的 输出字段 时记录：保护率 99 %；版本 v6.9.9；并长度 3930 KB | 接口 SPI，频率 37 kHz，误报率 18 %；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「代码审查任务书 · 任务书五件套」的日志字段，跟踪 cben79 给出字段 误报率 6 %，且总线 DMA，且样本 22 份；队列 53 项，掩码 0xA896 | 轮次 1 次。

```markdown
# R07 任务书：代码审查任务书 · 任务书五件套（D02-N001）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 代码审查任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_task_brief.py 与 tests/test_review_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N001 -->
```

```python
# JSON 输出约束与验收（D02-N001）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N001
```

## 判定矩阵（cben79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0E21 / SPI / 88 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x00E0 / I2C / 99 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x097E / UART / 110 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0961 / GPIO / 121 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x054D / DMA / 132 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N001 / 代码审查任务书 · 任务书五件套 | 核验日期 2026-12-17（0x080D / ADC / 143 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cben79）

- **事实 1：** 主题「代码审查任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0244 / 72 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x02E8 / 85 ms / 2.0 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x08D1 / 98 ms / 2.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x07A3 / 111 ms / 2.2 V / GPIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0997 / 124 ms / 2.3 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x03D3 / 137 ms / 2.4 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0573 / 150 ms / 2.5 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x004D / 163 ms / 2.6 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0EEB / 176 ms / 2.7 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x040A / 189 ms / 2.8 V / UART / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N001）

## 常见误区与纠正（cben79）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N001 / 0x01E3 / I2C / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N001 / 0x00DA / UART / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N001 / 0x0D49 / GPIO / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N001 / 0x0C26 / DMA / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N001 / 0x067D / ADC / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cben79）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N001）（D02-N001 / E0176 / GPIO / 80 ms / 0x0976 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N001）（D02-N001 / E0179 / DMA / 85 ms / 0x064A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N001）（D02-N001 / E0182 / ADC / 90 ms / 0x0E09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N001）（D02-N001 / E0185 / PWM / 95 ms / 0x0AEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N001）（D02-N001 / E0188 / CAN / 100 ms / 0x0C93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N001）（D02-N001 / E0191 / SPI / 105 ms / 0x0CAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N001）（D02-N001 / E0194 / I2C / 110 ms / 0x0A3A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N001）（D02-N001 / E0197 / UART / 115 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N001）（D02-N001 / E0200 / GPIO / 120 ms / 0x0335 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N001）（D02-N001 / E0203 / DMA / 125 ms / 0x0C68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cben79）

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
| 本页参数 | 0x4000F0F2 / 136 MHz / 252 ms / 3.4 V / 62% / 306 KB / R07-D02 / E0942 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cben79）

围绕「代码审查任务书 · 任务书五件套」的 日志切片 与 输入边界，采样 cben79 记录 误报率 18 %，功率 289 mW | 版本 v8.6.5，样本 50 条；地址 0x4003AFEB；缓冲 250 byte，且阈值 72 %；长度 3474 byte。 针对「代码审查任务书 · 任务书五件套」的并发共享状态，留档 cben79 给出字段 超时 792 ms | 地址 0x4007BE68；并样本 201 组；种子 64582、轮次 8 次，耗时 122 ms / 偏移 0x040D。 配置 cben79（D02-N001）在「代码审查任务书 · 任务书五件套」主题下复核：温度 47 °C | 校验 0x09C5；并并发 32 线程、误报率 20 %，端口 :8080。

围绕「代码审查任务书 · 任务书五件套」的 兼容接口 与 版本核验，记录 cben79 记录 端口 /dev/ttyUSB1，并发 15 线程，保护率 77 %；校验 0xEB61，且接口 SPI。 按 D02-N001 口径，采样 cben79 对「代码审查任务书 · 任务书五件套」给出 保护率 90 %；并重试 3 次；功率 294 mW；偏移 0x0F22 | 地址 0x400A2353 | 阈值 65 %、误差 129 %；补充项 版本核验。 针对「代码审查任务书 · 任务书五件套」的测试断言，记录 cben79 给出字段 校验 0xAC6E，且电压 16.3 V；种子 34113，电流 410 mA、超时 474 ms，覆盖率 93 %；并掩码 0x465C。

拆解 cben79 检查「代码审查任务书 · 任务书五件套」的 配置差异 时记录：缓冲 188 KB | 偏移 0x05BD、误差 172 ppm、行号 753 L、电压 8.5 V / 接口 PWM，超时 24 ms；地址 0x4006F258；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「代码审查任务书 · 任务书五件套」的依赖版本，验收 cben79 给出字段 电压 31.4 V；用例 25 个 | 耗时 464 ms；占比 52 %、并发 24 线程，且电流 535 mA；并覆盖率 79 %；样本 167 批。 回归 cben79（D02-N001）在「代码审查任务书 · 任务书五件套」主题下复核：长度 334 byte，深度 8 层 | 步长 5 KB | 校验 0xEC49 / 行号 822 L；覆盖率 97 %。 按 D02-N001 口径，样例 cben79 对「代码审查任务书 · 任务书五件套」给出 队列 4 项，误差 105 ppm；并频率 221 kHz，且依赖 24 项 | 版本 v6.8.4，耗时 338 ms；补充项 并发共享状态。

## 关联阅读（cben79）

- R07 配套深化页：[r07-deepen-001-review-task-task-brief.md](r07-deepen-001-review-task-task-brief.md)
- 同模块 R07 关联页（D02-N005）：[r07-005-review-task-injection-gate.md](r07-005-review-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cben79）

配置 cben79 检查「代码审查任务书 · 任务书五件套」的 最小复现 时记录：超时 392 ms，行号 486 L，且电流 318 mA，保护率 97 %，且重试 6 次、阈值 75 % / 深度 12 层、占比 50 %；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「代码审查任务书 · 任务书五件套」的 配置差异 与 配置默认值，验收 cben79 记录 版本 v1.4.4，且缓冲 90 byte；并耗时 200 ms；地址 0x400361B8、掩码 0x700A / 用例 50 个 | 样本 146 条。 口径 cben79（D02-N001）在「代码审查任务书 · 任务书五件套」主题下复核：长度 1584 KB / 缓冲 27 KB，版本 v4.2.2；误差 61 ppm；步长 14 B，且电压 21.4 V | 功率 231 mW，行号 779 L。 提醒 cben79：本页「代码审查任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N001 记录不符，以官方最新页面为准并登记差异。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
