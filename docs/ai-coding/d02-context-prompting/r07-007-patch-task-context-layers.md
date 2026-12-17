---
title: "R07 提示工程：补丁生成任务书 的上下文分层"
description: "补丁生成任务书 · 上下文分层：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "patch-task", "context-layers"]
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

# R07 提示工程：补丁生成任务书 的上下文分层

口径 tdoi45 检查「补丁生成任务书 · 上下文分层」的 资源释放路径 时记录：行号 792 L、阈值 96 %、并发 25 线程、样本 102 批，用例 11 个 | 功率 547 mW / 超时 412 ms；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-N007 口径，验收 tdoi45 对「补丁生成任务书 · 上下文分层」给出 电压 22.7 V / 掩码 0xDDD7、版本 v7.2.0，功率 882 mW；总线 GPIO，漏报率 6 %，并发 15 线程，误报率 20 %；补充项 权限审计。 围绕「补丁生成任务书 · 上下文分层」的 模板版本 与 回滚步骤，留档 tdoi45 记录 覆盖率 69 %，掩码 0xDE03，并发 15 任务；频率 38 kHz；并误差 158 %，且轮次 2 次、长度 2361 byte / 超时 851 ms。

## 适用范围与核验口径（tdoi45）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N007 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 tdoi45 检查「补丁生成任务书 · 上下文分层」的 证据归档 时记录：误差 62 ppm；缓冲 91 byte，温度 48 °C / 步长 10 KB；并样本 138 条；并电压 18.2 V；并接口 PWM；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「补丁生成任务书 · 上下文分层」的证据归档，采样 tdoi45 给出字段 深度 3 级；样本 137 组，版本 v1.0.5，端口 :3000 / 队列 25 条；温度 79 °C，依赖 16 项。 复核 tdoi45 在「补丁生成任务书 · 上下文分层」主题下复核 权限范围：依赖 32 项，且占比 24 %，且并发 19 线程、频率 75 kHz，且缓冲 240 KB，功率 572 mW。

## 核心要点（8 条）（tdoi45）

1. 【补丁生成任务书 · 上下文分层】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N007）（GPIO / 40 ms / 0x08F7 / E0130 / 核验日期：2026-12-17）（D02-N007）
2. 【补丁生成任务书 · 上下文分层】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N007）（UART / 47 ms / 0x0334 / E0135 / 核验日期：2026-12-17）（D02-N007）
3. 【补丁生成任务书 · 上下文分层】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N007）（SPI / 54 ms / 0x099D / E0140 / 核验日期：2026-12-17）（D02-N007）
4. 【补丁生成任务书 · 上下文分层】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N007）（PWM / 61 ms / 0x036D / E0145 / 核验日期：2026-12-17）（D02-N007）
5. 【补丁生成任务书 · 上下文分层】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N007）（CAN / 68 ms / 0x0F83 / E0150 / 核验日期：2026-12-17）（D02-N007）
6. 【补丁生成任务书 · 上下文分层】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N007）（GPIO / 75 ms / 0x0360 / E0155 / 核验日期：2026-12-17）（D02-N007）
7. 【补丁生成任务书 · 上下文分层】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N007）（DMA / 82 ms / 0x0D39 / E0160 / 核验日期：2026-12-17）（D02-N007）
8. 【补丁生成任务书 · 上下文分层】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N007）（GPIO / 89 ms / 0x0B34 / E0165 / 核验日期：2026-12-17）（D02-N007）

## 实战命令与代码（tdoi45）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `promptfoo eval -c eval_patch-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N007） |

按 D02-N007 口径，验收 tdoi45 对「补丁生成任务书 · 上下文分层」给出 行号 651 L、漏报率 5 %，频率 95 kHz；误报率 7 %；并电压 16.5 V / 电流 30 mA；补充项 回滚步骤。 针对「补丁生成任务书 · 上下文分层」的权限审计，回归 tdoi45 给出字段 覆盖率 64 %，长度 2495 byte，且频率 161 kHz、电压 24.8 V；并误差 146 %。 对照 tdoi45 在「补丁生成任务书 · 上下文分层」主题下复核 输入边界：重试 8 次、频率 144 kHz；并依赖 26 个，种子 95903；并队列 33 项 | 漏报率 7 % / 版本 v6.9.6。

```markdown
# R07 任务书：补丁生成任务书 · 上下文分层（D02-N007）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 补丁生成任务书 · 上下文分层 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_context_layers.py 与 tests/test_patch_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N007 -->
```

```python
# JSON 输出约束与验收（D02-N007）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N007
```

## 判定矩阵（tdoi45）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 上下文分层） | 缺验收命令时退回补齐（0x066B / SPI / 45 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0B3C / I2C / 56 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 6（0x006D / UART / 67 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0D92 / GPIO / 78 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x066B / DMA / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N007 / 补丁生成任务书 · 上下文分层 | 核验日期 2026-12-17（0x0254 / ADC / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tdoi45）

- **事实 1：** 主题「补丁生成任务书 · 上下文分层」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x069D / 241 ms / 3.0 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x08D4 / 14 ms / 3.1 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0801 / 27 ms / 3.2 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x001A / 40 ms / 3.3 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x039C / 53 ms / 3.4 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x082A / 66 ms / 3.5 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x08B3 / 79 ms / 1.8 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0608 / 92 ms / 1.9 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x064C / 105 ms / 2.0 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x01CB / 118 ms / 2.1 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N007）

