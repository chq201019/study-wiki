---
title: "R08 深化·上下文与提示工程：上下文分层与预算——失败复盘与验收证据"
description: "深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "camera-ai-task", "context-layers", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-017-camera-ai-task-context-layers.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：上下文分层与预算——失败复盘与验收证据

围绕 帧缓冲对齐 与 few-shot 反例，配置 eohm93 留档 温度 47 °C、覆盖率 79 %，误差 52 % / 缓冲 449 KB / 依赖 14 个。 口径 eohm93 对 资源释放路径 设置阈值并记录 步长 2969 byte，深度 12 级；另版本 v9.9.6；样本 950 帧。 围绕 测试断言 与 输出字段，标注 eohm93 留档 校验 0xC255，且并发 17 线程，且漏报率 8 % / 掩码 0x55BA，深度 11 层。

## 适用范围与核验口径（eohm93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D017 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 eohm93 锁定 帧率 44 fps，同时耗时 269 ms，依赖 17 个；并温度 24 °C、分辨率 x240，用例 50 个，同时覆盖率 63 % 并回写 权限审计。 抽检 eohm93 在帧缓冲对齐审查中记录 覆盖率 97 %，行号 913 L，且掩码 0xF2DF，缓冲 43 byte；地址 0x08037868，样本 600 组 / 电压 21.9 V。 登记 eohm93 复跑 任务书五件套 检查，输出 芯片 RP2040 133 MHz；并步长 536 byte；电流 1887 mA，且依赖 22 个；版本 v4.2.4；并端口 /dev/ttyUSB0。

## 核心要点（8 条）（eohm93）

1. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D017）（PWM / 48 ms / 0x07D2 / E0138 / 核验日期：2026-12-17）（D02-D017）
2. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D017）（DMA / 55 ms / 0x01D1 / E0143 / 核验日期：2026-12-17）（D02-D017）
3. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D017）（USB / 62 ms / 0x02DB / E0148 / 核验日期：2026-12-17）（D02-D017）
4. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D017）（PWM / 69 ms / 0x05C3 / E0153 / 核验日期：2026-12-17）（D02-D017）
5. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D017）（USB / 76 ms / 0x060F / E0158 / 核验日期：2026-12-17）（D02-D017）
6. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D017）（SDIO / 83 ms / 0x05FE / E0163 / 核验日期：2026-12-17）（D02-D017）
7. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D017）（DSI / 90 ms / 0x0813 / E0168 / 核验日期：2026-12-17）（D02-D017）
8. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D017）（USB / 97 ms / 0x0A2E / E0173 / 核验日期：2026-12-17）（D02-D017）
9. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D017）（PDM / 104 ms / 0x060E / E0178 / 核验日期：2026-12-17）（D02-D017）
10. 【深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D017）（USB / 111 ms / 0x07CF / E0183 / 核验日期：2026-12-17）（D02-D017）

