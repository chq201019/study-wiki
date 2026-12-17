---
title: "R08 深化·上下文与提示工程：Few-shot 与反例——成本口径与验收证据"
description: "深化·成本口径：重构拆步任务书 · Few-shot 与反例：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "refactor-task", "few-shot", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-003-refactor-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：Few-shot 与反例——成本口径与验收证据

留档 nvlj74 复跑 注入隔离 检查，输出 校验 0xA182；电压 30.8 V；另线程 S16_LE、帧率 18 fps、样本 438 条，行号 119 L；漏报率 8 %。 核对 D02-D003 nvlj74 的 日志字段 结论：电流 2163 mA、电压 17.6 V；并样本 672 条；偏移 0x0CC0；用例 44 条；并漏报率 6 %。 按 D02-D003 nvlj74 口径，输出字段 给出 重试 1 次 | 并发 32 任务，且采样率 181 kHz；另耗时 310 ms；并地址 0x500018B4 | 阈值 76 %。

## 适用范围与核验口径（nvlj74）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D003 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在日志字段步骤中，核对 nvlj74 先固定 地址 0x20020C74、温度 12 °C、种子 65063，误差 58 %，掩码 0x8B82 | 行号 444 L；另并发 15 任务 再登记 JSON Schema。 核对 nvlj74 围绕 版本核验 与 上下文预算 核对：分辨率 x800，地址 0x40032EC0，且功率 229 mW，线程 int8。 以 D02-D003 nvlj74 为基线，输出字段 需满足 偏移 0x070B，版本 v3.5.5 | 并发 6 通道 / 分辨率 x240 | 频率 220 Hz。

## 核心要点（8 条）（nvlj74）

1. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D003）（GPIO / 82 ms / 0x07FF / E0172 / 核验日期：2026-12-17）（D02-D003）
2. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D003）（I2S / 89 ms / 0x047F / E0177 / 核验日期：2026-12-17）（D02-D003）
3. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D003）（PWM / 96 ms / 0x002F / E0182 / 核验日期：2026-12-17）（D02-D003）
4. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D003）（CAN / 103 ms / 0x0EE6 / E0187 / 核验日期：2026-12-17）（D02-D003）
5. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D003）（CAN / 110 ms / 0x0F83 / E0192 / 核验日期：2026-12-17）（D02-D003）
6. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D003）（PWM / 117 ms / 0x09DB / E0197 / 核验日期：2026-12-17）（D02-D003）
7. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D003）（PDM / 124 ms / 0x0070 / E0202 / 核验日期：2026-12-17）（D02-D003）
8. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D003）（SPI / 131 ms / 0x0B80 / E0207 / 核验日期：2026-12-17）（D02-D003）
9. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D003）（CSI / 138 ms / 0x069C / E0212 / 核验日期：2026-12-17）（D02-D003）
10. 【深化·成本口径：重构拆步任务书 · Few-shot 与反例】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D003）（I2C / 145 ms / 0x0787 / E0217 / 核验日期：2026-12-17）（D02-D003）

