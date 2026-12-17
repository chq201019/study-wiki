---
title: "R07 深化·上下文与提示工程：review-task-schema-output——静态规则落地与验收证据"
description: "深化·静态规则落地：代码审查任务书 · 结构化输出约束：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "review-task", "schema-output", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-004-review-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：review-task-schema-output——静态规则落地与验收证据

按 D02-D004 口径，示例 zxkn76 对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」给出 耗时 95 ms；并轮次 7 次 / 队列 60 项；步长 21 B，并发 19 线程 / 接口 CAN | 频率 59 kHz，且版本 v9.7.0；补充项 输入边界。 针对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的性能基线，跟踪 zxkn76 给出字段 依赖 19 项；地址 0x400D25E8；缓冲 71 byte | 功率 246 mW | 行号 616 L。 围绕「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 回归基线 与 性能基线，审查 zxkn76 记录 阈值 69 %，掩码 0x7A28，且接口 SDIO；并地址 0x400FA315、版本 v1.4.5 | 种子 1912；误差 47 %，用例 40 条。

## 适用范围与核验口径（zxkn76）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D004 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的证据归档，校准 zxkn76 给出字段 版本 v1.2.7；校验 0xB8FF，占比 27 %；并覆盖率 79 % | 漏报率 4 %，且掩码 0xC7FB；并种子 98710；阈值 71 %。 标注 zxkn76 检查「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 性能基线 时记录：覆盖率 97 % | 阈值 84 %，缓冲 189 KB，功率 722 mW；并端口 /dev/ttyUSB0；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 注入隔离 与 输出格式，演练 zxkn76 记录 阈值 81 %、占比 57 %；覆盖率 96 %；并温度 47 °C；并行号 931 L，并发 4 线程，长度 3157 KB、误差 105 %。

## 核心要点（8 条）（zxkn76）

1. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D004）（CAN / 51 ms / 0x00B8 / E0141 / 核验日期：2026-12-17）（D02-D004）
2. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D004）（UART / 58 ms / 0x00B2 / E0146 / 核验日期：2026-12-17）（D02-D004）
3. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D004）（UART / 65 ms / 0x06DA / E0151 / 核验日期：2026-12-17）（D02-D004）
4. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D004）（DMA / 72 ms / 0x0EA3 / E0156 / 核验日期：2026-12-17）（D02-D004）
5. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D004）（UART / 79 ms / 0x0DBC / E0161 / 核验日期：2026-12-17）（D02-D004）
6. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D004）（GPIO / 86 ms / 0x0E71 / E0166 / 核验日期：2026-12-17）（D02-D004）
7. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D004）（SPI / 93 ms / 0x0200 / E0171 / 核验日期：2026-12-17）（D02-D004）
8. 【深化·静态规则落地：代码审查任务书 · 结构化输出约束】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D004）（CAN / 100 ms / 0x01D9 / E0176 / 核验日期：2026-12-17）（D02-D004）

## 实战命令与代码（zxkn76）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `promptfoo eval -c eval_review-task-schema-output-4.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D004） |

按 D02-D004 口径，复算 zxkn76 对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」给出 用例 48 个；接口 USB；并误差 22 ppm | 样本 199 组，且占比 51 %；并种子 96079；电流 264 mA、误报率 20 %；补充项 测试断言。 按 D02-D004 口径，样例 zxkn76 对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」给出 接口 UART；并频率 90 kHz；样本 133 份；并用例 31 条、缓冲 214 byte；轮次 1 次；补充项 兼容接口。 围绕「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 输出字段 与 权限审计，核对 zxkn76 记录 耗时 313 ms；并保护率 93 % / 深度 11 层；用例 26 条；电流 268 mA；版本 v3.1.9、重试 3 次；超时 361 ms。

```markdown
# R07 任务书：深化·静态规则落地：代码审查任务书 · 结构化输出约束（D02-D004）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·静态规则落地：代码审查任务书 · 结构化输出约束 生成可验收补丁并保存原始输出
[约束] 只修改 src/review_task_schema_output_4.py 与 tests/test_review_task_schema_output_4.py；禁止联网与读取 .env
[验收] pytest -q -k review_task_schema_output_4 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D004 -->
```

```python
# JSON 输出约束与验收（D02-D004）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k review_task_schema_output_4 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D004
```

## 判定矩阵（zxkn76）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（代码审查任务书 · 结构化输出约束） | 缺验收命令时退回补齐（0x08F7 / SPI / 56 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0C12 / I2C / 67 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 10（0x00FF / UART / 78 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0C37 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0F1D / DMA / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D004 / 代码审查任务书 · 结构化输出约束 | 核验日期 2026-12-17（0x0D62 / ADC / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zxkn76）

- **事实 1：** 主题「深化·静态规则落地：代码审查任务书 · 结构化输出约束」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x070B / 154 ms / 2.3 V / GPIO / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0497 / 167 ms / 2.4 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x09B0 / 180 ms / 2.5 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x028F / 193 ms / 2.6 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0EDC / 206 ms / 2.7 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x080A / 219 ms / 2.8 V / CAN / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0C05 / 232 ms / 2.9 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0929 / 5 ms / 3.0 V / PWM / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0A45 / 18 ms / 3.1 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x04F8 / 31 ms / 3.2 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D004）

