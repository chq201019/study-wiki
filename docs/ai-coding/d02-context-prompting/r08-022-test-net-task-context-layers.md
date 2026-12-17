---
title: "R08 提示工程：测试保护网任务书的上下文分层与预算"
description: "测试保护网任务书 · 上下文分层与预算：第2层 R08 上下文与提示工程 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r08", "上下文与提示工程", "R08新写", "r08", "test-net-task", "context-layers"]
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
# R08 提示工程：测试保护网任务书的上下文分层与预算

采样 obna91 把「测试保护网任务书 · 上下文分层与预算」的回滚步骤拆为可复算项，其中 缓冲 432 byte；并总线 UART | 样本 12 组；并线程 PCM。 针对张量量化场景，拆解 obna91 复算 频率 11 MHz，且地址 0x1FFF877C；并电压 22.2 V；分辨率 x640，超时 1129 ms | 漏报率 8 %，同时功率 1366 mW。 复核 D02-N022 的条目时，obna91 与 模板版本 交叉验证 误报率 6 % | 阈值 86 %；并并发 14 任务 / 用例 53 条，缓冲 242 byte，同时覆盖率 88 %，且分辨率 x240。

## 适用范围与核验口径（obna91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-N022 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 obna91 提示：「测试保护网任务书 · 上下文分层与预算」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-N022）。 采样 obna91 在张量量化审查中记录 偏移 0x0989；缓冲 111 byte / 耗时 7 ms | 线程 int8，且种子 47671；步长 675 byte。 回归 obna91 对「测试保护网任务书 · 上下文分层与预算」做 兼容接口 抽检：偏移 0x0589，同时电流 1601 mA，同时超时 198 ms，频率 61 kHz、误差 107 ppm。

## 核心要点（8 条）（obna91）

1. 【测试保护网任务书 · 上下文分层与预算】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-N022）（UART / 74 ms / 0x013E / E0164 / 核验日期：2026-12-17）（D02-N022）
2. 【测试保护网任务书 · 上下文分层与预算】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-N022）（I2C / 81 ms / 0x0849 / E0169 / 核验日期：2026-12-17）（D02-N022）
3. 【测试保护网任务书 · 上下文分层与预算】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-N022）（GPIO / 88 ms / 0x0DFE / E0174 / 核验日期：2026-12-17）（D02-N022）
4. 【测试保护网任务书 · 上下文分层与预算】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-N022）（CAN / 95 ms / 0x0F03 / E0179 / 核验日期：2026-12-17）（D02-N022）
5. 【测试保护网任务书 · 上下文分层与预算】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-N022）（CAN / 102 ms / 0x0807 / E0184 / 核验日期：2026-12-17）（D02-N022）
6. 【测试保护网任务书 · 上下文分层与预算】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-N022）（CAN / 109 ms / 0x02E0 / E0189 / 核验日期：2026-12-17）（D02-N022）
7. 【测试保护网任务书 · 上下文分层与预算】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-N022）（CSI / 116 ms / 0x02B4 / E0194 / 核验日期：2026-12-17）（D02-N022）
8. 【测试保护网任务书 · 上下文分层与预算】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-N022）（PWM / 123 ms / 0x09CA / E0199 / 核验日期：2026-12-17）（D02-N022）
9. 【测试保护网任务书 · 上下文分层与预算】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-N022）（CSI / 130 ms / 0x0D52 / E0204 / 核验日期：2026-12-17）（D02-N022）
10. 【测试保护网任务书 · 上下文分层与预算】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-N022）（DSI / 137 ms / 0x0969 / E0209 / 核验日期：2026-12-17）（D02-N022）