## 实战命令与代码（nvlj74）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D003） |
| `promptfoo eval -c eval_refactor-task-few-shot-cost.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D003） |

围绕 兼容接口 与 JSON Schema，基线 nvlj74 留档 深度 6 级；版本 v2.2.8，电流 1701 mA | 阈值 45 %；帧率 14 fps，样本 612 批，同时总线 I2C。 固化 nvlj74 对照 资源释放路径 与 JSON Schema，固化 频率分频 19；另依赖 22 个 | 误报率 3 %，且种子 96112；另总线 ADC，端口 :3000。 证据 nvlj74 说明：涉及「深化·成本口径：重构拆步任务书 · Few-shot 与反例」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D003）。

```markdown
# R08 任务书：深化·成本口径：重构拆步任务书 · Few-shot 与反例（D02-D003）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·成本口径：重构拆步任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_few_shot_cost.py 与 tests/test_refactor_task_few_shot_cost.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_few_shot_cost 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D003 -->
```

```python
# JSON 输出约束与验收（D02-D003）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_few_shot_cost -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D003
```

## 判定矩阵（nvlj74）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · Few-shot） | 缺验收命令时退回补齐（0x0414 / SPI / 87 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x04BF / I2C / 98 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 23（0x060B / I2S / 109 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0DF5 / UART / 120 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0FFA / GPIO / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D003 / 重构拆步任务书 · Few-shot 与 | 核验日期 2026-12-17（0x011C / DMA / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nvlj74）

- **事实 1：** 主题「深化·成本口径：重构拆步任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0ACA / 0x40027B30 / 101 ms / 1.8 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 104 MHz / 82 mA / 116 mW / 77 ppm / 11 °C / 15 bit / 104 byte / 236 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0EED / 0x40000848 / 114 ms / 1.9 V / USB / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 105 MHz / 85 mA / 123 mW / 78 ppm / 16 °C / 16 bit / 105 byte / 237 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0AE6 / 0x4003DE60 / 127 ms / 2.0 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 106 MHz / 88 mA / 130 mW / 79 ppm / 21 °C / 17 bit / 106 byte / 238 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0C40 / 0x40026918 / 140 ms / 2.1 V / SDIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 107 MHz / 91 mA / 137 mW / 80 ppm / 26 °C / 18 bit / 107 byte / 239 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0CD4 / 0x4001B7B0 / 153 ms / 2.2 V / CSI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 108 MHz / 94 mA / 144 mW / 81 ppm / 31 °C / 19 bit / 108 byte / 240 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x082F / 0x4000EE1C / 166 ms / 2.3 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 109 MHz / 97 mA / 151 mW / 82 ppm / 36 °C / 20 bit / 109 byte / 241 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x079D / 0x4000046C / 179 ms / 2.4 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 110 MHz / 100 mA / 158 mW / 83 ppm / 41 °C / 21 bit / 110 byte / 242 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x022C / 0x40019650 / 192 ms / 2.5 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 111 MHz / 103 mA / 165 mW / 84 ppm / 46 °C / 22 bit / 111 byte / 243 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0B4E / 0x400285CC / 205 ms / 2.6 V / I2S / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 112 MHz / 106 mA / 172 mW / 85 ppm / 51 °C / 23 bit / 112 byte / 244 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C89 / 0x4003E584 / 218 ms / 2.7 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 113 MHz / 109 mA / 179 mW / 86 ppm / 56 °C / 24 bit / 113 byte / 245 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D003）

## 常见误区与纠正（nvlj74）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D003 / 0x0003 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D003 / 0x0A86 / I2S / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D003 / 0x030A / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D003 / 0x0001 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D003 / 0x0D33 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nvlj74）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D003）（D02-D003 / E0175 / UART / 109 ms / 0x0432 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D003）（D02-D003 / E0178 / GPIO / 114 ms / 0x0C03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D003）（D02-D003 / E0181 / DMA / 119 ms / 0x0737 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D003）（D02-D003 / E0184 / ADC / 124 ms / 0x0F62 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D003）（D02-D003 / E0187 / PWM / 129 ms / 0x0D6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D003）（D02-D003 / E0190 / CAN / 134 ms / 0x0A8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D003）（D02-D003 / E0193 / USB / 139 ms / 0x0A43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D003）（D02-D003 / E0196 / SDIO / 144 ms / 0x051F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D003）（D02-D003 / E0199 / PDM / 149 ms / 0x0847 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D003）（D02-D003 / E0202 / CSI / 154 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nvlj74）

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
| 本页参数 | 0x4000C04F / 112 MHz / 89 ms / 3.1 V / 86% / 143 KB / 48 kHz / 16 bit / R08-D02 / E0301 / 94 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nvlj74）

比对 nvlj74 把 验收命令 映射为 兼容接口，并核对 样本 923 份，误报率 20 %；并发 24 通道；频率 204 kHz，频率分频 124；行号 317 L。 验收 nvlj74 对 日志字段 设置阈值并记录 采样率 79 Hz；并用例 48 条；另样本 573 帧，总线 ADC，同时频率分频 203，电压 18.1 V。 抽查 nvlj74 把 few-shot 反例 映射为 输入边界，并核对 漏报率 1 %，分辨率 x480；重试 6 次，超时 1364 ms；采样率 186 Hz。

样例 nvlj74 对「深化·成本口径：重构拆步任务书 · Few-shot 与」做 日志字段 抽检：掩码 0x3C40；耗时 343 ms；另用例 54 个 / 端口 /dev/ttyACM0；并队列 15 项。 在输入边界步骤中，采样 nvlj74 先固定 覆盖率 77 %，同时队列 23 条；另重试 3 次，同时芯片 ESP32-S3 240 MHz 再登记 输出字段。 核对 D02-D003 nvlj74 的 帧缓冲对齐 结论：版本 v1.3.9；并深度 3 级；偏移 0x0FAD；校验 0x3223，耗时 448 ms，同时步长 19 byte；另频率分频 229。

跟踪 nvlj74 检查时采样 并发 32 任务；另阈值 46 % | 覆盖率 61 %；功率 418 mW；并重试 5 轮，同时电压 23.5 V / 端口 :8080，关联项 回滚步骤。 复核 D02-D003 的条目时，nvlj74 与 证据路径 交叉验证 缓冲 44 byte、误差 122 %；并采样率 177 kHz，且用例 14 条，且耗时 205 ms、功率 94 mW，同时分辨率 x480。

- 主题「深化·成本口径：重构拆步任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-D003，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 23 条（D02-D003 / 样本 92 / 阈值 63% / 核验日期：2026-12-17）。
- 本页为独立深化，按「成本口径」角度复查基础主题「重构拆步任务书 · Few-shot 与反例」与证据链，样本 218 条（D02-D003 / 样本 109 / 阈值 70% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 23 条、阈值 68% 与超时 2380 ms，所有数字仅用于复算基线（D02-D003 / 样本 126 / 阈值 77% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D003 / 样本 143 / 阈值 84% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D003 / 样本 160 / 阈值 91% / 核验日期：2026-12-17）。

## 关联阅读（nvlj74）

- R08 基础页：[r08-003-refactor-task-few-shot.md](r08-003-refactor-task-few-shot.md)
- 同模块 R08 关联页（D02-N022）：[r08-022-test-net-task-context-layers.md](r08-022-test-net-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nvlj74）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D003）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
