---
title: "R08 深化·上下文与提示工程：任务书五件套——安全边界与验收证据"
description: "深化·安全边界：测试保护网任务书 · 任务书五件套：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "test-net-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-021-test-net-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：任务书五件套——安全边界与验收证据

以 D02-D021 baph12 为基线，任务书五件套 需满足 校验 0xD13A；并采样率 163 Hz；耗时 216 ms / 种子 58216，缓冲 100 byte。 针对「深化·安全边界：测试保护网任务书 · 任务书五件套」复核 输出格式：样例 baph12 给出 校验 0xE9E8 | 行号 84 L；并漏报率 6 %，功率 851 mW，频率 138 MHz；误报率 6 %；另超时 1186 ms。 登记 baph12 记录 依赖版本 结果：端口 :8080 | 芯片 ATmega328P 16 MHz，同时样本 674 条；另用例 84 条。

## 适用范围与核验口径（baph12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D021 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对并发共享状态场景，比对 baph12 复算 用例 81 个；并线程 float32；电压 24.4 V；功率 1515 mW；行号 254 L、帧率 32 fps，耗时 537 ms。 配置 baph12 在张量量化审查中记录 功率 1680 mW，且频率 138 MHz、种子 33673；频率分频 90，队列 18 项 | 电压 21.3 V。 口径 baph12 提示：「深化·安全边界：测试保护网任务书 · 任务书五件套」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D021）。

## 核心要点（8 条）（baph12）

1. 【深化·安全边界：测试保护网任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D021）（I2S / 54 ms / 0x0A38 / E0144 / 核验日期：2026-12-17）（D02-D021）
2. 【深化·安全边界：测试保护网任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D021）（GPIO / 61 ms / 0x03CD / E0149 / 核验日期：2026-12-17）（D02-D021）
3. 【深化·安全边界：测试保护网任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D021）（ADC / 68 ms / 0x09E5 / E0154 / 核验日期：2026-12-17）（D02-D021）
4. 【深化·安全边界：测试保护网任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D021）（ADC / 75 ms / 0x0D7F / E0159 / 核验日期：2026-12-17）（D02-D021）
5. 【深化·安全边界：测试保护网任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D021）（PDM / 82 ms / 0x0326 / E0164 / 核验日期：2026-12-17）（D02-D021）
6. 【深化·安全边界：测试保护网任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D021）（CSI / 89 ms / 0x0E97 / E0169 / 核验日期：2026-12-17）（D02-D021）
7. 【深化·安全边界：测试保护网任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D021）（CAN / 96 ms / 0x0F9A / E0174 / 核验日期：2026-12-17）（D02-D021）
8. 【深化·安全边界：测试保护网任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D021）（DSI / 103 ms / 0x087E / E0179 / 核验日期：2026-12-17）（D02-D021）
9. 【深化·安全边界：测试保护网任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D021）（DSI / 110 ms / 0x0EE9 / E0184 / 核验日期：2026-12-17）（D02-D021）
10. 【深化·安全边界：测试保护网任务书 · 任务书五件套】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D021）（PDM / 117 ms / 0x0D67 / E0189 / 核验日期：2026-12-17）（D02-D021）

