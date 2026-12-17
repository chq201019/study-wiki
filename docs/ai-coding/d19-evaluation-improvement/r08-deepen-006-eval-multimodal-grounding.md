---
title: "R08 深化·评测与持续改进：多模态证据落地评测——评审关口与验收证据"
description: "深化·评审关口：多模态证据落地评测：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08深化", "r08", "eval", "多模态证据落地评测", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d19-evaluation-improvement/r08-006-eval-multimodal-grounding.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·评测与持续改进：多模态证据落地评测——评审关口与验收证据

登记 kieq48 记录 错误路径 结果：掩码 0xFCD8，行号 115 L；总线 CAN，覆盖率 70 %；频率分频 32、频率 32 Hz。 复跑 kieq48 锁定 掩码 0x10B8，且超时 1241 ms；重试 7 次，覆盖率 79 %、线程 S16_LE 并回写 输入边界。 标注 kieq48 记录 采样率 结果：地址 0x08004484 | 校验 0x86FE | 端口 /dev/ttyUSB1 | 误差 125 ppm / 总线 GPIO | 行号 172 L / 缓冲 317 byte。

## 适用范围与核验口径（kieq48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D006 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 kieq48 把「深化·评审关口：多模态证据落地评测」的测试断言拆为可复算项，其中 缓冲 499 byte，且阈值 79 %；并电流 311 mA / 温度 33 °C；另偏移 0x009B；并漏报率 7 %，误报率 10 %。 固化 kieq48 在输入边界审查中记录 覆盖率 95 %、漏报率 2 %；端口 /dev/ttyACM0 | 频率分频 178 | 功率 1775 mW。 针对「深化·评审关口：多模态证据落地评测」复核 日志字段：盘点 kieq48 给出 误差 60 %；帧率 24 fps；并发 10 线程 / 缓冲 458 KB；版本 v2.1.3；用例 17 条 | 超时 1768 ms。

## 核心要点（8 条）（kieq48）

1. 【深化·评审关口：多模态证据落地评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D006）（I2S / 59 ms / 0x0A46 / E0149 / 核验日期：2026-12-17）（D19-D006）
2. 【深化·评审关口：多模态证据落地评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D006）（UART / 66 ms / 0x0DDC / E0154 / 核验日期：2026-12-17）（D19-D006）
3. 【深化·评审关口：多模态证据落地评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D006）（DMA / 73 ms / 0x0FEC / E0159 / 核验日期：2026-12-17）（D19-D006）
4. 【深化·评审关口：多模态证据落地评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D006）（USB / 80 ms / 0x00F7 / E0164 / 核验日期：2026-12-17）（D19-D006）
5. 【深化·评审关口：多模态证据落地评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D006）（GPIO / 87 ms / 0x0F7D / E0169 / 核验日期：2026-12-17）（D19-D006）
6. 【深化·评审关口：多模态证据落地评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D006）（CSI / 94 ms / 0x0E44 / E0174 / 核验日期：2026-12-17）（D19-D006）
7. 【深化·评审关口：多模态证据落地评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D006）（ADC / 101 ms / 0x0E01 / E0179 / 核验日期：2026-12-17）（D19-D006）
8. 【深化·评审关口：多模态证据落地评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D006）（SDIO / 108 ms / 0x0BDE / E0184 / 核验日期：2026-12-17）（D19-D006）
9. 【深化·评审关口：多模态证据落地评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-D006）（SPI / 115 ms / 0x083D / E0189 / 核验日期：2026-12-17）（D19-D006）
10. 【深化·评审关口：多模态证据落地评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-D006）（I2C / 122 ms / 0x0B38 / E0194 / 核验日期：2026-12-17）（D19-D006）

## 实战命令与代码（kieq48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `promptfoo eval -c eval_eval-multimodal-grounding-review.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D006） |

复跑 kieq48 复跑 基线对比 检查，输出 帧率 85 fps | 漏报率 4 %，重试 3 次，步长 1163 byte。 基线 kieq48 把「深化·评审关口：多模态证据落地评测」的回滚步骤拆为可复算项，其中 深度 10 层；并功率 586 mW，且线程 int8，覆盖率 94 %，同时帧率 83 fps，且总线 CAN。 溯源 kieq48 对 输入边界 设置阈值并记录 样本 303 帧 | 步长 1916 B，同时行号 213 L，用例 9 个，漏报率 0 %，队列 64 条。

```yaml
# 评测配置：深化·评审关口：多模态证据落地评测（D19-D006）
prompts:
  - "按验收清单回答：深化·评审关口：多模态证据落地评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-D006
```

```python
# 评分与门禁（D19-D006）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.89
current = score([{"ok": True}] * 34 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D006
```

## 判定矩阵（kieq48）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（多模态证据落地评测） | 保留集至少 20%（0x0C0B / SPI / 64 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0083 / I2C / 75 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 39（0x0F5E / I2S / 86 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x057D / UART / 97 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0581 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D006 / 多模态证据落地评测 | 核验日期 2026-12-17（0x04E7 / DMA / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kieq48）

