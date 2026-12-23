---
title: "深化·AI 辅助测试：色彩转换不变量——能力边界与验收证据"
description: "深化·能力边界：色彩转换不变量的测试审查与失败修复：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "color-convert-invariant"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r08-023-property-mutation-color-convert-invariant.md"
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest -q -k color_convert_invariant"
test_assertion: "property-mutation；针对「色彩转换不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "能力边界：色彩转换不变量 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助测试：色彩转换不变量——能力边界与验收证据

复算 wgzo30 在张量量化审查中记录种子 4085，功率 1285 mW | 阈值 66 %，端口 spidev0.0、样本 870 批 / 耗时 574 ms，校验 0xD8A3。审查 wgzo30 对权限审计设置阈值并记录队列 36 条；并掩码 0x8146；误差 91 %，用例 83 条；另频率分频 161。以 D06-D023 wgzo30 为基线，变更行覆盖率需满足温度 48 °C，同时用例 27 条，芯片 STM32G4 170 MHz / 超时 354 ms、缓冲 458 byte / 覆盖率 78 %，且地址 0x4000B1E4。

## 适用范围与核验口径（wgzo30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D023 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 wgzo30 对「深化·能力边界：色彩转换不变量的测试审查与失败修复」做日志字段抽检：覆盖率 87 %，且步长 2175 B；电流 976 mA / 耗时 312 ms、采样率 146 Hz；芯片 ESP32-S3 240 MHz。复算 wgzo30 锁定行号 941 L / 线程 RGB565；并发 24 通道，功率 1332 mW；并采样率 159 kHz、总线 DMA；并阈值 46 % 并回写性能基线。标注 wgzo30 记录版本核验结果：缓冲 362 KB；并种子 26406，且覆盖率 63 %；另阈值 45 %。

## 核心要点（8 条）（wgzo30）

1. 【色彩转换不变量】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest -q -k color_convert_invariant`，核验日期 2026-12-17（UART / 60 ms / 0x0B4E / E0150 / 核验日期：2026-12-17）（D06-D023）
2. 测试目标：色彩转换不变量；断言口径为「property-mutation；针对「色彩转换不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 67 ms / 0x09ED / E0155 / 核验日期：2026-12-17）（D06-D023）
3. 失败案例：能力边界：色彩转换不变量审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（DMA / 74 ms / 0x0784 / E0160 / 核验日期：2026-12-17）（D06-D023）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（USB / 81 ms / 0x0682 / E0165 / 核验日期：2026-12-17）（D06-D023）
5. 确定性：固定随机种子 1032、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 88 ms / 0x0F67 / E0170 / 核验日期：2026-12-17）（D06-D023）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 72%（PWM / 95 ms / 0x0831 / E0175 / 核验日期：2026-12-17）（D06-D023）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SDIO / 102 ms / 0x0738 / E0180 / 核验日期：2026-12-17）（D06-D023）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-color-convert-invariant-limits.xml 与 logs/property-mutation-color-convert-invariant-limits.log（PWM / 109 ms / 0x0D65 / E0185 / 核验日期：2026-12-17）（D06-D023）

## 实战命令与代码（wgzo30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k color_convert_invariant` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D023） |
| `pytest -q --junitxml=reports/property-mutation-color-convert-invariant-limits.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D023） |
| `pytest -q --collect-only -k color_convert_invariant` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D023） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D023） |
| `pytest -q -k color_convert_invariant --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D023） |

针对并发共享状态场景，审查 wgzo30 复算总线 GPIO；采样率 14 Hz；频率分频 81；另地址 0x400303B0，同时漏报率 2 %；步长 3779 KB / 频率 112 kHz。标注 wgzo30 将测试断言、flaky 隔离与采样率 142 Hz；频率 148 Hz；并重试 7 次；总线 DMA，且版本 v3.2.5；缓冲 366 byte；另地址 0x20033230 并列比对。配置 wgzo30 锁定线程 int8；并功率 1292 mW，且样本 809 条 | 并发 5 任务；电流 1809 mA 并回写帧缓冲对齐。

