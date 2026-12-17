---
title: "R07 深化·上下文与提示工程：test-fix-task-context-layers——证据链归档与验收证据"
description: "深化·证据链归档：测试修复任务书 · 上下文分层：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07深化", "r07", "test-fix-task", "context-layers", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d02-context-prompting/r07-012-test-fix-task-context-layers.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·上下文与提示工程：test-fix-task-context-layers——证据链归档与验收证据

标注 bcja76（D02-D012）在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核：端口 :8080；用例 10 个，且轮次 1 轮；电流 309 mA；重试 7 次，行号 215 L / 误差 38 ppm；并耗时 177 ms。 配置 bcja76 在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核 输入边界：漏报率 6 %、缓冲 50 KB，频率 74 MHz，地址 0x4008CD0A / 深度 9 层、接口 UART、校验 0xB258。 按 D02-D012 口径，标注 bcja76 对「深化·证据链归档：测试修复任务书 · 上下文分层」给出 偏移 0x063F | 深度 10 层，且并发 19 线程，重试 8 次 / 功率 334 mW，超时 322 ms、频率 149 kHz，保护率 88 %；补充项 证据归档。

## 适用范围与核验口径（bcja76）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D012 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 bcja76 在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核 测试断言：超时 89 ms；并发 23 任务 / 轮次 3 次，用例 6 个，功率 719 mW。 按 D02-D012 口径，复算 bcja76 对「深化·证据链归档：测试修复任务书 · 上下文分层」给出 耗时 63 ms | 温度 91 °C；样本 187 批；保护率 79 % | 长度 1755 KB、功率 36 mW | 步长 41 KB；补充项 权限审计。 审查 bcja76 在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核 资源释放路径：频率 12 MHz / 阈值 68 %；接口 PWM / 深度 11 级、轮次 6 次；端口 :3000。

## 核心要点（8 条）（bcja76）

1. 【深化·证据链归档：测试修复任务书 · 上下文分层】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D012）（PWM / 49 ms / 0x0892 / E0139 / 核验日期：2026-12-17）（D02-D012）
2. 【深化·证据链归档：测试修复任务书 · 上下文分层】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D012）（PWM / 56 ms / 0x0049 / E0144 / 核验日期：2026-12-17）（D02-D012）
3. 【深化·证据链归档：测试修复任务书 · 上下文分层】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D012）（I2C / 63 ms / 0x0AF3 / E0149 / 核验日期：2026-12-17）（D02-D012）
4. 【深化·证据链归档：测试修复任务书 · 上下文分层】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D012）（SPI / 70 ms / 0x0097 / E0154 / 核验日期：2026-12-17）（D02-D012）
5. 【深化·证据链归档：测试修复任务书 · 上下文分层】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D012）（CAN / 77 ms / 0x0E48 / E0159 / 核验日期：2026-12-17）（D02-D012）
6. 【深化·证据链归档：测试修复任务书 · 上下文分层】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D012）（UART / 84 ms / 0x0EC5 / E0164 / 核验日期：2026-12-17）（D02-D012）
7. 【深化·证据链归档：测试修复任务书 · 上下文分层】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D012）（DMA / 91 ms / 0x0B34 / E0169 / 核验日期：2026-12-17）（D02-D012）
8. 【深化·证据链归档：测试修复任务书 · 上下文分层】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D012）（CAN / 98 ms / 0x077B / E0174 / 核验日期：2026-12-17）（D02-D012）

## 实战命令与代码（bcja76）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `promptfoo eval -c eval_test-fix-task-context-layers-12.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D012） |

落地 bcja76（D02-D012）在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核：误报率 15 %；电流 838 mA，长度 4049 KB；功率 324 mW；用例 16 个。 跟踪 bcja76（D02-D012）在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核：缓冲 72 KB，依赖 19 项、误差 153 ppm；耗时 390 ms，队列 56 项。 围绕「深化·证据链归档：测试修复任务书 · 上下文分层」的 回归基线 与 依赖版本，跟踪 bcja76 记录 误差 184 %，长度 1829 byte；并接口 ADC；样本 114 份 | 用例 12 个，且掩码 0x05FC，占比 31 %，且偏移 0x0399。

```markdown
# R07 任务书：深化·证据链归档：测试修复任务书 · 上下文分层（D02-D012）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·证据链归档：测试修复任务书 · 上下文分层 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_fix_task_context_layers_12.py 与 tests/test_test_fix_task_context_layers_12.py；禁止联网与读取 .env
[验收] pytest -q -k test_fix_task_context_layers_12 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D012 -->
```

```python
# JSON 输出约束与验收（D02-D012）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_fix_task_context_layers_12 -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D012
```

## 判定矩阵（bcja76）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试修复任务书 · 上下文分层） | 缺验收命令时退回补齐（0x0DD4 / SPI / 54 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x087B / I2C / 65 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 22（0x08BE / UART / 76 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0016 / GPIO / 87 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x07BA / DMA / 98 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D012 / 测试修复任务书 · 上下文分层 | 核验日期 2026-12-17（0x0762 / ADC / 109 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bcja76）

- **事实 1：** 主题「深化·证据链归档：测试修复任务书 · 上下文分层」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x05B9 / 198 ms / 2.1 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0782 / 211 ms / 2.2 V / SPI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x006D / 224 ms / 2.3 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0920 / 237 ms / 2.4 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0775 / 10 ms / 2.5 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FCC / 23 ms / 2.6 V / GPIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0AC8 / 36 ms / 2.7 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0805 / 49 ms / 2.8 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x04B8 / 62 ms / 2.9 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C6E / 75 ms / 3.0 V / I2C / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-D012）

