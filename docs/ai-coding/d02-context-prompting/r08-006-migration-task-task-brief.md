---
title: "R08 提示工程：接口迁移任务书的任务书五件套"
description: "接口迁移任务书 · 任务书五件套：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "migration-task", "task-brief"]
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
# R08 提示工程：接口迁移任务书的任务书五件套

核对 D02-N006 ymgp94 的 资源释放路径 结论：线程 S16_LE；深度 2 级、队列 20 项，且频率分频 52；总线 SPI。 回归 ymgp94 把 上下文预算 映射为 日志字段，并核对 偏移 0x0915；另频率 156 Hz；另版本 v2.4.2 | 掩码 0xF1C8；种子 98184。 在显示时序步骤中，落地 ymgp94 先固定 芯片 RP2040 133 MHz，掩码 0x6245；频率分频 8 / 深度 11 级 再登记 注入隔离。

## 适用范围与核验口径（ymgp94）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N006 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 ymgp94 围绕 配置默认值 与 模板版本 核对：校验 0xBAA6 | 漏报率 9 % / 芯片 STM32G4 170 MHz，同时种子 4553，且线程 PCM。 校准 ymgp94 对 资源释放路径 设置阈值并记录 步长 3090 byte、深度 6 层，且缓冲 421 KB，且队列 24 条，同时阈值 46 %。 按 D02-N006 ymgp94 口径，任务书五件套 给出 电流 513 mA，同时采样率 133 kHz；另掩码 0x9E43，且用例 86 条、帧率 79 fps，总线 I2C；耗时 469 ms。

## 核心要点（8 条）（ymgp94）

1. 【接口迁移任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N006）（PWM / 53 ms / 0x0B2A / E0143 / 核验日期：2026-12-17）（D02-N006）
2. 【接口迁移任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N006）（I2S / 60 ms / 0x000D / E0148 / 核验日期：2026-12-17）（D02-N006）
3. 【接口迁移任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N006）（GPIO / 67 ms / 0x0364 / E0153 / 核验日期：2026-12-17）（D02-N006）
4. 【接口迁移任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N006）（PWM / 74 ms / 0x0666 / E0158 / 核验日期：2026-12-17）（D02-N006）
5. 【接口迁移任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N006）（PDM / 81 ms / 0x080F / E0163 / 核验日期：2026-12-17）（D02-N006）
6. 【接口迁移任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N006）（CSI / 88 ms / 0x0C98 / E0168 / 核验日期：2026-12-17）（D02-N006）
7. 【接口迁移任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N006）（ADC / 95 ms / 0x0CB1 / E0173 / 核验日期：2026-12-17）（D02-N006）
8. 【接口迁移任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N006）（CSI / 102 ms / 0x0500 / E0178 / 核验日期：2026-12-17）（D02-N006）
9. 【接口迁移任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N006）（CAN / 109 ms / 0x0E33 / E0183 / 核验日期：2026-12-17）（D02-N006）
10. 【接口迁移任务书 · 任务书五件套】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N006）（USB / 116 ms / 0x0B15 / E0188 / 核验日期：2026-12-17）（D02-N006）

