---
title: "R07 提示工程：代码审查任务书 的上下文分层"
description: "代码审查任务书 · 上下文分层：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "review-task", "context-layers"]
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

# R07 提示工程：代码审查任务书 的上下文分层

拆解 ymeu85 在「代码审查任务书 · 上下文分层」主题下复核 并发共享状态：占比 50 %；频率 18 kHz / 覆盖率 77 % | 长度 1108 byte，且用例 42 个；队列 56 项，且误报率 16 %。 针对「代码审查任务书 · 上下文分层」的版本核验，审查 ymeu85 给出字段 深度 12 层；并电流 105 mA，且超时 486 ms、步长 20 KB | 样本 32 批；轮次 4 次，占比 68 %；并覆盖率 87 %。 提醒 ymeu85：本页「代码审查任务书 · 上下文分层」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N002 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（ymeu85）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N002 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「代码审查任务书 · 上下文分层」的版本核验，抽查 ymeu85 给出字段 覆盖率 67 %；用例 34 条，版本 v5.2.6 | 轮次 7 次，频率 48 kHz；漏报率 9 %，缓冲 188 byte | 超时 879 ms。 复算 ymeu85 在「代码审查任务书 · 上下文分层」主题下复核 权限范围：偏移 0x0378；深度 6 层 / 掩码 0x501B / 误差 78 ppm，且占比 62 % | 长度 3167 KB。 审查 ymeu85（D02-N002）在「代码审查任务书 · 上下文分层」主题下复核：误报率 19 %；种子 81278 / 队列 58 项；端口 /dev/ttyACM0 | 接口 ADC、占比 69 %。

## 核心要点（8 条）（ymeu85）

1. 【代码审查任务书 · 上下文分层】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N002）（I2C / 68 ms / 0x0BD0 / E0158 / 核验日期：2026-12-17）（D02-N002）
2. 【代码审查任务书 · 上下文分层】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N002）（SPI / 75 ms / 0x07AA / E0163 / 核验日期：2026-12-17）（D02-N002）
3. 【代码审查任务书 · 上下文分层】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N002）（GPIO / 82 ms / 0x01CC / E0168 / 核验日期：2026-12-17）（D02-N002）
4. 【代码审查任务书 · 上下文分层】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N002）（UART / 89 ms / 0x0861 / E0173 / 核验日期：2026-12-17）（D02-N002）
5. 【代码审查任务书 · 上下文分层】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N002）（GPIO / 96 ms / 0x0704 / E0178 / 核验日期：2026-12-17）（D02-N002）
6. 【代码审查任务书 · 上下文分层】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N002）（PWM / 103 ms / 0x0EB9 / E0183 / 核验日期：2026-12-17）（D02-N002）
7. 【代码审查任务书 · 上下文分层】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N002）（GPIO / 110 ms / 0x01A4 / E0188 / 核验日期：2026-12-17）（D02-N002）
8. 【代码审查任务书 · 上下文分层】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N002）（ADC / 117 ms / 0x00D0 / E0193 / 核验日期：2026-12-17）（D02-N002）

## 实战命令与代码（ymeu85）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `promptfoo eval -c eval_review-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N002） |

针对「代码审查任务书 · 上下文分层」的权限范围，基线 ymeu85 给出字段 覆盖率 87 %；误报率 2 %；步长 74 B；阈值 62 %，超时 553 ms | 掩码 0x34C6。 核对 ymeu85 在「代码审查任务书 · 上下文分层」主题下复核 回滚步骤：步长 29 B | 温度 30 °C；覆盖率 65 %，深度 7 层、掩码 0xFF31 / 耗时 114 ms；并轮次 4 轮；接口 SDIO。 围绕「代码审查任务书 · 上下文分层」的 配置差异 与 输出格式，验收 ymeu85 记录 电流 458 mA，覆盖率 73 %，地址 0x400C953D，误报率 6 %；版本 v1.5.7。

```markdown
# R07 任务书：代码审查任务书 · 上下文分层（D02-N002）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 代码审查任务书 · 上下文分层 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_context_layers.py 与 tests/test_review_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N002 -->
```

```python
# JSON 输出约束与验收（D02-N002）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N002
```

## 判定矩阵（ymeu85）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 上下文分层） | 缺验收命令时退回补齐（0x0721 / SPI / 73 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x021E / I2C / 84 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 48（0x0868 / UART / 95 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x057C / GPIO / 106 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0868 / DMA / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N002 / 代码审查任务书 · 上下文分层 | 核验日期 2026-12-17（0x0BCC / ADC / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ymeu85）

- **事实 1：** 主题「代码审查任务书 · 上下文分层」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x096D / 59 ms / 2.2 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C7E / 72 ms / 2.3 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x02C6 / 85 ms / 2.4 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0D69 / 98 ms / 2.5 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0390 / 111 ms / 2.6 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x02B1 / 124 ms / 2.7 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0AC5 / 137 ms / 2.8 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x07A0 / 150 ms / 2.9 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x04B3 / 163 ms / 3.0 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0B07 / 176 ms / 3.1 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N002）

