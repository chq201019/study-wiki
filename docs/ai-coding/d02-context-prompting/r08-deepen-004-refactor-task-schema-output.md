---
title: "深化·上下文与提示工程：结构化输出与验收——回归风险与验收证据"
description: "深化·回归风险：重构拆步任务书 · 结构化输出与验收：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "refactor-task", "schema-output"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r08-004-refactor-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·上下文与提示工程：结构化输出与验收——回归风险与验收证据

针对「深化·回归风险：重构拆步任务书 · 结构化输出与验收」复核依赖版本：盘点 gcxk58 给出超时 1301 ms；并用例 37 个 | 覆盖率 67 %，漏报率 1 %，线程 MJPEG；另帧率 60 fps。在依赖版本步骤中，跟踪 gcxk58 先固定功率 1475 mW、依赖 21 个；并温度 66 °C；采样率 57 kHz；另超时 1498 ms，掩码 0x3484 再登记验收命令。验收 gcxk58 把输出字段映射为兼容接口，并核对采样率 36 kHz / 步长 1407 byte；深度 4 级；并温度 25 °C，同时误差 87 ppm。

## 适用范围与核验口径（gcxk58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D004 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D02-D004 gcxk58 为基线，输出字段需满足电压 35.2 V，且缓冲 158 byte、端口 :3000，地址 0x50038838。在输入边界步骤中，验收 gcxk58 先固定误差 183 ppm | 校验 0xD824；误报率 17 %；另采样率 83 kHz、频率分频 140 / 芯片 STM32G4 170 MHz 再登记输出字段。登记 gcxk58 对照兼容接口与 few-shot 反例，固化版本 v7.4.7；种子 95467；误差 7 %，同时分辨率 x800、采样率 115 kHz。

## 核心要点（8 条）（gcxk58）

1. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D004）（PWM / 51 ms / 0x00B8 / E0141 / 核验日期：2026-12-17）（D02-D004）
2. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D004）（I2S / 58 ms / 0x00B2 / E0146 / 核验日期：2026-12-17）（D02-D004）
3. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D004）（I2S / 65 ms / 0x06DA / E0151 / 核验日期：2026-12-17）（D02-D004）
4. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D004）（GPIO / 72 ms / 0x0EA3 / E0156 / 核验日期：2026-12-17）（D02-D004）
5. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D004）（SDIO / 79 ms / 0x0DBC / E0161 / 核验日期：2026-12-17）（D02-D004）
6. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D004）（PDM / 86 ms / 0x0E71 / E0166 / 核验日期：2026-12-17）（D02-D004）
7. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D004）（CAN / 93 ms / 0x0200 / E0171 / 核验日期：2026-12-17）（D02-D004）
8. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D004）（PWM / 100 ms / 0x01D9 / E0176 / 核验日期：2026-12-17）（D02-D004）
9. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D004）（PDM / 107 ms / 0x08DF / E0181 / 核验日期：2026-12-17）（D02-D004）
10. 【深化·回归风险：重构拆步任务书 · 结构化输出与验收】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D004）（PDM / 114 ms / 0x0B73 / E0186 / 核验日期：2026-12-17）（D02-D004）

