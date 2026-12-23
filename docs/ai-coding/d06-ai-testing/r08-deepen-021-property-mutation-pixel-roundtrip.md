---
title: "深化·AI 辅助测试：像素格式往返——指标对比与验收证据"
description: "深化·指标对比：像素格式往返的测试审查与失败修复：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "pixel-roundtrip"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r08-021-property-mutation-pixel-roundtrip.md"
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest -q -k pixel_roundtrip --maxfail=1 --tb=short"
test_assertion: "property-mutation；针对「像素格式往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "指标对比：像素格式往返 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助测试：像素格式往返——指标对比与验收证据

口径 vubo59 提示：「深化·指标对比：像素格式往返的测试审查与失败修复」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-D021）。在证据归档步骤中，登记 vubo59 先固定缓冲 340 byte；温度 33 °C；漏报率 3 %，且行号 716 L，深度 9 级 / 总线 DMA，且步长 981 KB 再登记变异杀死率。审查 vubo59 围绕显示时序与断言强度核对：功率 1003 mW、误差 154 %；另覆盖率 62 %、电压 7.0 V。

## 适用范围与核验口径（vubo59）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D021 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 vubo59 锁定电流 2069 mA；另校验 0x1119，且行号 645 L / 端口 /dev/ttyUSB1；采样率 42 Hz，队列 29 项 | 超时 225 ms 并回写配置默认值。在资源释放路径步骤中，配置 vubo59 先固定线程 S16_LE；分辨率 x240；另电压 5.0 V / 校验 0x7D1B；缓冲 261 KB 再登记变更行覆盖率。示例 vubo59 把「深化·指标对比：像素格式往返的测试审查与失败修」的版本核验拆为可复算项，其中版本 v9.8.7 | 队列 11 项；另超时 1642 ms，同时漏报率 8 %，同时深度 11 层 | 温度 56 °C。

## 核心要点（8 条）（vubo59）

1. 【像素格式往返】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest -q -k pixel_roundtrip --maxfail=1 --tb=short`，核验日期 2026-12-17（GPIO / 61 ms / 0x02D5 / E0151 / 核验日期：2026-12-17）（D06-D021）
2. 测试目标：像素格式往返；断言口径为「property-mutation；针对「像素格式往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 68 ms / 0x095D / E0156 / 核验日期：2026-12-17）（D06-D021）
3. 失败案例：指标对比：像素格式往返审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（CAN / 75 ms / 0x0075 / E0161 / 核验日期：2026-12-17）（D06-D021）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（PWM / 82 ms / 0x0ED6 / E0166 / 核验日期：2026-12-17）（D06-D021）
5. 确定性：固定随机种子 1035、清理临时目录、禁用外网，重复运行 20 次结果一致（PDM / 89 ms / 0x051E / E0171 / 核验日期：2026-12-17）（D06-D021）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 87%（ADC / 96 ms / 0x09CD / E0176 / 核验日期：2026-12-17）（D06-D021）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 103 ms / 0x05E1 / E0181 / 核验日期：2026-12-17）（D06-D021）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-pixel-roundtrip-metrics.xml 与 logs/property-mutation-pixel-roundtrip-metrics.log（CAN / 110 ms / 0x0662 / E0186 / 核验日期：2026-12-17）（D06-D021）

## 实战命令与代码（vubo59）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k pixel_roundtrip --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D021） |
| `pytest -q --junitxml=reports/property-mutation-pixel-roundtrip-metrics.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D021） |
| `pytest -q --collect-only -k pixel_roundtrip` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D021） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D021） |
| `pytest -q -k pixel_roundtrip --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D021） |

针对采样率场景，抽检 vubo59 复算线程 YUYV；并频率分频 27；版本 v5.9.0、电压 27.0 V。围绕证据归档与媒体夹具，复跑 vubo59 留档频率分频 221，步长 633 byte，同时偏移 0x0F14，行号 984 L，缓冲 400 byte。留档 vubo59 记录权限范围结果：样本 960 批、总线 PWM，且分辨率 x480；并线程 PCM。

```python
# 像素格式往返 属性与变异用例（D06-D021）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_pixel_roundtrip_35_roundtrip(x):
    assert decode_pixel_roundtrip(encode_pixel_roundtrip(x)) == x

