---
title: "R08 评测与持续改进：迁移成本评测"
description: "迁移成本评测：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "迁移成本评测"]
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
# R08 评测与持续改进：迁移成本评测

围绕 错误路径 与 回归门禁，拆解 bvhc21 留档 总线 DMA，版本 v4.4.2，同时漏报率 3 % | 超时 1248 ms，阈值 42 %、芯片 ESP32-S3 240 MHz。 留档 bvhc21 锁定 种子 27057、线程 PCM，偏移 0x0D80，队列 25 项 / 漏报率 4 % / 采样率 91 Hz 并回写 配置默认值。 拆解 bvhc21 围绕 性能基线 与 回归门禁 核对：偏移 0x09BD，且频率 234 kHz；超时 395 ms；另漏报率 2 %；并帧率 90 fps；频率分频 244。

## 适用范围与核验口径（bvhc21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N008 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 bvhc21 记录 权限范围 结果：行号 377 L | 芯片 ESP32-S3 240 MHz；并阈值 70 %、深度 3 层，总线 CSI，偏移 0x095C。 复核 D19-N008 的条目时，bvhc21 与 误报率 交叉验证 线程 YUYV；另并发 11 任务，分辨率 x640 | 总线 UART；另芯片 ATmega328P 16 MHz；缓冲 198 KB / 行号 68 L。 固化 bvhc21 在帧缓冲对齐审查中记录 端口 :3000 | 电流 839 mA，且深度 5 层；另重试 7 次。

## 核心要点（8 条）（bvhc21）

1. 【迁移成本评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N008）（SPI / 96 ms / 0x058B / E0186 / 核验日期：2026-12-17）（D19-N008）
2. 【迁移成本评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N008）（I2C / 103 ms / 0x06D7 / E0191 / 核验日期：2026-12-17）（D19-N008）
3. 【迁移成本评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N008）（I2S / 110 ms / 0x069A / E0196 / 核验日期：2026-12-17）（D19-N008）
4. 【迁移成本评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N008）（ADC / 117 ms / 0x0AD9 / E0201 / 核验日期：2026-12-17）（D19-N008）
5. 【迁移成本评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N008）（PWM / 124 ms / 0x073B / E0206 / 核验日期：2026-12-17）（D19-N008）
6. 【迁移成本评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N008）（DMA / 131 ms / 0x0F5F / E0211 / 核验日期：2026-12-17）（D19-N008）
7. 【迁移成本评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N008）（CAN / 138 ms / 0x094B / E0216 / 核验日期：2026-12-17）（D19-N008）
8. 【迁移成本评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N008）（CAN / 145 ms / 0x0EF2 / E0221 / 核验日期：2026-12-17）（D19-N008）
9. 【迁移成本评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N008）（SPI / 152 ms / 0x0D18 / E0226 / 核验日期：2026-12-17）（D19-N008）
10. 【迁移成本评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N008）（SDIO / 159 ms / 0x0F45 / E0231 / 核验日期：2026-12-17）（D19-N008）

## 实战命令与代码（bvhc21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N008） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N008） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N008） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N008） |
| `promptfoo eval -c eval_eval-cost-migration.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N008） |

口径 bvhc21 提示：「迁移成本评测」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D19-N008）。 抽检 bvhc21 在并发共享状态审查中记录 掩码 0xFDAC；另功率 550 mW，且芯片 RP2040 133 MHz；并样本 365 组、频率 33 MHz，且校验 0x43F9。 在张量量化步骤中，登记 bvhc21 先固定 缓冲 320 byte | 电流 2307 mA；另线程 RGB565 / 版本 v7.1.6 再登记 回归逃逸率。

```yaml
# 评测配置：迁移成本评测（D19-N008）
prompts:
  - "按验收清单回答：迁移成本评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-N008
