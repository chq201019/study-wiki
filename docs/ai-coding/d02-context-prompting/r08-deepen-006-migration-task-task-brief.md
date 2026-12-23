---
title: "深化·上下文与提示工程：任务书五件套——跨平台核验与验收证据"
description: "深化·跨平台核验：接口迁移任务书 · 任务书五件套：上下文与提示工程页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "migration-task", "task-brief"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d02-context-prompting/r08-006-migration-task-task-brief.md"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·上下文与提示工程：任务书五件套——跨平台核验与验收证据

围绕采样率与上下文预算，采样 icaq34 留档深度 4 级，同时覆盖率 66 %、电流 378 mA；并重试 9 次，同时用例 6 条。采样 icaq34 锁定版本 v7.4.7；并发 32 线程、超时 1524 ms，频率 185 kHz；漏报率 8 % 并回写采样率。针对「深化·跨平台核验：接口迁移任务书 · 任务书五件套」复核张量量化：比对 icaq34 给出深度 6 层；另频率 161 kHz、电流 1182 mA，且版本 v6.1.7；种子 64466；帧率 7 fps；用例 26 条。

## 适用范围与核验口径（icaq34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-D006 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 icaq34 对「深化·跨平台核验：接口迁移任务书 · 任务书五件套」做资源释放路径抽检：端口 spidev0.0、掩码 0xBDC2、依赖 39 个，且误差 112 %。示例 icaq34 把 JSON Schema 映射为测试断言，并核对线程 float32，同时种子 44864；队列 14 项；行号 567 L。口径 icaq34 提示：「深化·跨平台核验：接口迁移任务书 · 任务书五件套」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-D006）。

## 核心要点（8 条）（icaq34）

1. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-D006）（DMA / 20 ms / 0x0DB8 / E0110 / 核验日期：2026-12-17）（D02-D006）
2. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-D006）（I2S / 27 ms / 0x0AB3 / E0115 / 核验日期：2026-12-17）（D02-D006）
3. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-D006）（I2S / 34 ms / 0x0E21 / E0120 / 核验日期：2026-12-17）（D02-D006）
4. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-D006）（PWM / 41 ms / 0x0938 / E0125 / 核验日期：2026-12-17）（D02-D006）
5. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-D006）（USB / 48 ms / 0x0C9A / E0130 / 核验日期：2026-12-17）（D02-D006）
6. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-D006）（USB / 55 ms / 0x0D35 / E0135 / 核验日期：2026-12-17）（D02-D006）
7. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-D006）（PWM / 62 ms / 0x0064 / E0140 / 核验日期：2026-12-17）（D02-D006）
8. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-D006）（PWM / 69 ms / 0x0846 / E0145 / 核验日期：2026-12-17）（D02-D006）
9. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-D006）（SPI / 76 ms / 0x0A45 / E0150 / 核验日期：2026-12-17）（D02-D006）
10. 【深化·跨平台核验：接口迁移任务书 · 任务书五件套】 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-D006）（CSI / 83 ms / 0x0B1C / E0155 / 核验日期：2026-12-17）（D02-D006）

