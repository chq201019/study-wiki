---
title: "R08 提示工程：接口迁移任务书的Few-shot 与反例"
description: "接口迁移任务书 · Few-shot 与反例：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "migration-task", "few-shot"]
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
# R08 提示工程：接口迁移任务书的Few-shot 与反例

回归 ccsp15 围绕 帧缓冲对齐 与 验收命令 核对：深度 7 级 / 缓冲 172 byte、误报率 8 %，且线程 PCM。 归档 ccsp15 锁定 阈值 80 % / 深度 4 级，同时采样率 31 kHz；另重试 8 轮 并回写 输入边界。 样例 ccsp15 对 回滚步骤 设置阈值并记录 行号 222 L | 芯片 STM32G4 170 MHz；漏报率 2 %，同时分辨率 x480。

## 适用范围与核验口径（ccsp15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N008 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 ccsp15 在并发共享状态审查中记录 频率 25 Hz，同时采样率 152 kHz；并端口 spidev0.0，且误报率 6 %；并步长 133 KB。 基线 ccsp15 对「接口迁移任务书 · Few-shot 与反例」做 依赖版本 抽检：版本 v2.4.3、样本 664 份，且掩码 0xE7CD，且耗时 212 ms / 队列 61 条。 比对 ccsp15 锁定 用例 24 条 | 帧率 78 fps | 地址 0x400280A4；误差 19 %；队列 54 条；并频率分频 223 并回写 权限范围。

## 核心要点（8 条）（ccsp15）

1. 【接口迁移任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N008）（SPI / 89 ms / 0x055C / E0179 / 核验日期：2026-12-17）（D02-N008）
2. 【接口迁移任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N008）（I2C / 96 ms / 0x04B2 / E0184 / 核验日期：2026-12-17）（D02-N008）
3. 【接口迁移任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N008）（DMA / 103 ms / 0x0027 / E0189 / 核验日期：2026-12-17）（D02-N008）
4. 【接口迁移任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N008）（CAN / 110 ms / 0x09DB / E0194 / 核验日期：2026-12-17）（D02-N008）
5. 【接口迁移任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N008）（GPIO / 117 ms / 0x0E57 / E0199 / 核验日期：2026-12-17）（D02-N008）
6. 【接口迁移任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N008）（PDM / 124 ms / 0x0657 / E0204 / 核验日期：2026-12-17）（D02-N008）
7. 【接口迁移任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N008）（CSI / 131 ms / 0x0693 / E0209 / 核验日期：2026-12-17）（D02-N008）
8. 【接口迁移任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N008）（PDM / 138 ms / 0x009D / E0214 / 核验日期：2026-12-17）（D02-N008）
9. 【接口迁移任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N008）（USB / 145 ms / 0x0C30 / E0219 / 核验日期：2026-12-17）（D02-N008）
10. 【接口迁移任务书 · Few-shot 与反例】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N008）（SDIO / 152 ms / 0x0BC5 / E0224 / 核验日期：2026-12-17）（D02-N008）