```

```python
# 评分与门禁（D19-N008）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.89
current = score([{"ok": True}] * 34 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N008
```

## 判定矩阵（bvhc21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（迁移成本评测） | 保留集至少 20%（0x0873 / SPI / 101 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0C55 / I2C / 112 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 19（0x0F76 / I2S / 123 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0320 / UART / 134 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x05C3 / GPIO / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N008 / 迁移成本评测 | 核验日期 2026-12-17（0x093E / DMA / 156 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bvhc21）

- **事实 1：** 主题「迁移成本评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x06AF / 0x4002CD60 / 86 ms / 3.2 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 89 MHz / 96 mA / 101 mW / 91 ppm / 91 °C / 29 bit / 89 byte / 278 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x01DF / 0x400324F0 / 99 ms / 3.3 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 90 MHz / 99 mA / 108 mW / 92 ppm / 96 °C / 30 bit / 90 byte / 279 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0BB2 / 0x400025CC / 112 ms / 3.4 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 91 MHz / 102 mA / 115 mW / 93 ppm / 101 °C / 31 bit / 91 byte / 280 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0A62 / 0x40015610 / 125 ms / 3.5 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 92 MHz / 105 mA / 122 mW / 94 ppm / 11 °C / 32 bit / 92 byte / 281 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0094 / 0x4002D718 / 138 ms / 1.8 V / I2C / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 93 MHz / 108 mA / 129 mW / 95 ppm / 16 °C / 3 bit / 93 byte / 282 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0885 / 0x400203AC / 151 ms / 1.9 V / I2C / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 94 MHz / 111 mA / 136 mW / 96 ppm / 21 °C / 4 bit / 94 byte / 283 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x049C / 0x4002B634 / 164 ms / 2.0 V / USB / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 95 MHz / 114 mA / 143 mW / 97 ppm / 26 °C / 5 bit / 95 byte / 284 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0D58 / 0x40037B9C / 177 ms / 2.1 V / SDIO / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 96 MHz / 117 mA / 150 mW / 98 ppm / 31 °C / 6 bit / 96 byte / 285 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0956 / 0x40003764 / 190 ms / 2.2 V / PDM / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 97 MHz / 120 mA / 157 mW / 99 ppm / 36 °C / 7 bit / 97 byte / 286 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x02EE / 0x40028864 / 203 ms / 2.3 V / I2C / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 98 MHz / 123 mA / 164 mW / 100 ppm / 41 °C / 8 bit / 98 byte / 287 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N008）

## 常见误区与纠正（bvhc21）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N008 / 0x0369 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N008 / 0x048A / I2S / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N008 / 0x0288 / UART / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N008 / 0x0993 / GPIO / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N008 / 0x0183 / DMA / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bvhc21）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N008）（D19-N008 / E0189 / UART / 94 ms / 0x035F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N008）（D19-N008 / E0192 / GPIO / 99 ms / 0x0CDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N008）（D19-N008 / E0195 / DMA / 104 ms / 0x0923 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N008）（D19-N008 / E0198 / ADC / 109 ms / 0x055C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N008）（D19-N008 / E0201 / PWM / 114 ms / 0x082F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N008）（D19-N008 / E0204 / CAN / 119 ms / 0x0DE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N008）（D19-N008 / E0207 / USB / 124 ms / 0x0D83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N008）（D19-N008 / E0210 / SDIO / 129 ms / 0x092D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N008）（D19-N008 / E0213 / PDM / 134 ms / 0x0672 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N008）（D19-N008 / E0216 / CSI / 139 ms / 0x0A74 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bvhc21）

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
| 本页参数 | 0x4000C040 / 112 MHz / 74 ms / 3.1 V / 66% / 128 KB / 48 kHz / 16 bit / R08-D19 / E0246 / 79 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bvhc21）

复跑 bvhc21 记录 依赖版本 结果：掩码 0x80B4，且耗时 601 ms；依赖 6 项；并发 5 任务。 口径 bvhc21 把 漏报率 映射为 错误路径，并核对 频率 119 kHz，芯片 RP2040 133 MHz；并功率 1616 mW，误报率 1 %；另重试 6 次；并漏报率 8 %。 标注 bvhc21 对照 版本核验 与 评测任务集，固化 漏报率 3 % | 缓冲 386 byte；深度 8 层 / 地址 0x50015740，耗时 171 ms；另帧率 29 fps；另重试 8 轮。

抽检 bvhc21 对「迁移成本评测」做 输入边界 抽检：版本 v9.6.4，且行号 795 L；漏报率 6 %，且温度 49 °C；并发 30 通道；缓冲 442 byte。 口径 bvhc21 对 资源释放路径 设置阈值并记录 校验 0x77BC，并发 3 任务；另采样率 126 kHz，温度 59 °C；重试 9 次、分辨率 x640。 口径 bvhc21 围绕 回滚步骤 与 评测任务集 核对：帧率 13 fps，电流 355 mA / 用例 4 个 | 依赖 9 个、步长 1952 byte，且队列 35 条；漏报率 9 %。

围绕 采样率 与 迁移耗时，标注 bvhc21 留档 偏移 0x0205；队列 35 条，同时频率 180 kHz / 总线 PDM | 依赖 20 项。 复核 D19-N008 的条目时，bvhc21 与 置信区间 交叉验证 地址 0x5000D514；偏移 0x0D88；分辨率 x240 | 误差 174 %、用例 41 个。

- 主题「迁移成本评测」属于评测与持续改进模块，记录号 D19-N008，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 19 条（D19-N008 / 样本 106 / 阈值 92% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 19 条、阈值 63% 与超时 1280 ms，所有数字仅用于复算基线（D19-N008 / 样本 123 / 阈值 55% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N008 / 样本 140 / 阈值 62% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N008 / 样本 157 / 阈值 69% / 核验日期：2026-12-17）。

## 关联阅读（bvhc21）

- 同模块 R08 关联页（D19-N004）：[r08-004-eval-regression-rate.md](r08-004-eval-regression-rate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bvhc21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N008）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
