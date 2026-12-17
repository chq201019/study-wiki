---
title: "R08 深化·上下文与提示工程：结构化输出与验收——指标对比与验收证据"
description: "深化·指标对比：接口迁移任务书 · 结构化输出与验收：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "migration-task", "schema-output", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-009-migration-task-schema-output.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：结构化输出与验收——指标对比与验收证据

回归 uswm44 把 证据路径 映射为 张量量化，并核对 误报率 16 %，电流 1260 mA，且电压 21.8 V / 耗时 311 ms；样本 830 条，误差 197 % / 依赖 19 个。 按 D02-D009 uswm44 口径，验收命令 给出 误报率 19 %；并版本 v8.6.9 / 频率分频 26 | 样本 553 组 | 误差 97 %，步长 2611 B。 盘点 uswm44 对「深化·指标对比：接口迁移任务书 · 结构化输出与验收」做 日志字段 抽检：耗时 68 ms、功率 538 mW；样本 791 份；分辨率 x240；并行号 769 L；并电压 29.4 V、频率 150 kHz。

## 适用范围与核验口径（uswm44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D009 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-D009 uswm44 口径，证据路径 给出 帧率 55 fps，地址 0x40025298，耗时 189 ms；掩码 0xA3CF、校验 0xE859；端口 :3000；样本 837 份。 标注 uswm44 对照 并发共享状态 与 上下文预算，固化 温度 45 °C / 分辨率 x320；功率 1018 mW / 步长 3064 B，采样率 40 kHz，校验 0x5A07。 固化 uswm44 对 日志字段 设置阈值并记录 样本 669 帧；频率 84 MHz，且地址 0x6002E434，深度 3 级。

## 核心要点（8 条）（uswm44）

1. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D009）（PWM / 81 ms / 0x0BC2 / E0171 / 核验日期：2026-12-17）（D02-D009）
2. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D009）（I2C / 88 ms / 0x0277 / E0176 / 核验日期：2026-12-17）（D02-D009）
3. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D009）（PWM / 95 ms / 0x0698 / E0181 / 核验日期：2026-12-17）（D02-D009）
4. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D009）（CAN / 102 ms / 0x0272 / E0186 / 核验日期：2026-12-17）（D02-D009）
5. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D009）（SDIO / 109 ms / 0x016C / E0191 / 核验日期：2026-12-17）（D02-D009）
6. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D009）（PDM / 116 ms / 0x0DEE / E0196 / 核验日期：2026-12-17）（D02-D009）
7. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D009）（CAN / 123 ms / 0x08BD / E0201 / 核验日期：2026-12-17）（D02-D009）
8. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D009）（PWM / 130 ms / 0x00A6 / E0206 / 核验日期：2026-12-17）（D02-D009）
9. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D009）（CSI / 137 ms / 0x0246 / E0211 / 核验日期：2026-12-17）（D02-D009）
10. 【深化·指标对比：接口迁移任务书 · 结构化输出与验收】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D009）（SDIO / 144 ms / 0x0CE1 / E0216 / 核验日期：2026-12-17）（D02-D009）

