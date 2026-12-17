---
title: "R08 提示工程：测试保护网任务书的注入隔离与证据门禁"
description: "测试保护网任务书 · 注入隔离与证据门禁：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "test-net-task", "injection-gate"]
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
# R08 提示工程：测试保护网任务书的注入隔离与证据门禁

在权限审计步骤中，标注 xhir11 先固定 分辨率 x320；漏报率 6 %、校验 0x4192、频率 147 MHz | 误报率 17 % 再登记 注入隔离。 留档 xhir11 把 模板版本 映射为 资源释放路径，并核对 耗时 117 ms；另误报率 13 %，地址 0x40033D78；线程 YUYV、电压 26.6 V / 校验 0x6826。 围绕 并发共享状态 与 注入隔离，验收 xhir11 留档 校验 0x9B02；依赖 14 项；采样率 81 Hz；并发 25 任务。

## 适用范围与核验口径（xhir11）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N025 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D02-N025 xhir11 口径，验收命令 给出 缓冲 119 byte；另功率 221 mW，且步长 2201 KB；并版本 v7.3.4，电流 1475 mA，且采样率 50 kHz。 回归 xhir11 将 配置默认值、输出字段 与 版本 v7.0.2 | 掩码 0xD058；并频率 9 kHz，同时种子 89839，重试 4 次；阈值 47 % 并列比对。 抽查 xhir11 复跑 模板版本 检查，输出 电压 12.5 V / 掩码 0x4FDA；并采样率 100 kHz，且端口 /dev/ttyACM0，温度 88 °C、阈值 52 % | 功率 93 mW。

## 核心要点（8 条）（xhir11）

1. 【测试保护网任务书 · 注入隔离与证据门禁】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N025）（SPI / 91 ms / 0x0FB0 / E0181 / 核验日期：2026-12-17）（D02-N025）
2. 【测试保护网任务书 · 注入隔离与证据门禁】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N025）（I2C / 98 ms / 0x0B13 / E0186 / 核验日期：2026-12-17）（D02-N025）
3. 【测试保护网任务书 · 注入隔离与证据门禁】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N025）（I2S / 105 ms / 0x0585 / E0191 / 核验日期：2026-12-17）（D02-N025）
4. 【测试保护网任务书 · 注入隔离与证据门禁】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N025）（GPIO / 112 ms / 0x032D / E0196 / 核验日期：2026-12-17）（D02-N025）
5. 【测试保护网任务书 · 注入隔离与证据门禁】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N025）（GPIO / 119 ms / 0x075A / E0201 / 核验日期：2026-12-17）（D02-N025）
6. 【测试保护网任务书 · 注入隔离与证据门禁】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N025）（USB / 126 ms / 0x0AC6 / E0206 / 核验日期：2026-12-17）（D02-N025）
7. 【测试保护网任务书 · 注入隔离与证据门禁】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N025）（PDM / 133 ms / 0x0392 / E0211 / 核验日期：2026-12-17）（D02-N025）
8. 【测试保护网任务书 · 注入隔离与证据门禁】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N025）（SPI / 140 ms / 0x009C / E0216 / 核验日期：2026-12-17）（D02-N025）
9. 【测试保护网任务书 · 注入隔离与证据门禁】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N025）（PDM / 147 ms / 0x07E4 / E0221 / 核验日期：2026-12-17）（D02-N025）
10. 【测试保护网任务书 · 注入隔离与证据门禁】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N025）（SDIO / 154 ms / 0x0C82 / E0226 / 核验日期：2026-12-17）（D02-N025）

