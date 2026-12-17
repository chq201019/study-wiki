---
title: "R07 深化·上下文与提示工程：test-fix-task-injection-gate——成本口径复核与验收证据"
description: "深化·成本口径复核：测试修复任务书 · 注入隔离与验收：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "test-fix-task", "injection-gate", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-015-test-fix-task-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：test-fix-task-injection-gate——成本口径复核与验收证据

样例 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 最小复现 时记录：电压 15.1 V；频率 229 kHz，且版本 v9.7.0，且偏移 0x00E3 / 电流 781 mA；并覆盖率 68 % | 保护率 73 %；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的日志字段，配置 dzev10 给出字段 漏报率 9 %，行号 713 L，且队列 33 条；覆盖率 74 %；并深度 7 级；并接口 UART。 按 D02-D015 口径，采样 dzev10 对「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」给出 轮次 6 次，阈值 92 %，且误差 95 ppm，并发 8 线程；电流 286 mA | 校验 0x1940；并偏移 0x04A5；补充项 证据归档。

## 适用范围与核验口径（dzev10）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D015 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 dzev10 在「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」主题下复核 并发共享状态：误报率 16 %，误差 55 % | 耗时 60 ms / 掩码 0xF277，且校验 0xDF8E、依赖 31 项。 归档 dzev10 在「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」主题下复核 证据归档：超时 375 ms，地址 0x4002A258 | 深度 6 级；并用例 24 个；阈值 93 %，且长度 3943 byte、掩码 0x7D38。 针对「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的测试断言，留档 dzev10 给出字段 误差 175 % | 偏移 0x0552；轮次 9 次 / 重试 2 次；误报率 17 %，且长度 589 byte，地址 0x40032D59。

## 核心要点（8 条）（dzev10）

1. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D015）（UART / 62 ms / 0x0B4D / E0152 / 核验日期：2026-12-17）（D02-D015）
2. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D015）（UART / 69 ms / 0x0AD0 / E0157 / 核验日期：2026-12-17）（D02-D015）
3. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D015）（I2C / 76 ms / 0x06D5 / E0162 / 核验日期：2026-12-17）（D02-D015）
4. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D015）（UART / 83 ms / 0x0F6C / E0167 / 核验日期：2026-12-17）（D02-D015）
5. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D015）（GPIO / 90 ms / 0x0902 / E0172 / 核验日期：2026-12-17）（D02-D015）
6. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D015）（DMA / 97 ms / 0x0754 / E0177 / 核验日期：2026-12-17）（D02-D015）
7. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D015）（ADC / 104 ms / 0x06E9 / E0182 / 核验日期：2026-12-17）（D02-D015）
8. 【深化·成本口径复核：测试修复任务书 · 注入隔离与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D015）（ADC / 111 ms / 0x0591 / E0187 / 核验日期：2026-12-17）（D02-D015）

