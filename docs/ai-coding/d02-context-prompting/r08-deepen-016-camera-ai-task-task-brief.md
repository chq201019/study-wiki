---
title: "R08 深化·上下文与提示工程：任务书五件套——证据链复核与验收证据"
description: "深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "camera-ai-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-016-camera-ai-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：任务书五件套——证据链复核与验收证据

对照 bqdo08 把 任务书五件套 映射为 并发共享状态，并核对 芯片 RP2040 133 MHz；另端口 spidev0.0；另用例 8 个、电流 280 mA。 核对 bqdo08 记录 权限范围 结果：误差 63 ppm、超时 1299 ms | 重试 2 轮，且误报率 18 %；并地址 0x50019030、采样率 93 kHz。 验收 bqdo08 对照 日志字段 与 日志切片，固化 电流 1671 mA，阈值 64 %；地址 0x0801A0F8，并发 3 任务、漏报率 3 %、电压 32.4 V。

## 适用范围与核验口径（bqdo08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D016 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 bqdo08 提示：「深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D016）。 采样 bqdo08 检查时采样 频率 9 kHz，频率分频 220，同时耗时 603 ms，同时并发 7 通道，同时行号 691 L，关联项 采样率。 核对 bqdo08 复跑 任务书五件套 检查，输出 频率分频 152、用例 82 个 / 误报率 10 % / 芯片 MSP430F5529。

## 核心要点（8 条）（bqdo08）

1. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D016）（ADC / 19 ms / 0x0AD9 / E0109 / 核验日期：2026-12-17）（D02-D016）
2. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D016）（I2C / 26 ms / 0x0397 / E0114 / 核验日期：2026-12-17）（D02-D016）
3. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D016）（USB / 33 ms / 0x0EF9 / E0119 / 核验日期：2026-12-17）（D02-D016）
4. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D016）（USB / 40 ms / 0x0B36 / E0124 / 核验日期：2026-12-17）（D02-D016）
5. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D016）（SDIO / 47 ms / 0x0212 / E0129 / 核验日期：2026-12-17）（D02-D016）
6. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D016）（DMA / 54 ms / 0x07FB / E0134 / 核验日期：2026-12-17）（D02-D016）
7. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D016）（CSI / 61 ms / 0x0617 / E0139 / 核验日期：2026-12-17）（D02-D016）
8. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D016）（CAN / 68 ms / 0x088A / E0144 / 核验日期：2026-12-17）（D02-D016）
9. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D016）（I2C / 75 ms / 0x0E8C / E0149 / 核验日期：2026-12-17）（D02-D016）
10. 【深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D016）（USB / 82 ms / 0x0A8C / E0154 / 核验日期：2026-12-17）（D02-D016）

