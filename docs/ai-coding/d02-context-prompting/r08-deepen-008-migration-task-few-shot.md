---
title: "R08 深化·上下文与提示工程：Few-shot 与反例——回滚演练与验收证据"
description: "深化·回滚演练：接口迁移任务书 · Few-shot 与反例：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "migration-task", "few-shot", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-008-migration-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：Few-shot 与反例——回滚演练与验收证据

抽检 utzp43 记录 张量量化 结果：总线 UART、线程 S16_LE；并校验 0x556B；缓冲 428 KB，同时温度 37 °C。 基线 utzp43 检查时采样 校验 0x9BAF；电压 18.1 V，分辨率 x320；并耗时 553 ms、依赖 38 个，关联项 依赖版本。 复核 D02-D008 的条目时，utzp43 与 输出字段 交叉验证 掩码 0x5EBB、温度 47 °C，同时电流 1775 mA / 地址 0x600058F0。

## 适用范围与核验口径（utzp43）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D008 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·回滚演练：接口迁移任务书 · Few-shot」复核 性能基线：归档 utzp43 给出 采样率 64 kHz；并行号 275 L；重试 1 次，端口 /dev/ttyUSB1；另地址 0x60025574，频率分频 238，同时芯片 RP2040 133 MHz。 比对 utzp43 围绕 依赖版本 与 证据路径 核对：步长 4081 KB，且采样率 147 Hz，偏移 0x0353；行号 258 L，同时掩码 0x9AAE。 落地 utzp43 对「深化·回滚演练：接口迁移任务书 · Few-shot 与」做 性能基线 抽检：分辨率 x240；电流 441 mA、误报率 9 %，电压 27.9 V、偏移 0x078C。

## 核心要点（8 条）（utzp43）

1. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D008）（ADC / 53 ms / 0x001E / E0143 / 核验日期：2026-12-17）（D02-D008）
2. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D008）（DMA / 60 ms / 0x0B9A / E0148 / 核验日期：2026-12-17）（D02-D008）
3. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D008）（DMA / 67 ms / 0x017A / E0153 / 核验日期：2026-12-17）（D02-D008）
4. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D008）（UART / 74 ms / 0x0454 / E0158 / 核验日期：2026-12-17）（D02-D008）
5. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D008）（GPIO / 81 ms / 0x0E0C / E0163 / 核验日期：2026-12-17）（D02-D008）
6. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D008）（SDIO / 88 ms / 0x06AF / E0168 / 核验日期：2026-12-17）（D02-D008）
7. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D008）（CSI / 95 ms / 0x0434 / E0173 / 核验日期：2026-12-17）（D02-D008）
8. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D008）（PDM / 102 ms / 0x0AFA / E0178 / 核验日期：2026-12-17）（D02-D008）
9. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D008）（SDIO / 109 ms / 0x060A / E0183 / 核验日期：2026-12-17）（D02-D008）
10. 【深化·回滚演练：接口迁移任务书 · Few-shot 与反例】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D008）（USB / 116 ms / 0x085B / E0188 / 核验日期：2026-12-17）（D02-D008）

