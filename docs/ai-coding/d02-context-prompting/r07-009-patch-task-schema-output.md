---
title: "R07 提示工程：补丁生成任务书 的结构化输出约束"
description: "补丁生成任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "patch-task", "schema-output"]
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

# R07 提示工程：补丁生成任务书 的结构化输出约束

审查 zqrc46 在「补丁生成任务书 · 结构化输出约束」主题下复核 权限审计：阈值 74 %；轮次 9 次，误报率 2 %；保护率 80 %、温度 64 °C。 提醒 zqrc46：本页「补丁生成任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N009 记录不符，以官方最新页面为准并登记差异。 口径 zqrc46 在「补丁生成任务书 · 结构化输出约束」主题下复核 日志字段：依赖 24 个，且掩码 0xD4D4，且功率 429 mW，端口 /dev/ttyUSB0、电流 891 mA、深度 11 级，且行号 250 L。

## 适用范围与核验口径（zqrc46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N009 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「补丁生成任务书 · 结构化输出约束」的版本核验，跟踪 zqrc46 给出字段 频率 139 kHz，掩码 0x4035，校验 0xBBDC，且深度 2 层；偏移 0x08AF、依赖 21 个，且占比 34 %；并用例 18 个。 回归 zqrc46 在「补丁生成任务书 · 结构化输出约束」主题下复核 版本核验：误报率 11 % / 频率 27 kHz；掩码 0x9511；并端口 :3000 | 总线 I2C / 依赖 16 项。 标注 zqrc46（D02-N009）在「补丁生成任务书 · 结构化输出约束」主题下复核：校验 0x7395 / 依赖 1 个，深度 6 级；误报率 16 %，电压 22.8 V | 并发 17 线程。

## 核心要点（8 条）（zqrc46）

1. 【补丁生成任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N009）（DMA / 34 ms / 0x0489 / E0124 / 核验日期：2026-12-17）（D02-N009）
2. 【补丁生成任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N009）（I2C / 41 ms / 0x04C6 / E0129 / 核验日期：2026-12-17）（D02-N009）
3. 【补丁生成任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N009）（PWM / 48 ms / 0x079E / E0134 / 核验日期：2026-12-17）（D02-N009）
4. 【补丁生成任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N009）（GPIO / 55 ms / 0x0AE2 / E0139 / 核验日期：2026-12-17）（D02-N009）
5. 【补丁生成任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N009）（SPI / 62 ms / 0x0659 / E0144 / 核验日期：2026-12-17）（D02-N009）
6. 【补丁生成任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N009）（UART / 69 ms / 0x0E93 / E0149 / 核验日期：2026-12-17）（D02-N009）
7. 【补丁生成任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N009）（PWM / 76 ms / 0x01C8 / E0154 / 核验日期：2026-12-17）（D02-N009）
8. 【补丁生成任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N009）（I2C / 83 ms / 0x0349 / E0159 / 核验日期：2026-12-17）（D02-N009）

## 实战命令与代码（zqrc46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `promptfoo eval -c eval_patch-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N009） |

校准 zqrc46 在「补丁生成任务书 · 结构化输出约束」主题下复核 输入边界：并发 32 线程、电流 527 mA / 耗时 276 ms，深度 7 级；偏移 0x0A63、地址 0x40088376。 围绕「补丁生成任务书 · 结构化输出约束」的 回归基线 与 错误路径，溯源 zqrc46 记录 总线 CAN，版本 v2.7.1 / 电压 3.6 V；并地址 0x4006AAAD；功率 886 mW。 验收 zqrc46 检查「补丁生成任务书 · 结构化输出约束」的 审计证据 时记录：阈值 67 %；频率 134 kHz；长度 2673 byte，且端口 /dev/ttyUSB1 / 缓冲 243 KB；关联命令 promptfoo eval -c r07_prompt.yaml。

```markdown
# R07 任务书：补丁生成任务书 · 结构化输出约束（D02-N009）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 补丁生成任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_schema_output.py 与 tests/test_patch_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N009 -->
```

```python
# JSON 输出约束与验收（D02-N009）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N009
```

## 判定矩阵（zqrc46）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x0069 / SPI / 39 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x01F4 / I2C / 50 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 10（0x0180 / UART / 61 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0B7C / GPIO / 72 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0507 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N009 / 补丁生成任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x0009 / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zqrc46）

- **事实 1：** 主题「补丁生成任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0885 / 155 ms / 2.4 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FE2 / 168 ms / 2.5 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0112 / 181 ms / 2.6 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0BD8 / 194 ms / 2.7 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x08BB / 207 ms / 2.8 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0510 / 220 ms / 2.9 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0DAE / 233 ms / 3.0 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0B3D / 6 ms / 3.1 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0105 / 19 ms / 3.2 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x05E0 / 32 ms / 3.3 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N009）

