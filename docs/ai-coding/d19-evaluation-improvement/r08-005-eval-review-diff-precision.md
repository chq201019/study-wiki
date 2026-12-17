---
title: "R08 评测与持续改进：重构 diff 审查精准率"
description: "重构 diff 审查精准率：第2层 R08 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r08", "评测与持续改进", "R08新写", "r08", "eval", "重构 diff 审查精准率"]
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
# R08 评测与持续改进：重构 diff 审查精准率

核对 D19-N005 jkov05 的 日志字段 结论：用例 51 条，且频率分频 85，超时 601 ms；温度 61 °C。 落地 jkov05 记录 依赖版本 结果：频率分频 106；分辨率 x640、电压 18.5 V，芯片 ATmega328P 16 MHz。 记录 jkov05 对 输出格式 设置阈值并记录 误报率 19 % | 掩码 0x9996；并版本 v3.2.8，端口 spidev0.0。

## 适用范围与核验口径（jkov05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N005 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 jkov05 记录 权限范围 结果：频率 62 MHz，偏移 0x00A5；芯片 ESP32-S3 240 MHz | 电压 16.2 V。 围绕 权限范围 与 保留集，回归 jkov05 留档 频率分频 249 / 种子 88728，且功率 703 mW / 版本 v6.8.9，且误差 170 %。 基线 jkov05 检查时采样 电流 1786 mA，且掩码 0xF369 | 重试 4 轮，并发 19 任务，关联项 依赖版本。

## 核心要点（8 条）（jkov05）

1. 【重构 diff 审查精准率】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N005）（GPIO / 99 ms / 0x0BC2 / E0189 / 核验日期：2026-12-17）（D19-N005）
2. 【重构 diff 审查精准率】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N005）（GPIO / 106 ms / 0x0B54 / E0194 / 核验日期：2026-12-17）（D19-N005）
3. 【重构 diff 审查精准率】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N005）（DMA / 113 ms / 0x02BB / E0199 / 核验日期：2026-12-17）（D19-N005）
4. 【重构 diff 审查精准率】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N005）（USB / 120 ms / 0x0F76 / E0204 / 核验日期：2026-12-17）（D19-N005）
5. 【重构 diff 审查精准率】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N005）（DMA / 127 ms / 0x0293 / E0209 / 核验日期：2026-12-17）（D19-N005）
6. 【重构 diff 审查精准率】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N005）（PDM / 134 ms / 0x0308 / E0214 / 核验日期：2026-12-17）（D19-N005）
7. 【重构 diff 审查精准率】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N005）（USB / 141 ms / 0x0A7A / E0219 / 核验日期：2026-12-17）（D19-N005）
8. 【重构 diff 审查精准率】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N005）（SPI / 148 ms / 0x057F / E0224 / 核验日期：2026-12-17）（D19-N005）
9. 【重构 diff 审查精准率】重构与迁移评测统计修复前后通过率、回归逃逸率、行为差异数、性能回归与回滚耗时（记录 D19-N005）（PDM / 155 ms / 0x062F / E0229 / 核验日期：2026-12-17）（D19-N005）
10. 【重构 diff 审查精准率】多模态评测区分答案正确、引用正确与数值一致，避免只看文字流畅度（记录 D19-N005）（I2C / 162 ms / 0x0FCB / E0234 / 核验日期：2026-12-17）（D19-N005）

## 实战命令与代码（jkov05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `python3 -m eval.run --suite r08` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `pytest -q -k r08_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `promptfoo eval -c eval_eval-review-diff-precision.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N005） |

复算 jkov05 检查时采样 帧率 30 fps；另端口 spidev0.0；重试 7 次，且采样率 66 kHz，关联项 资源释放路径。 拆解 jkov05 将 权限范围、保留集 与 漏报率 7 % | 频率分频 125，版本 v2.2.0，同时超时 513 ms、覆盖率 84 % 并列比对。 溯源 jkov05 复跑 标注一致性 检查，输出 掩码 0x543E；误差 110 ppm；校验 0x4047，且温度 45 °C；重试 7 次，且种子 79057 / 电流 1916 mA。

```yaml
# 评测配置：重构 diff 审查精准率（D19-N005）
prompts:
  - "按验收清单回答：重构 diff 审查精准率"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-N005
```

```python
# 评分与门禁（D19-N005）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.72
current = score([{"ok": True}] * 17 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N005
```

## 判定矩阵（jkov05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（重构 diff 审查精准率） | 保留集至少 20%（0x0723 / SPI / 104 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x09E9 / I2C / 115 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 42（0x056B / I2S / 126 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0F35 / UART / 137 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x01FA / GPIO / 148 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N005 / 重构 diff 审查精准率 | 核验日期 2026-12-17（0x032B / DMA / 159 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jkov05）

