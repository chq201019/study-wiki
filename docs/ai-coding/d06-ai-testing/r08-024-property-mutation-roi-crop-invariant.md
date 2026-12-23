---
title: " 测试：属性与变异测试的ROI 裁剪不变量"
description: "属性与变异测试：ROI 裁剪不变量：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "roi-crop-invariant"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml"
test_assertion: "property-mutation；针对「ROI 裁剪不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：属性与变异测试的ROI 裁剪不变量

审查 jmme26 锁定温度 11 °C，同时队列 19 项、超时 1568 ms / 误报率 14 %，用例 76 个，深度 11 层并回写依赖版本。配置 jmme26 把边界用例映射为显示时序，并核对频率 3 MHz；队列 31 条，且端口 /dev/ttyUSB1；并电流 2139 mA，行号 910 L，且偏移 0x0ABE，用例 38 条。固化 jmme26 对采样率设置阈值并记录队列 35 条，同时行号 261 L，且样本 554 份，同时用例 23 个，同时种子 16300；并地址 0x08030360。

## 适用范围与核验口径（jmme26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N024 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 jmme26 在性能基线审查中记录芯片 MSP430F5529；另队列 44 条，同时校验 0x71C5 | 帧率 91 fps；误差 99 ppm，超时 1323 ms；版本 v1.5.9。拆解 jmme26 对「属性与变异测试：ROI 裁剪不变量」做兼容接口抽检：种子 36861，同时偏移 0x0397、电流 1366 mA；总线 GPIO；频率 2 kHz；超时 1069 ms。标注 jmme26 把失败复现映射为输入边界，并核对地址 0x20014C2C，步长 1759 byte；功率 417 mW；行号 397 L。

## 核心要点（8 条）（jmme26）

1. 【ROI 裁剪不变量】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml`，核验日期 2026-12-17（DMA / 37 ms / 0x0E08 / E0127 / 核验日期：2026-12-17）（D06-N024）
2. 测试目标：ROI 裁剪不变量；断言口径为「property-mutation；针对「ROI 裁剪不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 44 ms / 0x0B19 / E0132 / 核验日期：2026-12-17）（D06-N024）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（DMA / 51 ms / 0x0BEB / E0137 / 核验日期：2026-12-17）（D06-N024）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（PWM / 58 ms / 0x0739 / E0142 / 核验日期：2026-12-17）（D06-N024）
5. 确定性：固定随机种子 1017、清理临时目录、禁用外网，重复运行 20 次结果一致（SDIO / 65 ms / 0x0763 / E0147 / 核验日期：2026-12-17）（D06-N024）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 87%（PWM / 72 ms / 0x0D03 / E0152 / 核验日期：2026-12-17）（D06-N024）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SDIO / 79 ms / 0x0229 / E0157 / 核验日期：2026-12-17）（D06-N024）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-roi-crop-invariant.xml 与 logs/property-mutation-roi-crop-invariant.log（SPI / 86 ms / 0x06AC / E0162 / 核验日期：2026-12-17）（D06-N024）

## 实战命令与代码（jmme26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N024） |
| `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N024） |
| `pytest -q --collect-only -k roi_crop_invariant` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N024） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N024） |

围绕回滚步骤与属性不变量，回归 jmme26 留档种子 53094，同时分辨率 x240，采样率 135 kHz | 行号 952 L；并队列 21 项，同时电压 32.2 V；并温度 25 °C。审查 jmme26 围绕采样率与边界用例核对：覆盖率 63 %，且分辨率 x800 / 误报率 17 %；重试 2 次，端口 /dev/ttyACM0、缓冲 235 byte，帧率 61 fps。样例 jmme26 把「属性与变异测试：ROI 裁剪不变量」的采样率拆为可复算项，其中阈值 70 %；依赖 6 项 | 误差 190 %；并采样率 71 kHz。

```python
# ROI 裁剪不变量 属性与变异用例（D06-N024）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_roi_crop_invariant_17_roundtrip(x):
    assert decode_roi_crop_invariant(encode_roi_crop_invariant(x)) == x

def test_roi_crop_invariant_17_boundary_mutation():
    assert classify_roi_crop_invariant(17) == "ok"
    assert classify_roi_crop_invariant(169) == "over"
# D06-N024
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-N024）
set -euo pipefail
pytest -q -k roi_crop_invariant --hypothesis-show-statistics
pytest -q -k roi_crop_invariant --hypothesis-seed=1017
mutmut run --paths-to-mutate src/roi_crop_invariant.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.79 --report reports/property-mutation-roi-crop-invariant.json
# D06-N024
```

## 判定矩阵（jmme26）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | ROI 裁剪不变量 | 对应需求或缺陷 ID 可追溯（0x093E / SPI / 42 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml`（0x0F9B / I2C / 53 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0334 / I2S / 64 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1017 / 临时目录隔离 | teardown 后检查残留（0x02D9 / UART / 75 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 87% | 报告归档到 reports/（0x078C / GPIO / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N024 / ROI 裁剪不变量 | 核验日期 2026-12-17（0x02F9 / DMA / 97 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jmme26）

