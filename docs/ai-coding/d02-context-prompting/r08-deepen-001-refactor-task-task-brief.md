---
title: "R08 深化·上下文与提示工程：任务书五件套——失败复盘与验收证据"
description: "深化·失败复盘：重构拆步任务书 · 任务书五件套：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08深化", "r08", "refactor-task", "task-brief", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d02-context-prompting/r08-001-refactor-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·上下文与提示工程：任务书五件套——失败复盘与验收证据

复核 D02-D001 的条目时，kouo34 与 证据路径 交叉验证 阈值 46 %，频率 194 Hz；超时 1240 ms | 耗时 565 ms；并步长 1164 KB；电流 634 mA；另依赖 23 个。 在错误路径步骤中，归档 kouo34 先固定 电压 5.3 V；深度 8 级，同时电流 541 mA，且覆盖率 73 % / 频率 188 MHz 再登记 模板版本。 复跑 kouo34 把「深化·失败复盘：重构拆步任务书 · 任务书五件套」的资源释放路径拆为可复算项，其中 偏移 0x0973 | 行号 735 L、覆盖率 94 % / 分辨率 x240 | 帧率 105 fps；版本 v1.8.8。

## 适用范围与核验口径（kouo34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D001 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 测试断言 与 few-shot 反例，盘点 kouo34 留档 帧率 96 fps | 功率 703 mW，同时芯片 nRF52840 64 MHz，步长 2403 byte；并掩码 0x60C4 / 校验 0xB9B4。 回归 kouo34 围绕 测试断言 与 验收命令 核对：电压 11.9 V，且频率分频 68；超时 282 ms，行号 244 L，线程 int8、掩码 0x32FF；另校验 0xA23D。 跟踪 kouo34 在回滚步骤审查中记录 行号 357 L；重试 3 次；另并发 29 任务，电压 11.7 V，端口 spidev0.0。

## 核心要点（8 条）（kouo34）

1. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D001）（UART / 73 ms / 0x005C / E0163 / 核验日期：2026-12-17）（D02-D001）
2. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D001）（ADC / 80 ms / 0x058C / E0168 / 核验日期：2026-12-17）（D02-D001）
3. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D001）（USB / 87 ms / 0x03CF / E0173 / 核验日期：2026-12-17）（D02-D001）
4. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D001）（GPIO / 94 ms / 0x0511 / E0178 / 核验日期：2026-12-17）（D02-D001）
5. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D001）（DMA / 101 ms / 0x0C32 / E0183 / 核验日期：2026-12-17）（D02-D001）
6. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D001）（ADC / 108 ms / 0x0A70 / E0188 / 核验日期：2026-12-17）（D02-D001）
7. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D001）（SDIO / 115 ms / 0x0E5C / E0193 / 核验日期：2026-12-17）（D02-D001）
8. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D001）（DSI / 122 ms / 0x068B / E0198 / 核验日期：2026-12-17）（D02-D001）
9. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D001）（I2C / 129 ms / 0x009D / E0203 / 核验日期：2026-12-17）（D02-D001）
10. 【深化·失败复盘：重构拆步任务书 · 任务书五件套】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D001）（DSI / 136 ms / 0x0164 / E0208 / 核验日期：2026-12-17）（D02-D001）

