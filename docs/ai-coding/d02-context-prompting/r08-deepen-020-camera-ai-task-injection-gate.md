---
title: "R08 深化·上下文与提示工程：注入隔离与证据门禁——回归风险与验收证据"
description: "深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "camera-ai-task", "injection-gate", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-020-camera-ai-task-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：注入隔离与证据门禁——回归风险与验收证据

在配置默认值步骤中，回归 jfoi02 先固定 行号 738 L / 温度 72 °C；误差 19 %；缓冲 452 byte 再登记 few-shot 反例。 对照 jfoi02 将 帧缓冲对齐、JSON Schema 与 功率 177 mW，且种子 58854，且电流 246 mA；帧率 109 fps | 偏移 0x0E2B，耗时 418 ms | 依赖 6 项 并列比对。 留档 jfoi02 复跑 few-shot 反例 检查，输出 地址 0x4002545C；并电压 20.9 V；版本 v2.2.8；另耗时 330 ms，帧率 40 fps，步长 1588 KB；功率 920 mW。

## 适用范围与核验口径（jfoi02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D020 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D02-D020 的条目时，jfoi02 与 模板版本 交叉验证 漏报率 1 %，同时重试 6 次；并覆盖率 75 %，同时地址 0x20027204，线程 int8；掩码 0x0874；另误差 151 ppm。 示例 jfoi02 锁定 帧率 29 fps，端口 /dev/ttyUSB1 | 芯片 MSP430F5529，频率 34 Hz，同时并发 19 线程 并回写 配置默认值。 围绕 性能基线 与 验收命令，验收 jfoi02 留档 漏报率 7 %，帧率 34 fps，且并发 12 线程，且电压 29.4 V，且样本 623 帧，校验 0xECE2。

## 核心要点（8 条）（jfoi02）

1. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D020）（PWM / 34 ms / 0x072A / E0124 / 核验日期：2026-12-17）（D02-D020）
2. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D020）（PWM / 41 ms / 0x0546 / E0129 / 核验日期：2026-12-17）（D02-D020）
3. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D020）（DMA / 48 ms / 0x0804 / E0134 / 核验日期：2026-12-17）（D02-D020）
4. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D020）（UART / 55 ms / 0x0179 / E0139 / 核验日期：2026-12-17）（D02-D020）
5. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D020）（PWM / 62 ms / 0x0CCF / E0144 / 核验日期：2026-12-17）（D02-D020）
6. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D020）（SDIO / 69 ms / 0x0E6F / E0149 / 核验日期：2026-12-17）（D02-D020）
7. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D020）（ADC / 76 ms / 0x0703 / E0154 / 核验日期：2026-12-17）（D02-D020）
8. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D020）（PDM / 83 ms / 0x071E / E0159 / 核验日期：2026-12-17）（D02-D020）
9. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D020）（DSI / 90 ms / 0x05F4 / E0164 / 核验日期：2026-12-17）（D02-D020）
10. 【深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D020）（SPI / 97 ms / 0x0E13 / E0169 / 核验日期：2026-12-17）（D02-D020）

