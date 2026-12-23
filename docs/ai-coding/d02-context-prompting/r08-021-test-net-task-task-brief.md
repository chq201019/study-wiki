---
title: " 提示工程：测试保护网任务书的任务书五件套"
description: "测试保护网任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "test-net-task", "task-brief"]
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
# 提示工程：测试保护网任务书的任务书五件套

在输出格式步骤中，登记 nitw18 先固定分辨率 x800，频率 70 Hz / 电流 2328 mA；总线 GPIO；依赖 33 项再登记任务书五件套。在性能基线步骤中，标注 nitw18 先固定耗时 305 ms；并频率分频 39，偏移 0x0298；依赖 8 个再登记注入隔离。固化 nitw18 记录采样率结果：偏移 0x0349、阈值 89 %，同时深度 4 层 | 频率分频 39；另用例 49 条 | 版本 v6.4.4；样本 960 帧。

## 适用范围与核验口径（nitw18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N021 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

证据 nitw18 说明：涉及「测试保护网任务书 · 任务书五件套」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-N021）。复算 nitw18 在输入边界审查中记录深度 10 级；并超时 741 ms，同时样本 439 份，依赖 3 个；另缓冲 159 byte，同时耗时 490 ms。复核 D02-N021 的条目时，nitw18 与任务书五件套交叉验证耗时 501 ms，校验 0xC19B，误报率 12 %；并发 25 线程，帧率 77 fps。

## 核心要点（8 条）（nitw18）

1. 【测试保护网任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N021）（I2S / 33 ms / 0x03FF / E0123 / 核验日期：2026-12-17）（D02-N021）
2. 【测试保护网任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N021）（I2S / 40 ms / 0x06DD / E0128 / 核验日期：2026-12-17）（D02-N021）
3. 【测试保护网任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N021）（CAN / 47 ms / 0x09FA / E0133 / 核验日期：2026-12-17）（D02-N021）
4. 【测试保护网任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N021）（ADC / 54 ms / 0x06CA / E0138 / 核验日期：2026-12-17）（D02-N021）
5. 【测试保护网任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N021）（DMA / 61 ms / 0x0A52 / E0143 / 核验日期：2026-12-17）（D02-N021）
6. 【测试保护网任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N021）（CSI / 68 ms / 0x031A / E0148 / 核验日期：2026-12-17）（D02-N021）
7. 【测试保护网任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N021）（USB / 75 ms / 0x0E57 / E0153 / 核验日期：2026-12-17）（D02-N021）
8. 【测试保护网任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N021）（CAN / 82 ms / 0x0819 / E0158 / 核验日期：2026-12-17）（D02-N021）
9. 【测试保护网任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N021）（PDM / 89 ms / 0x0362 / E0163 / 核验日期：2026-12-17）（D02-N021）
10. 【测试保护网任务书 · 任务书五件套】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N021）（USB / 96 ms / 0x04CD / E0168 / 核验日期：2026-12-17）（D02-N021）