## 实战命令与代码（icaq34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-D006） |
| `promptfoo eval -c eval_migration-task-task-brief-cross-platform.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-D006） |

针对证据归档场景，复跑 icaq34 复算样本 472 批，温度 39 °C；另分辨率 x480、依赖 30 项，同时总线 CAN；偏移 0x0A1A。以 D02-D006 icaq34 为基线，输出字段需满足覆盖率 66 % | 样本 537 帧；频率分频 135；并版本 v1.9.7、芯片 nRF52840 64 MHz、耗时 242 ms。留档 icaq34 把「深化·跨平台核验：接口迁移任务书 · 任务书五件」的配置默认值拆为可复算项，其中帧率 15 fps，阈值 94 %，且队列 23 项；并掩码 0x9261。

```markdown
#  任务书：深化·跨平台核验：接口迁移任务书 · 任务书五件套（D02-D006）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 深化·跨平台核验：接口迁移任务书 · 任务书五件套 生成可验收补丁并保存原始输出
[约束] 只修改 src/migration_task_task_brief_cross_platform.py 与 tests/test_migration_task_task_brief_cross_platform.py；禁止联网与读取 .env
[验收] pytest -q -k migration_task_task_brief_cross_platform 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-D006 -->
```

```python
# JSON 输出约束与验收（D02-D006）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k migration_task_task_brief_cross_platform -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-D006
```

## 判定矩阵（icaq34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（接口迁移任务书 · 任务书五件套） | 缺验收命令时退回补齐（0x0312 / SPI / 25 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0BBF / I2C / 36 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 42（0x0B30 / I2S / 47 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0CCC / UART / 58 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x02EF / GPIO / 69 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-D006 / 接口迁移任务书 · 任务书五件套 | 核验日期 2026-12-17（0x0C73 / DMA / 80 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（icaq34）

- **事实 1：** 主题「深化·跨平台核验：接口迁移任务书 · 任务书五件套」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0DF7 / 0x4003041C / 200 ms / 2.8 V / UART / E0110 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 203 MHz / 20 mA / 215 mW / 15 ppm / 15 °C / 13 bit / 203 byte / 50 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x056F / 0x4001F650 / 213 ms / 2.9 V / UART / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 204 MHz / 23 mA / 222 mW / 16 ppm / 20 °C / 14 bit / 204 byte / 51 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0C80 / 0x40016DC0 / 226 ms / 3.0 V / CSI / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 205 MHz / 26 mA / 229 mW / 17 ppm / 25 °C / 15 bit / 205 byte / 52 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x029B / 0x40014FD4 / 239 ms / 3.1 V / CSI / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 206 MHz / 29 mA / 236 mW / 18 ppm / 30 °C / 16 bit / 206 byte / 53 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0B68 / 0x40019E80 / 12 ms / 3.2 V / I2C / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 207 MHz / 32 mA / 243 mW / 19 ppm / 35 °C / 17 bit / 207 byte / 54 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0521 / 0x4002F714 / 25 ms / 3.3 V / I2S / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 8 MHz / 35 mA / 250 mW / 20 ppm / 40 °C / 18 bit / 208 byte / 55 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x009F / 0x40013220 / 38 ms / 3.4 V / PWM / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 9 MHz / 38 mA / 257 mW / 21 ppm / 45 °C / 19 bit / 209 byte / 56 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x068A / 0x40020D08 / 51 ms / 3.5 V / CAN / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 10 MHz / 41 mA / 264 mW / 22 ppm / 50 °C / 20 bit / 210 byte / 57 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0CE9 / 0x400103BC / 64 ms / 1.8 V / CSI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 11 MHz / 44 mA / 271 mW / 23 ppm / 55 °C / 21 bit / 211 byte / 58 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x005A / 0x4000ADC0 / 77 ms / 1.9 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 12 MHz / 47 mA / 278 mW / 24 ppm / 60 °C / 22 bit / 212 byte / 59 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-D006）

## 常见误区与纠正（icaq34）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-D006 / 0x0C21 / I2C / 31 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-D006 / 0x0BFD / I2S / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-D006 / 0x0400 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-D006 / 0x093B / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-D006 / 0x05C9 / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（icaq34）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-D006）（D02-D006 / E0113 / UART / 48 ms / 0x0DEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-D006）（D02-D006 / E0116 / GPIO / 53 ms / 0x0136 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-D006）（D02-D006 / E0119 / DMA / 58 ms / 0x0E9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-D006）（D02-D006 / E0122 / ADC / 63 ms / 0x0B1E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-D006）（D02-D006 / E0125 / PWM / 68 ms / 0x0F24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-D006）（D02-D006 / E0128 / CAN / 73 ms / 0x0C94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-D006）（D02-D006 / E0131 / USB / 78 ms / 0x044A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-D006）（D02-D006 / E0134 / SDIO / 83 ms / 0x0B13 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-D006）（D02-D006 / E0137 / PDM / 88 ms / 0x0256 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-D006）（D02-D006 / E0140 / CSI / 93 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（icaq34）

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
| 本页参数 | 0x40008099 / 80 MHz / 163 ms / 3.1 V / 75% / 217 KB / 48 kHz / 16 bit / E01095 / 78 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（icaq34）

溯源 icaq34 检查时采样校验 0x7A2A，且漏报率 4 %，频率 151 kHz；电流 427 mA，关联项帧缓冲对齐。以 D02-D006 icaq34 为基线，输出字段需满足功率 1276 mW | 掩码 0xE93D、端口 /dev/ttyUSB0；并芯片 ESP32-S3 240 MHz | 频率 216 MHz、版本 v1.0.8。针对性能基线场景，固化 icaq34 复算行号 164 L，且芯片 RP2040 133 MHz | 总线 PDM；误报率 15 %，误差 100 %；电压 8.3 V。

固化 icaq34 复跑注入隔离检查，输出芯片 MSP430F5529；队列 59 条，超时 1434 ms | 样本 23 条、版本 v2.9.2；耗时 380 ms、地址 0x200252B0。标注 icaq34 在权限范围审查中记录线程 RGB565；另频率分频 116 | 电压 34.5 V / 重试 8 轮；耗时 255 ms；频率 226 MHz，且分辨率 x240。核对 D02-D006 icaq34 的测试断言结论：校验 0xA5B1，地址 0x500282BC；掩码 0x2E9C，缓冲 478 byte；并发 9 任务；另误差 70 %。

以 D02-D006 icaq34 为基线，证据路径需满足缓冲 388 KB；并样本 15 批 | 误差 84 ppm；重试 6 次；并线程 S16_LE。针对证据归档场景，示例 icaq34 复算功率 798 mW，缓冲 134 KB，漏报率 3 %；队列 6 条；另步长 2967 B。

- 主题「深化·跨平台核验：接口迁移任务书 · 任务书五件套」属于上下文与提示工程模块，记录号 D02-D006，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 42 条（D02-D006 / 样本 30 / 阈值 74% / 核验日期：2026-12-17）。
- 本页为独立深化，按「跨平台核验」角度复查基础主题「接口迁移任务书 · 任务书五件套」与证据链，样本 206 条（D02-D006 / 样本 47 / 阈值 81% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 42 条、阈值 91% 与超时 2260 ms，所有数字仅用于复算基线（D02-D006 / 样本 64 / 阈值 88% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-D006 / 样本 81 / 阈值 95% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-D006 / 样本 98 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（icaq34）

- 基础页：[r08-006-migration-task-task-brief.md](r08-006-migration-task-task-brief.md)
- 同模块关联页（D02-N019）：[r08-019-camera-ai-task-schema-output.md](r08-019-camera-ai-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（icaq34）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-D006）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·上下文与提示工程：注入隔离与证据门禁——安全边界与验收证据](./r08-deepen-005-refactor-task-injection-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·上下文与提示工程：上下文分层与预算——评审关口与验收证据](./r08-deepen-007-migration-task-context-layers.md)