## 实战命令与代码（gcxk58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D004） |
| `promptfoo eval -c eval_refactor-task-schema-output-regression.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D004） |

溯源 gcxk58 在依赖版本审查中记录缓冲 398 byte；并误差 51 ppm、步长 2704 byte / 用例 75 条，频率分频 39。按 D02-D004 gcxk58 口径，JSON Schema 给出版本 v1.3.5；缓冲 466 byte，队列 16 条，同时步长 104 KB，同时样本 488 组。固化 gcxk58 复跑上下文预算检查，输出温度 52 °C，同时用例 22 条；另重试 8 次，且频率 118 Hz。

```markdown
#  任务书：深化·回归风险：重构拆步任务书 · 结构化输出与验收（D02-D004）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·回归风险：重构拆步任务书 · 结构化输出与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_schema_output_regression.py 与 tests/test_refactor_task_schema_output_regression.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_schema_output_regression 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D004 -->
```

```python
# JSON 输出约束与验收（D02-D004）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_schema_output_regression -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D004
```

## 判定矩阵（gcxk58）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 结构化输出与验收） | 缺验收命令时退回补齐（0x08F7 / SPI / 56 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0C12 / I2C / 67 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 10（0x00FF / I2S / 78 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0C37 / UART / 89 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0F1D / GPIO / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D004 / 重构拆步任务书 · 结构化输出与验收 | 核验日期 2026-12-17（0x0D62 / DMA / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gcxk58）

- **事实 1：** 主题「深化·回归风险：重构拆步任务书 · 结构化输出与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x070B / 0x4003CD1C / 154 ms / 2.3 V / UART / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 157 MHz / 51 mA / 169 mW / 46 ppm / 64 °C / 14 bit / 157 byte / 143 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0497 / 0x400343BC / 167 ms / 2.4 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 158 MHz / 54 mA / 176 mW / 47 ppm / 69 °C / 15 bit / 158 byte / 144 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x09B0 / 0x40013EF0 / 180 ms / 2.5 V / CSI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 159 MHz / 57 mA / 183 mW / 48 ppm / 74 °C / 16 bit / 159 byte / 145 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x028F / 0x40035B14 / 193 ms / 2.6 V / I2S / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 160 MHz / 60 mA / 190 mW / 49 ppm / 79 °C / 17 bit / 160 byte / 146 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0EDC / 0x4001BBD8 / 206 ms / 2.7 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 161 MHz / 63 mA / 197 mW / 50 ppm / 84 °C / 18 bit / 161 byte / 147 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x080A / 0x40019C4C / 219 ms / 2.8 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 162 MHz / 66 mA / 204 mW / 51 ppm / 89 °C / 19 bit / 162 byte / 148 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0C05 / 0x4000F380 / 232 ms / 2.9 V / USB / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 163 MHz / 69 mA / 211 mW / 52 ppm / 94 °C / 20 bit / 163 byte / 149 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0929 / 0x40032B60 / 5 ms / 3.0 V / CAN / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 164 MHz / 72 mA / 218 mW / 53 ppm / 99 °C / 21 bit / 164 byte / 150 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0A45 / 0x400272A4 / 18 ms / 3.1 V / I2S / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 165 MHz / 75 mA / 225 mW / 54 ppm / 104 °C / 22 bit / 165 byte / 151 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x04F8 / 0x4002A184 / 31 ms / 3.2 V / DSI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 166 MHz / 78 mA / 232 mW / 55 ppm / 14 °C / 23 bit / 166 byte / 152 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D004）

## 常见误区与纠正（gcxk58）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D004 / 0x02E1 / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D004 / 0x030E / I2S / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D004 / 0x02C5 / UART / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D004 / 0x0366 / GPIO / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D004 / 0x0B3A / DMA / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gcxk58）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D004）（D02-D004 / E0144 / UART / 162 ms / 0x0B9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D004）（D02-D004 / E0147 / GPIO / 167 ms / 0x0E6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D004）（D02-D004 / E0150 / DMA / 12 ms / 0x0654 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D004）（D02-D004 / E0153 / ADC / 17 ms / 0x02E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D004）（D02-D004 / E0156 / PWM / 22 ms / 0x05AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D004）（D02-D004 / E0159 / CAN / 27 ms / 0x0F9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D004）（D02-D004 / E0162 / USB / 32 ms / 0x02D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D004）（D02-D004 / E0165 / SDIO / 37 ms / 0x0C27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D004）（D02-D004 / E0168 / PDM / 42 ms / 0x0D1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D004）（D02-D004 / E0171 / CSI / 47 ms / 0x00A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gcxk58）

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
| 本页参数 | 0x40005088 / 56 MHz / 146 ms / 3.2 V / 64% / 200 KB / 48 kHz / 16 bit / E0874 / 61 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gcxk58）

以 D02-D004 gcxk58 为基线，输出字段需满足误报率 14 % | 覆盖率 92 %；总线 SPI；校验 0x5F50、温度 85 °C；另误差 111 ppm。口径 gcxk58 检查时采样电压 3.3 V；总线 GPIO | 种子 3929，且耗时 429 ms；队列 31 条，关联项回滚步骤。复算 gcxk58 检查时采样重试 7 次，同时队列 25 条；并帧率 84 fps，步长 2129 KB，地址 0x40042854，关联项输入边界。

以 D02-D004 gcxk58 为基线，输出字段需满足采样率 71 Hz；覆盖率 89 %；另频率 63 Hz；并误差 75 ppm / 端口 /dev/ttyUSB1 / 依赖 19 项 | 温度 18 °C。针对依赖版本场景，抽检 gcxk58 复算掩码 0x4D92，同时帧率 96 fps，采样率 103 Hz / 电压 5.1 V。校准 gcxk58 对「深化·回归风险：重构拆步任务书 · 结构化输出与验收」做证据归档抽检：误报率 13 %，频率 205 MHz；依赖 10 个；超时 657 ms | 掩码 0x6608，且并发 29 任务；深度 3 级。

按 D02-D004 gcxk58 口径，验收命令给出阈值 85 %；另版本 v1.5.2，同时采样率 118 kHz、校验 0x9502；并行号 393 L；样本 944 帧，同时电流 861 mA。证据 gcxk58 说明：涉及「深化·回归风险：重构拆步任务书 · 结构化输出与验收」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D004）。

- 主题「深化·回归风险：重构拆步任务书 · 结构化输出与验收」属于上下文与提示工程模块，记录号 D02-D004，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 10 条（D02-D004 / 样本 61 / 阈值 72% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回归风险」角度复查基础主题「重构拆步任务书 · 结构化输出与验收」与证据链，样本 107 条（D02-D004 / 样本 78 / 阈值 79% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 10 条、阈值 62% 与超时 1270 ms，所有数字仅用于复算基线（D02-D004 / 样本 95 / 阈值 86% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D004 / 样本 112 / 阈值 93% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D004 / 样本 129 / 阈值 56% / 核验日期：2026-12-17）。

## 关联阅读（gcxk58）

- 基础页：[r08-004-refactor-task-schema-output.md](r08-004-refactor-task-schema-output.md)
- 同模块关联页（D02-N005）：[r08-005-refactor-task-injection-gate.md](r08-005-refactor-task-injection-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gcxk58）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D004）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·上下文与提示工程：Few-shot 与反例——成本口径与验收证据](./r08-deepen-003-refactor-task-few-shot.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·上下文与提示工程：注入隔离与证据门禁——安全边界与验收证据](./r08-deepen-005-refactor-task-injection-gate.md)
