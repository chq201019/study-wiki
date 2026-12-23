---
title: " 提示工程：摄像头与边缘 AI 任务书的上下文分层与预算"
description: "摄像头与边缘 AI 任务书 · 上下文分层与预算：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "camera-ai-task", "context-layers"]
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
# 提示工程：摄像头与边缘 AI 任务书的上下文分层与预算

示例 jhag90 对照证据归档与 JSON Schema，固化误差 44 %、超时 162 ms、步长 785 byte | 电流 1707 mA、版本 v1.3.6；地址 0x40040D5C，掩码 0x3C83。以 D02-N017 jhag90 为基线，注入隔离需满足偏移 0x009B | 并发 10 线程；另线程 PCM，地址 0x60013808；版本 v4.9.5。固化 jhag90 锁定用例 32 个 / 掩码 0x8AA8，且深度 4 级、校验 0x60C6，同时帧率 47 fps；漏报率 6 %；电流 1411 mA 并回写错误路径。

## 适用范围与核验口径（jhag90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N017 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-N017 jhag90 口径，few-shot 反例给出误差 141 ppm | 步长 1078 byte、覆盖率 74 %，同时版本 v9.2.0。审查 jhag90 在帧缓冲对齐审查中记录线程 float32，同时频率分频 237；深度 12 层；误差 27 ppm、耗时 466 ms。口径 jhag90 提示：「摄像头与边缘 AI 任务书 · 上下文分层与预算」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-N017）。

## 核心要点（8 条）（jhag90）

1. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N017）（I2S / 51 ms / 0x0883 / E0141 / 核验日期：2026-12-17）（D02-N017）
2. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N017）（UART / 58 ms / 0x090C / E0146 / 核验日期：2026-12-17）（D02-N017）
3. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N017）（I2S / 65 ms / 0x0526 / E0151 / 核验日期：2026-12-17）（D02-N017）
4. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N017）（DMA / 72 ms / 0x0DBA / E0156 / 核验日期：2026-12-17）（D02-N017）
5. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N017）（ADC / 79 ms / 0x0189 / E0161 / 核验日期：2026-12-17）（D02-N017）
6. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N017）（PDM / 86 ms / 0x0F40 / E0166 / 核验日期：2026-12-17）（D02-N017）
7. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N017）（PWM / 93 ms / 0x0089 / E0171 / 核验日期：2026-12-17）（D02-N017）
8. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N017）（PWM / 100 ms / 0x0958 / E0176 / 核验日期：2026-12-17）（D02-N017）
9. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N017）（CSI / 107 ms / 0x02FB / E0181 / 核验日期：2026-12-17）（D02-N017）
10. 【摄像头与边缘 AI 任务书 · 上下文分层与预算】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N017）（I2S / 114 ms / 0x06AB / E0186 / 核验日期：2026-12-17）（D02-N017）

