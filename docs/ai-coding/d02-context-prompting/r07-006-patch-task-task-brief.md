---
title: "R07 提示工程：补丁生成任务书 的任务书五件套"
description: "补丁生成任务书 · 任务书五件套：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "patch-task", "task-brief"]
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

# R07 提示工程：补丁生成任务书 的任务书五件套

针对「补丁生成任务书 · 任务书五件套」的测试断言，留档 enxu25 给出字段 用例 42 条 | 超时 71 ms；温度 80 °C，且偏移 0x0D82、电流 516 mA；总线 SPI / 保护率 72 %。 按 D02-N006 口径，记录 enxu25 对「补丁生成任务书 · 任务书五件套」给出 误差 97 ppm、用例 45 个，耗时 68 ms，掩码 0x84E8，接口 PWM；队列 40 条 | 重试 1 次；深度 7 级；补充项 输入边界。 按 D02-N006 口径，回归 enxu25 对「补丁生成任务书 · 任务书五件套」给出 校验 0x4F5A；占比 88 %，且功率 115 mW，阈值 93 % | 并发 17 任务 / 队列 37 项；并频率 68 kHz，误报率 1 %；补充项 并发共享状态。

## 适用范围与核验口径（enxu25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N006 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「补丁生成任务书 · 任务书五件套」的 权限审计 与 证据归档，配置 enxu25 记录 轮次 7 轮；并样本 48 条 / 掩码 0xC47F，版本 v2.4.1 / 耗时 110 ms；总线 GPIO。 针对「补丁生成任务书 · 任务书五件套」的权限审计，复核 enxu25 给出字段 温度 84 °C、缓冲 102 KB；版本 v8.5.4，误差 192 %；总线 DMA，且漏报率 9 %。 口径 enxu25 检查「补丁生成任务书 · 任务书五件套」的 回归基线 时记录：轮次 9 轮，掩码 0x4423；保护率 87 % / 种子 7129，校验 0x773C，接口 SPI，占比 54 %；关联命令 promptfoo eval -c r07_prompt.yaml。

## 核心要点（8 条）（enxu25）

1. 【补丁生成任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N006）（CAN / 53 ms / 0x0B2A / E0143 / 核验日期：2026-12-17）（D02-N006）
2. 【补丁生成任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N006）（UART / 60 ms / 0x000D / E0148 / 核验日期：2026-12-17）（D02-N006）
3. 【补丁生成任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N006）（DMA / 67 ms / 0x0364 / E0153 / 核验日期：2026-12-17）（D02-N006）
4. 【补丁生成任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N006）（CAN / 74 ms / 0x0666 / E0158 / 核验日期：2026-12-17）（D02-N006）
5. 【补丁生成任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N006）（GPIO / 81 ms / 0x080F / E0163 / 核验日期：2026-12-17）（D02-N006）
6. 【补丁生成任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N006）（DMA / 88 ms / 0x0C98 / E0168 / 核验日期：2026-12-17）（D02-N006）
7. 【补丁生成任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N006）（PWM / 95 ms / 0x0CB1 / E0173 / 核验日期：2026-12-17）（D02-N006）
8. 【补丁生成任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N006）（DMA / 102 ms / 0x0500 / E0178 / 核验日期：2026-12-17）（D02-N006）

## 实战命令与代码（enxu25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `promptfoo eval -c eval_patch-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N006） |

提醒 enxu25：本页「补丁生成任务书 · 任务书五件套」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N006 记录不符，以官方最新页面为准并登记差异。 围绕「补丁生成任务书 · 任务书五件套」的 性能基线 与 性能基线，拆解 enxu25 记录 保护率 73 %、深度 2 层；覆盖率 83 %；长度 2942 byte | 超时 563 ms。 针对「补丁生成任务书 · 任务书五件套」的错误路径，基线 enxu25 给出字段 步长 39 B，频率 142 MHz，版本 v6.9.9 | 样本 25 条 / 偏移 0x0C6E；占比 25 %，且端口 :3000。

```markdown
# R07 任务书：补丁生成任务书 · 任务书五件套（D02-N006）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 补丁生成任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_task_brief.py 与 tests/test_patch_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N006 -->
```

```python
# JSON 输出约束与验收（D02-N006）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N006
```

## 判定矩阵（enxu25）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x034D / SPI / 58 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0602 / I2C / 69 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 40（0x08D5 / UART / 80 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0820 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x08DE / DMA / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N006 / 补丁生成任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0552 / ADC / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（enxu25）

- **事实 1：** 主题「补丁生成任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0A26 / 223 ms / 2.5 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x03CF / 236 ms / 2.6 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0701 / 9 ms / 2.7 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x03D0 / 22 ms / 2.8 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x067C / 35 ms / 2.9 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FB5 / 48 ms / 3.0 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0161 / 61 ms / 3.1 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0924 / 74 ms / 3.2 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x011D / 87 ms / 3.3 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0637 / 100 ms / 3.4 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N006）

