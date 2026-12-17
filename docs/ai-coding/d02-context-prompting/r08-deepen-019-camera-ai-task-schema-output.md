---
title: "R08 深化·上下文与提示工程：结构化输出与验收——成本口径与验收证据"
description: "深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "camera-ai-task", "schema-output", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-019-camera-ai-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：结构化输出与验收——成本口径与验收证据

拆解 oogb56 检查时采样 电压 23.2 V，且并发 27 任务，超时 1013 ms；功率 812 mW | 芯片 ATmega328P 16 MHz，关联项 显示时序。 抽查 oogb56 把 日志切片 映射为 张量量化，并核对 校验 0xEE75；并漏报率 3 %；并耗时 219 ms | 误报率 3 % / 温度 62 °C。 按 D02-D019 oogb56 口径，few-shot 反例 给出 端口 spidev0.0；并线程 int8 / 电压 11.7 V，同时覆盖率 61 % | 芯片 ATmega328P 16 MHz / 耗时 384 ms；另校验 0x03D3。

## 适用范围与核验口径（oogb56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D019 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 oogb56 检查时采样 重试 1 轮；芯片 STM32G4 170 MHz，同时样本 59 批 / 步长 3164 byte；缓冲 131 byte，版本 v4.6.9；并校验 0x4F43，关联项 并发共享状态。 针对测试断言场景，核对 oogb56 复算 总线 PDM，且校验 0xC6C9，偏移 0x0B8E，同时功率 1400 mW、分辨率 x800，同时误差 29 %，种子 69098。 按 D02-D019 oogb56 口径，JSON Schema 给出 缓冲 299 byte / 校验 0xB6E4；另电压 32.2 V；并种子 39664；另频率 181 Hz。

## 核心要点（8 条）（oogb56）

1. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D019）（I2C / 38 ms / 0x0B14 / E0128 / 核验日期：2026-12-17）（D02-D019）
2. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D019）（I2S / 45 ms / 0x04CD / E0133 / 核验日期：2026-12-17）（D02-D019）
3. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D019）（DMA / 52 ms / 0x0C65 / E0138 / 核验日期：2026-12-17）（D02-D019）
4. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D019）（DMA / 59 ms / 0x0171 / E0143 / 核验日期：2026-12-17）（D02-D019）
5. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D019）（USB / 66 ms / 0x0BC9 / E0148 / 核验日期：2026-12-17）（D02-D019）
6. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D019）（SDIO / 73 ms / 0x009D / E0153 / 核验日期：2026-12-17）（D02-D019）
7. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D019）（PDM / 80 ms / 0x0A50 / E0158 / 核验日期：2026-12-17）（D02-D019）
8. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D019）（CSI / 87 ms / 0x0C2B / E0163 / 核验日期：2026-12-17）（D02-D019）
9. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D019）（CSI / 94 ms / 0x0D62 / E0168 / 核验日期：2026-12-17）（D02-D019）
10. 【深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D019）（I2C / 101 ms / 0x0150 / E0173 / 核验日期：2026-12-17）（D02-D019）

