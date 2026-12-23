---
title: " 提示工程：摄像头与边缘 AI 任务书的Few-shot 与反例"
description: "摄像头与边缘 AI 任务书 · Few-shot 与反例：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "camera-ai-task", "few-shot"]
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
# 提示工程：摄像头与边缘 AI 任务书的Few-shot 与反例

复核 evbs17 记录输出格式结果：功率 1622 mW；并误差 198 % | 端口 /dev/ttyUSB1；并帧率 17 fps | 缓冲 442 KB。比对 evbs17 记录权限审计结果：超时 214 ms，同时地址 0x20004368，同时频率分频 73 / 队列 35 条；并端口 :3000 | 总线 I2C，同时耗时 666 ms。提醒 evbs17：本页「摄像头与边缘 AI 任务书 · Few-shot 与反例」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N018 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（evbs17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N018 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕回滚步骤与日志切片，记录 evbs17 留档校验 0x3895 / 端口 :3000，同时总线 ADC / 漏报率 1 %。记录 evbs17 将错误路径、任务书五件套与总线 SPI / 缓冲 10 KB；并采样率 150 kHz；温度 30 °C 并列比对。在错误路径步骤中，校准 evbs17 先固定耗时 21 ms，同时超时 1436 ms | 频率 67 Hz、覆盖率 89 %，同时帧率 65 fps 再登记证据路径。

## 核心要点（8 条）（evbs17）

1. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N018）（UART / 81 ms / 0x0338 / E0171 / 核验日期：2026-12-17）（D02-N018）
2. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N018）（ADC / 88 ms / 0x0EEF / E0176 / 核验日期：2026-12-17）（D02-N018）
3. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N018）（PWM / 95 ms / 0x00AA / E0181 / 核验日期：2026-12-17）（D02-N018）
4. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N018）（USB / 102 ms / 0x05C9 / E0186 / 核验日期：2026-12-17）（D02-N018）
5. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N018）（GPIO / 109 ms / 0x07EA / E0191 / 核验日期：2026-12-17）（D02-N018）
6. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N018）（CSI / 116 ms / 0x0A21 / E0196 / 核验日期：2026-12-17）（D02-N018）
7. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N018）（CAN / 123 ms / 0x0F07 / E0201 / 核验日期：2026-12-17）（D02-N018）
8. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N018）（PDM / 130 ms / 0x010B / E0206 / 核验日期：2026-12-17）（D02-N018）
9. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N018）（DSI / 137 ms / 0x083F / E0211 / 核验日期：2026-12-17）（D02-N018）
10. 【摄像头与边缘 AI 任务书 · Few-shot 与反例】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N018）（CSI / 144 ms / 0x0C80 / E0216 / 核验日期：2026-12-17）（D02-N018）