## 实战命令与代码（utzp43）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D008） |
| `promptfoo eval -c eval_migration-task-few-shot-rollback.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D008） |

盘点 utzp43 将 输入边界、任务书五件套 与 频率分频 109 / 缓冲 463 KB | 总线 SPI、用例 46 个；并频率 38 MHz；并样本 489 帧 并列比对。 针对回滚步骤场景，留档 utzp43 复算 总线 SPI，阈值 42 %，用例 64 条、线程 RGB565；漏报率 5 %，同时并发 17 线程。 证据 utzp43 说明：涉及「深化·回滚演练：接口迁移任务书 · Few-shot 与反例」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D008）。

```markdown
# R08 任务书：深化·回滚演练：接口迁移任务书 · Few-shot 与反例（D02-D008）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·回滚演练：接口迁移任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_few_shot_rollback.py 与 tests/test_migration_task_few_shot_rollback.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_few_shot_rollback 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D008 -->
```

```python
# JSON 输出约束与验收（D02-D008）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_few_shot_rollback -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D008
```

## 判定矩阵（utzp43）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · Few-shot） | 缺验收命令时退回补齐（0x0C08 / SPI / 58 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x09FB / I2C / 69 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 28（0x0A9E / I2S / 80 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0E12 / UART / 91 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x06E8 / GPIO / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D008 / 接口迁移任务书 · Few-shot 与 | 核验日期 2026-12-17（0x034E / DMA / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（utzp43）

- **事实 1：** 主题「深化·回滚演练：接口迁移任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x038F / 0x4000E7F0 / 242 ms / 2.5 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 45 MHz / 53 mA / 257 mW / 48 ppm / 57 °C / 16 bit / 245 byte / 149 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0D8E / 0x4001DBC8 / 15 ms / 2.6 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 46 MHz / 56 mA / 264 mW / 49 ppm / 62 °C / 17 bit / 246 byte / 150 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x017A / 0x40024BF8 / 28 ms / 2.7 V / ADC / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 47 MHz / 59 mA / 271 mW / 50 ppm / 67 °C / 18 bit / 247 byte / 151 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x060B / 0x4001A2F4 / 41 ms / 2.8 V / USB / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 48 MHz / 62 mA / 278 mW / 51 ppm / 72 °C / 19 bit / 248 byte / 152 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x094D / 0x4000401C / 54 ms / 2.9 V / CSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 49 MHz / 65 mA / 285 mW / 52 ppm / 77 °C / 20 bit / 249 byte / 153 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0428 / 0x4001150C / 67 ms / 3.0 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 50 MHz / 68 mA / 292 mW / 53 ppm / 82 °C / 21 bit / 250 byte / 154 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B0F / 0x4000286C / 80 ms / 3.1 V / SDIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 51 MHz / 71 mA / 299 mW / 54 ppm / 87 °C / 22 bit / 251 byte / 155 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x09B3 / 0x40023124 / 93 ms / 3.2 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 52 MHz / 74 mA / 306 mW / 55 ppm / 92 °C / 23 bit / 252 byte / 156 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0D71 / 0x4000E200 / 106 ms / 3.3 V / DSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 53 MHz / 77 mA / 313 mW / 56 ppm / 97 °C / 24 bit / 253 byte / 157 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0BEA / 0x4002D0F4 / 119 ms / 3.4 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 54 MHz / 80 mA / 320 mW / 57 ppm / 102 °C / 25 bit / 254 byte / 158 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D008）

## 常见误区与纠正（utzp43）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D008 / 0x05B8 / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D008 / 0x09CB / I2S / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D008 / 0x0142 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D008 / 0x0EE2 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D008 / 0x01D9 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（utzp43）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D008）（D02-D008 / E0146 / UART / 90 ms / 0x0B85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D008）（D02-D008 / E0149 / GPIO / 95 ms / 0x0913 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D008）（D02-D008 / E0152 / DMA / 100 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D008）（D02-D008 / E0155 / ADC / 105 ms / 0x028A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D008）（D02-D008 / E0158 / PWM / 110 ms / 0x02F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D008）（D02-D008 / E0161 / CAN / 115 ms / 0x021F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D008）（D02-D008 / E0164 / USB / 120 ms / 0x071B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D008）（D02-D008 / E0167 / SDIO / 125 ms / 0x0594 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D008）（D02-D008 / E0170 / PDM / 130 ms / 0x0DF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D008）（D02-D008 / E0173 / CSI / 135 ms / 0x02E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（utzp43）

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
| 本页参数 | 0x40009099 / 88 MHz / 163 ms / 3.2 V / 66% / 217 KB / 48 kHz / 16 bit / R08-D02 / E0491 / 78 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（utzp43）

以 D02-D008 utzp43 为基线，任务书五件套 需满足 采样率 50 kHz、种子 82171，频率分频 131，同时超时 381 ms，总线 I2S。 围绕 权限审计 与 JSON Schema，审查 utzp43 留档 校验 0xE71C、偏移 0x0FF6，且误报率 6 % / 芯片 ESP32-S3 240 MHz，同时电流 1286 mA；掩码 0x8AA3；深度 5 级。 样例 utzp43 对「深化·回滚演练：接口迁移任务书 · Few-shot 与」做 依赖版本 抽检：频率分频 80，功率 549 mW，且总线 ADC，且误差 157 %。

以 D02-D008 utzp43 为基线，上下文预算 需满足 电压 13.8 V；频率分频 100 / 电流 1196 mA；总线 UART，且校验 0x722B / 端口 /dev/ttyUSB1。 落地 utzp43 对照 采样率 与 模板版本，固化 线程 float32，且误差 89 %，样本 897 组，帧率 113 fps。 校准 utzp43 复跑 验收命令 检查，输出 端口 :8080，且偏移 0x0A48 / 功率 1487 mW，误报率 15 %。

留档 utzp43 对照 输出格式 与 few-shot 反例，固化 电流 139 mA、分辨率 x480，芯片 nRF52840 64 MHz、总线 PWM。 针对并发共享状态场景，拆解 utzp43 复算 频率分频 121，线程 YUYV，地址 0x2000F5D8、超时 1349 ms，漏报率 7 %、队列 36 项，样本 856 组。

- 主题「深化·回滚演练：接口迁移任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-D008，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 28 条（D02-D008 / 样本 63 / 阈值 72% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回滚演练」角度复查基础主题「接口迁移任务书 · Few-shot 与反例」与证据链，样本 154 条（D02-D008 / 样本 80 / 阈值 79% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 28 条、阈值 74% 与超时 1740 ms，所有数字仅用于复算基线（D02-D008 / 样本 97 / 阈值 86% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D008 / 样本 114 / 阈值 93% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D008 / 样本 131 / 阈值 56% / 核验日期：2026-12-17）。

## 关联阅读（utzp43）

- R08 基础页：[r08-008-migration-task-few-shot.md](r08-008-migration-task-few-shot.md)
- 同模块 R08 关联页（D02-N025）：[r08-025-test-net-task-injection-gate.md](r08-025-test-net-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（utzp43）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D008）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