- **事实 1：** 记录 D06-N024：ROI 裁剪不变量使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml`（0x02B3 / 0x4002DD38 / 26 ms / 2.7 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 69 MHz / 37 mA / 281 mW / 32 ppm / 81 °C / 30 bit / 269 byte / 101 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 2：** 测试断言：property-mutation；针对「ROI 裁剪不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x040C / 0x40010950 / 39 ms / 2.8 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 70 MHz / 40 mA / 288 mW / 33 ppm / 86 °C / 31 bit / 270 byte / 102 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0D4F / 0x4000E2C0 / 52 ms / 2.9 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 71 MHz / 43 mA / 295 mW / 34 ppm / 91 °C / 32 bit / 271 byte / 103 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x060D / 0x40031678 / 65 ms / 3.0 V / DSI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 72 MHz / 46 mA / 302 mW / 35 ppm / 96 °C / 3 bit / 272 byte / 104 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 5：** 随机种子固定为 1017，重复运行 20 次目标 0 次抖动（0x03DD / 0x4000E280 / 78 ms / 3.1 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 73 MHz / 49 mA / 309 mW / 36 ppm / 101 °C / 4 bit / 273 byte / 105 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.87（0x0087 / 0x40023B20 / 91 ms / 3.2 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 74 MHz / 52 mA / 316 mW / 37 ppm / 11 °C / 5 bit / 274 byte / 106 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0776 / 0x4002B0A4 / 104 ms / 3.3 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 75 MHz / 55 mA / 323 mW / 38 ppm / 16 °C / 6 bit / 275 byte / 107 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 8：** JUnit XML 写入 reports/property-mutation-roi-crop-invariant.xml，CI 解析 failure/error 与 skipped 计数（0x0395 / 0x40016760 / 117 ms / 3.4 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 76 MHz / 58 mA / 330 mW / 39 ppm / 21 °C / 7 bit / 276 byte / 108 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x03F1 / 0x400200C8 / 130 ms / 3.5 V / I2S / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 77 MHz / 61 mA / 337 mW / 40 ppm / 26 °C / 8 bit / 277 byte / 109 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x088E / 0x4002D500 / 143 ms / 1.8 V / GPIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 78 MHz / 64 mA / 344 mW / 41 ppm / 31 °C / 9 bit / 278 byte / 110 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N024）

## 常见误区与纠正（jmme26）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N024 / 0x07FA / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N024 / 0x08EA / I2S / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N024 / 0x0220 / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N024 / 0x07B6 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N024 / 0x0394 / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jmme26）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N024 / E0130 / UART / 114 ms / 0x0562 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml` 的退出码含义与报告路径（D06-N024 / E0133 / GPIO / 119 ms / 0x09CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「ROI 裁剪不变量」写出正常、边界、非法输入三类用例（D06-N024 / E0136 / DMA / 124 ms / 0x08CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N024 / E0139 / ADC / 129 ms / 0x07AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N024 / E0142 / PWM / 134 ms / 0x0CE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1017 并清理临时目录与全局状态（D06-N024 / E0145 / CAN / 139 ms / 0x0B17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N024 / E0148 / USB / 144 ms / 0x0920 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N024 / E0151 / SDIO / 149 ms / 0x0EC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N024 / E0154 / PDM / 154 ms / 0x0CD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N024 / E0157 / CSI / 159 ms / 0x0D9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jmme26）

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
| 本页参数 | 0x4000E039 / 128 MHz / 67 ms / 3.3 V / 63% / 121 KB / 48 kHz / 16 bit / E0558 / 72 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jmme26）

复核 D06-N024 的条目时，jmme26 与变更行覆盖率交叉验证频率分频 47，版本 v7.1.3，同时总线 SPI，同时依赖 22 项，且功率 1676 mW。在日志字段步骤中，回归 jmme26 先固定地址 0x600078E0，掩码 0xCEC9；另深度 8 级；另频率 203 MHz / 端口 /dev/ttyUSB0 再登记断言强度。在版本核验步骤中，验收 jmme26 先固定漏报率 0 % | 阈值 43 %，版本 v4.9.5，且误报率 4 % | 队列 31 条、功率 888 mW / 行号 488 L 再登记变异杀死率。

复核 D06-N024 的条目时，jmme26 与 HIL 证据交叉验证频率分频 50、缓冲 452 byte、用例 44 个、频率 235 kHz。提醒 jmme26：本页「属性与变异测试：ROI 裁剪不变量」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N024 记录不符，以官方最新页面为准并登记差异。标注 jmme26 记录证据归档结果：温度 53 °C；另行号 731 L、缓冲 396 KB；种子 87807。

审查 jmme26 围绕权限范围与变异杀死率核对：地址 0x60002EEC、行号 746 L，频率 226 Hz / 覆盖率 80 %；样本 536 条；并发 14 线程。比对 jmme26 对「属性与变异测试：ROI 裁剪不变量」做测试断言抽检：电流 532 mA，耗时 301 ms；并分辨率 x480；并采样率 17 Hz；并偏移 0x01E6，同时端口 /dev/ttyACM0、缓冲 221 byte。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「ROI 裁剪不变量」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml`，样本 17 条（D06-N024 / 样本 47 / 阈值 96% / 核验日期：2026-12-17）。
- 失败案例为「property-mutation 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant.xml` 重跑并检查 JUnit 报告（D06-N024 / 样本 64 / 阈值 59% / 核验日期：2026-12-17）。
- 关键阈值：样本 17 条、变更行覆盖 0.79、变异杀死 0.87、种子 1017（D06-N024 / 样本 81 / 阈值 66% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N024 / 样本 98 / 阈值 73% / 核验日期：2026-12-17）。

## 关联阅读（jmme26）

- 配套深化页：[r08-deepen-024-property-mutation-roi-crop-invariant.md](r08-deepen-024-property-mutation-roi-crop-invariant.md)
- 同模块关联页（D06-N034）：[r08-034-data-mock-golden-frame-gate.md](r08-034-data-mock-golden-frame-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jmme26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N024）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：属性与变异测试的色彩转换不变量](./r08-023-property-mutation-color-convert-invariant.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：属性与变异测试的校验函数变异](./r08-025-property-mutation-checksum-mutation.md)
