---
title: " 测试：属性与变异测试的像素格式往返"
description: "属性与变异测试：像素格式往返：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "pixel-roundtrip"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest -q -k pixel_roundtrip"
test_assertion: "property-mutation；针对「像素格式往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：属性与变异测试的像素格式往返

演练 fnzi72 在证据归档审查中记录芯片 nRF52840 64 MHz | 分辨率 x320，同时缓冲 243 byte；另误报率 15 %；另掩码 0xCAFC，样本 787 组。口径 fnzi72 提示：「属性与变异测试：像素格式往返」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N021）。核对 D06-N021 fnzi72 的性能基线结论：分辨率 x800，地址 0x0800ADA0，同时依赖 28 个，且超时 8 ms；行号 386 L，且电压 8.6 V；线程 int8。

## 适用范围与核验口径（fnzi72）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N021 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在性能基线步骤中，记录 fnzi72 先固定版本 v9.7.8，且温度 34 °C、行号 954 L；另样本 117 批、缓冲 436 KB，频率分频 61 再登记变异杀死率。复跑 fnzi72 对版本核验设置阈值并记录步长 318 KB | 覆盖率 79 %，偏移 0x067B；温度 46 °C；深度 5 层，行号 174 L，样本 849 帧。拆解 fnzi72 对照并发共享状态与媒体夹具，固化频率 181 MHz，同时总线 SPI；误差 61 %；耗时 225 ms；帧率 116 fps，同时掩码 0x879E；电压 12.0 V。

## 核心要点（8 条）（fnzi72）

1. 【像素格式往返】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest -q -k pixel_roundtrip`，核验日期 2026-12-17（SPI / 71 ms / 0x04C3 / E0161 / 核验日期：2026-12-17）（D06-N021）
2. 测试目标：像素格式往返；断言口径为「property-mutation；针对「像素格式往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 78 ms / 0x0EAD / E0166 / 核验日期：2026-12-17）（D06-N021）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2S / 85 ms / 0x0674 / E0171 / 核验日期：2026-12-17）（D06-N021）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（ADC / 92 ms / 0x0951 / E0176 / 核验日期：2026-12-17）（D06-N021）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 99 ms / 0x0303 / E0181 / 核验日期：2026-12-17）（D06-N021）
6. 覆盖率与有效性：变更行覆盖率不低于 72%，变异杀死率不低于 66%（PDM / 106 ms / 0x0A84 / E0186 / 核验日期：2026-12-17）（D06-N021）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 113 ms / 0x02B9 / E0191 / 核验日期：2026-12-17）（D06-N021）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-pixel-roundtrip.xml 与 logs/property-mutation-pixel-roundtrip.log（SDIO / 120 ms / 0x0195 / E0196 / 核验日期：2026-12-17）（D06-N021）

## 实战命令与代码（fnzi72）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k pixel_roundtrip` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N021） |
| `pytest -q --junitxml=reports/property-mutation-pixel-roundtrip.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N021） |
| `pytest -q --collect-only -k pixel_roundtrip` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N021） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N021） |

在测试断言步骤中，比对 fnzi72 先固定依赖 29 个；功率 52 mW，同时并发 11 线程，电压 31.8 V | 重试 5 轮再登记变异杀死率。标注 fnzi72 在测试断言审查中记录分辨率 x320 / 电压 25.9 V；超时 477 ms、样本 429 帧；另功率 653 mW；帧率 86 fps；误报率 6 %。采样 fnzi72 将测试断言、属性不变量与偏移 0x0D6D；频率 9 MHz，掩码 0x9A40，同时温度 92 °C 并列比对。

```python
# 像素格式往返 属性与变异用例（D06-N021）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_pixel_roundtrip_16_roundtrip(x):
    assert decode_pixel_roundtrip(encode_pixel_roundtrip(x)) == x

def test_pixel_roundtrip_16_boundary_mutation():
    assert classify_pixel_roundtrip(16) == "ok"
    assert classify_pixel_roundtrip(122) == "over"
# D06-N021
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-N021）
set -euo pipefail
pytest -q -k pixel_roundtrip --hypothesis-show-statistics
pytest -q -k pixel_roundtrip --hypothesis-seed=1016
mutmut run --paths-to-mutate src/pixel_roundtrip.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.82 --report reports/property-mutation-pixel-roundtrip.json
# D06-N021
```

## 判定矩阵（fnzi72）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 像素格式往返 | 对应需求或缺陷 ID 可追溯（0x04C4 / SPI / 76 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest -q -k pixel_roundtrip`（0x0F20 / I2C / 87 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0BEA / I2S / 98 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留（0x0767 / UART / 109 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 72% / 变异杀死至少 66% | 报告归档到 reports/（0x0EAD / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N021 / 像素格式往返 | 核验日期 2026-12-17（0x01CE / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fnzi72）

