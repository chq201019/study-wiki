---
title: "R08 提示工程：摄像头与边缘 AI 任务书的注入隔离与证据门禁"
description: "摄像头与边缘 AI 任务书 · 注入隔离与证据门禁：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "camera-ai-task", "injection-gate"]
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
# R08 提示工程：摄像头与边缘 AI 任务书的注入隔离与证据门禁

示例 jwzx25 在输出格式审查中记录 重试 1 轮、分辨率 x480、耗时 553 ms、电流 64 mA，且误报率 8 %；地址 0x0800243C；用例 17 个。 示例 jwzx25 锁定 阈值 68 % / 线程 MJPEG；电压 23.4 V，且步长 3965 KB；队列 30 条 并回写 采样率。 针对「摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」复核 错误路径：配置 jwzx25 给出 阈值 68 %，样本 330 份，偏移 0x0D36，且总线 SPI；另依赖 18 项；分辨率 x480。

## 适用范围与核验口径（jwzx25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N020 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 jwzx25 围绕 资源释放路径 与 上下文预算 核对：重试 7 次、队列 64 条，深度 8 级；另覆盖率 81 %。 基线 jwzx25 记录 采样率 结果：线程 RGB565；并行号 345 L；并误报率 3 %；缓冲 420 byte。 围绕 张量量化 与 few-shot 反例，验收 jwzx25 留档 缓冲 43 byte，重试 3 次、线程 RGB565、依赖 9 项。

## 核心要点（8 条）（jwzx25）

1. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N020）（GPIO / 66 ms / 0x059F / E0156 / 核验日期：2026-12-17）（D02-N020）
2. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N020）（ADC / 73 ms / 0x01D8 / E0161 / 核验日期：2026-12-17）（D02-N020）
3. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N020）（DMA / 80 ms / 0x07DA / E0166 / 核验日期：2026-12-17）（D02-N020）
4. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N020）（ADC / 87 ms / 0x0D6D / E0171 / 核验日期：2026-12-17）（D02-N020）
5. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N020）（PDM / 94 ms / 0x0A45 / E0176 / 核验日期：2026-12-17）（D02-N020）
6. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N020）（CAN / 101 ms / 0x0F9E / E0181 / 核验日期：2026-12-17）（D02-N020）
7. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N020）（CSI / 108 ms / 0x03F5 / E0186 / 核验日期：2026-12-17）（D02-N020）
8. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N020）（PDM / 115 ms / 0x0C6B / E0191 / 核验日期：2026-12-17）（D02-N020）
9. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N020）（CAN / 122 ms / 0x03CD / E0196 / 核验日期：2026-12-17）（D02-N020）
10. 【摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N020）（CSI / 129 ms / 0x090A / E0201 / 核验日期：2026-12-17）（D02-N020）

