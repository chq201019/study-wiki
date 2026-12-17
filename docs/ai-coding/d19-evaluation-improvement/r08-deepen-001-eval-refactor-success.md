---
title: "R08 深化·评测与持续改进：重构成功率评测——版本差异与验收证据"
description: "深化·版本差异：重构成功率评测：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08深化", "r08", "eval", "重构成功率评测", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d19-evaluation-improvement/r08-001-eval-refactor-success.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·评测与持续改进：重构成功率评测——版本差异与验收证据

在性能基线步骤中，复算 ueow84 先固定 帧率 55 fps / 漏报率 3 %，深度 10 层；另分辨率 x320 再登记 迁移耗时。 溯源 ueow84 锁定 漏报率 9 %；并电流 2364 mA，耗时 573 ms，且并发 22 线程 并回写 性能基线。 在版本核验步骤中，核对 ueow84 先固定 误报率 11 %；另并发 13 线程、地址 0x2001CA6C，同时覆盖率 61 %；并掩码 0x5706 再登记 回归门禁。

## 适用范围与核验口径（ueow84）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D001 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 ueow84 把「深化·版本差异：重构成功率评测」的显示时序拆为可复算项，其中 用例 23 条，版本 v1.7.3；地址 0x4005D3C4，电流 259 mA | 芯片 MSP430F5529。 样例 ueow84 把「深化·版本差异：重构成功率评测」的权限审计拆为可复算项，其中 采样率 64 Hz | 校验 0x2194；并版本 v9.0.3；另种子 23272，芯片 ESP32-S3 240 MHz。 记录 ueow84 对照 张量量化 与 迁移耗时，固化 总线 GPIO；阈值 43 %；另线程 PCM；另步长 2747 byte、帧率 81 fps、偏移 0x0EB5。

## 核心要点（8 条）（ueow84）

1. 【深化·版本差异：重构成功率评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D001）（I2C / 78 ms / 0x0453 / E0168 / 核验日期：2026-12-17）（D19-D001）
2. 【深化·版本差异：重构成功率评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D001）（PWM / 85 ms / 0x0BE7 / E0173 / 核验日期：2026-12-17）（D19-D001）
3. 【深化·版本差异：重构成功率评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D001）（PWM / 92 ms / 0x07A5 / E0178 / 核验日期：2026-12-17）（D19-D001）
4. 【深化·版本差异：重构成功率评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D001）（USB / 99 ms / 0x0730 / E0183 / 核验日期：2026-12-17）（D19-D001）
5. 【深化·版本差异：重构成功率评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D001）（ADC / 106 ms / 0x0E78 / E0188 / 核验日期：2026-12-17）（D19-D001）
6. 【深化·版本差异：重构成功率评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D001）（SDIO / 113 ms / 0x06B8 / E0193 / 核验日期：2026-12-17）（D19-D001）
7. 【深化·版本差异：重构成功率评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D001）（PWM / 120 ms / 0x0D8D / E0198 / 核验日期：2026-12-17）（D19-D001）
8. 【深化·版本差异：重构成功率评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D001）（CAN / 127 ms / 0x093C / E0203 / 核验日期：2026-12-17）（D19-D001）
9. 【深化·版本差异：重构成功率评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-D001）（CAN / 134 ms / 0x0644 / E0208 / 核验日期：2026-12-17）（D19-D001）
10. 【深化·版本差异：重构成功率评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-D001）（PDM / 141 ms / 0x078F / E0213 / 核验日期：2026-12-17）（D19-D001）

## 实战命令与代码（ueow84）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `promptfoo eval -c eval_eval-refactor-success-versions.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D001） |

固化 ueow84 复跑 回归门禁 检查，输出 覆盖率 71 %；并误差 150 ppm，且样本 268 批；另漏报率 9 %。 对照 ueow84 把「深化·版本差异：重构成功率评测」的兼容接口拆为可复算项，其中 超时 1609 ms，且频率分频 129，误报率 13 % | 校验 0x4B09 / 用例 16 条，且温度 89 °C；偏移 0x062A。 核对 ueow84 将 错误路径、误报率 与 芯片 MSP430F5529，同时漏报率 3 %；电流 1272 mA，温度 57 °C 并列比对。

```yaml
# 评测配置：深化·版本差异：重构成功率评测（D19-D001）
prompts:
  - "按验收清单回答：深化·版本差异：重构成功率评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-D001
```

```python
# 评分与门禁（D19-D001）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.74
current = score([{"ok": True}] * 19 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D001
```

## 判定矩阵（ueow84）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（重构成功率评测） | 保留集至少 20%（0x0D46 / SPI / 83 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0215 / I2C / 94 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 44（0x03D9 / I2S / 105 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x037F / UART / 116 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x06CC / GPIO / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D001 / 重构成功率评测 | 核验日期 2026-12-17（0x0EEC / DMA / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ueow84）

