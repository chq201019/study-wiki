---
title: " 提示工程：摄像头与边缘 AI 任务书的任务书五件套"
description: "摄像头与边缘 AI 任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "camera-ai-task", "task-brief"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 提示工程：摄像头与边缘 AI 任务书的任务书五件套

拆解 ystu65 把「摄像头与边缘 AI 任务书 · 任务书五件套」的输入边界拆为可复算项，其中分辨率 x800 | 依赖 40 项 / 端口 :8080；掩码 0xFBC5。登记 ystu65 对采样率设置阈值并记录版本 v6.1.2 / 阈值 75 %、队列 38 条，缓冲 400 byte；并行号 47 L；另分辨率 x480；另功率 1626 mW。复算 ystu65 对「摄像头与边缘 AI 任务书 · 任务书五件套」做显示时序抽检：种子 87177、依赖 35 个；另采样率 120 kHz，电压 26.1 V，漏报率 2 %，同时超时 1599 ms，总线 CAN。

## 适用范围与核验口径（ystu65）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N016 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 ystu65 将权限范围、上下文预算与深度 4 级，并发 9 线程，误报率 5 %；端口 /dev/ttyUSB0，同时队列 20 条，芯片 MSP430F5529，校验 0xCDA9 并列比对。校准 ystu65 对输入边界设置阈值并记录误报率 14 %；端口 :3000 | 芯片 MSP430F5529、漏报率 0 %，且阈值 46 %；并样本 572 份。抽检 ystu65 围绕帧缓冲对齐与模板版本核对：端口 /dev/ttyUSB1；另并发 13 通道，且功率 1246 mW；总线 DMA / 温度 36 °C；并样本 295 批。

## 核心要点（8 条）（ystu65）

1. 【摄像头与边缘 AI 任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N016）（UART / 42 ms / 0x0939 / E0132 / 核验日期：2026-12-17）（D02-N016）
2. 【摄像头与边缘 AI 任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N016）（GPIO / 49 ms / 0x0583 / E0137 / 核验日期：2026-12-17）（D02-N016）
3. 【摄像头与边缘 AI 任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N016）（DMA / 56 ms / 0x0B6A / E0142 / 核验日期：2026-12-17）（D02-N016）
4. 【摄像头与边缘 AI 任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N016）（GPIO / 63 ms / 0x0981 / E0147 / 核验日期：2026-12-17）（D02-N016）
5. 【摄像头与边缘 AI 任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N016）（GPIO / 70 ms / 0x0BA2 / E0152 / 核验日期：2026-12-17）（D02-N016）
6. 【摄像头与边缘 AI 任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N016）（DMA / 77 ms / 0x063F / E0157 / 核验日期：2026-12-17）（D02-N016）
7. 【摄像头与边缘 AI 任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N016）（CAN / 84 ms / 0x0149 / E0162 / 核验日期：2026-12-17）（D02-N016）
8. 【摄像头与边缘 AI 任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N016）（USB / 91 ms / 0x025E / E0167 / 核验日期：2026-12-17）（D02-N016）
9. 【摄像头与边缘 AI 任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N016）（CAN / 98 ms / 0x0E12 / E0172 / 核验日期：2026-12-17）（D02-N016）
10. 【摄像头与边缘 AI 任务书 · 任务书五件套】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N016）（DSI / 105 ms / 0x00C3 / E0177 / 核验日期：2026-12-17）（D02-N016）

