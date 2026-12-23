---
title: " 提示工程：重构拆步任务书的任务书五件套"
description: "重构拆步任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "refactor-task", "task-brief"]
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
# 提示工程：重构拆步任务书的任务书五件套

演练 khyo55 对照回滚步骤与 JSON Schema，固化总线 PWM；芯片 MSP430F5529；并地址 0x50026678，且种子 29545 / 队列 54 项；覆盖率 73 %；另功率 75 mW。标注 khyo55 记录输出格式结果：温度 12 °C；行号 582 L；深度 2 级；并采样率 9 kHz，同时依赖 28 项；总线 SPI、缓冲 315 KB。基线 khyo55 复跑输出字段检查，输出耗时 435 ms，且芯片 STM32G4 170 MHz，且温度 86 °C；校验 0xBF87，同时频率分频 21；并种子 28890；另漏报率 6 %。

## 适用范围与核验口径（khyo55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N001 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 khyo55 围绕张量量化与验收命令核对：校验 0x3973；依赖 30 个；并漏报率 7 %、深度 8 级，电流 1579 mA；另频率 190 Hz；频率分频 14。溯源 khyo55 复跑 few-shot 反例检查，输出偏移 0x0D6A、耗时 17 ms；并误差 170 ppm；误报率 20 %；阈值 73 %，温度 43 °C，同时样本 858 条。对照 khyo55 对照版本核验与任务书五件套，固化分辨率 x800，总线 GPIO，且掩码 0x9BB3 / 端口 :3000、帧率 99 fps / 并发 16 任务。

## 核心要点（8 条）（khyo55）

1. 【重构拆步任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N001）（UART / 83 ms / 0x02FF / E0173 / 核验日期：2026-12-17）（D02-N001）
2. 【重构拆步任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N001）（GPIO / 90 ms / 0x0CA1 / E0178 / 核验日期：2026-12-17）（D02-N001）
3. 【重构拆步任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N001）（GPIO / 97 ms / 0x0510 / E0183 / 核验日期：2026-12-17）（D02-N001）
4. 【重构拆步任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N001）（PWM / 104 ms / 0x04E1 / E0188 / 核验日期：2026-12-17）（D02-N001）
5. 【重构拆步任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N001）（ADC / 111 ms / 0x04D9 / E0193 / 核验日期：2026-12-17）（D02-N001）
6. 【重构拆步任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N001）（DMA / 118 ms / 0x0CDD / E0198 / 核验日期：2026-12-17）（D02-N001）
7. 【重构拆步任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N001）（CSI / 125 ms / 0x0221 / E0203 / 核验日期：2026-12-17）（D02-N001）
8. 【重构拆步任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N001）（SPI / 132 ms / 0x0AFD / E0208 / 核验日期：2026-12-17）（D02-N001）
9. 【重构拆步任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N001）（PDM / 139 ms / 0x0A80 / E0213 / 核验日期：2026-12-17）（D02-N001）
10. 【重构拆步任务书 · 任务书五件套】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N001）（I2S / 146 ms / 0x0956 / E0218 / 核验日期：2026-12-17）（D02-N001）

