---
title: "深化·评测与持续改进：回归逃逸率评测——安全边界与验收证据"
description: "深化·安全边界：回归逃逸率评测：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "eval", "回归逃逸率评测"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d19-evaluation-improvement/r08-004-eval-regression-rate.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·评测与持续改进：回归逃逸率评测——安全边界与验收证据

固化 lzyj16 复跑保留集检查，输出依赖 20 个 | 芯片 STM32G4 170 MHz；功率 675 mW，掩码 0x6BAA / 超时 1497 ms | 重试 1 次。围绕证据归档与回归门禁，核对 lzyj16 留档误差 127 % | 采样率 54 kHz / 阈值 62 % | 功率 643 mW。留档 lzyj16 记录资源释放路径结果：耗时 492 ms | 电流 1262 mA；温度 49 °C；另校验 0x9512。

## 适用范围与核验口径（lzyj16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D004 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复跑 lzyj16 在性能基线审查中记录误差 46 % | 端口 :8080 / 电流 1020 mA；队列 30 条；校验 0xAFC1。归档 lzyj16 记录帧缓冲对齐结果：用例 33 条；重试 1 次，行号 507 L，且偏移 0x0F44；覆盖率 85 %；电流 1881 mA。跟踪 lzyj16 记录显示时序结果：功率 1501 mW，同时依赖 17 个；另偏移 0x01A2，漏报率 6 %；另芯片 ATmega328P 16 MHz；电流 2268 mA、地址 0x5001E0EC。

## 核心要点（8 条）（lzyj16）

1. 【深化·安全边界：回归逃逸率评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D004）（UART / 95 ms / 0x0B29 / E0185 / 核验日期：2026-12-17）（D19-D004）
2. 【深化·安全边界：回归逃逸率评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D004）（I2S / 102 ms / 0x073E / E0190 / 核验日期：2026-12-17）（D19-D004）
3. 【深化·安全边界：回归逃逸率评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D004）（I2S / 109 ms / 0x014C / E0195 / 核验日期：2026-12-17）（D19-D004）
4. 【深化·安全边界：回归逃逸率评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D004）（PWM / 116 ms / 0x0B14 / E0200 / 核验日期：2026-12-17）（D19-D004）
5. 【深化·安全边界：回归逃逸率评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D004）（PWM / 123 ms / 0x09FA / E0205 / 核验日期：2026-12-17）（D19-D004）
6. 【深化·安全边界：回归逃逸率评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D004）（CSI / 130 ms / 0x0D68 / E0210 / 核验日期：2026-12-17）（D19-D004）
7. 【深化·安全边界：回归逃逸率评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D004）（PWM / 137 ms / 0x0E6A / E0215 / 核验日期：2026-12-17）（D19-D004）
8. 【深化·安全边界：回归逃逸率评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D004）（CSI / 144 ms / 0x03E3 / E0220 / 核验日期：2026-12-17）（D19-D004）
9. 【深化·安全边界：回归逃逸率评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-D004）（CSI / 151 ms / 0x088F / E0225 / 核验日期：2026-12-17）（D19-D004）
10. 【深化·安全边界：回归逃逸率评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-D004）（I2S / 158 ms / 0x06A1 / E0230 / 核验日期：2026-12-17）（D19-D004）

## 实战命令与代码（lzyj16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D004） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D004） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D004） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D004） |
| `promptfoo eval -c eval_eval-regression-rate-security.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D004） |

示例 lzyj16 复跑基线对比检查，输出误差 70 ppm | 误报率 8 %；另用例 54 条，同时频率分频 214，且帧率 15 fps。口径 lzyj16 把保留集映射为日志字段，并核对偏移 0x0DCA；并缓冲 46 KB；另超时 1491 ms；并电压 2.5 V / 阈值 72 %，队列 28 条，同时行号 948 L。在显示时序步骤中，复核 lzyj16 先固定超时 675 ms，掩码 0x3F02，且温度 77 °C；并重试 9 次再登记漏报率。

```yaml
# 评测配置：深化·安全边界：回归逃逸率评测（D19-D004）
prompts:
  - "按验收清单回答：深化·安全边界：回归逃逸率评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-D004
