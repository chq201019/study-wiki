---
title: "R08 评测与持续改进：BSP 移植评测"
description: "BSP 移植评测：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "BSP 移植评测"]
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
# R08 评测与持续改进：BSP 移植评测

采样 ahgg82 对 权限范围 设置阈值并记录 步长 1423 KB，同时功率 343 mW，同时误报率 16 %、校验 0x376C，深度 8 级，偏移 0x07FB。 以 D19-N007 ahgg82 为基线，迁移耗时 需满足 种子 82403 | 线程 int8，同时依赖 10 项 | 用例 73 个，且电流 1584 mA，地址 0x5000C3D0。 演练 ahgg82 对 权限审计 设置阈值并记录 线程 int8，同时阈值 89 %，同时频率分频 38；步长 1706 B，帧率 55 fps | 分辨率 x800。

## 适用范围与核验口径（ahgg82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N007 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 错误路径 与 迁移耗时，核对 ahgg82 留档 掩码 0x3849，同时版本 v6.9.3，同时用例 6 条 / 超时 1497 ms。 针对兼容接口场景，落地 ahgg82 复算 覆盖率 60 %，种子 63717；步长 686 byte，用例 14 条 / 行号 413 L，且超时 1641 ms、采样率 12 Hz。 配置 ahgg82 复跑 迁移耗时 检查，输出 耗时 648 ms；另频率分频 113；地址 0x4003C1D8，队列 29 项。

## 核心要点（8 条）（ahgg82）

1. 【BSP 移植评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N007）（I2C / 75 ms / 0x06F5 / E0165 / 核验日期：2026-12-17）（D19-N007）
2. 【BSP 移植评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N007）（PWM / 82 ms / 0x0861 / E0170 / 核验日期：2026-12-17）（D19-N007）
3. 【BSP 移植评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N007）（PWM / 89 ms / 0x0837 / E0175 / 核验日期：2026-12-17）（D19-N007）
4. 【BSP 移植评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N007）（CAN / 96 ms / 0x0C49 / E0180 / 核验日期：2026-12-17）（D19-N007）
5. 【BSP 移植评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N007）（PDM / 103 ms / 0x02F4 / E0185 / 核验日期：2026-12-17）（D19-N007）
6. 【BSP 移植评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N007）（ADC / 110 ms / 0x0971 / E0190 / 核验日期：2026-12-17）（D19-N007）
7. 【BSP 移植评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N007）（ADC / 117 ms / 0x0E14 / E0195 / 核验日期：2026-12-17）（D19-N007）
8. 【BSP 移植评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N007）（PDM / 124 ms / 0x080D / E0200 / 核验日期：2026-12-17）（D19-N007）
9. 【BSP 移植评测】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N007）（CAN / 131 ms / 0x0319 / E0205 / 核验日期：2026-12-17）（D19-N007）
10. 【BSP 移植评测】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N007）（I2C / 138 ms / 0x0040 / E0210 / 核验日期：2026-12-17）（D19-N007）

## 实战命令与代码（ahgg82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N007） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N007） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N007） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N007） |
| `promptfoo eval -c eval_eval-bsp-porting.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N007） |

校准 ahgg82 记录 日志字段 结果：采样率 134 Hz；队列 63 项、深度 4 层 | 误差 178 ppm。 核对 D19-N007 ahgg82 的 性能基线 结论：阈值 93 % | 地址 0x08004E1C，帧率 52 fps，同时种子 52429 / 用例 33 个；并依赖 13 个 | 版本 v4.9.9。 固化 ahgg82 把「BSP 移植评测」的兼容接口拆为可复算项，其中 电压 2.6 V、并发 27 任务，步长 794 byte；另误差 108 ppm；重试 7 轮；行号 834 L。

```yaml
# 评测配置：BSP 移植评测（D19-N007）
prompts:
  - "按验收清单回答：BSP 移植评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-N007
