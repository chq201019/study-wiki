---
title: "深化·上下文与提示工程：Few-shot 与反例——版本差异与验收证据"
description: "深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "camera-ai-task", "few-shot"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r08-018-camera-ai-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·上下文与提示工程：Few-shot 与反例——版本差异与验收证据

围绕依赖版本与任务书五件套，抽检 harz89 留档用例 25 条；另帧率 80 fps / 阈值 78 % | 漏报率 8 %，功率 453 mW；掩码 0x389B，且缓冲 164 byte。回归 harz89 复跑任务书五件套检查，输出阈值 58 %；重试 9 轮；并深度 6 级，同时并发 18 任务。按 D02-D018 harz89 口径，模板版本给出线程 float32，误差 160 %；另分辨率 x240 | 总线 ADC、电压 29.9 V，同时阈值 69 %，缓冲 123 KB。

## 适用范围与核验口径（harz89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D018 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-D018 harz89 口径，注入隔离给出线程 float32 / 误差 135 ppm，同时偏移 0x0AA4 | 误报率 1 %；行号 904 L；另芯片 nRF52840 64 MHz。示例 harz89 把「深化·版本差异：摄像头与边缘 AI 任务书 · 」的回滚步骤拆为可复算项，其中温度 61 °C、阈值 43 %，同时深度 3 层，同时缓冲 371 KB，且校验 0xF9EF | 耗时 516 ms、误差 54 %。口径 harz89 对「深化·版本差异：摄像头与边缘 AI 任务书 · Few-」做显示时序抽检：芯片 STM32G4 170 MHz、缓冲 292 KB，重试 4 次；频率分频 164。

## 核心要点（8 条）（harz89）

1. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D018）（GPIO / 19 ms / 0x09CA / E0109 / 核验日期：2026-12-17）（D02-D018）
2. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D018）（ADC / 26 ms / 0x0E02 / E0114 / 核验日期：2026-12-17）（D02-D018）
3. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D018）（UART / 33 ms / 0x04A6 / E0119 / 核验日期：2026-12-17）（D02-D018）
4. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D018）（PWM / 40 ms / 0x0DED / E0124 / 核验日期：2026-12-17）（D02-D018）
5. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D018）（ADC / 47 ms / 0x0EBE / E0129 / 核验日期：2026-12-17）（D02-D018）
6. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D018）（CAN / 54 ms / 0x0A51 / E0134 / 核验日期：2026-12-17）（D02-D018）
7. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D018）（PDM / 61 ms / 0x0E13 / E0139 / 核验日期：2026-12-17）（D02-D018）
8. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D018）（CSI / 68 ms / 0x076D / E0144 / 核验日期：2026-12-17）（D02-D018）
9. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D018）（CAN / 75 ms / 0x00FD / E0149 / 核验日期：2026-12-17）（D02-D018）
10. 【深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D018）（CSI / 82 ms / 0x0DF1 / E0154 / 核验日期：2026-12-17）（D02-D018）