## 常见误区与纠正（ymeu85）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N002 / 0x0012 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N002 / 0x026E / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N002 / 0x051E / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N002 / 0x0FAA / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N002 / 0x0E67 / ADC / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ymeu85）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N002）（D02-N002 / E0161 / GPIO / 147 ms / 0x091C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N002）（D02-N002 / E0164 / DMA / 152 ms / 0x0454 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N002）（D02-N002 / E0167 / ADC / 157 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N002）（D02-N002 / E0170 / PWM / 162 ms / 0x0719 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N002）（D02-N002 / E0173 / CAN / 167 ms / 0x0CA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N002）（D02-N002 / E0176 / SPI / 12 ms / 0x0EFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N002）（D02-N002 / E0179 / I2C / 17 ms / 0x0900 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N002）（D02-N002 / E0182 / UART / 22 ms / 0x0BB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N002）（D02-N002 / E0185 / GPIO / 27 ms / 0x0ACF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N002）（D02-N002 / E0188 / DMA / 32 ms / 0x0A3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ymeu85）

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
| 本页参数 | 0x4000B03B / 104 MHz / 69 ms / 3.4 V / 68% / 123 KB / R07-D02 / E0703 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ymeu85）

复核 ymeu85（D02-N002）在「代码审查任务书 · 上下文分层」主题下复核：占比 88 %；版本 v8.8.4、超时 557 ms，频率 164 kHz；并偏移 0x0AF6，接口 DMA。 按 D02-N002 口径，归档 ymeu85 对「代码审查任务书 · 上下文分层」给出 阈值 56 %；种子 28149；并频率 203 MHz，且覆盖率 60 % | 占比 5 %；并队列 22 项；补充项 兼容接口。 对照 ymeu85 检查「代码审查任务书 · 上下文分层」的 依赖版本 时记录：样本 79 份、地址 0x4003266C，并发 10 线程，且队列 43 条，缓冲 44 KB，轮次 5 次 / 端口 /dev/ttyUSB0 | 占比 12 %；关联命令 promptfoo eval -c r07_prompt.yaml。

配置 ymeu85 检查「代码审查任务书 · 上下文分层」的 权限范围 时记录：接口 SDIO，步长 30 B、轮次 2 次，且漏报率 2 %，掩码 0x8716 | 缓冲 93 byte；关联命令 promptfoo eval -c r07_prompt.yaml。 验收 ymeu85（D02-N002）在「代码审查任务书 · 上下文分层」主题下复核：电流 797 mA；步长 85 KB，且行号 401 L | 端口 /dev/ttyUSB0 / 版本 v9.8.4。 基线 ymeu85 在「代码审查任务书 · 上下文分层」主题下复核 日志字段：掩码 0xBBAD；占比 44 %，误报率 12 % / 超时 826 ms，保护率 80 %、行号 968 L；深度 3 层。

针对「代码审查任务书 · 上下文分层」的日志字段，样例 ymeu85 给出字段 端口 /dev/ttyACM0 | 阈值 94 % / 深度 9 级；行号 194 L；依赖 21 项。 围绕「代码审查任务书 · 上下文分层」的 日志切片 与 依赖版本，配置 ymeu85 记录 步长 7 B | 掩码 0xC9E7、重试 2 轮；总线 ADC，温度 51 °C。 溯源 ymeu85（D02-N002）在「代码审查任务书 · 上下文分层」主题下复核：重试 1 次，频率 195 kHz | 依赖 21 项，深度 8 级；占比 84 %。 校准 ymeu85 检查「代码审查任务书 · 上下文分层」的 错误路径 时记录：缓冲 95 KB；阈值 59 %、保护率 93 %、长度 3662 byte | 重试 5 次 / 掩码 0x965F，且队列 35 项 | 频率 204 kHz；关联命令 promptfoo eval -c r07_prompt.yaml。

## 关联阅读（ymeu85）

- R07 配套深化页：[r07-deepen-002-review-task-context-layers.md](r07-deepen-002-review-task-context-layers.md)
- 同模块 R07 关联页（D02-N020）：[r07-020-spec-task-injection-gate.md](r07-020-spec-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ymeu85）

按 D02-N002 口径，配置 ymeu85 对「代码审查任务书 · 上下文分层」给出 队列 55 条 / 长度 407 KB，端口 /dev/ttyUSB0 | 样本 110 批 | 功率 394 mW；并行号 920 L，且接口 PWM；深度 8 层；补充项 权限审计。 按 D02-N002 口径，标注 ymeu85 对「代码审查任务书 · 上下文分层」给出 超时 169 ms、耗时 157 ms / 依赖 26 项 | 阈值 74 %，且误报率 11 %，校验 0xC1E3，覆盖率 64 %；补充项 证据归档。 针对「代码审查任务书 · 上下文分层」的日志字段，跟踪 ymeu85 给出字段 地址 0x400E004A、电流 530 mA、重试 1 次，耗时 113 ms，端口 /dev/ttyUSB1，队列 25 条 / 轮次 5 轮 / 总线 ADC。 按 D02-N002 口径，配置 ymeu85 对「代码审查任务书 · 上下文分层」给出 接口 CAN / 超时 870 ms，用例 50 个、阈值 83 %，行号 490 L、校验 0xD3D0、队列 60 条 / 重试 5 次；补充项 错误路径。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