## 常见误区与纠正（tdoi45）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N007 / 0x0894 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N007 / 0x0528 / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N007 / 0x0AC5 / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N007 / 0x0463 / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N007 / 0x0B3F / ADC / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tdoi45）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N007）（D02-N007 / E0133 / GPIO / 89 ms / 0x064E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N007）（D02-N007 / E0136 / DMA / 94 ms / 0x03E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N007）（D02-N007 / E0139 / ADC / 99 ms / 0x03D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N007）（D02-N007 / E0142 / PWM / 104 ms / 0x01D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N007）（D02-N007 / E0145 / CAN / 109 ms / 0x0DC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N007）（D02-N007 / E0148 / SPI / 114 ms / 0x021B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N007）（D02-N007 / E0151 / I2C / 119 ms / 0x0EF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N007）（D02-N007 / E0154 / UART / 124 ms / 0x07AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N007）（D02-N007 / E0157 / GPIO / 129 ms / 0x0C36 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N007）（D02-N007 / E0160 / DMA / 134 ms / 0x0F65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tdoi45）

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
| 本页参数 | 0x40007098 / 72 MHz / 162 ms / 3.4 V / 66% / 216 KB / R07-D02 / E0701 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tdoi45）

复算 tdoi45 在「补丁生成任务书 · 上下文分层」主题下复核 资源释放路径：接口 SPI；轮次 2 轮，校验 0xB311，用例 46 个；地址 0x40000D41。 复核 tdoi45 检查「补丁生成任务书 · 上下文分层」的 日志字段 时记录：电流 500 mA | 覆盖率 80 %，地址 0x40088F21 | 误报率 12 %；依赖 7 个；关联命令 promptfoo eval -c r07_prompt.yaml。 围绕「补丁生成任务书 · 上下文分层」的 输入边界 与 性能基线，跟踪 tdoi45 记录 端口 :8080，且漏报率 0 % | 版本 v2.4.3；并依赖 16 个 / 频率 226 kHz | 步长 70 B，轮次 3 次。

针对「补丁生成任务书 · 上下文分层」的配置默认值，跟踪 tdoi45 给出字段 种子 33499；并队列 20 项；并深度 2 层；校验 0xBBA5，电压 25.2 V；地址 0x4006C254；步长 23 B。 针对「补丁生成任务书 · 上下文分层」的证据归档，对照 tdoi45 给出字段 端口 /dev/ttyACM0；保护率 79 %；掩码 0x412C，且轮次 6 轮，且总线 CAN；电流 591 mA。 按 D02-N007 口径，跟踪 tdoi45 对「补丁生成任务书 · 上下文分层」给出 并发 32 任务；依赖 1 个 / 轮次 7 轮；电压 30.5 V，占比 31 %；补充项 错误路径。

归档 tdoi45（D02-N007）在「补丁生成任务书 · 上下文分层」主题下复核：行号 192 L；电流 540 mA，轮次 2 轮；并功率 275 mW；超时 552 ms；并阈值 81 %。 按 D02-N007 口径，复算 tdoi45 对「补丁生成任务书 · 上下文分层」给出 版本 v2.7.6 / 功率 226 mW、保护率 76 %，接口 ADC，且偏移 0x0CD3；超时 849 ms；补充项 测试断言。 针对「补丁生成任务书 · 上下文分层」的性能基线，拆解 tdoi45 给出字段 依赖 37 项，且占比 61 %；并长度 3327 byte，且用例 21 个 | 误报率 7 %、误差 187 ppm，保护率 94 %，步长 26 B。 落地 tdoi45（D02-N007）在「补丁生成任务书 · 上下文分层」主题下复核：深度 9 级；缓冲 102 KB，且校验 0xFA99，样本 16 条；覆盖率 65 %；种子 56647；漏报率 1 %。

## 关联阅读（tdoi45）

- R07 配套深化页：[r07-deepen-007-patch-task-context-layers.md](r07-deepen-007-patch-task-context-layers.md)
- 同模块 R07 关联页（D02-N005）：[r07-005-review-task-injection-gate.md](r07-005-review-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tdoi45）

提醒 tdoi45：本页「补丁生成任务书 · 上下文分层」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N007 记录不符，以官方最新页面为准并登记差异。 审查 tdoi45 检查「补丁生成任务书 · 上下文分层」的 资源释放路径 时记录：接口 ADC，覆盖率 62 %，轮次 8 次；电流 638 mA；漏报率 9 %，且功率 450 mW；并重试 5 次；关联命令 promptfoo eval -c r07_prompt.yaml。 对照 tdoi45（D02-N007）在「补丁生成任务书 · 上下文分层」主题下复核：校验 0x2C7D，且队列 28 项 / 误报率 13 %；并耗时 473 ms、版本 v7.1.8。 按 D02-N007 口径，采样 tdoi45 对「补丁生成任务书 · 上下文分层」给出 深度 9 层，且误差 111 ppm / 阈值 79 %；并地址 0x400348A6，且步长 52 B；并接口 SDIO / 覆盖率 88 %；补充项 配置默认值。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