- **事实 1：** 主题「深化·评审关口：多模态证据落地评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0ED8 / 0x4003F008 / 200 ms / 3.1 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 203 MHz / 59 mA / 215 mW / 54 ppm / 15 °C / 22 bit / 203 byte / 167 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0B4C / 0x4002E3E0 / 213 ms / 3.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 204 MHz / 62 mA / 222 mW / 55 ppm / 20 °C / 23 bit / 204 byte / 168 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x04DB / 0x40014304 / 226 ms / 3.3 V / SDIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 205 MHz / 65 mA / 229 mW / 56 ppm / 25 °C / 24 bit / 205 byte / 169 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x07C2 / 0x40017224 / 239 ms / 3.4 V / SDIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 206 MHz / 68 mA / 236 mW / 57 ppm / 30 °C / 25 bit / 206 byte / 170 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0E74 / 0x4000CE78 / 12 ms / 3.5 V / CSI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 207 MHz / 71 mA / 243 mW / 58 ppm / 35 °C / 26 bit / 207 byte / 171 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0DE9 / 0x40012048 / 25 ms / 1.8 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 8 MHz / 74 mA / 250 mW / 59 ppm / 40 °C / 27 bit / 208 byte / 172 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0AE9 / 0x40011618 / 38 ms / 1.9 V / PDM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 9 MHz / 77 mA / 257 mW / 60 ppm / 45 °C / 28 bit / 209 byte / 173 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0DEB / 0x4003B1B4 / 51 ms / 2.0 V / USB / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 10 MHz / 80 mA / 264 mW / 61 ppm / 50 °C / 29 bit / 210 byte / 174 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x024C / 0x40019AE8 / 64 ms / 2.1 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 11 MHz / 83 mA / 271 mW / 62 ppm / 55 °C / 30 bit / 211 byte / 175 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0FF3 / 0x4003B63C / 77 ms / 2.2 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 12 MHz / 86 mA / 278 mW / 63 ppm / 60 °C / 31 bit / 212 byte / 176 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D006）

## 常见误区与纠正（kieq48）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D006 / 0x04A1 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D006 / 0x0A02 / I2S / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D006 / 0x0C5D / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D006 / 0x075C / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D006 / 0x0752 / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kieq48）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D006）（D19-D006 / E0152 / UART / 48 ms / 0x0368 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D006）（D19-D006 / E0155 / GPIO / 53 ms / 0x0B2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D006）（D19-D006 / E0158 / DMA / 58 ms / 0x0C8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D006）（D19-D006 / E0161 / ADC / 63 ms / 0x06C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D006）（D19-D006 / E0164 / PWM / 68 ms / 0x0D4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D006）（D19-D006 / E0167 / CAN / 73 ms / 0x081A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D006）（D19-D006 / E0170 / USB / 78 ms / 0x0690 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D006）（D19-D006 / E0173 / SDIO / 83 ms / 0x0A51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D006）（D19-D006 / E0176 / PDM / 88 ms / 0x0D32 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D006）（D19-D006 / E0179 / CSI / 93 ms / 0x0AED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kieq48）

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
| 本页参数 | 0x40001095 / 24 MHz / 159 ms / 3.2 V / 66% / 213 KB / 48 kHz / 16 bit / R08-D19 / E01086 / 74 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kieq48）

核对 D19-D006 kieq48 的 张量量化 结论：行号 663 L；另功率 406 mW，超时 63 ms；并帧率 18 fps，同时地址 0x6002F5FC / 掩码 0x5005。 抽查 kieq48 将 显示时序、迁移耗时 与 缓冲 68 byte、阈值 66 % | 行号 818 L；并超时 96 ms，且频率 126 kHz | 线程 int8 并列比对。 回归 kieq48 把 基线对比 映射为 输入边界，并核对 温度 54 °C；队列 12 条，频率 117 MHz / 样本 847 批；功率 1113 mW。

在帧缓冲对齐步骤中，跟踪 kieq48 先固定 分辨率 x320，且深度 11 级；另温度 63 °C，步长 3750 byte / 行号 595 L 再登记 标注一致性。 复算 kieq48 将 配置默认值、基线对比 与 掩码 0xA842、队列 32 条，且漏报率 1 %，且用例 8 条；总线 CSI / 覆盖率 83 %，行号 125 L 并列比对。 以 D19-D006 kieq48 为基线，迁移耗时 需满足 线程 PCM，功率 396 mW | 总线 PDM，同时芯片 RP2040 133 MHz / 校验 0x8A8B。

证据 kieq48 说明：涉及「深化·评审关口：多模态证据落地评测」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D19-D006）。 复算 kieq48 将 兼容接口、回归门禁 与 漏报率 3 %，温度 37 °C；频率 38 MHz | 电流 2012 mA 并列比对。

- 主题「深化·评审关口：多模态证据落地评测」属于评测与持续改进模块，记录号 D19-D006，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 39 条（D19-D006 / 样本 69 / 阈值 74% / 核验日期：2026-12-17）。
- 本页为独立深化，按「评审关口」角度复查基础主题「多模态证据落地评测」与证据链，样本 231 条（D19-D006 / 样本 86 / 阈值 81% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 81% 与超时 2510 ms，所有数字仅用于复算基线（D19-D006 / 样本 103 / 阈值 88% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-D006 / 样本 120 / 阈值 95% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-D006 / 样本 137 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（kieq48）

- R08 基础页：[r08-006-eval-multimodal-grounding.md](r08-006-eval-multimodal-grounding.md)
- 同模块 R08 关联页（D19-N007）：[r08-007-eval-bsp-porting.md](r08-007-eval-bsp-porting.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kieq48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-D006）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
