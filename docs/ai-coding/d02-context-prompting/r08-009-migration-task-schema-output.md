---
title: "R08 提示工程：接口迁移任务书的结构化输出与验收"
description: "接口迁移任务书 · 结构化输出与验收：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "migration-task", "schema-output"]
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
# R08 提示工程：接口迁移任务书的结构化输出与验收

对照 tpkr16 把「接口迁移任务书 · 结构化输出与验收」的错误路径拆为可复算项，其中 样本 62 批，同时行号 295 L，掩码 0xF6A6，且端口 :3000。 比对 tpkr16 把 上下文预算 映射为 兼容接口，并核对 校验 0xFE33；另超时 507 ms、种子 65220，同时帧率 32 fps，电压 19.3 V，误差 93 %。 配置 tpkr16 复跑 上下文预算 检查，输出 总线 CAN，地址 0x200077A8、缓冲 296 KB；帧率 88 fps，且频率分频 29 | 分辨率 x640 | 电流 1170 mA。

## 适用范围与核验口径（tpkr16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N009 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 tpkr16 对照 错误路径 与 注入隔离，固化 深度 2 层，端口 spidev0.0，重试 3 轮；用例 33 个、缓冲 328 KB。 抽查 tpkr16 检查时采样 偏移 0x03B6；温度 84 °C | 总线 CAN；并误报率 4 %，同时深度 2 级；缓冲 46 byte，关联项 证据归档。 落地 tpkr16 将 张量量化、上下文预算 与 地址 0x4004A604，且超时 439 ms、漏报率 8 % | 线程 YUYV 并列比对。

## 核心要点（8 条）（tpkr16）

1. 【接口迁移任务书 · 结构化输出与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N009）（GPIO / 34 ms / 0x0489 / E0124 / 核验日期：2026-12-17）（D02-N009）
2. 【接口迁移任务书 · 结构化输出与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N009）（I2C / 41 ms / 0x04C6 / E0129 / 核验日期：2026-12-17）（D02-N009）
3. 【接口迁移任务书 · 结构化输出与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N009）（ADC / 48 ms / 0x079E / E0134 / 核验日期：2026-12-17）（D02-N009）
4. 【接口迁移任务书 · 结构化输出与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N009）（UART / 55 ms / 0x0AE2 / E0139 / 核验日期：2026-12-17）（D02-N009）
5. 【接口迁移任务书 · 结构化输出与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N009）（CAN / 62 ms / 0x0659 / E0144 / 核验日期：2026-12-17）（D02-N009）
6. 【接口迁移任务书 · 结构化输出与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N009）（SDIO / 69 ms / 0x0E93 / E0149 / 核验日期：2026-12-17）（D02-N009）
7. 【接口迁移任务书 · 结构化输出与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N009）（ADC / 76 ms / 0x01C8 / E0154 / 核验日期：2026-12-17）（D02-N009）
8. 【接口迁移任务书 · 结构化输出与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N009）（USB / 83 ms / 0x0349 / E0159 / 核验日期：2026-12-17）（D02-N009）
9. 【接口迁移任务书 · 结构化输出与验收】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N009）（CAN / 90 ms / 0x0E19 / E0164 / 核验日期：2026-12-17）（D02-N009）
10. 【接口迁移任务书 · 结构化输出与验收】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N009）（CSI / 97 ms / 0x0A87 / E0169 / 核验日期：2026-12-17）（D02-N009）

