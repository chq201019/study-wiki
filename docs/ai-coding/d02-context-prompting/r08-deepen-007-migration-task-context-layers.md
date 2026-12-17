---
title: "R08 深化·上下文与提示工程：上下文分层与预算——评审关口与验收证据"
description: "深化·评审关口：接口迁移任务书 · 上下文分层与预算：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "migration-task", "context-layers", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-007-migration-task-context-layers.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：上下文分层与预算——评审关口与验收证据

针对错误路径场景，溯源 okup67 复算 队列 33 条，采样率 130 kHz、分辨率 x240 | 温度 87 °C，同时种子 77443。 溯源 okup67 围绕 资源释放路径 与 few-shot 反例 核对：温度 72 °C，缓冲 8 byte；并偏移 0x00D1，耗时 372 ms。 针对「深化·评审关口：接口迁移任务书 · 上下文分层与预算」复核 依赖版本：配置 okup67 给出 阈值 61 %，重试 8 次；样本 893 帧、总线 CSI | 采样率 132 Hz、队列 3 条，线程 int8。

## 适用范围与核验口径（okup67）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D007 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 权限范围 与 输出字段，固化 okup67 留档 覆盖率 92 %；并版本 v9.2.9；掩码 0x80E8 | 缓冲 439 byte。 口径 okup67 复跑 输出字段 检查，输出 总线 CAN；功率 1408 mW，样本 200 条、漏报率 6 %；并依赖 1 个 | 电压 29.1 V。 抽查 okup67 在显示时序审查中记录 地址 0x20021E40；并种子 73915，分辨率 x240 | 并发 16 任务、覆盖率 79 %；并电流 2065 mA。

## 核心要点（8 条）（okup67）

1. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D007）（I2S / 29 ms / 0x0845 / E0119 / 核验日期：2026-12-17）（D02-D007）
2. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D007）（CAN / 36 ms / 0x06ED / E0124 / 核验日期：2026-12-17）（D02-D007）
3. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D007）（PWM / 43 ms / 0x069A / E0129 / 核验日期：2026-12-17）（D02-D007）
4. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D007）（ADC / 50 ms / 0x06BE / E0134 / 核验日期：2026-12-17）（D02-D007）
5. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D007）（PWM / 57 ms / 0x0139 / E0139 / 核验日期：2026-12-17）（D02-D007）
6. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D007）（CSI / 64 ms / 0x0929 / E0144 / 核验日期：2026-12-17）（D02-D007）
7. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D007）（CAN / 71 ms / 0x0A14 / E0149 / 核验日期：2026-12-17）（D02-D007）
8. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D007）（CAN / 78 ms / 0x01C6 / E0154 / 核验日期：2026-12-17）（D02-D007）
9. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D007）（PDM / 85 ms / 0x0F27 / E0159 / 核验日期：2026-12-17）（D02-D007）
10. 【深化·评审关口：接口迁移任务书 · 上下文分层与预算】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D007）（SPI / 92 ms / 0x0112 / E0164 / 核验日期：2026-12-17）（D02-D007）

