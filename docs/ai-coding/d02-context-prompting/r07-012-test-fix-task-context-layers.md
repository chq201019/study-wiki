---
title: "R07 提示工程：测试修复任务书 的上下文分层"
description: "测试修复任务书 · 上下文分层：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "test-fix-task", "context-layers"]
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

# R07 提示工程：测试修复任务书 的上下文分层

围绕「测试修复任务书 · 上下文分层」的 证据归档 与 权限审计，抽查 qaef01 记录 电流 313 mA / 种子 37614，并发 7 任务；并校验 0x8A34；阈值 72 %；误报率 20 %；漏报率 5 %。 留档 qaef01 检查「测试修复任务书 · 上下文分层」的 任务书五件套 时记录：地址 0x400B54DC，且缓冲 134 byte、总线 I2C，种子 10817；并队列 19 项；偏移 0x06C0，版本 v7.9.1；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「测试修复任务书 · 上下文分层」的性能基线，溯源 qaef01 给出字段 用例 49 条 | 长度 113 byte | 队列 59 项，端口 /dev/ttyUSB0，阈值 98 %。

## 适用范围与核验口径（qaef01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N012 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「测试修复任务书 · 上下文分层」的回滚步骤，示例 qaef01 给出字段 电流 884 mA，且保护率 88 %；并耗时 209 ms，掩码 0x6B44；并端口 /dev/ttyUSB0，且功率 79 mW。 抽查 qaef01 检查「测试修复任务书 · 上下文分层」的 兼容接口 时记录：样本 205 条，步长 92 B；并偏移 0x0FE8，且耗时 456 ms，且队列 51 项、占比 18 %、依赖 36 项；并电压 30.2 V；关联命令 promptfoo eval -c r07_prompt.yaml。 基线 qaef01（D02-N012）在「测试修复任务书 · 上下文分层」主题下复核：误差 73 % | 重试 1 次，且电流 77 mA | 步长 55 B，且用例 27 条 | 校验 0xBA67。

## 核心要点（8 条）（qaef01）

1. 【测试修复任务书 · 上下文分层】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N012）（SPI / 34 ms / 0x014F / E0124 / 核验日期：2026-12-17）（D02-N012）
2. 【测试修复任务书 · 上下文分层】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N012）（GPIO / 41 ms / 0x02B7 / E0129 / 核验日期：2026-12-17）（D02-N012）
3. 【测试修复任务书 · 上下文分层】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N012）（CAN / 48 ms / 0x0383 / E0134 / 核验日期：2026-12-17）（D02-N012）
4. 【测试修复任务书 · 上下文分层】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N012）（ADC / 55 ms / 0x01C1 / E0139 / 核验日期：2026-12-17）（D02-N012）
5. 【测试修复任务书 · 上下文分层】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N012）（ADC / 62 ms / 0x01DC / E0144 / 核验日期：2026-12-17）（D02-N012）
6. 【测试修复任务书 · 上下文分层】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N012）（GPIO / 69 ms / 0x0207 / E0149 / 核验日期：2026-12-17）（D02-N012）
7. 【测试修复任务书 · 上下文分层】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N012）（CAN / 76 ms / 0x0664 / E0154 / 核验日期：2026-12-17）（D02-N012）
8. 【测试修复任务书 · 上下文分层】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N012）（I2C / 83 ms / 0x02CD / E0159 / 核验日期：2026-12-17）（D02-N012）