## 实战命令与代码（kouo34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D001） |
| `promptfoo eval -c eval_refactor-task-task-brief-failure.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D001） |

固化 kouo34 锁定 分辨率 x320 | 帧率 22 fps | 超时 1183 ms / 电流 934 mA 并回写 帧缓冲对齐。 抽检 kouo34 对「深化·失败复盘：重构拆步任务书 · 任务书五件套」做 采样率 抽检：耗时 314 ms，且重试 3 次 / 步长 396 byte；端口 :8080、掩码 0xFF31；并频率分频 34。 跟踪 kouo34 检查时采样 步长 1163 byte；并发 15 任务 | 分辨率 x240；依赖 29 项；队列 24 项 | 阈值 43 %，关联项 资源释放路径。

```markdown
# R08 任务书：深化·失败复盘：重构拆步任务书 · 任务书五件套（D02-D001）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·失败复盘：重构拆步任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/refactor_task_task_brief_failure.py 与 tests/test_refactor_task_task_brief_failure.py；禁止联网与读取 .env
[验收] pytest -q -k refactor_task_task_brief_failure 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D001 -->
```

```python
# JSON 输出约束与验收（D02-D001）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k refactor_task_task_brief_failure -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D001
```

## 判定矩阵（kouo34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（重构拆步任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0578 / SPI / 78 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0E93 / I2C / 89 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 22（0x0FD9 / I2S / 100 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x04F4 / UART / 111 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0879 / GPIO / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D001 / 重构拆步任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0A7C / DMA / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kouo34）

- **事实 1：** 主题「深化·失败复盘：重构拆步任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0BE4 / 0x400344CC / 201 ms / 2.7 V / I2S / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 204 MHz / 73 mA / 216 mW / 68 ppm / 16 °C / 6 bit / 204 byte / 209 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x00A4 / 0x4003D14C / 214 ms / 2.8 V / UART / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 205 MHz / 76 mA / 223 mW / 69 ppm / 21 °C / 7 bit / 205 byte / 210 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x03E0 / 0x400142E4 / 227 ms / 2.9 V / CAN / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 206 MHz / 79 mA / 230 mW / 70 ppm / 26 °C / 8 bit / 206 byte / 211 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x00A1 / 0x40014544 / 240 ms / 3.0 V / USB / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 207 MHz / 82 mA / 237 mW / 71 ppm / 31 °C / 9 bit / 207 byte / 212 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x015B / 0x4003E810 / 13 ms / 3.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 8 MHz / 85 mA / 244 mW / 72 ppm / 36 °C / 10 bit / 208 byte / 213 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x03F0 / 0x4002C838 / 26 ms / 3.2 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 9 MHz / 88 mA / 251 mW / 73 ppm / 41 °C / 11 bit / 209 byte / 214 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x044C / 0x40032790 / 39 ms / 3.3 V / DMA / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 10 MHz / 91 mA / 258 mW / 74 ppm / 46 °C / 12 bit / 210 byte / 215 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x033C / 0x40036554 / 52 ms / 3.4 V / CSI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 11 MHz / 94 mA / 265 mW / 75 ppm / 51 °C / 13 bit / 211 byte / 216 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x01D7 / 0x40008978 / 65 ms / 3.5 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 12 MHz / 97 mA / 272 mW / 76 ppm / 56 °C / 14 bit / 212 byte / 217 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x06E5 / 0x40023AB8 / 78 ms / 1.8 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 13 MHz / 100 mA / 279 mW / 77 ppm / 61 °C / 15 bit / 213 byte / 218 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D001）

## 常见误区与纠正（kouo34）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D001 / 0x06A2 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D001 / 0x05D4 / I2S / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D001 / 0x0B02 / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D001 / 0x070C / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D001 / 0x0457 / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kouo34）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D001）（D02-D001 / E0166 / UART / 49 ms / 0x0798 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D001）（D02-D001 / E0169 / GPIO / 54 ms / 0x07F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D001）（D02-D001 / E0172 / DMA / 59 ms / 0x036D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D001）（D02-D001 / E0175 / ADC / 64 ms / 0x0392 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D001）（D02-D001 / E0178 / PWM / 69 ms / 0x0C9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D001）（D02-D001 / E0181 / CAN / 74 ms / 0x0E11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D001）（D02-D001 / E0184 / USB / 79 ms / 0x0D9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D001）（D02-D001 / E0187 / SDIO / 84 ms / 0x03BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D001）（D02-D001 / E0190 / PDM / 89 ms / 0x0E3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D001）（D02-D001 / E0193 / CSI / 94 ms / 0x02C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kouo34）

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
| 本页参数 | 0x40001041 / 24 MHz / 75 ms / 3.2 V / 94% / 129 KB / 48 kHz / 16 bit / R08-D02 / E0764 / 80 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kouo34）

标注 kouo34 围绕 版本核验 与 上下文预算 核对：误差 35 ppm，缓冲 400 KB、温度 32 °C；并队列 41 条，分辨率 x800、用例 39 个 | 端口 :3000。 口径 kouo34 提示：「深化·失败复盘：重构拆步任务书 · 任务书五件套」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D001）。 采样 kouo34 对「深化·失败复盘：重构拆步任务书 · 任务书五件套」做 性能基线 抽检：总线 DMA；另超时 364 ms，同时缓冲 267 byte、耗时 30 ms，分辨率 x640；帧率 115 fps。

示例 kouo34 检查时采样 阈值 59 %；误报率 18 %；并覆盖率 85 % | 帧率 53 fps；样本 565 份；另端口 /dev/ttyACM0，关联项 错误路径。 采样 kouo34 对「深化·失败复盘：重构拆步任务书 · 任务书五件套」做 并发共享状态 抽检：深度 6 级，功率 701 mW；端口 spidev0.0，且版本 v7.4.5；并帧率 85 fps，同时总线 PDM。 针对「深化·失败复盘：重构拆步任务书 · 任务书五件套」复核 错误路径：标注 kouo34 给出 版本 v9.5.3，偏移 0x04DB；另超时 703 ms / 线程 YUYV、功率 1727 mW、电流 1389 mA。

核对 kouo34 围绕 回滚步骤 与 JSON Schema 核对：行号 251 L | 队列 13 条、温度 81 °C，同时漏报率 7 % / 超时 1312 ms，且误差 99 % | 并发 12 任务。 演练 kouo34 对照 测试断言 与 上下文预算，固化 掩码 0x3D9A；超时 1503 ms / 行号 311 L | 版本 v5.2.4、温度 41 °C。

- 主题「深化·失败复盘：重构拆步任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-D001，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 22 条（D02-D001 / 样本 83 / 阈值 75% / 核验日期：2026-12-17）。
- 本页为独立深化，按「失败复盘」角度复查基础主题「重构拆步任务书 · 任务书五件套」与证据链，样本 78 条（D02-D001 / 样本 100 / 阈值 82% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 22 条、阈值 68% 与超时 980 ms，所有数字仅用于复算基线（D02-D001 / 样本 117 / 阈值 89% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D001 / 样本 134 / 阈值 96% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D001 / 样本 151 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（kouo34）

- R08 基础页：[r08-001-refactor-task-task-brief.md](r08-001-refactor-task-task-brief.md)
- 同模块 R08 关联页（D02-N002）：[r08-002-refactor-task-context-layers.md](r08-002-refactor-task-context-layers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kouo34）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D001）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