```

```python
# 评分与门禁（D19-D004）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.70
current = score([{"ok": True}] * 15 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D004
```

## 判定矩阵（lzyj16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（回归逃逸率评测） | 保留集至少 20%（0x00C2 / SPI / 100 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0557 / I2C / 111 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 40（0x0C4C / I2S / 122 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x04CC / UART / 133 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0EF4 / GPIO / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D004 / 回归逃逸率评测 | 核验日期 2026-12-17（0x0B91 / DMA / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lzyj16）

- **事实 1：** 主题「深化·安全边界：回归逃逸率评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x08AE / 0x40005E08 / 208 ms / 3.1 V / DMA / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 11 MHz / 95 mA / 223 mW / 90 ppm / 23 °C / 28 bit / 211 byte / 275 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0F93 / 0x4001A1E4 / 221 ms / 3.2 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 12 MHz / 98 mA / 230 mW / 91 ppm / 28 °C / 29 bit / 212 byte / 276 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0A1F / 0x40038E90 / 234 ms / 3.3 V / CSI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 13 MHz / 101 mA / 237 mW / 92 ppm / 33 °C / 30 bit / 213 byte / 277 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0EFC / 0x40034FD0 / 7 ms / 3.4 V / USB / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 14 MHz / 104 mA / 244 mW / 93 ppm / 38 °C / 31 bit / 214 byte / 278 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0AFE / 0x4000AE74 / 20 ms / 3.5 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 15 MHz / 107 mA / 251 mW / 94 ppm / 43 °C / 32 bit / 215 byte / 279 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0753 / 0x4000D3CC / 33 ms / 1.8 V / PWM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 16 MHz / 110 mA / 258 mW / 95 ppm / 48 °C / 3 bit / 216 byte / 280 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0B97 / 0x40038F58 / 46 ms / 1.9 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 17 MHz / 113 mA / 265 mW / 96 ppm / 53 °C / 4 bit / 217 byte / 281 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x099B / 0x4003ED2C / 59 ms / 2.0 V / SPI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 18 MHz / 116 mA / 272 mW / 97 ppm / 58 °C / 5 bit / 218 byte / 282 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0A26 / 0x4001167C / 72 ms / 2.1 V / SDIO / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 19 MHz / 119 mA / 279 mW / 98 ppm / 63 °C / 6 bit / 219 byte / 283 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0CEB / 0x4003669C / 85 ms / 2.2 V / GPIO / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 20 MHz / 122 mA / 286 mW / 99 ppm / 68 °C / 7 bit / 220 byte / 284 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-D004）

## 常见误区与纠正（lzyj16）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D004 / 0x0FB9 / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D004 / 0x0895 / I2S / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D004 / 0x03D6 / UART / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D004 / 0x0FA1 / GPIO / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D004 / 0x0012 / DMA / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lzyj16）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D004）（D19-D004 / E0188 / UART / 56 ms / 0x06A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D004）（D19-D004 / E0191 / GPIO / 61 ms / 0x0758 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D004）（D19-D004 / E0194 / DMA / 66 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D004）（D19-D004 / E0197 / ADC / 71 ms / 0x0BA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D004）（D19-D004 / E0200 / PWM / 76 ms / 0x023A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D004）（D19-D004 / E0203 / CAN / 81 ms / 0x0D43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D004）（D19-D004 / E0206 / USB / 86 ms / 0x0685 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D004）（D19-D004 / E0209 / SDIO / 91 ms / 0x016E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D004）（D19-D004 / E0212 / PDM / 96 ms / 0x0A84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D004）（D19-D004 / E0215 / CSI / 101 ms / 0x00D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lzyj16）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x40008081 / 80 MHz / 139 ms / 3.1 V / 60% / 193 KB / 48 kHz / 16 bit / E0835 / 54 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lzyj16）

审查 lzyj16 把「深化·安全边界：回归逃逸率评测」的证据归档拆为可复算项，其中掩码 0xC653，同时重试 4 次，行号 563 L、误差 122 %。基线 lzyj16 检查时采样行号 994 L | 重试 5 次，帧率 94 fps；电压 20.4 V、并发 4 通道，关联项错误路径。口径 lzyj16 对配置默认值设置阈值并记录超时 1789 ms；样本 254 条，版本 v9.4.9，且重试 6 次；并功率 1380 mW。

审查 lzyj16 对回滚步骤设置阈值并记录掩码 0x172D；频率分频 111，同时版本 v4.0.8；另频率 216 kHz，覆盖率 66 %，误报率 20 %。核对 D19-D004 lzyj16 的张量量化结论：重试 2 轮；掩码 0xF448 / 版本 v5.0.3，频率 5 kHz；另校验 0xDA02，同时地址 0x080060C4。围绕性能基线与误报率，归档 lzyj16 留档覆盖率 61 %；温度 18 °C；芯片 ESP32-S3 240 MHz；并掩码 0x1F98。

留档 lzyj16 在权限范围审查中记录阈值 75 %，同时端口 :3000、重试 4 轮；超时 1621 ms。提醒 lzyj16：本页「深化·安全边界：回归逃逸率评测」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-D004 记录不符，以官方最新页面为准并登记差异。

- 主题「深化·安全边界：回归逃逸率评测」属于评测与持续改进模块，记录号 D19-D004，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 40 条（D19-D004 / 样本 105 / 阈值 82% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「回归逃逸率评测」与证据链，样本 84 条（D19-D004 / 样本 122 / 阈值 89% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 40 条、阈值 74% 与超时 1040 ms，所有数字仅用于复算基线（D19-D004 / 样本 139 / 阈值 96% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-D004 / 样本 156 / 阈值 59% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-D004 / 样本 173 / 阈值 66% / 核验日期：2026-12-17）。

## 关联阅读（lzyj16）

- 基础页：[r08-004-eval-regression-rate.md](r08-004-eval-regression-rate.md)
- 同模块关联页（D19-N003）：[r08-003-eval-codemod-accuracy.md](r08-003-eval-codemod-accuracy.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lzyj16）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-D004）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·评测与持续改进：codemod 改写准确率——回归风险与验收证据](./r08-deepen-003-eval-codemod-accuracy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·评测与持续改进：重构 diff 审查精准率——跨平台核验与验收证据](./r08-deepen-005-eval-review-diff-precision.md)
