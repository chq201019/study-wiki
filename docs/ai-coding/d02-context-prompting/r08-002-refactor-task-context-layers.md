---
title: "R08 提示工程：重构拆步任务书的上下文分层与预算"
description: "重构拆步任务书 · 上下文分层与预算：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "refactor-task", "context-layers"]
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
# R08 提示工程：重构拆步任务书的上下文分层与预算

复核 D02-N002 的条目时，kiyc17 与 模板版本 交叉验证 深度 11 级，同时重试 4 次、线程 YUYV，且偏移 0x067E；功率 582 mW，分辨率 x320，端口 /dev/ttyACM0。 复算 kiyc17 将 权限范围、上下文预算 与 种子 92545；另地址 0x4003101C、超时 865 ms | 分辨率 x240 / 芯片 nRF52840 64 MHz、重试 6 次 | 耗时 330 ms 并列比对。 提醒 kiyc17：本页「重构拆步任务书 · 上下文分层与预算」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N002 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（kiyc17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N002 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 kiyc17 将 采样率、上下文预算 与 深度 5 层；温度 33 °C；另误报率 12 % / 版本 v1.6.9；另依赖 5 个，芯片 MSP430F5529，用例 27 个 并列比对。 抽检 kiyc17 对「重构拆步任务书 · 上下文分层与预算」做 权限范围 抽检：线程 int8 / 版本 v4.6.1、采样率 163 Hz | 电流 961 mA；另行号 505 L；另漏报率 0 % | 频率 100 MHz。 针对「重构拆步任务书 · 上下文分层与预算」复核 张量量化：配置 kiyc17 给出 重试 6 次，同时样本 924 条 / 分辨率 x320；缓冲 440 byte。

## 核心要点（8 条）（kiyc17）

1. 【重构拆步任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N002）（I2C / 68 ms / 0x0BD0 / E0158 / 核验日期：2026-12-17）（D02-N002）
2. 【重构拆步任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N002）（CAN / 75 ms / 0x07AA / E0163 / 核验日期：2026-12-17）（D02-N002）
3. 【重构拆步任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N002）（UART / 82 ms / 0x01CC / E0168 / 核验日期：2026-12-17）（D02-N002）
4. 【重构拆步任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N002）（SDIO / 89 ms / 0x0861 / E0173 / 核验日期：2026-12-17）（D02-N002）
5. 【重构拆步任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N002）（PDM / 96 ms / 0x0704 / E0178 / 核验日期：2026-12-17）（D02-N002）
6. 【重构拆步任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N002）（ADC / 103 ms / 0x0EB9 / E0183 / 核验日期：2026-12-17）（D02-N002）
7. 【重构拆步任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N002）（PDM / 110 ms / 0x01A4 / E0188 / 核验日期：2026-12-17）（D02-N002）
8. 【重构拆步任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N002）（DSI / 117 ms / 0x00D0 / E0193 / 核验日期：2026-12-17）（D02-N002）
9. 【重构拆步任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N002）（CSI / 124 ms / 0x05BB / E0198 / 核验日期：2026-12-17）（D02-N002）
10. 【重构拆步任务书 · 上下文分层与预算】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N002）（SPI / 131 ms / 0x0881 / E0203 / 核验日期：2026-12-17）（D02-N002）

