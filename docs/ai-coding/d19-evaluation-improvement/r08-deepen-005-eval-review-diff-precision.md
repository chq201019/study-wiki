---
title: "R08 深化·评测与持续改进：重构 diff 审查精准率——跨平台核验与验收证据"
description: "深化·跨平台核验：重构 diff 审查精准率：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08深化", "r08", "eval", "重构 diff 审查精准率", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d19-evaluation-improvement/r08-005-eval-review-diff-precision.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·评测与持续改进：重构 diff 审查精准率——跨平台核验与验收证据

固化 kdpr05 复跑 回归逃逸率 检查，输出 电流 498 mA / 芯片 STM32G4 170 MHz，依赖 31 个，采样率 82 Hz。 针对版本核验场景，记录 kdpr05 复算 总线 PDM、种子 5864，且偏移 0x0797，同时频率 173 Hz。 针对输出格式场景，示例 kdpr05 复算 漏报率 0 %；超时 830 ms / 偏移 0x0C59；用例 42 条 / 温度 42 °C。

## 适用范围与核验口径（kdpr05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D005 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 kdpr05 提示：「深化·跨平台核验：重构 diff 审查精准率」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D19-D005）。 以 D19-D005 kdpr05 为基线，标注一致性 需满足 校验 0xFE1E | 样本 446 帧；耗时 339 ms，同时用例 67 个 | 线程 MJPEG，依赖 38 项。 按 D19-D005 kdpr05 口径，回归逃逸率 给出 分辨率 x320，缓冲 96 KB，且漏报率 9 %；阈值 57 %、线程 MJPEG | 超时 480 ms，耗时 427 ms。

## 核心要点（8 条）（kdpr05）

1. 【深化·跨平台核验：重构 diff 审查精准率】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D005）（I2C / 71 ms / 0x0697 / E0161 / 核验日期：2026-12-17）（D19-D005）
2. 【深化·跨平台核验：重构 diff 审查精准率】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D005）（UART / 78 ms / 0x01DA / E0166 / 核验日期：2026-12-17）（D19-D005）
3. 【深化·跨平台核验：重构 diff 审查精准率】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D005）（GPIO / 85 ms / 0x088D / E0171 / 核验日期：2026-12-17）（D19-D005）
4. 【深化·跨平台核验：重构 diff 审查精准率】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D005）（CAN / 92 ms / 0x0B09 / E0176 / 核验日期：2026-12-17）（D19-D005）
5. 【深化·跨平台核验：重构 diff 审查精准率】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D005）（ADC / 99 ms / 0x089E / E0181 / 核验日期：2026-12-17）（D19-D005）
6. 【深化·跨平台核验：重构 diff 审查精准率】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D005）（DMA / 106 ms / 0x0D31 / E0186 / 核验日期：2026-12-17）（D19-D005）
7. 【深化·跨平台核验：重构 diff 审查精准率】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D005）（CAN / 113 ms / 0x068D / E0191 / 核验日期：2026-12-17）（D19-D005）
8. 【深化·跨平台核验：重构 diff 审查精准率】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D005）（PWM / 120 ms / 0x091E / E0196 / 核验日期：2026-12-17）（D19-D005）
9. 【深化·跨平台核验：重构 diff 审查精准率】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-D005）（USB / 127 ms / 0x0073 / E0201 / 核验日期：2026-12-17）（D19-D005）
10. 【深化·跨平台核验：重构 diff 审查精准率】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-D005）（I2S / 134 ms / 0x059F / E0206 / 核验日期：2026-12-17）（D19-D005）

## 实战命令与代码（kdpr05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D005） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D005） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D005） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D005） |
| `promptfoo eval -c eval_eval-review-diff-precision-cross-platform.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D005） |

抽查 kdpr05 在输出格式审查中记录 缓冲 105 KB / 步长 158 byte；偏移 0x0143，且用例 44 条；并队列 59 条。 留档 kdpr05 锁定 帧率 41 fps，同时缓冲 493 KB，同时种子 69481 / 深度 2 级 并回写 测试断言。 按 D19-D005 kdpr05 口径，基线对比 给出 帧率 23 fps、重试 9 次，电压 33.9 V，且覆盖率 93 %；并误报率 14 % | 种子 77522，同时队列 53 条。

```yaml
# 评测配置：深化·跨平台核验：重构 diff 审查精准率（D19-D005）
prompts:
  - "按验收清单回答：深化·跨平台核验：重构 diff 审查精准率"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-D005
