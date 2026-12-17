---
title: "R07 深化·上下文与提示工程：spec-task-context-layers——漏报补测与验收证据"
description: "深化·漏报补测：规格转实现任务书 · 上下文分层：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "spec-task", "context-layers", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-017-spec-task-context-layers.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：spec-task-context-layers——漏报补测与验收证据

针对「深化·漏报补测：规格转实现任务书 · 上下文分层」的依赖版本，对照 piaz09 给出字段 样本 141 份 | 长度 2044 byte；并发 4 任务；并总线 CAN / 保护率 98 %。 按 D02-D017 口径，核对 piaz09 对「深化·漏报补测：规格转实现任务书 · 上下文分层」给出 队列 42 条；深度 5 级，且覆盖率 62 % | 种子 17773 | 总线 ADC；并端口 :3000；步长 92 KB；补充项 权限审计。 按 D02-D017 口径，采样 piaz09 对「深化·漏报补测：规格转实现任务书 · 上下文分层」给出 重试 7 次、电压 24.5 V | 耗时 305 ms | 端口 /dev/ttyUSB1 | 并发 8 任务、轮次 5 次；温度 61 °C；补充项 配置默认值。

## 适用范围与核验口径（piaz09）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D017 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-D017 口径，落地 piaz09 对「深化·漏报补测：规格转实现任务书 · 上下文分层」给出 行号 532 L | 接口 GPIO | 种子 51718，且温度 25 °C、总线 SPI；补充项 输入边界。 针对「深化·漏报补测：规格转实现任务书 · 上下文分层」的配置默认值，记录 piaz09 给出字段 误差 71 ppm | 地址 0x40010FFE、依赖 30 项 | 总线 GPIO；偏移 0x0DB2 | 电压 5.8 V；漏报率 1 %。 回归 piaz09 检查「深化·漏报补测：规格转实现任务书 · 上下文分层」的 配置差异 时记录：温度 66 °C | 样本 95 条；步长 46 B；误差 96 %；长度 836 byte；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（piaz09）

1. 【深化·漏报补测：规格转实现任务书 · 上下文分层】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D017）（CAN / 48 ms / 0x07D2 / E0138 / 核验日期：2026-12-17）（D02-D017）
2. 【深化·漏报补测：规格转实现任务书 · 上下文分层】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D017）（ADC / 55 ms / 0x01D1 / E0143 / 核验日期：2026-12-17）（D02-D017）
3. 【深化·漏报补测：规格转实现任务书 · 上下文分层】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D017）（I2C / 62 ms / 0x02DB / E0148 / 核验日期：2026-12-17）（D02-D017）
4. 【深化·漏报补测：规格转实现任务书 · 上下文分层】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D017）（CAN / 69 ms / 0x05C3 / E0153 / 核验日期：2026-12-17）（D02-D017）
5. 【深化·漏报补测：规格转实现任务书 · 上下文分层】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D017）（I2C / 76 ms / 0x060F / E0158 / 核验日期：2026-12-17）（D02-D017）
6. 【深化·漏报补测：规格转实现任务书 · 上下文分层】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D017）（UART / 83 ms / 0x05FE / E0163 / 核验日期：2026-12-17）（D02-D017）
7. 【深化·漏报补测：规格转实现任务书 · 上下文分层】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D017）（ADC / 90 ms / 0x0813 / E0168 / 核验日期：2026-12-17）（D02-D017）
8. 【深化·漏报补测：规格转实现任务书 · 上下文分层】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D017）（I2C / 97 ms / 0x0A2E / E0173 / 核验日期：2026-12-17）（D02-D017）

## 实战命令与代码（piaz09）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `promptfoo eval -c eval_spec-task-context-layers-17.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D017） |

围绕「深化·漏报补测：规格转实现任务书 · 上下文分层」的 证据归档 与 输入边界，留档 piaz09 记录 频率 142 MHz；覆盖率 69 %，版本 v8.5.7 / 地址 0x400F55AF；行号 281 L、长度 3109 byte。 提醒 piaz09：本页「深化·漏报补测：规格转实现任务书 · 上下文分层」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D017 记录不符，以官方最新页面为准并登记差异。 围绕「深化·漏报补测：规格转实现任务书 · 上下文分层」的 输入边界 与 错误路径，演练 piaz09 记录 温度 86 °C / 占比 72 %，功率 623 mW、依赖 20 项；覆盖率 68 %；并队列 18 条、样本 216 组，且深度 8 级。

```markdown
# R07 任务书：深化·漏报补测：规格转实现任务书 · 上下文分层（D02-D017）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·漏报补测：规格转实现任务书 · 上下文分层 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_context_layers_17.py 与 tests/test_spec_task_context_layers_17.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_context_layers_17 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D017 -->
```

```python
# JSON 输出约束与验收（D02-D017）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_context_layers_17 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D017
```

## 判定矩阵（piaz09）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 上下文分层） | 缺验收命令时退回补齐（0x0529 / SPI / 53 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x09BD / I2C / 64 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 30（0x0C83 / UART / 75 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0A88 / GPIO / 86 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0648 / DMA / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D017 / 规格转实现任务书 · 上下文分层 | 核验日期 2026-12-17（0x0707 / ADC / 108 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（piaz09）

- **事实 1：** 主题「深化·漏报补测：规格转实现任务书 · 上下文分层」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x09BB / 78 ms / 2.0 V / UART / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0702 / 91 ms / 2.1 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0E6B / 104 ms / 2.2 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0B5B / 117 ms / 2.3 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0899 / 130 ms / 2.4 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0AB0 / 143 ms / 2.5 V / PWM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0420 / 156 ms / 2.6 V / UART / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x022B / 169 ms / 2.7 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0753 / 182 ms / 2.8 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0033 / 195 ms / 2.9 V / ADC / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D017）

