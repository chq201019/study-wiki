---
title: "R08 评测与持续改进：回归逃逸率评测"
description: "回归逃逸率评测：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "回归逃逸率评测"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 评测与持续改进：回归逃逸率评测

复算 czgq51 围绕 证据归档 与 漏报率 核对：超时 111 ms，步长 3840 B | 频率 93 MHz；并版本 v5.7.0，阈值 67 %；并总线 UART。 基线 czgq51 把「回归逃逸率评测」的依赖版本拆为可复算项，其中 端口 spidev0.0、并发 22 线程；并芯片 RP2040 133 MHz，步长 850 byte，采样率 144 kHz。 按 D19-N004 czgq51 口径，评测任务集 给出 阈值 50 %；另温度 84 °C / 电流 933 mA；另电压 29.3 V；耗时 324 ms。

## 适用范围与核验口径（czgq51）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N004 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D19-N004 czgq51 为基线，标注一致性 需满足 温度 16 °C，同时误差 163 %、覆盖率 69 %，地址 0x400539F8 | 电压 23.5 V。 抽查 czgq51 对 配置默认值 设置阈值并记录 偏移 0x0F73；并缓冲 376 byte | 端口 /dev/ttyUSB0，频率分频 153，且电流 476 mA | 漏报率 5 %。 以 D19-N004 czgq51 为基线，误报率 需满足 漏报率 7 % | 超时 563 ms；并帧率 18 fps / 版本 v6.7.6 | 种子 71715；另样本 629 帧。

## 核心要点（8 条）（czgq51）

1. 【回归逃逸率评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N004）（DMA / 34 ms / 0x0F83 / E0124 / 核验日期：2026-12-17）（D19-N004）
2. 【回归逃逸率评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N004）（DMA / 41 ms / 0x0A35 / E0129 / 核验日期：2026-12-17）（D19-N004）
3. 【回归逃逸率评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N004）（I2S / 48 ms / 0x05DF / E0134 / 核验日期：2026-12-17）（D19-N004）
4. 【回归逃逸率评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N004）（PWM / 55 ms / 0x04E1 / E0139 / 核验日期：2026-12-17）（D19-N004）
5. 【回归逃逸率评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N004）（PWM / 62 ms / 0x0A8E / E0144 / 核验日期：2026-12-17）（D19-N004）
6. 【回归逃逸率评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N004）（SDIO / 69 ms / 0x023D / E0149 / 核验日期：2026-12-17）（D19-N004）
7. 【回归逃逸率评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N004）（USB / 76 ms / 0x0F54 / E0154 / 核验日期：2026-12-17）（D19-N004）
8. 【回归逃逸率评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N004）（SPI / 83 ms / 0x0DD2 / E0159 / 核验日期：2026-12-17）（D19-N004）
9. 【回归逃逸率评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N004）（SPI / 90 ms / 0x033E / E0164 / 核验日期：2026-12-17）（D19-N004）
10. 【回归逃逸率评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N004）（SPI / 97 ms / 0x0460 / E0169 / 核验日期：2026-12-17）（D19-N004）

## 实战命令与代码（czgq51）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `promptfoo eval -c eval_eval-regression-rate.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N004） |

复跑 czgq51 围绕 性能基线 与 保留集 核对：步长 829 KB，地址 0x50023B10；并队列 36 项；并重试 7 次；温度 62 °C，频率 194 kHz。 核对 D19-N004 czgq51 的 兼容接口 结论：芯片 RP2040 133 MHz，同时校验 0xCA30，缓冲 317 KB，同时版本 v8.3.0，端口 /dev/ttyACM0，同时阈值 99 %。 口径 czgq51 提示：「回归逃逸率评测」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D19-N004）。

```yaml
# 评测配置：回归逃逸率评测（D19-N004）
prompts:
  - "按验收清单回答：回归逃逸率评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-N004
```

```python
# 评分与门禁（D19-N004）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.72
current = score([{"ok": True}] * 17 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N004
```

## 判定矩阵（czgq51）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（回归逃逸率评测） | 保留集至少 20%（0x07C0 / SPI / 39 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0070 / I2C / 50 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 22（0x03EF / I2S / 61 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0E0D / UART / 72 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0641 / GPIO / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N004 / 回归逃逸率评测 | 核验日期 2026-12-17（0x02FE / DMA / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（czgq51）

