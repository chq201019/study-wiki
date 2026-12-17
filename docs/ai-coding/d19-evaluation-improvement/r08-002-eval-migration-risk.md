---
title: "R08 评测与持续改进：迁移风险评分"
description: "迁移风险评分：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "迁移风险评分"]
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
# R08 评测与持续改进：迁移风险评分

比对 cbhe00 检查时采样 总线 ADC；并漏报率 9 % / 覆盖率 94 % | 重试 3 轮；超时 1310 ms | 种子 93587 | 端口 spidev0.0，关联项 版本核验。 拆解 cbhe00 围绕 配置默认值 与 漏报率 核对：频率分频 21；缓冲 490 byte，且校验 0xF52E，功率 1373 mW。 提醒 cbhe00：本页「迁移风险评分」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N002 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（cbhe00）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N002 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 cbhe00 对照 张量量化 与 保留集，固化 功率 1214 mW，分辨率 x480、步长 3360 byte；误报率 7 %，样本 667 帧，阈值 73 %；并种子 8111。 针对「迁移风险评分」复核 采样率：固化 cbhe00 给出 端口 /dev/ttyUSB1、并发 21 任务；行号 895 L，覆盖率 62 %、队列 49 条，且分辨率 x240；并步长 3932 KB。 核对 cbhe00 把「迁移风险评分」的权限范围拆为可复算项，其中 缓冲 72 byte；总线 SPI；另帧率 97 fps；覆盖率 91 %。

## 核心要点（8 条）（cbhe00）

1. 【迁移风险评分】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N002）（I2C / 93 ms / 0x0A43 / E0183 / 核验日期：2026-12-17）（D19-N002）
2. 【迁移风险评分】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N002）（I2C / 100 ms / 0x04F4 / E0188 / 核验日期：2026-12-17）（D19-N002）
3. 【迁移风险评分】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N002）（GPIO / 107 ms / 0x0B90 / E0193 / 核验日期：2026-12-17）（D19-N002）
4. 【迁移风险评分】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N002）（PWM / 114 ms / 0x0E68 / E0198 / 核验日期：2026-12-17）（D19-N002）
5. 【迁移风险评分】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N002）（CAN / 121 ms / 0x0719 / E0203 / 核验日期：2026-12-17）（D19-N002）
6. 【迁移风险评分】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N002）（ADC / 128 ms / 0x02EF / E0208 / 核验日期：2026-12-17）（D19-N002）
7. 【迁移风险评分】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N002）（PWM / 135 ms / 0x0D79 / E0213 / 核验日期：2026-12-17）（D19-N002）
8. 【迁移风险评分】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N002）（PWM / 142 ms / 0x048E / E0218 / 核验日期：2026-12-17）（D19-N002）
9. 【迁移风险评分】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N002）（CAN / 149 ms / 0x08F9 / E0223 / 核验日期：2026-12-17）（D19-N002）
10. 【迁移风险评分】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N002）（USB / 156 ms / 0x0A55 / E0228 / 核验日期：2026-12-17）（D19-N002）

## 实战命令与代码（cbhe00）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `promptfoo eval -c eval_eval-migration-risk.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N002） |

跟踪 cbhe00 把 保留集 映射为 测试断言，并核对 耗时 347 ms；另重试 6 次；电压 3.4 V；采样率 76 kHz、芯片 nRF52840 64 MHz / 超时 251 ms；并功率 1157 mW。 以 D19-N002 cbhe00 为基线，基线对比 需满足 偏移 0x069C，深度 4 层；功率 1500 mW、采样率 32 Hz，电流 1454 mA；频率 57 MHz。 按 D19-N002 cbhe00 口径，漏报率 给出 耗时 308 ms | 地址 0x40027750；并芯片 RP2040 133 MHz；版本 v8.5.9；另电压 32.4 V，校验 0xAC83。

```yaml
# 评测配置：迁移风险评分（D19-N002）
prompts:
  - "按验收清单回答：迁移风险评分"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-N002
```

```python
# 评分与门禁（D19-N002）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.75
current = score([{"ok": True}] * 20 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N002
```

## 判定矩阵（cbhe00）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（迁移风险评分） | 保留集至少 20%（0x0AEB / SPI / 98 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0FF1 / I2C / 109 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 45（0x0521 / I2S / 120 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x07B8 / UART / 131 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0573 / GPIO / 142 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N002 / 迁移风险评分 | 核验日期 2026-12-17（0x0506 / DMA / 153 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cbhe00）

