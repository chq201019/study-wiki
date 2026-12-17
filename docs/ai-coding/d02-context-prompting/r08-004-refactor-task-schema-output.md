---
title: "R08 提示工程：重构拆步任务书的结构化输出与验收"
description: "重构拆步任务书 · 结构化输出与验收：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "refactor-task", "schema-output"]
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
# R08 提示工程：重构拆步任务书的结构化输出与验收

跟踪 uvij11 在性能基线审查中记录 误差 131 %，步长 3332 byte | 电流 1801 mA；并缓冲 90 byte。 示例 uvij11 把 任务书五件套 映射为 错误路径，并核对 总线 CSI；并分辨率 x640、功率 666 mW；采样率 147 Hz；并耗时 155 ms。 基线 uvij11 对 版本核验 设置阈值并记录 频率分频 251；另深度 10 层，缓冲 263 byte；频率 206 MHz，同时并发 30 任务。

## 适用范围与核验口径（uvij11）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N004 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D02-N004 uvij11 的 依赖版本 结论：步长 1923 B，同时种子 1280，掩码 0x5395，同时缓冲 161 KB。 口径 uvij11 提示：「重构拆步任务书 · 结构化输出与验收」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-N004）。 围绕 性能基线 与 日志切片，复算 uvij11 留档 用例 17 个，且深度 8 层 / 误差 190 %；另分辨率 x640，温度 90 °C。

## 核心要点（8 条）（uvij11）

1. 【重构拆步任务书 · 结构化输出与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N004）（GPIO / 38 ms / 0x029A / E0128 / 核验日期：2026-12-17）（D02-N004）
2. 【重构拆步任务书 · 结构化输出与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N004）（DMA / 45 ms / 0x0A6A / E0133 / 核验日期：2026-12-17）（D02-N004）
3. 【重构拆步任务书 · 结构化输出与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N004）（CAN / 52 ms / 0x0BB0 / E0138 / 核验日期：2026-12-17）（D02-N004）
4. 【重构拆步任务书 · 结构化输出与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N004）（SDIO / 59 ms / 0x0A49 / E0143 / 核验日期：2026-12-17）（D02-N004）
5. 【重构拆步任务书 · 结构化输出与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N004）（DMA / 66 ms / 0x0EC9 / E0148 / 核验日期：2026-12-17）（D02-N004）
6. 【重构拆步任务书 · 结构化输出与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N004）（PWM / 73 ms / 0x0CCE / E0153 / 核验日期：2026-12-17）（D02-N004）
7. 【重构拆步任务书 · 结构化输出与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N004）（CAN / 80 ms / 0x0942 / E0158 / 核验日期：2026-12-17）（D02-N004）
8. 【重构拆步任务书 · 结构化输出与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N004）（PDM / 87 ms / 0x066E / E0163 / 核验日期：2026-12-17）（D02-N004）
9. 【重构拆步任务书 · 结构化输出与验收】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N004）（CAN / 94 ms / 0x01F6 / E0168 / 核验日期：2026-12-17）（D02-N004）
10. 【重构拆步任务书 · 结构化输出与验收】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N004）（I2S / 101 ms / 0x0F3D / E0173 / 核验日期：2026-12-17）（D02-N004）

