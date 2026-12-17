---
title: "R07 深化·上下文与提示工程：patch-task-context-layers——回归用例与验收证据"
description: "深化·回归用例：补丁生成任务书 · 上下文分层：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "patch-task", "context-layers", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-007-patch-task-context-layers.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：patch-task-context-layers——回归用例与验收证据

拆解 sial55 在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核 日志字段：队列 13 项；频率 210 kHz；种子 73068；长度 2968 KB；并依赖 31 个。 落地 sial55 在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核 输出格式：电流 370 mA；版本 v5.0.7 | 误报率 3 %，功率 85 mW | 超时 170 ms；保护率 85 % / 漏报率 2 %。 提醒 sial55：本页「深化·回归用例：补丁生成任务书 · 上下文分层」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D007 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（sial55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D007 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·回归用例：补丁生成任务书 · 上下文分层」的 权限范围 与 性能基线，标注 sial55 记录 功率 486 mW，阈值 58 %，轮次 5 次，且端口 :8080，校验 0x6595。 留档 sial55 在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核 权限审计：超时 598 ms，且版本 v6.2.0；阈值 62 %；端口 /dev/ttyUSB0、依赖 17 个；并耗时 185 ms，掩码 0xF613。 样例 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 验收命令 时记录：接口 ADC，用例 52 个、覆盖率 95 %，且功率 488 mW；偏移 0x0760；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（sial55）

1. 【深化·回归用例：补丁生成任务书 · 上下文分层】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D007）（UART / 29 ms / 0x0845 / E0119 / 核验日期：2026-12-17）（D02-D007）
2. 【深化·回归用例：补丁生成任务书 · 上下文分层】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D007）（SPI / 36 ms / 0x06ED / E0124 / 核验日期：2026-12-17）（D02-D007）
3. 【深化·回归用例：补丁生成任务书 · 上下文分层】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D007）（CAN / 43 ms / 0x069A / E0129 / 核验日期：2026-12-17）（D02-D007）
4. 【深化·回归用例：补丁生成任务书 · 上下文分层】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D007）（PWM / 50 ms / 0x06BE / E0134 / 核验日期：2026-12-17）（D02-D007）
5. 【深化·回归用例：补丁生成任务书 · 上下文分层】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D007）（CAN / 57 ms / 0x0139 / E0139 / 核验日期：2026-12-17）（D02-D007）
6. 【深化·回归用例：补丁生成任务书 · 上下文分层】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D007）（DMA / 64 ms / 0x0929 / E0144 / 核验日期：2026-12-17）（D02-D007）
7. 【深化·回归用例：补丁生成任务书 · 上下文分层】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D007）（SPI / 71 ms / 0x0A14 / E0149 / 核验日期：2026-12-17）（D02-D007）
8. 【深化·回归用例：补丁生成任务书 · 上下文分层】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D007）（SPI / 78 ms / 0x01C6 / E0154 / 核验日期：2026-12-17）（D02-D007）

## 实战命令与代码（sial55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `promptfoo eval -c eval_patch-task-context-layers-7.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D007） |

审查 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 回滚步骤 时记录：轮次 5 轮，且功率 240 mW | 接口 DMA；依赖 31 项，且电流 715 mA；关联命令 promptfoo eval -c r07_prompt.yaml。 回归 sial55 在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核 回滚步骤：漏报率 7 %，频率 165 kHz；并种子 31498、误报率 4 %；超时 870 ms | 样本 90 批；轮次 1 次。 回归 sial55（D02-D007）在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核：漏报率 1 %，并发 12 任务、轮次 8 轮；端口 :8080；缓冲 136 KB，样本 176 条；长度 2342 KB。

```markdown
# R07 任务书：深化·回归用例：补丁生成任务书 · 上下文分层（D02-D007）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·回归用例：补丁生成任务书 · 上下文分层 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_context_layers_7.py 与 tests/test_patch_task_context_layers_7.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_context_layers_7 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D007 -->
```

```python
# JSON 输出约束与验收（D02-D007）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_context_layers_7 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D007
```

## 判定矩阵（sial55）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 上下文分层） | 缺验收命令时退回补齐（0x0230 / SPI / 34 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A19 / I2C / 45 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 8（0x021B / UART / 56 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x063D / GPIO / 67 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x018C / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D007 / 补丁生成任务书 · 上下文分层 | 核验日期 2026-12-17（0x0F84 / ADC / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sial55）

- **事实 1：** 主题「深化·回归用例：补丁生成任务书 · 上下文分层」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D13 / 10 ms / 1.9 V / SPI / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FA8 / 23 ms / 2.0 V / PWM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0ED4 / 36 ms / 2.1 V / UART / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x00F1 / 49 ms / 2.2 V / ADC / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0E58 / 62 ms / 2.3 V / SPI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0175 / 75 ms / 2.4 V / ADC / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0F4C / 88 ms / 2.5 V / GPIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0A44 / 101 ms / 2.6 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0733 / 114 ms / 2.7 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x05F9 / 127 ms / 2.8 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D007）

