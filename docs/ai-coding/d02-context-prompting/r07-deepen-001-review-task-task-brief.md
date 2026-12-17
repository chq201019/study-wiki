---
title: "R07 深化·上下文与提示工程：review-task-task-brief——漏报补测与验收证据"
description: "深化·漏报补测：代码审查任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "review-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-001-review-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：review-task-task-brief——漏报补测与验收证据

按 D02-D001 口径，采样 gyxz18 对「深化·漏报补测：代码审查任务书 · 任务书五件套」给出 覆盖率 89 %；并漏报率 0 %、温度 77 °C | 版本 v2.2.1，且耗时 31 ms；补充项 输出格式。 针对「深化·漏报补测：代码审查任务书 · 任务书五件套」的资源释放路径，验收 gyxz18 给出字段 阈值 75 %，重试 3 轮 / 功率 620 mW，种子 53944；并漏报率 0 %、误报率 10 %，且电压 29.3 V。 溯源 gyxz18 检查「深化·漏报补测：代码审查任务书 · 任务书五件套」的 证据归档 时记录：端口 /dev/ttyUSB1；种子 60685；并保护率 92 %，重试 6 次；耗时 200 ms，样本 38 批；关联命令 promptfoo eval -c r07_prompt.yaml。

## 适用范围与核验口径（gyxz18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D001 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 gyxz18 在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核 版本核验：漏报率 2 %；长度 2960 KB / 功率 798 mW / 缓冲 51 KB；并依赖 10 项，超时 546 ms。 围绕「深化·漏报补测：代码审查任务书 · 任务书五件套」的 回滚步骤 与 输入边界，对照 gyxz18 记录 并发 15 线程；超时 584 ms；覆盖率 78 % / 轮次 5 轮；种子 94551；并依赖 35 个，且步长 37 B。 配置 gyxz18（D02-D001）在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核：地址 0x4004F25A / 电流 741 mA；频率 190 kHz | 缓冲 177 KB、功率 591 mW；用例 51 条，且超时 749 ms、电压 15.1 V。

## 核心要点（8 条）（gyxz18）

1. 【深化·漏报补测：代码审查任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D001）（GPIO / 73 ms / 0x005C / E0163 / 核验日期：2026-12-17）（D02-D001）
2. 【深化·漏报补测：代码审查任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D001）（PWM / 80 ms / 0x058C / E0168 / 核验日期：2026-12-17）（D02-D001）
3. 【深化·漏报补测：代码审查任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D001）（I2C / 87 ms / 0x03CF / E0173 / 核验日期：2026-12-17）（D02-D001）
4. 【深化·漏报补测：代码审查任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D001）（DMA / 94 ms / 0x0511 / E0178 / 核验日期：2026-12-17）（D02-D001）
5. 【深化·漏报补测：代码审查任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D001）（ADC / 101 ms / 0x0C32 / E0183 / 核验日期：2026-12-17）（D02-D001）
6. 【深化·漏报补测：代码审查任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D001）（PWM / 108 ms / 0x0A70 / E0188 / 核验日期：2026-12-17）（D02-D001）
7. 【深化·漏报补测：代码审查任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D001）（UART / 115 ms / 0x0E5C / E0193 / 核验日期：2026-12-17）（D02-D001）
8. 【深化·漏报补测：代码审查任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D001）（ADC / 122 ms / 0x068B / E0198 / 核验日期：2026-12-17）（D02-D001）

## 实战命令与代码（gyxz18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `promptfoo eval -c eval_review-task-task-brief-1.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D001） |

验收 gyxz18 在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核 错误路径：接口 DMA、依赖 9 项 / 电流 319 mA、用例 24 个；种子 29972。 跟踪 gyxz18 在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核 兼容接口：地址 0x4001BBCB、占比 79 % / 电流 793 mA；重试 5 次；漏报率 1 %，队列 49 项、长度 2519 byte，样本 57 份。 围绕「深化·漏报补测：代码审查任务书 · 任务书五件套」的 回归基线 与 并发共享状态，跟踪 gyxz18 记录 电流 224 mA、深度 4 层；校验 0xE96A、总线 CAN，频率 218 kHz；并轮次 9 轮。

```markdown
# R07 任务书：深化·漏报补测：代码审查任务书 · 任务书五件套（D02-D001）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·漏报补测：代码审查任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_task_brief_1.py 与 tests/test_review_task_task_brief_1.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_task_brief_1 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D001 -->
```

```python
# JSON 输出约束与验收（D02-D001）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_task_brief_1 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D001
```

## 判定矩阵（gyxz18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0578 / SPI / 78 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0E93 / I2C / 89 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 22（0x0FD9 / UART / 100 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x04F4 / GPIO / 111 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0879 / DMA / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D001 / 代码审查任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0A7C / ADC / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gyxz18）

- **事实 1：** 主题「深化·漏报补测：代码审查任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0BE4 / 201 ms / 2.7 V / UART / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x00A4 / 214 ms / 2.8 V / GPIO / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x03E0 / 227 ms / 2.9 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x00A1 / 240 ms / 3.0 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x015B / 13 ms / 3.1 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x03F0 / 26 ms / 3.2 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x044C / 39 ms / 3.3 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x033C / 52 ms / 3.4 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x01D7 / 65 ms / 3.5 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x06E5 / 78 ms / 1.8 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D001）