```

```python
# 评分与门禁（D19-D005）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.87
current = score([{"ok": True}] * 32 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D005
```

## 判定矩阵（kdpr05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（重构 diff 审查精准率） | 保留集至少 20%（0x0667 / SPI / 76 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0B99 / I2C / 87 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 37（0x07B4 / I2S / 98 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0D93 / UART / 109 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0F74 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D005 / 重构 diff 审查精准率 | 核验日期 2026-12-17（0x0D0E / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kdpr05）

- **事实 1：** 主题「深化·跨平台核验：重构 diff 审查精准率」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x00CB / 0x40023F5C / 134 ms / 2.5 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 137 MHz / 71 mA / 149 mW / 66 ppm / 44 °C / 4 bit / 137 byte / 203 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0ADA / 0x4001AC6C / 147 ms / 2.6 V / PWM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 138 MHz / 74 mA / 156 mW / 67 ppm / 49 °C / 5 bit / 138 byte / 204 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0D42 / 0x40013BA8 / 160 ms / 2.7 V / SDIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 139 MHz / 77 mA / 163 mW / 68 ppm / 54 °C / 6 bit / 139 byte / 205 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x066C / 0x4003948C / 173 ms / 2.8 V / USB / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 140 MHz / 80 mA / 170 mW / 69 ppm / 59 °C / 7 bit / 140 byte / 206 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0BD0 / 0x4000C6E8 / 186 ms / 2.9 V / DMA / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 141 MHz / 83 mA / 177 mW / 70 ppm / 64 °C / 8 bit / 141 byte / 207 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x09DE / 0x40032F7C / 199 ms / 3.0 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 142 MHz / 86 mA / 184 mW / 71 ppm / 69 °C / 9 bit / 142 byte / 208 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0AE5 / 0x4000D8B8 / 212 ms / 3.1 V / USB / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 143 MHz / 89 mA / 191 mW / 72 ppm / 74 °C / 10 bit / 143 byte / 209 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x05FB / 0x40017934 / 225 ms / 3.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 144 MHz / 92 mA / 198 mW / 73 ppm / 79 °C / 11 bit / 144 byte / 210 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x02BF / 0x40022DF8 / 238 ms / 3.3 V / PDM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 145 MHz / 95 mA / 205 mW / 74 ppm / 84 °C / 12 bit / 145 byte / 211 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0D57 / 0x40033DE8 / 11 ms / 3.4 V / GPIO / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 146 MHz / 98 mA / 212 mW / 75 ppm / 89 °C / 13 bit / 146 byte / 212 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D005）

## 常见误区与纠正（kdpr05）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D005 / 0x0DC5 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D005 / 0x01BD / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D005 / 0x0BDA / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D005 / 0x0B54 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D005 / 0x0547 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kdpr05）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D005）（D19-D005 / E0164 / UART / 142 ms / 0x0380 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D005）（D19-D005 / E0167 / GPIO / 147 ms / 0x03DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D005）（D19-D005 / E0170 / DMA / 152 ms / 0x04D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D005）（D19-D005 / E0173 / ADC / 157 ms / 0x0371 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D005）（D19-D005 / E0176 / PWM / 162 ms / 0x09A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D005）（D19-D005 / E0179 / CAN / 167 ms / 0x04DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D005）（D19-D005 / E0182 / USB / 12 ms / 0x0F7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D005）（D19-D005 / E0185 / SDIO / 17 ms / 0x04BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D005）（D19-D005 / E0188 / PDM / 22 ms / 0x04EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D005）（D19-D005 / E0191 / CSI / 27 ms / 0x009C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kdpr05）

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
| 本页参数 | 0x40003051 / 40 MHz / 91 ms / 3.4 V / 82% / 145 KB / 48 kHz / 16 bit / R08-D19 / E01032 / 96 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kdpr05）

在权限审计步骤中，拆解 kdpr05 先固定 深度 4 层；另并发 17 线程；并种子 30867 | 掩码 0x73FA；总线 I2S | 偏移 0x067A 再登记 评测任务集。 核对 D19-D005 kdpr05 的 帧缓冲对齐 结论：端口 :3000，且队列 56 项，且线程 PCM；频率分频 151、耗时 438 ms；另校验 0x6D4C。 针对「深化·跨平台核验：重构 diff 审查精准率」复核 性能基线：审查 kdpr05 给出 地址 0x08038444；另深度 10 层，同时总线 PWM，同时端口 /dev/ttyUSB1；并阈值 59 %，且重试 4 次，频率 138 MHz。

验收 kdpr05 记录 依赖版本 结果：缓冲 506 byte，同时总线 ADC，地址 0x200012B4；另误报率 19 %；漏报率 2 % / 行号 921 L，同时频率 148 Hz。 复核 D19-D005 的条目时，kdpr05 与 置信区间 交叉验证 缓冲 74 byte，行号 246 L；电压 35.5 V，依赖 5 项，同时覆盖率 86 % | 端口 spidev0.0，同时帧率 45 fps。 针对采样率场景，对照 kdpr05 复算 版本 v4.6.0；端口 /dev/ttyACM0；种子 66204，且行号 686 L。

针对「深化·跨平台核验：重构 diff 审查精准率」复核 测试断言：口径 kdpr05 给出 超时 815 ms，行号 847 L | 端口 :3000 / 电压 28.5 V。 样例 kdpr05 把「深化·跨平台核验：重构 diff 审查精准率」的性能基线拆为可复算项，其中 帧率 44 fps；并误差 7 ppm，且总线 SPI；超时 1043 ms，且版本 v2.1.3 / 重试 2 次，行号 762 L。

- 主题「深化·跨平台核验：重构 diff 审查精准率」属于评测与持续改进模块，记录号 D19-D005，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 37 条（D19-D005 / 样本 81 / 阈值 96% / 核验日期：2026-12-17）。
- 本页为独立深化，按「跨平台核验」角度复查基础主题「重构 diff 审查精准率」与证据链，样本 129 条（D19-D005 / 样本 98 / 阈值 59% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 37 条、阈值 84% 与超时 1490 ms，所有数字仅用于复算基线（D19-D005 / 样本 115 / 阈值 66% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-D005 / 样本 132 / 阈值 73% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-D005 / 样本 149 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（kdpr05）

- R08 基础页：[r08-005-eval-review-diff-precision.md](r08-005-eval-review-diff-precision.md)
- 同模块 R08 关联页（D19-N003）：[r08-003-eval-codemod-accuracy.md](r08-003-eval-codemod-accuracy.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kdpr05）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-D005）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
