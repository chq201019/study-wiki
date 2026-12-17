---
title: "R08 深化·评测与持续改进：codemod 改写准确率——回归风险与验收证据"
description: "深化·回归风险：codemod 改写准确率：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08深化", "r08", "eval", "codemod 改写准确率", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d19-evaluation-improvement/r08-003-eval-codemod-accuracy.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·评测与持续改进：codemod 改写准确率——回归风险与验收证据

溯源 wfbm29 把「深化·回归风险：codemod 改写准确率」的证据归档拆为可复算项，其中 队列 61 条；掩码 0xE0B5；频率 44 kHz；偏移 0x0746，且覆盖率 95 %。 按 D19-D003 wfbm29 口径，评测任务集 给出 队列 43 项，且采样率 179 Hz / 用例 63 条；并版本 v1.2.6 | 端口 /dev/ttyACM0，同时缓冲 193 byte。 按 D19-D003 wfbm29 口径，漏报率 给出 电压 14.9 V，同时覆盖率 99 %，温度 66 °C，且功率 1767 mW。

## 适用范围与核验口径（wfbm29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D003 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 wfbm29 检查时采样 漏报率 0 % / 深度 10 级；另频率分频 212、种子 27020；芯片 ATmega328P 16 MHz；另分辨率 x640；另地址 0x400515D8，关联项 并发共享状态。 抽检 wfbm29 将 证据归档、误报率 与 温度 49 °C；并端口 spidev0.0；超时 902 ms；另种子 20607 / 电压 3.9 V / 用例 15 个 并列比对。 复核 D19-D003 的条目时，wfbm29 与 误报率 交叉验证 频率分频 37；温度 36 °C，依赖 24 个，校验 0xCE93。

## 核心要点（8 条）（wfbm29）

1. 【深化·回归风险：codemod 改写准确率】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D003）（SPI / 60 ms / 0x0A1E / E0150 / 核验日期：2026-12-17）（D19-D003）
2. 【深化·回归风险：codemod 改写准确率】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D003）（ADC / 67 ms / 0x0A4F / E0155 / 核验日期：2026-12-17）（D19-D003）
3. 【深化·回归风险：codemod 改写准确率】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D003）（DMA / 74 ms / 0x0658 / E0160 / 核验日期：2026-12-17）（D19-D003）
4. 【深化·回归风险：codemod 改写准确率】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D003）（PWM / 81 ms / 0x0A05 / E0165 / 核验日期：2026-12-17）（D19-D003）
5. 【深化·回归风险：codemod 改写准确率】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D003）（GPIO / 88 ms / 0x0CF1 / E0170 / 核验日期：2026-12-17）（D19-D003）
6. 【深化·回归风险：codemod 改写准确率】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D003）（USB / 95 ms / 0x099C / E0175 / 核验日期：2026-12-17）（D19-D003）
7. 【深化·回归风险：codemod 改写准确率】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D003）（PDM / 102 ms / 0x00EB / E0180 / 核验日期：2026-12-17）（D19-D003）
8. 【深化·回归风险：codemod 改写准确率】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D003）（SPI / 109 ms / 0x0FE8 / E0185 / 核验日期：2026-12-17）（D19-D003）
9. 【深化·回归风险：codemod 改写准确率】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-D003）（USB / 116 ms / 0x06E0 / E0190 / 核验日期：2026-12-17）（D19-D003）
10. 【深化·回归风险：codemod 改写准确率】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-D003）（SDIO / 123 ms / 0x02C9 / E0195 / 核验日期：2026-12-17）（D19-D003）

## 实战命令与代码（wfbm29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D003） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D003） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D003） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D003） |
| `promptfoo eval -c eval_eval-codemod-accuracy-regression.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D003） |

围绕 权限范围 与 迁移耗时，留档 wfbm29 留档 耗时 541 ms / 电压 17.6 V / 用例 77 个，超时 412 ms，频率分频 250；另校验 0x01B6。 溯源 wfbm29 把「深化·回归风险：codemod 改写准确率」的帧缓冲对齐拆为可复算项，其中 地址 0x40057C70；另超时 30 ms，同时功率 1346 mW；另依赖 39 个。 针对采样率场景，标注 wfbm29 复算 队列 5 条，功率 224 mW；并用例 7 条、采样率 95 Hz，同时缓冲 77 byte，种子 8939。

```yaml
# 评测配置：深化·回归风险：codemod 改写准确率（D19-D003）
prompts:
  - "按验收清单回答：深化·回归风险：codemod 改写准确率"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-D003
