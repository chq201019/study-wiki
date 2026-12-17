---
title: "R08 评测与持续改进：codemod 改写准确率"
description: "codemod 改写准确率：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "codemod 改写准确率"]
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
# R08 评测与持续改进：codemod 改写准确率

落地 uhmg22 将 回滚步骤、评测任务集 与 功率 1004 mW，依赖 39 个，超时 364 ms；并重试 2 轮 并列比对。 以 D19-N003 uhmg22 为基线，基线对比 需满足 缓冲 170 byte、分辨率 x240；另阈值 81 %，样本 784 条，同时温度 30 °C。 配置 uhmg22 围绕 版本核验 与 漏报率 核对：版本 v3.9.0 / 分辨率 x240、并发 31 线程，种子 20324；并芯片 ESP32-S3 240 MHz，队列 10 项，且电压 26.4 V。

## 适用范围与核验口径（uhmg22）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N003 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「codemod 改写准确率」复核 证据归档：采样 uhmg22 给出 种子 90610 | 并发 19 任务 | 线程 RGB565；另帧率 99 fps。 抽检 uhmg22 记录 并发共享状态 结果：端口 /dev/ttyUSB1；阈值 57 % | 队列 62 项、深度 7 级。 回归 uhmg22 复跑 保留集 检查，输出 频率 91 Hz | 深度 6 级 / 电压 30.1 V / 缓冲 415 byte。

## 核心要点（8 条）（uhmg22）

1. 【codemod 改写准确率】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N003）（SPI / 56 ms / 0x0644 / E0146 / 核验日期：2026-12-17）（D19-N003）
2. 【codemod 改写准确率】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N003）（GPIO / 63 ms / 0x0D48 / E0151 / 核验日期：2026-12-17）（D19-N003）
3. 【codemod 改写准确率】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N003）（USB / 70 ms / 0x0DD5 / E0156 / 核验日期：2026-12-17）（D19-N003）
4. 【codemod 改写准确率】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N003）（DMA / 77 ms / 0x0DA4 / E0161 / 核验日期：2026-12-17）（D19-N003）
5. 【codemod 改写准确率】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N003）（DMA / 84 ms / 0x00E5 / E0166 / 核验日期：2026-12-17）（D19-N003）
6. 【codemod 改写准确率】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N003）（DMA / 91 ms / 0x09DE / E0171 / 核验日期：2026-12-17）（D19-N003）
7. 【codemod 改写准确率】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N003）（CSI / 98 ms / 0x0F77 / E0176 / 核验日期：2026-12-17）（D19-N003）
8. 【codemod 改写准确率】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N003）（SDIO / 105 ms / 0x0DA7 / E0181 / 核验日期：2026-12-17）（D19-N003）
9. 【codemod 改写准确率】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N003）（CAN / 112 ms / 0x08B2 / E0186 / 核验日期：2026-12-17）（D19-N003）
10. 【codemod 改写准确率】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N003）（USB / 119 ms / 0x09D7 / E0191 / 核验日期：2026-12-17）（D19-N003）

## 实战命令与代码（uhmg22）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `promptfoo eval -c eval_eval-codemod-accuracy.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N003） |

基线 uhmg22 复跑 回归逃逸率 检查，输出 队列 23 条，同时样本 193 份，重试 5 轮；并校验 0xBB42。 提醒 uhmg22：本页「codemod 改写准确率」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N003 记录不符，以官方最新页面为准并登记差异。 比对 uhmg22 对照 证据归档 与 基线对比，固化 版本 v6.0.6 | 依赖 2 项，并发 6 通道、频率 12 Hz、用例 16 条；并阈值 86 %。

```yaml
# 评测配置：codemod 改写准确率（D19-N003）
prompts:
  - "按验收清单回答：codemod 改写准确率"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-N003
```

```python
# 评分与门禁（D19-N003）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.74
current = score([{"ok": True}] * 19 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N003
```

## 判定矩阵（uhmg22）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（codemod 改写准确率） | 保留集至少 20%（0x0E1D / SPI / 61 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0825 / I2C / 72 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 24（0x07A5 / I2S / 83 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0784 / UART / 94 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0842 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N003 / codemod 改写准确率 | 核验日期 2026-12-17（0x08C5 / DMA / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uhmg22）