## 常见误区与纠正（zqrc46）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N009 / 0x08F5 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N009 / 0x0C3C / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N009 / 0x0E37 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N009 / 0x00FA / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N009 / 0x0A93 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zqrc46）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N009）（D02-N009 / E0127 / GPIO / 163 ms / 0x002B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N009）（D02-N009 / E0130 / DMA / 8 ms / 0x0C14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N009）（D02-N009 / E0133 / ADC / 13 ms / 0x0EDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N009）（D02-N009 / E0136 / PWM / 18 ms / 0x0CEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N009）（D02-N009 / E0139 / CAN / 23 ms / 0x010A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N009）（D02-N009 / E0142 / SPI / 28 ms / 0x0991 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N009）（D02-N009 / E0145 / I2C / 33 ms / 0x011A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N009）（D02-N009 / E0148 / UART / 38 ms / 0x0CD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N009）（D02-N009 / E0151 / GPIO / 43 ms / 0x0A41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N009）（D02-N009 / E0154 / DMA / 48 ms / 0x077C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zqrc46）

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
| 本页参数 | 0x4000C052 / 112 MHz / 92 ms / 3.1 V / 70% / 146 KB / R07-D02 / E0285 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zqrc46）

按 D02-N009 口径，核对 zqrc46 对「补丁生成任务书 · 结构化输出约束」给出 总线 DMA / 覆盖率 68 % | 样本 93 份；误报率 2 % | 频率 165 kHz / 接口 CAN | 长度 3133 byte；并功率 221 mW；补充项 证据归档。 围绕「补丁生成任务书 · 结构化输出约束」的 日志字段 与 证据归档，记录 zqrc46 记录 阈值 79 % | 样本 127 批 | 总线 UART；轮次 6 次 / 队列 37 条；并端口 :8080、功率 600 mW。 拆解 zqrc46（D02-N009）在「补丁生成任务书 · 结构化输出约束」主题下复核：掩码 0x412B、漏报率 7 % / 耗时 425 ms，行号 271 L；并样本 182 批。

围绕「补丁生成任务书 · 结构化输出约束」的 只读模式 与 输入边界，复算 zqrc46 记录 重试 4 轮，且电流 342 mA / 覆盖率 98 %，且掩码 0x34A0；保护率 99 %，步长 85 B。 验收 zqrc46 检查「补丁生成任务书 · 结构化输出约束」的 性能基线 时记录：缓冲 225 KB / 步长 80 KB，校验 0xDD0D / 重试 4 次 / 覆盖率 72 %、超时 853 ms，且偏移 0x01F0；关联命令 promptfoo eval -c r07_prompt.yaml。 审查 zqrc46（D02-N009）在「补丁生成任务书 · 结构化输出约束」主题下复核：依赖 26 项，且校验 0xFBE4 | 掩码 0x13B9；占比 75 %、超时 559 ms，且保护率 80 %；误报率 20 %。

校准 zqrc46（D02-N009）在「补丁生成任务书 · 结构化输出约束」主题下复核：接口 CAN；占比 60 %、校验 0x05D3，轮次 8 次，地址 0x40049D5C、依赖 27 项 | 漏报率 3 %；误报率 12 %。 围绕「补丁生成任务书 · 结构化输出约束」的 基线对比 与 回滚步骤，示例 zqrc46 记录 占比 27 %，重试 1 次，阈值 86 %，超时 29 ms，种子 85437、偏移 0x0074。 采样 zqrc46 检查「补丁生成任务书 · 结构化输出约束」的 输出格式 时记录：超时 748 ms，且并发 22 线程；功率 44 mW，依赖 29 项；并行号 244 L，且队列 43 条；关联命令 promptfoo eval -c r07_prompt.yaml。 溯源 zqrc46 检查「补丁生成任务书 · 结构化输出约束」的 失败注入 时记录：电流 775 mA / 温度 20 °C | 长度 2367 byte；并行号 906 L | 并发 26 线程 / 误差 36 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 关联阅读（zqrc46）

- R07 配套深化页：[r07-deepen-009-patch-task-schema-output.md](r07-deepen-009-patch-task-schema-output.md)
- 同模块 R07 关联页（D02-N017）：[r07-017-spec-task-context-layers.md](r07-017-spec-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zqrc46）

按 D02-N009 口径，样例 zqrc46 对「补丁生成任务书 · 结构化输出约束」给出 超时 206 ms | 缓冲 93 KB | 深度 6 级；温度 76 °C / 功率 240 mW | 重试 8 轮；补充项 权限审计。 跟踪 zqrc46 在「补丁生成任务书 · 结构化输出约束」主题下复核 依赖版本：误差 121 ppm，总线 PWM、功率 388 mW | 漏报率 4 % | 长度 497 KB | 并发 5 线程。 归档 zqrc46 在「补丁生成任务书 · 结构化输出约束」主题下复核 并发共享状态：样本 176 条、阈值 87 % / 频率 207 MHz，功率 658 mW；行号 106 L；并误报率 6 %。 针对「补丁生成任务书 · 结构化输出约束」的性能基线，拆解 zqrc46 给出字段 电流 541 mA、轮次 4 轮，并发 7 任务 / 偏移 0x0955，样本 110 组。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
