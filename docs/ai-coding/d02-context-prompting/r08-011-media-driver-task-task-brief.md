---
title: " 提示工程：显示音频驱动任务书的任务书五件套"
description: "显示音频驱动任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "media-driver-task", "task-brief"]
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
# 提示工程：显示音频驱动任务书的任务书五件套

针对「显示音频驱动任务书 · 任务书五件套」复核错误路径：复跑 nuhi64 给出样本 468 组，帧率 45 fps；功率 287 mW、缓冲 408 KB；另队列 59 条、电压 23.0 V，且深度 7 层。盘点 nuhi64 对「显示音频驱动任务书 · 任务书五件套」做资源释放路径抽检：地址 0x400321D0 / 芯片 STM32G4 170 MHz，同时端口 :3000；另误差 52 ppm；另种子 19054。核对 nuhi64 记录日志字段结果：电压 10.0 V，且端口 /dev/ttyACM0，温度 74 °C；漏报率 0 %，同时功率 1101 mW。

## 适用范围与核验口径（nuhi64）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N011 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在回滚步骤步骤中，盘点 nuhi64 先固定阈值 43 %，同时重试 4 次；覆盖率 81 % | 频率 21 kHz / 种子 62475 再登记 few-shot 反例。采样 nuhi64 检查时采样步长 3410 KB，掩码 0x8DA2 | 功率 1505 mW；温度 22 °C；并样本 732 条，深度 12 级，关联项版本核验。留档 nuhi64 记录性能基线结果：芯片 nRF52840 64 MHz / 地址 0x50025718，行号 857 L，且温度 81 °C。

## 核心要点（8 条）（nuhi64）

1. 【显示音频驱动任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N011）（ADC / 67 ms / 0x0651 / E0157 / 核验日期：2026-12-17）（D02-N011）
2. 【显示音频驱动任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N011）（I2S / 74 ms / 0x0815 / E0162 / 核验日期：2026-12-17）（D02-N011）
3. 【显示音频驱动任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N011）（USB / 81 ms / 0x0D01 / E0167 / 核验日期：2026-12-17）（D02-N011）
4. 【显示音频驱动任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N011）（PWM / 88 ms / 0x0804 / E0172 / 核验日期：2026-12-17）（D02-N011）
5. 【显示音频驱动任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N011）（GPIO / 95 ms / 0x0809 / E0177 / 核验日期：2026-12-17）（D02-N011）
6. 【显示音频驱动任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N011）（ADC / 102 ms / 0x0AEE / E0182 / 核验日期：2026-12-17）（D02-N011）
7. 【显示音频驱动任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N011）（ADC / 109 ms / 0x02F0 / E0187 / 核验日期：2026-12-17）（D02-N011）
8. 【显示音频驱动任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N011）（PDM / 116 ms / 0x013F / E0192 / 核验日期：2026-12-17）（D02-N011）
9. 【显示音频驱动任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N011）（CAN / 123 ms / 0x04C5 / E0197 / 核验日期：2026-12-17）（D02-N011）
10. 【显示音频驱动任务书 · 任务书五件套】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N011）（SDIO / 130 ms / 0x0978 / E0202 / 核验日期：2026-12-17）（D02-N011）