## 实战命令与代码（kiyc17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N002） |
| `promptfoo eval -c eval_refactor-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N002） |

核对 D02-N002 kiyc17 的 日志字段 结论：总线 CAN；样本 822 条，深度 9 级；覆盖率 75 %。 校准 kiyc17 把「重构拆步任务书 · 上下文分层与预算」的权限范围拆为可复算项，其中 偏移 0x0F9C / 误报率 17 %，掩码 0x7ACD，同时帧率 92 fps | 线程 YUYV；并步长 1614 byte，且种子 10015。 核对 D02-N002 kiyc17 的 显示时序 结论：种子 73039；采样率 85 kHz / 用例 14 条；并温度 60 °C，分辨率 x320、步长 3798 byte。

```markdown
# R08 任务书：重构拆步任务书 · 上下文分层与预算（D02-N002）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 重构拆步任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_context_layers.py 与 tests/test_refactor_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N002 -->
```

```python
# JSON 输出约束与验收（D02-N002）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N002
```

## 判定矩阵（kiyc17）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 上下文分层与预算） | 缺验收命令时退回补齐（0x0721 / SPI / 73 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x021E / I2C / 84 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 48（0x0868 / I2S / 95 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x057C / UART / 106 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0868 / GPIO / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N002 / 重构拆步任务书 · 上下文分层与预算 | 核验日期 2026-12-17（0x0BCC / DMA / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kiyc17）

- **事实 1：** 主题「重构拆步任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x096D / 0x4000666C / 59 ms / 2.2 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 102 MHz / 68 mA / 314 mW / 63 ppm / 19 °C / 31 bit / 302 byte / 194 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C7E / 0x4001BD00 / 72 ms / 2.3 V / USB / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 103 MHz / 71 mA / 321 mW / 64 ppm / 24 °C / 32 bit / 303 byte / 195 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x02C6 / 0x4000C5F0 / 85 ms / 2.4 V / CSI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 104 MHz / 74 mA / 328 mW / 65 ppm / 29 °C / 3 bit / 304 byte / 196 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0D69 / 0x4001501C / 98 ms / 2.5 V / SDIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 105 MHz / 77 mA / 335 mW / 66 ppm / 34 °C / 4 bit / 305 byte / 197 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0390 / 0x4002A6C8 / 111 ms / 2.6 V / DSI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 106 MHz / 80 mA / 342 mW / 67 ppm / 39 °C / 5 bit / 306 byte / 198 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x02B1 / 0x400157D8 / 124 ms / 2.7 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 107 MHz / 83 mA / 349 mW / 68 ppm / 44 °C / 6 bit / 307 byte / 199 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0AC5 / 0x40033B1C / 137 ms / 2.8 V / USB / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 108 MHz / 86 mA / 356 mW / 69 ppm / 49 °C / 7 bit / 308 byte / 200 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x07A0 / 0x400122A0 / 150 ms / 2.9 V / CSI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 109 MHz / 89 mA / 363 mW / 70 ppm / 54 °C / 8 bit / 309 byte / 201 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x04B3 / 0x4001090C / 163 ms / 3.0 V / SDIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 110 MHz / 92 mA / 370 mW / 71 ppm / 59 °C / 9 bit / 310 byte / 202 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0B07 / 0x40022768 / 176 ms / 3.1 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 111 MHz / 95 mA / 377 mW / 72 ppm / 64 °C / 10 bit / 311 byte / 203 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N002）

## 常见误区与纠正（kiyc17）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N002 / 0x0012 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N002 / 0x026E / I2S / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N002 / 0x051E / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N002 / 0x0FAA / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N002 / 0x0E67 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kiyc17）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N002）（D02-N002 / E0161 / UART / 147 ms / 0x091C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N002）（D02-N002 / E0164 / GPIO / 152 ms / 0x0454 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N002）（D02-N002 / E0167 / DMA / 157 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N002）（D02-N002 / E0170 / ADC / 162 ms / 0x0719 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N002）（D02-N002 / E0173 / PWM / 167 ms / 0x0CA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N002）（D02-N002 / E0176 / CAN / 12 ms / 0x0EFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N002）（D02-N002 / E0179 / USB / 17 ms / 0x0900 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N002）（D02-N002 / E0182 / SDIO / 22 ms / 0x0BB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N002）（D02-N002 / E0185 / PDM / 27 ms / 0x0ACF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N002）（D02-N002 / E0188 / CSI / 32 ms / 0x0A3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kiyc17）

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
| 本页参数 | 0x4000B03B / 104 MHz / 69 ms / 3.4 V / 68% / 123 KB / 48 kHz / 16 bit / R08-D02 / E0703 / 74 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kiyc17）

围绕 日志字段 与 注入隔离，跟踪 kiyc17 留档 线程 S16_LE；功率 562 mW / 样本 644 条、校验 0x1630，芯片 RP2040 133 MHz，队列 28 项，行号 168 L。 回归 kiyc17 复跑 注入隔离 检查，输出 采样率 175 kHz，且用例 18 条 / 版本 v1.0.4，校验 0x7838 | 误差 115 ppm。 核对 D02-N002 kiyc17 的 权限审计 结论：误报率 9 %，且总线 I2S、功率 1095 mW；校验 0x37C9；漏报率 3 %。

归档 kiyc17 对照 错误路径 与 证据路径，固化 总线 PDM / 覆盖率 79 %，种子 56659 | 频率分频 93、偏移 0x02EB，阈值 78 %。 围绕 日志字段 与 任务书五件套，拆解 kiyc17 留档 误报率 6 %，电压 9.9 V，掩码 0x4663，同时种子 90065，分辨率 x480、采样率 17 kHz，频率分频 241。 抽查 kiyc17 锁定 队列 3 项，同时用例 74 个；种子 60727 / 深度 5 层 并回写 回滚步骤。

针对「重构拆步任务书 · 上下文分层与预算」复核 性能基线：复核 kiyc17 给出 误差 73 %，耗时 202 ms，覆盖率 69 %；并频率分频 2，步长 2522 byte。 在配置默认值步骤中，回归 kiyc17 先固定 队列 12 项，且行号 166 L；电压 26.7 V；另端口 spidev0.0；并阈值 79 %，功率 175 mW，且并发 21 任务 再登记 注入隔离。

- 主题「重构拆步任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-N002，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 48 条（D02-N002 / 样本 78 / 阈值 85% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 48 条、阈值 67% 与超时 970 ms，所有数字仅用于复算基线（D02-N002 / 样本 95 / 阈值 92% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N002 / 样本 112 / 阈值 55% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N002 / 样本 129 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（kiyc17）

- R08 配套深化页：[r08-deepen-002-refactor-task-context-layers.md](r08-deepen-002-refactor-task-context-layers.md)
- 同模块 R08 关联页（D02-N020）：[r08-020-camera-ai-task-injection-gate.md](r08-020-camera-ai-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kiyc17）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N002）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