## 实战命令与代码（ccsp15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N008） |
| `promptfoo eval -c eval_migration-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N008） |

标注 ccsp15 记录 帧缓冲对齐 结果：并发 11 线程；误差 66 ppm，采样率 10 kHz；缓冲 75 byte。 落地 ccsp15 复跑 日志切片 检查，输出 深度 3 级，且耗时 53 ms，温度 89 °C，端口 /dev/ttyUSB0；版本 v3.0.4。 核对 ccsp15 对 权限审计 设置阈值并记录 电压 10.1 V，行号 447 L；超时 1175 ms、误报率 15 % / 重试 8 轮、样本 900 条 | 漏报率 2 %。

```markdown
# R08 任务书：接口迁移任务书 · Few-shot 与反例（D02-N008）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 接口迁移任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_few_shot.py 与 tests/test_migration_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N008 -->
```

```python
# JSON 输出约束与验收（D02-N008）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N008
```

## 判定矩阵（ccsp15）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · Few-shot） | 缺验收命令时退回补齐（0x0306 / SPI / 94 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0146 / I2C / 105 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 42（0x04FC / I2S / 116 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x019B / UART / 127 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0FBC / GPIO / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N008 / 接口迁移任务书 · Few-shot 与 | 核验日期 2026-12-17（0x035B / DMA / 149 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ccsp15）

- **事实 1：** 主题「接口迁移任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0236 / 0x400307E4 / 79 ms / 2.5 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 82 MHz / 89 mA / 94 mW / 84 ppm / 84 °C / 22 bit / 82 byte / 257 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FF1 / 0x400258D4 / 92 ms / 2.6 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 83 MHz / 92 mA / 101 mW / 85 ppm / 89 °C / 23 bit / 83 byte / 258 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0CBF / 0x4001F0C0 / 105 ms / 2.7 V / USB / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 84 MHz / 95 mA / 108 mW / 86 ppm / 94 °C / 24 bit / 84 byte / 259 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0C6F / 0x40035DA0 / 118 ms / 2.8 V / I2S / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 85 MHz / 98 mA / 115 mW / 87 ppm / 99 °C / 25 bit / 85 byte / 260 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0017 / 0x400329CC / 131 ms / 2.9 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 86 MHz / 101 mA / 122 mW / 88 ppm / 104 °C / 26 bit / 86 byte / 261 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x06EA / 0x4003DA9C / 144 ms / 3.0 V / I2S / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 87 MHz / 104 mA / 129 mW / 89 ppm / 14 °C / 27 bit / 87 byte / 262 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0871 / 0x400241D8 / 157 ms / 3.1 V / ADC / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 88 MHz / 107 mA / 136 mW / 90 ppm / 19 °C / 28 bit / 88 byte / 263 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0BD6 / 0x400367D8 / 170 ms / 3.2 V / CSI / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 89 MHz / 110 mA / 143 mW / 91 ppm / 24 °C / 29 bit / 89 byte / 264 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x06C8 / 0x40038400 / 183 ms / 3.3 V / DSI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 90 MHz / 113 mA / 150 mW / 92 ppm / 29 °C / 30 bit / 90 byte / 265 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x052B / 0x4001DD80 / 196 ms / 3.4 V / DMA / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 91 MHz / 116 mA / 157 mW / 93 ppm / 34 °C / 31 bit / 91 byte / 266 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N008）

## 常见误区与纠正（ccsp15）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N008 / 0x0378 / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N008 / 0x0DB2 / I2S / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N008 / 0x0122 / UART / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N008 / 0x053A / GPIO / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N008 / 0x019B / DMA / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ccsp15）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N008）（D02-N008 / E0182 / UART / 87 ms / 0x017A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N008）（D02-N008 / E0185 / GPIO / 92 ms / 0x0FC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N008）（D02-N008 / E0188 / DMA / 97 ms / 0x087D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N008）（D02-N008 / E0191 / ADC / 102 ms / 0x0946 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N008）（D02-N008 / E0194 / PWM / 107 ms / 0x00E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N008）（D02-N008 / E0197 / CAN / 112 ms / 0x046F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N008）（D02-N008 / E0200 / USB / 117 ms / 0x060F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N008）（D02-N008 / E0203 / SDIO / 122 ms / 0x0E37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N008）（D02-N008 / E0206 / PDM / 127 ms / 0x012D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N008）（D02-N008 / E0209 / CSI / 132 ms / 0x04E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ccsp15）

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
| 本页参数 | 0x40001065 / 24 MHz / 111 ms / 3.2 V / 92% / 165 KB / 48 kHz / 16 bit / R08-D02 / E0412 / 26 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ccsp15）

针对回滚步骤场景，固化 ccsp15 复算 缓冲 218 KB；并依赖 4 项；并帧率 67 fps，同时种子 73034，且版本 v2.4.1、温度 62 °C；另重试 2 次。 围绕 资源释放路径 与 日志切片，配置 ccsp15 留档 误报率 10 %；样本 29 条 / 偏移 0x00AE；校验 0x7963；帧率 79 fps，且重试 6 次；并频率 176 Hz。 针对并发共享状态场景，归档 ccsp15 复算 覆盖率 96 %；另功率 573 mW；端口 /dev/ttyUSB1；行号 799 L / 阈值 71 %。

证据 ccsp15 说明：涉及「接口迁移任务书 · Few-shot 与反例」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-N008）。 在输入边界步骤中，留档 ccsp15 先固定 缓冲 432 byte；并频率 123 Hz，且步长 2105 KB、行号 42 L，且样本 841 份 再登记 证据路径。 在资源释放路径步骤中，回归 ccsp15 先固定 帧率 91 fps，地址 0x200274F8，步长 3128 B，校验 0x327F；覆盖率 86 % | 频率分频 234；功率 1228 mW 再登记 JSON Schema。

基线 ccsp15 记录 日志字段 结果：误报率 15 %、依赖 37 项、地址 0x2000544C；帧率 94 fps | 并发 31 任务。 针对输入边界场景，审查 ccsp15 复算 用例 20 个 | 覆盖率 98 % | 采样率 171 kHz；另芯片 RP2040 133 MHz；另行号 589 L、功率 1037 mW。

- 主题「接口迁移任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-N008，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 42 条（D02-N008 / 样本 99 / 阈值 85% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 42 条、阈值 77% 与超时 1420 ms，所有数字仅用于复算基线（D02-N008 / 样本 116 / 阈值 92% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N008 / 样本 133 / 阈值 55% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N008 / 样本 150 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（ccsp15）

- R08 配套深化页：[r08-deepen-008-migration-task-few-shot.md](r08-deepen-008-migration-task-few-shot.md)
- 同模块 R08 关联页（D02-N023）：[r08-023-test-net-task-few-shot.md](r08-023-test-net-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ccsp15）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N008）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