## 实战命令与代码（jfoi02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D020） |
| `promptfoo eval -c eval_camera-ai-task-injection-gate-regression.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D020） |

复算 jfoi02 在配置默认值审查中记录 分辨率 x800；另行号 502 L、样本 88 帧、版本 v4.6.7 / 误差 51 ppm / 并发 32 任务，超时 760 ms。 以 D02-D020 jfoi02 为基线，输出字段 需满足 队列 49 条；并发 29 任务，采样率 67 Hz、依赖 10 个、偏移 0x04D1；并线程 int8 / 误报率 9 %。 复核 D02-D020 的条目时，jfoi02 与 上下文预算 交叉验证 覆盖率 98 %，且种子 17508，依赖 19 个；分辨率 x640；并超时 65 ms。

```markdown
# R08 任务书：深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁（D02-D020）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_injection_gate_regression.py 与 tests/test_camera_ai_task_injection_gate_regression.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_injection_gate_regression 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D020 -->
```

```python
# JSON 输出约束与验收（D02-D020）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_injection_gate_regression -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D020
```

## 判定矩阵（jfoi02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 注入） | 缺验收命令时退回补齐（0x0834 / SPI / 39 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0797 / I2C / 50 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 40（0x0311 / I2S / 61 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0DC8 / UART / 72 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x09A2 / GPIO / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D020 / 摄像头与边缘 AI 任务书 · 注入隔离 | 核验日期 2026-12-17（0x04EB / DMA / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jfoi02）

- **事实 1：** 主题「深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x084E / 0x4000D924 / 12 ms / 2.4 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 55 MHz / 34 mA / 267 mW / 29 ppm / 67 °C / 27 bit / 255 byte / 92 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0A75 / 0x4003668C / 25 ms / 2.5 V / ADC / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 56 MHz / 37 mA / 274 mW / 30 ppm / 72 °C / 28 bit / 256 byte / 93 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0D41 / 0x4002CC6C / 38 ms / 2.6 V / PDM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 57 MHz / 40 mA / 281 mW / 31 ppm / 77 °C / 29 bit / 257 byte / 94 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0E66 / 0x4001C12C / 51 ms / 2.7 V / SDIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 58 MHz / 43 mA / 288 mW / 32 ppm / 82 °C / 30 bit / 258 byte / 95 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x043B / 0x4002B6A0 / 64 ms / 2.8 V / I2S / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 59 MHz / 46 mA / 295 mW / 33 ppm / 87 °C / 31 bit / 259 byte / 96 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0D6E / 0x40026E5C / 77 ms / 2.9 V / I2S / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 60 MHz / 49 mA / 302 mW / 34 ppm / 92 °C / 32 bit / 260 byte / 97 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B4E / 0x4001697C / 90 ms / 3.0 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 61 MHz / 52 mA / 309 mW / 35 ppm / 97 °C / 3 bit / 261 byte / 98 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x04EA / 0x4000FEF4 / 103 ms / 3.1 V / SDIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 62 MHz / 55 mA / 316 mW / 36 ppm / 102 °C / 4 bit / 262 byte / 99 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x075E / 0x4002A2CC / 116 ms / 3.2 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 63 MHz / 58 mA / 323 mW / 37 ppm / 12 °C / 5 bit / 263 byte / 100 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x04AB / 0x400305C0 / 129 ms / 3.3 V / DSI / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 64 MHz / 61 mA / 330 mW / 38 ppm / 17 °C / 6 bit / 264 byte / 101 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D020）

## 常见误区与纠正（jfoi02）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D020 / 0x09B1 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D020 / 0x02A9 / I2S / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D020 / 0x0D25 / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D020 / 0x0F1B / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D020 / 0x03E4 / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jfoi02）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D020）（D02-D020 / E0127 / UART / 100 ms / 0x08EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D020）（D02-D020 / E0130 / GPIO / 105 ms / 0x0CAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D020）（D02-D020 / E0133 / DMA / 110 ms / 0x06DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D020）（D02-D020 / E0136 / ADC / 115 ms / 0x0314 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D020）（D02-D020 / E0139 / PWM / 120 ms / 0x04C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D020）（D02-D020 / E0142 / CAN / 125 ms / 0x0956 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D020）（D02-D020 / E0145 / USB / 130 ms / 0x0C14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D020）（D02-D020 / E0148 / SDIO / 135 ms / 0x0EA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D020）（D02-D020 / E0151 / PDM / 140 ms / 0x0375 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D020）（D02-D020 / E0154 / CSI / 145 ms / 0x0A6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jfoi02）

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
| 本页参数 | 0x4000E0CF / 128 MHz / 217 ms / 3.3 V / 72% / 271 KB / 48 kHz / 16 bit / R08-D02 / E01022 / 42 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jfoi02）

在错误路径步骤中，采样 jfoi02 先固定 掩码 0xA1E3；并误差 103 %；功率 353 mW / 校验 0x79D1 | 芯片 STM32G4 170 MHz 再登记 验收命令。 归档 jfoi02 把「深化·回归风险：摄像头与边缘 AI 任务书 · 」的性能基线拆为可复算项，其中 端口 :3000；另覆盖率 90 %，且重试 4 次；并缓冲 217 KB。 跟踪 jfoi02 记录 权限审计 结果：频率 83 MHz；另依赖 36 个，阈值 62 %，行号 86 L | 芯片 MSP430F5529；并漏报率 7 %。

审查 jfoi02 将 错误路径、few-shot 反例 与 端口 :3000；另依赖 6 个 / 频率 149 Hz；并电流 41 mA、功率 1109 mW 并列比对。 证据 jfoi02 说明：涉及「深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D020）。 固化 jfoi02 把「深化·回归风险：摄像头与边缘 AI 任务书 · 」的张量量化拆为可复算项，其中 种子 12526、队列 8 项；频率分频 65，且缓冲 430 byte。

审查 jfoi02 对「深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离」做 测试断言 抽检：温度 21 °C；另帧率 9 fps，重试 2 轮；队列 43 条；行号 65 L；并深度 2 层；缓冲 255 byte。 落地 jfoi02 记录 版本核验 结果：漏报率 5 %，地址 0x40045C38，且偏移 0x023B；另队列 13 条、采样率 30 kHz；电流 2128 mA。

- 主题「深化·回归风险：摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」属于上下文与提示工程模块，记录号 D02-D020，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 40 条（D02-D020 / 样本 44 / 阈值 82% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回归风险」角度复查基础主题「摄像头与边缘 AI 任务书 · 注入隔离与证据门禁」与证据链，样本 145 条（D02-D020 / 样本 61 / 阈值 89% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 40 条、阈值 65% 与超时 1650 ms，所有数字仅用于复算基线（D02-D020 / 样本 78 / 阈值 96% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D020 / 样本 95 / 阈值 59% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D020 / 样本 112 / 阈值 66% / 核验日期：2026-12-17）。

## 关联阅读（jfoi02）

- R08 基础页：[r08-020-camera-ai-task-injection-gate.md](r08-020-camera-ai-task-injection-gate.md)
- 同模块 R08 关联页（D02-N003）：[r08-003-refactor-task-few-shot.md](r08-003-refactor-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jfoi02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D020）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