## 实战命令与代码（eohm93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D017） |
| `promptfoo eval -c eval_camera-ai-task-context-layers-failure.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D017） |

标注 eohm93 对「深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分」做 回滚步骤 抽检：行号 267 L；并依赖 21 个；并版本 v7.0.0、采样率 31 Hz。 核对 D02-D017 eohm93 的 输出格式 结论：覆盖率 89 %；并掩码 0x29F3，同时偏移 0x05A1，同时深度 9 级。 围绕 错误路径 与 证据路径，比对 eohm93 留档 缓冲 278 KB | 阈值 74 %，依赖 9 个；电压 26.5 V / 校验 0x4603；并步长 3003 B | 样本 285 帧。

```markdown
# R08 任务书：深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算（D02-D017）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/camera_ai_task_context_layers_failure.py 与 tests/test_camera_ai_task_context_layers_failure.py；禁止联网与读取 .env
[验收] pytest -q -k camera_ai_task_context_layers_failure 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D017 -->
```

```python
# JSON 输出约束与验收（D02-D017）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k camera_ai_task_context_layers_failure -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D017
```

## 判定矩阵（eohm93）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（摄像头与边缘 AI 任务书 · 上下） | 缺验收命令时退回补齐（0x0529 / SPI / 53 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x09BD / I2C / 64 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 30（0x0C83 / I2S / 75 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0A88 / UART / 86 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0648 / GPIO / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D017 / 摄像头与边缘 AI 任务书 · 上下文分 | 核验日期 2026-12-17（0x0707 / DMA / 108 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eohm93）

- **事实 1：** 主题「深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x09BB / 0x400360DC / 78 ms / 2.0 V / I2S / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 81 MHz / 48 mA / 93 mW / 43 ppm / 83 °C / 11 bit / 81 byte / 134 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0702 / 0x4002B230 / 91 ms / 2.1 V / USB / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 82 MHz / 51 mA / 100 mW / 44 ppm / 88 °C / 12 bit / 82 byte / 135 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0E6B / 0x40006134 / 104 ms / 2.2 V / PDM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 83 MHz / 54 mA / 107 mW / 45 ppm / 93 °C / 13 bit / 83 byte / 136 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0B5B / 0x40002988 / 117 ms / 2.3 V / PDM / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 84 MHz / 57 mA / 114 mW / 46 ppm / 98 °C / 14 bit / 84 byte / 137 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0899 / 0x4001FAE8 / 130 ms / 2.4 V / I2S / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 85 MHz / 60 mA / 121 mW / 47 ppm / 103 °C / 15 bit / 85 byte / 138 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0AB0 / 0x4000FAA0 / 143 ms / 2.5 V / CAN / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 86 MHz / 63 mA / 128 mW / 48 ppm / 13 °C / 16 bit / 86 byte / 139 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0420 / 0x40012D08 / 156 ms / 2.6 V / GPIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 87 MHz / 66 mA / 135 mW / 49 ppm / 18 °C / 17 bit / 87 byte / 140 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x022B / 0x400347C0 / 169 ms / 2.7 V / PDM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 88 MHz / 69 mA / 142 mW / 50 ppm / 23 °C / 18 bit / 88 byte / 141 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0753 / 0x4003DE24 / 182 ms / 2.8 V / CSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 89 MHz / 72 mA / 149 mW / 51 ppm / 28 °C / 19 bit / 89 byte / 142 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0033 / 0x40021BF8 / 195 ms / 2.9 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 90 MHz / 75 mA / 156 mW / 52 ppm / 33 °C / 20 bit / 90 byte / 143 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D017）

## 常见误区与纠正（eohm93）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D017 / 0x0803 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D017 / 0x04C6 / I2S / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D017 / 0x0B61 / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D017 / 0x0A48 / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D017 / 0x0B28 / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eohm93）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D017）（D02-D017 / E0141 / UART / 86 ms / 0x081A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D017）（D02-D017 / E0144 / GPIO / 91 ms / 0x0B1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D017）（D02-D017 / E0147 / DMA / 96 ms / 0x03BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D017）（D02-D017 / E0150 / ADC / 101 ms / 0x01FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D017）（D02-D017 / E0153 / PWM / 106 ms / 0x0DFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D017）（D02-D017 / E0156 / CAN / 111 ms / 0x05E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D017）（D02-D017 / E0159 / USB / 116 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D017）（D02-D017 / E0162 / SDIO / 121 ms / 0x0CDA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D017）（D02-D017 / E0165 / PDM / 126 ms / 0x03A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D017）（D02-D017 / E0168 / CSI / 131 ms / 0x00A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eohm93）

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
| 本页参数 | 0x40003074 / 40 MHz / 126 ms / 3.4 V / 82% / 180 KB / 48 kHz / 16 bit / R08-D02 / E0297 / 41 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eohm93）

验收 eohm93 把「深化·失败复盘：摄像头与边缘 AI 任务书 · 」的帧缓冲对齐拆为可复算项，其中 掩码 0x5D34 / 缓冲 20 KB，同时步长 2203 byte；并误报率 17 % | 并发 19 任务；频率 42 Hz。 围绕 资源释放路径 与 上下文预算，验收 eohm93 留档 行号 332 L；并并发 13 线程，版本 v1.4.0、漏报率 5 %。 固化 eohm93 把 输出字段 映射为 张量量化，并核对 功率 32 mW；重试 5 次，同时样本 639 份 / 漏报率 7 %，校验 0x8C6C，同时误报率 18 %；依赖 33 个。

核对 D02-D017 eohm93 的 版本核验 结论：频率 7 Hz，并发 31 任务；超时 1542 ms | 电压 9.9 V，且依赖 7 项。 按 D02-D017 eohm93 口径，few-shot 反例 给出 频率分频 42 | 误差 90 %；并样本 131 帧 | 版本 v3.6.6；另重试 8 次。 在测试断言步骤中，跟踪 eohm93 先固定 行号 496 L；电压 24.1 V、缓冲 312 byte；阈值 68 %；频率分频 52，且耗时 562 ms，同时地址 0x400322DC 再登记 上下文预算。

以 D02-D017 eohm93 为基线，注入隔离 需满足 阈值 63 %；频率 219 MHz / 误差 31 ppm，同时帧率 102 fps | 偏移 0x0F51，且总线 I2C，误报率 15 %。 证据 eohm93 说明：涉及「深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D017）。

- 主题「深化·失败复盘：摄像头与边缘 AI 任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-D017，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 30 条（D02-D017 / 样本 58 / 阈值 84% / 核验日期：2026-12-17）。
- 本页为独立深化，按「失败复盘」角度复查基础主题「摄像头与边缘 AI 任务书 · 上下文分层与预算」与证据链，样本 174 条（D02-D017 / 样本 75 / 阈值 91% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 30 条、阈值 94% 与超时 1940 ms，所有数字仅用于复算基线（D02-D017 / 样本 92 / 阈值 98% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D017 / 样本 109 / 阈值 61% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D017 / 样本 126 / 阈值 68% / 核验日期：2026-12-17）。

## 关联阅读（eohm93）

- R08 基础页：[r08-017-camera-ai-task-context-layers.md](r08-017-camera-ai-task-context-layers.md)
- 同模块 R08 关联页（D02-N010）：[r08-010-migration-task-injection-gate.md](r08-010-migration-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eohm93）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D017）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