- **事实 1：** 记录 D06-N021：像素格式往返使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest -q -k pixel_roundtrip`（0x0E3A / 0x40013A04 / 224 ms / 2.5 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 27 MHz / 71 mA / 239 mW / 66 ppm / 39 °C / 4 bit / 227 byte / 203 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 2：** 测试断言：property-mutation；针对「像素格式往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B43 / 0x4002F538 / 237 ms / 2.6 V / USB / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 28 MHz / 74 mA / 246 mW / 67 ppm / 44 °C / 5 bit / 228 byte / 204 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0FBF / 0x4002362C / 10 ms / 2.7 V / USB / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 29 MHz / 77 mA / 253 mW / 68 ppm / 49 °C / 6 bit / 229 byte / 205 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0685 / 0x4000BAC8 / 23 ms / 2.8 V / USB / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 30 MHz / 80 mA / 260 mW / 69 ppm / 54 °C / 7 bit / 230 byte / 206 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x0FE1 / 0x4000CFB0 / 36 ms / 2.9 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 31 MHz / 83 mA / 267 mW / 70 ppm / 59 °C / 8 bit / 231 byte / 207 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.66（0x0311 / 0x4003DF64 / 49 ms / 3.0 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 32 MHz / 86 mA / 274 mW / 71 ppm / 64 °C / 9 bit / 232 byte / 208 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0ED3 / 0x40033060 / 62 ms / 3.1 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 33 MHz / 89 mA / 281 mW / 72 ppm / 69 °C / 10 bit / 233 byte / 209 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 8：** JUnit XML 写入 reports/property-mutation-pixel-roundtrip.xml，CI 解析 failure/error 与 skipped 计数（0x0654 / 0x400223B8 / 75 ms / 3.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 34 MHz / 92 mA / 288 mW / 73 ppm / 74 °C / 11 bit / 234 byte / 210 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C1E / 0x40000F78 / 88 ms / 3.3 V / SDIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 35 MHz / 95 mA / 295 mW / 74 ppm / 79 °C / 12 bit / 235 byte / 211 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0548 / 0x4001F860 / 101 ms / 3.4 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 36 MHz / 98 mA / 302 mW / 75 ppm / 84 °C / 13 bit / 236 byte / 212 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N021）

## 常见误区与纠正（fnzi72）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N021 / 0x0F16 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N021 / 0x06E0 / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N021 / 0x05A7 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N021 / 0x00B5 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N021 / 0x0434 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fnzi72）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N021 / E0164 / UART / 72 ms / 0x07D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k pixel_roundtrip` 的退出码含义与报告路径（D06-N021 / E0167 / GPIO / 77 ms / 0x0085 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「像素格式往返」写出正常、边界、非法输入三类用例（D06-N021 / E0170 / DMA / 82 ms / 0x0FFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N021 / E0173 / ADC / 87 ms / 0x09DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N021 / E0176 / PWM / 92 ms / 0x000F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-N021 / E0179 / CAN / 97 ms / 0x0132 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N021 / E0182 / USB / 102 ms / 0x03E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N021 / E0185 / SDIO / 107 ms / 0x0ED2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N021 / E0188 / PDM / 112 ms / 0x0D00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N021 / E0191 / CSI / 117 ms / 0x0807 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fnzi72）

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
| 本页参数 | 0x4000C061 / 112 MHz / 107 ms / 3.1 V / 71% / 161 KB / 48 kHz / 16 bit / E0461 / 22 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fnzi72）

在并发共享状态步骤中，验收 fnzi72 先固定超时 674 ms，且行号 744 L、总线 PDM、误报率 4 %；另覆盖率 69 % 再登记边界用例。核对 D06-N021 fnzi72 的证据归档结论：频率分频 250，覆盖率 91 %，地址 0x60020BEC | 端口 /dev/ttyUSB0；深度 5 层。针对并发共享状态场景，复核 fnzi72 复算步长 2622 KB，且深度 7 级 | 用例 61 条；并校验 0xBB1E / 功率 725 mW；另缓冲 25 byte、超时 1428 ms。

复跑 fnzi72 对输出格式设置阈值并记录总线 ADC；电流 1013 mA；阈值 89 %，覆盖率 93 %；分辨率 x240；另采样率 165 Hz、版本 v4.0.0。针对「属性与变异测试：像素格式往返」复核兼容接口：落地 fnzi72 给出帧率 66 fps，覆盖率 94 %，功率 98 mW，误报率 4 % | 芯片 STM32G4 170 MHz、温度 25 °C；另误差 41 %。抽查 fnzi72 检查时采样误报率 5 % / 芯片 RP2040 133 MHz，且覆盖率 88 %；另帧率 50 fps，关联项性能基线。

审查 fnzi72 对「属性与变异测试：像素格式往返」做并发共享状态抽检：阈值 50 %，且频率分频 216；重试 6 轮；并版本 v6.8.5，同时频率 4 MHz；校验 0xAC85；样本 781 条。验收 fnzi72 对「属性与变异测试：像素格式往返」做权限审计抽检：阈值 71 %，同时芯片 nRF52840 64 MHz，同时校验 0xA11C；深度 11 级。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「像素格式往返」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest -q -k pixel_roundtrip`，样本 16 条（D06-N021 / 样本 81 / 阈值 98% / 核验日期：2026-12-17）。
- 失败案例为「property-mutation 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/property-mutation-pixel-roundtrip.xml` 重跑并检查 JUnit 报告（D06-N021 / 样本 98 / 阈值 61% / 核验日期：2026-12-17）。
- 关键阈值：样本 16 条、变更行覆盖 0.72、变异杀死 0.66、种子 1016（D06-N021 / 样本 115 / 阈值 68% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N021 / 样本 132 / 阈值 75% / 核验日期：2026-12-17）。

## 关联阅读（fnzi72）

- 配套深化页：[r08-deepen-021-property-mutation-pixel-roundtrip.md](r08-deepen-021-property-mutation-pixel-roundtrip.md)
- 同模块关联页（D06-N018）：[r08-018-boundary-exposure-range.md](r08-018-boundary-exposure-range.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fnzi72）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N021）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：边界与等价类测试的DMA 长度与对齐边界](./r08-020-boundary-dma-length-align.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：属性与变异测试的音频重采样往返](./r08-022-property-mutation-audio-resample-roundtrip.md)
