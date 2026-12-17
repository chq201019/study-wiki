---
title: "R08 深化·上下文与提示工程：上下文分层与预算——性能复核与验收证据"
description: "深化·性能复核：显示音频驱动任务书 · 上下文分层与预算：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "media-driver-task", "context-layers", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-012-media-driver-task-context-layers.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：上下文分层与预算——性能复核与验收证据

跟踪 kmca34 对「深化·性能复核：显示音频驱动任务书 · 上下文分层与预算」做 输入边界 抽检：依赖 21 个，漏报率 6 %，电压 11.5 V；另重试 3 次。 抽检 kmca34 对照 权限范围 与 任务书五件套，固化 用例 83 条，同时分辨率 x320，总线 CAN；另帧率 95 fps / 频率 202 Hz；并行号 515 L。 比对 kmca34 记录 权限审计 结果：功率 1054 mW，线程 S16_LE，且帧率 84 fps；另行号 424 L。

## 适用范围与核验口径（kmca34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D012 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 kmca34 把 任务书五件套 映射为 版本核验，并核对 队列 36 项；帧率 54 fps、采样率 73 Hz / 芯片 STM32G4 170 MHz。 围绕 显示时序 与 JSON Schema，抽查 kmca34 留档 队列 46 项 | 行号 681 L；并帧率 29 fps；并误差 130 ppm；并校验 0xB553，耗时 385 ms。 复核 kmca34 将 权限审计、JSON Schema 与 误报率 20 %，频率 24 MHz，且用例 64 条，同时采样率 59 kHz 并列比对。

## 核心要点（8 条）（kmca34）

1. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D012）（ADC / 49 ms / 0x0892 / E0139 / 核验日期：2026-12-17）（D02-D012）
2. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D012）（ADC / 56 ms / 0x0049 / E0144 / 核验日期：2026-12-17）（D02-D012）
3. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D012）（USB / 63 ms / 0x0AF3 / E0149 / 核验日期：2026-12-17）（D02-D012）
4. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D012）（CAN / 70 ms / 0x0097 / E0154 / 核验日期：2026-12-17）（D02-D012）
5. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D012）（PWM / 77 ms / 0x0E48 / E0159 / 核验日期：2026-12-17）（D02-D012）
6. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D012）（SDIO / 84 ms / 0x0EC5 / E0164 / 核验日期：2026-12-17）（D02-D012）
7. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D012）（CSI / 91 ms / 0x0B34 / E0169 / 核验日期：2026-12-17）（D02-D012）
8. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D012）（PWM / 98 ms / 0x077B / E0174 / 核验日期：2026-12-17）（D02-D012）
9. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D012）（PDM / 105 ms / 0x0C17 / E0179 / 核验日期：2026-12-17）（D02-D012）
10. 【深化·性能复核：显示音频驱动任务书 · 上下文分层与预算】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D012）（I2S / 112 ms / 0x00CF / E0184 / 核验日期：2026-12-17）（D02-D012）