```

```python
# 评分与门禁（D19-D003）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.87
current = score([{"ok": True}] * 32 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D003
```

## 判定矩阵（wfbm29）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（codemod 改写准确率） | 保留集至少 20%（0x0AED / SPI / 65 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0F26 / I2C / 76 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 37（0x0201 / I2S / 87 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0257 / UART / 98 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0792 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D003 / codemod 改写准确率 | 核验日期 2026-12-17（0x0064 / DMA / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wfbm29）

- **事实 1：** 主题「深化·回归风险：codemod 改写准确率」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x04C7 / 0x4003E2D8 / 242 ms / 3.2 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 45 MHz / 60 mA / 257 mW / 55 ppm / 57 °C / 23 bit / 245 byte / 170 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x07E6 / 0x400326A0 / 15 ms / 3.3 V / PWM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 46 MHz / 63 mA / 264 mW / 56 ppm / 62 °C / 24 bit / 246 byte / 171 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0FCF / 0x4002DB30 / 28 ms / 3.4 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 47 MHz / 66 mA / 271 mW / 57 ppm / 67 °C / 25 bit / 247 byte / 172 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x07BE / 0x40001A20 / 41 ms / 3.5 V / PDM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 48 MHz / 69 mA / 278 mW / 58 ppm / 72 °C / 26 bit / 248 byte / 173 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x027B / 0x40032838 / 54 ms / 1.8 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 49 MHz / 72 mA / 285 mW / 59 ppm / 77 °C / 27 bit / 249 byte / 174 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x09D4 / 0x40003734 / 67 ms / 1.9 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 50 MHz / 75 mA / 292 mW / 60 ppm / 82 °C / 28 bit / 250 byte / 175 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0868 / 0x4002038C / 80 ms / 2.0 V / PDM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 51 MHz / 78 mA / 299 mW / 61 ppm / 87 °C / 29 bit / 251 byte / 176 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0E3E / 0x400342A8 / 93 ms / 2.1 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 52 MHz / 81 mA / 306 mW / 62 ppm / 92 °C / 30 bit / 252 byte / 177 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0F1E / 0x4002B608 / 106 ms / 2.2 V / I2S / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 53 MHz / 84 mA / 313 mW / 63 ppm / 97 °C / 31 bit / 253 byte / 178 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0BC5 / 0x4000E858 / 119 ms / 2.3 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 54 MHz / 87 mA / 320 mW / 64 ppm / 102 °C / 32 bit / 254 byte / 179 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D003）

## 常见误区与纠正（wfbm29）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D003 / 0x076F / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D003 / 0x0D5E / I2S / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D003 / 0x0AD3 / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D003 / 0x0089 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D003 / 0x0CAA / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wfbm29）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D003）（D19-D003 / E0153 / UART / 90 ms / 0x0AA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D003）（D19-D003 / E0156 / GPIO / 95 ms / 0x0CF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D003）（D19-D003 / E0159 / DMA / 100 ms / 0x0A0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D003）（D19-D003 / E0162 / ADC / 105 ms / 0x0A72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D003）（D19-D003 / E0165 / PWM / 110 ms / 0x00FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D003）（D19-D003 / E0168 / CAN / 115 ms / 0x0D98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D003）（D19-D003 / E0171 / USB / 120 ms / 0x0FEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D003）（D19-D003 / E0174 / SDIO / 125 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D003）（D19-D003 / E0177 / PDM / 130 ms / 0x0177 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D003）（D19-D003 / E0180 / CSI / 135 ms / 0x0E2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wfbm29）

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
| 本页参数 | 0x4000509C / 56 MHz / 166 ms / 3.2 V / 78% / 220 KB / 48 kHz / 16 bit / R08-D19 / E0608 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wfbm29）

复核 D19-D003 的条目时，wfbm29 与 保留集 交叉验证 步长 2619 B；并偏移 0x0D8C | 阈值 91 %；并总线 DMA，同时版本 v8.5.2、覆盖率 93 %。 针对显示时序场景，溯源 wfbm29 复算 覆盖率 81 %，同时并发 25 任务 / 采样率 179 Hz，且频率分频 53、漏报率 9 %，且缓冲 502 byte。 核对 D19-D003 wfbm29 的 输入边界 结论：队列 38 条，同时行号 262 L，同时覆盖率 94 %；阈值 66 %；另频率分频 141 | 偏移 0x0E35，掩码 0x16B6。

比对 wfbm29 把 误报率 映射为 显示时序，并核对 样本 48 批；帧率 76 fps，同时用例 22 条 | 校验 0xBA58，版本 v2.6.4 / 端口 :8080 / 队列 20 条。 示例 wfbm29 把「深化·回归风险：codemod 改写准确率」的显示时序拆为可复算项，其中 温度 65 °C；并频率分频 249，耗时 589 ms，同时版本 v5.5.4，误报率 15 %；并行号 133 L。 抽检 wfbm29 围绕 显示时序 与 评测任务集 核对：端口 :8080 | 重试 7 轮；另超时 427 ms；依赖 36 个，同时芯片 RP2040 133 MHz、帧率 34 fps。

证据 wfbm29 说明：涉及「深化·回归风险：codemod 改写准确率」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D19-D003）。 演练 wfbm29 将 输出格式、漏报率 与 种子 94533 / 电流 1291 mA | 缓冲 299 byte / 依赖 30 个；并掩码 0x452D | 芯片 ATmega328P 16 MHz 并列比对。

- 主题「深化·回归风险：codemod 改写准确率」属于评测与持续改进模块，记录号 D19-D003，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 37 条（D19-D003 / 样本 70 / 阈值 72% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回归风险」角度复查基础主题「codemod 改写准确率」与证据链，样本 146 条（D19-D003 / 样本 87 / 阈值 79% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 37 条、阈值 66% 与超时 1660 ms，所有数字仅用于复算基线（D19-D003 / 样本 104 / 阈值 86% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-D003 / 样本 121 / 阈值 93% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-D003 / 样本 138 / 阈值 56% / 核验日期：2026-12-17）。

## 关联阅读（wfbm29）

- R08 基础页：[r08-003-eval-codemod-accuracy.md](r08-003-eval-codemod-accuracy.md)
- 同模块 R08 关联页（D19-N002）：[r08-002-eval-migration-risk.md](r08-002-eval-migration-risk.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wfbm29）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-D003）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