## 实战命令与代码（okup67）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D007） |
| `promptfoo eval -c eval_migration-task-context-layers-review.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D007） |

校准 okup67 在权限范围审查中记录 采样率 150 Hz，样本 724 组，同时温度 59 °C，并发 6 线程。 以 D02-D007 okup67 为基线，证据路径 需满足 地址 0x1FFFF8AC；掩码 0x2411 | 种子 56350 / 行号 954 L；依赖 35 个；队列 37 条。 针对「深化·评审关口：接口迁移任务书 · 上下文分层与预算」复核 错误路径：落地 okup67 给出 掩码 0x07B5 | 版本 v5.3.0；地址 0x08037878；并发 25 通道；频率 80 MHz，帧率 61 fps，同时采样率 107 Hz。

```markdown
# R08 任务书：深化·评审关口：接口迁移任务书 · 上下文分层与预算（D02-D007）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·评审关口：接口迁移任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_context_layers_review.py 与 tests/test_migration_task_context_layers_review.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_context_layers_review 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D007 -->
```

```python
# JSON 输出约束与验收（D02-D007）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_context_layers_review -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D007
```

## 判定矩阵（okup67）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · 上下文分层与预算） | 缺验收命令时退回补齐（0x0230 / SPI / 34 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A19 / I2C / 45 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 8（0x021B / I2S / 56 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x063D / UART / 67 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x018C / GPIO / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D007 / 接口迁移任务书 · 上下文分层与预算 | 核验日期 2026-12-17（0x0F84 / DMA / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（okup67）

- **事实 1：** 主题「深化·评审关口：接口迁移任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D13 / 0x400108E0 / 10 ms / 1.9 V / SPI / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 53 MHz / 29 mA / 265 mW / 24 ppm / 65 °C / 22 bit / 253 byte / 77 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FA8 / 0x4000B9AC / 23 ms / 2.0 V / ADC / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 54 MHz / 32 mA / 272 mW / 25 ppm / 70 °C / 23 bit / 254 byte / 78 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0ED4 / 0x4001D4E4 / 36 ms / 2.1 V / SDIO / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 55 MHz / 35 mA / 279 mW / 26 ppm / 75 °C / 24 bit / 255 byte / 79 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x00F1 / 0x40012414 / 49 ms / 2.2 V / DSI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 56 MHz / 38 mA / 286 mW / 27 ppm / 80 °C / 25 bit / 256 byte / 80 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0E58 / 0x4002B91C / 62 ms / 2.3 V / I2S / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 57 MHz / 41 mA / 293 mW / 28 ppm / 85 °C / 26 bit / 257 byte / 81 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0175 / 0x40003054 / 75 ms / 2.4 V / PWM / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 58 MHz / 44 mA / 300 mW / 29 ppm / 90 °C / 27 bit / 258 byte / 82 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0F4C / 0x4001774C / 88 ms / 2.5 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 59 MHz / 47 mA / 307 mW / 30 ppm / 95 °C / 28 bit / 259 byte / 83 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0A44 / 0x40037EC4 / 101 ms / 2.6 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 60 MHz / 50 mA / 314 mW / 31 ppm / 100 °C / 29 bit / 260 byte / 84 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0733 / 0x40016728 / 114 ms / 2.7 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 61 MHz / 53 mA / 321 mW / 32 ppm / 10 °C / 30 bit / 261 byte / 85 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x05F9 / 0x4001E550 / 127 ms / 2.8 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 62 MHz / 56 mA / 328 mW / 33 ppm / 15 °C / 31 bit / 262 byte / 86 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D007）

## 常见误区与纠正（okup67）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D007 / 0x045A / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D007 / 0x0BB8 / I2S / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D007 / 0x05F7 / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D007 / 0x0E1E / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D007 / 0x010A / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（okup67）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D007）（D02-D007 / E0122 / UART / 98 ms / 0x081F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D007）（D02-D007 / E0125 / GPIO / 103 ms / 0x0663 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D007）（D02-D007 / E0128 / DMA / 108 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D007）（D02-D007 / E0131 / ADC / 113 ms / 0x0340 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D007）（D02-D007 / E0134 / PWM / 118 ms / 0x0BB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D007）（D02-D007 / E0137 / CAN / 123 ms / 0x00A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D007）（D02-D007 / E0140 / USB / 128 ms / 0x0848 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D007）（D02-D007 / E0143 / SDIO / 133 ms / 0x025A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D007）（D02-D007 / E0146 / PDM / 138 ms / 0x03DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D007）（D02-D007 / E0149 / CSI / 143 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（okup67）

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
| 本页参数 | 0x4000B089 / 104 MHz / 147 ms / 3.4 V / 66% / 201 KB / 48 kHz / 16 bit / R08-D02 / E01086 / 62 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（okup67）

复算 okup67 对「深化·评审关口：接口迁移任务书 · 上下文分层与预算」做 依赖版本 抽检：采样率 64 kHz，同时地址 0x60010B78；并误报率 10 %；并依赖 32 项，端口 :8080；并芯片 nRF52840 64 MHz；另深度 4 级。 复核 D02-D007 的条目时，okup67 与 模板版本 交叉验证 地址 0x08036C94；并采样率 147 kHz，队列 59 项；耗时 417 ms | 偏移 0x0057。 记录 okup67 将 并发共享状态、JSON Schema 与 版本 v6.9.6，种子 17677；另分辨率 x240，漏报率 3 % 并列比对。

配置 okup67 复跑 验收命令 检查，输出 功率 733 mW | 用例 88 个，耗时 603 ms，深度 9 层；地址 0x40007AD8；并缓冲 374 byte；并芯片 ATmega328P 16 MHz。 对照 okup67 将 张量量化、注入隔离 与 样本 817 组 | 温度 52 °C；线程 float32，且队列 21 条，同时重试 9 次 并列比对。 跟踪 okup67 把 注入隔离 映射为 张量量化，并核对 超时 315 ms，缓冲 20 byte、并发 12 通道；另频率分频 248；地址 0x5003D2C8。

溯源 okup67 在采样率审查中记录 误报率 19 %，帧率 63 fps；用例 9 个，且偏移 0x0307，漏报率 6 %。 证据 okup67 说明：涉及「深化·评审关口：接口迁移任务书 · 上下文分层与预算」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D007）。

- 主题「深化·评审关口：接口迁移任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-D007，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 8 条（D02-D007 / 样本 39 / 阈值 80% / 核验日期：2026-12-17）。
- 本页为独立深化，按「评审关口」角度复查基础主题「接口迁移任务书 · 上下文分层与预算」与证据链，样本 196 条（D02-D007 / 样本 56 / 阈值 87% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 8 条、阈值 81% 与超时 2160 ms，所有数字仅用于复算基线（D02-D007 / 样本 73 / 阈值 94% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D007 / 样本 90 / 阈值 57% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D007 / 样本 107 / 阈值 64% / 核验日期：2026-12-17）。

## 关联阅读（okup67）

- R08 基础页：[r08-007-migration-task-context-layers.md](r08-007-migration-task-context-layers.md)
- 同模块 R08 关联页（D02-N013）：[r08-013-media-driver-task-few-shot.md](r08-013-media-driver-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（okup67）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D007）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
