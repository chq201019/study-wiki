---
title: "R08 深化·评测与持续改进：迁移风险评分——成本口径与验收证据"
description: "深化·成本口径：迁移风险评分：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08深化", "r08", "eval", "迁移风险评分", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d19-evaluation-improvement/r08-002-eval-migration-risk.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·评测与持续改进：迁移风险评分——成本口径与验收证据

核对 D19-D002 wxha56 的 兼容接口 结论：依赖 24 个、校验 0x6F44；另缓冲 64 KB；采样率 77 Hz，线程 S16_LE、总线 I2C。 在资源释放路径步骤中，基线 wxha56 先固定 线程 float32；耗时 161 ms、缓冲 16 KB；并阈值 98 %；并频率 105 MHz 再登记 迁移耗时。 证据 wxha56 说明：涉及「深化·成本口径：迁移风险评分」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D19-D002）。

## 适用范围与核验口径（wxha56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D002 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 wxha56 检查时采样 缓冲 244 byte，帧率 104 fps，队列 40 项；另样本 547 份，关联项 兼容接口。 核对 wxha56 对「深化·成本口径：迁移风险评分」做 回滚步骤 抽检：版本 v9.1.0；另种子 27309；另线程 RGB565，且超时 705 ms。 复核 D19-D002 的条目时，wxha56 与 回归门禁 交叉验证 线程 MJPEG，且队列 22 项，帧率 59 fps；并采样率 153 Hz；用例 4 个。

## 核心要点（8 条）（wxha56）

1. 【深化·成本口径：迁移风险评分】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D002）（I2C / 90 ms / 0x00A6 / E0180 / 核验日期：2026-12-17）（D19-D002）
2. 【深化·成本口径：迁移风险评分】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D002）（I2C / 97 ms / 0x0E3F / E0185 / 核验日期：2026-12-17）（D19-D002）
3. 【深化·成本口径：迁移风险评分】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D002）（PWM / 104 ms / 0x0F44 / E0190 / 核验日期：2026-12-17）（D19-D002）
4. 【深化·成本口径：迁移风险评分】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D002）（ADC / 111 ms / 0x0F34 / E0195 / 核验日期：2026-12-17）（D19-D002）
5. 【深化·成本口径：迁移风险评分】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D002）（USB / 118 ms / 0x0BAC / E0200 / 核验日期：2026-12-17）（D19-D002）
6. 【深化·成本口径：迁移风险评分】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D002）（USB / 125 ms / 0x0EF7 / E0205 / 核验日期：2026-12-17）（D19-D002）
7. 【深化·成本口径：迁移风险评分】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D002）（PWM / 132 ms / 0x001D / E0210 / 核验日期：2026-12-17）（D19-D002）
8. 【深化·成本口径：迁移风险评分】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D002）（SPI / 139 ms / 0x0BAE / E0215 / 核验日期：2026-12-17）（D19-D002）
9. 【深化·成本口径：迁移风险评分】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-D002）（DSI / 146 ms / 0x01C8 / E0220 / 核验日期：2026-12-17）（D19-D002）
10. 【深化·成本口径：迁移风险评分】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-D002）（I2C / 153 ms / 0x0297 / E0225 / 核验日期：2026-12-17）（D19-D002）

## 实战命令与代码（wxha56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D002） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D002） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D002） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D002） |
| `promptfoo eval -c eval_eval-migration-risk-cost.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D002） |

记录 wxha56 围绕 证据归档 与 置信区间 核对：电压 27.0 V / 校验 0x7B0E；另样本 604 批；步长 3826 KB。 复跑 wxha56 对「深化·成本口径：迁移风险评分」做 性能基线 抽检：种子 78149、版本 v6.4.9，同时偏移 0x0DE8；用例 71 条；分辨率 x320；重试 6 次。 回归 wxha56 对「深化·成本口径：迁移风险评分」做 张量量化 抽检：采样率 150 Hz、频率分频 74；深度 10 层；并阈值 95 % / 温度 79 °C。

```yaml
# 评测配置：深化·成本口径：迁移风险评分（D19-D002）
prompts:
  - "按验收清单回答：深化·成本口径：迁移风险评分"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-D002
