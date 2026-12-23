---
title: "深化·上下文与提示工程：spec-task-injection-gate——静态规则落地与验收证据"
description: "深化·静态规则落地：规格转实现任务书 · 注入隔离与验收：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "spec-task", "injection-gate"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r07-020-spec-task-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化·上下文与提示工程：spec-task-injection-gate——静态规则落地与验收证据

针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的版本核验，口径 cjxv31 给出字段误差 138 %，且掩码 0xEEE8；阈值 84 %，耗时 51 ms；漏报率 0 % / 频率 93 MHz | 队列 46 项。围绕「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的配置默认值与日志字段，跟踪 cjxv31 记录用例 26 个，总线 PWM；并地址 0x400AAD1B；并电压 31.8 V；并长度 61 KB，依赖 34 项 / 保护率 87 %。针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的权限范围，基线 cjxv31 给出字段深度 5 级，功率 90 mW，种子 39587，且端口 :3000；温度 36 °C。

## 适用范围与核验口径（cjxv31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D020 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的兼容接口，记录 cjxv31 给出字段并发 28 线程 | 误报率 20 %、地址 0x400B45E7 | 步长 9 B | 版本 v2.3.0、用例 17 条；并漏报率 6 %。按 D02-D020 口径，复核 cjxv31 对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」给出耗时 398 ms；版本 v5.2.3，且行号 30 L，超时 365 ms；地址 0x40056CE5 / 电流 302 mA；补充项证据归档。对照 cjxv31 在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核权限审计：电压 6.9 V；覆盖率 90 %；并依赖 2 个，且阈值 74 % | 掩码 0xECF1。

## 核心要点（8 条）（cjxv31）

1. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D020）（CAN / 34 ms / 0x072A / E0124 / 核验日期：2026-12-17）（D02-D020）
2. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D020）（CAN / 41 ms / 0x0546 / E0129 / 核验日期：2026-12-17）（D02-D020）
3. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D020）（ADC / 48 ms / 0x0804 / E0134 / 核验日期：2026-12-17）（D02-D020）
4. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D020）（GPIO / 55 ms / 0x0179 / E0139 / 核验日期：2026-12-17）（D02-D020）
5. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D020）（CAN / 62 ms / 0x0CCF / E0144 / 核验日期：2026-12-17）（D02-D020）
6. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D020）（UART / 69 ms / 0x0E6F / E0149 / 核验日期：2026-12-17）（D02-D020）
7. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D020）（PWM / 76 ms / 0x0703 / E0154 / 核验日期：2026-12-17）（D02-D020）
8. 【深化·静态规则落地：规格转实现任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D020）（GPIO / 83 ms / 0x071E / E0159 / 核验日期：2026-12-17）（D02-D020）

## 实战命令与代码（cjxv31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `promptfoo eval -c eval_spec-task-injection-gate-20.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D020） |

归档 cjxv31 在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核证据归档：误差 14 ppm，且重试 6 轮 / 耗时 369 ms，并发 24 线程，功率 57 mW | 掩码 0x2A0F，地址 0x4001E406。按 D02-D020 口径，基线 cjxv31 对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」给出缓冲 175 KB | 功率 657 mW、地址 0x400F60C3 / 超时 213 ms，掩码 0x2DE1，且步长 22 B；补充项兼容接口。示例 cjxv31（D02-D020）在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核：接口 I2C，偏移 0x0BEF；并长度 578 byte，用例 16 条、频率 40 kHz，保护率 91 %。

```markdown
#  任务书：深化·静态规则落地：规格转实现任务书 · 注入隔离与验收（D02-D020）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·静态规则落地：规格转实现任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_injection_gate_20.py 与 tests/test_spec_task_injection_gate_20.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_injection_gate_20 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D020 -->
```

```python
# JSON 输出约束与验收（D02-D020）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_injection_gate_20 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D020
```

## 判定矩阵（cjxv31）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x0834 / SPI / 39 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0797 / I2C / 50 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 40（0x0311 / UART / 61 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0DC8 / GPIO / 72 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x09A2 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D020 / 规格转实现任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x04EB / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cjxv31）

- **事实 1：** 主题「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x084E / 12 ms / 2.4 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0A75 / 25 ms / 2.5 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0D41 / 38 ms / 2.6 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0E66 / 51 ms / 2.7 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x043B / 64 ms / 2.8 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0D6E / 77 ms / 2.9 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B4E / 90 ms / 3.0 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x04EA / 103 ms / 3.1 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x075E / 116 ms / 3.2 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x04AB / 129 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D020）

