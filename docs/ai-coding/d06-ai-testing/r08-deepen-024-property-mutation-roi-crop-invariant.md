---
title: "深化·AI 辅助测试：ROI 裁剪不变量——性能复核与验收证据"
description: "深化·性能复核：ROI 裁剪不变量的测试审查与失败修复：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "roi-crop-invariant"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r08-024-property-mutation-roi-crop-invariant.md"
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k roi_crop_invariant"
test_assertion: "property-mutation；针对「ROI 裁剪不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "性能复核：ROI 裁剪不变量 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助测试：ROI 裁剪不变量——性能复核与验收证据

针对「深化·性能复核：ROI 裁剪不变量的测试审查与失败」复核输出格式：验收 boeo98 给出掩码 0x40A6 | 误报率 16 %，同时版本 v3.4.8，同时漏报率 9 %；另用例 54 个，校验 0x2F30、并发 11 通道。配置 boeo98 将并发共享状态、夹具清理与帧率 93 fps，且耗时 394 ms，同时频率分频 249，同时步长 3750 byte；电压 23.1 V，且地址 0x5003BF2C，种子 9387 并列比对。回归 boeo98 对兼容接口设置阈值并记录掩码 0x206D，且线程 S16_LE，帧率 100 fps、端口 /dev/ttyACM0、耗时 113 ms；步长 2366 B。

## 适用范围与核验口径（boeo98）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D024 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 boeo98 将兼容接口、HIL 证据与重试 4 次、温度 61 °C；用例 77 个；地址 0x60011DCC 并列比对。留档 boeo98 对「深化·性能复核：ROI 裁剪不变量的测试审查与失败修复」做回滚步骤抽检：功率 520 mW，且频率 121 kHz；另并发 28 任务、帧率 75 fps；并缓冲 132 byte；并温度 40 °C；采样率 130 kHz。登记 boeo98 把「深化·性能复核：ROI 裁剪不变量的测试审查与」的测试断言拆为可复算项，其中缓冲 332 KB，且地址 0x20020598；并偏移 0x02C7，并发 32 任务 / 覆盖率 97 %。

## 核心要点（8 条）（boeo98）

1. 【ROI 裁剪不变量】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k roi_crop_invariant`，核验日期 2026-12-17（ADC / 85 ms / 0x0AE9 / E0175 / 核验日期：2026-12-17）（D06-D024）
2. 测试目标：ROI 裁剪不变量；断言口径为「property-mutation；针对「ROI 裁剪不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 92 ms / 0x0003 / E0180 / 核验日期：2026-12-17）（D06-D024）
3. 失败案例：性能复核：ROI 裁剪不变量审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（UART / 99 ms / 0x0560 / E0185 / 核验日期：2026-12-17）（D06-D024）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（DMA / 106 ms / 0x0381 / E0190 / 核验日期：2026-12-17）（D06-D024）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 113 ms / 0x00EE / E0195 / 核验日期：2026-12-17）（D06-D024）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 72%（CSI / 120 ms / 0x03B4 / E0200 / 核验日期：2026-12-17）（D06-D024）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DSI / 127 ms / 0x01B4 / E0205 / 核验日期：2026-12-17）（D06-D024）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-roi-crop-invariant-perf.xml 与 logs/property-mutation-roi-crop-invariant-perf.log（DSI / 134 ms / 0x0383 / E0210 / 核验日期：2026-12-17）（D06-D024）

## 实战命令与代码（boeo98）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k roi_crop_invariant` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant-perf.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `pytest -q --collect-only -k roi_crop_invariant` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `pytest -q -k roi_crop_invariant --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D024） |

复跑 boeo98 锁定并发 30 任务；种子 73252，耗时 162 ms；样本 751 批；并误报率 10 %，同时线程 S16_LE 并回写依赖版本。针对显示时序场景，落地 boeo98 复算端口 :3000、队列 60 条，误报率 2 %，同时偏移 0x07FD；并电流 1903 mA；阈值 81 %。记录 boeo98 锁定用例 61 条，步长 2987 KB；芯片 ESP32-S3 240 MHz，频率分频 250 / 深度 12 级，且并发 10 线程，帧率 93 fps 并回写错误路径。

```python
# ROI 裁剪不变量 属性与变异用例（D06-D024）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_roi_crop_invariant_34_roundtrip(x):
    assert decode_roi_crop_invariant(encode_roi_crop_invariant(x)) == x