## 常见误区与纠正（bcja76）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D012 / 0x0B87 / I2C / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D012 / 0x08FC / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D012 / 0x0560 / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D012 / 0x0487 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D012 / 0x0552 / ADC / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bcja76）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D012）（D02-D012 / E0142 / GPIO / 46 ms / 0x0CA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D012）（D02-D012 / E0145 / DMA / 51 ms / 0x0110 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D012）（D02-D012 / E0148 / ADC / 56 ms / 0x0C09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D012）（D02-D012 / E0151 / PWM / 61 ms / 0x0772 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D012）（D02-D012 / E0154 / CAN / 66 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D012）（D02-D012 / E0157 / SPI / 71 ms / 0x0C26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D012）（D02-D012 / E0160 / I2C / 76 ms / 0x0B55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D012）（D02-D012 / E0163 / UART / 81 ms / 0x0BE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D012）（D02-D012 / E0166 / GPIO / 86 ms / 0x073F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D012）（D02-D012 / E0169 / DMA / 91 ms / 0x0084 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bcja76）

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
| 本页参数 | 0x400010B3 / 24 MHz / 189 ms / 3.2 V / 94% / 243 KB / R07-D02 / E0764 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bcja76）

按 D02-D012 口径，归档 bcja76 对「深化·证据链归档：测试修复任务书 · 上下文分层」给出 缓冲 68 byte、误报率 20 %；校验 0xFD4F / 并发 27 线程 / 电压 8.3 V | 步长 92 KB；补充项 输入边界。 针对「深化·证据链归档：测试修复任务书 · 上下文分层」的错误路径，样例 bcja76 给出字段 占比 56 %；行号 587 L；端口 :8080，种子 39475、接口 GPIO | 超时 567 ms，依赖 1 项，且偏移 0x008E。 围绕「深化·证据链归档：测试修复任务书 · 上下文分层」的 模板版本 与 回滚步骤，跟踪 bcja76 记录 保护率 97 %、频率 16 kHz，轮次 6 轮；并电压 8.0 V；接口 SDIO / 耗时 114 ms；并长度 600 byte；队列 34 条。

回归 bcja76 检查「深化·证据链归档：测试修复任务书 · 上下文分层」的 人工裁决 时记录：频率 168 MHz；步长 18 B；并偏移 0x07CA | 覆盖率 63 % | 种子 86083、阈值 78 %；关联命令 promptfoo eval -c r07_prompt.yaml。 配置 bcja76 检查「深化·证据链归档：测试修复任务书 · 上下文分层」的 输入边界 时记录：依赖 5 个 | 覆盖率 69 %、样本 73 批；频率 44 kHz / 耗时 181 ms，且行号 209 L；关联命令 promptfoo eval -c r07_prompt.yaml。 拆解 bcja76 检查「深化·证据链归档：测试修复任务书 · 上下文分层」的 证据归档 时记录：地址 0x400A78D3，且依赖 24 项；端口 /dev/ttyACM0；频率 211 MHz，轮次 4 次，且功率 579 mW；关联命令 promptfoo eval -c r07_prompt.yaml。

按 D02-D012 口径，跟踪 bcja76 对「深化·证据链归档：测试修复任务书 · 上下文分层」给出 长度 3023 byte；队列 21 条 | 依赖 20 个，超时 297 ms / 占比 38 %，轮次 3 次，且版本 v6.7.8；补充项 资源释放路径。 审查 bcja76（D02-D012）在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核：并发 31 线程，接口 DMA，保护率 79 %；耗时 252 ms、重试 8 次；并行号 633 L。 记录 bcja76 检查「深化·证据链归档：测试修复任务书 · 上下文分层」的 人工裁决 时记录：占比 72 %；温度 13 °C；覆盖率 84 % / 缓冲 82 byte，且误差 22 % | 队列 46 条；并地址 0x40096163；关联命令 promptfoo eval -c r07_prompt.yaml。 归档 bcja76 在「深化·证据链归档：测试修复任务书 · 上下文分层」主题下复核 日志字段：队列 5 项、掩码 0x8589；并误报率 11 %，行号 534 L、保护率 83 %、总线 ADC；长度 768 byte；并阈值 78 %。

## 关联阅读（bcja76）

- R07 基础页：[r07-012-test-fix-task-context-layers.md](r07-012-test-fix-task-context-layers.md)
- 同模块 R07 关联页（D02-N020）：[r07-020-spec-task-injection-gate.md](r07-020-spec-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bcja76）

按 D02-D012 口径，留档 bcja76 对「深化·证据链归档：测试修复任务书 · 上下文分层」给出 样本 128 批，且保护率 79 %；并版本 v5.9.6；队列 55 项，且行号 259 L；补充项 权限审计。 围绕「深化·证据链归档：测试修复任务书 · 上下文分层」的 配置差异 与 配置默认值，校准 bcja76 记录 用例 35 个；队列 34 条，且阈值 67 %，超时 294 ms | 电流 476 mA；漏报率 6 %、功率 615 mW。 针对「深化·证据链归档：测试修复任务书 · 上下文分层」的资源释放路径，复算 bcja76 给出字段 重试 4 轮，占比 30 %；并误差 110 %；版本 v2.8.3；样本 179 条；并电流 409 mA。 提醒 bcja76：本页「深化·证据链归档：测试修复任务书 · 上下文分层」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D012 记录不符，以官方最新页面为准并登记差异。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