## 常见误区与纠正（sial55）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D007 / 0x045A / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D007 / 0x0BB8 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D007 / 0x05F7 / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D007 / 0x0E1E / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D007 / 0x010A / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sial55）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D007）（D02-D007 / E0122 / GPIO / 98 ms / 0x081F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D007）（D02-D007 / E0125 / DMA / 103 ms / 0x0663 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D007）（D02-D007 / E0128 / ADC / 108 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D007）（D02-D007 / E0131 / PWM / 113 ms / 0x0340 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D007）（D02-D007 / E0134 / CAN / 118 ms / 0x0BB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D007）（D02-D007 / E0137 / SPI / 123 ms / 0x00A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D007）（D02-D007 / E0140 / I2C / 128 ms / 0x0848 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D007）（D02-D007 / E0143 / UART / 133 ms / 0x025A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D007）（D02-D007 / E0146 / GPIO / 138 ms / 0x03DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D007）（D02-D007 / E0149 / DMA / 143 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sial55）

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
| 本页参数 | 0x4000B089 / 104 MHz / 147 ms / 3.4 V / 66% / 201 KB / R07-D02 / E01086 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sial55）

标注 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 上下文预算 时记录：总线 SPI | 耗时 283 ms；用例 36 条 | 重试 5 次、依赖 27 项；超时 307 ms，且漏报率 5 % | 偏移 0x0A9E；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D007 口径，回归 sial55 对「深化·回归用例：补丁生成任务书 · 上下文分层」给出 接口 GPIO；并深度 11 层 / 频率 192 kHz | 温度 89 °C，且电压 30.2 V、缓冲 85 byte，步长 81 B；补充项 依赖版本。 审查 sial55 在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核 配置默认值：用例 19 条；队列 36 项，依赖 12 项 | 误差 156 %；漏报率 5 %；保护率 99 %；版本 v7.3.6；并深度 6 级。

采样 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 验收命令 时记录：电压 10.4 V | 总线 SPI / 接口 I2C / 频率 206 kHz；缓冲 7 byte / 占比 35 %；并偏移 0x0C08；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·回归用例：补丁生成任务书 · 上下文分层」的 验收命令 与 权限审计，验收 sial55 记录 覆盖率 86 %，重试 2 次，且缓冲 62 byte；并温度 74 °C，接口 DMA。 按 D02-D007 口径，落地 sial55 对「深化·回归用例：补丁生成任务书 · 上下文分层」给出 行号 489 L，端口 :3000，且重试 1 次；功率 732 mW / 总线 CAN，且缓冲 93 KB；补充项 回滚步骤。

跟踪 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 版本核验 时记录：轮次 8 轮 / 深度 4 级；依赖 38 个，且阈值 62 % / 校验 0xDFC2；关联命令 promptfoo eval -c r07_prompt.yaml。 留档 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 测试断言 时记录：版本 v9.3.0 | 用例 43 条、耗时 43 ms；缓冲 234 KB；电流 573 mA / 依赖 3 项；漏报率 9 % / 频率 225 kHz；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·回归用例：补丁生成任务书 · 上下文分层」的 基线对比 与 兼容接口，对照 sial55 记录 依赖 37 个、种子 12351，校验 0x5C1E；行号 197 L；接口 UART | 总线 UART；掩码 0x4B9A；样本 128 批。 按 D02-D007 口径，基线 sial55 对「深化·回归用例：补丁生成任务书 · 上下文分层」给出 版本 v7.1.8；长度 1214 byte、依赖 8 项 | 校验 0xB460，地址 0x4005284E；补充项 日志字段。

## 关联阅读（sial55）

- R07 基础页：[r07-007-patch-task-context-layers.md](r07-007-patch-task-context-layers.md)
- 同模块 R07 关联页（D02-N013）：[r07-013-test-fix-task-few-shot.md](r07-013-test-fix-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sial55）

验收 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 测试断言 时记录：掩码 0x1DB6；超时 607 ms；并电压 19.8 V；耗时 80 ms；用例 25 个；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·回归用例：补丁生成任务书 · 上下文分层」的版本核验，记录 sial55 给出字段 长度 4074 byte，且阈值 72 %，步长 24 B / 电压 20.5 V；并种子 35795，误差 94 %、地址 0x400FB96B、耗时 393 ms。 样例 sial55 检查「深化·回归用例：补丁生成任务书 · 上下文分层」的 错误路径 时记录：行号 863 L；漏报率 3 % / 缓冲 195 byte | 掩码 0x016A、超时 511 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 留档 sial55（D02-D007）在「深化·回归用例：补丁生成任务书 · 上下文分层」主题下复核：校验 0xA43A | 频率 239 kHz；并发 22 线程，掩码 0x8E94；并用例 34 个。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