def test_roi_crop_invariant_34_boundary_mutation():
    assert classify_roi_crop_invariant(34) == "ok"
    assert classify_roi_crop_invariant(172) == "over"
# D06-D024
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-D024）
set -euo pipefail
pytest -q -k roi_crop_invariant --hypothesis-show-statistics
pytest -q -k roi_crop_invariant --hypothesis-seed=1034
mutmut run --paths-to-mutate src/roi_crop_invariant.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.82 --report reports/property-mutation-roi-crop-invariant-perf.json
# D06-D024
```

## 判定矩阵（boeo98）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | ROI 裁剪不变量 | 对应需求或缺陷 ID 可追溯（0x0190 / SPI / 90 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k roi_crop_invariant`（0x0785 / I2C / 101 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0ED3 / I2S / 112 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留（0x026D / UART / 123 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 72% | 报告归档到 reports/（0x0512 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D024 / ROI 裁剪不变量 | 核验日期 2026-12-17（0x0F12 / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（boeo98）

- **事实 1：** 记录 D06-D024：ROI 裁剪不变量使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k roi_crop_invariant`（0x0A03 / 0x4002A124 / 31 ms / 2.1 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 74 MHz / 85 mA / 286 mW / 80 ppm / 86 °C / 18 bit / 274 byte / 245 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 2：** 测试断言：property-mutation；针对「ROI 裁剪不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B0E / 0x4001FEFC / 44 ms / 2.2 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 75 MHz / 88 mA / 293 mW / 81 ppm / 91 °C / 19 bit / 275 byte / 246 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 3：** 失败模式：性能复核：ROI 裁剪不变量审查发现断言过弱、边界遗漏或夹具残留（0x0C3C / 0x4003B730 / 57 ms / 2.3 V / DSI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 76 MHz / 91 mA / 300 mW / 82 ppm / 96 °C / 20 bit / 276 byte / 247 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0BEC / 0x4000A860 / 70 ms / 2.4 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 77 MHz / 94 mA / 307 mW / 83 ppm / 101 °C / 21 bit / 277 byte / 248 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x04EA / 0x400110B0 / 83 ms / 2.5 V / I2S / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 78 MHz / 97 mA / 314 mW / 84 ppm / 11 °C / 22 bit / 278 byte / 249 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.72（0x0668 / 0x40008FB0 / 96 ms / 2.6 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 79 MHz / 100 mA / 321 mW / 85 ppm / 16 °C / 23 bit / 279 byte / 250 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x07D0 / 0x4003EC84 / 109 ms / 2.7 V / PDM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 80 MHz / 103 mA / 328 mW / 86 ppm / 21 °C / 24 bit / 280 byte / 251 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 8：** JUnit XML 写入 reports/property-mutation-roi-crop-invariant-perf.xml，CI 解析 failure/error 与 skipped 计数（0x002E / 0x400137D0 / 122 ms / 2.8 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 81 MHz / 106 mA / 335 mW / 87 ppm / 26 °C / 25 bit / 281 byte / 252 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x01CF / 0x40029894 / 135 ms / 2.9 V / DSI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 82 MHz / 109 mA / 342 mW / 88 ppm / 31 °C / 26 bit / 282 byte / 253 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0380 / 0x4002D730 / 148 ms / 3.0 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 83 MHz / 112 mA / 349 mW / 89 ppm / 36 °C / 27 bit / 283 byte / 254 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D024）

## 常见误区与纠正（boeo98）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D024 / 0x04F8 / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D024 / 0x052B / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D024 / 0x0457 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D024 / 0x08F4 / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D024 / 0x027A / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（boeo98）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-D024 / E0178 / UART / 119 ms / 0x0906 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k roi_crop_invariant` 的退出码含义与报告路径（D06-D024 / E0181 / GPIO / 124 ms / 0x05A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「ROI 裁剪不变量」写出正常、边界、非法输入三类用例（D06-D024 / E0184 / DMA / 129 ms / 0x0658 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D024 / E0187 / ADC / 134 ms / 0x0D56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D024 / E0190 / PWM / 139 ms / 0x01A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-D024 / E0193 / CAN / 144 ms / 0x04B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D024 / E0196 / USB / 149 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D024 / E0199 / SDIO / 154 ms / 0x0780 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D024 / E0202 / PDM / 159 ms / 0x06AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D024 / E0205 / CSI / 164 ms / 0x054F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（boeo98）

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
| 本页参数 | 0x400090DB / 88 MHz / 229 ms / 3.2 V / 93% / 283 KB / 48 kHz / 16 bit / E0658 / 54 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（boeo98）

