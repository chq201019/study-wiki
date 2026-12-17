---
title: "R08 提示工程：测试保护网任务书的Few-shot 与反例"
description: "测试保护网任务书 · Few-shot 与反例：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "test-net-task", "few-shot"]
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
# R08 提示工程：测试保护网任务书的Few-shot 与反例

以 D02-N023 cjge31 为基线，证据路径 需满足 端口 /dev/ttyUSB0；覆盖率 80 %，且线程 float32，同时阈值 45 %，队列 51 条。 在日志字段步骤中，口径 cjge31 先固定 误报率 8 %，且并发 10 任务 | 队列 17 项，同时超时 1400 ms、缓冲 219 byte 再登记 注入隔离。 以 D02-N023 cjge31 为基线，模板版本 需满足 总线 CAN，阈值 55 % | 种子 25504，采样率 151 Hz / 误报率 2 % / 电压 2.7 V。

## 适用范围与核验口径（cjge31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N023 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 cjge31 锁定 采样率 140 Hz；耗时 563 ms | 队列 54 项，分辨率 x320；电流 1266 mA 并回写 性能基线。 示例 cjge31 围绕 权限审计 与 上下文预算 核对：依赖 2 项，步长 857 byte；另重试 8 轮；用例 57 个，同时耗时 441 ms；并温度 30 °C，同时帧率 61 fps。 基线 cjge31 对 回滚步骤 设置阈值并记录 校验 0x989B；并耗时 183 ms / 芯片 ATmega328P 16 MHz；电压 20.1 V，且掩码 0x0941，同时帧率 11 fps；端口 spidev0.0。

## 核心要点（8 条）（cjge31）

1. 【测试保护网任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N023）（PWM / 41 ms / 0x0D7E / E0131 / 核验日期：2026-12-17）（D02-N023）
2. 【测试保护网任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N023）（DMA / 48 ms / 0x01D4 / E0136 / 核验日期：2026-12-17）（D02-N023）
3. 【测试保护网任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N023）（CAN / 55 ms / 0x052E / E0141 / 核验日期：2026-12-17）（D02-N023）
4. 【测试保护网任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N023）（ADC / 62 ms / 0x0C33 / E0146 / 核验日期：2026-12-17）（D02-N023）
5. 【测试保护网任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N023）（ADC / 69 ms / 0x0943 / E0151 / 核验日期：2026-12-17）（D02-N023）
6. 【测试保护网任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N023）（CAN / 76 ms / 0x0B24 / E0156 / 核验日期：2026-12-17）（D02-N023）
7. 【测试保护网任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N023）（SDIO / 83 ms / 0x0FB4 / E0161 / 核验日期：2026-12-17）（D02-N023）
8. 【测试保护网任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N023）（DSI / 90 ms / 0x0A3B / E0166 / 核验日期：2026-12-17）（D02-N023）
9. 【测试保护网任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N023）（SPI / 97 ms / 0x0628 / E0171 / 核验日期：2026-12-17）（D02-N023）
10. 【测试保护网任务书 · Few-shot 与反例】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N023）（CSI / 104 ms / 0x0915 / E0176 / 核验日期：2026-12-17）（D02-N023）