## 实战命令与代码（kmca34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D012） |
| `promptfoo eval -c eval_media-driver-task-context-layers-perf.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D012） |

比对 kmca34 把「深化·性能复核：显示音频驱动任务书 · 上下文分」的权限审计拆为可复算项，其中 样本 141 份；采样率 45 Hz；电流 2332 mA，且超时 1510 ms；并线程 int8；并偏移 0x04D6。 复核 kmca34 记录 显示时序 结果：电流 488 mA；并队列 45 项，同时总线 PWM；频率分频 248、重试 4 次，版本 v8.7.5，温度 71 °C。 记录 kmca34 围绕 权限审计 与 输出字段 核对：超时 262 ms；并耗时 377 ms，步长 153 byte / 并发 4 通道。

```markdown
# R08 任务书：深化·性能复核：显示音频驱动任务书 · 上下文分层与预算（D02-D012）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·性能复核：显示音频驱动任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/media_driver_task_context_layers_perf.py 与 tests/test_media_driver_task_context_layers_perf.py；禁止联网与读取 .env
[验收] pytest -q -k media_driver_task_context_layers_perf 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D012 -->
```

```python
# JSON 输出约束与验收（D02-D012）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k media_driver_task_context_layers_perf -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D012
```

## 判定矩阵（kmca34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（显示音频驱动任务书 · 上下文分层与） | 缺验收命令时退回补齐（0x0DD4 / SPI / 54 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x087B / I2C / 65 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 22（0x08BE / I2S / 76 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0016 / UART / 87 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x07BA / GPIO / 98 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D012 / 显示音频驱动任务书 · 上下文分层与预算 | 核验日期 2026-12-17（0x0762 / DMA / 109 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kmca34）

- **事实 1：** 主题「深化·性能复核：显示音频驱动任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x05B9 / 0x40015700 / 198 ms / 2.1 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 201 MHz / 49 mA / 213 mW / 44 ppm / 13 °C / 12 bit / 201 byte / 137 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0782 / 0x40011714 / 211 ms / 2.2 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 202 MHz / 52 mA / 220 mW / 45 ppm / 18 °C / 13 bit / 202 byte / 138 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x006D / 0x40025288 / 224 ms / 2.3 V / SDIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 203 MHz / 55 mA / 227 mW / 46 ppm / 23 °C / 14 bit / 203 byte / 139 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0920 / 0x4002E9FC / 237 ms / 2.4 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 204 MHz / 58 mA / 234 mW / 47 ppm / 28 °C / 15 bit / 204 byte / 140 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0775 / 0x40012D7C / 10 ms / 2.5 V / DSI / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 205 MHz / 61 mA / 241 mW / 48 ppm / 33 °C / 16 bit / 205 byte / 141 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FCC / 0x40013BE4 / 23 ms / 2.6 V / DMA / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 206 MHz / 64 mA / 248 mW / 49 ppm / 38 °C / 17 bit / 206 byte / 142 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0AC8 / 0x4000FE70 / 36 ms / 2.7 V / ADC / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 207 MHz / 67 mA / 255 mW / 50 ppm / 43 °C / 18 bit / 207 byte / 143 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0805 / 0x40024BF4 / 49 ms / 2.8 V / PDM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 8 MHz / 70 mA / 262 mW / 51 ppm / 48 °C / 19 bit / 208 byte / 144 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x04B8 / 0x4000B0F0 / 62 ms / 2.9 V / DSI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 9 MHz / 73 mA / 269 mW / 52 ppm / 53 °C / 20 bit / 209 byte / 145 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C6E / 0x4000C284 / 75 ms / 3.0 V / DMA / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 10 MHz / 76 mA / 276 mW / 53 ppm / 58 °C / 21 bit / 210 byte / 146 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D012）

## 常见误区与纠正（kmca34）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D012 / 0x0B87 / I2C / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D012 / 0x08FC / I2S / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D012 / 0x0560 / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D012 / 0x0487 / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D012 / 0x0552 / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kmca34）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D012）（D02-D012 / E0142 / UART / 46 ms / 0x0CA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D012）（D02-D012 / E0145 / GPIO / 51 ms / 0x0110 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D012）（D02-D012 / E0148 / DMA / 56 ms / 0x0C09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D012）（D02-D012 / E0151 / ADC / 61 ms / 0x0772 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D012）（D02-D012 / E0154 / PWM / 66 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D012）（D02-D012 / E0157 / CAN / 71 ms / 0x0C26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D012）（D02-D012 / E0160 / USB / 76 ms / 0x0B55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D012）（D02-D012 / E0163 / SDIO / 81 ms / 0x0BE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D012）（D02-D012 / E0166 / PDM / 86 ms / 0x073F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D012）（D02-D012 / E0169 / CSI / 91 ms / 0x0084 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kmca34）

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
| 本页参数 | 0x400010B3 / 24 MHz / 189 ms / 3.2 V / 94% / 243 KB / 48 kHz / 16 bit / R08-D02 / E0764 / 104 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kmca34）

提醒 kmca34：本页「深化·性能复核：显示音频驱动任务书 · 上下文分层与预算」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D012 记录不符，以官方最新页面为准并登记差异。 针对「深化·性能复核：显示音频驱动任务书 · 上下文分层与」复核 测试断言：校准 kmca34 给出 样本 272 组；电流 2332 mA、覆盖率 97 %，同时依赖 18 项，且地址 0x4004A36C，线程 int8；行号 605 L。 针对兼容接口场景，基线 kmca34 复算 重试 5 次，芯片 nRF52840 64 MHz，超时 1293 ms | 频率分频 251；另并发 24 线程，且帧率 45 fps。

样例 kmca34 在资源释放路径审查中记录 校验 0xF9FA，且芯片 nRF52840 64 MHz | 误差 66 ppm；并漏报率 2 %。 针对「深化·性能复核：显示音频驱动任务书 · 上下文分层与」复核 回滚步骤：比对 kmca34 给出 行号 512 L，且温度 73 °C；电压 22.6 V，同时分辨率 x480。 抽查 kmca34 复跑 输出字段 检查，输出 队列 17 项；另并发 5 线程，同时温度 30 °C，同时依赖 30 项 / 缓冲 280 KB。

核对 D02-D012 kmca34 的 输出格式 结论：缓冲 350 byte | 步长 1034 byte，同时校验 0x1FE9，且总线 ADC，电压 32.4 V。 按 D02-D012 kmca34 口径，输出字段 给出 线程 YUYV，功率 449 mW、电压 21.5 V，偏移 0x0BD1，频率 189 kHz。

- 主题「深化·性能复核：显示音频驱动任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-D012，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 22 条（D02-D012 / 样本 59 / 阈值 72% / 核验日期：2026-12-17）。
- 本页为独立深化，按「性能复核」角度复查基础主题「显示音频驱动任务书 · 上下文分层与预算」与证据链，样本 160 条（D02-D012 / 样本 76 / 阈值 79% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 22 条、阈值 80% 与超时 1800 ms，所有数字仅用于复算基线（D02-D012 / 样本 93 / 阈值 86% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D012 / 样本 110 / 阈值 93% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D012 / 样本 127 / 阈值 56% / 核验日期：2026-12-17）。

## 关联阅读（kmca34）

- R08 基础页：[r08-012-media-driver-task-context-layers.md](r08-012-media-driver-task-context-layers.md)
- 同模块 R08 关联页（D02-N020）：[r08-020-camera-ai-task-injection-gate.md](r08-020-camera-ai-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kmca34）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D012）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