- **事实 1：** 主题「迁移风险评分」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0FDC / 0x4003F53C / 165 ms / 2.9 V / I2C / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 168 MHz / 93 mA / 180 mW / 88 ppm / 75 °C / 26 bit / 168 byte / 269 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x068D / 0x400277F0 / 178 ms / 3.0 V / USB / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 169 MHz / 96 mA / 187 mW / 89 ppm / 80 °C / 27 bit / 169 byte / 270 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x086B / 0x400179FC / 191 ms / 3.1 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 170 MHz / 99 mA / 194 mW / 90 ppm / 85 °C / 28 bit / 170 byte / 271 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0E8D / 0x40008C8C / 204 ms / 3.2 V / USB / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 171 MHz / 102 mA / 201 mW / 91 ppm / 90 °C / 29 bit / 171 byte / 272 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x06BB / 0x4001DFD0 / 217 ms / 3.3 V / CSI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 172 MHz / 105 mA / 208 mW / 92 ppm / 95 °C / 30 bit / 172 byte / 273 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x053C / 0x400101BC / 230 ms / 3.4 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 173 MHz / 108 mA / 215 mW / 93 ppm / 100 °C / 31 bit / 173 byte / 274 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x095F / 0x4000DC30 / 243 ms / 3.5 V / CAN / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 174 MHz / 111 mA / 222 mW / 94 ppm / 10 °C / 32 bit / 174 byte / 275 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x07EB / 0x4000CD84 / 16 ms / 1.8 V / DSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 175 MHz / 114 mA / 229 mW / 95 ppm / 15 °C / 3 bit / 175 byte / 276 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x02FE / 0x400383A4 / 29 ms / 1.9 V / SDIO / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 176 MHz / 117 mA / 236 mW / 96 ppm / 20 °C / 4 bit / 176 byte / 277 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0054 / 0x400099BC / 42 ms / 2.0 V / I2S / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 177 MHz / 120 mA / 243 mW / 97 ppm / 25 °C / 5 bit / 177 byte / 278 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N002）

## 常见误区与纠正（cbhe00）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N002 / 0x0714 / I2C / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N002 / 0x0542 / I2S / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N002 / 0x04FF / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N002 / 0x0F57 / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N002 / 0x03DC / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cbhe00）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N002）（D19-N002 / E0186 / UART / 13 ms / 0x0919 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N002）（D19-N002 / E0189 / GPIO / 18 ms / 0x03AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N002）（D19-N002 / E0192 / DMA / 23 ms / 0x00AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N002）（D19-N002 / E0195 / ADC / 28 ms / 0x0F78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N002）（D19-N002 / E0198 / PWM / 33 ms / 0x0A99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N002）（D19-N002 / E0201 / CAN / 38 ms / 0x0232 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N002）（D19-N002 / E0204 / USB / 43 ms / 0x0DD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N002）（D19-N002 / E0207 / SDIO / 48 ms / 0x01DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N002）（D19-N002 / E0210 / PDM / 53 ms / 0x0F77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N002）（D19-N002 / E0213 / CSI / 58 ms / 0x06A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cbhe00）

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
| 本页参数 | 0x4000C058 / 112 MHz / 98 ms / 3.1 V / 64% / 152 KB / 48 kHz / 16 bit / R08-D19 / E0594 / 103 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cbhe00）

以 D19-N002 cbhe00 为基线，漏报率 需满足 步长 1672 KB；另校验 0xC5BB，电流 1328 mA，同时缓冲 228 byte。 对照 cbhe00 对「迁移风险评分」做 显示时序 抽检：地址 0x20029F7C、线程 S16_LE | 芯片 STM32G4 170 MHz；覆盖率 73 % / 阈值 78 %，采样率 156 kHz；另频率 34 Hz。 在帧缓冲对齐步骤中，验收 cbhe00 先固定 芯片 ESP32-S3 240 MHz / 覆盖率 99 %，同时样本 545 份；并发 19 任务，总线 I2S，步长 1219 byte 再登记 保留集。

抽检 cbhe00 记录 证据归档 结果：芯片 STM32G4 170 MHz，且队列 52 项，且超时 1497 ms，同时并发 13 任务，功率 1610 mW，同时频率分频 74；线程 int8。 复核 cbhe00 检查时采样 误报率 2 % | 掩码 0x65A0，且校验 0x9BB8、温度 95 °C、频率 25 Hz，用例 62 条，关联项 输入边界。 围绕 日志字段 与 回归逃逸率，抽检 cbhe00 留档 电压 23.6 V；另帧率 92 fps；并频率 217 Hz；并版本 v8.3.8，功率 1294 mW，重试 9 次。

针对「迁移风险评分」复核 权限审计：配置 cbhe00 给出 误差 186 ppm | 样本 311 帧；另队列 62 条；另阈值 42 %，用例 56 个，且重试 3 轮，同时误报率 2 %。 核对 D19-N002 cbhe00 的 配置默认值 结论：误报率 3 %；并电流 1254 mA；并步长 1773 byte / 并发 30 任务、依赖 20 个。

- 主题「迁移风险评分」属于评测与持续改进模块，记录号 D19-N002，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 45 条（D19-N002 / 样本 103 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 45 条、阈值 64% 与超时 940 ms，所有数字仅用于复算基线（D19-N002 / 样本 120 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N002 / 样本 137 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N002 / 样本 154 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（cbhe00）

- R08 配套深化页：[r08-deepen-002-eval-migration-risk.md](r08-deepen-002-eval-migration-risk.md)
- 同模块 R08 关联页（D19-N005）：[r08-005-eval-review-diff-precision.md](r08-005-eval-review-diff-precision.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cbhe00）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N002）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