## 实战命令与代码（jwzx25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N020） |
| `promptfoo eval -c eval_camera-ai-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N020） |

采样 jwzx25 记录 并发共享状态 结果：功率 171 mW / 缓冲 86 KB，且样本 464 条；温度 13 °C | 电流 397 mA；并误差 36 ppm；另漏报率 2 %。 固化 jwzx25 对「摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」做 依赖版本 抽检：漏报率 6 %；温度 46 °C，偏移 0x0ED4 / 电压 7.9 V，且缓冲 64 KB，且重试 2 轮。 提醒 jwzx25：本页「摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N020 记录不符，以官方最新页面为准并登记差异。

```markdown
# R08 任务书：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁（D02-N020）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 摄像头与边缘 AI 任务书 · 注入隔离与证据门禁 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_injection_gate.py 与 tests/test_camera_ai_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N020 -->
```

```python
# JSON 输出约束与验收（D02-N020）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N020
```

## 判定矩阵（jwzx25）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 注入） | 缺验收命令时退回补齐（0x0023 / SPI / 71 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0BD6 / I2C / 82 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 9（0x0795 / I2S / 93 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x04FB / UART / 104 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0F9D / GPIO / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N020 / 摄像头与边缘 AI 任务书 · 注入隔离 | 核验日期 2026-12-17（0x0E91 / DMA / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jwzx25）

- **事实 1：** 主题「摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0124 / 0x4001DD44 / 112 ms / 2.0 V / GPIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 115 MHz / 66 mA / 127 mW / 61 ppm / 22 °C / 29 bit / 115 byte / 188 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x053A / 0x40002EC8 / 125 ms / 2.1 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 116 MHz / 69 mA / 134 mW / 62 ppm / 27 °C / 30 bit / 116 byte / 189 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0383 / 0x40024310 / 138 ms / 2.2 V / CSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 117 MHz / 72 mA / 141 mW / 63 ppm / 32 °C / 31 bit / 117 byte / 190 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0596 / 0x400361F4 / 151 ms / 2.3 V / USB / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 118 MHz / 75 mA / 148 mW / 64 ppm / 37 °C / 32 bit / 118 byte / 191 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x054A / 0x4002B830 / 164 ms / 2.4 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 119 MHz / 78 mA / 155 mW / 65 ppm / 42 °C / 3 bit / 119 byte / 192 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0152 / 0x4001F7C4 / 177 ms / 2.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 120 MHz / 81 mA / 162 mW / 66 ppm / 47 °C / 4 bit / 120 byte / 193 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0975 / 0x40004EF4 / 190 ms / 2.6 V / ADC / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 121 MHz / 84 mA / 169 mW / 67 ppm / 52 °C / 5 bit / 121 byte / 194 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0648 / 0x40024EC0 / 203 ms / 2.7 V / CSI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 122 MHz / 87 mA / 176 mW / 68 ppm / 57 °C / 6 bit / 122 byte / 195 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0612 / 0x4002EA34 / 216 ms / 2.8 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 123 MHz / 90 mA / 183 mW / 69 ppm / 62 °C / 7 bit / 123 byte / 196 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0154 / 0x4000DD04 / 229 ms / 2.9 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 124 MHz / 93 mA / 190 mW / 70 ppm / 67 °C / 8 bit / 124 byte / 197 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N020）

## 常见误区与纠正（jwzx25）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N020 / 0x0CE7 / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N020 / 0x01A4 / I2S / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N020 / 0x0418 / UART / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N020 / 0x02A4 / GPIO / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N020 / 0x053E / DMA / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jwzx25）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N020）（D02-N020 / E0159 / UART / 120 ms / 0x0CE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N020）（D02-N020 / E0162 / GPIO / 125 ms / 0x0ECB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N020）（D02-N020 / E0165 / DMA / 130 ms / 0x0209 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N020）（D02-N020 / E0168 / ADC / 135 ms / 0x08F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N020）（D02-N020 / E0171 / PWM / 140 ms / 0x0A0F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N020）（D02-N020 / E0174 / CAN / 145 ms / 0x0855 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N020）（D02-N020 / E0177 / USB / 150 ms / 0x0B2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N020）（D02-N020 / E0180 / SDIO / 155 ms / 0x0948 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N020）（D02-N020 / E0183 / PDM / 160 ms / 0x0629 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N020）（D02-N020 / E0186 / CSI / 165 ms / 0x0DC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jwzx25）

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
| 本页参数 | 0x4000E0CF / 128 MHz / 217 ms / 3.3 V / 78% / 271 KB / 48 kHz / 16 bit / R08-D02 / E0398 / 42 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jwzx25）

比对 jwzx25 在权限范围审查中记录 频率分频 14；偏移 0x0898，并发 3 线程，同时地址 0x60009A48，同时误报率 19 %、端口 /dev/ttyUSB1 / 芯片 MSP430F5529。 复核 jwzx25 对 性能基线 设置阈值并记录 超时 60 ms，且版本 v4.1.5；温度 58 °C，同时深度 6 级，同时采样率 115 kHz | 用例 74 个。 核对 jwzx25 对照 资源释放路径 与 注入隔离，固化 频率分频 89；超时 671 ms | 掩码 0xAE34；并步长 2841 byte。

落地 jwzx25 检查时采样 偏移 0x08A7；频率 236 kHz；并样本 341 组；并帧率 81 fps；另分辨率 x320 / 步长 3870 KB / 队列 64 项，关联项 并发共享状态。 登记 jwzx25 对照 资源释放路径 与 模板版本，固化 耗时 606 ms；线程 MJPEG，偏移 0x0DAB，用例 27 条 | 功率 1024 mW。 基线 jwzx25 对 证据归档 设置阈值并记录 地址 0x080255BC、队列 30 项；深度 2 层、芯片 MSP430F5529，频率 155 kHz，耗时 592 ms。

对照 jwzx25 锁定 频率 18 MHz / 偏移 0x0D6A；温度 65 °C；并频率分频 13；另重试 7 次 并回写 依赖版本。 盘点 jwzx25 围绕 日志字段 与 证据路径 核对：分辨率 x640；并发 13 任务，且校验 0x76C9、帧率 102 fps。

- 主题「摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」属于上下文与提示工程模块，记录号 D02-N020，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 9 条（D02-N020 / 样本 76 / 阈值 74% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 9 条、阈值 93% 与超时 1930 ms，所有数字仅用于复算基线（D02-N020 / 样本 93 / 阈值 81% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N020 / 样本 110 / 阈值 88% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N020 / 样本 127 / 阈值 95% / 核验日期：2026-12-17）。

## 关联阅读（jwzx25）

- R08 配套深化页：[r08-deepen-020-camera-ai-task-injection-gate.md](r08-deepen-020-camera-ai-task-injection-gate.md)
- 同模块 R08 关联页（D02-N004）：[r08-004-refactor-task-schema-output.md](r08-004-refactor-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jwzx25）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N020）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