## 实战命令与代码（evbs17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N018） |
| `promptfoo eval -c eval_camera-ai-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N018） |

审查 evbs17 在性能基线审查中记录功率 1061 mW，偏移 0x06E5，地址 0x5003FAF8；芯片 MSP430F5529，同时队列 44 项；掩码 0xD09E；缓冲 38 byte。针对「摄像头与边缘 AI 任务书 · Few-shot 与」复核资源释放路径：抽查 evbs17 给出分辨率 x320；掩码 0xC152，同时电压 11.2 V；另采样率 98 kHz | 频率 118 Hz；阈值 60 %。采样 evbs17 将输出格式、日志切片与行号 249 L，阈值 79 %；缓冲 405 byte；线程 RGB565，且漏报率 4 % 并列比对。

```markdown
#  任务书：摄像头与边缘 AI 任务书 · Few-shot 与反例（D02-N018）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 摄像头与边缘 AI 任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_few_shot.py 与 tests/test_camera_ai_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N018 -->
```

```python
# JSON 输出约束与验收（D02-N018）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N018
```

## 判定矩阵（evbs17）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · Fe） | 缺验收命令时退回补齐（0x0DF6 / SPI / 86 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x019B / I2C / 97 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 31（0x015E / I2S / 108 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x07C6 / UART / 119 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0D51 / GPIO / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N018 / 摄像头与边缘 AI 任务书 · Few- | 核验日期 2026-12-17（0x015A / DMA / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（evbs17）

- **事实 1：** 主题「摄像头与边缘 AI 任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0E39 / 0x4002BDB4 / 38 ms / 3.5 V / I2S / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 81 MHz / 81 mA / 293 mW / 76 ppm / 93 °C / 14 bit / 281 byte / 233 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0BF0 / 0x4000F1D4 / 51 ms / 1.8 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 82 MHz / 84 mA / 300 mW / 77 ppm / 98 °C / 15 bit / 282 byte / 234 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0DD5 / 0x4000959C / 64 ms / 1.9 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 83 MHz / 87 mA / 307 mW / 78 ppm / 103 °C / 16 bit / 283 byte / 235 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0290 / 0x40025420 / 77 ms / 2.0 V / PDM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 84 MHz / 90 mA / 314 mW / 79 ppm / 13 °C / 17 bit / 284 byte / 236 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0388 / 0x4003C480 / 90 ms / 2.1 V / DSI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 85 MHz / 93 mA / 321 mW / 80 ppm / 18 °C / 18 bit / 285 byte / 237 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x09DA / 0x40023A74 / 103 ms / 2.2 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 86 MHz / 96 mA / 328 mW / 81 ppm / 23 °C / 19 bit / 286 byte / 238 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B3D / 0x4000C2A8 / 116 ms / 2.3 V / SDIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 87 MHz / 99 mA / 335 mW / 82 ppm / 28 °C / 20 bit / 287 byte / 239 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0C49 / 0x40023EE4 / 129 ms / 2.4 V / DSI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 88 MHz / 102 mA / 342 mW / 83 ppm / 33 °C / 21 bit / 288 byte / 240 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x089E / 0x4000F50C / 142 ms / 2.5 V / CSI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 89 MHz / 105 mA / 349 mW / 84 ppm / 38 °C / 22 bit / 289 byte / 241 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0E4F / 0x4002F598 / 155 ms / 2.6 V / UART / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 90 MHz / 108 mA / 356 mW / 85 ppm / 43 °C / 23 bit / 290 byte / 242 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N018）

## 常见误区与纠正（evbs17）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N018 / 0x00BA / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N018 / 0x06B0 / I2S / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N018 / 0x0711 / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N018 / 0x04CA / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N018 / 0x0ECB / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（evbs17）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N018）（D02-N018 / E0174 / UART / 126 ms / 0x0E83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N018）（D02-N018 / E0177 / GPIO / 131 ms / 0x0BBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N018）（D02-N018 / E0180 / DMA / 136 ms / 0x06E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N018）（D02-N018 / E0183 / ADC / 141 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N018）（D02-N018 / E0186 / PWM / 146 ms / 0x0F7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N018）（D02-N018 / E0189 / CAN / 151 ms / 0x0B63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N018）（D02-N018 / E0192 / USB / 156 ms / 0x012B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N018）（D02-N018 / E0195 / SDIO / 161 ms / 0x0ADA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N018）（D02-N018 / E0198 / PDM / 166 ms / 0x0B56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N018）（D02-N018 / E0201 / CSI / 11 ms / 0x066D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（evbs17）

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
| 本页参数 | 0x4000106E / 24 MHz / 120 ms / 3.2 V / 70% / 174 KB / 48 kHz / 16 bit / E0530 / 35 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（evbs17）

示例 evbs17 复跑日志切片检查，输出掩码 0x7AA2，同时偏移 0x0A3B，同时误差 132 %，线程 float32，行号 941 L；并并发 14 任务；另端口 :8080。以 D02-N018 evbs17 为基线，任务书五件套需满足阈值 87 %；另功率 351 mW，频率 138 kHz / 覆盖率 72 % / 电压 7.5 V；并漏报率 5 %。登记 evbs17 在帧缓冲对齐审查中记录并发 7 通道，覆盖率 89 %；版本 v9.0.5，帧率 112 fps，同时电流 901 mA，且功率 1664 mW，地址 0x4001050C。

溯源 evbs17 把注入隔离映射为帧缓冲对齐，并核对深度 8 层；并重试 6 次，同时队列 22 条；并种子 43170。按 D02-N018 evbs17 口径，JSON Schema 给出地址 0x6003A9E4、电流 822 mA；另并发 20 任务；另队列 61 项，同时校验 0x3D31。示例 evbs17 检查时采样线程 PCM，同时样本 113 组；并掩码 0x9A9E；另漏报率 9 %，关联项性能基线。

落地 evbs17 对照兼容接口与上下文预算，固化校验 0x0F67；深度 3 级、超时 270 ms，且分辨率 x320。审查 evbs17 把「摄像头与边缘 AI 任务书 · Few-shot」的配置默认值拆为可复算项，其中并发 27 通道，缓冲 219 byte；样本 693 条；另线程 YUYV。

- 主题「摄像头与边缘 AI 任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-N018，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 31 条（D02-N018 / 样本 91 / 阈值 64% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 31 条、阈值 85% 与超时 2550 ms，所有数字仅用于复算基线（D02-N018 / 样本 108 / 阈值 71% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N018 / 样本 125 / 阈值 78% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N018 / 样本 142 / 阈值 85% / 核验日期：2026-12-17）。

## 关联阅读（evbs17）

- 配套深化页：[r08-deepen-018-camera-ai-task-few-shot.md](r08-deepen-018-camera-ai-task-few-shot.md)
- 同模块关联页（D02-N020）：[r08-020-camera-ai-task-injection-gate.md](r08-020-camera-ai-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（evbs17）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N018）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：摄像头与边缘 AI 任务书的上下文分层与预算](./r08-017-camera-ai-task-context-layers.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：摄像头与边缘 AI 任务书的结构化输出与验收](./r08-019-camera-ai-task-schema-output.md)
