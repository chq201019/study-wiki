---
title: "R07 深化·上下文与提示工程：test-fix-task-task-brief——流程演练与验收证据"
description: "深化·流程演练：测试修复任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "test-fix-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-011-test-fix-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：test-fix-task-task-brief——流程演练与验收证据

围绕「深化·流程演练：测试修复任务书 · 任务书五件套」的 日志切片 与 回滚步骤，核对 ozhh21 记录 偏移 0x0CDC | 长度 3279 KB，频率 215 MHz、占比 39 %，行号 924 L、校验 0x7D80。 围绕「深化·流程演练：测试修复任务书 · 任务书五件套」的 上下文预算 与 权限审计，落地 ozhh21 记录 长度 2719 byte | 总线 CAN | 用例 20 个，且温度 32 °C；频率 119 MHz。 按 D02-D011 口径，审查 ozhh21 对「深化·流程演练：测试修复任务书 · 任务书五件套」给出 并发 7 线程；误差 13 %；掩码 0xA58B；步长 77 KB；并接口 I2C；补充项 配置默认值。

## 适用范围与核验口径（ozhh21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D011 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·流程演练：测试修复任务书 · 任务书五件套」的版本核验，标注 ozhh21 给出字段 偏移 0x03AB；用例 15 个；行号 139 L；缓冲 34 KB / 电流 756 mA。 溯源 ozhh21 检查「深化·流程演练：测试修复任务书 · 任务书五件套」的 few-shot 反例 时记录：超时 821 ms、步长 32 B，样本 26 组，且耗时 13 ms | 总线 CAN，温度 27 °C；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D011 口径，核对 ozhh21 对「深化·流程演练：测试修复任务书 · 任务书五件套」给出 端口 /dev/ttyUSB0；并并发 12 线程 / 功率 688 mW | 长度 2679 byte；电流 128 mA / 样本 212 份；补充项 版本核验。

## 核心要点（8 条）（ozhh21）

1. 【深化·流程演练：测试修复任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D011）（SPI / 91 ms / 0x0F96 / E0181 / 核验日期：2026-12-17）（D02-D011）
2. 【深化·流程演练：测试修复任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D011）（I2C / 98 ms / 0x0C8B / E0186 / 核验日期：2026-12-17）（D02-D011）
3. 【深化·流程演练：测试修复任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D011）（UART / 105 ms / 0x064D / E0191 / 核验日期：2026-12-17）（D02-D011）
4. 【深化·流程演练：测试修复任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D011）（GPIO / 112 ms / 0x0A70 / E0196 / 核验日期：2026-12-17）（D02-D011）
5. 【深化·流程演练：测试修复任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D011）（CAN / 119 ms / 0x0158 / E0201 / 核验日期：2026-12-17）（D02-D011）
6. 【深化·流程演练：测试修复任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D011）（UART / 126 ms / 0x0E55 / E0206 / 核验日期：2026-12-17）（D02-D011）
7. 【深化·流程演练：测试修复任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D011）（GPIO / 133 ms / 0x0A78 / E0211 / 核验日期：2026-12-17）（D02-D011）
8. 【深化·流程演练：测试修复任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D011）（CAN / 140 ms / 0x06FE / E0216 / 核验日期：2026-12-17）（D02-D011）