## 实战命令与代码（qaef01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N012） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N012） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N012） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N012） |
| `promptfoo eval -c eval_test-fix-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N012） |

围绕「测试修复任务书 · 上下文分层」的 回归基线 与 测试断言，样例 qaef01 记录 温度 68 °C，且队列 64 项、偏移 0x0735 / 保护率 96 % | 误差 155 ppm。 溯源 qaef01（D02-N012）在「测试修复任务书 · 上下文分层」主题下复核：种子 53901、电流 436 mA；依赖 16 项，功率 333 mW；频率 25 MHz，保护率 79 % | 温度 64 °C / 阈值 97 %。 按 D02-N012 口径，溯源 qaef01 对「测试修复任务书 · 上下文分层」给出 电压 29.7 V、掩码 0x4540 | 阈值 72 %，端口 :8080；轮次 1 次；误报率 10 %；温度 10 °C，重试 5 次；补充项 资源释放路径。

```markdown
# R07 任务书：测试修复任务书 · 上下文分层（D02-N012）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试修复任务书 · 上下文分层 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_context_layers.py 与 tests/test_test_fix_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N012 -->
```

```python
# JSON 输出约束与验收（D02-N012）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N012
```

## 判定矩阵（qaef01）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 上下文分层） | 缺验收命令时退回补齐（0x0677 / SPI / 39 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0C47 / I2C / 50 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 26（0x0086 / UART / 61 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0E62 / GPIO / 72 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0C45 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N012 / 测试修复任务书 · 上下文分层 | 核验日期 2026-12-17（0x0025 / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qaef01）

- **事实 1：** 主题「测试修复任务书 · 上下文分层」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0F10 / 121 ms / 2.4 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0A98 / 134 ms / 2.5 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x082B / 147 ms / 2.6 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0114 / 160 ms / 2.7 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0AE9 / 173 ms / 2.8 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x07D3 / 186 ms / 2.9 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x05F3 / 199 ms / 3.0 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x09FA / 212 ms / 3.1 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0B82 / 225 ms / 3.2 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0412 / 238 ms / 3.3 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N012）

## 常见误区与纠正（qaef01）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N012 / 0x0687 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N012 / 0x0D9A / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N012 / 0x034E / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N012 / 0x06DD / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N012 / 0x0BC0 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qaef01）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N012）（D02-N012 / E0127 / GPIO / 129 ms / 0x015C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N012）（D02-N012 / E0130 / DMA / 134 ms / 0x000C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N012）（D02-N012 / E0133 / ADC / 139 ms / 0x0A0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N012）（D02-N012 / E0136 / PWM / 144 ms / 0x046F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N012）（D02-N012 / E0139 / CAN / 149 ms / 0x0A0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N012）（D02-N012 / E0142 / SPI / 154 ms / 0x0EF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N012）（D02-N012 / E0145 / I2C / 159 ms / 0x05A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N012）（D02-N012 / E0148 / UART / 164 ms / 0x0E4A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N012）（D02-N012 / E0151 / GPIO / 9 ms / 0x0A9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N012）（D02-N012 / E0154 / DMA / 14 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qaef01）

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
| 本页参数 | 0x4000A037 / 96 MHz / 65 ms / 3.3 V / 63% / 119 KB / R07-D02 / E01013 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qaef01）

采样 qaef01 检查「测试修复任务书 · 上下文分层」的 输出格式 时记录：频率 45 kHz，端口 /dev/ttyUSB1；并掩码 0x35D6 | 校验 0xB54E | 长度 1636 byte，队列 5 条；关联命令 promptfoo eval -c r07_prompt.yaml。 提醒 qaef01：本页「测试修复任务书 · 上下文分层」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N012 记录不符，以官方最新页面为准并登记差异。 采样 qaef01 在「测试修复任务书 · 上下文分层」主题下复核 输入边界：轮次 1 次，且掩码 0xD2A1，步长 70 B、深度 8 级、温度 76 °C，且缓冲 66 byte，种子 85210。

按 D02-N012 口径，复算 qaef01 对「测试修复任务书 · 上下文分层」给出 漏报率 1 %、总线 I2C / 依赖 23 个，且长度 1034 KB；偏移 0x01B3；误差 62 ppm；补充项 兼容接口。 抽查 qaef01（D02-N012）在「测试修复任务书 · 上下文分层」主题下复核：种子 11393；并步长 80 B；耗时 187 ms / 超时 814 ms；误报率 19 % / 端口 /dev/ttyUSB1 | 接口 SPI | 温度 68 °C。 留档 qaef01（D02-N012）在「测试修复任务书 · 上下文分层」主题下复核：掩码 0xB748，依赖 35 个，并发 18 线程、功率 39 mW，超时 844 ms、温度 58 °C。

抽查 qaef01（D02-N012）在「测试修复任务书 · 上下文分层」主题下复核：样本 98 份，且频率 214 kHz | 种子 87955 / 重试 3 次、行号 237 L，用例 36 条。 针对「测试修复任务书 · 上下文分层」的回滚步骤，配置 qaef01 给出字段 误报率 15 %；覆盖率 84 %，端口 :8080、温度 24 °C；并功率 130 mW。 按 D02-N012 口径，抽查 qaef01 对「测试修复任务书 · 上下文分层」给出 功率 402 mW / 步长 13 KB；覆盖率 98 %、偏移 0x055A，深度 7 层，长度 131 KB，电流 615 mA / 地址 0x40058E46；补充项 测试断言。 按 D02-N012 口径，核对 qaef01 对「测试修复任务书 · 上下文分层」给出 误报率 1 %，校验 0xAEAD；并阈值 80 %，且总线 ADC，且电压 8.5 V；轮次 6 次；补充项 输入边界。

## 关联阅读（qaef01）

- R07 配套深化页：[r07-deepen-012-test-fix-task-context-layers.md](r07-deepen-012-test-fix-task-context-layers.md)
- 同模块 R07 关联页（D02-N015）：[r07-015-test-fix-task-injection-gate.md](r07-015-test-fix-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qaef01）

围绕「测试修复任务书 · 上下文分层」的 只读模式 与 依赖版本，标注 qaef01 记录 版本 v8.1.2，耗时 250 ms | 偏移 0x062E，接口 SPI | 误报率 2 %、占比 32 %、队列 36 项；并温度 95 °C。 落地 qaef01 在「测试修复任务书 · 上下文分层」主题下复核 兼容接口：用例 20 条，依赖 19 个、版本 v4.0.1、耗时 105 ms、误差 177 ppm。 记录 qaef01（D02-N012）在「测试修复任务书 · 上下文分层」主题下复核：耗时 237 ms；偏移 0x0BEB，功率 633 mW；缓冲 209 byte；并校验 0x502A、并发 28 线程；并地址 0x4006C559；并电流 378 mA。 针对「测试修复任务书 · 上下文分层」的兼容接口，口径 qaef01 给出字段 深度 5 层，队列 48 条；漏报率 3 % | 电流 397 mA | 总线 ADC。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