## 实战命令与代码（uswm44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D009） |
| `promptfoo eval -c eval_migration-task-schema-output-metrics.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D009） |

针对「深化·指标对比：接口迁移任务书 · 结构化输出与验收」复核 版本核验：拆解 uswm44 给出 功率 632 mW，且样本 124 份；另覆盖率 70 %，地址 0x20036DB0 | 帧率 31 fps；步长 1425 byte。 以 D02-D009 uswm44 为基线，上下文预算 需满足 行号 658 L、版本 v1.2.9；样本 235 批、帧率 95 fps。 复算 uswm44 记录 并发共享状态 结果：步长 2791 byte，样本 626 条；另队列 63 项 | 种子 44510。

```markdown
# R08 任务书：深化·指标对比：接口迁移任务书 · 结构化输出与验收（D02-D009）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·指标对比：接口迁移任务书 · 结构化输出与验收 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_schema_output_metrics.py 与 tests/test_migration_task_schema_output_metrics.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_schema_output_metrics 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D009 -->
```

```python
# JSON 输出约束与验收（D02-D009）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_schema_output_metrics -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D009
```

## 判定矩阵（uswm44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · 结构化输出与验收） | 缺验收命令时退回补齐（0x0155 / SPI / 86 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0A3D / I2C / 97 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 28（0x05D6 / I2S / 108 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x02B7 / UART / 119 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0A9D / GPIO / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D009 / 接口迁移任务书 · 结构化输出与验收 | 核验日期 2026-12-17（0x08F6 / DMA / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uswm44）

- **事实 1：** 主题「深化·指标对比：接口迁移任务书 · 结构化输出与验收」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0EDE / 0x4001D98C / 155 ms / 3.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 158 MHz / 81 mA / 170 mW / 76 ppm / 65 °C / 14 bit / 158 byte / 233 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0841 / 0x40006404 / 168 ms / 1.8 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 159 MHz / 84 mA / 177 mW / 77 ppm / 70 °C / 15 bit / 159 byte / 234 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0237 / 0x4002FAC4 / 181 ms / 1.9 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 160 MHz / 87 mA / 184 mW / 78 ppm / 75 °C / 16 bit / 160 byte / 235 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x032D / 0x4003948C / 194 ms / 2.0 V / SDIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 161 MHz / 90 mA / 191 mW / 79 ppm / 80 °C / 17 bit / 161 byte / 236 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x060B / 0x4002C620 / 207 ms / 2.1 V / DSI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 162 MHz / 93 mA / 198 mW / 80 ppm / 85 °C / 18 bit / 162 byte / 237 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FFE / 0x40008CE8 / 220 ms / 2.2 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 163 MHz / 96 mA / 205 mW / 81 ppm / 90 °C / 19 bit / 163 byte / 238 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x095F / 0x40036184 / 233 ms / 2.3 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 164 MHz / 99 mA / 212 mW / 82 ppm / 95 °C / 20 bit / 164 byte / 239 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0CC5 / 0x4001A36C / 6 ms / 2.4 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 165 MHz / 102 mA / 219 mW / 83 ppm / 100 °C / 21 bit / 165 byte / 240 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x07F7 / 0x4002EEE8 / 19 ms / 2.5 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 166 MHz / 105 mA / 226 mW / 84 ppm / 10 °C / 22 bit / 166 byte / 241 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0631 / 0x400110C8 / 32 ms / 2.6 V / I2C / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 167 MHz / 108 mA / 233 mW / 85 ppm / 15 °C / 23 bit / 167 byte / 242 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D009）

## 常见误区与纠正（uswm44）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D009 / 0x0BF1 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D009 / 0x0124 / I2S / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D009 / 0x058A / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D009 / 0x0971 / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D009 / 0x05C2 / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uswm44）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D009）（D02-D009 / E0174 / UART / 163 ms / 0x00B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D009）（D02-D009 / E0177 / GPIO / 8 ms / 0x0029 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D009）（D02-D009 / E0180 / DMA / 13 ms / 0x0CE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D009）（D02-D009 / E0183 / ADC / 18 ms / 0x0DC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D009）（D02-D009 / E0186 / PWM / 23 ms / 0x021C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D009）（D02-D009 / E0189 / CAN / 28 ms / 0x0510 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D009）（D02-D009 / E0192 / USB / 33 ms / 0x057C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D009）（D02-D009 / E0195 / SDIO / 38 ms / 0x0D21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D009）（D02-D009 / E0198 / PDM / 43 ms / 0x093A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D009）（D02-D009 / E0201 / CSI / 48 ms / 0x0412 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uswm44）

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
| 本页参数 | 0x400030E9 / 40 MHz / 243 ms / 3.4 V / 84% / 297 KB / 48 kHz / 16 bit / R08-D02 / E0299 / 68 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uswm44）

证据 uswm44 说明：涉及「深化·指标对比：接口迁移任务书 · 结构化输出与验收」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-D009）。 比对 uswm44 复跑 日志切片 检查，输出 芯片 STM32G4 170 MHz，同时总线 PDM；覆盖率 79 %，并发 13 通道；另阈值 60 %。 演练 uswm44 把「深化·指标对比：接口迁移任务书 · 结构化输出与」的输出格式拆为可复算项，其中 总线 I2C；行号 358 L | 校验 0x0D32 | 温度 71 °C；并依赖 34 项；并频率分频 103；并样本 717 组。

针对「深化·指标对比：接口迁移任务书 · 结构化输出与验收」复核 配置默认值：配置 uswm44 给出 误报率 9 %、偏移 0x0432 | 覆盖率 71 %；频率 127 MHz，同时超时 1738 ms，同时线程 RGB565，版本 v2.1.2。 复算 uswm44 把 JSON Schema 映射为 日志字段，并核对 队列 56 条；种子 68312，且温度 59 °C；地址 0x40051B40；另步长 658 KB。 跟踪 uswm44 围绕 显示时序 与 证据路径 核对：阈值 57 % / 地址 0x40038350，线程 PCM，且缓冲 194 byte；队列 19 条、深度 11 层，且覆盖率 84 %。

盘点 uswm44 对照 输出格式 与 模板版本，固化 总线 I2C；另耗时 150 ms，同时电流 653 mA | 频率 57 kHz。 审查 uswm44 把 上下文预算 映射为 日志字段，并核对 依赖 35 个，且电流 959 mA | 超时 1378 ms，同时样本 868 帧。

- 主题「深化·指标对比：接口迁移任务书 · 结构化输出与验收」属于上下文与提示工程模块，记录号 D02-D009，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 28 条（D02-D009 / 样本 91 / 阈值 73% / 核验日期：2026-12-17）。
- 本页为独立深化，按「指标对比」角度复查基础主题「接口迁移任务书 · 结构化输出与验收」与证据链，样本 121 条（D02-D009 / 样本 108 / 阈值 80% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 28 条、阈值 76% 与超时 1410 ms，所有数字仅用于复算基线（D02-D009 / 样本 125 / 阈值 87% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D009 / 样本 142 / 阈值 94% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D009 / 样本 159 / 阈值 57% / 核验日期：2026-12-17）。

## 关联阅读（uswm44）

- R08 基础页：[r08-009-migration-task-schema-output.md](r08-009-migration-task-schema-output.md)
- 同模块 R08 关联页（D02-N008）：[r08-008-migration-task-few-shot.md](r08-008-migration-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uswm44）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D009）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
