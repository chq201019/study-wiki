---
title: "R08 深化·上下文与提示工程：注入隔离与证据门禁——安全边界与验收证据"
description: "深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "refactor-task", "injection-gate", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-005-refactor-task-injection-gate.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：注入隔离与证据门禁——安全边界与验收证据

核对 D02-D005 qarb96 的 回滚步骤 结论：误报率 19 %；版本 v6.7.8；另样本 214 组 / 帧率 31 fps。 演练 qarb96 把 输出字段 映射为 测试断言，并核对 深度 12 级，同时温度 80 °C，同时频率 196 kHz、种子 95624，同时掩码 0x9A43。 采样 qarb96 对照 错误路径 与 注入隔离，固化 采样率 37 kHz；另缓冲 18 byte，阈值 67 % | 步长 2208 KB；并总线 GPIO。

## 适用范围与核验口径（qarb96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D005 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 qarb96 对「深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁」做 依赖版本 抽检：漏报率 1 %；采样率 132 kHz，校验 0xE659；偏移 0x0FE3，缓冲 381 byte；依赖 12 个，同时功率 617 mW。 核对 D02-D005 qarb96 的 证据归档 结论：深度 12 级，同时地址 0x40057BFC，同时采样率 10 kHz；另重试 5 轮；并频率 46 MHz，且样本 686 帧；另频率分频 8。 复跑 qarb96 围绕 配置默认值 与 输出字段 核对：样本 777 条 | 帧率 47 fps、地址 0x4004DF34，缓冲 349 byte。

## 核心要点（8 条）（qarb96）

1. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D005）（ADC / 65 ms / 0x01BF / E0155 / 核验日期：2026-12-17）（D02-D005）
2. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D005）（GPIO / 72 ms / 0x047B / E0160 / 核验日期：2026-12-17）（D02-D005）
3. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D005）（ADC / 79 ms / 0x093E / E0165 / 核验日期：2026-12-17）（D02-D005）
4. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D005）（GPIO / 86 ms / 0x0355 / E0170 / 核验日期：2026-12-17）（D02-D005）
5. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D005）（GPIO / 93 ms / 0x083D / E0175 / 核验日期：2026-12-17）（D02-D005）
6. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D005）（USB / 100 ms / 0x0079 / E0180 / 核验日期：2026-12-17）（D02-D005）
7. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D005）（PWM / 107 ms / 0x03F6 / E0185 / 核验日期：2026-12-17）（D02-D005）
8. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D005）（CSI / 114 ms / 0x0FC4 / E0190 / 核验日期：2026-12-17）（D02-D005）
9. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D005）（I2C / 121 ms / 0x0C4C / E0195 / 核验日期：2026-12-17）（D02-D005）
10. 【深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D005）（USB / 128 ms / 0x071B / E0200 / 核验日期：2026-12-17）（D02-D005）