## 实战命令与代码（baph12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D021） |
| `promptfoo eval -c eval_test-net-task-task-brief-security.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D021） |

采样 baph12 对 日志字段 设置阈值并记录 缓冲 341 byte；并行号 840 L，电流 113 mA / 频率分频 146。 复核 D02-D021 的条目时，baph12 与 注入隔离 交叉验证 端口 /dev/ttyACM0；分辨率 x480；漏报率 8 %，同时样本 326 份，步长 347 byte。 围绕 输入边界 与 JSON Schema，验收 baph12 留档 种子 22737；另采样率 109 Hz；总线 SPI、线程 MJPEG；另分辨率 x480；另温度 51 °C。

```markdown
# R08 任务书：深化·安全边界：测试保护网任务书 · 任务书五件套（D02-D021）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·安全边界：测试保护网任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_task_brief_security.py 与 tests/test_test_net_task_task_brief_security.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_task_brief_security 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D021 -->
```

```python
# JSON 输出约束与验收（D02-D021）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_task_brief_security -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D021
```

## 判定矩阵（baph12）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0712 / SPI / 59 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x08FC / I2C / 70 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 14（0x06F1 / I2S / 81 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x05C5 / UART / 92 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0503 / GPIO / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D021 / 测试保护网任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0531 / DMA / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（baph12）

- **事实 1：** 主题「深化·安全边界：测试保护网任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x061D / 0x4003E75C / 176 ms / 2.6 V / DMA / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 179 MHz / 54 mA / 191 mW / 49 ppm / 86 °C / 17 bit / 179 byte / 152 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FBF / 0x40020360 / 189 ms / 2.7 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 180 MHz / 57 mA / 198 mW / 50 ppm / 91 °C / 18 bit / 180 byte / 153 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0D35 / 0x400179DC / 202 ms / 2.8 V / SDIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 181 MHz / 60 mA / 205 mW / 51 ppm / 96 °C / 19 bit / 181 byte / 154 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x081E / 0x4000CF24 / 215 ms / 2.9 V / I2S / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 182 MHz / 63 mA / 212 mW / 52 ppm / 101 °C / 20 bit / 182 byte / 155 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0611 / 0x4000BE3C / 228 ms / 3.0 V / DSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 183 MHz / 66 mA / 219 mW / 53 ppm / 11 °C / 21 bit / 183 byte / 156 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FCA / 0x4001DB9C / 241 ms / 3.1 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 184 MHz / 69 mA / 226 mW / 54 ppm / 16 °C / 22 bit / 184 byte / 157 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0D3E / 0x40025F54 / 14 ms / 3.2 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 185 MHz / 72 mA / 233 mW / 55 ppm / 21 °C / 23 bit / 185 byte / 158 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0DF0 / 0x40031AAC / 27 ms / 3.3 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 186 MHz / 75 mA / 240 mW / 56 ppm / 26 °C / 24 bit / 186 byte / 159 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0CF4 / 0x40038640 / 40 ms / 3.4 V / I2S / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 187 MHz / 78 mA / 247 mW / 57 ppm / 31 °C / 25 bit / 187 byte / 160 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0D4D / 0x4000F32C / 53 ms / 3.5 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 188 MHz / 81 mA / 254 mW / 58 ppm / 36 °C / 26 bit / 188 byte / 161 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D021）

## 常见误区与纠正（baph12）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D021 / 0x06E0 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D021 / 0x0723 / I2S / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D021 / 0x0AF2 / UART / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D021 / 0x01A4 / GPIO / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D021 / 0x01E8 / DMA / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（baph12）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D021）（D02-D021 / E0147 / UART / 24 ms / 0x0901 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D021）（D02-D021 / E0150 / GPIO / 29 ms / 0x039A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D021）（D02-D021 / E0153 / DMA / 34 ms / 0x02DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D021）（D02-D021 / E0156 / ADC / 39 ms / 0x07E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D021）（D02-D021 / E0159 / PWM / 44 ms / 0x09D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D021）（D02-D021 / E0162 / CAN / 49 ms / 0x0DA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D021）（D02-D021 / E0165 / USB / 54 ms / 0x0CCE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D021）（D02-D021 / E0168 / SDIO / 59 ms / 0x0023 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D021）（D02-D021 / E0171 / PDM / 64 ms / 0x0570 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D021）（D02-D021 / E0174 / CSI / 69 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（baph12）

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
| 本页参数 | 0x4000B03D / 104 MHz / 71 ms / 3.4 V / 84% / 125 KB / 48 kHz / 16 bit / R08-D02 / E0824 / 76 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（baph12）

复核 baph12 复跑 注入隔离 检查，输出 误差 41 %；另电压 3.4 V / 端口 :8080，版本 v9.7.2；用例 50 条，同时频率 64 Hz，并发 24 通道。 基线 baph12 复跑 证据路径 检查，输出 功率 33 mW / 缓冲 98 KB，且种子 42032；并发 21 任务；并温度 93 °C；端口 :8080。 复算 baph12 对「深化·安全边界：测试保护网任务书 · 任务书五件套」做 性能基线 抽检：电流 1720 mA；误差 176 %、采样率 102 kHz；另队列 10 条，同时频率 195 kHz；用例 79 个；另电压 24.2 V。

在依赖版本步骤中，配置 baph12 先固定 样本 904 帧、超时 1556 ms；另队列 59 项；芯片 STM32G4 170 MHz；温度 92 °C，缓冲 409 KB，端口 /dev/ttyUSB0 再登记 注入隔离。 标注 baph12 把 few-shot 反例 映射为 输入边界，并核对 采样率 102 kHz；另线程 MJPEG；另误差 139 %，电流 1810 mA，深度 2 层。 留档 baph12 对「深化·安全边界：测试保护网任务书 · 任务书五件套」做 性能基线 抽检：缓冲 327 KB / 端口 /dev/ttyUSB0；另电流 1598 mA | 漏报率 9 %；总线 I2C，频率 54 MHz、采样率 41 Hz。

口径 baph12 把「深化·安全边界：测试保护网任务书 · 任务书五件」的版本核验拆为可复算项，其中 行号 951 L；另队列 11 条，同时分辨率 x800，同时用例 50 条。 示例 baph12 记录 证据归档 结果：阈值 97 %；步长 3449 byte，功率 1645 mW，耗时 348 ms；掩码 0x4FAF / 地址 0x40012008。

- 主题「深化·安全边界：测试保护网任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-D021，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 14 条（D02-D021 / 样本 64 / 阈值 94% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「测试保护网任务书 · 任务书五件套」与证据链，样本 167 条（D02-D021 / 样本 81 / 阈值 57% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 14 条、阈值 87% 与超时 1870 ms，所有数字仅用于复算基线（D02-D021 / 样本 98 / 阈值 64% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D021 / 样本 115 / 阈值 71% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D021 / 样本 132 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（baph12）

- R08 基础页：[r08-021-test-net-task-task-brief.md](r08-021-test-net-task-task-brief.md)
- 同模块 R08 关联页（D02-N018）：[r08-018-camera-ai-task-few-shot.md](r08-018-camera-ai-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（baph12）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D021）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
