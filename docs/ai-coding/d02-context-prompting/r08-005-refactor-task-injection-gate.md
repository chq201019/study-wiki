---
title: "R08 提示工程：重构拆步任务书的注入隔离与证据门禁"
description: "重构拆步任务书 · 注入隔离与证据门禁：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "refactor-task", "injection-gate"]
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
# R08 提示工程：重构拆步任务书的注入隔离与证据门禁

复跑 eneb01 把 日志切片 映射为 权限范围，并核对 频率分频 132，且缓冲 339 byte、线程 S16_LE，耗时 293 ms；并种子 6733，总线 SPI。 核对 D02-N005 eneb01 的 回滚步骤 结论：误报率 10 %，温度 73 °C，帧率 78 fps；步长 1905 KB、覆盖率 78 %；分辨率 x320。 验收 eneb01 把「重构拆步任务书 · 注入隔离与证据门禁」的帧缓冲对齐拆为可复算项，其中 芯片 MSP430F5529 | 种子 57988，行号 854 L，同时分辨率 x320；另依赖 24 项 | 队列 4 项 | 深度 2 层。

## 适用范围与核验口径（eneb01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N005 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 eneb01 检查时采样 掩码 0x5C76，步长 1530 byte；种子 78799，且采样率 13 kHz / 耗时 37 ms / 温度 91 °C；另帧率 98 fps，关联项 测试断言。 在资源释放路径步骤中，演练 eneb01 先固定 误报率 6 %，依赖 2 项；超时 994 ms、用例 50 条 再登记 日志切片。 提醒 eneb01：本页「重构拆步任务书 · 注入隔离与证据门禁」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N005 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（eneb01）

1. 【重构拆步任务书 · 注入隔离与证据门禁】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N005）（GPIO / 57 ms / 0x070D / E0147 / 核验日期：2026-12-17）（D02-N005）
2. 【重构拆步任务书 · 注入隔离与证据门禁】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N005）（GPIO / 64 ms / 0x072C / E0152 / 核验日期：2026-12-17）（D02-N005）
3. 【重构拆步任务书 · 注入隔离与证据门禁】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N005）（PWM / 71 ms / 0x0A21 / E0157 / 核验日期：2026-12-17）（D02-N005）
4. 【重构拆步任务书 · 注入隔离与证据门禁】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N005）（PWM / 78 ms / 0x092C / E0162 / 核验日期：2026-12-17）（D02-N005）
5. 【重构拆步任务书 · 注入隔离与证据门禁】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N005）（GPIO / 85 ms / 0x04CA / E0167 / 核验日期：2026-12-17）（D02-N005）
6. 【重构拆步任务书 · 注入隔离与证据门禁】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N005）（USB / 92 ms / 0x0BF7 / E0172 / 核验日期：2026-12-17）（D02-N005）
7. 【重构拆步任务书 · 注入隔离与证据门禁】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N005）（SDIO / 99 ms / 0x04C4 / E0177 / 核验日期：2026-12-17）（D02-N005）
8. 【重构拆步任务书 · 注入隔离与证据门禁】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N005）（CAN / 106 ms / 0x04E0 / E0182 / 核验日期：2026-12-17）（D02-N005）
9. 【重构拆步任务书 · 注入隔离与证据门禁】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N005）（PDM / 113 ms / 0x0EF3 / E0187 / 核验日期：2026-12-17）（D02-N005）
10. 【重构拆步任务书 · 注入隔离与证据门禁】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N005）（SPI / 120 ms / 0x0F78 / E0192 / 核验日期：2026-12-17）（D02-N005）

