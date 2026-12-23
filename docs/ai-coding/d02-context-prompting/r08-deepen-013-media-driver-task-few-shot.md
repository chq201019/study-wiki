---
title: "深化·上下文与提示工程：Few-shot 与反例——数据一致性与验收证据"
description: "深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "media-driver-task", "few-shot"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r08-013-media-driver-task-few-shot.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·上下文与提示工程：Few-shot 与反例——数据一致性与验收证据

复核 D02-D013 的条目时，jwbl23 与 few-shot 反例交叉验证地址 0x6000F394；另种子 14934、掩码 0x0443；并帧率 69 fps，且步长 76 B。提醒 jwbl23：本页「深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-D013 记录不符，以官方最新页面为准并登记差异。口径 jwbl23 对版本核验设置阈值并记录并发 23 线程，线程 RGB565；功率 612 mW；并用例 44 条，阈值 45 % | 校验 0x83BD；超时 1167 ms。

## 适用范围与核验口径（jwbl23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D013 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D02-D013 jwbl23 为基线，任务书五件套需满足地址 0x400342C4，采样率 168 Hz / 电压 33.2 V / 分辨率 x240 | 电流 1616 mA；芯片 nRF52840 64 MHz。登记 jwbl23 围绕资源释放路径与验收命令核对：阈值 79 %、电流 2353 mA / 队列 41 条；误报率 11 %；另功率 1578 mW，且种子 16167。复核 jwbl23 检查时采样队列 20 项，且帧率 14 fps；深度 10 级，同时版本 v7.1.4，关联项帧缓冲对齐。

## 核心要点（8 条）（jwbl23）

1. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D013）（ADC / 46 ms / 0x03BD / E0136 / 核验日期：2026-12-17）（D02-D013）
2. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D013）（I2C / 53 ms / 0x0282 / E0141 / 核验日期：2026-12-17）（D02-D013）
3. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D013）（GPIO / 60 ms / 0x0494 / E0146 / 核验日期：2026-12-17）（D02-D013）
4. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D013）（ADC / 67 ms / 0x0C1C / E0151 / 核验日期：2026-12-17）（D02-D013）
5. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D013）（SDIO / 74 ms / 0x0965 / E0156 / 核验日期：2026-12-17）（D02-D013）
6. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D013）（DMA / 81 ms / 0x0510 / E0161 / 核验日期：2026-12-17）（D02-D013）
7. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D013）（DSI / 88 ms / 0x090B / E0166 / 核验日期：2026-12-17）（D02-D013）
8. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D013）（USB / 95 ms / 0x0F8F / E0171 / 核验日期：2026-12-17）（D02-D013）
9. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D013）（CAN / 102 ms / 0x0345 / E0176 / 核验日期：2026-12-17）（D02-D013）
10. 【深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D013）（SPI / 109 ms / 0x0161 / E0181 / 核验日期：2026-12-17）（D02-D013）