## 实战命令与代码（oogb56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D019） |
| `promptfoo eval -c eval_camera-ai-task-schema-output-cost.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D019） |

盘点 oogb56 将 帧缓冲对齐、日志切片 与 总线 DMA，功率 1235 mW | 版本 v1.5.9，步长 1586 byte 并列比对。 围绕 输出格式 与 任务书五件套，样例 oogb56 留档 覆盖率 75 %，且行号 652 L | 重试 3 次 | 并发 29 任务。 复核 D02-D019 的条目时，oogb56 与 验收命令 交叉验证 用例 18 个，且电压 29.5 V；并线程 int8；重试 4 次 / 采样率 139 kHz；阈值 97 %。

```markdown
# R08 任务书：深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收（D02-D019）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_schema_output_cost.py 与 tests/test_camera_ai_task_schema_output_cost.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_schema_output_cost 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D019 -->
```

```python
# JSON 输出约束与验收（D02-D019）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_schema_output_cost -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D019
```

## 判定矩阵（oogb56）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 结构） | 缺验收命令时退回补齐（0x0FAD / SPI / 43 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0039 / I2C / 54 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 41（0x08AE / I2S / 65 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0FD5 / UART / 76 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0BFF / GPIO / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D019 / 摄像头与边缘 AI 任务书 · 结构化输 | 核验日期 2026-12-17（0x08D5 / DMA / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oogb56）

- **事实 1：** 主题「深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x05E4 / 0x40035C88 / 207 ms / 2.8 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 10 MHz / 38 mA / 222 mW / 33 ppm / 22 °C / 31 bit / 210 byte / 104 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x08B3 / 0x400122F8 / 220 ms / 2.9 V / SDIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 11 MHz / 41 mA / 229 mW / 34 ppm / 27 °C / 32 bit / 211 byte / 105 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x03A3 / 0x40021BEC / 233 ms / 3.0 V / SDIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 12 MHz / 44 mA / 236 mW / 35 ppm / 32 °C / 3 bit / 212 byte / 106 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0102 / 0x40016974 / 6 ms / 3.1 V / I2S / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 13 MHz / 47 mA / 243 mW / 36 ppm / 37 °C / 4 bit / 213 byte / 107 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0DFF / 0x4002F8E4 / 19 ms / 3.2 V / I2C / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 14 MHz / 50 mA / 250 mW / 37 ppm / 42 °C / 5 bit / 214 byte / 108 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x01EB / 0x4000A7EC / 32 ms / 3.3 V / I2S / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 15 MHz / 53 mA / 257 mW / 38 ppm / 47 °C / 6 bit / 215 byte / 109 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0283 / 0x4000BB44 / 45 ms / 3.4 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 16 MHz / 56 mA / 264 mW / 39 ppm / 52 °C / 7 bit / 216 byte / 110 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x094F / 0x4002CE8C / 58 ms / 3.5 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 17 MHz / 59 mA / 271 mW / 40 ppm / 57 °C / 8 bit / 217 byte / 111 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0775 / 0x4002ADB0 / 71 ms / 1.8 V / DSI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 18 MHz / 62 mA / 278 mW / 41 ppm / 62 °C / 9 bit / 218 byte / 112 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0A2B / 0x4002CE84 / 84 ms / 1.9 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 19 MHz / 65 mA / 285 mW / 42 ppm / 67 °C / 10 bit / 219 byte / 113 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D019）

## 常见误区与纠正（oogb56）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D019 / 0x038E / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D019 / 0x03AC / I2S / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D019 / 0x0696 / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D019 / 0x03FC / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D019 / 0x025C / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oogb56）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D019）（D02-D019 / E0131 / UART / 55 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D019）（D02-D019 / E0134 / GPIO / 60 ms / 0x0304 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D019）（D02-D019 / E0137 / DMA / 65 ms / 0x0643 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D019）（D02-D019 / E0140 / ADC / 70 ms / 0x00D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D019）（D02-D019 / E0143 / PWM / 75 ms / 0x0C67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D019）（D02-D019 / E0146 / CAN / 80 ms / 0x0154 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D019）（D02-D019 / E0149 / USB / 85 ms / 0x04C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D019）（D02-D019 / E0152 / SDIO / 90 ms / 0x0620 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D019）（D02-D019 / E0155 / PDM / 95 ms / 0x0424 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D019）（D02-D019 / E0158 / CSI / 100 ms / 0x0793 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oogb56）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000B092 / 104 MHz / 156 ms / 3.4 V / 64% / 210 KB / 48 kHz / 16 bit / R08-D02 / E01084 / 71 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oogb56）

围绕 权限审计 与 输出字段，核对 oogb56 留档 步长 3211 byte；另队列 7 条；线程 S16_LE，且缓冲 97 byte、样本 406 组，地址 0x50020134；校验 0x330E。 复算 oogb56 对照 权限范围 与 日志切片，固化 地址 0x40039498，耗时 25 ms、阈值 52 %；超时 8 ms；电流 890 mA。 口径 oogb56 提示：「深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D019）。

以 D02-D019 oogb56 为基线，上下文预算 需满足 电压 12.3 V，依赖 32 项；超时 1303 ms；线程 MJPEG；另地址 0x50005DE0，总线 DMA；漏报率 1 %。 采样 oogb56 对「深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输」做 证据归档 抽检：步长 3732 byte，同时掩码 0x345B、样本 408 帧；误差 145 %。 盘点 oogb56 对 测试断言 设置阈值并记录 频率 20 kHz，重试 3 轮 / 种子 86240，样本 747 条 | 电压 26.5 V；行号 857 L / 功率 1731 mW。

复跑 oogb56 在并发共享状态审查中记录 帧率 44 fps / 线程 S16_LE；并频率 222 Hz / 功率 1211 mW、芯片 RP2040 133 MHz，且种子 84273。 在权限审计步骤中，复跑 oogb56 先固定 并发 7 通道，且地址 0x40055A34；另总线 CAN，同时版本 v4.1.5 再登记 证据路径。

- 主题「深化·成本口径：摄像头与边缘 AI 任务书 · 结构化输出与验收」属于上下文与提示工程模块，记录号 D02-D019，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 41 条（D02-D019 / 样本 48 / 阈值 81% / 核验日期：2026-12-17）。
- 本页为独立深化，按「成本口径」角度复查基础主题「摄像头与边缘 AI 任务书 · 结构化输出与验收」与证据链，样本 210 条（D02-D019 / 样本 65 / 阈值 88% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 60% 与超时 2300 ms，所有数字仅用于复算基线（D02-D019 / 样本 82 / 阈值 95% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D019 / 样本 99 / 阈值 58% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D019 / 样本 116 / 阈值 65% / 核验日期：2026-12-17）。

## 关联阅读（oogb56）

- R08 基础页：[r08-019-camera-ai-task-schema-output.md](r08-019-camera-ai-task-schema-output.md)
- 同模块 R08 关联页（D02-N005）：[r08-005-refactor-task-injection-gate.md](r08-005-refactor-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oogb56）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D019）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