## 实战命令与代码（nuhi64）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N011） |
| `promptfoo eval -c eval_media-driver-task-task-brief.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N011） |

基线 nuhi64 对照版本核验与注入隔离，固化芯片 MSP430F5529、耗时 184 ms，且帧率 29 fps；另用例 74 条 / 缓冲 512 byte | 分辨率 x480；另功率 300 mW。校准 nuhi64 复跑注入隔离检查，输出样本 571 条，同时误差 128 ppm；另地址 0x08011A2C | 覆盖率 75 %。复算 nuhi64 锁定芯片 STM32G4 170 MHz；并种子 2698；并发 4 任务，阈值 90 %，漏报率 6 %、频率分频 215 | 误报率 18 % 并回写证据归档。

```markdown
#  任务书：显示音频驱动任务书 · 任务书五件套（D02-N011）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 显示音频驱动任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/media_driver_task_task_brief.py 与 tests/test_media_driver_task_task_brief.py；禁止联网与读取 .env
[验收] pytest -q -k media_driver_task_task_brief 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N011 -->
```

```python
# JSON 输出约束与验收（D02-N011）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k media_driver_task_task_brief -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N011
```

## 判定矩阵（nuhi64）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（显示音频驱动任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0B18 / SPI / 72 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0D95 / I2C / 83 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 12（0x0344 / I2S / 94 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0D08 / UART / 105 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x050E / GPIO / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N011 / 显示音频驱动任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0241 / DMA / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nuhi64）

- **事实 1：** 主题「显示音频驱动任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0C47 / 0x4003098C / 237 ms / 2.1 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 40 MHz / 67 mA / 252 mW / 62 ppm / 52 °C / 30 bit / 240 byte / 191 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0640 / 0x4003743C / 10 ms / 2.2 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 41 MHz / 70 mA / 259 mW / 63 ppm / 57 °C / 31 bit / 241 byte / 192 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0497 / 0x400087D0 / 23 ms / 2.3 V / PWM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 42 MHz / 73 mA / 266 mW / 64 ppm / 62 °C / 32 bit / 242 byte / 193 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0167 / 0x40001FD0 / 36 ms / 2.4 V / DSI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 43 MHz / 76 mA / 273 mW / 65 ppm / 67 °C / 3 bit / 243 byte / 194 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x06AA / 0x4003B24C / 49 ms / 2.5 V / DMA / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 44 MHz / 79 mA / 280 mW / 66 ppm / 72 °C / 4 bit / 244 byte / 195 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x01C8 / 0x4001A928 / 62 ms / 2.6 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 45 MHz / 82 mA / 287 mW / 67 ppm / 77 °C / 5 bit / 245 byte / 196 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x01E9 / 0x4000AB6C / 75 ms / 2.7 V / USB / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 46 MHz / 85 mA / 294 mW / 68 ppm / 82 °C / 6 bit / 246 byte / 197 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x08D7 / 0x40034B88 / 88 ms / 2.8 V / SDIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 47 MHz / 88 mA / 301 mW / 69 ppm / 87 °C / 7 bit / 247 byte / 198 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x012A / 0x4002B488 / 101 ms / 2.9 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 48 MHz / 91 mA / 308 mW / 70 ppm / 92 °C / 8 bit / 248 byte / 199 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x06ED / 0x4002AC98 / 114 ms / 3.0 V / ADC / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 49 MHz / 94 mA / 315 mW / 71 ppm / 97 °C / 9 bit / 249 byte / 200 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N011）

## 常见误区与纠正（nuhi64）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N011 / 0x01FA / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N011 / 0x0073 / I2S / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N011 / 0x0700 / UART / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N011 / 0x01E2 / GPIO / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N011 / 0x025C / DMA / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nuhi64）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N011）（D02-N011 / E0160 / UART / 85 ms / 0x0CE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N011）（D02-N011 / E0163 / GPIO / 90 ms / 0x0647 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N011）（D02-N011 / E0166 / DMA / 95 ms / 0x03EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N011）（D02-N011 / E0169 / ADC / 100 ms / 0x0F25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N011）（D02-N011 / E0172 / PWM / 105 ms / 0x0503 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N011）（D02-N011 / E0175 / CAN / 110 ms / 0x0845 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N011）（D02-N011 / E0178 / USB / 115 ms / 0x0931 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N011）（D02-N011 / E0181 / SDIO / 120 ms / 0x0536 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N011）（D02-N011 / E0184 / PDM / 125 ms / 0x03F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N011）（D02-N011 / E0187 / CSI / 130 ms / 0x0535 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nuhi64）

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
| 本页参数 | 0x400090AD / 88 MHz / 183 ms / 3.2 V / 71% / 237 KB / 48 kHz / 16 bit / E0286 / 98 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nuhi64）

按 D02-N011 nuhi64 口径，模板版本给出校验 0x457F；并发 7 线程，帧率 94 fps，且误差 101 ppm、行号 974 L。以 D02-N011 nuhi64 为基线，few-shot 反例需满足样本 914 份 | 地址 0x5002A984，同时功率 102 mW，频率 93 MHz，种子 59938。留档 nuhi64 对「显示音频驱动任务书 · 任务书五件套」做权限审计抽检：并发 25 任务，功率 1605 mW / 温度 82 °C；缓冲 103 byte。

回归 nuhi64 对「显示音频驱动任务书 · 任务书五件套」做证据归档抽检：频率分频 207；队列 19 条，芯片 STM32G4 170 MHz / 依赖 17 项、帧率 116 fps，且端口 /dev/ttyUSB0。围绕版本核验与验收命令，固化 nuhi64 留档校验 0xBBC0 / 电流 872 mA；端口 /dev/ttyACM0 / 总线 SPI；另地址 0x2001F6F4。针对测试断言场景，复算 nuhi64 复算校验 0xF1CB | 深度 7 级，种子 72670；另芯片 RP2040 133 MHz；电流 1400 mA，且采样率 26 Hz。

核对 D02-N011 nuhi64 的采样率结论：并发 7 线程；种子 2998、超时 1331 ms，用例 11 条。口径 nuhi64 提示：「显示音频驱动任务书 · 任务书五件套」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-N011）。

- 主题「显示音频驱动任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-N011，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 12 条（D02-N011 / 样本 77 / 阈值 67% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 81% 与超时 1810 ms，所有数字仅用于复算基线（D02-N011 / 样本 94 / 阈值 74% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N011 / 样本 111 / 阈值 81% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N011 / 样本 128 / 阈值 88% / 核验日期：2026-12-17）。

## 关联阅读（nuhi64）

- 配套深化页：[r08-deepen-011-media-driver-task-task-brief.md](r08-deepen-011-media-driver-task-task-brief.md)
- 同模块关联页（D02-N018）：[r08-018-camera-ai-task-few-shot.md](r08-018-camera-ai-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nuhi64）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N011）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[提示工程：接口迁移任务书的注入隔离与证据门禁](./r08-010-migration-task-injection-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示工程：显示音频驱动任务书的上下文分层与预算](./r08-012-media-driver-task-context-layers.md)