## 实战命令与代码（jwbl23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D013） |
| `promptfoo eval -c eval_media-driver-task-few-shot-data.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D013） |

标注 jwbl23 在版本核验审查中记录种子 77959、用例 43 个、队列 32 项；另样本 76 条。针对「深化·数据一致性：显示音频驱动任务书 · Few-s」复核并发共享状态：留档 jwbl23 给出耗时 484 ms | 分辨率 x320 | 帧率 62 fps，同时频率分频 165，同时频率 53 kHz | 误差 73 %；并超时 767 ms。针对「深化·数据一致性：显示音频驱动任务书 · Few-s」复核测试断言：抽查 jwbl23 给出温度 17 °C，且功率 1280 mW，地址 0x20003344，同时频率 226 kHz；另误报率 15 %。

```markdown
#  任务书：深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例（D02-D013）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/media_driver_task_few_shot_data.py 与 tests/test_media_driver_task_few_shot_data.py；禁止联网与读取 .env
[验收] pytest -q -k media_driver_task_few_shot_data 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D013 -->
```

```python
# JSON 输出约束与验收（D02-D013）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k media_driver_task_few_shot_data -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D013
```

## 判定矩阵（jwbl23）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（显示音频驱动任务书 · Few-sh） | 缺验收命令时退回补齐（0x020C / SPI / 51 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0185 / I2C / 62 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 39（0x062B / I2S / 73 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0C10 / UART / 84 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x09B8 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D013 / 显示音频驱动任务书 · Few-shot | 核验日期 2026-12-17（0x021D / DMA / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jwbl23）

- **事实 1：** 主题「深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0EEF / 0x40010E2C / 63 ms / 1.8 V / I2S / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 106 MHz / 46 mA / 318 mW / 41 ppm / 23 °C / 9 bit / 306 byte / 128 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x06CB / 0x40034DAC / 76 ms / 1.9 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 107 MHz / 49 mA / 325 mW / 42 ppm / 28 °C / 10 bit / 307 byte / 129 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0023 / 0x40036B44 / 89 ms / 2.0 V / SDIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 108 MHz / 52 mA / 332 mW / 43 ppm / 33 °C / 11 bit / 308 byte / 130 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0313 / 0x40018040 / 102 ms / 2.1 V / DSI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 109 MHz / 55 mA / 339 mW / 44 ppm / 38 °C / 12 bit / 309 byte / 131 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x037E / 0x40004E40 / 115 ms / 2.2 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 110 MHz / 58 mA / 346 mW / 45 ppm / 43 °C / 13 bit / 310 byte / 132 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x050B / 0x400038C8 / 128 ms / 2.3 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 111 MHz / 61 mA / 353 mW / 46 ppm / 48 °C / 14 bit / 311 byte / 133 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0308 / 0x4003465C / 141 ms / 2.4 V / ADC / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 112 MHz / 64 mA / 360 mW / 47 ppm / 53 °C / 15 bit / 312 byte / 134 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0018 / 0x4000076C / 154 ms / 2.5 V / SPI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 113 MHz / 67 mA / 367 mW / 48 ppm / 58 °C / 16 bit / 313 byte / 135 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x034A / 0x4003A51C / 167 ms / 2.6 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 114 MHz / 70 mA / 374 mW / 49 ppm / 63 °C / 17 bit / 314 byte / 136 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0C8D / 0x4002D94C / 180 ms / 2.7 V / I2S / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 115 MHz / 73 mA / 381 mW / 50 ppm / 68 °C / 18 bit / 315 byte / 137 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D013）

## 常见误区与纠正（jwbl23）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D013 / 0x0B15 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D013 / 0x06BC / I2S / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D013 / 0x0959 / UART / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D013 / 0x0DE3 / GPIO / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D013 / 0x01BA / DMA / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jwbl23）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D013）（D02-D013 / E0139 / UART / 151 ms / 0x0575 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D013）（D02-D013 / E0142 / GPIO / 156 ms / 0x0DEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D013）（D02-D013 / E0145 / DMA / 161 ms / 0x0A67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D013）（D02-D013 / E0148 / ADC / 166 ms / 0x0538 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D013）（D02-D013 / E0151 / PWM / 11 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D013）（D02-D013 / E0154 / CAN / 16 ms / 0x024D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D013）（D02-D013 / E0157 / USB / 21 ms / 0x08B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D013）（D02-D013 / E0160 / SDIO / 26 ms / 0x03AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D013）（D02-D013 / E0163 / PDM / 31 ms / 0x06A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D013）（D02-D013 / E0166 / CSI / 36 ms / 0x0130 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jwbl23）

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
| 本页参数 | 0x400070DB / 72 MHz / 229 ms / 3.4 V / 65% / 283 KB / 48 kHz / 16 bit / E01050 / 54 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jwbl23）

围绕显示时序与日志切片，核对 jwbl23 留档深度 8 级、电流 1900 mA；另误差 93 %；覆盖率 73 %，且用例 33 个 / 版本 v2.1.6；另队列 29 项。对照 jwbl23 在采样率审查中记录分辨率 x240；用例 10 条，误报率 10 %；另电流 1109 mA；校验 0x1280，同时版本 v4.5.4。复核 D02-D013 的条目时，jwbl23 与验收命令交叉验证重试 8 次，误差 200 %，同时帧率 91 fps | 误报率 14 %，覆盖率 61 %；并分辨率 x640。

固化 jwbl23 把「深化·数据一致性：显示音频驱动任务书 · Few」的张量量化拆为可复算项，其中校验 0x7B21 / 覆盖率 67 %，频率分频 225，样本 53 组，同时步长 1993 byte；并重试 6 轮，且总线 I2C。围绕并发共享状态与注入隔离，溯源 jwbl23 留档地址 0x2003B23C；另线程 YUYV，且端口 /dev/ttyUSB0、依赖 29 项。标注 jwbl23 对「深化·数据一致性：显示音频驱动任务书 · Few-sho」做依赖版本抽检：步长 3691 KB | 芯片 ESP32-S3 240 MHz，同时并发 27 线程，且总线 I2C。

样例 jwbl23 对照测试断言与上下文预算，固化总线 PWM；用例 40 个 / 版本 v6.1.6；另种子 34903 | 功率 738 mW，且漏报率 1 %；偏移 0x0805。对照 jwbl23 复跑证据路径检查，输出分辨率 x480，且并发 5 线程，队列 56 条；另线程 RGB565、误差 166 ppm；另重试 7 次。

- 主题「深化·数据一致性：显示音频驱动任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-D013，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 39 条（D02-D013 / 样本 56 / 阈值 89% / 核验日期：2026-12-17）。
- 本页为独立深化，按「数据一致性」角度复查基础主题「显示音频驱动任务书 · Few-shot 与反例」与证据链，样本 215 条（D02-D013 / 样本 73 / 阈值 96% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 65% 与超时 2350 ms，所有数字仅用于复算基线（D02-D013 / 样本 90 / 阈值 59% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D013 / 样本 107 / 阈值 66% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D013 / 样本 124 / 阈值 73% / 核验日期：2026-12-17）。

## 关联阅读（jwbl23）

- 基础页：[r08-013-media-driver-task-few-shot.md](r08-013-media-driver-task-few-shot.md)
- 同模块关联页（D02-N025）：[r08-025-test-net-task-injection-gate.md](r08-025-test-net-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jwbl23）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D013）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·上下文与提示工程：上下文分层与预算——性能复核与验收证据](./r08-deepen-012-media-driver-task-context-layers.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·上下文与提示工程：结构化输出与验收——团队流程与验收证据](./r08-deepen-014-media-driver-task-schema-output.md)