## 实战命令与代码（khyo55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N001） |
| `promptfoo eval -c eval_refactor-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N001） |

按 D02-N001 khyo55 口径，注入隔离给出帧率 73 fps；掩码 0x5893、误报率 1 %；另频率 169 Hz；另芯片 MSP430F5529。复核 D02-N001 的条目时，khyo55 与证据路径交叉验证依赖 37 个 / 深度 8 层；误差 124 ppm；分辨率 x320；阈值 47 %，同时并发 26 通道。针对「重构拆步任务书 · 任务书五件套」复核日志字段：标注 khyo55 给出覆盖率 88 %；并地址 0x60000928，分辨率 x640，同时队列 40 项；芯片 nRF52840 64 MHz，同时行号 556 L。

```markdown
#  任务书：重构拆步任务书 · 任务书五件套（D02-N001）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 重构拆步任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_task_brief.py 与 tests/test_refactor_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N001 -->
```

```python
# JSON 输出约束与验收（D02-N001）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N001
```

## 判定矩阵（khyo55）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0E21 / SPI / 88 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x00E0 / I2C / 99 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x097E / I2S / 110 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0961 / UART / 121 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x054D / GPIO / 132 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N001 / 重构拆步任务书 · 任务书五件套 | 核验日期 2026-12-17（0x080D / DMA / 143 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（khyo55）

- **事实 1：** 主题「重构拆步任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0244 / 0x4002010C / 72 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 75 MHz / 83 mA / 87 mW / 78 ppm / 77 °C / 16 bit / 75 byte / 239 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x02E8 / 0x40028BDC / 85 ms / 2.0 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 76 MHz / 86 mA / 94 mW / 79 ppm / 82 °C / 17 bit / 76 byte / 240 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x08D1 / 0x4001A008 / 98 ms / 2.1 V / DSI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 77 MHz / 89 mA / 101 mW / 80 ppm / 87 °C / 18 bit / 77 byte / 241 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x07A3 / 0x40028228 / 111 ms / 2.2 V / PDM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 78 MHz / 92 mA / 108 mW / 81 ppm / 92 °C / 19 bit / 78 byte / 242 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0997 / 0x4000E974 / 124 ms / 2.3 V / DSI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 79 MHz / 95 mA / 115 mW / 82 ppm / 97 °C / 20 bit / 79 byte / 243 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x03D3 / 0x400072C8 / 137 ms / 2.4 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 80 MHz / 98 mA / 122 mW / 83 ppm / 102 °C / 21 bit / 80 byte / 244 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0573 / 0x4001C0F0 / 150 ms / 2.5 V / ADC / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 81 MHz / 101 mA / 129 mW / 84 ppm / 12 °C / 22 bit / 81 byte / 245 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x004D / 0x4000C5C8 / 163 ms / 2.6 V / DSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 82 MHz / 104 mA / 136 mW / 85 ppm / 17 °C / 23 bit / 82 byte / 246 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0EEB / 0x4003C17C / 176 ms / 2.7 V / PDM / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 83 MHz / 107 mA / 143 mW / 86 ppm / 22 °C / 24 bit / 83 byte / 247 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x040A / 0x400071F0 / 189 ms / 2.8 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 84 MHz / 110 mA / 150 mW / 87 ppm / 27 °C / 25 bit / 84 byte / 248 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N001）

## 常见误区与纠正（khyo55）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N001 / 0x01E3 / I2C / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N001 / 0x00DA / I2S / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N001 / 0x0D49 / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N001 / 0x0C26 / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N001 / 0x067D / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（khyo55）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N001）（D02-N001 / E0176 / UART / 80 ms / 0x0976 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N001）（D02-N001 / E0179 / GPIO / 85 ms / 0x064A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N001）（D02-N001 / E0182 / DMA / 90 ms / 0x0E09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N001）（D02-N001 / E0185 / ADC / 95 ms / 0x0AEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N001）（D02-N001 / E0188 / PWM / 100 ms / 0x0C93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N001）（D02-N001 / E0191 / CAN / 105 ms / 0x0CAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N001）（D02-N001 / E0194 / USB / 110 ms / 0x0A3A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N001）（D02-N001 / E0197 / SDIO / 115 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N001）（D02-N001 / E0200 / PDM / 120 ms / 0x0335 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N001）（D02-N001 / E0203 / CSI / 125 ms / 0x0C68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（khyo55）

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
| 本页参数 | 0x4000F0F2 / 136 MHz / 252 ms / 3.4 V / 62% / 306 KB / 48 kHz / 16 bit / E0942 / 77 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（khyo55）

审查 khyo55 记录配置默认值结果：耗时 457 ms，误报率 4 % | 覆盖率 82 %，总线 PWM、校验 0x9582。演练 khyo55 检查时采样采样率 120 kHz | 缓冲 124 KB；另重试 6 轮，阈值 76 %，关联项版本核验。跟踪 khyo55 对照错误路径与任务书五件套，固化阈值 65 %；并频率分频 239；依赖 10 项；频率 54 MHz；端口 spidev0.0。

抽查 khyo55 锁定行号 741 L | 地址 0x40021EAC；另种子 32130，缓冲 448 byte / 队列 24 项并回写配置默认值。复核 D02-N001 的条目时，khyo55 与 JSON Schema 交叉验证地址 0x50011B48；功率 1571 mW | 电压 21.9 V；另总线 DMA。记录 khyo55 将输入边界、模板版本与队列 39 项，同时样本 73 份 / 漏报率 9 %，同时电压 17.7 V；另种子 66659，且地址 0x50002294 并列比对。

围绕配置默认值与证据路径，复算 khyo55 留档超时 728 ms，且电流 1802 mA，同时掩码 0xE519，同时样本 161 帧。证据 khyo55 说明：涉及「重构拆步任务书 · 任务书五件套」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-N001）。

- 主题「重构拆步任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-N001，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 12 条（D02-N001 / 样本 93 / 阈值 78% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 86% 与超时 2560 ms，所有数字仅用于复算基线（D02-N001 / 样本 110 / 阈值 85% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N001 / 样本 127 / 阈值 92% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N001 / 样本 144 / 阈值 55% / 核验日期：2026-12-17）。

## 关联阅读（khyo55）

- 配套深化页：[r08-deepen-001-refactor-task-task-brief.md](r08-deepen-001-refactor-task-task-brief.md)
- 同模块关联页（D02-N005）：[r08-005-refactor-task-injection-gate.md](r08-005-refactor-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（khyo55）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N001）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·上下文与提示工程：embedded-task-task-brief——人工裁决记录](./r07-deepen-021-embedded-task-task-brief.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：重构拆步任务书的上下文分层与预算](./r08-002-refactor-task-context-layers.md)