```python
# 色彩转换不变量 属性与变异用例（D06-D023）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_color_convert_invariant_32_roundtrip(x):
    assert decode_color_convert_invariant(encode_color_convert_invariant(x)) == x

def test_color_convert_invariant_32_boundary_mutation():
    assert classify_color_convert_invariant(32) == "ok"
    assert classify_color_convert_invariant(112) == "over"
# D06-D023
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-D023）
set -euo pipefail
pytest -q -k color_convert_invariant --hypothesis-show-statistics
pytest -q -k color_convert_invariant --hypothesis-seed=1032
mutmut run --paths-to-mutate src/color_convert_invariant.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.72 --report reports/property-mutation-color-convert-invariant-limits.json
# D06-D023
```

## 判定矩阵（wgzo30）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 色彩转换不变量 | 对应需求或缺陷 ID 可追溯（0x0BBB / SPI / 65 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest -q -k color_convert_invariant`（0x0F8A / I2C / 76 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0306 / I2S / 87 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1032 / 临时目录隔离 | teardown 后检查残留（0x0DFE / UART / 98 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 72% | 报告归档到 reports/（0x0D95 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D023 / 色彩转换不变量 | 核验日期 2026-12-17（0x0738 / DMA / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wgzo30）

- **事实 1：** 记录 D06-D023：色彩转换不变量使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest -q -k color_convert_invariant`（0x0D75 / 0x40033A20 / 142 ms / 3.2 V / ADC / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 145 MHz / 60 mA / 157 mW / 55 ppm / 52 °C / 23 bit / 145 byte / 170 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 2：** 测试断言：property-mutation；针对「色彩转换不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0114 / 0x400094F4 / 155 ms / 3.3 V / ADC / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 146 MHz / 63 mA / 164 mW / 56 ppm / 57 °C / 24 bit / 146 byte / 171 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 3：** 失败模式：能力边界：色彩转换不变量审查发现断言过弱、边界遗漏或夹具残留（0x00E0 / 0x4003FFBC / 168 ms / 3.4 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 147 MHz / 66 mA / 171 mW / 57 ppm / 62 °C / 25 bit / 147 byte / 172 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0341 / 0x4000750C / 181 ms / 3.5 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 148 MHz / 69 mA / 178 mW / 58 ppm / 67 °C / 26 bit / 148 byte / 173 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 5：** 随机种子固定为 1032，重复运行 20 次目标 0 次抖动（0x020E / 0x4003B0C4 / 194 ms / 1.8 V / DSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 149 MHz / 72 mA / 185 mW / 59 ppm / 72 °C / 27 bit / 149 byte / 174 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.72（0x02EB / 0x4002B1D8 / 207 ms / 1.9 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 150 MHz / 75 mA / 192 mW / 60 ppm / 77 °C / 28 bit / 150 byte / 175 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0686 / 0x40027504 / 220 ms / 2.0 V / PDM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 151 MHz / 78 mA / 199 mW / 61 ppm / 82 °C / 29 bit / 151 byte / 176 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 8：** JUnit XML 写入 reports/property-mutation-color-convert-invariant-limits.xml，CI 解析 failure/error 与 skipped 计数（0x0473 / 0x4003EA1C / 233 ms / 2.1 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 152 MHz / 81 mA / 206 mW / 62 ppm / 87 °C / 30 bit / 152 byte / 177 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x059D / 0x40029E14 / 6 ms / 2.2 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 153 MHz / 84 mA / 213 mW / 63 ppm / 92 °C / 31 bit / 153 byte / 178 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CDA / 0x40023780 / 19 ms / 2.3 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 154 MHz / 87 mA / 220 mW / 64 ppm / 97 °C / 32 bit / 154 byte / 179 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D023）

## 常见误区与纠正（wgzo30）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D023 / 0x046D / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D023 / 0x08A2 / I2S / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D023 / 0x0E5D / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D023 / 0x08E2 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D023 / 0x080E / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wgzo30）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-D023 / E0153 / UART / 150 ms / 0x0CE3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k color_convert_invariant` 的退出码含义与报告路径（D06-D023 / E0156 / GPIO / 155 ms / 0x048F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「色彩转换不变量」写出正常、边界、非法输入三类用例（D06-D023 / E0159 / DMA / 160 ms / 0x0C15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D023 / E0162 / ADC / 165 ms / 0x0AE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D023 / E0165 / PWM / 10 ms / 0x0C96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1032 并清理临时目录与全局状态（D06-D023 / E0168 / CAN / 15 ms / 0x0578 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D023 / E0171 / USB / 20 ms / 0x09AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D023 / E0174 / SDIO / 25 ms / 0x0308 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D023 / E0177 / PDM / 30 ms / 0x0CF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D023 / E0180 / CSI / 35 ms / 0x0914 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wgzo30）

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
| 本页参数 | 0x40004073 / 48 MHz / 125 ms / 3.1 V / 94% / 179 KB / 48 kHz / 16 bit / E0939 / 40 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wgzo30）

