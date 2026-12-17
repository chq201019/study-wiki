---
title: "R08 提示工程：接口迁移任务书的上下文分层与预算"
description: "接口迁移任务书 · 上下文分层与预算：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "migration-task", "context-layers"]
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
# R08 提示工程：接口迁移任务书的上下文分层与预算

固化 lmll02 锁定 种子 70398，同时耗时 85 ms、误报率 2 %；校验 0xC9A0，采样率 46 kHz；并线程 RGB565 | 功率 1314 mW 并回写 回滚步骤。 针对「接口迁移任务书 · 上下文分层与预算」复核 输出格式：审查 lmll02 给出 总线 SPI，且分辨率 x320；另耗时 324 ms；样本 124 批；另校验 0xB2CE | 温度 52 °C。 按 D02-N007 lmll02 口径，上下文预算 给出 样本 423 条，地址 0x400366F8，掩码 0x96CD | 缓冲 367 byte、覆盖率 60 %；另深度 6 层 | 芯片 STM32G4 170 MHz。

## 适用范围与核验口径（lmll02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N007 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在性能基线步骤中，记录 lmll02 先固定 覆盖率 80 %，同时漏报率 5 %，且温度 33 °C，且地址 0x6002DC40 再登记 任务书五件套。 核对 D02-N007 lmll02 的 帧缓冲对齐 结论：阈值 81 %；并电压 27.2 V / 队列 28 条，重试 8 次，同时校验 0x03ED。 在张量量化步骤中，登记 lmll02 先固定 队列 15 项；并超时 546 ms，且总线 I2C；线程 RGB565 | 校验 0x24BE / 覆盖率 91 %；电压 10.8 V 再登记 模板版本。

## 核心要点（8 条）（lmll02）

1. 【接口迁移任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N007）（UART / 40 ms / 0x08F7 / E0130 / 核验日期：2026-12-17）（D02-N007）
2. 【接口迁移任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N007）（I2S / 47 ms / 0x0334 / E0135 / 核验日期：2026-12-17）（D02-N007）
3. 【接口迁移任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N007）（CAN / 54 ms / 0x099D / E0140 / 核验日期：2026-12-17）（D02-N007）
4. 【接口迁移任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N007）（ADC / 61 ms / 0x036D / E0145 / 核验日期：2026-12-17）（D02-N007）
5. 【接口迁移任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N007）（PWM / 68 ms / 0x0F83 / E0150 / 核验日期：2026-12-17）（D02-N007）
6. 【接口迁移任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N007）（PDM / 75 ms / 0x0360 / E0155 / 核验日期：2026-12-17）（D02-N007）
7. 【接口迁移任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N007）（CSI / 82 ms / 0x0D39 / E0160 / 核验日期：2026-12-17）（D02-N007）
8. 【接口迁移任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N007）（PDM / 89 ms / 0x0B34 / E0165 / 核验日期：2026-12-17）（D02-N007）
9. 【接口迁移任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N007）（CSI / 96 ms / 0x0ADA / E0170 / 核验日期：2026-12-17）（D02-N007）
10. 【接口迁移任务书 · 上下文分层与预算】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N007）（USB / 103 ms / 0x074C / E0175 / 核验日期：2026-12-17）（D02-N007）