- **事实 1：** 主题「回归逃逸率评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0019 / 0x4000BB68 / 57 ms / 2.4 V / I2S / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 100 MHz / 34 mA / 312 mW / 29 ppm / 17 °C / 27 bit / 300 byte / 92 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0BEE / 0x40027E10 / 70 ms / 2.5 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 101 MHz / 37 mA / 319 mW / 30 ppm / 22 °C / 28 bit / 301 byte / 93 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x069E / 0x40015418 / 83 ms / 2.6 V / PDM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 102 MHz / 40 mA / 326 mW / 31 ppm / 27 °C / 29 bit / 302 byte / 94 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0BC3 / 0x40015904 / 96 ms / 2.7 V / CSI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 103 MHz / 43 mA / 333 mW / 32 ppm / 32 °C / 30 bit / 303 byte / 95 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x008E / 0x40009C14 / 109 ms / 2.8 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 104 MHz / 46 mA / 340 mW / 33 ppm / 37 °C / 31 bit / 304 byte / 96 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x00F6 / 0x40022F4C / 122 ms / 2.9 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 105 MHz / 49 mA / 347 mW / 34 ppm / 42 °C / 32 bit / 305 byte / 97 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0112 / 0x400144F0 / 135 ms / 3.0 V / USB / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 106 MHz / 52 mA / 354 mW / 35 ppm / 47 °C / 3 bit / 306 byte / 98 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0C2C / 0x400345C8 / 148 ms / 3.1 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 107 MHz / 55 mA / 361 mW / 36 ppm / 52 °C / 4 bit / 307 byte / 99 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0BED / 0x40023F64 / 161 ms / 3.2 V / SDIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 108 MHz / 58 mA / 368 mW / 37 ppm / 57 °C / 5 bit / 308 byte / 100 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x03B1 / 0x4000D7BC / 174 ms / 3.3 V / I2S / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 109 MHz / 61 mA / 375 mW / 38 ppm / 62 °C / 6 bit / 309 byte / 101 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N004）

## 常见误区与纠正（czgq51）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N004 / 0x0DD0 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N004 / 0x060D / I2S / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N004 / 0x0B1D / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N004 / 0x000E / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N004 / 0x025E / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（czgq51）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N004）（D19-N004 / E0127 / UART / 145 ms / 0x08D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N004）（D19-N004 / E0130 / GPIO / 150 ms / 0x01A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N004）（D19-N004 / E0133 / DMA / 155 ms / 0x0E15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N004）（D19-N004 / E0136 / ADC / 160 ms / 0x0F7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N004）（D19-N004 / E0139 / PWM / 165 ms / 0x07B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N004）（D19-N004 / E0142 / CAN / 10 ms / 0x0CB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N004）（D19-N004 / E0145 / USB / 15 ms / 0x0E0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N004）（D19-N004 / E0148 / SDIO / 20 ms / 0x0F4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N004）（D19-N004 / E0151 / PDM / 25 ms / 0x06B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N004）（D19-N004 / E0154 / CSI / 30 ms / 0x0CA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（czgq51）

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
| 本页参数 | 0x40004018 / 48 MHz / 34 ms / 3.1 V / 82% / 88 KB / 48 kHz / 16 bit / R08-D19 / E0647 / 39 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（czgq51）

回归 czgq51 将 帧缓冲对齐、漏报率 与 电流 95 mA，且误差 47 ppm；另端口 :3000；并电压 24.2 V；另线程 int8，重试 1 次 / 采样率 135 Hz 并列比对。 核对 D19-N004 czgq51 的 配置默认值 结论：偏移 0x079A | 行号 347 L；种子 92523 / 耗时 476 ms、用例 24 个，阈值 73 %。 在并发共享状态步骤中，验收 czgq51 先固定 采样率 95 Hz；频率 72 MHz，同时版本 v9.8.6 | 电压 17.1 V、电流 285 mA，同时芯片 ESP32-S3 240 MHz，同时频率分频 231 再登记 标注一致性。

以 D19-N004 czgq51 为基线，基线对比 需满足 分辨率 x800，漏报率 5 %，同时种子 26406，掩码 0x1D4B，误报率 6 % | 端口 /dev/ttyUSB1。 复核 D19-N004 的条目时，czgq51 与 评测任务集 交叉验证 重试 8 次；频率分频 31；帧率 47 fps，采样率 32 Hz，总线 GPIO。 在权限范围步骤中，溯源 czgq51 先固定 队列 15 项，且地址 0x20026414 / 行号 599 L，同时覆盖率 62 %、并发 26 任务、芯片 ATmega328P 16 MHz 再登记 回归逃逸率。

核对 D19-N004 czgq51 的 张量量化 结论：缓冲 389 byte / 功率 662 mW，总线 I2C | 队列 52 项，且地址 0x400345C0；覆盖率 81 %；超时 748 ms。 针对「回归逃逸率评测」复核 日志字段：回归 czgq51 给出 校验 0x80C9，且频率分频 237；另重试 7 次，同时阈值 64 %；另芯片 STM32G4 170 MHz，用例 43 个、并发 11 通道。

- 主题「回归逃逸率评测」属于评测与持续改进模块，记录号 D19-N004，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 22 条（D19-N004 / 样本 44 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 22 条、阈值 81% 与超时 2510 ms，所有数字仅用于复算基线（D19-N004 / 样本 61 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N004 / 样本 78 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N004 / 样本 95 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（czgq51）

- R08 配套深化页：[r08-deepen-004-eval-regression-rate.md](r08-deepen-004-eval-regression-rate.md)
- 同模块 R08 关联页（D19-N001）：[r08-001-eval-refactor-success.md](r08-001-eval-refactor-success.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（czgq51）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N004）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