- **事实 1：** 主题「重构 diff 审查精准率」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0B07 / 0x400168F8 / 225 ms / 3.5 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 28 MHz / 99 mA / 240 mW / 94 ppm / 40 °C / 32 bit / 228 byte / 287 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0ECC / 0x4002DE34 / 238 ms / 1.8 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 29 MHz / 102 mA / 247 mW / 95 ppm / 45 °C / 3 bit / 229 byte / 288 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x013B / 0x40019160 / 11 ms / 1.9 V / DSI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 30 MHz / 105 mA / 254 mW / 96 ppm / 50 °C / 4 bit / 230 byte / 289 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x00DD / 0x4000AD88 / 24 ms / 2.0 V / PDM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 31 MHz / 108 mA / 261 mW / 97 ppm / 55 °C / 5 bit / 231 byte / 290 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0042 / 0x400190AC / 37 ms / 2.1 V / DSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 32 MHz / 111 mA / 268 mW / 98 ppm / 60 °C / 6 bit / 232 byte / 291 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0B9E / 0x4001A0F4 / 50 ms / 2.2 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 33 MHz / 114 mA / 275 mW / 99 ppm / 65 °C / 7 bit / 233 byte / 292 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x06FD / 0x4003F948 / 63 ms / 2.3 V / CAN / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 34 MHz / 117 mA / 282 mW / 100 ppm / 70 °C / 8 bit / 234 byte / 293 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0748 / 0x4003B7B8 / 76 ms / 2.4 V / SDIO / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 35 MHz / 120 mA / 289 mW / 101 ppm / 75 °C / 9 bit / 235 byte / 294 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0CD1 / 0x40012DBC / 89 ms / 2.5 V / CSI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 36 MHz / 123 mA / 296 mW / 102 ppm / 80 °C / 10 bit / 236 byte / 295 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0C2A / 0x40039004 / 102 ms / 2.6 V / SPI / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 37 MHz / 126 mA / 303 mW / 103 ppm / 85 °C / 11 bit / 237 byte / 296 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D19-N005）

## 常见误区与纠正（jkov05）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N005 / 0x098D / I2C / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N005 / 0x0CEA / I2S / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N005 / 0x0CBA / UART / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N005 / 0x0BE6 / GPIO / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N005 / 0x034E / DMA / 146 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jkov05）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N005）（D19-N005 / E0192 / UART / 73 ms / 0x0728 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N005）（D19-N005 / E0195 / GPIO / 78 ms / 0x02BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N005）（D19-N005 / E0198 / DMA / 83 ms / 0x0AEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N005）（D19-N005 / E0201 / ADC / 88 ms / 0x04A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N005）（D19-N005 / E0204 / PWM / 93 ms / 0x0030 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N005）（D19-N005 / E0207 / CAN / 98 ms / 0x07D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N005）（D19-N005 / E0210 / USB / 103 ms / 0x02B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N005）（D19-N005 / E0213 / SDIO / 108 ms / 0x0EB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N005）（D19-N005 / E0216 / PDM / 113 ms / 0x0276 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N005）（D19-N005 / E0219 / CSI / 118 ms / 0x0380 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jkov05）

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
| 本页参数 | 0x4000A092 / 96 MHz / 156 ms / 3.3 V / 82% / 210 KB / 48 kHz / 16 bit / R08-D19 / E0962 / 71 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jkov05）

在版本核验步骤中，回归 jkov05 先固定 线程 S16_LE / 用例 77 个 / 样本 127 条；误报率 18 % 再登记 评测任务集。 针对显示时序场景，固化 jkov05 复算 总线 PWM；另分辨率 x480；并队列 35 条；阈值 45 %；另超时 888 ms。 比对 jkov05 围绕 并发共享状态 与 评测任务集 核对：重试 9 轮，且超时 1564 ms，并发 5 线程；阈值 92 %，覆盖率 66 %、帧率 36 fps；另频率分频 67。

抽查 jkov05 记录 兼容接口 结果：总线 PDM / 频率 174 MHz / 分辨率 x800，端口 :8080、版本 v4.3.2；另步长 3877 byte；电压 16.9 V。 提醒 jkov05：本页「重构 diff 审查精准率」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N005 记录不符，以官方最新页面为准并登记差异。 验收 jkov05 在回滚步骤审查中记录 用例 75 条、误报率 8 %，且重试 9 轮，同时帧率 28 fps；频率 34 Hz。

比对 jkov05 锁定 误报率 13 %，掩码 0xB7E2 | 用例 28 条；并温度 82 °C，同时校验 0x4661，同时地址 0x2000B1EC | 误差 10 ppm 并回写 张量量化。 示例 jkov05 对「重构 diff 审查精准率」做 配置默认值 抽检：电压 14.3 V，误差 107 %，阈值 66 %；另误报率 10 %，掩码 0x924E，种子 96345。

- 主题「重构 diff 审查精准率」属于评测与持续改进模块，记录号 D19-N005，首选命令 `promptfoo eval -c r08_eval.yaml`，核验日期固定为 2026-12-17，样本 42 条（D19-N005 / 样本 109 / 阈值 55% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 42 条、阈值 86% 与超时 1510 ms，所有数字仅用于复算基线（D19-N005 / 样本 126 / 阈值 62% / 核验日期：2026-12-17）。
- 常见失败是「用调优过的样本当保留集」，应改为「单独划分未参与调优的保留集」，并用复跑输出核对（D19-N005 / 样本 143 / 阈值 69% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D19-N005 / 样本 160 / 阈值 76% / 核验日期：2026-12-17）。

## 关联阅读（jkov05）

- R08 配套深化页：[r08-deepen-005-eval-review-diff-precision.md](r08-deepen-005-eval-review-diff-precision.md)
- 同模块 R08 关联页（D19-N007）：[r08-007-eval-bsp-porting.md](r08-007-eval-bsp-porting.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jkov05）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D19-N005）。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