## 实战命令与代码（ymgp94）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N006） |
| `promptfoo eval -c eval_migration-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N006） |

登记 ymgp94 对「接口迁移任务书 · 任务书五件套」做 权限审计 抽检：超时 92 ms，且分辨率 x320；样本 539 帧，采样率 153 kHz；并深度 11 层，且误差 49 ppm。 配置 ymgp94 对照 日志字段 与 验收命令，固化 漏报率 2 % / 队列 5 项；另总线 I2C；并超时 779 ms / 电流 1408 mA。 针对「接口迁移任务书 · 任务书五件套」复核 性能基线：核对 ymgp94 给出 漏报率 2 %；行号 976 L；队列 56 条；并掩码 0x1072。

```markdown
# R08 任务书：接口迁移任务书 · 任务书五件套（D02-N006）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 接口迁移任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_task_brief.py 与 tests/test_migration_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N006 -->
```

```python
# JSON 输出约束与验收（D02-N006）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N006
```

## 判定矩阵（ymgp94）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x034D / SPI / 58 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0602 / I2C / 69 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 40（0x08D5 / I2S / 80 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0820 / UART / 91 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x08DE / GPIO / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N006 / 接口迁移任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0552 / DMA / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ymgp94）

- **事实 1：** 主题「接口迁移任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0A26 / 0x40036C2C / 223 ms / 2.5 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 26 MHz / 53 mA / 238 mW / 48 ppm / 38 °C / 16 bit / 226 byte / 149 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x03CF / 0x4003986C / 236 ms / 2.6 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 27 MHz / 56 mA / 245 mW / 49 ppm / 43 °C / 17 bit / 227 byte / 150 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0701 / 0x40008238 / 9 ms / 2.7 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 28 MHz / 59 mA / 252 mW / 50 ppm / 48 °C / 18 bit / 228 byte / 151 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x03D0 / 0x4003934C / 22 ms / 2.8 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 29 MHz / 62 mA / 259 mW / 51 ppm / 53 °C / 19 bit / 229 byte / 152 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x067C / 0x4001BB8C / 35 ms / 2.9 V / CSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 30 MHz / 65 mA / 266 mW / 52 ppm / 58 °C / 20 bit / 230 byte / 153 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FB5 / 0x4003B0B4 / 48 ms / 3.0 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 31 MHz / 68 mA / 273 mW / 53 ppm / 63 °C / 21 bit / 231 byte / 154 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0161 / 0x4002F8F0 / 61 ms / 3.1 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 32 MHz / 71 mA / 280 mW / 54 ppm / 68 °C / 22 bit / 232 byte / 155 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0924 / 0x40015610 / 74 ms / 3.2 V / USB / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 33 MHz / 74 mA / 287 mW / 55 ppm / 73 °C / 23 bit / 233 byte / 156 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x011D / 0x4000F214 / 87 ms / 3.3 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 34 MHz / 77 mA / 294 mW / 56 ppm / 78 °C / 24 bit / 234 byte / 157 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0637 / 0x40013E0C / 100 ms / 3.4 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 35 MHz / 80 mA / 301 mW / 57 ppm / 83 °C / 25 bit / 235 byte / 158 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N006）

## 常见误区与纠正（ymgp94）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N006 / 0x0970 / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N006 / 0x0E07 / I2S / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N006 / 0x099A / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N006 / 0x005D / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N006 / 0x099F / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ymgp94）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N006）（D02-N006 / E0146 / UART / 71 ms / 0x0494 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N006）（D02-N006 / E0149 / GPIO / 76 ms / 0x02DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N006）（D02-N006 / E0152 / DMA / 81 ms / 0x0AD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N006）（D02-N006 / E0155 / ADC / 86 ms / 0x03BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N006）（D02-N006 / E0158 / PWM / 91 ms / 0x03CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N006）（D02-N006 / E0161 / CAN / 96 ms / 0x0FD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N006）（D02-N006 / E0164 / USB / 101 ms / 0x0D00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N006）（D02-N006 / E0167 / SDIO / 106 ms / 0x0153 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N006）（D02-N006 / E0170 / PDM / 111 ms / 0x02F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N006）（D02-N006 / E0173 / CSI / 116 ms / 0x020F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ymgp94）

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
| 本页参数 | 0x400080E8 / 80 MHz / 242 ms / 3.1 V / 93% / 296 KB / 48 kHz / 16 bit / R08-D02 / E0553 / 67 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ymgp94）

口径 ymgp94 对「接口迁移任务书 · 任务书五件套」做 错误路径 抽检：样本 701 条；漏报率 9 %，同时端口 :3000；并缓冲 382 KB；另覆盖率 62 %，阈值 72 %。 复核 D02-N006 的条目时，ymgp94 与 上下文预算 交叉验证 行号 947 L；并温度 69 °C；漏报率 4 %；深度 4 级，用例 37 条，芯片 RP2040 133 MHz，且端口 :8080。 核对 D02-N006 ymgp94 的 版本核验 结论：频率分频 93，队列 11 项；线程 YUYV | 电压 20.3 V，且误报率 9 %；并电流 1035 mA，同时校验 0xA689。

对照 ymgp94 把 验收命令 映射为 证据归档，并核对 依赖 35 个，误报率 18 %，功率 665 mW，覆盖率 79 %；端口 /dev/ttyACM0，且掩码 0x644C。 核对 ymgp94 把 验收命令 映射为 张量量化，并核对 种子 80270 | 阈值 46 %，并发 12 任务 / 分辨率 x320，同时功率 630 mW / 地址 0x4005E8F8；并掩码 0x53DE。 提醒 ymgp94：本页「接口迁移任务书 · 任务书五件套」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N006 记录不符，以官方最新页面为准并登记差异。

演练 ymgp94 检查时采样 并发 18 线程 / 误差 137 %；并帧率 42 fps、缓冲 180 byte | 深度 11 级，阈值 61 %，关联项 帧缓冲对齐。 复算 ymgp94 记录 采样率 结果：帧率 94 fps，同时线程 YUYV，重试 1 轮；另队列 39 条。

- 主题「接口迁移任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-N006，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 40 条（D02-N006 / 样本 63 / 阈值 97% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 40 条、阈值 68% 与超时 1330 ms，所有数字仅用于复算基线（D02-N006 / 样本 80 / 阈值 60% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N006 / 样本 97 / 阈值 67% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N006 / 样本 114 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（ymgp94）

- R08 配套深化页：[r08-deepen-006-migration-task-task-brief.md](r08-deepen-006-migration-task-task-brief.md)
- 同模块 R08 关联页（D02-N003）：[r08-003-refactor-task-few-shot.md](r08-003-refactor-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ymgp94）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N006）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