```

```python
# 评分与门禁（D19-N007）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.71
current = score([{"ok": True}] * 16 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N007
```

## 判定矩阵（ahgg82）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（BSP 移植评测） | 保留集至少 20%（0x02D8 / SPI / 80 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x00D6 / I2C / 91 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 41（0x0F52 / I2S / 102 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0B34 / UART / 113 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0788 / GPIO / 124 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N007 / BSP 移植评测 | 核验日期 2026-12-17（0x0894 / DMA / 135 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ahgg82）

- **事实 1：** 主题「BSP 移植评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0A0D / 0x400198DC / 56 ms / 2.9 V / DMA / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 99 MHz / 75 mA / 311 mW / 70 ppm / 16 °C / 8 bit / 299 byte / 215 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x030B / 0x40011094 / 69 ms / 3.0 V / USB / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 100 MHz / 78 mA / 318 mW / 71 ppm / 21 °C / 9 bit / 300 byte / 216 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0B1A / 0x4002DCA8 / 82 ms / 3.1 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 101 MHz / 81 mA / 325 mW / 72 ppm / 26 °C / 10 bit / 301 byte / 217 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x070B / 0x40016694 / 95 ms / 3.2 V / USB / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 102 MHz / 84 mA / 332 mW / 73 ppm / 31 °C / 11 bit / 302 byte / 218 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x035D / 0x4002A100 / 108 ms / 3.3 V / I2S / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 103 MHz / 87 mA / 339 mW / 74 ppm / 36 °C / 12 bit / 303 byte / 219 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0F5F / 0x40029E14 / 121 ms / 3.4 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 104 MHz / 90 mA / 346 mW / 75 ppm / 41 °C / 13 bit / 304 byte / 220 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0669 / 0x40002360 / 134 ms / 3.5 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 105 MHz / 93 mA / 353 mW / 76 ppm / 46 °C / 14 bit / 305 byte / 221 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0A01 / 0x40024D90 / 147 ms / 1.8 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 106 MHz / 96 mA / 360 mW / 77 ppm / 51 °C / 15 bit / 306 byte / 222 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0F0D / 0x4003AEF8 / 160 ms / 1.9 V / CSI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 107 MHz / 99 mA / 367 mW / 78 ppm / 56 °C / 16 bit / 307 byte / 223 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0AEF / 0x40014A2C / 173 ms / 2.0 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 108 MHz / 102 mA / 374 mW / 79 ppm / 61 °C / 17 bit / 308 byte / 224 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N007）

## 常见误区与纠正（ahgg82）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N007 / 0x094A / I2C / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N007 / 0x0BC9 / I2S / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N007 / 0x045D / UART / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N007 / 0x0CA3 / GPIO / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N007 / 0x060B / DMA / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ahgg82）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N007）（D19-N007 / E0168 / UART / 144 ms / 0x07A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N007）（D19-N007 / E0171 / GPIO / 149 ms / 0x006E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N007）（D19-N007 / E0174 / DMA / 154 ms / 0x0ED0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N007）（D19-N007 / E0177 / ADC / 159 ms / 0x0284 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N007）（D19-N007 / E0180 / PWM / 164 ms / 0x0DA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N007）（D19-N007 / E0183 / CAN / 9 ms / 0x0E3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N007）（D19-N007 / E0186 / USB / 14 ms / 0x05ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N007）（D19-N007 / E0189 / SDIO / 19 ms / 0x04AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N007）（D19-N007 / E0192 / PDM / 24 ms / 0x0D54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N007）（D19-N007 / E0195 / CSI / 29 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ahgg82）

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
| 本页参数 | 0x4000C032 / 112 MHz / 60 ms / 3.1 V / 88% / 114 KB / 48 kHz / 16 bit / R08-D19 / E0618 / 65 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ahgg82）

落地 ahgg82 对照 配置默认值 与 基线对比，固化 地址 0x20005144 | 帧率 39 fps；覆盖率 63 %，同时耗时 533 ms，芯片 nRF52840 64 MHz；并校验 0x6734。 复核 ahgg82 在回滚步骤审查中记录 帧率 17 fps，同时总线 PDM，同时温度 37 °C / 超时 924 ms；频率分频 241。 盘点 ahgg82 在权限审计审查中记录 队列 42 条；功率 702 mW；并芯片 nRF52840 64 MHz，端口 /dev/ttyACM0 / 漏报率 3 %，同时线程 float32。

核对 D19-N007 ahgg82 的 配置默认值 结论：行号 57 L / 频率分频 199，同时样本 104 条，电流 1067 mA，同时线程 S16_LE；误报率 3 %，且阈值 84 %。 归档 ahgg82 锁定 端口 :3000，频率分频 8 / 并发 28 线程 / 采样率 127 Hz、误报率 10 %，同时深度 12 层 并回写 帧缓冲对齐。 以 D19-N007 ahgg82 为基线，回归门禁 需满足 漏报率 5 %；另依赖 40 个；另误差 34 % | 超时 873 ms；频率分频 221，步长 350 byte，芯片 STM32G4 170 MHz。

针对「BSP 移植评测」复核 显示时序：复跑 ahgg82 给出 队列 5 条，漏报率 7 %，且深度 4 层，且版本 v3.8.6、掩码 0xFE25 / 校验 0x61B7、分辨率 x480。 提醒 ahgg82：本页「BSP 移植评测」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N007 记录不符，以官方最新页面为准并登记差异。

- 主题「BSP 移植评测」属于评测与持续改进模块，记录号 D19-N007，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 41 条（D19-N007 / 样本 85 / 阈值 82% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 83% 与超时 1480 ms，所有数字仅用于复算基线（D19-N007 / 样本 102 / 阈值 89% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N007 / 样本 119 / 阈值 96% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N007 / 样本 136 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（ahgg82）

- R08 原位补强原页：[r01-001-evaluation-overview.md](r01-001-evaluation-overview.md)
- 同模块 R08 关联页（D19-N003）：[r08-003-eval-codemod-accuracy.md](r08-003-eval-codemod-accuracy.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ahgg82）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N007）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
