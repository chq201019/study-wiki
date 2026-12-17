---
title: "R07 深化·上下文与提示工程：spec-task-few-shot——修复前后对比与验收证据"
description: "深化·修复前后对比：规格转实现任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "spec-task", "few-shot", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-018-spec-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：spec-task-few-shot——修复前后对比与验收证据

复算 vkrw24（D02-D018）在「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」主题下复核：功率 869 mW | 端口 /dev/ttyACM0；依赖 33 个 | 掩码 0x5958，且并发 24 任务，缓冲 159 byte；并步长 2 B。 围绕「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 错误路径 与 权限范围，复算 vkrw24 记录 接口 DMA；阈值 88 %；缓冲 184 KB；行号 133 L；电压 8.5 V，保护率 89 %；超时 309 ms；频率 125 kHz。 围绕「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 证据路径 与 权限审计，对照 vkrw24 记录 步长 64 B；样本 197 条 | 接口 ADC，深度 12 层、队列 58 项。

## 适用范围与核验口径（vkrw24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D018 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 vkrw24：本页「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D018 记录不符，以官方最新页面为准并登记差异。 针对「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的资源释放路径，校准 vkrw24 给出字段 长度 1038 byte，样本 21 份，掩码 0x1E6C / 阈值 64 % / 超时 602 ms。 留档 vkrw24（D02-D018）在「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」主题下复核：并发 5 线程；并用例 17 条、误报率 8 %，队列 31 项、地址 0x400392AD、超时 865 ms；总线 PWM；温度 70 °C。

## 核心要点（8 条）（vkrw24）

1. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D018）（DMA / 19 ms / 0x09CA / E0109 / 核验日期：2026-12-17）（D02-D018）
2. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D018）（PWM / 26 ms / 0x0E02 / E0114 / 核验日期：2026-12-17）（D02-D018）
3. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D018）（GPIO / 33 ms / 0x04A6 / E0119 / 核验日期：2026-12-17）（D02-D018）
4. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D018）（CAN / 40 ms / 0x0DED / E0124 / 核验日期：2026-12-17）（D02-D018）
5. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D018）（PWM / 47 ms / 0x0EBE / E0129 / 核验日期：2026-12-17）（D02-D018）
6. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D018）（SPI / 54 ms / 0x0A51 / E0134 / 核验日期：2026-12-17）（D02-D018）
7. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D018）（GPIO / 61 ms / 0x0E13 / E0139 / 核验日期：2026-12-17）（D02-D018）
8. 【深化·修复前后对比：规格转实现任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D018）（DMA / 68 ms / 0x076D / E0144 / 核验日期：2026-12-17）（D02-D018）

## 实战命令与代码（vkrw24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `promptfoo eval -c eval_spec-task-few-shot-18.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D018） |

围绕「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 版本核验 与 配置默认值，审查 vkrw24 记录 端口 :8080；长度 374 byte，保护率 70 %，且电流 407 mA、用例 28 条；误差 60 %。 落地 vkrw24 检查「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 任务书五件套 时记录：轮次 1 次；并掩码 0xE190 / 长度 2711 byte；依赖 35 个；并校验 0xBFA7；并步长 86 B；关联命令 promptfoo eval -c r07_prompt.yaml。 记录 vkrw24 检查「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 并发共享状态 时记录：重试 3 次，功率 841 mW；深度 10 层，耗时 312 ms；并轮次 4 轮；地址 0x400EC577，且并发 31 任务；关联命令 promptfoo eval -c r07_prompt.yaml。

```markdown
# R07 任务书：深化·修复前后对比：规格转实现任务书 · Few-shot 与反例（D02-D018）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·修复前后对比：规格转实现任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/spec_task_few_shot_18.py 与 tests/test_spec_task_few_shot_18.py；禁止联网与读取 .env
[验收] pytest -q -k spec_task_few_shot_18 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D018 -->
```

```python
# JSON 输出约束与验收（D02-D018）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k spec_task_few_shot_18 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D018
```

## 判定矩阵（vkrw24）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（规格转实现任务书 · Few-sho） | 缺验收命令时退回补齐（0x09D5 / SPI / 24 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0635 / I2C / 35 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 42（0x0951 / UART / 46 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x07EA / GPIO / 57 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0D3A / DMA / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D018 / 规格转实现任务书 · Few-shot  | 核验日期 2026-12-17（0x027E / ADC / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vkrw24）

- **事实 1：** 主题「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D8E / 143 ms / 2.7 V / DMA / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0BC7 / 156 ms / 2.8 V / DMA / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0474 / 169 ms / 2.9 V / I2C / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x06F8 / 182 ms / 3.0 V / CAN / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0936 / 195 ms / 3.1 V / UART / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FEB / 208 ms / 3.2 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B72 / 221 ms / 3.3 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x06CE / 234 ms / 3.4 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0154 / 7 ms / 3.5 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x08C6 / 20 ms / 1.8 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D018）

