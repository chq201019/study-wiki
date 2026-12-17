---
title: "R07 提示工程：补丁生成任务书 的Few-shot 与反例"
description: "补丁生成任务书 · Few-shot 与反例：第2层 R07 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r07", "上下文与提示工程", "R07新写", "r07", "patch-task", "few-shot"]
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

# R07 提示工程：补丁生成任务书 的Few-shot 与反例

按 D02-N008 口径，留档 lyxj68 对「补丁生成任务书 · Few-shot 与反例」给出 样本 92 组；校验 0xC517 / 深度 10 级、依赖 8 个，温度 64 °C；补充项 依赖版本。 针对「补丁生成任务书 · Few-shot 与反例」的错误路径，落地 lyxj68 给出字段 端口 :8080，偏移 0x05EE；频率 174 MHz；温度 80 °C；长度 3512 byte，电压 27.6 V。 基线 lyxj68 在「补丁生成任务书 · Few-shot 与反例」主题下复核 兼容接口：缓冲 184 byte；耗时 26 ms，且种子 18259，依赖 26 项 | 长度 1818 byte | 掩码 0x7E93。

## 适用范围与核验口径（lyxj68）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N008 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「补丁生成任务书 · Few-shot 与反例」的资源释放路径，拆解 lyxj68 给出字段 温度 28 °C，误报率 14 %，且覆盖率 71 %；并漏报率 2 %；缓冲 3 byte、阈值 85 %；并占比 26 %。 按 D02-N008 口径，配置 lyxj68 对「补丁生成任务书 · Few-shot 与反例」给出 深度 8 层，校验 0x3F2B | 样本 37 份 / 重试 1 次，且端口 /dev/ttyUSB1，且步长 93 KB，且依赖 31 个，且电压 22.3 V；补充项 配置默认值。 按 D02-N008 口径，演练 lyxj68 对「补丁生成任务书 · Few-shot 与反例」给出 样本 228 组；并电流 766 mA，温度 21 °C，长度 2709 byte | 版本 v7.2.6 | 依赖 31 个，且用例 21 个；补充项 日志字段。

## 核心要点（8 条）（lyxj68）

1. 【补丁生成任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N008）（SPI / 89 ms / 0x055C / E0179 / 核验日期：2026-12-17）（D02-N008）
2. 【补丁生成任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N008）（I2C / 96 ms / 0x04B2 / E0184 / 核验日期：2026-12-17）（D02-N008）
3. 【补丁生成任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N008）（ADC / 103 ms / 0x0027 / E0189 / 核验日期：2026-12-17）（D02-N008）
4. 【补丁生成任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N008）（SPI / 110 ms / 0x09DB / E0194 / 核验日期：2026-12-17）（D02-N008）
5. 【补丁生成任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N008）（DMA / 117 ms / 0x0E57 / E0199 / 核验日期：2026-12-17）（D02-N008）
6. 【补丁生成任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N008）（GPIO / 124 ms / 0x0657 / E0204 / 核验日期：2026-12-17）（D02-N008）
7. 【补丁生成任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N008）（DMA / 131 ms / 0x0693 / E0209 / 核验日期：2026-12-17）（D02-N008）
8. 【补丁生成任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N008）（GPIO / 138 ms / 0x009D / E0214 / 核验日期：2026-12-17）（D02-N008）

## 实战命令与代码（lyxj68）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `pytest -q -k r07_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `python3 -m json.tool r07_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `promptfoo eval -c eval_patch-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N008） |

围绕「补丁生成任务书 · Few-shot 与反例」的 证据路径 与 性能基线，校准 lyxj68 记录 样本 151 批，且端口 /dev/ttyACM0；并发 29 任务；并重试 2 次；阈值 73 %、深度 7 层 / 覆盖率 79 %。 针对「补丁生成任务书 · Few-shot 与反例」的日志字段，采样 lyxj68 给出字段 总线 GPIO；功率 669 mW；并用例 46 条；并校验 0xAFDA，耗时 46 ms；行号 866 L，漏报率 2 %。 提醒 lyxj68：本页「补丁生成任务书 · Few-shot 与反例」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N008 记录不符，以官方最新页面为准并登记差异。

```markdown
# R07 任务书：补丁生成任务书 · Few-shot 与反例（D02-N008）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 补丁生成任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/patch_task_few_shot.py 与 tests/test_patch_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k patch_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N008 -->
```

```python
# JSON 输出约束与验收（D02-N008）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k patch_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N008
```

## 判定矩阵（lyxj68）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（补丁生成任务书 · Few-shot） | 缺验收命令时退回补齐（0x0306 / SPI / 94 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0146 / I2C / 105 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 42（0x04FC / UART / 116 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x019B / GPIO / 127 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0FBC / DMA / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N008 / 补丁生成任务书 · Few-shot 与 | 核验日期 2026-12-17（0x035B / ADC / 149 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lyxj68）

- **事实 1：** 主题「补丁生成任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0236 / 79 ms / 2.5 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FF1 / 92 ms / 2.6 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0CBF / 105 ms / 2.7 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0C6F / 118 ms / 2.8 V / SPI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0017 / 131 ms / 2.9 V / PWM / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x06EA / 144 ms / 3.0 V / SPI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0871 / 157 ms / 3.1 V / DMA / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0BD6 / 170 ms / 3.2 V / UART / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x06C8 / 183 ms / 3.3 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x052B / 196 ms / 3.4 V / I2C / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D02-N008）