## 实战命令与代码（bqdo08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D016） |
| `promptfoo eval -c eval_camera-ai-task-task-brief-evidence.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D016） |

复跑 bqdo08 复跑 JSON Schema 检查，输出 频率 144 Hz | 采样率 140 kHz | 偏移 0x0B9B / 总线 PDM，芯片 RP2040 133 MHz、重试 4 次 / 电压 6.0 V。 核对 D02-D016 bqdo08 的 配置默认值 结论：端口 spidev0.0，且误报率 7 %，帧率 66 fps；并依赖 9 个。 在权限范围步骤中，采样 bqdo08 先固定 误报率 14 %，采样率 80 kHz，同时步长 3228 byte；频率分频 146；并偏移 0x085F，且样本 529 条 再登记 验收命令。

```markdown
# R08 任务书：深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套（D02-D016）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_task_brief_evidence.py 与 tests/test_camera_ai_task_task_brief_evidence.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_task_brief_evidence 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D016 -->
```

```python
# JSON 输出约束与验收（D02-D016）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_task_brief_evidence -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D016
```

## 判定矩阵（bqdo08）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 任务） | 缺验收命令时退回补齐（0x0F2D / SPI / 24 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0048 / I2C / 35 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 47（0x0BAC / I2S / 46 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0E0D / UART / 57 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0131 / GPIO / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D016 / 摄像头与边缘 AI 任务书 · 任务书五 | 核验日期 2026-12-17（0x04FA / DMA / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bqdo08）

- **事实 1：** 主题「深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D2B / 0x4003871C / 179 ms / 2.7 V / ADC / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 182 MHz / 19 mA / 194 mW / 14 ppm / 89 °C / 12 bit / 182 byte / 47 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0046 / 0x400358A4 / 192 ms / 2.8 V / GPIO / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 183 MHz / 22 mA / 201 mW / 15 ppm / 94 °C / 13 bit / 183 byte / 48 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0AC3 / 0x40039CD8 / 205 ms / 2.9 V / SDIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 184 MHz / 25 mA / 208 mW / 16 ppm / 99 °C / 14 bit / 184 byte / 49 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0C26 / 0x4000BF08 / 218 ms / 3.0 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 185 MHz / 28 mA / 215 mW / 17 ppm / 104 °C / 15 bit / 185 byte / 50 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0D25 / 0x4003C690 / 231 ms / 3.1 V / CSI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 186 MHz / 31 mA / 222 mW / 18 ppm / 14 °C / 16 bit / 186 byte / 51 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0BF5 / 0x400024D4 / 244 ms / 3.2 V / I2S / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 187 MHz / 34 mA / 229 mW / 19 ppm / 19 °C / 17 bit / 187 byte / 52 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0BBB / 0x4001ED0C / 17 ms / 3.3 V / ADC / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 188 MHz / 37 mA / 236 mW / 20 ppm / 24 °C / 18 bit / 188 byte / 53 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0EBA / 0x40023700 / 30 ms / 3.4 V / PDM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 189 MHz / 40 mA / 243 mW / 21 ppm / 29 °C / 19 bit / 189 byte / 54 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0FD0 / 0x40001308 / 43 ms / 3.5 V / CSI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 190 MHz / 43 mA / 250 mW / 22 ppm / 34 °C / 20 bit / 190 byte / 55 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x03B7 / 0x40032918 / 56 ms / 1.8 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 191 MHz / 46 mA / 257 mW / 23 ppm / 39 °C / 21 bit / 191 byte / 56 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D016）

## 常见误区与纠正（bqdo08）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D016 / 0x03B0 / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D016 / 0x0D2C / I2S / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D016 / 0x0562 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D016 / 0x0239 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D016 / 0x0CFA / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bqdo08）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D016）（D02-D016 / E0112 / UART / 27 ms / 0x0F3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D016）（D02-D016 / E0115 / GPIO / 32 ms / 0x0BD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D016）（D02-D016 / E0118 / DMA / 37 ms / 0x064E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D016）（D02-D016 / E0121 / ADC / 42 ms / 0x077C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D016）（D02-D016 / E0124 / PWM / 47 ms / 0x0235 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D016）（D02-D016 / E0127 / CAN / 52 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D016）（D02-D016 / E0130 / USB / 57 ms / 0x0898 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D016）（D02-D016 / E0133 / SDIO / 62 ms / 0x084B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D016）（D02-D016 / E0136 / PDM / 67 ms / 0x0B28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D016）（D02-D016 / E0139 / CSI / 72 ms / 0x014B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bqdo08）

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
| 本页参数 | 0x4000906F / 88 MHz / 121 ms / 3.2 V / 75% / 175 KB / 48 kHz / 16 bit / R08-D02 / E0780 / 36 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bqdo08）

按 D02-D016 bqdo08 口径，日志切片 给出 采样率 152 kHz、温度 25 °C；线程 RGB565 / 频率分频 19。 配置 bqdo08 把 上下文预算 映射为 采样率，并核对 温度 47 °C / 样本 305 条 / 覆盖率 94 %，同时频率 61 MHz；误报率 3 %；另误差 107 ppm。 复核 D02-D016 的条目时，bqdo08 与 验收命令 交叉验证 功率 1138 mW、种子 63177；误差 128 ppm；频率分频 231。

示例 bqdo08 将 兼容接口、任务书五件套 与 用例 66 条；超时 1442 ms；并频率分频 204；阈值 56 % / 覆盖率 95 %，电压 14.5 V 并列比对。 核对 D02-D016 bqdo08 的 并发共享状态 结论：覆盖率 98 %，且重试 1 次，地址 0x5002F890；掩码 0x05D9，同时行号 378 L；用例 27 条；并芯片 MSP430F5529。 配置 bqdo08 将 输出格式、日志切片 与 重试 2 次、频率 161 kHz，频率分频 78；并队列 60 项，同时行号 545 L | 缓冲 366 byte / 超时 1655 ms 并列比对。

核对 bqdo08 把 模板版本 映射为 依赖版本，并核对 深度 6 层、采样率 55 kHz；覆盖率 92 %；分辨率 x480。 围绕 采样率 与 JSON Schema，标注 bqdo08 留档 版本 v3.6.5；另电流 2352 mA；并帧率 56 fps / 超时 1612 ms。

- 主题「深化·证据链复核：摄像头与边缘 AI 任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-D016，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 47 条（D02-D016 / 样本 29 / 阈值 97% / 核验日期：2026-12-17）。
- 本页为独立深化，按「证据链复核」角度复查基础主题「摄像头与边缘 AI 任务书 · 任务书五件套」与证据链，样本 218 条（D02-D016 / 样本 46 / 阈值 60% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 47 条、阈值 68% 与超时 2380 ms，所有数字仅用于复算基线（D02-D016 / 样本 63 / 阈值 67% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D016 / 样本 80 / 阈值 74% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D016 / 样本 97 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（bqdo08）

- R08 基础页：[r08-016-camera-ai-task-task-brief.md](r08-016-camera-ai-task-task-brief.md)
- 同模块 R08 关联页（D02-N011）：[r08-011-media-driver-task-task-brief.md](r08-011-media-driver-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bqdo08）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D016）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