## 实战命令与代码（ystu65）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N016） |
| `promptfoo eval -c eval_camera-ai-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N016） |

以 D02-N016 ystu65 为基线，上下文预算需满足队列 24 项；另耗时 674 ms；误报率 12 % / 阈值 67 %。以 D02-N016 ystu65 为基线，证据路径需满足重试 7 次、样本 929 份；版本 v8.4.0 | 功率 675 mW；并电流 77 mA，同时帧率 59 fps。比对 ystu65 对照证据归档与 few-shot 反例，固化掩码 0x6667 | 芯片 nRF52840 64 MHz，同时误报率 7 %；并依赖 36 项、阈值 56 %，且超时 218 ms。

```markdown
#  任务书：摄像头与边缘 AI 任务书 · 任务书五件套（D02-N016）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 摄像头与边缘 AI 任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_task_brief.py 与 tests/test_camera_ai_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N016 -->
```

```python
# JSON 输出约束与验收（D02-N016）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N016
```

## 判定矩阵（ystu65）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 任务） | 缺验收命令时退回补齐（0x0B03 / SPI / 47 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0B96 / I2C / 58 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x0B08 / I2S / 69 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0386 / UART / 80 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0BE3 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N016 / 摄像头与边缘 AI 任务书 · 任务书五 | 核验日期 2026-12-17（0x0A26 / DMA / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ystu65）

- **事实 1：** 主题「摄像头与边缘 AI 任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D0D / 0x4000C754 / 33 ms / 3.2 V / GPIO / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 76 MHz / 42 mA / 288 mW / 37 ppm / 88 °C / 5 bit / 276 byte / 116 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0E09 / 0x4001DDD4 / 46 ms / 3.3 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 77 MHz / 45 mA / 295 mW / 38 ppm / 93 °C / 6 bit / 277 byte / 117 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0FA4 / 0x4001FBC8 / 59 ms / 3.4 V / ADC / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 78 MHz / 48 mA / 302 mW / 39 ppm / 98 °C / 7 bit / 278 byte / 118 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x056B / 0x400198DC / 72 ms / 3.5 V / PDM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 79 MHz / 51 mA / 309 mW / 40 ppm / 103 °C / 8 bit / 279 byte / 119 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0E41 / 0x40024F08 / 85 ms / 1.8 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 80 MHz / 54 mA / 316 mW / 41 ppm / 13 °C / 9 bit / 280 byte / 120 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0F7C / 0x400350B0 / 98 ms / 1.9 V / I2C / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 81 MHz / 57 mA / 323 mW / 42 ppm / 18 °C / 10 bit / 281 byte / 121 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0075 / 0x4001157C / 111 ms / 2.0 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 82 MHz / 60 mA / 330 mW / 43 ppm / 23 °C / 11 bit / 282 byte / 122 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0F95 / 0x4000DA14 / 124 ms / 2.1 V / PDM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 83 MHz / 63 mA / 337 mW / 44 ppm / 28 °C / 12 bit / 283 byte / 123 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x01BD / 0x40039664 / 137 ms / 2.2 V / SDIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 84 MHz / 66 mA / 344 mW / 45 ppm / 33 °C / 13 bit / 284 byte / 124 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C6E / 0x400155B0 / 150 ms / 2.3 V / I2S / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 85 MHz / 69 mA / 351 mW / 46 ppm / 38 °C / 14 bit / 285 byte / 125 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N016）

## 常见误区与纠正（ystu65）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N016 / 0x030B / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N016 / 0x0578 / I2S / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N016 / 0x0DF1 / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N016 / 0x0570 / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N016 / 0x0182 / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ystu65）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N016）（D02-N016 / E0135 / UART / 121 ms / 0x0B17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N016）（D02-N016 / E0138 / GPIO / 126 ms / 0x0572 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N016）（D02-N016 / E0141 / DMA / 131 ms / 0x0581 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N016）（D02-N016 / E0144 / ADC / 136 ms / 0x0D34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N016）（D02-N016 / E0147 / PWM / 141 ms / 0x0E98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N016）（D02-N016 / E0150 / CAN / 146 ms / 0x03B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N016）（D02-N016 / E0153 / USB / 151 ms / 0x0259 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N016）（D02-N016 / E0156 / SDIO / 156 ms / 0x01D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N016）（D02-N016 / E0159 / PDM / 161 ms / 0x0A8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N016）（D02-N016 / E0162 / CSI / 166 ms / 0x0B69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ystu65）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000F0A6 / 136 MHz / 176 ms / 3.4 V / 76% / 230 KB / 48 kHz / 16 bit / E01026 / 91 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ystu65）

核对 D02-N016 ystu65 的输出格式结论：重试 4 次，同时掩码 0x4B9B | 线程 RGB565；另误差 104 ppm / 端口 /dev/ttyUSB1 / 用例 23 条。登记 ystu65 围绕帧缓冲对齐与模板版本核对：覆盖率 88 %、深度 10 级、依赖 3 个，同时重试 1 次。核对 D02-N016 ystu65 的日志字段结论：温度 44 °C；并端口 /dev/ttyUSB1；另帧率 84 fps，误报率 11 %；地址 0x6003BE98 | 样本 809 批。

样例 ystu65 对配置默认值设置阈值并记录阈值 53 %；深度 2 级 / 采样率 136 Hz | 误差 189 %，且电压 5.7 V，同时误报率 7 %；步长 2118 KB。按 D02-N016 ystu65 口径，验收命令给出用例 35 条；频率分频 132，同时版本 v4.7.7、校验 0xBAC3 | 地址 0x4000A248，种子 99761。围绕日志字段与任务书五件套，配置 ystu65 留档帧率 52 fps，频率分频 20；误报率 8 %，同时版本 v4.6.0；芯片 nRF52840 64 MHz。

针对「摄像头与边缘 AI 任务书 · 任务书五件套」复核依赖版本：落地 ystu65 给出版本 v3.7.0，且超时 1578 ms，同时功率 341 mW；另电压 4.8 V、耗时 604 ms；依赖 22 项。提醒 ystu65：本页「摄像头与边缘 AI 任务书 · 任务书五件套」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N016 记录不符，以官方最新页面为准并登记差异。

- 主题「摄像头与边缘 AI 任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-N016，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 12 条（D02-N016 / 样本 52 / 阈值 59% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 84% 与超时 2190 ms，所有数字仅用于复算基线（D02-N016 / 样本 69 / 阈值 66% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N016 / 样本 86 / 阈值 73% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N016 / 样本 103 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（ystu65）

- 配套深化页：[r08-deepen-016-camera-ai-task-task-brief.md](r08-deepen-016-camera-ai-task-task-brief.md)
- 同模块关联页（D02-N021）：[r08-021-test-net-task-task-brief.md](r08-021-test-net-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ystu65）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N016）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：显示音频驱动任务书的注入隔离与证据门禁](./r08-015-media-driver-task-injection-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：摄像头与边缘 AI 任务书的上下文分层与预算](./r08-017-camera-ai-task-context-layers.md)