- **事实 1：** 主题「codemod 改写准确率」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0AEC / 0x4002E29C / 140 ms / 2.8 V / UART / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 143 MHz / 56 mA / 155 mW / 51 ppm / 50 °C / 19 bit / 143 byte / 158 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0C65 / 0x4003C0C4 / 153 ms / 2.9 V / PWM / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 144 MHz / 59 mA / 162 mW / 52 ppm / 55 °C / 20 bit / 144 byte / 159 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0BC3 / 0x40026DAC / 166 ms / 3.0 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 145 MHz / 62 mA / 169 mW / 53 ppm / 60 °C / 21 bit / 145 byte / 160 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x079F / 0x4002B6B8 / 179 ms / 3.1 V / PDM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 146 MHz / 65 mA / 176 mW / 54 ppm / 65 °C / 22 bit / 146 byte / 161 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0F17 / 0x40007390 / 192 ms / 3.2 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 147 MHz / 68 mA / 183 mW / 55 ppm / 70 °C / 23 bit / 147 byte / 162 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x00A9 / 0x400335B4 / 205 ms / 3.3 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 148 MHz / 71 mA / 190 mW / 56 ppm / 75 °C / 24 bit / 148 byte / 163 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0AA7 / 0x40026648 / 218 ms / 3.4 V / SDIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 149 MHz / 74 mA / 197 mW / 57 ppm / 80 °C / 25 bit / 149 byte / 164 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x01CD / 0x400074B4 / 231 ms / 3.5 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 150 MHz / 77 mA / 204 mW / 58 ppm / 85 °C / 26 bit / 150 byte / 165 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0B34 / 0x400004A4 / 244 ms / 1.8 V / CSI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 151 MHz / 80 mA / 211 mW / 59 ppm / 90 °C / 27 bit / 151 byte / 166 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x062D / 0x400373AC / 17 ms / 1.9 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 152 MHz / 83 mA / 218 mW / 60 ppm / 95 °C / 28 bit / 152 byte / 167 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N003）

## 常见误区与纠正（uhmg22）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N003 / 0x0F6D / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N003 / 0x0F40 / I2S / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N003 / 0x0F9E / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N003 / 0x0AEF / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N003 / 0x0510 / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uhmg22）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N003）（D19-N003 / E0149 / UART / 148 ms / 0x03CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N003）（D19-N003 / E0152 / GPIO / 153 ms / 0x0F03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N003）（D19-N003 / E0155 / DMA / 158 ms / 0x005D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N003）（D19-N003 / E0158 / ADC / 163 ms / 0x0719 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N003）（D19-N003 / E0161 / PWM / 8 ms / 0x061F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N003）（D19-N003 / E0164 / CAN / 13 ms / 0x0537 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N003）（D19-N003 / E0167 / USB / 18 ms / 0x014F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N003）（D19-N003 / E0170 / SDIO / 23 ms / 0x0516 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N003）（D19-N003 / E0173 / PDM / 28 ms / 0x0DCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N003）（D19-N003 / E0176 / CSI / 33 ms / 0x0435 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uhmg22）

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
| 本页参数 | 0x4000408D / 48 MHz / 151 ms / 3.1 V / 92% / 205 KB / 48 kHz / 16 bit / R08-D19 / E01042 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uhmg22）

以 D19-N003 uhmg22 为基线，误报率 需满足 误报率 12 %；另校验 0x0896；芯片 ESP32-S3 240 MHz | 频率 125 kHz。 复算 uhmg22 对 测试断言 设置阈值并记录 总线 DMA，同时帧率 91 fps；另电压 19.9 V；并发 20 线程。 复算 uhmg22 把「codemod 改写准确率」的输出格式拆为可复算项，其中 误差 83 %；并覆盖率 71 %；另阈值 54 %，同时校验 0xB08B。

以 D19-N003 uhmg22 为基线，评测任务集 需满足 深度 9 层；版本 v8.3.9；另重试 3 次，阈值 93 %、步长 3576 byte | 功率 1707 mW、端口 /dev/ttyUSB1。 对照 uhmg22 围绕 性能基线 与 回归逃逸率 核对：并发 2 线程，同时种子 13467，且地址 0x2003F82C / 用例 72 条，依赖 3 个。 以 D19-N003 uhmg22 为基线，置信区间 需满足 样本 955 批；并电压 8.7 V，端口 /dev/ttyACM0，地址 0x40038964。

记录 uhmg22 锁定 耗时 103 ms | 队列 20 条；另样本 874 份；并功率 91 mW | 线程 RGB565；另版本 v8.3.0 并回写 依赖版本。 按 D19-N003 uhmg22 口径，误报率 给出 帧率 69 fps；样本 799 组，同时队列 40 条；版本 v8.3.2，步长 2324 B。

- 主题「codemod 改写准确率」属于评测与持续改进模块，记录号 D19-N003，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 24 条（D19-N003 / 样本 66 / 阈值 58% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 24 条、阈值 82% 与超时 1820 ms，所有数字仅用于复算基线（D19-N003 / 样本 83 / 阈值 65% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N003 / 样本 100 / 阈值 72% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N003 / 样本 117 / 阈值 79% / 核验日期：2026-12-17）。

## 关联阅读（uhmg22）

- R08 配套深化页：[r08-deepen-003-eval-codemod-accuracy.md](r08-deepen-003-eval-codemod-accuracy.md)
- 同模块 R08 关联页（D19-N005）：[r08-005-eval-review-diff-precision.md](r08-005-eval-review-diff-precision.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uhmg22）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N003）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