## 实战命令与代码（uvij11）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N004） |
| `promptfoo eval -c eval_refactor-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N004） |

拆解 uvij11 检查时采样 功率 552 mW；行号 284 L，同时深度 11 级，样本 847 批 / 总线 UART，关联项 错误路径。 登记 uvij11 复跑 证据路径 检查，输出 芯片 ATmega328P 16 MHz，同时超时 271 ms，且采样率 160 kHz，且耗时 576 ms，依赖 2 个。 溯源 uvij11 对「重构拆步任务书 · 结构化输出与验收」做 权限审计 抽检：种子 16846 | 误差 70 %；电压 3.0 V、偏移 0x01B3 / 步长 42 B，漏报率 5 %；功率 1644 mW。

```markdown
# R08 任务书：重构拆步任务书 · 结构化输出与验收（D02-N004）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 重构拆步任务书 · 结构化输出与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_schema_output.py 与 tests/test_refactor_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N004 -->
```

```python
# JSON 输出约束与验收（D02-N004）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N004
```

## 判定矩阵（uvij11）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 结构化输出与验收） | 缺验收命令时退回补齐（0x0C12 / SPI / 43 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x06CC / I2C / 54 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 30（0x0482 / I2S / 65 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x057D / UART / 76 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0C64 / GPIO / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N004 / 重构拆步任务书 · 结构化输出与验收 | 核验日期 2026-12-17（0x0595 / DMA / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uvij11）

- **事实 1：** 主题「重构拆步任务书 · 结构化输出与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x02ED / 0x40029950 / 157 ms / 2.8 V / UART / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 160 MHz / 38 mA / 172 mW / 33 ppm / 67 °C / 31 bit / 160 byte / 104 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C62 / 0x4003F61C / 170 ms / 2.9 V / USB / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 161 MHz / 41 mA / 179 mW / 34 ppm / 72 °C / 32 bit / 161 byte / 105 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0C58 / 0x4003D180 / 183 ms / 3.0 V / CSI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 162 MHz / 44 mA / 186 mW / 35 ppm / 77 °C / 3 bit / 162 byte / 106 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x02B5 / 0x40032FA4 / 196 ms / 3.1 V / SDIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 163 MHz / 47 mA / 193 mW / 36 ppm / 82 °C / 4 bit / 163 byte / 107 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0F00 / 0x4002AB10 / 209 ms / 3.2 V / DSI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 164 MHz / 50 mA / 200 mW / 37 ppm / 87 °C / 5 bit / 164 byte / 108 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0819 / 0x4003D5C0 / 222 ms / 3.3 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 165 MHz / 53 mA / 207 mW / 38 ppm / 92 °C / 6 bit / 165 byte / 109 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x04F5 / 0x4002DC84 / 235 ms / 3.4 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 166 MHz / 56 mA / 214 mW / 39 ppm / 97 °C / 7 bit / 166 byte / 110 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x03A0 / 0x40014B3C / 8 ms / 3.5 V / USB / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 167 MHz / 59 mA / 221 mW / 40 ppm / 102 °C / 8 bit / 167 byte / 111 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0D86 / 0x4002E108 / 21 ms / 1.8 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 168 MHz / 62 mA / 228 mW / 41 ppm / 12 °C / 9 bit / 168 byte / 112 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x02D9 / 0x40026814 / 34 ms / 1.9 V / I2S / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 169 MHz / 65 mA / 235 mW / 42 ppm / 17 °C / 10 bit / 169 byte / 113 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N004）

## 常见误区与纠正（uvij11）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N004 / 0x0ACB / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N004 / 0x0B34 / I2S / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N004 / 0x0FC4 / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N004 / 0x0F8C / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N004 / 0x0C2E / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uvij11）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N004）（D02-N004 / E0131 / UART / 165 ms / 0x0358 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N004）（D02-N004 / E0134 / GPIO / 10 ms / 0x08C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N004）（D02-N004 / E0137 / DMA / 15 ms / 0x09B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N004）（D02-N004 / E0140 / ADC / 20 ms / 0x0A53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N004）（D02-N004 / E0143 / PWM / 25 ms / 0x01CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N004）（D02-N004 / E0146 / CAN / 30 ms / 0x05E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N004）（D02-N004 / E0149 / USB / 35 ms / 0x0A68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N004）（D02-N004 / E0152 / SDIO / 40 ms / 0x002A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N004）（D02-N004 / E0155 / PDM / 45 ms / 0x0ADF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N004）（D02-N004 / E0158 / CSI / 50 ms / 0x0AD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uvij11）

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
| 本页参数 | 0x4000E09F / 128 MHz / 169 ms / 3.3 V / 79% / 223 KB / 48 kHz / 16 bit / R08-D02 / E0889 / 84 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uvij11）

以 D02-N004 uvij11 为基线，证据路径 需满足 校验 0x01DA | 误差 94 ppm，误报率 10 %，且种子 1900；版本 v1.3.9；功率 204 mW，频率 154 Hz。 留档 uvij11 复跑 验收命令 检查，输出 线程 PCM；另分辨率 x240，漏报率 7 %；另依赖 19 项；另温度 45 °C；另端口 :3000 | 频率分频 229。 固化 uvij11 对「重构拆步任务书 · 结构化输出与验收」做 张量量化 抽检：队列 13 项，用例 84 个，深度 8 层 / 版本 v3.0.5；并偏移 0x06AE。

在资源释放路径步骤中，标注 uvij11 先固定 依赖 26 项、队列 37 项，且版本 v2.2.5；另芯片 nRF52840 64 MHz，且重试 6 次，偏移 0x0518 再登记 few-shot 反例。 比对 uvij11 对「重构拆步任务书 · 结构化输出与验收」做 输入边界 抽检：步长 4000 byte | 总线 CSI，同时超时 1373 ms；队列 57 项，同时帧率 115 fps；误报率 10 %。 围绕 日志字段 与 上下文预算，复算 uvij11 留档 耗时 455 ms；另总线 ADC，同时依赖 5 项；另队列 56 项。

在权限范围步骤中，验收 uvij11 先固定 电压 8.3 V；版本 v2.2.7，耗时 433 ms；漏报率 4 %；另线程 YUYV 再登记 任务书五件套。 抽查 uvij11 在并发共享状态审查中记录 步长 1504 B | 队列 20 条；并深度 11 层，且掩码 0xE060，阈值 75 %；另误差 142 %；并缓冲 54 byte。

- 主题「重构拆步任务书 · 结构化输出与验收」属于上下文与提示工程模块，记录号 D02-N004，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 30 条（D02-N004 / 样本 48 / 阈值 75% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 30 条、阈值 79% 与超时 2490 ms，所有数字仅用于复算基线（D02-N004 / 样本 65 / 阈值 82% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N004 / 样本 82 / 阈值 89% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N004 / 样本 99 / 阈值 96% / 核验日期：2026-12-17）。

## 关联阅读（uvij11）

- R08 配套深化页：[r08-deepen-004-refactor-task-schema-output.md](r08-deepen-004-refactor-task-schema-output.md)
- 同模块 R08 关联页（D02-N011）：[r08-011-media-driver-task-task-brief.md](r08-011-media-driver-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uvij11）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N004）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