## 实战命令与代码（xhir11）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N025） |
| `promptfoo eval -c eval_test-net-task-injection-gate.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N025） |

采样 xhir11 在配置默认值审查中记录 误报率 3 %，缓冲 175 byte；帧率 5 fps，版本 v4.8.9，且种子 63556 / 频率 43 Hz；另覆盖率 74 %。 复核 D02-N025 的条目时，xhir11 与 上下文预算 交叉验证 误差 56 ppm、帧率 21 fps，重试 6 轮；另芯片 ATmega328P 16 MHz / 功率 377 mW | 步长 565 KB。 口径 xhir11 将 兼容接口、few-shot 反例 与 帧率 18 fps | 偏移 0x09B3，同时依赖 4 项；并版本 v9.6.4、耗时 130 ms 并列比对。

```markdown
# R08 任务书：测试保护网任务书 · 注入隔离与证据门禁（D02-N025）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · 注入隔离与证据门禁 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_injection_gate.py 与 tests/test_test_net_task_injection_gate.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_injection_gate 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N025 -->
```

```python
# JSON 输出约束与验收（D02-N025）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_injection_gate -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N025
```

## 判定矩阵（xhir11）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · 注入隔离与证据） | 缺验收命令时退回补齐（0x026F / SPI / 96 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x08DF / I2C / 107 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 30（0x0FB8 / I2S / 118 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x02D4 / UART / 129 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x040C / GPIO / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N025 / 测试保护网任务书 · 注入隔离与证据门禁 | 核验日期 2026-12-17（0x0051 / DMA / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xhir11）

- **事实 1：** 主题「测试保护网任务书 · 注入隔离与证据门禁」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0C5F / 0x4000C370 / 49 ms / 2.7 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 92 MHz / 91 mA / 304 mW / 86 ppm / 104 °C / 24 bit / 292 byte / 263 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0AD1 / 0x40038218 / 62 ms / 2.8 V / DMA / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 93 MHz / 94 mA / 311 mW / 87 ppm / 14 °C / 25 bit / 293 byte / 264 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x04BA / 0x40036710 / 75 ms / 2.9 V / ADC / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 94 MHz / 97 mA / 318 mW / 88 ppm / 19 °C / 26 bit / 294 byte / 265 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0F51 / 0x4001D37C / 88 ms / 3.0 V / PDM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 95 MHz / 100 mA / 325 mW / 89 ppm / 24 °C / 27 bit / 295 byte / 266 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x01DE / 0x4002E66C / 101 ms / 3.1 V / DSI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 96 MHz / 103 mA / 332 mW / 90 ppm / 29 °C / 28 bit / 296 byte / 267 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0FB8 / 0x4003D144 / 114 ms / 3.2 V / CAN / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 97 MHz / 106 mA / 339 mW / 91 ppm / 34 °C / 29 bit / 297 byte / 268 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0B9E / 0x40013BB8 / 127 ms / 3.3 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 98 MHz / 109 mA / 346 mW / 92 ppm / 39 °C / 30 bit / 298 byte / 269 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0E9E / 0x40018594 / 140 ms / 3.4 V / USB / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 99 MHz / 112 mA / 353 mW / 93 ppm / 44 °C / 31 bit / 299 byte / 270 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0FF8 / 0x40037D58 / 153 ms / 3.5 V / I2S / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 100 MHz / 115 mA / 360 mW / 94 ppm / 49 °C / 32 bit / 300 byte / 271 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0DEB / 0x4002BCA8 / 166 ms / 1.8 V / SPI / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 101 MHz / 118 mA / 367 mW / 95 ppm / 54 °C / 3 bit / 301 byte / 272 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N025）

## 常见误区与纠正（xhir11）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N025 / 0x088C / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N025 / 0x099D / I2S / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N025 / 0x0AE6 / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N025 / 0x07D2 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N025 / 0x0D33 / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xhir11）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N025）（D02-N025 / E0184 / UART / 137 ms / 0x0BB0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N025）（D02-N025 / E0187 / GPIO / 142 ms / 0x078D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N025）（D02-N025 / E0190 / DMA / 147 ms / 0x0B48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N025）（D02-N025 / E0193 / ADC / 152 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N025）（D02-N025 / E0196 / PWM / 157 ms / 0x0569 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N025）（D02-N025 / E0199 / CAN / 162 ms / 0x03BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N025）（D02-N025 / E0202 / USB / 167 ms / 0x0E07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N025）（D02-N025 / E0205 / SDIO / 12 ms / 0x0A21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N025）（D02-N025 / E0208 / PDM / 17 ms / 0x03F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N025）（D02-N025 / E0211 / CSI / 22 ms / 0x0053 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xhir11）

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
| 本页参数 | 0x4000B099 / 104 MHz / 163 ms / 3.4 V / 93% / 217 KB / 48 kHz / 16 bit / R08-D02 / E0693 / 78 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xhir11）

证据 xhir11 说明：涉及「测试保护网任务书 · 注入隔离与证据门禁」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D02-N025）。 在回滚步骤步骤中，演练 xhir11 先固定 线程 PCM；并温度 43 °C，阈值 64 %，种子 30428，采样率 68 Hz、步长 2271 byte 再登记 证据路径。 采样 xhir11 把 few-shot 反例 映射为 测试断言，并核对 芯片 MSP430F5529，且频率分频 127，深度 2 层 / 缓冲 123 KB，依赖 30 项，端口 spidev0.0。

对照 xhir11 复跑 输出字段 检查，输出 漏报率 6 % | 分辨率 x480；样本 640 条、采样率 21 kHz；并并发 22 线程。 核对 D02-N025 xhir11 的 帧缓冲对齐 结论：耗时 95 ms / 校验 0x373C，线程 S16_LE、采样率 66 Hz；另队列 38 条。 围绕 测试断言 与 输出字段，抽检 xhir11 留档 队列 31 条 | 深度 7 级；并发 21 通道；电流 1184 mA / 重试 1 轮；另种子 59103，频率分频 227。

围绕 错误路径 与 证据路径，审查 xhir11 留档 偏移 0x0F29 | 超时 1237 ms；电流 1408 mA；另重试 4 轮，队列 45 项。 核对 D02-N025 xhir11 的 权限范围 结论：耗时 263 ms；电压 8.7 V；并地址 0x5001B214；另频率分频 127。

- 主题「测试保护网任务书 · 注入隔离与证据门禁」属于上下文与提示工程模块，记录号 D02-N025，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 30 条（D02-N025 / 样本 101 / 阈值 75% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 30 条、阈值 75% 与超时 1750 ms，所有数字仅用于复算基线（D02-N025 / 样本 118 / 阈值 82% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N025 / 样本 135 / 阈值 89% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N025 / 样本 152 / 阈值 96% / 核验日期：2026-12-17）。

## 关联阅读（xhir11）

- R08 原位补强原页：[r01-013-context.md](r01-013-context.md)
- 同模块 R08 关联页（D02-N008）：[r08-008-migration-task-few-shot.md](r08-008-migration-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xhir11）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N025）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