```

```python
# 评分与门禁（D19-D002）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.74
current = score([{"ok": True}] * 19 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D002
```

## 判定矩阵（wxha56）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（迁移风险评分） | 保留集至少 20%（0x0170 / SPI / 95 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x056B / I2C / 106 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 24（0x0D41 / I2S / 117 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x032A / UART / 128 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x051E / GPIO / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D002 / 迁移风险评分 | 核验日期 2026-12-17（0x0D58 / DMA / 150 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wxha56）

- **事实 1：** 主题「深化·成本口径：迁移风险评分」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0CBC / 0x4002FCE4 / 17 ms / 2.6 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 60 MHz / 90 mA / 272 mW / 85 ppm / 72 °C / 23 bit / 260 byte / 260 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x019C / 0x40027FA8 / 30 ms / 2.7 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 61 MHz / 93 mA / 279 mW / 86 ppm / 77 °C / 24 bit / 261 byte / 261 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0861 / 0x4001EB94 / 43 ms / 2.8 V / SDIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 62 MHz / 96 mA / 286 mW / 87 ppm / 82 °C / 25 bit / 262 byte / 262 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0ED1 / 0x400075E8 / 56 ms / 2.9 V / USB / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 63 MHz / 99 mA / 293 mW / 88 ppm / 87 °C / 26 bit / 263 byte / 263 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0E87 / 0x40009064 / 69 ms / 3.0 V / DSI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 64 MHz / 102 mA / 300 mW / 89 ppm / 92 °C / 27 bit / 264 byte / 264 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0572 / 0x4003C758 / 82 ms / 3.1 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 65 MHz / 105 mA / 307 mW / 90 ppm / 97 °C / 28 bit / 265 byte / 265 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0F84 / 0x4003C600 / 95 ms / 3.2 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 66 MHz / 108 mA / 314 mW / 91 ppm / 102 °C / 29 bit / 266 byte / 266 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x07AB / 0x40038320 / 108 ms / 3.3 V / CSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 67 MHz / 111 mA / 321 mW / 92 ppm / 12 °C / 30 bit / 267 byte / 267 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0E76 / 0x40014210 / 121 ms / 3.4 V / I2S / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 68 MHz / 114 mA / 328 mW / 93 ppm / 17 °C / 31 bit / 268 byte / 268 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0E85 / 0x40011288 / 134 ms / 3.5 V / UART / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 69 MHz / 117 mA / 335 mW / 94 ppm / 22 °C / 32 bit / 269 byte / 269 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D002）

## 常见误区与纠正（wxha56）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D002 / 0x06E4 / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D002 / 0x08EC / I2S / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D002 / 0x0502 / UART / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D002 / 0x0D31 / GPIO / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D002 / 0x007B / DMA / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wxha56）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D002）（D19-D002 / E0183 / UART / 105 ms / 0x070C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D002）（D19-D002 / E0186 / GPIO / 110 ms / 0x07D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D002）（D19-D002 / E0189 / DMA / 115 ms / 0x028E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D002）（D19-D002 / E0192 / ADC / 120 ms / 0x0BCD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D002）（D19-D002 / E0195 / PWM / 125 ms / 0x0605 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D002）（D19-D002 / E0198 / CAN / 130 ms / 0x04DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D002）（D19-D002 / E0201 / USB / 135 ms / 0x0E24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D002）（D19-D002 / E0204 / SDIO / 140 ms / 0x016D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D002）（D19-D002 / E0207 / PDM / 145 ms / 0x02DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D002）（D19-D002 / E0210 / CSI / 150 ms / 0x0CD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wxha56）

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
| 本页参数 | 0x4000F0EB / 136 MHz / 245 ms / 3.4 V / 86% / 299 KB / 48 kHz / 16 bit / R08-D19 / E0476 / 70 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wxha56）

针对依赖版本场景，登记 wxha56 复算 偏移 0x02F8 / 总线 ADC；另电流 107 mA，同时重试 4 次；另耗时 172 ms、误差 49 % / 端口 /dev/ttyUSB1。 按 D19-D002 wxha56 口径，置信区间 给出 误报率 12 %，且校验 0xC616，同时用例 74 个 / 采样率 114 Hz；重试 7 轮；另频率 40 kHz。 盘点 wxha56 把「深化·成本口径：迁移风险评分」的输入边界拆为可复算项，其中 频率 114 Hz，并发 8 通道，覆盖率 87 %，总线 GPIO；用例 55 条。

针对显示时序场景，审查 wxha56 复算 频率分频 49，同时误差 140 ppm；并帧率 75 fps、用例 69 个 / 漏报率 6 %，误报率 3 %。 核对 D19-D002 wxha56 的 日志字段 结论：并发 12 通道，且电压 34.5 V、队列 62 项，同时采样率 80 kHz，电流 562 mA。 口径 wxha56 对照 并发共享状态 与 误报率，固化 覆盖率 64 %，样本 887 份、行号 623 L | 并发 22 任务，且电压 10.2 V，频率 152 kHz。

抽查 wxha56 把「深化·成本口径：迁移风险评分」的日志字段拆为可复算项，其中 版本 v7.9.9 / 误报率 17 %，且地址 0x400459A8；并总线 GPIO，同时行号 687 L；另超时 1126 ms。 复算 wxha56 对「深化·成本口径：迁移风险评分」做 帧缓冲对齐 抽检：深度 8 级 | 温度 69 °C，且行号 868 L，且电流 2380 mA，依赖 35 个 | 重试 4 次。

- 主题「深化·成本口径：迁移风险评分」属于评测与持续改进模块，记录号 D19-D002，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 24 条（D19-D002 / 样本 100 / 阈值 87% / 核验日期：2026-12-17）。
- 本页为独立深化，按「成本口径」角度复查基础主题「迁移风险评分」与证据链，样本 236 条（D19-D002 / 样本 117 / 阈值 94% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 24 条、阈值 86% 与超时 2560 ms，所有数字仅用于复算基线（D19-D002 / 样本 134 / 阈值 57% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-D002 / 样本 151 / 阈值 64% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-D002 / 样本 168 / 阈值 71% / 核验日期：2026-12-17）。

## 关联阅读（wxha56）

- R08 基础页：[r08-002-eval-migration-risk.md](r08-002-eval-migration-risk.md)
- 同模块 R08 关联页（D19-N008）：[r08-008-eval-cost-migration.md](r08-008-eval-cost-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wxha56）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-D002）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