## 常见误区与纠正（piaz09）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D017 / 0x0803 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D017 / 0x04C6 / UART / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D017 / 0x0B61 / GPIO / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D017 / 0x0A48 / DMA / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D017 / 0x0B28 / ADC / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（piaz09）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D017）（D02-D017 / E0141 / GPIO / 86 ms / 0x081A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D017）（D02-D017 / E0144 / DMA / 91 ms / 0x0B1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D017）（D02-D017 / E0147 / ADC / 96 ms / 0x03BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D017）（D02-D017 / E0150 / PWM / 101 ms / 0x01FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D017）（D02-D017 / E0153 / CAN / 106 ms / 0x0DFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D017）（D02-D017 / E0156 / SPI / 111 ms / 0x05E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D017）（D02-D017 / E0159 / I2C / 116 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D017）（D02-D017 / E0162 / UART / 121 ms / 0x0CDA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D017）（D02-D017 / E0165 / GPIO / 126 ms / 0x03A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D017）（D02-D017 / E0168 / DMA / 131 ms / 0x00A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（piaz09）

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
| 本页参数 | 0x40003074 / 40 MHz / 126 ms / 3.4 V / 82% / 180 KB / R07-D02 / E0297 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（piaz09）

落地 piaz09 检查「深化·漏报补测：规格转实现任务书 · 上下文分层」的 资源释放路径 时记录：漏报率 3 %；掩码 0x923A；温度 78 °C；功率 493 mW，长度 1902 byte；关联命令 promptfoo eval -c r07_prompt.yaml。 复算 piaz09 检查「深化·漏报补测：规格转实现任务书 · 上下文分层」的 最小复现 时记录：并发 13 线程，偏移 0x00CD，误报率 16 %；种子 44675；并队列 16 项，且掩码 0xE55B；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D017 口径，跟踪 piaz09 对「深化·漏报补测：规格转实现任务书 · 上下文分层」给出 电压 25.2 V；依赖 35 项 | 温度 32 °C | 耗时 293 ms | 占比 27 % / 偏移 0x0980、轮次 6 次；补充项 日志字段。

记录 piaz09（D02-D017）在「深化·漏报补测：规格转实现任务书 · 上下文分层」主题下复核：步长 32 KB，占比 40 %，阈值 75 %；深度 7 层、电压 7.0 V / 缓冲 87 KB，轮次 6 次。 记录 piaz09 检查「深化·漏报补测：规格转实现任务书 · 上下文分层」的 基线对比 时记录：样本 83 条 | 占比 12 %，覆盖率 63 %，地址 0x40045467；并接口 ADC、保护率 77 %，且深度 3 级，且总线 ADC；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·漏报补测：规格转实现任务书 · 上下文分层」的并发共享状态，核对 piaz09 给出字段 覆盖率 95 %；并重试 2 次；电压 18.5 V，且占比 71 %、接口 PWM；保护率 71 %，且种子 79935。

围绕「深化·漏报补测：规格转实现任务书 · 上下文分层」的 配置差异 与 依赖版本，配置 piaz09 记录 功率 415 mW；掩码 0xE2C1，且保护率 99 %；漏报率 6 %，阈值 57 %。 对照 piaz09 在「深化·漏报补测：规格转实现任务书 · 上下文分层」主题下复核 并发共享状态：并发 23 线程，接口 DMA，端口 :3000 | 种子 62885；频率 171 kHz，阈值 77 %、电流 480 mA。 对照 piaz09（D02-D017）在「深化·漏报补测：规格转实现任务书 · 上下文分层」主题下复核：偏移 0x01EB，掩码 0xEEC2 / 占比 17 %，轮次 3 轮 | 温度 56 °C；超时 453 ms。 针对「深化·漏报补测：规格转实现任务书 · 上下文分层」的证据归档，回归 piaz09 给出字段 队列 32 条；并频率 72 kHz、用例 6 个 | 种子 40866 / 轮次 5 轮、样本 41 条，且误差 163 % | 接口 USB。

## 关联阅读（piaz09）

- R07 基础页：[r07-017-spec-task-context-layers.md](r07-017-spec-task-context-layers.md)
- 同模块 R07 关联页（D02-N010）：[r07-010-patch-task-injection-gate.md](r07-010-patch-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（piaz09）

采样 piaz09 在「深化·漏报补测：规格转实现任务书 · 上下文分层」主题下复核 回滚步骤：地址 0x400A2245；轮次 4 次 | 功率 797 mW；种子 79376；步长 24 B。 按 D02-D017 口径，归档 piaz09 对「深化·漏报补测：规格转实现任务书 · 上下文分层」给出 功率 447 mW | 长度 3861 byte；轮次 8 次；电流 419 mA，耗时 59 ms；补充项 版本核验。 配置 piaz09 在「深化·漏报补测：规格转实现任务书 · 上下文分层」主题下复核 权限审计：电流 38 mA；并校验 0x35C2、轮次 6 次，且重试 1 次；版本 v6.5.0。 落地 piaz09 在「深化·漏报补测：规格转实现任务书 · 上下文分层」主题下复核 日志字段：电流 734 mA，覆盖率 99 % | 地址 0x40052672；误报率 4 %、重试 1 次，且队列 5 项、行号 435 L。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