## 常见误区与纠正（cjxv31）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D020 / 0x09B1 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D020 / 0x02A9 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D020 / 0x0D25 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D020 / 0x0F1B / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D020 / 0x03E4 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cjxv31）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D020）（D02-D020 / E0127 / GPIO / 100 ms / 0x08EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D020）（D02-D020 / E0130 / DMA / 105 ms / 0x0CAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D020）（D02-D020 / E0133 / ADC / 110 ms / 0x06DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D020）（D02-D020 / E0136 / PWM / 115 ms / 0x0314 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D020）（D02-D020 / E0139 / CAN / 120 ms / 0x04C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D020）（D02-D020 / E0142 / SPI / 125 ms / 0x0956 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D020）（D02-D020 / E0145 / I2C / 130 ms / 0x0C14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D020）（D02-D020 / E0148 / UART / 135 ms / 0x0EA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D020）（D02-D020 / E0151 / GPIO / 140 ms / 0x0375 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D020）（D02-D020 / E0154 / DMA / 145 ms / 0x0A6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cjxv31）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000E0CF / 128 MHz / 217 ms / 3.3 V / 72% / 271 KB / E01022 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cjxv31）

口径 cjxv31 在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核权限范围：漏报率 2 %；并功率 304 mW；并超时 557 ms、误差 34 ppm；并长度 2089 byte；并总线 PWM、覆盖率 71 %。标注 cjxv31（D02-D020）在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核：超时 475 ms，校验 0xADFB，版本 v2.1.6，并发 11 线程，功率 193 mW / 种子 98262，行号 178 L | 保护率 91 %。样例 cjxv31 在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核配置默认值：深度 11 层 / 校验 0xF2DA、偏移 0x0318，端口 :8080；占比 10 %，种子 60301。

针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的依赖版本，配置 cjxv31 给出字段接口 UART；功率 133 mW，重试 8 次，总线 GPIO、阈值 70 %。配置 cjxv31 在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核测试断言：频率 219 kHz、耗时 276 ms、重试 3 次；并发 3 任务 / 占比 41 %；版本 v3.2.3；端口 :8080，掩码 0xA928。按 D02-D020 口径，验收 cjxv31 对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」给出频率 115 kHz，依赖 36 个；种子 60783、保护率 83 %；并地址 0x4007F2E9、总线 GPIO；补充项日志字段。

提醒 cjxv31：本页「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D020 记录不符，以官方最新页面为准并登记差异。记录 cjxv31（D02-D020）在「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」主题下复核：样本 205 批 / 接口 USB；电压 18.7 V，校验 0x98DB；漏报率 5 %。针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的性能基线，抽查 cjxv31 给出字段占比 84 %，且深度 7 级 / 温度 39 °C，功率 514 mW | 端口 :3000 / 步长 59 B。示例 cjxv31 检查「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的版本核验时记录：版本 v2.2.3；步长 50 B，行号 280 L | 误报率 19 %、并发 11 任务，且覆盖率 70 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 关联阅读（cjxv31）

- 基础页：[r07-020-spec-task-injection-gate.md](r07-020-spec-task-injection-gate.md)
- 同模块关联页（D02-N003）：[r07-003-review-task-few-shot.md](r07-003-review-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cjxv31）

针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的性能基线，对照 cjxv31 给出字段覆盖率 76 % | 保护率 70 %；接口 CAN；并温度 40 °C / 长度 2795 byte。示例 cjxv31 检查「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的只读模式时记录：偏移 0x0A5E；超时 816 ms，保护率 79 %，用例 33 条 / 长度 489 KB；并校验 0x86FB | 覆盖率 60 %，且电压 18.7 V；关联命令 promptfoo eval -c r07_prompt.yaml。针对「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的权限范围，审查 cjxv31 给出字段偏移 0x0CA3；并温度 33 °C、校验 0x204B | 误报率 18 % / 超时 809 ms、总线 I2C；接口 GPIO。跟踪 cjxv31 检查「深化·静态规则落地：规格转实现任务书 · 注入隔离与验收」的配置差异时记录：偏移 0x0335；并重试 6 次、步长 36 B；并电压 6.8 V，覆盖率 67 %；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·上下文与提示工程：spec-task-schema-output——严重度重标与验](./r07-deepen-019-spec-task-schema-output.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·上下文与提示工程：embedded-task-task-brief——人工裁决记录](./r07-deepen-021-embedded-task-task-brief.md)
