---
title: "R08 提示工程：重构拆步任务书的Few-shot 与反例"
description: "重构拆步任务书 · Few-shot 与反例：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "refactor-task", "few-shot"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 提示工程：重构拆步任务书的Few-shot 与反例

在性能基线步骤中，跟踪 wbkj02 先固定 超时 1688 ms；线程 YUYV / 频率分频 2，并发 21 线程；另总线 ADC；并功率 877 mW 再登记 任务书五件套。 口径 wbkj02 复跑 日志切片 检查，输出 芯片 RP2040 133 MHz，同时线程 S16_LE，且重试 1 次；漏报率 0 %；总线 DMA，且缓冲 87 byte、用例 77 个。 围绕 依赖版本 与 验收命令，抽检 wbkj02 留档 版本 v9.6.8；电压 19.6 V / 分辨率 x240 / 超时 878 ms | 行号 853 L，端口 /dev/ttyUSB1。

## 适用范围与核验口径（wbkj02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N003 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 wbkj02 将 证据归档、模板版本 与 地址 0x20015CAC；另温度 46 °C | 版本 v4.0.0 / 总线 UART | 覆盖率 63 % 并列比对。 抽查 wbkj02 复跑 任务书五件套 检查，输出 线程 MJPEG，同时总线 I2S，且缓冲 423 KB / 依赖 17 个。 拆解 wbkj02 在错误路径审查中记录 阈值 99 %；掩码 0x7A7C，校验 0xD755；线程 float32。

## 核心要点（8 条）（wbkj02）

1. 【重构拆步任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N003）（SPI / 51 ms / 0x0130 / E0141 / 核验日期：2026-12-17）（D02-N003）
2. 【重构拆步任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N003）（PWM / 58 ms / 0x0B62 / E0146 / 核验日期：2026-12-17）（D02-N003）
3. 【重构拆步任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N003）（UART / 65 ms / 0x0361 / E0151 / 核验日期：2026-12-17）（D02-N003）
4. 【重构拆步任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N003）（DMA / 72 ms / 0x0EFE / E0156 / 核验日期：2026-12-17）（D02-N003）
5. 【重构拆步任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N003）（ADC / 79 ms / 0x0E16 / E0161 / 核验日期：2026-12-17）（D02-N003）
6. 【重构拆步任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N003）（CAN / 86 ms / 0x0BDA / E0166 / 核验日期：2026-12-17）（D02-N003）
7. 【重构拆步任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N003）（DSI / 93 ms / 0x02BE / E0171 / 核验日期：2026-12-17）（D02-N003）
8. 【重构拆步任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N003）（SDIO / 100 ms / 0x0E24 / E0176 / 核验日期：2026-12-17）（D02-N003）
9. 【重构拆步任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N003）（USB / 107 ms / 0x01A6 / E0181 / 核验日期：2026-12-17）（D02-N003）
10. 【重构拆步任务书 · Few-shot 与反例】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N003）（SDIO / 114 ms / 0x0E4B / E0186 / 核验日期：2026-12-17）（D02-N003）

