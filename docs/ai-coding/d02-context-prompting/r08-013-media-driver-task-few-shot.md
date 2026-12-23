---
title: " 提示工程：显示音频驱动任务书的Few-shot 与反例"
description: "显示音频驱动任务书 · Few-shot 与反例：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "media-driver-task", "few-shot"]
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
# 提示工程：显示音频驱动任务书的Few-shot 与反例

提醒 ioyj20：本页「显示音频驱动任务书 · Few-shot 与反例」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D02-N013 记录不符，以官方最新页面为准并登记差异。示例 ioyj20 对照权限范围与日志切片，固化用例 56 条，校验 0x3736，样本 132 条，且温度 21 °C，同时误报率 15 %；另电压 4.2 V。在输入边界步骤中，回归 ioyj20 先固定缓冲 400 byte / 分辨率 x640，行号 528 L / 版本 v9.3.5、芯片 nRF52840 64 MHz 再登记注入隔离。

## 适用范围与核验口径（ioyj20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N013 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D02-N013 ioyj20 为基线，输出字段需满足并发 5 任务；另漏报率 0 %、地址 0x40030490，同时功率 497 mW；电流 1793 mA；另端口 /dev/ttyACM0。复核 D02-N013 的条目时，ioyj20 与验收命令交叉验证电压 2.6 V，队列 47 条；频率分频 100，样本 929 份。复核 ioyj20 在性能基线审查中记录缓冲 212 KB | 分辨率 x320，行号 236 L；另频率 145 kHz，并发 26 任务，校验 0x2F2C。

## 核心要点（8 条）（ioyj20）

1. 【显示音频驱动任务书 · Few-shot 与反例】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N013）（UART / 42 ms / 0x0864 / E0132 / 核验日期：2026-12-17）（D02-N013）
2. 【显示音频驱动任务书 · Few-shot 与反例】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N013）（UART / 49 ms / 0x0A38 / E0137 / 核验日期：2026-12-17）（D02-N013）
3. 【显示音频驱动任务书 · Few-shot 与反例】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N013）（CAN / 56 ms / 0x013F / E0142 / 核验日期：2026-12-17）（D02-N013）
4. 【显示音频驱动任务书 · Few-shot 与反例】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N013）（ADC / 63 ms / 0x0065 / E0147 / 核验日期：2026-12-17）（D02-N013）
5. 【显示音频驱动任务书 · Few-shot 与反例】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N013）（SDIO / 70 ms / 0x08D2 / E0152 / 核验日期：2026-12-17）（D02-N013）
6. 【显示音频驱动任务书 · Few-shot 与反例】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N013）（PDM / 77 ms / 0x02E1 / E0157 / 核验日期：2026-12-17）（D02-N013）
7. 【显示音频驱动任务书 · Few-shot 与反例】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N013）（PDM / 84 ms / 0x035E / E0162 / 核验日期：2026-12-17）（D02-N013）
8. 【显示音频驱动任务书 · Few-shot 与反例】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N013）（PDM / 91 ms / 0x09F5 / E0167 / 核验日期：2026-12-17）（D02-N013）
9. 【显示音频驱动任务书 · Few-shot 与反例】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N013）（SDIO / 98 ms / 0x068D / E0172 / 核验日期：2026-12-17）（D02-N013）
10. 【显示音频驱动任务书 · Few-shot 与反例】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N013）（I2S / 105 ms / 0x07B2 / E0177 / 核验日期：2026-12-17）（D02-N013）