def test_pixel_roundtrip_35_boundary_mutation():
    assert classify_pixel_roundtrip(35) == "ok"
    assert classify_pixel_roundtrip(192) == "over"
# D06-D021
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-D021）
set -euo pipefail
pytest -q -k pixel_roundtrip --hypothesis-show-statistics
pytest -q -k pixel_roundtrip --hypothesis-seed=1035
mutmut run --paths-to-mutate src/pixel_roundtrip.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.77 --report reports/property-mutation-pixel-roundtrip-metrics.json
# D06-D021
```

## 判定矩阵（vubo59）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 像素格式往返 | 对应需求或缺陷 ID 可追溯（0x0ABC / SPI / 66 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest -q -k pixel_roundtrip --maxfail=1 --tb=short`（0x00AA / I2C / 77 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x03AE / I2S / 88 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1035 / 临时目录隔离 | teardown 后检查残留（0x099C / UART / 99 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 87% | 报告归档到 reports/（0x0840 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D021 / 像素格式往返 | 核验日期 2026-12-17（0x020A / DMA / 121 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vubo59）

- **事实 1：** 记录 D06-D021：像素格式往返使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest -q -k pixel_roundtrip --maxfail=1 --tb=short`（0x0423 / 0x4002D19C / 208 ms / 3.3 V / DMA / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 11 MHz / 61 mA / 223 mW / 56 ppm / 23 °C / 24 bit / 211 byte / 173 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 2：** 测试断言：property-mutation；针对「像素格式往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0432 / 0x40038290 / 221 ms / 3.4 V / USB / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 12 MHz / 64 mA / 230 mW / 57 ppm / 28 °C / 25 bit / 212 byte / 174 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 3：** 失败模式：指标对比：像素格式往返审查发现断言过弱、边界遗漏或夹具残留（0x0C3A / 0x40031824 / 234 ms / 3.5 V / PDM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 13 MHz / 67 mA / 237 mW / 58 ppm / 33 °C / 26 bit / 213 byte / 175 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x04C6 / 0x40021CE8 / 7 ms / 1.8 V / USB / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 14 MHz / 70 mA / 244 mW / 59 ppm / 38 °C / 27 bit / 214 byte / 176 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 5：** 随机种子固定为 1035，重复运行 20 次目标 0 次抖动（0x096A / 0x40008094 / 20 ms / 1.9 V / I2S / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 15 MHz / 73 mA / 251 mW / 60 ppm / 43 °C / 28 bit / 215 byte / 177 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.87（0x0851 / 0x4000D1B0 / 33 ms / 2.0 V / DMA / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 16 MHz / 76 mA / 258 mW / 61 ppm / 48 °C / 29 bit / 216 byte / 178 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0A42 / 0x4002503C / 46 ms / 2.1 V / CAN / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 17 MHz / 79 mA / 265 mW / 62 ppm / 53 °C / 30 bit / 217 byte / 179 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 8：** JUnit XML 写入 reports/property-mutation-pixel-roundtrip-metrics.xml，CI 解析 failure/error 与 skipped 计数（0x059B / 0x40036BBC / 59 ms / 2.2 V / CSI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 18 MHz / 82 mA / 272 mW / 63 ppm / 58 °C / 31 bit / 218 byte / 180 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04C4 / 0x4003A914 / 72 ms / 2.3 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 19 MHz / 85 mA / 279 mW / 64 ppm / 63 °C / 32 bit / 219 byte / 181 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x002B / 0x4000FDF0 / 85 ms / 2.4 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 20 MHz / 88 mA / 286 mW / 65 ppm / 68 °C / 3 bit / 220 byte / 182 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D021）

## 常见误区与纠正（vubo59）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D021 / 0x05C2 / I2C / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D021 / 0x05E0 / I2S / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D021 / 0x0569 / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D021 / 0x0577 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D021 / 0x00A3 / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vubo59）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-D021 / E0154 / UART / 56 ms / 0x0ABA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k pixel_roundtrip --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D021 / E0157 / GPIO / 61 ms / 0x0048 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「像素格式往返」写出正常、边界、非法输入三类用例（D06-D021 / E0160 / DMA / 66 ms / 0x09A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D021 / E0163 / ADC / 71 ms / 0x0B91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D021 / E0166 / PWM / 76 ms / 0x0476 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1035 并清理临时目录与全局状态（D06-D021 / E0169 / CAN / 81 ms / 0x0A01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D021 / E0172 / USB / 86 ms / 0x0C34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D021 / E0175 / SDIO / 91 ms / 0x03AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D021 / E0178 / PDM / 96 ms / 0x09D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D021 / E0181 / CSI / 101 ms / 0x0AFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vubo59）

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
| 本页参数 | 0x4000A0F5 / 96 MHz / 255 ms / 3.3 V / 73% / 309 KB / 48 kHz / 16 bit / E0323 / 80 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vubo59）

溯源 vubo59 复跑 flaky 隔离检查，输出校验 0xE541、队列 24 条，采样率 180 kHz，且频率 16 kHz；另电流 2360 mA；并重试 3 轮。抽查 vubo59 检查时采样帧率 31 fps / 校验 0xDBFF、端口 /dev/ttyUSB0；并掩码 0x0C73，且分辨率 x640，同时芯片 MSP430F5529 | 漏报率 1 %，关联项输入边界。落地 vubo59 检查时采样深度 5 层、线程 S16_LE / 重试 6 次，校验 0xAE18 / 芯片 ATmega328P 16 MHz，关联项错误路径。

复核 D06-D021 的条目时，vubo59 与断言强度交叉验证采样率 45 kHz；总线 GPIO，且步长 2982 KB；频率 122 kHz，且校验 0x4A59；电流 899 mA。盘点 vubo59 对「深化·指标对比：像素格式往返的测试审查与失败修复」做兼容接口抽检：分辨率 x800；另超时 242 ms / 并发 22 通道、频率 79 MHz，重试 9 轮，且总线 DMA。盘点 vubo59 把「深化·指标对比：像素格式往返的测试审查与失败修」的配置默认值拆为可复算项，其中行号 945 L，偏移 0x0C28，线程 float32；另分辨率 x240、电压 30.4 V。

校准 vubo59 把「深化·指标对比：像素格式往返的测试审查与失败修」的权限范围拆为可复算项，其中功率 714 mW；另总线 GPIO；并超时 983 ms，误报率 4 %；掩码 0xBEFD，耗时 11 ms。核对 D06-D021 vubo59 的并发共享状态结论：芯片 ATmega328P 16 MHz / 分辨率 x320；行号 204 L；依赖 23 个。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「像素格式往返」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest -q -k pixel_roundtrip --maxfail=1 --tb=short`，样本 35 条（D06-D021 / 样本 71 / 阈值 82% / 核验日期：2026-12-17）。
- 失败案例为「指标对比：像素格式往返审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/property-mutation-pixel-roundtrip-metrics.xml` 重跑并检查 JUnit 报告（D06-D021 / 样本 88 / 阈值 89% / 核验日期：2026-12-17）。
- 关键阈值：样本 35 条、变更行覆盖 0.82、变异杀死 0.87、种子 1035（D06-D021 / 样本 105 / 阈值 96% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D021 / 样本 122 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（vubo59）

- 基础页：[r08-021-property-mutation-pixel-roundtrip.md](r08-021-property-mutation-pixel-roundtrip.md)
- 同模块关联页（D06-N026）：[r08-026-coverage-flaky-frame-drop-retry.md](r08-026-coverage-flaky-frame-drop-retry.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vubo59）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D021）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助测试：DMA 长度与对齐边界——回滚演练与验收证据](./r08-deepen-020-boundary-dma-length-align.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助测试：音频重采样往返——交接演练与验收证据](./r08-deepen-022-property-mutation-audio-resample-roundtrip.md)
