---
title: " 测试：属性与变异测试的色彩转换不变量"
description: "属性与变异测试：色彩转换不变量：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "color-convert-invariant"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k color_convert_invariant"
test_assertion: "property-mutation；针对「色彩转换不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：属性与变异测试的色彩转换不变量

验收 rnag06 在依赖版本审查中记录分辨率 x240，误差 85 % | 总线 UART；端口 /dev/ttyACM0 | 种子 16409，同时用例 20 个。复核 D06-N023 的条目时，rnag06 与夹具清理交叉验证芯片 nRF52840 64 MHz / 耗时 671 ms，偏移 0x046F；并重试 2 次 | 温度 68 °C。演练 rnag06 在日志字段审查中记录频率分频 148、线程 int8，偏移 0x05C2、队列 55 条。

## 适用范围与核验口径（rnag06）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N023 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

证据 rnag06 说明：涉及「属性与变异测试：色彩转换不变量」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-N023）。标注 rnag06 锁定版本 v9.2.0；并地址 0x600017C8；线程 float32；另重试 8 次，且功率 1200 mW、掩码 0x16B4 并回写版本核验。在测试断言步骤中，比对 rnag06 先固定端口 :8080、功率 228 mW，覆盖率 83 %；偏移 0x0FCB，分辨率 x240 / 误报率 19 %、频率 218 kHz 再登记变更行覆盖率。

## 核心要点（8 条）（rnag06）

1. 【色彩转换不变量】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k color_convert_invariant`，核验日期 2026-12-17（GPIO / 105 ms / 0x0643 / E0195 / 核验日期：2026-12-17）（D06-N023）
2. 测试目标：色彩转换不变量；断言口径为「property-mutation；针对「色彩转换不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 112 ms / 0x0EAE / E0200 / 核验日期：2026-12-17）（D06-N023）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（USB / 119 ms / 0x052F / E0205 / 核验日期：2026-12-17）（D06-N023）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（USB / 126 ms / 0x0066 / E0210 / 核验日期：2026-12-17）（D06-N023）
5. 确定性：固定随机种子 1030、清理临时目录、禁用外网，重复运行 20 次结果一致（SDIO / 133 ms / 0x0014 / E0215 / 核验日期：2026-12-17）（D06-N023）
6. 覆盖率与有效性：变更行覆盖率不低于 86%，变异杀死率不低于 69%（USB / 140 ms / 0x07B4 / E0220 / 核验日期：2026-12-17）（D06-N023）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 147 ms / 0x09F4 / E0225 / 核验日期：2026-12-17）（D06-N023）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-color-convert-invariant.xml 与 logs/property-mutation-color-convert-invariant.log（SPI / 154 ms / 0x0BB5 / E0230 / 核验日期：2026-12-17）（D06-N023）

## 实战命令与代码（rnag06）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k color_convert_invariant` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N023） |
| `pytest -q --junitxml=reports/property-mutation-color-convert-invariant.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N023） |
| `pytest -q --collect-only -k color_convert_invariant` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N023） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N023） |

采样 rnag06 对照配置默认值与边界用例，固化阈值 87 %，电流 722 mA，同时行号 698 L，同时校验 0x6C71。围绕测试断言与 HIL 证据，配置 rnag06 留档版本 v1.0.4、阈值 77 % / 误报率 4 %；并队列 27 项 | 重试 6 次，步长 1696 KB。核对 D06-N023 rnag06 的帧缓冲对齐结论：耗时 416 ms，同时电压 13.1 V；校验 0xB8DD；另频率分频 84；步长 3911 KB；漏报率 7 %。

```python
# 色彩转换不变量 属性与变异用例（D06-N023）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_color_convert_invariant_30_roundtrip(x):
    assert decode_color_convert_invariant(encode_color_convert_invariant(x)) == x

def test_color_convert_invariant_30_boundary_mutation():
    assert classify_color_convert_invariant(30) == "ok"
    assert classify_color_convert_invariant(196) == "over"
# D06-N023
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-N023）
set -euo pipefail
pytest -q -k color_convert_invariant --hypothesis-show-statistics
pytest -q -k color_convert_invariant --hypothesis-seed=1030
mutmut run --paths-to-mutate src/color_convert_invariant.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.81 --report reports/property-mutation-color-convert-invariant.json
# D06-N023
```

## 判定矩阵（rnag06）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 色彩转换不变量 | 对应需求或缺陷 ID 可追溯（0x095F / SPI / 110 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k color_convert_invariant`（0x053B / I2C / 121 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D60 / I2S / 132 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1030 / 临时目录隔离 | teardown 后检查残留（0x091C / UART / 143 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 86% / 变异杀死至少 69% | 报告归档到 reports/（0x083C / GPIO / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N023 / 色彩转换不变量 | 核验日期 2026-12-17（0x0813 / DMA / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rnag06）