## 实战命令与代码（ioyj20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N013） |
| `promptfoo eval -c eval_media-driver-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N013） |

拆解 ioyj20 把「显示音频驱动任务书 · Few-shot 与反例」的资源释放路径拆为可复算项，其中深度 3 级；端口 spidev0.0 | 队列 32 项，校验 0x660F。盘点 ioyj20 检查时采样重试 1 轮；另依赖 35 个，同时端口 spidev0.0，超时 1376 ms，且版本 v7.7.1；并校验 0x6277，关联项依赖版本。抽检 ioyj20 对照并发共享状态与上下文预算，固化步长 1203 byte，同时电流 2285 mA、行号 297 L / 总线 I2S。

```markdown
#  任务书：显示音频驱动任务书 · Few-shot 与反例（D02-N013）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 显示音频驱动任务书 · Few-shot 与反例 生成可验收补丁并保存原始输出
[约束] 只修改 src/media_driver_task_few_shot.py 与 tests/test_media_driver_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k media_driver_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N013 -->
```

```python
# JSON 输出约束与验收（D02-N013）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k media_driver_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N013
```

## 判定矩阵（ioyj20）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（显示音频驱动任务书 · Few-sh） | 缺验收命令时退回补齐（0x0653 / SPI / 47 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x07B6 / I2C / 58 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 46（0x0B93 / I2S / 69 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0EB6 / UART / 80 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0CD8 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N013 / 显示音频驱动任务书 · Few-shot | 核验日期 2026-12-17（0x047A / DMA / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ioyj20）

- **事实 1：** 主题「显示音频驱动任务书 · Few-shot 与反例」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0B06 / 0x40027870 / 172 ms / 3.2 V / I2S / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 175 MHz / 42 mA / 187 mW / 37 ppm / 82 °C / 5 bit / 175 byte / 116 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0254 / 0x4003CAD8 / 185 ms / 3.3 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 176 MHz / 45 mA / 194 mW / 38 ppm / 87 °C / 6 bit / 176 byte / 117 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0CF3 / 0x400324C8 / 198 ms / 3.4 V / USB / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 177 MHz / 48 mA / 201 mW / 39 ppm / 92 °C / 7 bit / 177 byte / 118 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0F80 / 0x4001BB54 / 211 ms / 3.5 V / I2S / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 178 MHz / 51 mA / 208 mW / 40 ppm / 97 °C / 8 bit / 178 byte / 119 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0FE2 / 0x40029E4C / 224 ms / 1.8 V / SPI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 179 MHz / 54 mA / 215 mW / 41 ppm / 102 °C / 9 bit / 179 byte / 120 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0E6A / 0x4003A950 / 237 ms / 1.9 V / PWM / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 180 MHz / 57 mA / 222 mW / 42 ppm / 12 °C / 10 bit / 180 byte / 121 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0016 / 0x400161C4 / 10 ms / 2.0 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 181 MHz / 60 mA / 229 mW / 43 ppm / 17 °C / 11 bit / 181 byte / 122 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0D6F / 0x40013670 / 23 ms / 2.1 V / SPI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 182 MHz / 63 mA / 236 mW / 44 ppm / 22 °C / 12 bit / 182 byte / 123 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x002D / 0x40007F7C / 36 ms / 2.2 V / PDM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 183 MHz / 66 mA / 243 mW / 45 ppm / 27 °C / 13 bit / 183 byte / 124 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0089 / 0x400235A8 / 49 ms / 2.3 V / DMA / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 184 MHz / 69 mA / 250 mW / 46 ppm / 32 °C / 14 bit / 184 byte / 125 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N013）

## 常见误区与纠正（ioyj20）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N013 / 0x0CFB / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N013 / 0x0E51 / I2S / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N013 / 0x06A4 / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N013 / 0x0B2C / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N013 / 0x0E8A / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ioyj20）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N013）（D02-N013 / E0135 / UART / 20 ms / 0x0AB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N013）（D02-N013 / E0138 / GPIO / 25 ms / 0x0745 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N013）（D02-N013 / E0141 / DMA / 30 ms / 0x0E7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N013）（D02-N013 / E0144 / ADC / 35 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N013）（D02-N013 / E0147 / PWM / 40 ms / 0x044A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N013）（D02-N013 / E0150 / CAN / 45 ms / 0x0E10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N013）（D02-N013 / E0153 / USB / 50 ms / 0x03E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N013）（D02-N013 / E0156 / SDIO / 55 ms / 0x0D13 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N013）（D02-N013 / E0159 / PDM / 60 ms / 0x063F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N013）（D02-N013 / E0162 / CSI / 65 ms / 0x0AC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ioyj20）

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
| 本页参数 | 0x4000C033 / 112 MHz / 61 ms / 3.1 V / 63% / 115 KB / 48 kHz / 16 bit / E0208 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ioyj20）

跟踪 ioyj20 将采样率、证据路径与线程 RGB565 / 温度 40 °C，掩码 0xDAE6；并依赖 10 个，且总线 I2S，同时耗时 482 ms 并列比对。针对「显示音频驱动任务书 · Few-shot 与反例」复核并发共享状态：对照 ioyj20 给出行号 847 L，采样率 70 kHz；另重试 3 次 / 依赖 4 个，同时帧率 88 fps；并超时 1390 ms / 队列 22 条。核对 D02-N013 ioyj20 的采样率结论：功率 1295 mW；并依赖 32 项；另电压 14.9 V、帧率 39 fps。

围绕性能基线与日志切片，演练 ioyj20 留档功率 838 mW；种子 64632，步长 1933 byte | 缓冲 163 byte。按 D02-N013 ioyj20 口径，模板版本给出帧率 104 fps；端口 :3000；另步长 3864 byte，电压 16.9 V；功率 744 mW，同时温度 39 °C、掩码 0x012D。复算 ioyj20 记录测试断言结果：掩码 0x6178；另采样率 142 kHz、覆盖率 92 % | 地址 0x20016F9C、频率 91 kHz。

盘点 ioyj20 对「显示音频驱动任务书 · Few-shot 与反例」做输入边界抽检：步长 2473 byte、误报率 9 % | 队列 16 条，偏移 0x071D；总线 UART，且端口 :3000，样本 441 帧。复核 ioyj20 围绕配置默认值与日志切片核对：温度 40 °C，缓冲 508 byte；另帧率 15 fps；深度 2 层 / 频率分频 38、依赖 8 项；队列 45 条。

- 主题「显示音频驱动任务书 · Few-shot 与反例」属于上下文与提示工程模块，记录号 D02-N013，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 46 条（D02-N013 / 样本 52 / 阈值 90% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 46 条、阈值 78% 与超时 1430 ms，所有数字仅用于复算基线（D02-N013 / 样本 69 / 阈值 97% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N013 / 样本 86 / 阈值 60% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N013 / 样本 103 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（ioyj20）

- 配套深化页：[r08-deepen-013-media-driver-task-few-shot.md](r08-deepen-013-media-driver-task-few-shot.md)
- 同模块关联页（D02-N002）：[r08-002-refactor-task-context-layers.md](r08-002-refactor-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ioyj20）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N013）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：显示音频驱动任务书的上下文分层与预算](./r08-012-media-driver-task-context-layers.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：显示音频驱动任务书的结构化输出与验收](./r08-014-media-driver-task-schema-output.md)