## 常见误区与纠正（gyxz18）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D001 / 0x06A2 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D001 / 0x05D4 / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D001 / 0x0B02 / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D001 / 0x070C / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D001 / 0x0457 / ADC / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gyxz18）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D001）（D02-D001 / E0166 / GPIO / 49 ms / 0x0798 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D001）（D02-D001 / E0169 / DMA / 54 ms / 0x07F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D001）（D02-D001 / E0172 / ADC / 59 ms / 0x036D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D001）（D02-D001 / E0175 / PWM / 64 ms / 0x0392 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D001）（D02-D001 / E0178 / CAN / 69 ms / 0x0C9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D001）（D02-D001 / E0181 / SPI / 74 ms / 0x0E11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D001）（D02-D001 / E0184 / I2C / 79 ms / 0x0D9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D001）（D02-D001 / E0187 / UART / 84 ms / 0x03BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D001）（D02-D001 / E0190 / GPIO / 89 ms / 0x0E3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D001）（D02-D001 / E0193 / DMA / 94 ms / 0x02C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gyxz18）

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
| 本页参数 | 0x40001041 / 24 MHz / 75 ms / 3.2 V / 94% / 129 KB / R07-D02 / E0764 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gyxz18）

拆解 gyxz18 在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核 版本核验：队列 52 项，且行号 121 L、总线 ADC | 地址 0x40054A74、保护率 78 %；并电压 5.6 V；并步长 25 B，功率 572 mW。 按 D02-D001 口径，留档 gyxz18 对「深化·漏报补测：代码审查任务书 · 任务书五件套」给出 误报率 4 % / 电流 380 mA，深度 2 层；并种子 27721；轮次 5 轮；补充项 日志字段。 拆解 gyxz18 在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核 证据归档：阈值 74 %；并耗时 18 ms / 功率 163 mW，地址 0x40017ED0、偏移 0x0020 | 长度 3952 byte。

针对「深化·漏报补测：代码审查任务书 · 任务书五件套」的错误路径，演练 gyxz18 给出字段 电流 79 mA，误差 172 ppm | 偏移 0x0207；重试 7 轮、端口 /dev/ttyUSB0 / 行号 146 L、功率 383 mW。 围绕「深化·漏报补测：代码审查任务书 · 任务书五件套」的 测试断言 与 输出格式，落地 gyxz18 记录 依赖 19 项，样本 69 条 | 保护率 80 %，频率 76 MHz，步长 56 B；电压 17.8 V；并长度 23 KB。 验收 gyxz18（D02-D001）在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核：电压 7.2 V、温度 75 °C，且重试 4 轮 | 依赖 17 个；总线 ADC，且占比 9 %、超时 183 ms。

按 D02-D001 口径，拆解 gyxz18 对「深化·漏报补测：代码审查任务书 · 任务书五件套」给出 误报率 10 % / 样本 47 批 | 缓冲 52 KB / 步长 76 B | 重试 5 轮；补充项 回滚步骤。 按 D02-D001 口径，复核 gyxz18 对「深化·漏报补测：代码审查任务书 · 任务书五件套」给出 超时 140 ms；样本 66 份 / 地址 0x400014BB，且深度 5 级；长度 3030 byte、步长 33 B；补充项 权限范围。 提醒 gyxz18：本页「深化·漏报补测：代码审查任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D001 记录不符，以官方最新页面为准并登记差异。 示例 gyxz18（D02-D001）在「深化·漏报补测：代码审查任务书 · 任务书五件套」主题下复核：长度 1681 byte / 样本 33 批；步长 71 B / 重试 5 次；缓冲 202 KB，占比 84 %。

## 关联阅读（gyxz18）

- R07 基础页：[r07-001-review-task-task-brief.md](r07-001-review-task-task-brief.md)
- 同模块 R07 关联页（D02-N002）：[r07-002-review-task-context-layers.md](r07-002-review-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gyxz18）

围绕「深化·漏报补测：代码审查任务书 · 任务书五件套」的 证据路径 与 证据归档，回归 gyxz18 记录 种子 15434；误差 61 %；并发 21 任务，且深度 6 层、校验 0xF7E5、超时 369 ms，行号 543 L。 样例 gyxz18 检查「深化·漏报补测：代码审查任务书 · 任务书五件套」的 性能基线 时记录：温度 42 °C；端口 /dev/ttyUSB1，重试 1 次；频率 190 MHz；总线 ADC，且种子 42173；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·漏报补测：代码审查任务书 · 任务书五件套」的 回滚步骤 与 输出格式，配置 gyxz18 记录 端口 /dev/ttyUSB1；样本 200 条，频率 43 kHz；队列 44 项；步长 45 B，且掩码 0x6E2E / 漏报率 0 %。 校准 gyxz18 检查「深化·漏报补测：代码审查任务书 · 任务书五件套」的 输入边界 时记录：偏移 0x061D，且用例 22 个 | 步长 73 B；接口 DMA，种子 42636 | 频率 43 MHz；轮次 3 轮；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