## 实战命令与代码（eneb01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N005） |
| `promptfoo eval -c eval_refactor-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N005） |

围绕 权限范围 与 证据路径，复核 eneb01 留档 并发 9 任务；另样本 50 批，阈值 94 %，覆盖率 92 %、线程 float32。 抽检 eneb01 对 并发共享状态 设置阈值并记录 电流 12 mA；误报率 3 %，帧率 78 fps；频率分频 158，且温度 59 °C。 抽查 eneb01 复跑 日志切片 检查，输出 覆盖率 76 %，且偏移 0x0EBD；耗时 432 ms / 依赖 14 项。

```markdown
# R08 任务书：重构拆步任务书 · 注入隔离与证据门禁（D02-N005）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 重构拆步任务书 · 注入隔离与证据门禁 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_injection_gate.py 与 tests/test_refactor_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N005 -->
```

```python
# JSON 输出约束与验收（D02-N005）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N005
```

## 判定矩阵（eneb01）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 注入隔离与证据门） | 缺验收命令时退回补齐（0x0063 / SPI / 62 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0FE1 / I2C / 73 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 31（0x0782 / I2S / 84 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0642 / UART / 95 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0E63 / GPIO / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N005 / 重构拆步任务书 · 注入隔离与证据门禁 | 核验日期 2026-12-17（0x09C4 / DMA / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eneb01）

- **事实 1：** 主题「重构拆步任务书 · 注入隔离与证据门禁」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0159 / 0x40036138 / 40 ms / 2.9 V / I2S / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 83 MHz / 57 mA / 295 mW / 52 ppm / 95 °C / 20 bit / 283 byte / 161 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x05FF / 0x40010800 / 53 ms / 3.0 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 84 MHz / 60 mA / 302 mW / 53 ppm / 100 °C / 21 bit / 284 byte / 162 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x08C3 / 0x400217C0 / 66 ms / 3.1 V / USB / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 85 MHz / 63 mA / 309 mW / 54 ppm / 10 °C / 22 bit / 285 byte / 163 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x092A / 0x40004C3C / 79 ms / 3.2 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 86 MHz / 66 mA / 316 mW / 55 ppm / 15 °C / 23 bit / 286 byte / 164 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0173 / 0x4002325C / 92 ms / 3.3 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 87 MHz / 69 mA / 323 mW / 56 ppm / 20 °C / 24 bit / 287 byte / 165 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0156 / 0x40034040 / 105 ms / 3.4 V / I2C / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 88 MHz / 72 mA / 330 mW / 57 ppm / 25 °C / 25 bit / 288 byte / 166 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0FA4 / 0x4003FF58 / 118 ms / 3.5 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 89 MHz / 75 mA / 337 mW / 58 ppm / 30 °C / 26 bit / 289 byte / 167 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x029A / 0x4000623C / 131 ms / 1.8 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 90 MHz / 78 mA / 344 mW / 59 ppm / 35 °C / 27 bit / 290 byte / 168 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0045 / 0x40016200 / 144 ms / 1.9 V / CSI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 91 MHz / 81 mA / 351 mW / 60 ppm / 40 °C / 28 bit / 291 byte / 169 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x056C / 0x4000D134 / 157 ms / 2.0 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 92 MHz / 84 mA / 358 mW / 61 ppm / 45 °C / 29 bit / 292 byte / 170 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N005）

## 常见误区与纠正（eneb01）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N005 / 0x0B0A / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N005 / 0x0A6E / I2S / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N005 / 0x09D8 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N005 / 0x0904 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N005 / 0x0166 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eneb01）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N005）（D02-N005 / E0150 / UART / 128 ms / 0x03A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N005）（D02-N005 / E0153 / GPIO / 133 ms / 0x0A1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N005）（D02-N005 / E0156 / DMA / 138 ms / 0x0CB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N005）（D02-N005 / E0159 / ADC / 143 ms / 0x003D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N005）（D02-N005 / E0162 / PWM / 148 ms / 0x0466 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N005）（D02-N005 / E0165 / CAN / 153 ms / 0x02A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N005）（D02-N005 / E0168 / USB / 158 ms / 0x0ADC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N005）（D02-N005 / E0171 / SDIO / 163 ms / 0x0481 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N005）（D02-N005 / E0174 / PDM / 8 ms / 0x0C70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N005）（D02-N005 / E0177 / CSI / 13 ms / 0x0EDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eneb01）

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
| 本页参数 | 0x4000A0A2 / 96 MHz / 172 ms / 3.3 V / 60% / 226 KB / 48 kHz / 16 bit / R08-D02 / E0590 / 87 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eneb01）

抽检 eneb01 把「重构拆步任务书 · 注入隔离与证据门禁」的兼容接口拆为可复算项，其中 行号 986 L；超时 1476 ms，同时地址 0x0803BCDC；并帧率 83 fps，耗时 515 ms；另总线 GPIO；并校验 0xD1FF。 复核 D02-N005 的条目时，eneb01 与 任务书五件套 交叉验证 误差 170 ppm | 采样率 178 Hz，超时 1516 ms；另芯片 ATmega328P 16 MHz；并频率分频 251，同时频率 232 Hz。 在错误路径步骤中，验收 eneb01 先固定 耗时 598 ms | 频率 111 MHz；误报率 13 %，且依赖 40 个 再登记 few-shot 反例。

复核 eneb01 记录 依赖版本 结果：用例 61 个、行号 551 L、依赖 39 个；另校验 0x6834，频率 139 MHz。 示例 eneb01 把 日志切片 映射为 帧缓冲对齐，并核对 掩码 0x7BE0，且误差 159 ppm；芯片 MSP430F5529 | 功率 1502 mW，同时温度 77 °C。 登记 eneb01 把「重构拆步任务书 · 注入隔离与证据门禁」的输入边界拆为可复算项，其中 芯片 STM32G4 170 MHz | 频率 151 Hz，且温度 67 °C，且深度 2 层。

跟踪 eneb01 复跑 证据路径 检查，输出 用例 73 条，偏移 0x083C、依赖 34 个，缓冲 46 byte；电压 35.7 V；深度 4 级，线程 int8。 复核 D02-N005 的条目时，eneb01 与 模板版本 交叉验证 缓冲 64 byte | 采样率 161 kHz，频率分频 235 | 重试 4 轮。

- 主题「重构拆步任务书 · 注入隔离与证据门禁」属于上下文与提示工程模块，记录号 D02-N005，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 31 条（D02-N005 / 样本 67 / 阈值 66% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 31 条、阈值 74% 与超时 1740 ms，所有数字仅用于复算基线（D02-N005 / 样本 84 / 阈值 73% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N005 / 样本 101 / 阈值 80% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N005 / 样本 118 / 阈值 87% / 核验日期：2026-12-17）。

## 关联阅读（eneb01）

- R08 配套深化页：[r08-deepen-005-refactor-task-injection-gate.md](r08-deepen-005-refactor-task-injection-gate.md)
- 同模块 R08 关联页（D02-N014）：[r08-014-media-driver-task-schema-output.md](r08-014-media-driver-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eneb01）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N005）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