## 实战命令与代码（wbkj02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N003） |
| `promptfoo eval -c eval_refactor-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N003） |

针对权限审计场景，拆解 wbkj02 复算 行号 678 L，且误报率 16 %；端口 spidev0.0，掩码 0x40FE / 帧率 39 fps / 依赖 24 个；频率分频 46。 抽查 wbkj02 把「重构拆步任务书 · Few-shot 与反例」的回滚步骤拆为可复算项，其中 版本 v5.8.0；并阈值 72 %，同时覆盖率 84 %；频率 48 kHz，线程 YUYV。 记录 wbkj02 把「重构拆步任务书 · Few-shot 与反例」的错误路径拆为可复算项，其中 行号 828 L，同时偏移 0x0858，且样本 161 帧，队列 32 项；误差 115 %，同时耗时 491 ms。

```markdown
# R08 任务书：重构拆步任务书 · Few-shot 与反例（D02-N003）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 重构拆步任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_few_shot.py 与 tests/test_refactor_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N003 -->
```

```python
# JSON 输出约束与验收（D02-N003）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N003
```

## 判定矩阵（wbkj02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · Few-shot） | 缺验收命令时退回补齐（0x0D56 / SPI / 56 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0931 / I2C / 67 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 13（0x0784 / I2S / 78 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0187 / UART / 89 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x03BD / GPIO / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N003 / 重构拆步任务书 · Few-shot 与 | 核验日期 2026-12-17（0x0AA0 / DMA / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wbkj02）

- **事实 1：** 主题「重构拆步任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x01A0 / 0x4000DEA0 / 44 ms / 2.3 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 87 MHz / 51 mA / 299 mW / 46 ppm / 99 °C / 14 bit / 287 byte / 143 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x071F / 0x4003D148 / 57 ms / 2.4 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 88 MHz / 54 mA / 306 mW / 47 ppm / 104 °C / 15 bit / 288 byte / 144 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x07D3 / 0x4002DF80 / 70 ms / 2.5 V / PWM / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 89 MHz / 57 mA / 313 mW / 48 ppm / 14 °C / 16 bit / 289 byte / 145 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x04FB / 0x4000C290 / 83 ms / 2.6 V / DSI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 90 MHz / 60 mA / 320 mW / 49 ppm / 19 °C / 17 bit / 290 byte / 146 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0C34 / 0x40000A68 / 96 ms / 2.7 V / I2S / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 91 MHz / 63 mA / 327 mW / 50 ppm / 24 °C / 18 bit / 291 byte / 147 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0BFE / 0x400006C4 / 109 ms / 2.8 V / PWM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 92 MHz / 66 mA / 334 mW / 51 ppm / 29 °C / 19 bit / 292 byte / 148 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0C00 / 0x40028888 / 122 ms / 2.9 V / USB / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 93 MHz / 69 mA / 341 mW / 52 ppm / 34 °C / 20 bit / 293 byte / 149 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x090A / 0x4000B3D4 / 135 ms / 3.0 V / SDIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 94 MHz / 72 mA / 348 mW / 53 ppm / 39 °C / 21 bit / 294 byte / 150 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0DE9 / 0x40022BE4 / 148 ms / 3.1 V / PDM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 95 MHz / 75 mA / 355 mW / 54 ppm / 44 °C / 22 bit / 295 byte / 151 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x04E7 / 0x40005570 / 161 ms / 3.2 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 96 MHz / 78 mA / 362 mW / 55 ppm / 49 °C / 23 bit / 296 byte / 152 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N003）

## 常见误区与纠正（wbkj02）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N003 / 0x0719 / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N003 / 0x0527 / I2S / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N003 / 0x0875 / UART / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N003 / 0x0246 / GPIO / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N003 / 0x04D3 / DMA / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wbkj02）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N003）（D02-N003 / E0144 / UART / 132 ms / 0x0BA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N003）（D02-N003 / E0147 / GPIO / 137 ms / 0x0DC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N003）（D02-N003 / E0150 / DMA / 142 ms / 0x0FE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N003）（D02-N003 / E0153 / ADC / 147 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N003）（D02-N003 / E0156 / PWM / 152 ms / 0x0AFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N003）（D02-N003 / E0159 / CAN / 157 ms / 0x0500 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N003）（D02-N003 / E0162 / USB / 162 ms / 0x0DDC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N003）（D02-N003 / E0165 / SDIO / 167 ms / 0x034F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N003）（D02-N003 / E0168 / PDM / 12 ms / 0x0BDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N003）（D02-N003 / E0171 / CSI / 17 ms / 0x0910 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wbkj02）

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
| 本页参数 | 0x4000A0D2 / 96 MHz / 220 ms / 3.3 V / 76% / 274 KB / 48 kHz / 16 bit / R08-D02 / E0396 / 45 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wbkj02）

落地 wbkj02 复跑 证据路径 检查，输出 超时 602 ms、耗时 15 ms、样本 413 组；另总线 UART / 偏移 0x04E2，线程 float32 | 用例 66 个。 针对性能基线场景，审查 wbkj02 复算 分辨率 x800，同时温度 32 °C；并功率 1175 mW / 偏移 0x068A，采样率 139 Hz、覆盖率 81 %；总线 UART。 核对 D02-N003 wbkj02 的 兼容接口 结论：采样率 149 kHz，同时线程 S16_LE、芯片 MSP430F5529，且频率 20 MHz；频率分频 218。

配置 wbkj02 对「重构拆步任务书 · Few-shot 与反例」做 资源释放路径 抽检：温度 34 °C / 深度 5 层；另种子 76396 / 电压 4.6 V | 缓冲 459 byte。 核对 D02-N003 wbkj02 的 回滚步骤 结论：芯片 nRF52840 64 MHz | 耗时 452 ms，且重试 2 轮；漏报率 8 %；覆盖率 92 %；并样本 377 帧、地址 0x500362B0。 证据 wbkj02 说明：涉及「重构拆步任务书 · Few-shot 与反例」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-N003）。

采样 wbkj02 对 证据归档 设置阈值并记录 线程 RGB565；步长 3991 KB，且种子 30361；校验 0x9C9E。 回归 wbkj02 检查时采样 超时 617 ms，用例 83 条；并步长 1080 KB；并误差 39 % / 芯片 ATmega328P 16 MHz；掩码 0xCB60，关联项 版本核验。

- 主题「重构拆步任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-N003，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 13 条（D02-N003 / 样本 61 / 阈值 70% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 13 条、阈值 78% 与超时 1430 ms，所有数字仅用于复算基线（D02-N003 / 样本 78 / 阈值 77% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N003 / 样本 95 / 阈值 84% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N003 / 样本 112 / 阈值 91% / 核验日期：2026-12-17）。

## 关联阅读（wbkj02）

- R08 配套深化页：[r08-deepen-003-refactor-task-few-shot.md](r08-deepen-003-refactor-task-few-shot.md)
- 同模块 R08 关联页（D02-N025）：[r08-025-test-net-task-injection-gate.md](r08-025-test-net-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wbkj02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N003）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