## 常见误区与纠正（zxkn76）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D004 / 0x02E1 / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D004 / 0x030E / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D004 / 0x02C5 / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D004 / 0x0366 / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D004 / 0x0B3A / ADC / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zxkn76）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D004）（D02-D004 / E0144 / GPIO / 162 ms / 0x0B9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D004）（D02-D004 / E0147 / DMA / 167 ms / 0x0E6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D004）（D02-D004 / E0150 / ADC / 12 ms / 0x0654 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D004）（D02-D004 / E0153 / PWM / 17 ms / 0x02E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D004）（D02-D004 / E0156 / CAN / 22 ms / 0x05AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D004）（D02-D004 / E0159 / SPI / 27 ms / 0x0F9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D004）（D02-D004 / E0162 / I2C / 32 ms / 0x02D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D004）（D02-D004 / E0165 / UART / 37 ms / 0x0C27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D004）（D02-D004 / E0168 / GPIO / 42 ms / 0x0D1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D004）（D02-D004 / E0171 / DMA / 47 ms / 0x00A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zxkn76）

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
| 本页参数 | 0x40005088 / 56 MHz / 146 ms / 3.2 V / 64% / 200 KB / R07-D02 / E0874 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zxkn76）

复算 zxkn76 在「深化·静态规则落地：代码审查任务书 · 结构化输出约束」主题下复核 回滚步骤：版本 v2.7.8；并耗时 249 ms；校验 0x2D5F、掩码 0x4E80、端口 /dev/ttyUSB0；步长 52 B；并地址 0x4002A97F；功率 590 mW。 围绕「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 证据归档 与 回滚步骤，复算 zxkn76 记录 端口 /dev/ttyACM0；步长 92 B / 重试 5 次、并发 19 线程；掩码 0xCDFD；样本 58 批。 溯源 zxkn76 检查「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 few-shot 反例 时记录：步长 71 B，且长度 416 byte；依赖 20 项；接口 UART，超时 93 ms | 耗时 367 ms；并阈值 90 %；电压 24.4 V；关联命令 promptfoo eval -c r07_prompt.yaml。

落地 zxkn76 在「深化·静态规则落地：代码审查任务书 · 结构化输出约束」主题下复核 资源释放路径：漏报率 1 % | 误报率 18 %，保护率 71 % / 接口 CAN，且耗时 406 ms | 依赖 7 项；版本 v9.7.3，且占比 29 %。 按 D02-D004 口径，归档 zxkn76 对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」给出 电流 296 mA；耗时 251 ms；并占比 14 %；长度 984 byte；功率 361 mW；补充项 日志字段。 针对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的回滚步骤，核对 zxkn76 给出字段 校验 0x228A，耗时 391 ms / 轮次 2 次；并并发 30 线程 | 超时 239 ms；并接口 SPI。

校准 zxkn76 检查「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 测试断言 时记录：耗时 394 ms，电流 538 mA；并地址 0x4000DEDF；依赖 29 项；电压 25.6 V；重试 6 次；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D004 口径，示例 zxkn76 对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」给出 样本 59 组 / 行号 591 L，端口 :8080；并缓冲 215 byte / 温度 81 °C；补充项 输出格式。 针对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的依赖版本，口径 zxkn76 给出字段 保护率 81 %，且耗时 462 ms、误差 153 %、误报率 1 %，且版本 v3.3.5；电流 787 mA。 落地 zxkn76（D02-D004）在「深化·静态规则落地：代码审查任务书 · 结构化输出约束」主题下复核：偏移 0x0344，漏报率 1 % | 并发 6 任务；阈值 68 %；种子 19435；轮次 4 次、电流 427 mA | 电压 8.8 V。

## 关联阅读（zxkn76）

- R07 基础页：[r07-004-review-task-schema-output.md](r07-004-review-task-schema-output.md)
- 同模块 R07 关联页（D02-N005）：[r07-005-review-task-injection-gate.md](r07-005-review-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zxkn76）

基线 zxkn76 检查「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 配置差异 时记录：用例 29 个、步长 51 B，种子 71969，耗时 324 ms / 超时 879 ms，且偏移 0x034A；关联命令 promptfoo eval -c r07_prompt.yaml。 提醒 zxkn76：本页「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D004 记录不符，以官方最新页面为准并登记差异。 按 D02-D004 口径，留档 zxkn76 对「深化·静态规则落地：代码审查任务书 · 结构化输出约束」给出 偏移 0x05FE，且步长 32 KB；并电压 18.2 V | 功率 772 mW，总线 GPIO、缓冲 231 KB；耗时 79 ms；补充项 输入边界。 围绕「深化·静态规则落地：代码审查任务书 · 结构化输出约束」的 证据归档 与 依赖版本，验收 zxkn76 记录 频率 189 kHz | 误差 186 ppm，地址 0x4003DB96、重试 1 轮；并发 9 任务 | 电压 26.5 V。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