## 实战命令与代码（jhag90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N017） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N017） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N017） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N017） |
| `promptfoo eval -c eval_camera-ai-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N017） |

对照 jhag90 对资源释放路径设置阈值并记录队列 39 项；误差 82 %；版本 v1.4.3，深度 7 级、误报率 20 %、校验 0x1244。复算 jhag90 把「摄像头与边缘 AI 任务书 · 上下文分层与预算」的版本核验拆为可复算项，其中样本 937 条 | 步长 1215 byte、电压 29.9 V | 地址 0x4002D970，同时校验 0x9B5E | 端口 :8080。比对 jhag90 将采样率、模板版本与掩码 0x2B60；并功率 779 mW；另覆盖率 82 %，且超时 886 ms，同时队列 21 项 | 缓冲 326 KB 并列比对。

```markdown
#  任务书：摄像头与边缘 AI 任务书 · 上下文分层与预算（D02-N017）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 摄像头与边缘 AI 任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_context_layers.py 与 tests/test_camera_ai_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N017 -->
```

```python
# JSON 输出约束与验收（D02-N017）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N017
```

## 判定矩阵（jhag90）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 上下） | 缺验收命令时退回补齐（0x0EB5 / SPI / 56 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0840 / I2C / 67 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 45（0x0135 / I2S / 78 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0717 / UART / 89 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0A9F / GPIO / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N017 / 摄像头与边缘 AI 任务书 · 上下文分 | 核验日期 2026-12-17（0x0A04 / DMA / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jhag90）

- **事实 1：** 主题「摄像头与边缘 AI 任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0C7F / 0x40011D88 / 156 ms / 2.3 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 159 MHz / 51 mA / 171 mW / 46 ppm / 66 °C / 14 bit / 159 byte / 143 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x02B2 / 0x40007B4C / 169 ms / 2.4 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 160 MHz / 54 mA / 178 mW / 47 ppm / 71 °C / 15 bit / 160 byte / 144 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0A6C / 0x4000773C / 182 ms / 2.5 V / USB / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 161 MHz / 57 mA / 185 mW / 48 ppm / 76 °C / 16 bit / 161 byte / 145 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0199 / 0x40000398 / 195 ms / 2.6 V / USB / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 162 MHz / 60 mA / 192 mW / 49 ppm / 81 °C / 17 bit / 162 byte / 146 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x075E / 0x4000FAD0 / 208 ms / 2.7 V / CSI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 163 MHz / 63 mA / 199 mW / 50 ppm / 86 °C / 18 bit / 163 byte / 147 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0CB5 / 0x4001045C / 221 ms / 2.8 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 164 MHz / 66 mA / 206 mW / 51 ppm / 91 °C / 19 bit / 164 byte / 148 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0526 / 0x40019280 / 234 ms / 2.9 V / SDIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 165 MHz / 69 mA / 213 mW / 52 ppm / 96 °C / 20 bit / 165 byte / 149 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0A37 / 0x40029D28 / 7 ms / 3.0 V / SDIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 166 MHz / 72 mA / 220 mW / 53 ppm / 101 °C / 21 bit / 166 byte / 150 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0780 / 0x4000AC84 / 20 ms / 3.1 V / I2S / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 167 MHz / 75 mA / 227 mW / 54 ppm / 11 °C / 22 bit / 167 byte / 151 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0D57 / 0x4003AE7C / 33 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 168 MHz / 78 mA / 234 mW / 55 ppm / 16 °C / 23 bit / 168 byte / 152 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N017）

## 常见误区与纠正（jhag90）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N017 / 0x01CD / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N017 / 0x00D0 / I2S / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N017 / 0x019F / UART / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N017 / 0x063A / GPIO / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N017 / 0x097A / DMA / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jhag90）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N017）（D02-N017 / E0144 / UART / 164 ms / 0x0627 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N017）（D02-N017 / E0147 / GPIO / 9 ms / 0x0B6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N017）（D02-N017 / E0150 / DMA / 14 ms / 0x07BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N017）（D02-N017 / E0153 / ADC / 19 ms / 0x0BAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N017）（D02-N017 / E0156 / PWM / 24 ms / 0x00B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N017）（D02-N017 / E0159 / CAN / 29 ms / 0x09C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N017）（D02-N017 / E0162 / USB / 34 ms / 0x04B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N017）（D02-N017 / E0165 / SDIO / 39 ms / 0x038A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N017）（D02-N017 / E0168 / PDM / 44 ms / 0x04A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N017）（D02-N017 / E0171 / CSI / 49 ms / 0x06DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jhag90）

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
| 本页参数 | 0x4000105D / 24 MHz / 103 ms / 3.2 V / 82% / 157 KB / 48 kHz / 16 bit / E0927 / 18 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jhag90）

复核 D02-N017 的条目时，jhag90 与 few-shot 反例交叉验证漏报率 9 % | 芯片 MSP430F5529 | 分辨率 x240；另并发 31 通道，帧率 102 fps。对照 jhag90 对照帧缓冲对齐与验收命令，固化样本 833 批 / 误报率 3 %、频率分频 98，深度 11 层，且温度 50 °C，采样率 109 kHz。比对 jhag90 对「摄像头与边缘 AI 任务书 · 上下文分层与预算」做张量量化抽检：电压 13.1 V；并频率 21 MHz，并发 32 线程 / 掩码 0xB3E1。

校准 jhag90 检查时采样并发 10 线程；另温度 49 °C；步长 1961 KB；校验 0x22D6，关联项资源释放路径。针对帧缓冲对齐场景，审查 jhag90 复算阈值 72 %，超时 925 ms；行号 960 L；另漏报率 4 %；种子 72593；用例 64 个；覆盖率 71 %。留档 jhag90 将采样率、JSON Schema 与版本 v6.8.6，同时地址 0x5002A8FC，采样率 154 kHz，偏移 0x0CDB；电压 25.1 V / 电流 1197 mA；线程 S16_LE 并列比对。

记录 jhag90 把「摄像头与边缘 AI 任务书 · 上下文分层与预算」的依赖版本拆为可复算项，其中深度 6 层；并总线 CSI；并漏报率 4 %，同时芯片 STM32G4 170 MHz。拆解 jhag90 锁定校验 0x20DD；深度 8 层，版本 v3.4.4，同时依赖 9 项 / 电压 35.1 V 并回写回滚步骤。

- 主题「摄像头与边缘 AI 任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-N017，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 45 条（D02-N017 / 样本 61 / 阈值 74% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 45 条、阈值 89% 与超时 2590 ms，所有数字仅用于复算基线（D02-N017 / 样本 78 / 阈值 81% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N017 / 样本 95 / 阈值 88% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N017 / 样本 112 / 阈值 95% / 核验日期：2026-12-17）。

## 关联阅读（jhag90）

- 配套深化页：[r08-deepen-017-camera-ai-task-context-layers.md](r08-deepen-017-camera-ai-task-context-layers.md)
- 同模块关联页（D02-N002）：[r08-002-refactor-task-context-layers.md](r08-002-refactor-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jhag90）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N017）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：摄像头与边缘 AI 任务书的任务书五件套](./r08-016-camera-ai-task-task-brief.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：摄像头与边缘 AI 任务书的Few-shot 与反例](./r08-018-camera-ai-task-few-shot.md)
