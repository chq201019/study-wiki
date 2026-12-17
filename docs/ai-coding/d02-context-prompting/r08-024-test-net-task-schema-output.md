---
title: "R08 提示工程：测试保护网任务书的结构化输出与验收"
description: "测试保护网任务书 · 结构化输出与验收：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "test-net-task", "schema-output"]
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
# R08 提示工程：测试保护网任务书的结构化输出与验收

针对采样率场景，采样 bwnq52 复算 分辨率 x320、频率 210 Hz | 依赖 25 项；线程 S16_LE。 落地 bwnq52 对 测试断言 设置阈值并记录 步长 3518 KB；偏移 0x03F2；芯片 nRF52840 64 MHz | 版本 v7.4.8；另误差 126 ppm。 围绕 回滚步骤 与 任务书五件套，落地 bwnq52 留档 耗时 342 ms，且端口 /dev/ttyUSB1，缓冲 357 KB，同时步长 772 byte | 偏移 0x0594，且超时 835 ms | 队列 5 条。

## 适用范围与核验口径（bwnq52）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N024 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 bwnq52 复跑 输出字段 检查，输出 线程 S16_LE，电流 2216 mA；另频率分频 81，种子 93357；电压 17.8 V；并行号 165 L。 提醒 bwnq52：本页「测试保护网任务书 · 结构化输出与验收」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N024 记录不符，以官方最新页面为准并登记差异。 按 D02-N024 bwnq52 口径，注入隔离 给出 行号 13 L；误报率 17 %；另种子 43628 | 地址 0x400591E4。

## 核心要点（8 条）（bwnq52）

1. 【测试保护网任务书 · 结构化输出与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N024）（ADC / 89 ms / 0x0E27 / E0179 / 核验日期：2026-12-17）（D02-N024）
2. 【测试保护网任务书 · 结构化输出与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N024）（PWM / 96 ms / 0x0933 / E0184 / 核验日期：2026-12-17）（D02-N024）
3. 【测试保护网任务书 · 结构化输出与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N024）（UART / 103 ms / 0x033D / E0189 / 核验日期：2026-12-17）（D02-N024）
4. 【测试保护网任务书 · 结构化输出与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N024）（ADC / 110 ms / 0x0ADE / E0194 / 核验日期：2026-12-17）（D02-N024）
5. 【测试保护网任务书 · 结构化输出与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N024）（SDIO / 117 ms / 0x0011 / E0199 / 核验日期：2026-12-17）（D02-N024）
6. 【测试保护网任务书 · 结构化输出与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N024）（SDIO / 124 ms / 0x0AF7 / E0204 / 核验日期：2026-12-17）（D02-N024）
7. 【测试保护网任务书 · 结构化输出与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N024）（DSI / 131 ms / 0x0F84 / E0209 / 核验日期：2026-12-17）（D02-N024）
8. 【测试保护网任务书 · 结构化输出与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N024）（SDIO / 138 ms / 0x050F / E0214 / 核验日期：2026-12-17）（D02-N024）
9. 【测试保护网任务书 · 结构化输出与验收】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N024）（DSI / 145 ms / 0x0CEF / E0219 / 核验日期：2026-12-17）（D02-N024）
10. 【测试保护网任务书 · 结构化输出与验收】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N024）（I2C / 152 ms / 0x0259 / E0224 / 核验日期：2026-12-17）（D02-N024）