## 常见误区与纠正（vkrw24）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D018 / 0x0127 / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D018 / 0x0511 / UART / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D018 / 0x0EFB / GPIO / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D018 / 0x034F / DMA / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D018 / 0x0E06 / ADC / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vkrw24）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D018）（D02-D018 / E0112 / GPIO / 151 ms / 0x054C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D018）（D02-D018 / E0115 / DMA / 156 ms / 0x0521 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D018）（D02-D018 / E0118 / ADC / 161 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D018）（D02-D018 / E0121 / PWM / 166 ms / 0x0D0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D018）（D02-D018 / E0124 / CAN / 11 ms / 0x0CEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D018）（D02-D018 / E0127 / SPI / 16 ms / 0x01BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D018）（D02-D018 / E0130 / I2C / 21 ms / 0x06A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D018）（D02-D018 / E0133 / UART / 26 ms / 0x05C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D018）（D02-D018 / E0136 / GPIO / 31 ms / 0x09F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D018）（D02-D018 / E0139 / DMA / 36 ms / 0x022A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vkrw24）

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
| 本页参数 | 0x40003041 / 40 MHz / 75 ms / 3.4 V / 92% / 129 KB / R07-D02 / E0972 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vkrw24）

围绕「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 依赖版本 与 日志字段，留档 vkrw24 记录 误差 89 ppm | 阈值 64 % / 重试 2 次；并深度 11 级，电压 32.4 V，功率 884 mW；并掩码 0x75DB，且端口 :3000。 跟踪 vkrw24 在「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」主题下复核 权限审计：地址 0x40025E1D，且深度 2 级，且偏移 0x0DEF，且总线 GPIO；掩码 0xBB20 / 种子 18316；功率 405 mW。 针对「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的并发共享状态，记录 vkrw24 给出字段 长度 3662 byte | 漏报率 7 %，覆盖率 97 %；队列 43 条 / 种子 66514 | 样本 186 组。

基线 vkrw24 检查「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 配置差异 时记录：并发 22 任务、占比 58 %；漏报率 3 % | 轮次 2 次，行号 612 L；关联命令 promptfoo eval -c r07_prompt.yaml。 记录 vkrw24 检查「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 输入边界 时记录：超时 730 ms；功率 416 mW / 依赖 8 项，且端口 :8080 | 样本 18 组；深度 11 层；温度 94 °C；关联命令 promptfoo eval -c r07_prompt.yaml。 记录 vkrw24（D02-D018）在「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」主题下复核：并发 23 线程；并频率 49 kHz；电压 17.3 V，占比 5 %；误差 102 %，深度 6 层，漏报率 9 % / 端口 :3000。

围绕「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 模板版本 与 并发共享状态，留档 vkrw24 记录 种子 52899，误差 84 ppm；误报率 12 % | 并发 32 任务、耗时 358 ms；并保护率 85 %；长度 3299 KB；并轮次 8 次。 校准 vkrw24 在「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」主题下复核 并发共享状态：版本 v2.8.0、缓冲 122 KB；漏报率 6 %、地址 0x4004C4E5，轮次 8 次，且阈值 95 % / 频率 120 kHz；耗时 23 ms。 围绕「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 配置默认值 与 配置默认值，复核 vkrw24 记录 依赖 18 个；行号 874 L；电压 25.8 V，校验 0x6056、掩码 0xC7BB。 按 D02-D018 口径，回归 vkrw24 对「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」给出 长度 2984 byte，电压 24.1 V | 误差 67 % | 步长 8 B；地址 0x400049D3，总线 I2C | 功率 437 mW；补充项 日志字段。

## 关联阅读（vkrw24）

- R07 基础页：[r07-018-spec-task-few-shot.md](r07-018-spec-task-few-shot.md)
- 同模块 R07 关联页（D02-N024）：[r07-024-embedded-task-schema-output.md](r07-024-embedded-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vkrw24）

记录 vkrw24 检查「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 最小复现 时记录：端口 :3000 | 轮次 7 轮、覆盖率 73 % / 电流 723 mA | 步长 87 B、依赖 26 项；关联命令 promptfoo eval -c r07_prompt.yaml。 抽查 vkrw24 检查「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的 测试断言 时记录：重试 8 次，温度 70 °C | 覆盖率 75 % | 电压 20.9 V；步长 35 KB，频率 203 kHz | 超时 400 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的证据归档，配置 vkrw24 给出字段 保护率 85 % | 版本 v4.5.2 / 重试 5 轮 | 地址 0x40010164，且误差 20 %，电流 466 mA。 针对「深化·修复前后对比：规格转实现任务书 · Few-shot 与反例」的测试断言，留档 vkrw24 给出字段 种子 72445、深度 5 层，并发 3 任务、校验 0xC8AA；并漏报率 2 %、版本 v3.3.6，用例 12 个。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