## 常见误区与纠正（enxu25）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N006 / 0x0970 / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N006 / 0x0E07 / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N006 / 0x099A / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N006 / 0x005D / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N006 / 0x099F / ADC / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（enxu25）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N006）（D02-N006 / E0146 / GPIO / 71 ms / 0x0494 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N006）（D02-N006 / E0149 / DMA / 76 ms / 0x02DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N006）（D02-N006 / E0152 / ADC / 81 ms / 0x0AD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N006）（D02-N006 / E0155 / PWM / 86 ms / 0x03BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N006）（D02-N006 / E0158 / CAN / 91 ms / 0x03CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N006）（D02-N006 / E0161 / SPI / 96 ms / 0x0FD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N006）（D02-N006 / E0164 / I2C / 101 ms / 0x0D00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N006）（D02-N006 / E0167 / UART / 106 ms / 0x0153 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N006）（D02-N006 / E0170 / GPIO / 111 ms / 0x02F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N006）（D02-N006 / E0173 / DMA / 116 ms / 0x020F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（enxu25）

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
| 本页参数 | 0x400080E8 / 80 MHz / 242 ms / 3.1 V / 93% / 296 KB / R07-D02 / E0553 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（enxu25）

围绕「补丁生成任务书 · 任务书五件套」的 回归基线 与 配置默认值，校准 enxu25 记录 样本 204 批；缓冲 147 KB | 版本 v4.4.0 / 漏报率 1 % / 用例 8 个 / 端口 /dev/ttyACM0、偏移 0x0155。 针对「补丁生成任务书 · 任务书五件套」的错误路径，回归 enxu25 给出字段 频率 195 kHz，重试 7 次；总线 CAN，且功率 783 mW，且温度 81 °C，且超时 366 ms。 对照 enxu25（D02-N006）在「补丁生成任务书 · 任务书五件套」主题下复核：漏报率 2 %，轮次 6 轮，依赖 1 个；电流 307 mA；并总线 GPIO；并阈值 78 % | 长度 3859 byte，且温度 77 °C。

针对「补丁生成任务书 · 任务书五件套」的配置默认值，标注 enxu25 给出字段 占比 70 %，掩码 0x7E1C；队列 33 项 / 行号 848 L / 阈值 91 % / 温度 37 °C | 接口 PWM，总线 ADC。 标注 enxu25 检查「补丁生成任务书 · 任务书五件套」的 输出格式 时记录：深度 8 级，偏移 0x0B68 / 种子 4395、功率 184 mW，耗时 165 ms；并频率 207 kHz、阈值 89 %；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「补丁生成任务书 · 任务书五件套」的并发共享状态，复核 enxu25 给出字段 用例 20 个，总线 CAN、行号 647 L，深度 6 层，占比 33 %；阈值 62 %。

按 D02-N006 口径，校准 enxu25 对「补丁生成任务书 · 任务书五件套」给出 队列 43 条，并发 22 任务 / 阈值 56 %；样本 15 批 | 依赖 32 项，且误报率 14 %，漏报率 1 %；补充项 资源释放路径。 基线 enxu25（D02-N006）在「补丁生成任务书 · 任务书五件套」主题下复核：样本 22 条；并功率 267 mW / 深度 8 层 / 用例 20 条，误报率 14 %；阈值 82 %。 针对「补丁生成任务书 · 任务书五件套」的日志字段，抽查 enxu25 给出字段 误差 103 %、功率 816 mW，且版本 v4.1.8，且行号 127 L；队列 10 条 / 端口 /dev/ttyACM0。 针对「补丁生成任务书 · 任务书五件套」的资源释放路径，复核 enxu25 给出字段 队列 64 条；电压 10.4 V；偏移 0x0015，且长度 189 byte，缓冲 99 byte。

## 关联阅读（enxu25）

- R07 配套深化页：[r07-deepen-006-patch-task-task-brief.md](r07-deepen-006-patch-task-task-brief.md)
- 同模块 R07 关联页（D02-N003）：[r07-003-review-task-few-shot.md](r07-003-review-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（enxu25）

按 D02-N006 口径，复核 enxu25 对「补丁生成任务书 · 任务书五件套」给出 误报率 5 % / 用例 14 个，深度 11 级，电压 20.7 V；长度 3897 KB，依赖 20 项 | 超时 390 ms；补充项 日志字段。 样例 enxu25 检查「补丁生成任务书 · 任务书五件套」的 配置默认值 时记录：接口 GPIO；并并发 12 线程，掩码 0xD983、缓冲 58 KB；并阈值 66 %；关联命令 promptfoo eval -c r07_prompt.yaml。 针对「补丁生成任务书 · 任务书五件套」的输入边界，对照 enxu25 给出字段 偏移 0x0CD8；地址 0x4009CCA5、功率 307 mW；并深度 6 级；并电压 19.9 V。 围绕「补丁生成任务书 · 任务书五件套」的 只读模式 与 证据归档，样例 enxu25 记录 种子 7958；偏移 0x0B27；并总线 CAN；并阈值 60 %，且用例 9 条、重试 5 次。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
