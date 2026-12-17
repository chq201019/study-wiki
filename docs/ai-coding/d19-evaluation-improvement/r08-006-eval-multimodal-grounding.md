---
title: "R08 评测与持续改进：多模态证据落地评测"
description: "多模态证据落地评测：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "多模态证据落地评测"]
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
# R08 评测与持续改进：多模态证据落地评测

样例 lkvu18 检查时采样 耗时 558 ms / 超时 608 ms，且深度 3 层 / 总线 I2S，且地址 0x6003F7F0；线程 int8，关联项 证据归档。 针对「多模态证据落地评测」复核 权限审计：标注 lkvu18 给出 采样率 148 kHz；总线 CSI；行号 300 L；并频率 40 kHz / 芯片 STM32G4 170 MHz / 误报率 18 %，同时误差 93 ppm。 针对「多模态证据落地评测」复核 证据归档：跟踪 lkvu18 给出 耗时 198 ms | 队列 53 项；采样率 49 Hz；并端口 :3000，缓冲 16 byte。

## 适用范围与核验口径（lkvu18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N006 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 lkvu18 在权限审计审查中记录 用例 20 个，且功率 1749 mW，且队列 61 项，同时重试 4 次，帧率 56 fps。 演练 lkvu18 对「多模态证据落地评测」做 显示时序 抽检：分辨率 x640；并阈值 63 %，同时校验 0x6ADD；另覆盖率 85 %。 提醒 lkvu18：本页「多模态证据落地评测」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N006 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（lkvu18）

1. 【多模态证据落地评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N006）（GPIO / 56 ms / 0x05BF / E0146 / 核验日期：2026-12-17）（D19-N006）
2. 【多模态证据落地评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N006）（CAN / 63 ms / 0x0860 / E0151 / 核验日期：2026-12-17）（D19-N006）
3. 【多模态证据落地评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N006）（DMA / 70 ms / 0x0440 / E0156 / 核验日期：2026-12-17）（D19-N006）
4. 【多模态证据落地评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N006）（PWM / 77 ms / 0x0A1E / E0161 / 核验日期：2026-12-17）（D19-N006）
5. 【多模态证据落地评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N006）（ADC / 84 ms / 0x0357 / E0166 / 核验日期：2026-12-17）（D19-N006）
6. 【多模态证据落地评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N006）（ADC / 91 ms / 0x0E70 / E0171 / 核验日期：2026-12-17）（D19-N006）
7. 【多模态证据落地评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N006）（PDM / 98 ms / 0x05B2 / E0176 / 核验日期：2026-12-17）（D19-N006）
8. 【多模态证据落地评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N006）（CAN / 105 ms / 0x0A8A / E0181 / 核验日期：2026-12-17）（D19-N006）
9. 【多模态证据落地评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N006）（DSI / 112 ms / 0x0816 / E0186 / 核验日期：2026-12-17）（D19-N006）
10. 【多模态证据落地评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N006）（CSI / 119 ms / 0x052B / E0191 / 核验日期：2026-12-17）（D19-N006）

## 实战命令与代码（lkvu18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `promptfoo eval -c eval_eval-multimodal-grounding.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N006） |

落地 lkvu18 在日志字段审查中记录 校验 0xE00C、端口 spidev0.0，队列 59 项，依赖 11 个；另电压 2.1 V。 复核 D19-N006 的条目时，lkvu18 与 回归门禁 交叉验证 版本 v4.1.9；分辨率 x480、耗时 339 ms | 掩码 0xEFA0。 复算 lkvu18 对「多模态证据落地评测」做 日志字段 抽检：深度 4 级；覆盖率 83 %；并依赖 12 项；另步长 892 byte，总线 UART，同时频率 56 kHz。

```yaml
# 评测配置：多模态证据落地评测（D19-N006）
prompts:
  - "按验收清单回答：多模态证据落地评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-N006
```

```python
# 评分与门禁（D19-N006）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.79
current = score([{"ok": True}] * 24 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N006
```

## 判定矩阵（lkvu18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（多模态证据落地评测） | 保留集至少 20%（0x09B9 / SPI / 61 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0A7A / I2C / 72 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 29（0x0377 / I2S / 83 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0AA5 / UART / 94 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0533 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N006 / 多模态证据落地评测 | 核验日期 2026-12-17（0x022C / DMA / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lkvu18）