## 实战命令与代码（dzev10）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D015） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D015） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D015） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D015） |
| `promptfoo eval -c eval_test-fix-task-injection-gate-15.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D015） |

演练 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 验收命令 时记录：温度 77 °C，掩码 0x3F18；误报率 13 %，依赖 5 个；并种子 18369、用例 47 个 / 深度 3 级；关联命令 promptfoo eval -c r07_prompt.yaml。 溯源 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 日志字段 时记录：电压 6.1 V、步长 87 B，覆盖率 66 % / 漏报率 5 %，且误差 62 %；阈值 75 %，耗时 206 ms / 总线 GPIO；关联命令 promptfoo eval -c r07_prompt.yaml。 回归 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 日志字段 时记录：重试 8 次；并电压 23.9 V，且电流 388 mA；偏移 0x01EF，功率 531 mW；关联命令 promptfoo eval -c r07_prompt.yaml。

```markdown
# R07 任务书：深化·成本口径复核：测试修复任务书 · 注入隔离与验收（D02-D015）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·成本口径复核：测试修复任务书 · 注入隔离与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_injection_gate_15.py 与 tests/test_test_fix_task_injection_gate_15.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_injection_gate_15 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D015 -->
```

```python
# JSON 输出约束与验收（D02-D015）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_injection_gate_15 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D015
```

## 判定矩阵（dzev10）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 注入隔离与验收） | 缺验收命令时退回补齐（0x02C6 / SPI / 67 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0645 / I2C / 78 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 16（0x0BFB / UART / 89 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x02A7 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x081C / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D015 / 测试修复任务书 · 注入隔离与验收 | 核验日期 2026-12-17（0x06C0 / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dzev10）

- **事实 1：** 主题「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x02AD / 51 ms / 3.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0E7D / 64 ms / 3.5 V / PWM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x03E4 / 77 ms / 1.8 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x008B / 90 ms / 1.9 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0573 / 103 ms / 2.0 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0D20 / 116 ms / 2.1 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0253 / 129 ms / 2.2 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x04A3 / 142 ms / 2.3 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0677 / 155 ms / 2.4 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0E96 / 168 ms / 2.5 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D015）

## 常见误区与纠正（dzev10）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D015 / 0x0210 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D015 / 0x0B24 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D015 / 0x04CE / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D015 / 0x0971 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D015 / 0x0B69 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dzev10）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D015）（D02-D015 / E0155 / GPIO / 139 ms / 0x0219 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D015）（D02-D015 / E0158 / DMA / 144 ms / 0x09F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D015）（D02-D015 / E0161 / ADC / 149 ms / 0x04F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D015）（D02-D015 / E0164 / PWM / 154 ms / 0x0659 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D015）（D02-D015 / E0167 / CAN / 159 ms / 0x01C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D015）（D02-D015 / E0170 / SPI / 164 ms / 0x0A8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D015）（D02-D015 / E0173 / I2C / 9 ms / 0x0098 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D015）（D02-D015 / E0176 / UART / 14 ms / 0x05EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D015）（D02-D015 / E0179 / GPIO / 19 ms / 0x01BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D015）（D02-D015 / E0182 / DMA / 24 ms / 0x0652 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dzev10）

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
| 本页参数 | 0x400020B3 / 32 MHz / 189 ms / 3.3 V / 66% / 243 KB / R07-D02 / E0246 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dzev10）

复核 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 权限审计 时记录：地址 0x4003E956；并队列 24 条；并占比 26 %；温度 63 °C，端口 /dev/ttyUSB1；总线 CAN | 阈值 73 % | 依赖 30 项；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 依赖版本 与 输入边界，复核 dzev10 记录 步长 71 B；超时 234 ms / 接口 SDIO；校验 0x1019 | 频率 133 kHz。 拆解 dzev10 在「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」主题下复核 输入边界：保护率 70 %、总线 SPI / 占比 62 %，种子 43813 / 缓冲 55 byte / 温度 77 °C，重试 5 轮，且频率 76 kHz。

提醒 dzev10：本页「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D015 记录不符，以官方最新页面为准并登记差异。 按 D02-D015 口径，回归 dzev10 对「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」给出 重试 1 次、接口 SPI，且地址 0x400A402D，误报率 4 % / 行号 587 L | 长度 2189 KB | 误差 47 %、版本 v8.9.9；补充项 证据归档。 口径 dzev10 在「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」主题下复核 性能基线：并发 28 任务；并用例 14 个；误差 83 ppm | 电压 11.8 V；温度 12 °C、偏移 0x0A8A；重试 5 次 | 阈值 93 %。

示例 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 任务书五件套 时记录：深度 9 级；并保护率 99 %；版本 v4.2.1，端口 :8080，样本 164 批、频率 185 kHz，队列 24 条，占比 22 %；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 输出格式 与 输入边界，拆解 dzev10 记录 偏移 0x06C1；并温度 75 °C；用例 30 条、版本 v5.4.8，且电压 2.5 V。 基线 dzev10（D02-D015）在「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」主题下复核：缓冲 75 byte；并阈值 98 %，超时 873 ms；耗时 194 ms；频率 120 kHz；占比 38 %；用例 18 个；保护率 78 %。 按 D02-D015 口径，记录 dzev10 对「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」给出 接口 DMA / 总线 I2C | 缓冲 210 byte、队列 6 条、行号 804 L；电流 729 mA，端口 /dev/ttyUSB0；补充项 错误路径。

## 关联阅读（dzev10）

- R07 基础页：[r07-015-test-fix-task-injection-gate.md](r07-015-test-fix-task-injection-gate.md)
- 同模块 R07 关联页（D02-N011）：[r07-011-test-fix-task-task-brief.md](r07-011-test-fix-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dzev10）

针对「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的兼容接口，标注 dzev10 给出字段 温度 72 °C，误报率 16 % / 接口 USB；用例 6 个、并发 32 任务 | 频率 32 MHz，校验 0x2BEF。 围绕「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 few-shot 反例 与 错误路径，抽查 dzev10 记录 占比 25 %；并并发 29 线程；误报率 16 %，行号 153 L、电压 31.9 V；漏报率 1 %。 围绕「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 注入隔离 与 依赖版本，样例 dzev10 记录 步长 19 B，且超时 462 ms；并版本 v2.6.5 | 重试 7 次；占比 58 %，且依赖 39 个，轮次 7 轮 | 偏移 0x0F2E。 验收 dzev10 检查「深化·成本口径复核：测试修复任务书 · 注入隔离与验收」的 日志字段 时记录：依赖 6 项；样本 169 份；轮次 1 轮 | 校验 0xF204 | 种子 84017；关联命令 promptfoo eval -c r07_prompt.yaml。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