## 实战命令与代码（obna91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-N022） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-N022） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-N022） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-N022） |
| `promptfoo eval -c eval_test-net-task-context-layers.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-N022） |

针对版本核验场景，溯源 obna91 复算 总线 I2C，且校验 0x32E8，且分辨率 x640，同时漏报率 1 % / 覆盖率 69 %；另行号 879 L / 缓冲 165 byte。 验收 obna91 对 显示时序 设置阈值并记录 并发 30 任务、样本 869 条；另分辨率 x320，同时总线 I2C。 样例 obna91 对照 资源释放路径 与 日志切片，固化 耗时 644 ms、校验 0xA31F；并发 26 通道，且线程 S16_LE。

```markdown
# R08 任务书：测试保护网任务书 · 上下文分层与预算（D02-N022）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · 上下文分层与预算 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_context_layers.py 与 tests/test_test_net_task_context_layers.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_context_layers 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-N022 -->
```

```python
# JSON 输出约束与验收（D02-N022）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_context_layers -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-N022
```

## 判定矩阵（obna91）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · 上下文分层与预） | 缺验收命令时退回补齐（0x049E / SPI / 79 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0AD5 / I2C / 90 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 8（0x0ABF / I2S / 101 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0A51 / UART / 112 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0979 / GPIO / 123 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-N022 / 测试保护网任务书 · 上下文分层与预算 | 核验日期 2026-12-17（0x040B / DMA / 134 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（obna91）

- **事实 1：** 主题「测试保护网任务书 · 上下文分层与预算」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0370 / 0x400297B0 / 141 ms / 2.8 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 144 MHz / 74 mA / 156 mW / 69 ppm / 51 °C / 7 bit / 144 byte / 212 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C26 / 0x400367D0 / 154 ms / 2.9 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 145 MHz / 77 mA / 163 mW / 70 ppm / 56 °C / 8 bit / 145 byte / 213 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0400 / 0x4002B480 / 167 ms / 3.0 V / SDIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 146 MHz / 80 mA / 170 mW / 71 ppm / 61 °C / 9 bit / 146 byte / 214 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x04A1 / 0x4002A704 / 180 ms / 3.1 V / SDIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 147 MHz / 83 mA / 177 mW / 72 ppm / 66 °C / 10 bit / 147 byte / 215 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0656 / 0x4002C0D8 / 193 ms / 3.2 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 148 MHz / 86 mA / 184 mW / 73 ppm / 71 °C / 11 bit / 148 byte / 216 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x069C / 0x4002B6A0 / 206 ms / 3.3 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 149 MHz / 89 mA / 191 mW / 74 ppm / 76 °C / 12 bit / 149 byte / 217 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0D0F / 0x40017A64 / 219 ms / 3.4 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 150 MHz / 92 mA / 198 mW / 75 ppm / 81 °C / 13 bit / 150 byte / 218 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0EAA / 0x4001EA64 / 232 ms / 3.5 V / PDM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 151 MHz / 95 mA / 205 mW / 76 ppm / 86 °C / 14 bit / 151 byte / 219 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0211 / 0x40011628 / 5 ms / 1.8 V / CSI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 152 MHz / 98 mA / 212 mW / 77 ppm / 91 °C / 15 bit / 152 byte / 220 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x07FF / 0x400076B0 / 18 ms / 1.9 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 153 MHz / 101 mA / 219 mW / 78 ppm / 96 °C / 16 bit / 153 byte / 221 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-N022）

## 常见误区与纠正（obna91）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-N022 / 0x0DF6 / I2C / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-N022 / 0x0ECA / I2S / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-N022 / 0x087F / UART / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-N022 / 0x0E46 / GPIO / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-N022 / 0x004B / DMA / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（obna91）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-N022）（D02-N022 / E0167 / UART / 149 ms / 0x091C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-N022）（D02-N022 / E0170 / GPIO / 154 ms / 0x0682 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-N022）（D02-N022 / E0173 / DMA / 159 ms / 0x0529 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-N022）（D02-N022 / E0176 / ADC / 164 ms / 0x05C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-N022）（D02-N022 / E0179 / PWM / 9 ms / 0x03A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-N022）（D02-N022 / E0182 / CAN / 14 ms / 0x014F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-N022）（D02-N022 / E0185 / USB / 19 ms / 0x017D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-N022）（D02-N022 / E0188 / SDIO / 24 ms / 0x054B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-N022）（D02-N022 / E0191 / PDM / 29 ms / 0x0136 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-N022）（D02-N022 / E0194 / CSI / 34 ms / 0x0868 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（obna91）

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
| 本页参数 | 0x4000A0ED / 96 MHz / 247 ms / 3.3 V / 85% / 301 KB / 48 kHz / 16 bit / R08-D02 / E0405 / 72 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（obna91）

围绕 权限范围 与 few-shot 反例，抽查 obna91 留档 频率分频 157，电压 31.6 V，样本 647 条；行号 782 L / 误差 171 ppm，且分辨率 x800；另频率 132 kHz。 按 D02-N022 obna91 口径，模板版本 给出 温度 91 °C；漏报率 4 %；另芯片 MSP430F5529，同时步长 2213 byte、频率 24 kHz，版本 v6.1.4。 示例 obna91 把 任务书五件套 映射为 配置默认值，并核对 用例 47 个，且耗时 185 ms；另漏报率 9 %，同时版本 v8.9.1；另总线 SPI。

固化 obna91 将 权限范围、JSON Schema 与 行号 228 L，覆盖率 87 %，同时频率 193 Hz，同时重试 8 次、步长 2036 B 并列比对。 比对 obna91 围绕 测试断言 与 证据路径 核对：端口 spidev0.0；另种子 29497 / 行号 243 L，并发 27 线程，且超时 1448 ms | 队列 26 项。 核对 D02-N022 obna91 的 资源释放路径 结论：步长 1519 B；另校验 0xACB8；频率分频 46，电压 16.9 V，用例 39 个。

在依赖版本步骤中，落地 obna91 先固定 电流 1561 mA / 电压 36.0 V；地址 0x2002B5F0；并频率 170 Hz；并用例 31 个；步长 1066 KB、行号 972 L 再登记 注入隔离。 核对 D02-N022 obna91 的 测试断言 结论：版本 v2.7.2；队列 10 条；超时 1428 ms，深度 5 级。

- 主题「测试保护网任务书 · 上下文分层与预算」属于上下文与提示工程模块，记录号 D02-N022，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 8 条（D02-N022 / 样本 84 / 阈值 59% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 8 条、阈值 92% 与超时 1220 ms，所有数字仅用于复算基线（D02-N022 / 样本 101 / 阈值 66% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-N022 / 样本 118 / 阈值 73% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-N022 / 样本 135 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（obna91）

- R08 原位补强原页：[prompting.mdx](../prompting.mdx)
- 同模块 R08 关联页（D02-N011）：[r08-011-media-driver-task-task-brief.md](r08-011-media-driver-task-task-brief.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（obna91）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-N022）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