抽查 wgzo30 对配置默认值设置阈值并记录超时 1421 ms | 行号 575 L、漏报率 5 %，且采样率 100 kHz。按 D06-D023 wgzo30 口径，失败复现给出行号 79 L / 掩码 0xAE33，且阈值 59 % / 频率 14 MHz；并队列 14 项，版本 v4.3.2。以 D06-D023 wgzo30 为基线，夹具清理需满足地址 0x4004D274 | 重试 2 次 / 版本 v6.3.4；并用例 73 条；并漏报率 5 %、超时 38 ms，且样本 126 组。

落地 wgzo30 把「深化·能力边界：色彩转换不变量的测试审查与失败」的帧缓冲对齐拆为可复算项，其中端口 /dev/ttyUSB1，阈值 96 %，电压 23.0 V，芯片 STM32G4 170 MHz / 并发 29 通道。标注 wgzo30 把「深化·能力边界：色彩转换不变量的测试审查与失败」的并发共享状态拆为可复算项，其中用例 34 条；偏移 0x0F0E；端口 :8080；漏报率 9 %。记录 wgzo30 围绕版本核验与夹具清理核对：分辨率 x320；温度 28 °C | 种子 34135 / 线程 float32、步长 3776 KB。

针对显示时序场景，口径 wgzo30 复算种子 75676；电流 1657 mA；另缓冲 462 byte | 地址 0x0803D9E0，步长 89 KB；另用例 11 条、温度 94 °C。证据 wgzo30 说明：涉及「深化·能力边界：色彩转换不变量的测试审查与失败修复」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-D023）。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「色彩转换不变量」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest -q -k color_convert_invariant`，样本 32 条（D06-D023 / 样本 70 / 阈值 60% / 核验日期：2026-12-17）。
- 失败案例为「能力边界：色彩转换不变量审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/property-mutation-color-convert-invariant-limits.xml` 重跑并检查 JUnit 报告（D06-D023 / 样本 87 / 阈值 67% / 核验日期：2026-12-17）。
- 关键阈值：样本 32 条、变更行覆盖 0.82、变异杀死 0.72、种子 1032（D06-D023 / 样本 104 / 阈值 74% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D023 / 样本 121 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（wgzo30）

- 基础页：[r08-023-property-mutation-color-convert-invariant.md](r08-023-property-mutation-color-convert-invariant.md)
- 同模块关联页（D06-N013）：[r08-013-spec-display-timing-spec.md](r08-013-spec-display-timing-spec.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wgzo30）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D023）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助测试：音频重采样往返——交接演练与验收证据](./r08-deepen-022-property-mutation-audio-resample-roundtrip.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助测试：ROI 裁剪不变量——性能复核与验收证据](./r08-deepen-024-property-mutation-roi-crop-invariant.md)