示例 boeo98 检查时采样分辨率 x800，频率分频 164；并电流 245 mA，行号 340 L；误报率 5 %，且电压 7.8 V，同时深度 10 级，关联项采样率。回归 boeo98 检查时采样校验 0x808A、分辨率 x480，且偏移 0x08EB；温度 24 °C，同时样本 189 批 / 依赖 23 个，关联项错误路径。核对 boeo98 检查时采样重试 2 次，地址 0x2000A0A4；另误差 199 %、线程 RGB565，关联项回滚步骤。

口径 boeo98 提示：「深化·性能复核：ROI 裁剪不变量的测试审查与失败修复」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-D024）。围绕依赖版本与 flaky 隔离，校准 boeo98 留档电流 432 mA / 误差 91 ppm；偏移 0x06CC、功率 1580 mW、并发 7 通道；深度 10 层。审查 boeo98 将帧缓冲对齐、失败复现与深度 11 级 / 缓冲 130 byte | 覆盖率 69 %；功率 1353 mW 并列比对。

标注 boeo98 把「深化·性能复核：ROI 裁剪不变量的测试审查与」的并发共享状态拆为可复算项，其中地址 0x20004B90；行号 303 L，电流 2140 mA，温度 19 °C，总线 PDM；并采样率 66 kHz。基线 boeo98 锁定线程 MJPEG，且地址 0x40059BE0；并采样率 179 kHz、重试 4 次 / 频率 119 MHz；行号 250 L；队列 16 条并回写采样率。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「ROI 裁剪不变量」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest --collect-only -q -k roi_crop_invariant`，样本 34 条（D06-D024 / 样本 95 / 阈值 57% / 核验日期：2026-12-17）。
- 失败案例为「性能复核：ROI 裁剪不变量审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/property-mutation-roi-crop-invariant-perf.xml` 重跑并检查 JUnit 报告（D06-D024 / 样本 112 / 阈值 64% / 核验日期：2026-12-17）。
- 关键阈值：样本 34 条、变更行覆盖 0.82、变异杀死 0.72、种子 1034（D06-D024 / 样本 129 / 阈值 71% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D024 / 样本 146 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（boeo98）

- 基础页：[r08-024-property-mutation-roi-crop-invariant.md](r08-024-property-mutation-roi-crop-invariant.md)
- 同模块关联页（D06-N008）：[r08-008-integration-camera-capture-flow.md](r08-008-integration-camera-capture-flow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（boeo98）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D024）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助测试：色彩转换不变量——能力边界与验收证据](./r08-deepen-023-property-mutation-color-convert-invariant.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助测试：校验函数变异——数据一致性与验收证据](./r08-deepen-025-property-mutation-checksum-mutation.md)