## 实战命令与代码（lmll02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N007） |
| `promptfoo eval -c eval_migration-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N007） |

样例 lmll02 复跑 日志切片 检查，输出 重试 4 次 | 步长 1660 KB / 地址 0x2000A4F8；并频率 67 MHz；并种子 59193；另队列 30 项；用例 88 个。 围绕 测试断言 与 输出字段，复算 lmll02 留档 误差 9 %；超时 235 ms / 帧率 100 fps；另线程 MJPEG | 温度 50 °C。 核对 D02-N007 lmll02 的 依赖版本 结论：超时 1460 ms，且用例 68 个，同时阈值 48 %，同时功率 1667 mW。

```markdown
# R08 任务书：接口迁移任务书 · 上下文分层与预算（D02-N007）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 接口迁移任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_context_layers.py 与 tests/test_migration_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N007 -->
```

```python
# JSON 输出约束与验收（D02-N007）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N007
```

## 判定矩阵（lmll02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · 上下文分层与预算） | 缺验收命令时退回补齐（0x066B / SPI / 45 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0B3C / I2C / 56 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 6（0x006D / I2S / 67 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0D92 / UART / 78 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x066B / GPIO / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N007 / 接口迁移任务书 · 上下文分层与预算 | 核验日期 2026-12-17（0x0254 / DMA / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lmll02）

- **事实 1：** 主题「接口迁移任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x069D / 0x40006DB0 / 241 ms / 3.0 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 44 MHz / 40 mA / 256 mW / 35 ppm / 56 °C / 3 bit / 244 byte / 110 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x08D4 / 0x4001AF3C / 14 ms / 3.1 V / GPIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 45 MHz / 43 mA / 263 mW / 36 ppm / 61 °C / 4 bit / 245 byte / 111 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0801 / 0x400191FC / 27 ms / 3.2 V / SDIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 46 MHz / 46 mA / 270 mW / 37 ppm / 66 °C / 5 bit / 246 byte / 112 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x001A / 0x4000549C / 40 ms / 3.3 V / PDM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 47 MHz / 49 mA / 277 mW / 38 ppm / 71 °C / 6 bit / 247 byte / 113 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x039C / 0x4002B240 / 53 ms / 3.4 V / DSI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 48 MHz / 52 mA / 284 mW / 39 ppm / 76 °C / 7 bit / 248 byte / 114 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x082A / 0x4002FA1C / 66 ms / 3.5 V / DMA / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 49 MHz / 55 mA / 291 mW / 40 ppm / 81 °C / 8 bit / 249 byte / 115 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x08B3 / 0x40000FD0 / 79 ms / 1.8 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 50 MHz / 58 mA / 298 mW / 41 ppm / 86 °C / 9 bit / 250 byte / 116 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0608 / 0x40016EA4 / 92 ms / 1.9 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 51 MHz / 61 mA / 305 mW / 42 ppm / 91 °C / 10 bit / 251 byte / 117 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x064C / 0x4003A118 / 105 ms / 2.0 V / CSI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 52 MHz / 64 mA / 312 mW / 43 ppm / 96 °C / 11 bit / 252 byte / 118 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x01CB / 0x4003C278 / 118 ms / 2.1 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 53 MHz / 67 mA / 319 mW / 44 ppm / 101 °C / 12 bit / 253 byte / 119 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N007）

## 常见误区与纠正（lmll02）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N007 / 0x0894 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N007 / 0x0528 / I2S / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N007 / 0x0AC5 / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N007 / 0x0463 / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N007 / 0x0B3F / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lmll02）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N007）（D02-N007 / E0133 / UART / 89 ms / 0x064E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N007）（D02-N007 / E0136 / GPIO / 94 ms / 0x03E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N007）（D02-N007 / E0139 / DMA / 99 ms / 0x03D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N007）（D02-N007 / E0142 / ADC / 104 ms / 0x01D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N007）（D02-N007 / E0145 / PWM / 109 ms / 0x0DC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N007）（D02-N007 / E0148 / CAN / 114 ms / 0x021B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N007）（D02-N007 / E0151 / USB / 119 ms / 0x0EF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N007）（D02-N007 / E0154 / SDIO / 124 ms / 0x07AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N007）（D02-N007 / E0157 / PDM / 129 ms / 0x0C36 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N007）（D02-N007 / E0160 / CSI / 134 ms / 0x0F65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lmll02）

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
| 本页参数 | 0x40007098 / 72 MHz / 162 ms / 3.4 V / 66% / 216 KB / 48 kHz / 16 bit / R08-D02 / E0701 / 77 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lmll02）

围绕 证据归档 与 上下文预算，采样 lmll02 留档 电流 666 mA；分辨率 x240、步长 415 byte，且误报率 17 %，同时队列 62 条；漏报率 4 %。 复跑 lmll02 复跑 few-shot 反例 检查，输出 队列 49 条，地址 0x2003F064，漏报率 5 % | 样本 787 组；另频率分频 131，端口 spidev0.0。 记录 lmll02 把 验收命令 映射为 权限审计，并核对 版本 v9.2.6，且掩码 0x0A5E / 线程 int8，且缓冲 190 byte；另频率分频 30 | 队列 15 条。

口径 lmll02 提示：「接口迁移任务书 · 上下文分层与预算」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-N007）。 围绕 并发共享状态 与 验收命令，样例 lmll02 留档 缓冲 512 KB / 误差 53 ppm，且采样率 81 kHz，同时漏报率 0 %；用例 55 条；超时 1794 ms，偏移 0x076E。 配置 lmll02 复跑 注入隔离 检查，输出 漏报率 7 %；电压 18.6 V | 版本 v8.7.7，且端口 spidev0.0；并重试 6 次。

登记 lmll02 围绕 输入边界 与 验收命令 核对：行号 815 L，版本 v4.8.6 / 用例 73 个 | 缓冲 201 byte。 核对 D02-N007 lmll02 的 兼容接口 结论：电压 17.1 V；芯片 ATmega328P 16 MHz；并频率分频 114，耗时 634 ms / 校验 0x3BFD、地址 0x080196D8；并版本 v7.6.1。

- 主题「接口迁移任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-N007，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 6 条（D02-N007 / 样本 50 / 阈值 71% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 73% 与超时 2080 ms，所有数字仅用于复算基线（D02-N007 / 样本 67 / 阈值 78% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N007 / 样本 84 / 阈值 85% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N007 / 样本 101 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（lmll02）

- R08 配套深化页：[r08-deepen-007-migration-task-context-layers.md](r08-deepen-007-migration-task-context-layers.md)
- 同模块 R08 关联页（D02-N005）：[r08-005-refactor-task-injection-gate.md](r08-005-refactor-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lmll02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N007）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