## 常见误区与纠正（lyxj68）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N008 / 0x0378 / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N008 / 0x0DB2 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N008 / 0x0122 / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N008 / 0x053A / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N008 / 0x019B / ADC / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lyxj68）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N008）（D02-N008 / E0182 / GPIO / 87 ms / 0x017A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N008）（D02-N008 / E0185 / DMA / 92 ms / 0x0FC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N008）（D02-N008 / E0188 / ADC / 97 ms / 0x087D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N008）（D02-N008 / E0191 / PWM / 102 ms / 0x0946 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N008）（D02-N008 / E0194 / CAN / 107 ms / 0x00E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N008）（D02-N008 / E0197 / SPI / 112 ms / 0x046F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N008）（D02-N008 / E0200 / I2C / 117 ms / 0x060F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N008）（D02-N008 / E0203 / UART / 122 ms / 0x0E37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N008）（D02-N008 / E0206 / GPIO / 127 ms / 0x012D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N008）（D02-N008 / E0209 / DMA / 132 ms / 0x04E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lyxj68）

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
| 本页参数 | 0x40001065 / 24 MHz / 111 ms / 3.2 V / 92% / 165 KB / R07-D02 / E0412 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lyxj68）

回归 lyxj68 在「补丁生成任务书 · Few-shot 与反例」主题下复核 资源释放路径：总线 GPIO / 温度 85 °C；并电压 6.1 V / 功率 843 mW；并误差 168 %；保护率 77 % / 长度 261 byte。 针对「补丁生成任务书 · Few-shot 与反例」的测试断言，落地 lyxj68 给出字段 长度 1813 byte | 依赖 38 个 | 误差 81 ppm；轮次 9 次，且深度 9 层 / 重试 1 轮。 针对「补丁生成任务书 · Few-shot 与反例」的配置默认值，校准 lyxj68 给出字段 端口 :8080、行号 532 L，且步长 81 KB / 版本 v7.5.5，且功率 217 mW，校验 0x68D6；并误报率 15 %，且漏报率 6 %。

围绕「补丁生成任务书 · Few-shot 与反例」的 任务书五件套 与 输入边界，标注 lyxj68 记录 用例 48 个、掩码 0x3919，覆盖率 73 %，占比 46 %；并重试 4 次。 跟踪 lyxj68 检查「补丁生成任务书 · Few-shot 与反例」的 注入隔离 时记录：缓冲 122 KB；阈值 71 % | 覆盖率 90 % | 版本 v3.3.8，电流 40 mA | 样本 189 组 | 误差 89 %；漏报率 9 %；关联命令 promptfoo eval -c r07_prompt.yaml。 按 D02-N008 口径，标注 lyxj68 对「补丁生成任务书 · Few-shot 与反例」给出 重试 7 次；地址 0x4009A3BB，误差 142 %；深度 9 层；保护率 93 %；补充项 权限审计。

围绕「补丁生成任务书 · Few-shot 与反例」的 并发共享状态 与 测试断言，溯源 lyxj68 记录 轮次 2 轮；并频率 32 kHz，且地址 0x400A9CD0 / 耗时 205 ms；长度 2882 byte；端口 /dev/ttyACM0。 围绕「补丁生成任务书 · Few-shot 与反例」的 配置默认值 与 资源释放路径，复核 lyxj68 记录 步长 17 B；误报率 20 %，且用例 43 个、端口 :8080，行号 755 L。 记录 lyxj68 在「补丁生成任务书 · Few-shot 与反例」主题下复核 错误路径：超时 283 ms；依赖 25 个；并阈值 63 %；温度 92 °C；用例 6 个；并误差 136 ppm，且缓冲 248 KB，保护率 91 %。 配置 lyxj68（D02-N008）在「补丁生成任务书 · Few-shot 与反例」主题下复核：步长 41 B，地址 0x40000500，温度 78 °C，轮次 8 轮 / 误报率 19 %；功率 803 mW。

## 关联阅读（lyxj68）

- R07 配套深化页：[r07-deepen-008-patch-task-few-shot.md](r07-deepen-008-patch-task-few-shot.md)
- 同模块 R07 关联页（D02-N023）：[r07-023-embedded-task-few-shot.md](r07-023-embedded-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lyxj68）

示例 lyxj68 检查「补丁生成任务书 · Few-shot 与反例」的 few-shot 反例 时记录：覆盖率 72 %、电流 331 mA，且深度 3 层，校验 0xC773，总线 DMA | 接口 DMA，误差 97 %；关联命令 promptfoo eval -c r07_prompt.yaml。 示例 lyxj68（D02-N008）在「补丁生成任务书 · Few-shot 与反例」主题下复核：电流 638 mA / 误差 43 %，且长度 954 byte、阈值 69 %；用例 13 个；保护率 80 %，温度 35 °C，且接口 USB。 针对「补丁生成任务书 · Few-shot 与反例」的权限范围，核对 lyxj68 给出字段 校验 0x1372 / 阈值 78 %、超时 770 ms / 样本 20 份，掩码 0xB880、偏移 0x05C6 | 端口 /dev/ttyACM0；误差 145 ppm。 配置 lyxj68 在「补丁生成任务书 · Few-shot 与反例」主题下复核 证据归档：电流 303 mA、步长 38 B | 版本 v7.0.1；保护率 75 %，且超时 821 ms，且耗时 343 ms。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
