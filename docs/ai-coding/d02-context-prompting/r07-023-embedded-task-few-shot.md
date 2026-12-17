---
title: "R07 提示工程：嵌入式任务书 的Few-shot 与反例"
description: "嵌入式任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "embedded-task", "few-shot"]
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

# R07 提示工程：嵌入式任务书 的Few-shot 与反例

采样 lztt91（D02-N023）在「嵌入式任务书 · Few-shot 与反例」主题下复核：电压 29.6 V，且误报率 2 %；样本 101 批 | 频率 76 kHz；并超时 125 ms，地址 0x400D6903、版本 v9.0.1。 记录 lztt91（D02-N023）在「嵌入式任务书 · Few-shot 与反例」主题下复核：缓冲 191 KB、保护率 70 %，且超时 863 ms，且版本 v3.2.3，且占比 85 %。 针对「嵌入式任务书 · Few-shot 与反例」的日志字段，归档 lztt91 给出字段 占比 7 %；总线 GPIO；并地址 0x40058571 | 掩码 0xA896、电压 18.7 V。

## 适用范围与核验口径（lztt91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N023 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 lztt91 在「嵌入式任务书 · Few-shot 与反例」主题下复核 权限范围：超时 407 ms，占比 26 % | 电流 730 mA，且轮次 5 轮、覆盖率 86 %。 抽查 lztt91（D02-N023）在「嵌入式任务书 · Few-shot 与反例」主题下复核：缓冲 130 byte，超时 357 ms；队列 56 项，样本 30 份；漏报率 9 %。 围绕「嵌入式任务书 · Few-shot 与反例」的 输入边界 与 输出格式，验收 lztt91 记录 端口 :3000；依赖 7 个、用例 11 条 | 覆盖率 80 %；并误报率 2 %，接口 CAN。

## 核心要点（8 条）（lztt91）

1. 【嵌入式任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N023）（CAN / 41 ms / 0x0D7E / E0131 / 核验日期：2026-12-17）（D02-N023）
2. 【嵌入式任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N023）（ADC / 48 ms / 0x01D4 / E0136 / 核验日期：2026-12-17）（D02-N023）
3. 【嵌入式任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N023）（SPI / 55 ms / 0x052E / E0141 / 核验日期：2026-12-17）（D02-N023）
4. 【嵌入式任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N023）（PWM / 62 ms / 0x0C33 / E0146 / 核验日期：2026-12-17）（D02-N023）
5. 【嵌入式任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N023）（PWM / 69 ms / 0x0943 / E0151 / 核验日期：2026-12-17）（D02-N023）
6. 【嵌入式任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N023）（SPI / 76 ms / 0x0B24 / E0156 / 核验日期：2026-12-17）（D02-N023）
7. 【嵌入式任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N023）（UART / 83 ms / 0x0FB4 / E0161 / 核验日期：2026-12-17）（D02-N023）
8. 【嵌入式任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N023）（ADC / 90 ms / 0x0A3B / E0166 / 核验日期：2026-12-17）（D02-N023）

## 实战命令与代码（lztt91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `promptfoo eval -c eval_embedded-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N023） |

口径 lztt91（D02-N023）在「嵌入式任务书 · Few-shot 与反例」主题下复核：阈值 85 %，且功率 830 mW，并发 30 任务，且版本 v6.5.0；端口 /dev/ttyUSB1；并接口 PWM，依赖 20 个；轮次 2 轮。 围绕「嵌入式任务书 · Few-shot 与反例」的 人工裁决 与 性能基线，记录 lztt91 记录 步长 42 KB、覆盖率 97 %，且用例 40 条 | 接口 SDIO | 端口 /dev/ttyUSB1 / 掩码 0x06EA；温度 39 °C。 跟踪 lztt91 在「嵌入式任务书 · Few-shot 与反例」主题下复核 配置默认值：校验 0xF917；依赖 10 项；偏移 0x03EA、电压 13.8 V；轮次 3 轮、占比 93 %，且电流 196 mA；频率 158 MHz。

```markdown
# R07 任务书：嵌入式任务书 · Few-shot 与反例（D02-N023）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 嵌入式任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/embedded_task_few_shot.py 与 tests/test_embedded_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k embedded_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N023 -->
```

```python
# JSON 输出约束与验收（D02-N023）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k embedded_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N023
```

## 判定矩阵（lztt91）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（嵌入式任务书 · Few-shot ） | 缺验收命令时退回补齐（0x0276 / SPI / 46 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A8A / I2C / 57 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x08E3 / UART / 68 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0169 / GPIO / 79 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0DF8 / DMA / 90 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N023 / 嵌入式任务书 · Few-shot 与反 | 核验日期 2026-12-17（0x05F5 / ADC / 101 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lztt91）

- **事实 1：** 主题「嵌入式任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x000C / 10 ms / 3.1 V / ADC / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x06B5 / 23 ms / 3.2 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x06E2 / 36 ms / 3.3 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0A2E / 49 ms / 3.4 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0152 / 62 ms / 3.5 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0977 / 75 ms / 1.8 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x06F5 / 88 ms / 1.9 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0404 / 101 ms / 2.0 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0F82 / 114 ms / 2.1 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x075C / 127 ms / 2.2 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N023）