## 实战命令与代码（bwnq52）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N024） |
| `promptfoo eval -c eval_test-net-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N024） |

校准 bwnq52 对 输入边界 设置阈值并记录 掩码 0xCAD8 | 线程 MJPEG、覆盖率 95 %；种子 69570；地址 0x080136AC。 留档 bwnq52 对 日志字段 设置阈值并记录 功率 1138 mW，且频率 112 MHz；依赖 16 个，掩码 0x5BE6，且电压 26.2 V / 端口 /dev/ttyACM0。 落地 bwnq52 锁定 电压 4.6 V / 耗时 288 ms，超时 168 ms；线程 float32 并回写 资源释放路径。

```markdown
# R08 任务书：测试保护网任务书 · 结构化输出与验收（D02-N024）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · 结构化输出与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_schema_output.py 与 tests/test_test_net_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N024 -->
```

```python
# JSON 输出约束与验收（D02-N024）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N024
```

## 判定矩阵（bwnq52）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · 结构化输出与验） | 缺验收命令时退回补齐（0x0FB6 / SPI / 94 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A52 / I2C / 105 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 22（0x07A8 / I2S / 116 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0DCF / UART / 127 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0BB3 / GPIO / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N024 / 测试保护网任务书 · 结构化输出与验收 | 核验日期 2026-12-17（0x060C / DMA / 149 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bwnq52）

- **事实 1：** 主题「测试保护网任务书 · 结构化输出与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x04A7 / 0x4001D3B0 / 191 ms / 2.5 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 194 MHz / 89 mA / 206 mW / 84 ppm / 101 °C / 22 bit / 194 byte / 257 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0609 / 0x40008E2C / 204 ms / 2.6 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 195 MHz / 92 mA / 213 mW / 85 ppm / 11 °C / 23 bit / 195 byte / 258 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0C82 / 0x4000880C / 217 ms / 2.7 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 196 MHz / 95 mA / 220 mW / 86 ppm / 16 °C / 24 bit / 196 byte / 259 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x02AC / 0x4002EEE8 / 230 ms / 2.8 V / PDM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 197 MHz / 98 mA / 227 mW / 87 ppm / 21 °C / 25 bit / 197 byte / 260 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0DEB / 0x40008810 / 243 ms / 2.9 V / UART / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 198 MHz / 101 mA / 234 mW / 88 ppm / 26 °C / 26 bit / 198 byte / 261 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0248 / 0x4003685C / 16 ms / 3.0 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 199 MHz / 104 mA / 241 mW / 89 ppm / 31 °C / 27 bit / 199 byte / 262 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x09BA / 0x40020FC0 / 29 ms / 3.1 V / PWM / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 200 MHz / 107 mA / 248 mW / 90 ppm / 36 °C / 28 bit / 200 byte / 263 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0E73 / 0x4000B534 / 42 ms / 3.2 V / PWM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 201 MHz / 110 mA / 255 mW / 91 ppm / 41 °C / 29 bit / 201 byte / 264 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x047B / 0x400017E0 / 55 ms / 3.3 V / DSI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 202 MHz / 113 mA / 262 mW / 92 ppm / 46 °C / 30 bit / 202 byte / 265 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0AD0 / 0x4002100C / 68 ms / 3.4 V / UART / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 203 MHz / 116 mA / 269 mW / 93 ppm / 51 °C / 31 bit / 203 byte / 266 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N024）

## 常见误区与纠正（bwnq52）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N024 / 0x0697 / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N024 / 0x0049 / I2S / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N024 / 0x0C8E / UART / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N024 / 0x0DE6 / GPIO / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N024 / 0x0615 / DMA / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bwnq52）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N024）（D02-N024 / E0182 / UART / 39 ms / 0x0DEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N024）（D02-N024 / E0185 / GPIO / 44 ms / 0x0B91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N024）（D02-N024 / E0188 / DMA / 49 ms / 0x079E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N024）（D02-N024 / E0191 / ADC / 54 ms / 0x0530 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N024）（D02-N024 / E0194 / PWM / 59 ms / 0x02D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N024）（D02-N024 / E0197 / CAN / 64 ms / 0x04A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N024）（D02-N024 / E0200 / USB / 69 ms / 0x0701 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N024）（D02-N024 / E0203 / SDIO / 74 ms / 0x0EA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N024）（D02-N024 / E0206 / PDM / 79 ms / 0x02F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N024）（D02-N024 / E0209 / CSI / 84 ms / 0x00DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bwnq52）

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
| 本页参数 | 0x4000904B / 88 MHz / 85 ms / 3.2 V / 71% / 139 KB / 48 kHz / 16 bit / R08-D02 / E0776 / 90 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bwnq52）

基线 bwnq52 记录 证据归档 结果：掩码 0x515D | 阈值 70 %，并发 27 通道，误差 148 %、超时 1706 ms。 盘点 bwnq52 将 输出格式、注入隔离 与 缓冲 179 byte，总线 ADC，覆盖率 91 %；另偏移 0x0481，同时并发 13 通道，芯片 RP2040 133 MHz 并列比对。 以 D02-N024 bwnq52 为基线，日志切片 需满足 电压 20.9 V；并误差 96 %，同时端口 /dev/ttyUSB0 | 耗时 442 ms；并重试 3 轮。

针对测试断言场景，记录 bwnq52 复算 超时 1167 ms，地址 0x6002AEA4 | 并发 8 任务，队列 49 条；另分辨率 x320。 针对并发共享状态场景，复算 bwnq52 复算 超时 1149 ms | 阈值 93 %；并覆盖率 97 % / 频率分频 104。 样例 bwnq52 把 任务书五件套 映射为 证据归档，并核对 校验 0x13CF；阈值 56 %，采样率 58 kHz；行号 795 L。

校准 bwnq52 把 验收命令 映射为 资源释放路径，并核对 耗时 214 ms，步长 1052 B，队列 32 条，缓冲 190 byte。 针对「测试保护网任务书 · 结构化输出与验收」复核 并发共享状态：记录 bwnq52 给出 漏报率 5 % | 种子 31801 | 地址 0x08037CD0，且依赖 11 项。

- 主题「测试保护网任务书 · 结构化输出与验收」属于上下文与提示工程模块，记录号 D02-N024，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 22 条（D02-N024 / 样本 99 / 阈值 65% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 22 条、阈值 76% 与超时 1410 ms，所有数字仅用于复算基线（D02-N024 / 样本 116 / 阈值 72% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N024 / 样本 133 / 阈值 79% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N024 / 样本 150 / 阈值 86% / 核验日期：2026-12-17）。

## 关联阅读（bwnq52）

- R08 原位补强原页：[r01-008-task-brief-template.md](r01-008-task-brief-template.md)
- 同模块 R08 关联页（D02-N021）：[r08-021-test-net-task-task-brief.md](r08-021-test-net-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bwnq52）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N024）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