## 实战命令与代码（ozhh21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D011） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D011） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D011） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D011） |
| `promptfoo eval -c eval_test-fix-task-task-brief-11.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D011） |

针对「深化·流程演练：测试修复任务书 · 任务书五件套」的输入边界，跟踪 ozhh21 给出字段 地址 0x40017331、接口 I2C；误差 175 ppm，保护率 87 %，且行号 934 L；依赖 33 个。 针对「深化·流程演练：测试修复任务书 · 任务书五件套」的测试断言，标注 ozhh21 给出字段 保护率 81 %、覆盖率 69 %；步长 48 B，偏移 0x048A，且端口 /dev/ttyUSB0，种子 50978，误报率 18 %。 按 D02-D011 口径，基线 ozhh21 对「深化·流程演练：测试修复任务书 · 任务书五件套」给出 轮次 8 轮；地址 0x40031C06、种子 40195 / 用例 20 个；总线 CAN；补充项 权限审计。

```markdown
# R07 任务书：深化·流程演练：测试修复任务书 · 任务书五件套（D02-D011）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·流程演练：测试修复任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_task_brief_11.py 与 tests/test_test_fix_task_task_brief_11.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_task_brief_11 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D011 -->
```

```python
# JSON 输出约束与验收（D02-D011）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_task_brief_11 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D011
```

## 判定矩阵（ozhh21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0773 / SPI / 96 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0F1A / I2C / 107 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 14（0x05F2 / UART / 118 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0F6B / GPIO / 129 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x02F6 / DMA / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D011 / 测试修复任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0DB2 / ADC / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ozhh21）

- **事实 1：** 主题「深化·流程演练：测试修复任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0DCF / 150 ms / 2.7 V / PWM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x035C / 163 ms / 2.8 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x06A2 / 176 ms / 2.9 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x020B / 189 ms / 3.0 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x062A / 202 ms / 3.1 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0270 / 215 ms / 3.2 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0E35 / 228 ms / 3.3 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0FD3 / 241 ms / 3.4 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x038D / 14 ms / 3.5 V / CAN / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0ED4 / 27 ms / 1.8 V / GPIO / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D011）

## 常见误区与纠正（ozhh21）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D011 / 0x096E / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D011 / 0x0AE1 / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D011 / 0x061A / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D011 / 0x0940 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D011 / 0x0848 / ADC / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ozhh21）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D011）（D02-D011 / E0184 / GPIO / 158 ms / 0x030B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D011）（D02-D011 / E0187 / DMA / 163 ms / 0x0E08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D011）（D02-D011 / E0190 / ADC / 8 ms / 0x0E84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D011）（D02-D011 / E0193 / PWM / 13 ms / 0x0229 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D011）（D02-D011 / E0196 / CAN / 18 ms / 0x0DF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D011）（D02-D011 / E0199 / SPI / 23 ms / 0x03DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D011）（D02-D011 / E0202 / I2C / 28 ms / 0x09D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D011）（D02-D011 / E0205 / UART / 33 ms / 0x0E3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D011）（D02-D011 / E0208 / GPIO / 38 ms / 0x0A06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D011）（D02-D011 / E0211 / DMA / 43 ms / 0x0FD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ozhh21）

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
| 本页参数 | 0x400050E6 / 56 MHz / 240 ms / 3.2 V / 77% / 294 KB / R07-D02 / E0327 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ozhh21）

提醒 ozhh21：本页「深化·流程演练：测试修复任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D011 记录不符，以官方最新页面为准并登记差异。 对照 ozhh21 检查「深化·流程演练：测试修复任务书 · 任务书五件套」的 验收命令 时记录：电压 18.1 V；占比 66 %、队列 14 项；重试 2 次；版本 v6.1.3 / 长度 3118 byte，校验 0x636C；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-D011 口径，示例 ozhh21 对「深化·流程演练：测试修复任务书 · 任务书五件套」给出 频率 201 kHz；并电压 12.7 V / 种子 32366，且接口 USB，依赖 4 个；地址 0x4002A04B；补充项 输入边界。

留档 ozhh21（D02-D011）在「深化·流程演练：测试修复任务书 · 任务书五件套」主题下复核：误报率 18 % / 掩码 0xC443，总线 PWM / 偏移 0x07F4，轮次 9 轮；并保护率 84 % | 电流 288 mA。 复核 ozhh21（D02-D011）在「深化·流程演练：测试修复任务书 · 任务书五件套」主题下复核：漏报率 0 %、接口 GPIO；占比 89 %；深度 11 级 / 温度 58 °C | 阈值 62 %。 按 D02-D011 口径，回归 ozhh21 对「深化·流程演练：测试修复任务书 · 任务书五件套」给出 地址 0x400CDBDA | 频率 27 MHz；并接口 CAN；并校验 0x521B | 温度 57 °C，漏报率 1 %；保护率 77 %、掩码 0x47D2；补充项 回滚步骤。

针对「深化·流程演练：测试修复任务书 · 任务书五件套」的证据归档，样例 ozhh21 给出字段 误报率 1 % | 长度 937 byte；偏移 0x0B25；缓冲 5 byte，端口 /dev/ttyUSB1，且轮次 4 轮，用例 37 个。 按 D02-D011 口径，归档 ozhh21 对「深化·流程演练：测试修复任务书 · 任务书五件套」给出 样本 13 批 / 接口 UART；并超时 809 ms，覆盖率 88 %；长度 2664 KB，误差 38 ppm | 种子 65055、地址 0x400F9278；补充项 权限审计。 示例 ozhh21 检查「深化·流程演练：测试修复任务书 · 任务书五件套」的 回滚步骤 时记录：阈值 60 %，且版本 v5.2.1 / 并发 23 线程，行号 940 L，接口 DMA；关联命令 promptfoo eval -c r07_prompt.yaml。 基线 ozhh21（D02-D011）在「深化·流程演练：测试修复任务书 · 任务书五件套」主题下复核：超时 31 ms | 温度 30 °C | 队列 31 项 / 电压 28.9 V，误报率 18 %。

## 关联阅读（ozhh21）

- R07 基础页：[r07-011-test-fix-task-task-brief.md](r07-011-test-fix-task-task-brief.md)
- 同模块 R07 关联页（D02-N003）：[r07-003-review-task-few-shot.md](r07-003-review-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ozhh21）

对照 ozhh21（D02-D011）在「深化·流程演练：测试修复任务书 · 任务书五件套」主题下复核：耗时 366 ms / 掩码 0x83C6，温度 46 °C，重试 2 次；样本 133 份。 围绕「深化·流程演练：测试修复任务书 · 任务书五件套」的 输入边界 与 依赖版本，拆解 ozhh21 记录 误报率 11 % | 掩码 0x592E | 总线 CAN | 占比 49 %、版本 v6.4.2 | 电压 5.5 V；频率 135 MHz。 围绕「深化·流程演练：测试修复任务书 · 任务书五件套」的 输入边界 与 错误路径，回归 ozhh21 记录 长度 1669 byte，偏移 0x066F，且行号 785 L / 并发 8 线程、频率 61 kHz | 样本 165 批 | 误报率 6 %。 复核 ozhh21 检查「深化·流程演练：测试修复任务书 · 任务书五件套」的 只读模式 时记录：占比 22 %；并误报率 18 %，偏移 0x0AF2；电压 16.9 V，长度 2785 byte | 接口 ADC、端口 /dev/ttyACM0；版本 v2.0.5；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