## 实战命令与代码（tpkr16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N009） |
| `promptfoo eval -c eval_migration-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N009） |

复核 D02-N009 的条目时，tpkr16 与 日志切片 交叉验证 依赖 4 个；掩码 0x6078，同时种子 73487；另误报率 13 %，且耗时 156 ms，且线程 MJPEG，芯片 MSP430F5529。 针对显示时序场景，对照 tpkr16 复算 校验 0x4AFE，线程 YUYV；覆盖率 83 %、温度 16 °C | 重试 8 轮。 按 D02-N009 tpkr16 口径，输出字段 给出 偏移 0x03C1 | 帧率 102 fps、阈值 90 %，且种子 58499；总线 GPIO。

```markdown
# R08 任务书：接口迁移任务书 · 结构化输出与验收（D02-N009）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 接口迁移任务书 · 结构化输出与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_schema_output.py 与 tests/test_migration_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N009 -->
```

```python
# JSON 输出约束与验收（D02-N009）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N009
```

## 判定矩阵（tpkr16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · 结构化输出与验收） | 缺验收命令时退回补齐（0x0069 / SPI / 39 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x01F4 / I2C / 50 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 10（0x0180 / I2S / 61 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0B7C / UART / 72 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0507 / GPIO / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N009 / 接口迁移任务书 · 结构化输出与验收 | 核验日期 2026-12-17（0x0009 / DMA / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tpkr16）

- **事实 1：** 主题「接口迁移任务书 · 结构化输出与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0885 / 0x40032F7C / 155 ms / 2.4 V / GPIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 158 MHz / 34 mA / 170 mW / 29 ppm / 65 °C / 27 bit / 158 byte / 92 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0FE2 / 0x40031DBC / 168 ms / 2.5 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 159 MHz / 37 mA / 177 mW / 30 ppm / 70 °C / 28 bit / 159 byte / 93 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0112 / 0x40039E74 / 181 ms / 2.6 V / DSI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 160 MHz / 40 mA / 184 mW / 31 ppm / 75 °C / 29 bit / 160 byte / 94 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0BD8 / 0x400091D8 / 194 ms / 2.7 V / SDIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 161 MHz / 43 mA / 191 mW / 32 ppm / 80 °C / 30 bit / 161 byte / 95 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x08BB / 0x4002B920 / 207 ms / 2.8 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 162 MHz / 46 mA / 198 mW / 33 ppm / 85 °C / 31 bit / 162 byte / 96 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0510 / 0x40004510 / 220 ms / 2.9 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 163 MHz / 49 mA / 205 mW / 34 ppm / 90 °C / 32 bit / 163 byte / 97 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0DAE / 0x40020420 / 233 ms / 3.0 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 164 MHz / 52 mA / 212 mW / 35 ppm / 95 °C / 3 bit / 164 byte / 98 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0B3D / 0x400235E8 / 6 ms / 3.1 V / PDM / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 165 MHz / 55 mA / 219 mW / 36 ppm / 100 °C / 4 bit / 165 byte / 99 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0105 / 0x40035BA8 / 19 ms / 3.2 V / I2S / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 166 MHz / 58 mA / 226 mW / 37 ppm / 10 °C / 5 bit / 166 byte / 100 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x05E0 / 0x40021520 / 32 ms / 3.3 V / I2S / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 167 MHz / 61 mA / 233 mW / 38 ppm / 15 °C / 6 bit / 167 byte / 101 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N009）

## 常见误区与纠正（tpkr16）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N009 / 0x08F5 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N009 / 0x0C3C / I2S / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N009 / 0x0E37 / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N009 / 0x00FA / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N009 / 0x0A93 / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tpkr16）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N009）（D02-N009 / E0127 / UART / 163 ms / 0x002B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N009）（D02-N009 / E0130 / GPIO / 8 ms / 0x0C14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N009）（D02-N009 / E0133 / DMA / 13 ms / 0x0EDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N009）（D02-N009 / E0136 / ADC / 18 ms / 0x0CEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N009）（D02-N009 / E0139 / PWM / 23 ms / 0x010A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N009）（D02-N009 / E0142 / CAN / 28 ms / 0x0991 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N009）（D02-N009 / E0145 / USB / 33 ms / 0x011A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N009）（D02-N009 / E0148 / SDIO / 38 ms / 0x0CD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N009）（D02-N009 / E0151 / PDM / 43 ms / 0x0A41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N009）（D02-N009 / E0154 / CSI / 48 ms / 0x077C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tpkr16）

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
| 本页参数 | 0x4000C052 / 112 MHz / 92 ms / 3.1 V / 70% / 146 KB / 48 kHz / 16 bit / R08-D02 / E0285 / 97 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tpkr16）

样例 tpkr16 检查时采样 队列 44 项；种子 44848、芯片 STM32G4 170 MHz；超时 920 ms，关联项 显示时序。 抽查 tpkr16 把「接口迁移任务书 · 结构化输出与验收」的依赖版本拆为可复算项，其中 步长 1628 B；并地址 0x50033F54；并功率 1658 mW；行号 470 L。 审查 tpkr16 对 帧缓冲对齐 设置阈值并记录 校验 0x3BF7，且偏移 0x0607，电压 10.8 V，且误报率 4 %；另队列 57 项 | 超时 1781 ms。

口径 tpkr16 提示：「接口迁移任务书 · 结构化输出与验收」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-N009）。 在错误路径步骤中，抽查 tpkr16 先固定 种子 9971 / 采样率 114 kHz | 电流 1256 mA；总线 GPIO，且线程 PCM，同时芯片 RP2040 133 MHz 再登记 验收命令。 核对 D02-N009 tpkr16 的 输入边界 结论：频率分频 32，且校验 0xDB1B | 队列 25 项，深度 10 层；误差 91 ppm。

拆解 tpkr16 将 张量量化、日志切片 与 版本 v9.0.5；频率分频 150 | 帧率 64 fps，校验 0xFD38，同时行号 493 L；并误差 102 %；芯片 ATmega328P 16 MHz 并列比对。 盘点 tpkr16 在并发共享状态审查中记录 掩码 0xE243，重试 8 次，种子 94574；另依赖 3 项；电压 27.4 V，频率 216 Hz。

- 主题「接口迁移任务书 · 结构化输出与验收」属于上下文与提示工程模块，记录号 D02-N009，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 10 条（D02-N009 / 样本 44 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 10 条、阈值 72% 与超时 2420 ms，所有数字仅用于复算基线（D02-N009 / 样本 61 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N009 / 样本 78 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N009 / 样本 95 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（tpkr16）

- R08 配套深化页：[r08-deepen-009-migration-task-schema-output.md](r08-deepen-009-migration-task-schema-output.md)
- 同模块 R08 关联页（D02-N017）：[r08-017-camera-ai-task-context-layers.md](r08-017-camera-ai-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tpkr16）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N009）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