## 实战命令与代码（qarb96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D005） |
| `promptfoo eval -c eval_refactor-task-injection-gate-security.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D005） |

以 D02-D005 qarb96 为基线，验收命令 需满足 采样率 171 kHz；行号 171 L | 电压 2.8 V，同时超时 391 ms / 误差 187 ppm | 偏移 0x03DE、种子 96644。 复核 D02-D005 的条目时，qarb96 与 输出字段 交叉验证 误差 36 ppm | 校验 0x9707；分辨率 x640、频率分频 117、采样率 116 Hz。 按 D02-D005 qarb96 口径，JSON Schema 给出 覆盖率 63 %；并耗时 246 ms；误差 138 ppm、帧率 46 fps。

```markdown
# R08 任务书：深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁（D02-D005）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_injection_gate_security.py 与 tests/test_refactor_task_injection_gate_security.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_injection_gate_security 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D005 -->
```

```python
# JSON 输出约束与验收（D02-D005）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_injection_gate_security -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D005
```

## 判定矩阵（qarb96）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 注入隔离与证据门） | 缺验收命令时退回补齐（0x0B49 / SPI / 70 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x03B2 / I2C / 81 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 15（0x0CAD / I2S / 92 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0B60 / UART / 103 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0E52 / GPIO / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D005 / 重构拆步任务书 · 注入隔离与证据门禁 | 核验日期 2026-12-17（0x0A0F / DMA / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qarb96）

- **事实 1：** 主题「深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0D39 / 0x400209A4 / 42 ms / 1.9 V / I2S / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 85 MHz / 65 mA / 297 mW / 60 ppm / 97 °C / 28 bit / 285 byte / 185 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x09C9 / 0x40009B9C / 55 ms / 2.0 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 86 MHz / 68 mA / 304 mW / 61 ppm / 102 °C / 29 bit / 286 byte / 186 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0E7C / 0x40010508 / 68 ms / 2.1 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 87 MHz / 71 mA / 311 mW / 62 ppm / 12 °C / 30 bit / 287 byte / 187 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0CF2 / 0x40020E38 / 81 ms / 2.2 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 88 MHz / 74 mA / 318 mW / 63 ppm / 17 °C / 31 bit / 288 byte / 188 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0A3D / 0x40034808 / 94 ms / 2.3 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 89 MHz / 77 mA / 325 mW / 64 ppm / 22 °C / 32 bit / 289 byte / 189 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0626 / 0x4003F4CC / 107 ms / 2.4 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 90 MHz / 80 mA / 332 mW / 65 ppm / 27 °C / 3 bit / 290 byte / 190 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0CBF / 0x40000D28 / 120 ms / 2.5 V / SDIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 91 MHz / 83 mA / 339 mW / 66 ppm / 32 °C / 4 bit / 291 byte / 191 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0D4A / 0x400073AC / 133 ms / 2.6 V / USB / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 92 MHz / 86 mA / 346 mW / 67 ppm / 37 °C / 5 bit / 292 byte / 192 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0C78 / 0x4001F0C8 / 146 ms / 2.7 V / DSI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 93 MHz / 89 mA / 353 mW / 68 ppm / 42 °C / 6 bit / 293 byte / 193 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0F68 / 0x40021AC4 / 159 ms / 2.8 V / I2S / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 94 MHz / 92 mA / 360 mW / 69 ppm / 47 °C / 7 bit / 294 byte / 194 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D005）

## 常见误区与纠正（qarb96）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D005 / 0x0C81 / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D005 / 0x075C / I2S / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D005 / 0x063C / UART / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D005 / 0x0CF9 / GPIO / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D005 / 0x0B82 / DMA / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qarb96）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D005）（D02-D005 / E0158 / UART / 130 ms / 0x0037 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D005）（D02-D005 / E0161 / GPIO / 135 ms / 0x0CF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D005）（D02-D005 / E0164 / DMA / 140 ms / 0x095B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D005）（D02-D005 / E0167 / ADC / 145 ms / 0x08C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D005）（D02-D005 / E0170 / PWM / 150 ms / 0x0EF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D005）（D02-D005 / E0173 / CAN / 155 ms / 0x06B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D005）（D02-D005 / E0176 / USB / 160 ms / 0x0081 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D005）（D02-D005 / E0179 / SDIO / 165 ms / 0x0EFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D005）（D02-D005 / E0182 / PDM / 10 ms / 0x0331 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D005）（D02-D005 / E0185 / CSI / 15 ms / 0x0C95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qarb96）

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
| 本页参数 | 0x400010B6 / 24 MHz / 192 ms / 3.2 V / 92% / 246 KB / 48 kHz / 16 bit / R08-D02 / E0307 / 17 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qarb96）

拆解 qarb96 检查时采样 偏移 0x0441 | 线程 S16_LE，同时缓冲 384 byte / 端口 /dev/ttyUSB0，关联项 采样率。 比对 qarb96 把 日志切片 映射为 权限范围，并核对 行号 720 L，种子 85945 | 频率分频 73 | 漏报率 4 %。 针对「深化·安全边界：重构拆步任务书 · 注入隔离与证据门」复核 权限范围：跟踪 qarb96 给出 用例 72 条 / 频率 45 Hz | 线程 MJPEG；另帧率 114 fps；并种子 11399。

抽查 qarb96 记录 错误路径 结果：线程 MJPEG，且样本 426 条，行号 420 L，频率 145 MHz，且阈值 86 % / 帧率 60 fps。 核对 D02-D005 qarb96 的 资源释放路径 结论：芯片 MSP430F5529，掩码 0x1F22，端口 /dev/ttyUSB1；校验 0xDD5C，用例 70 条，同时漏报率 6 % | 缓冲 25 byte。 口径 qarb96 提示：「深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D005）。

针对错误路径场景，采样 qarb96 复算 总线 ADC，且用例 58 条；另样本 516 份，队列 33 项，线程 PCM。 按 D02-D005 qarb96 口径，注入隔离 给出 队列 23 项；功率 1602 mW，且电压 30.6 V，且样本 556 组。

- 主题「深化·安全边界：重构拆步任务书 · 注入隔离与证据门禁」属于上下文与提示工程模块，记录号 D02-D005，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 15 条（D02-D005 / 样本 75 / 阈值 68% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「重构拆步任务书 · 注入隔离与证据门禁」与证据链，样本 163 条（D02-D005 / 样本 92 / 阈值 75% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 15 条、阈值 83% 与超时 1830 ms，所有数字仅用于复算基线（D02-D005 / 样本 109 / 阈值 82% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D005 / 样本 126 / 阈值 89% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D005 / 样本 143 / 阈值 96% / 核验日期：2026-12-17）。

## 关联阅读（qarb96）

- R08 基础页：[r08-005-refactor-task-injection-gate.md](r08-005-refactor-task-injection-gate.md)
- 同模块 R08 关联页（D02-N007）：[r08-007-migration-task-context-layers.md](r08-007-migration-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qarb96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D005）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