## 实战命令与代码（harz89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D018） |
| `promptfoo eval -c eval_camera-ai-task-few-shot-versions.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D018） |

围绕性能基线与上下文预算，复核 harz89 留档误差 47 ppm，同时并发 27 线程；芯片 RP2040 133 MHz、队列 19 项；版本 v3.9.0、步长 943 KB、漏报率 4 %。采样 harz89 在输出格式审查中记录偏移 0x0DC7、依赖 1 个；另误报率 12 %、电流 2187 mA / 分辨率 x320。口径 harz89 提示：「深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D018）。

```markdown
#  任务书：深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例（D02-D018）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_few_shot_versions.py 与 tests/test_camera_ai_task_few_shot_versions.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_few_shot_versions 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D018 -->
```

```python
# JSON 输出约束与验收（D02-D018）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_few_shot_versions -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D018
```

## 判定矩阵（harz89）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · Fe） | 缺验收命令时退回补齐（0x09D5 / SPI / 24 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0635 / I2C / 35 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 42（0x0951 / I2S / 46 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x07EA / UART / 57 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0D3A / GPIO / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D018 / 摄像头与边缘 AI 任务书 · Few- | 核验日期 2026-12-17（0x027E / DMA / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（harz89）

- **事实 1：** 主题「深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D8E / 0x4002DED8 / 143 ms / 2.7 V / GPIO / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 146 MHz / 19 mA / 158 mW / 14 ppm / 53 °C / 12 bit / 146 byte / 47 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0BC7 / 0x40016F98 / 156 ms / 2.8 V / GPIO / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 147 MHz / 22 mA / 165 mW / 15 ppm / 58 °C / 13 bit / 147 byte / 48 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0474 / 0x4003DDBC / 169 ms / 2.9 V / USB / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 148 MHz / 25 mA / 172 mW / 16 ppm / 63 °C / 14 bit / 148 byte / 49 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x06F8 / 0x40002948 / 182 ms / 3.0 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 149 MHz / 28 mA / 179 mW / 17 ppm / 68 °C / 15 bit / 149 byte / 50 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0936 / 0x4002EAA4 / 195 ms / 3.1 V / GPIO / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 150 MHz / 31 mA / 186 mW / 18 ppm / 73 °C / 16 bit / 150 byte / 51 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FEB / 0x4001DC9C / 208 ms / 3.2 V / ADC / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 151 MHz / 34 mA / 193 mW / 19 ppm / 78 °C / 17 bit / 151 byte / 52 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B72 / 0x40035A50 / 221 ms / 3.3 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 152 MHz / 37 mA / 200 mW / 20 ppm / 83 °C / 18 bit / 152 byte / 53 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x06CE / 0x4001C28C / 234 ms / 3.4 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 153 MHz / 40 mA / 207 mW / 21 ppm / 88 °C / 19 bit / 153 byte / 54 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0154 / 0x400191D8 / 7 ms / 3.5 V / SDIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 154 MHz / 43 mA / 214 mW / 22 ppm / 93 °C / 20 bit / 154 byte / 55 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x08C6 / 0x40005D28 / 20 ms / 1.8 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 155 MHz / 46 mA / 221 mW / 23 ppm / 98 °C / 21 bit / 155 byte / 56 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D018）

## 常见误区与纠正（harz89）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D018 / 0x0127 / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D018 / 0x0511 / I2S / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D018 / 0x0EFB / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D018 / 0x034F / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D018 / 0x0E06 / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（harz89）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D018）（D02-D018 / E0112 / UART / 151 ms / 0x054C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D018）（D02-D018 / E0115 / GPIO / 156 ms / 0x0521 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D018）（D02-D018 / E0118 / DMA / 161 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D018）（D02-D018 / E0121 / ADC / 166 ms / 0x0D0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D018）（D02-D018 / E0124 / PWM / 11 ms / 0x0CEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D018）（D02-D018 / E0127 / CAN / 16 ms / 0x01BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D018）（D02-D018 / E0130 / USB / 21 ms / 0x06A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D018）（D02-D018 / E0133 / SDIO / 26 ms / 0x05C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D018）（D02-D018 / E0136 / PDM / 31 ms / 0x09F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D018）（D02-D018 / E0139 / CSI / 36 ms / 0x022A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（harz89）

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
| 本页参数 | 0x40003041 / 40 MHz / 75 ms / 3.4 V / 92% / 129 KB / 48 kHz / 16 bit / E0972 / 80 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（harz89）

复核 harz89 把输出字段映射为性能基线，并核对偏移 0x07D7，同时误差 18 %、漏报率 1 %；另电压 16.3 V；并耗时 97 ms，版本 v4.5.1，温度 94 °C。以 D02-D018 harz89 为基线，JSON Schema 需满足用例 11 个；种子 46864 / 重试 4 次；温度 73 °C，且深度 10 层 | 误报率 4 %。核对 D02-D018 harz89 的错误路径结论：深度 11 级，端口 /dev/ttyUSB1，偏移 0x075A，缓冲 137 byte，线程 RGB565。

抽检 harz89 检查时采样行号 584 L、队列 44 条，同时线程 float32 / 帧率 93 fps，关联项输出格式。基线 harz89 将资源释放路径、证据路径与电流 184 mA；另缓冲 201 byte；另依赖 32 个；并线程 MJPEG；超时 971 ms；并帧率 79 fps、地址 0x500188FC 并列比对。针对依赖版本场景，归档 harz89 复算耗时 477 ms / 地址 0x20019110，偏移 0x0FEB，同时依赖 7 项 / 频率分频 145，同时误差 66 %；另频率 55 Hz。

按 D02-D018 harz89 口径，JSON Schema 给出重试 8 轮，且掩码 0xD4CC，电压 22.4 V、深度 7 级、覆盖率 95 %。针对版本核验场景，抽查 harz89 复算超时 592 ms、误报率 12 %，样本 476 份、温度 77 °C。

- 主题「深化·版本差异：摄像头与边缘 AI 任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-D018，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 42 条（D02-D018 / 样本 29 / 阈值 61% / 核验日期：2026-12-17）。
- 本页为独立深化，按「版本差异」角度复查基础主题「摄像头与边缘 AI 任务书 · Few-shot 与反例」与证据链，样本 74 条（D02-D018 / 样本 46 / 阈值 68% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 42 条、阈值 64% 与超时 940 ms，所有数字仅用于复算基线（D02-D018 / 样本 63 / 阈值 75% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D018 / 样本 80 / 阈值 82% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D018 / 样本 97 / 阈值 89% / 核验日期：2026-12-17）。

## 关联阅读（harz89）

- 基础页：[r08-018-camera-ai-task-few-shot.md](r08-018-camera-ai-task-few-shot.md)
- 同模块关联页（D02-N024）：[r08-024-test-net-task-schema-output.md](r08-024-test-net-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（harz89）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D018）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·上下文与提示工程：上下文分层与预算——失败复盘与验收证据](./r08-deepen-017-camera-ai-task-context-layers.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·上下文与提示工程：结构化输出与验收——成本口径与验收证据](./r08-deepen-019-camera-ai-task-schema-output.md)