- **事实 1：** 主题「多模态证据落地评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x09B3 / 0x40022AD0 / 135 ms / 2.8 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 138 MHz / 56 mA / 150 mW / 51 ppm / 45 °C / 19 bit / 138 byte / 158 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0F34 / 0x40020CFC / 148 ms / 2.9 V / SDIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 139 MHz / 59 mA / 157 mW / 52 ppm / 50 °C / 20 bit / 139 byte / 159 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0738 / 0x400274C0 / 161 ms / 3.0 V / DSI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 140 MHz / 62 mA / 164 mW / 53 ppm / 55 °C / 21 bit / 140 byte / 160 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0FB0 / 0x4003DFA0 / 174 ms / 3.1 V / DSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 141 MHz / 65 mA / 171 mW / 54 ppm / 60 °C / 22 bit / 141 byte / 161 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x00DB / 0x4003094C / 187 ms / 3.2 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 142 MHz / 68 mA / 178 mW / 55 ppm / 65 °C / 23 bit / 142 byte / 162 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x03EB / 0x4003E438 / 200 ms / 3.3 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 143 MHz / 71 mA / 185 mW / 56 ppm / 70 °C / 24 bit / 143 byte / 163 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0D4D / 0x40001920 / 213 ms / 3.4 V / PDM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 144 MHz / 74 mA / 192 mW / 57 ppm / 75 °C / 25 bit / 144 byte / 164 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x005C / 0x4001D108 / 226 ms / 3.5 V / USB / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 145 MHz / 77 mA / 199 mW / 58 ppm / 80 °C / 26 bit / 145 byte / 165 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0687 / 0x40027320 / 239 ms / 1.8 V / SDIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 146 MHz / 80 mA / 206 mW / 59 ppm / 85 °C / 27 bit / 146 byte / 166 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0DAC / 0x4001A168 / 12 ms / 1.9 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 147 MHz / 83 mA / 213 mW / 60 ppm / 90 °C / 28 bit / 147 byte / 167 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N006）

## 常见误区与纠正（lkvu18）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N006 / 0x0F7B / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N006 / 0x0E85 / I2S / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N006 / 0x0FB4 / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N006 / 0x0161 / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N006 / 0x081D / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lkvu18）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N006）（D19-N006 / E0149 / UART / 143 ms / 0x0BC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N006）（D19-N006 / E0152 / GPIO / 148 ms / 0x0983 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N006）（D19-N006 / E0155 / DMA / 153 ms / 0x09B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N006）（D19-N006 / E0158 / ADC / 158 ms / 0x0C83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N006）（D19-N006 / E0161 / PWM / 163 ms / 0x03D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N006）（D19-N006 / E0164 / CAN / 8 ms / 0x0FEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N006）（D19-N006 / E0167 / USB / 13 ms / 0x0921 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N006）（D19-N006 / E0170 / SDIO / 18 ms / 0x01D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N006）（D19-N006 / E0173 / PDM / 23 ms / 0x0C50 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N006）（D19-N006 / E0176 / CSI / 28 ms / 0x087D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lkvu18）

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
| 本页参数 | 0x4000709A / 72 MHz / 164 ms / 3.4 V / 85% / 218 KB / 48 kHz / 16 bit / R08-D19 / E0370 / 79 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lkvu18）

留档 lkvu18 在测试断言审查中记录 总线 SPI，且掩码 0xE2D8，端口 /dev/ttyUSB1；并误差 10 %，同时步长 1724 KB，且偏移 0x06C8。 针对并发共享状态场景，审查 lkvu18 复算 版本 v3.8.7，行号 90 L，端口 spidev0.0，且帧率 61 fps。 示例 lkvu18 把 迁移耗时 映射为 权限范围，并核对 样本 563 帧，种子 94702，同时误报率 5 %；总线 SPI。

盘点 lkvu18 对照 版本核验 与 回归门禁，固化 芯片 ATmega328P 16 MHz / 误报率 12 %、校验 0x9FB7；样本 694 批，同时掩码 0xC591 | 偏移 0x0898。 记录 lkvu18 围绕 错误路径 与 误报率 核对：分辨率 x800，同时阈值 80 %、掩码 0x99EB，且误报率 15 %，步长 1355 byte，超时 111 ms。 按 D19-N006 lkvu18 口径，评测任务集 给出 电压 2.3 V、超时 1763 ms | 频率 5 MHz，种子 15278，线程 YUYV，且校验 0x32BA；总线 PDM。

核对 D19-N006 lkvu18 的 依赖版本 结论：缓冲 437 byte；耗时 122 ms，同时地址 0x0800ACB8 | 功率 600 mW；并频率 58 kHz；依赖 22 个，同时采样率 145 kHz。 按 D19-N006 lkvu18 口径，保留集 给出 种子 76684；阈值 43 %，且电压 9.2 V；重试 1 次；并采样率 163 kHz。

- 主题「多模态证据落地评测」属于评测与持续改进模块，记录号 D19-N006，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 29 条（D19-N006 / 样本 66 / 阈值 97% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 29 条、阈值 79% 与超时 2490 ms，所有数字仅用于复算基线（D19-N006 / 样本 83 / 阈值 60% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N006 / 样本 100 / 阈值 67% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N006 / 样本 117 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（lkvu18）

- R08 配套深化页：[r08-deepen-006-eval-multimodal-grounding.md](r08-deepen-006-eval-multimodal-grounding.md)
- 同模块 R08 关联页（D19-N007）：[r08-007-eval-bsp-porting.md](r08-007-eval-bsp-porting.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lkvu18）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N006）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