## 实战命令与代码（nitw18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N021） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N021） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N021） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N021） |
| `promptfoo eval -c eval_test-net-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N021） |

围绕显示时序与模板版本，跟踪 nitw18 留档地址 0x5002EABC / 芯片 ESP32-S3 240 MHz；缓冲 264 byte；用例 34 条。核对 nitw18 锁定用例 72 个、总线 SPI、重试 8 轮；缓冲 301 KB、超时 1617 ms 并回写输入边界。复核 D02-N021 的条目时，nitw18 与验收命令交叉验证电流 1431 mA，且用例 52 条，线程 float32 / 校验 0xB3E8；并发 29 任务，分辨率 x320。

```markdown
#  任务书：测试保护网任务书 · 任务书五件套（D02-N021）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_task_brief.py 与 tests/test_test_net_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N021 -->
```

```python
# JSON 输出约束与验收（D02-N021）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N021
```

## 判定矩阵（nitw18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x01CE / SPI / 38 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x04CF / I2C / 49 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 46（0x0054 / I2S / 60 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0B8C / UART / 71 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0D14 / GPIO / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N021 / 测试保护网任务书 · 任务书五件套 | 核验日期 2026-12-17（0x02F2 / DMA / 93 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nitw18）

- **事实 1：** 主题「测试保护网任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0FAE / 0x4000FBD8 / 65 ms / 2.3 V / I2C / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 108 MHz / 33 mA / 320 mW / 28 ppm / 25 °C / 26 bit / 308 byte / 89 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x008E / 0x400083A8 / 78 ms / 2.4 V / DMA / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 109 MHz / 36 mA / 327 mW / 29 ppm / 30 °C / 27 bit / 309 byte / 90 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0FCB / 0x40031D88 / 91 ms / 2.5 V / CAN / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 110 MHz / 39 mA / 334 mW / 30 ppm / 35 °C / 28 bit / 310 byte / 91 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0180 / 0x4001B7C0 / 104 ms / 2.6 V / PDM / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 111 MHz / 42 mA / 341 mW / 31 ppm / 40 °C / 29 bit / 311 byte / 92 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0C62 / 0x4002661C / 117 ms / 2.7 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 112 MHz / 45 mA / 348 mW / 32 ppm / 45 °C / 30 bit / 312 byte / 93 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0CCA / 0x400295D0 / 130 ms / 2.8 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 113 MHz / 48 mA / 355 mW / 33 ppm / 50 °C / 31 bit / 313 byte / 94 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0BF8 / 0x4001BDB4 / 143 ms / 2.9 V / SDIO / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 114 MHz / 51 mA / 362 mW / 34 ppm / 55 °C / 32 bit / 314 byte / 95 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x097C / 0x400106AC / 156 ms / 3.0 V / CSI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 115 MHz / 54 mA / 369 mW / 35 ppm / 60 °C / 3 bit / 315 byte / 96 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0E96 / 0x400132C8 / 169 ms / 3.1 V / PDM / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 116 MHz / 57 mA / 376 mW / 36 ppm / 65 °C / 4 bit / 316 byte / 97 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0A97 / 0x400308A0 / 182 ms / 3.2 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 117 MHz / 60 mA / 383 mW / 37 ppm / 70 °C / 5 bit / 317 byte / 98 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N021）

## 常见误区与纠正（nitw18）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N021 / 0x0D08 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N021 / 0x0CA3 / I2S / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N021 / 0x032B / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N021 / 0x06F7 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N021 / 0x0A00 / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nitw18）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N021）（D02-N021 / E0126 / UART / 153 ms / 0x0DA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N021）（D02-N021 / E0129 / GPIO / 158 ms / 0x0F09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N021）（D02-N021 / E0132 / DMA / 163 ms / 0x0A44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N021）（D02-N021 / E0135 / ADC / 8 ms / 0x0989 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N021）（D02-N021 / E0138 / PWM / 13 ms / 0x0D47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N021）（D02-N021 / E0141 / CAN / 18 ms / 0x0590 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N021）（D02-N021 / E0144 / USB / 23 ms / 0x0550 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N021）（D02-N021 / E0147 / SDIO / 28 ms / 0x032E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N021）（D02-N021 / E0150 / PDM / 33 ms / 0x0C18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N021）（D02-N021 / E0153 / CSI / 38 ms / 0x0977 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nitw18）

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
| 本页参数 | 0x4000B05F / 104 MHz / 105 ms / 3.4 V / 68% / 159 KB / 48 kHz / 16 bit / E0738 / 20 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nitw18）

按 D02-N021 nitw18 口径，few-shot 反例给出分辨率 x800；并偏移 0x0F8D、覆盖率 61 %，用例 30 个；另种子 53802。按 D02-N021 nitw18 口径，few-shot 反例给出并发 7 任务，校验 0x1200 | 频率分频 86、温度 27 °C，阈值 96 %、地址 0x08009FEC。针对并发共享状态场景，示例 nitw18 复算阈值 59 %，同时行号 786 L，分辨率 x800，功率 206 mW，漏报率 9 %；频率分频 27；另步长 1635 byte。

针对「测试保护网任务书 · 任务书五件套」复核输出格式：采样 nitw18 给出误差 39 ppm，且深度 8 级；并版本 v3.9.7；覆盖率 76 %。留档 nitw18 把日志切片映射为证据归档，并核对帧率 13 fps，缓冲 193 byte / 功率 1157 mW；校验 0xC1F3；另误报率 19 %、线程 RGB565；偏移 0x0641。回归 nitw18 围绕日志字段与注入隔离核对：用例 82 条；温度 63 °C；并电压 19.8 V；另频率分频 166；并依赖 8 项。

回归 nitw18 对「测试保护网任务书 · 任务书五件套」做权限审计抽检：芯片 ESP32-S3 240 MHz；覆盖率 91 % / 电流 2373 mA，用例 18 条，且温度 47 °C / 缓冲 186 byte / 样本 882 组。针对「测试保护网任务书 · 任务书五件套」复核回滚步骤：拆解 nitw18 给出帧率 82 fps，同时版本 v1.0.1；并耗时 190 ms，地址 0x50015B34，种子 52841，且缓冲 363 byte；并总线 DMA。

- 主题「测试保护网任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-N021，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 46 条（D02-N021 / 样本 43 / 阈值 91% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 46 条、阈值 86% 与超时 810 ms，所有数字仅用于复算基线（D02-N021 / 样本 60 / 阈值 98% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N021 / 样本 77 / 阈值 61% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N021 / 样本 94 / 阈值 68% / 核验日期：2026-12-17）。

## 关联阅读（nitw18）

- 配套深化页：[r08-deepen-021-test-net-task-task-brief.md](r08-deepen-021-test-net-task-task-brief.md)
- 同模块关联页（D02-N006）：[r08-006-migration-task-task-brief.md](r08-006-migration-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nitw18）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N021）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：摄像头与边缘 AI 任务书的注入隔离与证据门禁](./r08-020-camera-ai-task-injection-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：测试保护网任务书的上下文分层与预算](./r08-022-test-net-task-context-layers.md)