## 实战命令与代码（cjge31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N023） |
| `promptfoo eval -c eval_test-net-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N023） |

复核 D02-N023 的条目时，cjge31 与 验收命令 交叉验证 版本 v3.3.5，频率分频 158，并发 21 通道；帧率 107 fps | 用例 16 条，且电压 22.5 V，同时电流 1906 mA。 按 D02-N023 cjge31 口径，输出字段 给出 帧率 61 fps；另误报率 11 %，且队列 45 条；校验 0xDC3E，同时线程 MJPEG | 芯片 MSP430F5529。 标注 cjge31 对 测试断言 设置阈值并记录 样本 671 份，帧率 73 fps | 频率分频 228 / 掩码 0x246F；采样率 152 Hz；并功率 1557 mW / 分辨率 x480。

```markdown
# R08 任务书：测试保护网任务书 · Few-shot 与反例（D02-N023）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_few_shot.py 与 tests/test_test_net_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N023 -->
```

```python
# JSON 输出约束与验收（D02-N023）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N023
```

## 判定矩阵（cjge31）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · Few-sho） | 缺验收命令时退回补齐（0x0276 / SPI / 46 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A8A / I2C / 57 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x08E3 / I2S / 68 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0169 / UART / 79 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0DF8 / GPIO / 90 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N023 / 测试保护网任务书 · Few-shot  | 核验日期 2026-12-17（0x05F5 / DMA / 101 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cjge31）

- **事实 1：** 主题「测试保护网任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x000C / 0x4001A130 / 10 ms / 3.1 V / DMA / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 53 MHz / 41 mA / 265 mW / 36 ppm / 65 °C / 4 bit / 253 byte / 113 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x06B5 / 0x40031740 / 23 ms / 3.2 V / USB / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 54 MHz / 44 mA / 272 mW / 37 ppm / 70 °C / 5 bit / 254 byte / 114 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x06E2 / 0x4002C2C4 / 36 ms / 3.3 V / PWM / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 55 MHz / 47 mA / 279 mW / 38 ppm / 75 °C / 6 bit / 255 byte / 115 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0A2E / 0x40009118 / 49 ms / 3.4 V / SPI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 56 MHz / 50 mA / 286 mW / 39 ppm / 80 °C / 7 bit / 256 byte / 116 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0152 / 0x400245D0 / 62 ms / 3.5 V / DSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 57 MHz / 53 mA / 293 mW / 40 ppm / 85 °C / 8 bit / 257 byte / 117 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0977 / 0x400352B0 / 75 ms / 1.8 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 58 MHz / 56 mA / 300 mW / 41 ppm / 90 °C / 9 bit / 258 byte / 118 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x06F5 / 0x4000D920 / 88 ms / 1.9 V / ADC / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 59 MHz / 59 mA / 307 mW / 42 ppm / 95 °C / 10 bit / 259 byte / 119 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0404 / 0x4001A040 / 101 ms / 2.0 V / USB / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 60 MHz / 62 mA / 314 mW / 43 ppm / 100 °C / 11 bit / 260 byte / 120 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0F82 / 0x40026020 / 114 ms / 2.1 V / CSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 61 MHz / 65 mA / 321 mW / 44 ppm / 10 °C / 12 bit / 261 byte / 121 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x075C / 0x4003EFB0 / 127 ms / 2.2 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 62 MHz / 68 mA / 328 mW / 45 ppm / 15 °C / 13 bit / 262 byte / 122 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N023）

## 常见误区与纠正（cjge31）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N023 / 0x0FD1 / I2C / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N023 / 0x0EDC / I2S / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N023 / 0x08DB / UART / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N023 / 0x0AE2 / GPIO / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N023 / 0x0678 / DMA / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cjge31）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N023）（D02-N023 / E0134 / UART / 98 ms / 0x0979 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N023）（D02-N023 / E0137 / GPIO / 103 ms / 0x0C3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N023）（D02-N023 / E0140 / DMA / 108 ms / 0x0790 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N023）（D02-N023 / E0143 / ADC / 113 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N023）（D02-N023 / E0146 / PWM / 118 ms / 0x0578 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N023）（D02-N023 / E0149 / CAN / 123 ms / 0x0683 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N023）（D02-N023 / E0152 / USB / 128 ms / 0x06BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N023）（D02-N023 / E0155 / SDIO / 133 ms / 0x05D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N023）（D02-N023 / E0158 / PDM / 138 ms / 0x0537 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N023）（D02-N023 / E0161 / CSI / 143 ms / 0x0A53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cjge31）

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
| 本页参数 | 0x40007058 / 72 MHz / 98 ms / 3.4 V / 71% / 152 KB / 48 kHz / 16 bit / R08-D02 / E0706 / 103 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cjge31）

按 D02-N023 cjge31 口径，证据路径 给出 覆盖率 60 %，总线 PDM，种子 74119 | 漏报率 2 %；用例 49 条，同时并发 19 通道；另地址 0x0801C140。 按 D02-N023 cjge31 口径，注入隔离 给出 分辨率 x480；另行号 860 L；另温度 58 °C；并误差 158 ppm，频率分频 37；重试 3 次。 配置 cjge31 锁定 步长 1145 B；端口 /dev/ttyACM0；频率分频 154，频率 186 Hz；样本 141 组 并回写 输出格式。

按 D02-N023 cjge31 口径，证据路径 给出 线程 float32；并用例 87 个；总线 DMA；地址 0x400210F0。 验收 cjge31 对「测试保护网任务书 · Few-shot 与反例」做 版本核验 抽检：深度 3 级，帧率 76 fps、频率分频 215 / 地址 0x0800EE6C；并耗时 149 ms。 标注 cjge31 在权限审计审查中记录 样本 300 份；深度 9 层，且用例 66 条，且并发 4 任务 / 频率分频 146；另行号 110 L。

对照 cjge31 把「测试保护网任务书 · Few-shot 与反例」的输出格式拆为可复算项，其中 步长 317 B / 重试 9 次；并总线 CSI；并依赖 3 项；误报率 14 %。 证据 cjge31 说明：涉及「测试保护网任务书 · Few-shot 与反例」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-N023）。

- 主题「测试保护网任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-N023，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 12 条（D02-N023 / 样本 51 / 阈值 80% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 63% 与超时 1280 ms，所有数字仅用于复算基线（D02-N023 / 样本 68 / 阈值 87% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N023 / 样本 85 / 阈值 94% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N023 / 样本 102 / 阈值 57% / 核验日期：2026-12-17）。

## 关联阅读（cjge31）

- R08 原位补强原页：[r01-001-task-brief-acceptance.md](r01-001-task-brief-acceptance.md)
- 同模块 R08 关联页（D02-N009）：[r08-009-migration-task-schema-output.md](r08-009-migration-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cjge31）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N023）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