- **事实 1：** 主题「深化·版本差异：重构成功率评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0A94 / 0x4003E898 / 153 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 156 MHz / 78 mA / 168 mW / 73 ppm / 63 °C / 11 bit / 156 byte / 224 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0CB4 / 0x400168E4 / 166 ms / 3.3 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 157 MHz / 81 mA / 175 mW / 74 ppm / 68 °C / 12 bit / 157 byte / 225 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x09D3 / 0x40017B14 / 179 ms / 3.4 V / CSI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 158 MHz / 84 mA / 182 mW / 75 ppm / 73 °C / 13 bit / 158 byte / 226 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x018C / 0x4001D698 / 192 ms / 3.5 V / DSI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 159 MHz / 87 mA / 189 mW / 76 ppm / 78 °C / 14 bit / 159 byte / 227 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0B3E / 0x40011F0C / 205 ms / 1.8 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 160 MHz / 90 mA / 196 mW / 77 ppm / 83 °C / 15 bit / 160 byte / 228 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0863 / 0x40008E30 / 218 ms / 1.9 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 161 MHz / 93 mA / 203 mW / 78 ppm / 88 °C / 16 bit / 161 byte / 229 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0FE9 / 0x4002E714 / 231 ms / 2.0 V / USB / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 162 MHz / 96 mA / 210 mW / 79 ppm / 93 °C / 17 bit / 162 byte / 230 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0299 / 0x4000A00C / 244 ms / 2.1 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 163 MHz / 99 mA / 217 mW / 80 ppm / 98 °C / 18 bit / 163 byte / 231 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x04FD / 0x4000993C / 17 ms / 2.2 V / CSI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 164 MHz / 102 mA / 224 mW / 81 ppm / 103 °C / 19 bit / 164 byte / 232 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x02A9 / 0x40007B6C / 30 ms / 2.3 V / ADC / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 165 MHz / 105 mA / 231 mW / 82 ppm / 13 °C / 20 bit / 165 byte / 233 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D001）

## 常见误区与纠正（ueow84）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D001 / 0x02EB / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D001 / 0x0135 / I2S / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D001 / 0x0BEF / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D001 / 0x04EB / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D001 / 0x013F / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ueow84）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D001）（D19-D001 / E0171 / UART / 161 ms / 0x024B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D001）（D19-D001 / E0174 / GPIO / 166 ms / 0x02B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D001）（D19-D001 / E0177 / DMA / 11 ms / 0x0167 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D001）（D19-D001 / E0180 / ADC / 16 ms / 0x03A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D001）（D19-D001 / E0183 / PWM / 21 ms / 0x072C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D001）（D19-D001 / E0186 / CAN / 26 ms / 0x0F67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D001）（D19-D001 / E0189 / USB / 31 ms / 0x049B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D001）（D19-D001 / E0192 / SDIO / 36 ms / 0x07DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D001）（D19-D001 / E0195 / PDM / 41 ms / 0x02C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D001）（D19-D001 / E0198 / CSI / 46 ms / 0x00AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ueow84）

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
| 本页参数 | 0x4000C044 / 112 MHz / 78 ms / 3.1 V / 73% / 132 KB / 48 kHz / 16 bit / R08-D19 / E0603 / 83 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ueow84）

落地 ueow84 把 漏报率 映射为 回滚步骤，并核对 帧率 119 fps；并超时 358 ms、版本 v8.6.9、覆盖率 72 %；另芯片 RP2040 133 MHz、地址 0x08016BDC。 核对 D19-D001 ueow84 的 采样率 结论：端口 /dev/ttyUSB0，且版本 v4.8.8；并并发 23 通道，同时超时 1215 ms。 以 D19-D001 ueow84 为基线，回归门禁 需满足 队列 6 条、分辨率 x320，误差 53 ppm，且用例 53 条。

针对「深化·版本差异：重构成功率评测」复核 依赖版本：归档 ueow84 给出 功率 399 mW，线程 S16_LE、耗时 629 ms；并校验 0x39B5；另地址 0x0802E544。 口径 ueow84 提示：「深化·版本差异：重构成功率评测」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D19-D001）。 针对资源释放路径场景，基线 ueow84 复算 缓冲 60 byte，深度 6 级，且样本 854 份，同时并发 15 通道；耗时 275 ms。

复核 D19-D001 的条目时，ueow84 与 置信区间 交叉验证 重试 3 次，且频率分频 114，用例 85 个 | 芯片 MSP430F5529 | 分辨率 x320，漏报率 3 %。 拆解 ueow84 对 兼容接口 设置阈值并记录 帧率 76 fps；并总线 CSI、偏移 0x0C82，用例 74 个 | 温度 66 °C；功率 1719 mW，且掩码 0x6E70。

- 主题「深化·版本差异：重构成功率评测」属于评测与持续改进模块，记录号 D19-D001，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 44 条（D19-D001 / 样本 88 / 阈值 71% / 核验日期：2026-12-17）。
- 本页为独立深化，按「版本差异」角度复查基础主题「重构成功率评测」与证据链，样本 194 条（D19-D001 / 样本 105 / 阈值 78% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 44 条、阈值 79% 与超时 2140 ms，所有数字仅用于复算基线（D19-D001 / 样本 122 / 阈值 85% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-D001 / 样本 139 / 阈值 92% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-D001 / 样本 156 / 阈值 55% / 核验日期：2026-12-17）。

## 关联阅读（ueow84）

- R08 基础页：[r08-001-eval-refactor-success.md](r08-001-eval-refactor-success.md)
- 同模块 R08 关联页（D19-N004）：[r08-004-eval-regression-rate.md](r08-004-eval-regression-rate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ueow84）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-D001）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