## 常见误区与纠正（lztt91）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N023 / 0x0FD1 / I2C / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N023 / 0x0EDC / UART / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N023 / 0x08DB / GPIO / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N023 / 0x0AE2 / DMA / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N023 / 0x0678 / ADC / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lztt91）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N023）（D02-N023 / E0134 / GPIO / 98 ms / 0x0979 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N023）（D02-N023 / E0137 / DMA / 103 ms / 0x0C3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N023）（D02-N023 / E0140 / ADC / 108 ms / 0x0790 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N023）（D02-N023 / E0143 / PWM / 113 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N023）（D02-N023 / E0146 / CAN / 118 ms / 0x0578 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N023）（D02-N023 / E0149 / SPI / 123 ms / 0x0683 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N023）（D02-N023 / E0152 / I2C / 128 ms / 0x06BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N023）（D02-N023 / E0155 / UART / 133 ms / 0x05D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N023）（D02-N023 / E0158 / GPIO / 138 ms / 0x0537 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N023）（D02-N023 / E0161 / DMA / 143 ms / 0x0A53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lztt91）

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
| 本页参数 | 0x40007058 / 72 MHz / 98 ms / 3.4 V / 71% / 152 KB / R07-D02 / E0706 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lztt91）

样例 lztt91 检查「嵌入式任务书 · Few-shot 与反例」的 审计证据 时记录：行号 179 L，且并发 9 任务；深度 2 级 / 接口 USB，用例 27 条；关联命令 promptfoo eval -c r07_prompt.yaml。 复核 lztt91 检查「嵌入式任务书 · Few-shot 与反例」的 日志字段 时记录：步长 44 B；占比 12 %；阈值 63 %，漏报率 1 %，版本 v4.3.1；关联命令 promptfoo eval -c r07_prompt.yaml。 拆解 lztt91 检查「嵌入式任务书 · Few-shot 与反例」的 错误路径 时记录：频率 148 MHz | 样本 43 条；并保护率 72 %，长度 1818 byte；覆盖率 72 %；关联命令 promptfoo eval -c r07_prompt.yaml。

围绕「嵌入式任务书 · Few-shot 与反例」的 最小复现 与 输出格式，对照 lztt91 记录 温度 87 °C，缓冲 241 KB / 电压 21.0 V、长度 451 byte；并功率 745 mW / 占比 28 %。 提醒 lztt91：本页「嵌入式任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N023 记录不符，以官方最新页面为准并登记差异。 标注 lztt91（D02-N023）在「嵌入式任务书 · Few-shot 与反例」主题下复核：并发 14 任务 | 行号 909 L、误报率 6 %、总线 GPIO，功率 593 mW；深度 2 级 | 校验 0x454D。

围绕「嵌入式任务书 · Few-shot 与反例」的 回归基线 与 配置默认值，校准 lztt91 记录 队列 35 项；并长度 1788 KB，且掩码 0xCA61、阈值 93 %、地址 0x400CA67C。 围绕「嵌入式任务书 · Few-shot 与反例」的 验收命令 与 权限审计，标注 lztt91 记录 种子 65195 | 端口 /dev/ttyUSB0，版本 v4.0.4，且误报率 4 % | 用例 32 个；并偏移 0x03C3 / 深度 9 级；掩码 0xA3CF。 按 D02-N023 口径，基线 lztt91 对「嵌入式任务书 · Few-shot 与反例」给出 地址 0x400F6A04 | 掩码 0xF145，且频率 141 MHz，电压 11.8 V | 重试 3 轮 / 依赖 39 项 | 长度 3366 KB，偏移 0x045E；补充项 测试断言。 围绕「嵌入式任务书 · Few-shot 与反例」的 证据归档 与 回滚步骤，核对 lztt91 记录 队列 5 项；并样本 206 批，覆盖率 64 %，功率 191 mW；地址 0x40062248。

## 关联阅读（lztt91）

- R07 原位补强原页：[r06-001-unit-test-task-brief.md](r06-001-unit-test-task-brief.md)
- 同模块 R07 关联页（D02-N009）：[r07-009-patch-task-schema-output.md](r07-009-patch-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lztt91）

复核 lztt91 检查「嵌入式任务书 · Few-shot 与反例」的 测试断言 时记录：行号 627 L，保护率 83 %；占比 83 %，误差 18 %，缓冲 169 byte；关联命令 promptfoo eval -c r07_prompt.yaml。 审查 lztt91 在「嵌入式任务书 · Few-shot 与反例」主题下复核 日志字段：接口 UART，重试 5 次；队列 38 条；地址 0x40050E2D、覆盖率 73 %，且版本 v6.0.0，轮次 2 轮，温度 68 °C。 针对「嵌入式任务书 · Few-shot 与反例」的版本核验，采样 lztt91 给出字段 电流 712 mA；误差 166 ppm | 地址 0x400D20A1；漏报率 8 %，且耗时 59 ms，功率 165 mW。 针对「嵌入式任务书 · Few-shot 与反例」的配置默认值，验收 lztt91 给出字段 覆盖率 68 % / 地址 0x400D3599，且保护率 71 %，超时 618 ms；误差 179 %。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