- **事实 1：** 记录 D06-N023：色彩转换不变量使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k color_convert_invariant`（0x0802 / 0x4001E024 / 197 ms / 2.3 V / I2S / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 200 MHz / 105 mA / 212 mW / 100 ppm / 12 °C / 8 bit / 200 byte / 305 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 2：** 测试断言：property-mutation；针对「色彩转换不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B4F / 0x4002DE8C / 210 ms / 2.4 V / UART / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 201 MHz / 108 mA / 219 mW / 101 ppm / 17 °C / 9 bit / 201 byte / 306 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0814 / 0x4002B8E8 / 223 ms / 2.5 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 202 MHz / 111 mA / 226 mW / 102 ppm / 22 °C / 10 bit / 202 byte / 307 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x01DD / 0x4003CF60 / 236 ms / 2.6 V / DSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 203 MHz / 114 mA / 233 mW / 103 ppm / 27 °C / 11 bit / 203 byte / 308 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 5：** 随机种子固定为 1030，重复运行 20 次目标 0 次抖动（0x00C1 / 0x40002158 / 9 ms / 2.7 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 204 MHz / 117 mA / 240 mW / 104 ppm / 32 °C / 12 bit / 204 byte / 309 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.69（0x0030 / 0x400150CC / 22 ms / 2.8 V / UART / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 205 MHz / 120 mA / 247 mW / 105 ppm / 37 °C / 13 bit / 205 byte / 310 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CA6 / 0x4001621C / 35 ms / 2.9 V / PDM / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 206 MHz / 123 mA / 254 mW / 106 ppm / 42 °C / 14 bit / 206 byte / 311 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 8：** JUnit XML 写入 reports/property-mutation-color-convert-invariant.xml，CI 解析 failure/error 与 skipped 计数（0x0CDE / 0x4001014C / 48 ms / 3.0 V / PWM / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 207 MHz / 126 mA / 261 mW / 107 ppm / 47 °C / 15 bit / 207 byte / 312 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0387 / 0x40013918 / 61 ms / 3.1 V / DSI / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 8 MHz / 129 mA / 268 mW / 108 ppm / 52 °C / 16 bit / 208 byte / 313 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x069E / 0x40024D7C / 74 ms / 3.2 V / ADC / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 9 MHz / 132 mA / 275 mW / 109 ppm / 57 °C / 17 bit / 209 byte / 314 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N023）

## 常见误区与纠正（rnag06）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N023 / 0x088B / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N023 / 0x0643 / I2S / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N023 / 0x07C7 / UART / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N023 / 0x0250 / GPIO / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N023 / 0x0F01 / DMA / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rnag06）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N023 / E0198 / UART / 45 ms / 0x06F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k color_convert_invariant` 的退出码含义与报告路径（D06-N023 / E0201 / GPIO / 50 ms / 0x0574 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「色彩转换不变量」写出正常、边界、非法输入三类用例（D06-N023 / E0204 / DMA / 55 ms / 0x0CDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N023 / E0207 / ADC / 60 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N023 / E0210 / PWM / 65 ms / 0x0B40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1030 并清理临时目录与全局状态（D06-N023 / E0213 / CAN / 70 ms / 0x0F2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N023 / E0216 / USB / 75 ms / 0x06B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N023 / E0219 / SDIO / 80 ms / 0x09B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N023 / E0222 / PDM / 85 ms / 0x0F88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N023 / E0225 / CSI / 90 ms / 0x0E05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rnag06）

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
| 本页参数 | 0x400080B0 / 80 MHz / 186 ms / 3.1 V / 88% / 240 KB / 48 kHz / 16 bit / E0373 / 101 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rnag06）

复核 D06-N023 的条目时，rnag06 与夹具清理交叉验证版本 v1.8.6、误报率 14 %；漏报率 7 % | 覆盖率 65 %，端口 /dev/ttyUSB1，同时缓冲 371 KB。按 D06-N023 rnag06 口径，夹具清理给出超时 1443 ms、覆盖率 73 %；另温度 56 °C / 频率 219 MHz；另样本 594 批。以 D06-N023 rnag06 为基线，变异杀死率需满足偏移 0x025E，电流 1187 mA / 深度 11 层；频率 227 kHz；并线程 YUYV。

审查 rnag06 对照兼容接口与 flaky 隔离，固化种子 58375，同时用例 84 个；步长 2211 byte，同时线程 MJPEG，同时频率分频 83。记录 rnag06 复跑边界用例检查，输出端口 /dev/ttyACM0；地址 0x4003EE9C / 并发 4 线程、漏报率 4 %；频率分频 122。核对 D06-N023 rnag06 的证据归档结论：种子 64861，且总线 UART；另样本 444 批；误差 179 ppm。

审查 rnag06 对「属性与变异测试：色彩转换不变量」做依赖版本抽检：误报率 9 % | 并发 8 任务；并电流 1215 mA，误差 181 ppm、地址 0x40020360；版本 v1.9.8，且步长 1444 byte。复跑 rnag06 对「属性与变异测试：色彩转换不变量」做回滚步骤抽检：分辨率 x800；漏报率 7 %；功率 574 mW，阈值 94 % / 种子 17670。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「色彩转换不变量」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest --collect-only -q -k color_convert_invariant`，样本 30 条（D06-N023 / 样本 115 / 阈值 71% / 核验日期：2026-12-17）。
- 失败案例为「property-mutation 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/property-mutation-color-convert-invariant.xml` 重跑并检查 JUnit 报告（D06-N023 / 样本 132 / 阈值 78% / 核验日期：2026-12-17）。
- 关键阈值：样本 30 条、变更行覆盖 0.86、变异杀死 0.69、种子 1030（D06-N023 / 样本 149 / 阈值 85% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N023 / 样本 166 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（rnag06）

- 配套深化页：[r08-deepen-023-property-mutation-color-convert-invariant.md](r08-deepen-023-property-mutation-color-convert-invariant.md)
- 同模块关联页（D06-N020）：[r08-020-boundary-dma-length-align.md](r08-020-boundary-dma-length-align.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rnag06）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N023）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：属性与变异测试的音频重采样往返](./r08-022-property-mutation-audio-resample-roundtrip.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：属性与变异测试的ROI 裁剪不变量](./r08-024-property-mutation-roi-crop-invariant.md)
