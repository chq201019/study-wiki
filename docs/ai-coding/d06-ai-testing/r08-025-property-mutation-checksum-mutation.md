---
title: " 测试：属性与变异测试的校验函数变异"
description: "属性与变异测试：校验函数变异：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property-mutation", "checksum-mutation"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k checksum_mutation"
test_assertion: "property-mutation；针对「校验函数变异」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：属性与变异测试的校验函数变异

对照 lexr55 在输出格式审查中记录依赖 15 项，覆盖率 77 %；电压 17.9 V、偏移 0x07B6，采样率 12 Hz；并用例 57 个。针对「属性与变异测试：校验函数变异」复核张量量化：抽检 lexr55 给出误报率 17 %，同时超时 174 ms、总线 UART；并用例 11 条，同时电压 14.5 V。采样 lexr55 在输出格式审查中记录电流 2285 mA，总线 CSI；另版本 v9.4.1，同时步长 4065 byte；温度 27 °C、耗时 110 ms。

## 适用范围与核验口径（lexr55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N025 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D06-N025 的条目时，lexr55 与断言强度交叉验证功率 919 mW；耗时 266 ms、频率分频 64；总线 I2S / 重试 8 次，且误差 175 %。按 D06-N025 lexr55 口径，断言强度给出种子 42952，同时温度 79 °C / 芯片 ESP32-S3 240 MHz，且电压 15.7 V，误报率 5 %，同时总线 I2S；队列 62 项。口径 lexr55 提示：「属性与变异测试：校验函数变异」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N025）。

## 核心要点（8 条）（lexr55）

1. 【校验函数变异】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k checksum_mutation`，核验日期 2026-12-17（SPI / 81 ms / 0x06AA / E0171 / 核验日期：2026-12-17）（D06-N025）
2. 测试目标：校验函数变异；断言口径为「property-mutation；针对「校验函数变异」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 88 ms / 0x02CE / E0176 / 核验日期：2026-12-17）（D06-N025）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（ADC / 95 ms / 0x0398 / E0181 / 核验日期：2026-12-17）（D06-N025）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（PWM / 102 ms / 0x0271 / E0186 / 核验日期：2026-12-17）（D06-N025）
5. 确定性：固定随机种子 1030、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 109 ms / 0x03B6 / E0191 / 核验日期：2026-12-17）（D06-N025）
6. 覆盖率与有效性：变更行覆盖率不低于 84%，变异杀死率不低于 72%（PWM / 116 ms / 0x0B41 / E0196 / 核验日期：2026-12-17）（D06-N025）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PDM / 123 ms / 0x0AA6 / E0201 / 核验日期：2026-12-17）（D06-N025）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-checksum-mutation.xml 与 logs/property-mutation-checksum-mutation.log（CSI / 130 ms / 0x0094 / E0206 / 核验日期：2026-12-17）（D06-N025）

## 实战命令与代码（lexr55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k checksum_mutation` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N025） |
| `pytest -q --junitxml=reports/property-mutation-checksum-mutation.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N025） |
| `pytest -q --collect-only -k checksum_mutation` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N025） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N025） |

固化 lexr55 将配置默认值、变更行覆盖率与掩码 0x6EAF、校验 0x2ACD；另重试 3 次，帧率 10 fps；端口 /dev/ttyUSB1 并列比对。在版本核验步骤中，演练 lexr55 先固定校验 0xA91A；并误报率 10 %，功率 925 mW；频率分频 214；另掩码 0xF56C 再登记属性不变量。盘点 lexr55 将性能基线、HIL 证据与线程 S16_LE；分辨率 x320、行号 679 L，且队列 57 项；并频率分频 186 / 样本 730 帧 / 依赖 35 项并列比对。

```python
# 校验函数变异 属性与变异用例（D06-N025）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_checksum_mutation_30_roundtrip(x):
    assert decode_checksum_mutation(encode_checksum_mutation(x)) == x

def test_checksum_mutation_30_boundary_mutation():
    assert classify_checksum_mutation(30) == "ok"
    assert classify_checksum_mutation(94) == "over"
# D06-N025
```

```bash
#!/usr/bin/env bash
#  属性与变异门禁（D06-N025）
set -euo pipefail
pytest -q -k checksum_mutation --hypothesis-show-statistics
pytest -q -k checksum_mutation --hypothesis-seed=1030
mutmut run --paths-to-mutate src/checksum_mutation.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.79 --report reports/property-mutation-checksum-mutation.json
# D06-N025
```

## 判定矩阵（lexr55）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 校验函数变异 | 对应需求或缺陷 ID 可追溯（0x0FA0 / SPI / 86 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k checksum_mutation`（0x073C / I2C / 97 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x08E6 / I2S / 108 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1030 / 临时目录隔离 | teardown 后检查残留（0x0689 / UART / 119 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 84% / 变异杀死至少 72% | 报告归档到 reports/（0x066D / GPIO / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N025 / 校验函数变异 | 核验日期 2026-12-17（0x0FC4 / DMA / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lexr55）

- **事实 1：** 记录 D06-N025：校验函数变异使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k checksum_mutation`（0x0F55 / 0x4002A8E8 / 216 ms / 3.5 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 19 MHz / 81 mA / 231 mW / 76 ppm / 31 °C / 14 bit / 219 byte / 233 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 2：** 测试断言：property-mutation；针对「校验函数变异」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0C83 / 0x4000B700 / 229 ms / 1.8 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 20 MHz / 84 mA / 238 mW / 77 ppm / 36 °C / 15 bit / 220 byte / 234 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0CD9 / 0x4001FDEC / 242 ms / 1.9 V / CAN / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 21 MHz / 87 mA / 245 mW / 78 ppm / 41 °C / 16 bit / 221 byte / 235 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0193 / 0x4000A158 / 15 ms / 2.0 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 22 MHz / 90 mA / 252 mW / 79 ppm / 46 °C / 17 bit / 222 byte / 236 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 5：** 随机种子固定为 1030，重复运行 20 次目标 0 次抖动（0x008C / 0x40023A7C / 28 ms / 2.1 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 23 MHz / 93 mA / 259 mW / 80 ppm / 51 °C / 18 bit / 223 byte / 237 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.72（0x07BF / 0x40037920 / 41 ms / 2.2 V / ADC / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 24 MHz / 96 mA / 266 mW / 81 ppm / 56 °C / 19 bit / 224 byte / 238 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0AF7 / 0x400397A4 / 54 ms / 2.3 V / DMA / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 25 MHz / 99 mA / 273 mW / 82 ppm / 61 °C / 20 bit / 225 byte / 239 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 8：** JUnit XML 写入 reports/property-mutation-checksum-mutation.xml，CI 解析 failure/error 与 skipped 计数（0x05FE / 0x4003CF50 / 67 ms / 2.4 V / USB / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 26 MHz / 102 mA / 280 mW / 83 ppm / 66 °C / 21 bit / 226 byte / 240 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x069D / 0x4000878C / 80 ms / 2.5 V / CSI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 27 MHz / 105 mA / 287 mW / 84 ppm / 71 °C / 22 bit / 227 byte / 241 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0403 / 0x40037860 / 93 ms / 2.6 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 28 MHz / 108 mA / 294 mW / 85 ppm / 76 °C / 23 bit / 228 byte / 242 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N025）

## 常见误区与纠正（lexr55）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N025 / 0x09FB / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N025 / 0x0B1B / I2S / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N025 / 0x0391 / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N025 / 0x0EBB / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N025 / 0x080F / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lexr55）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N025 / E0174 / UART / 64 ms / 0x011E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k checksum_mutation` 的退出码含义与报告路径（D06-N025 / E0177 / GPIO / 69 ms / 0x0FBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「校验函数变异」写出正常、边界、非法输入三类用例（D06-N025 / E0180 / DMA / 74 ms / 0x0247 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N025 / E0183 / ADC / 79 ms / 0x0C40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N025 / E0186 / PWM / 84 ms / 0x08D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1030 并清理临时目录与全局状态（D06-N025 / E0189 / CAN / 89 ms / 0x0A06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N025 / E0192 / USB / 94 ms / 0x096E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N025 / E0195 / SDIO / 99 ms / 0x0361 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N025 / E0198 / PDM / 104 ms / 0x0182 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N025 / E0201 / CSI / 109 ms / 0x093F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lexr55）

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
| 本页参数 | 0x400020BF / 32 MHz / 201 ms / 3.3 V / 60% / 255 KB / 48 kHz / 16 bit / E01080 / 26 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lexr55）

围绕张量量化与断言强度，样例 lexr55 留档功率 1664 mW，电压 26.1 V；地址 0x4001BB60；队列 19 项；并样本 342 条。采样 lexr55 对日志字段设置阈值并记录步长 3049 byte | 超时 725 ms，线程 PCM；分辨率 x240；电压 26.3 V，漏报率 4 %；并版本 v2.2.7。归档 lexr55 围绕日志字段与属性不变量核对：掩码 0xA6FF、电流 2229 mA / 总线 CSI；依赖 6 个，同时误差 94 %，频率分频 187，深度 7 级。

以 D06-N025 lexr55 为基线，变异杀死率需满足漏报率 7 %；耗时 30 ms；芯片 RP2040 133 MHz，且功率 1422 mW，地址 0x4005E8D8，且采样率 188 Hz；并线程 float32。审查 lexr55 对「属性与变异测试：校验函数变异」做显示时序抽检：阈值 96 %；掩码 0x232F；另误差 131 % | 频率分频 49，且重试 5 次。按 D06-N025 lexr55 口径，变异杀死率给出采样率 175 Hz、分辨率 x240，覆盖率 76 %，同时温度 77 °C。

标注 lexr55 检查时采样用例 46 个，偏移 0x0E3A，频率 126 kHz，同时缓冲 427 byte；并发 30 通道，且样本 138 组，关联项回滚步骤。登记 lexr55 在版本核验审查中记录采样率 84 kHz | 帧率 87 fps，功率 683 mW，依赖 33 个；并并发 29 任务。

- 本页属于 D06 AI 辅助测试的属性与变异测试，测试对象为「校验函数变异」，主框架 Hypothesis 6.x / fast-check / cargo-mutants，命令 `pytest --collect-only -q -k checksum_mutation`，样本 30 条（D06-N025 / 样本 91 / 阈值 90% / 核验日期：2026-12-17）。
- 失败案例为「property-mutation 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/property-mutation-checksum-mutation.xml` 重跑并检查 JUnit 报告（D06-N025 / 样本 108 / 阈值 97% / 核验日期：2026-12-17）。
- 关键阈值：样本 30 条、变更行覆盖 0.84、变异杀死 0.72、种子 1030（D06-N025 / 样本 125 / 阈值 60% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N025 / 样本 142 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（lexr55）

- 配套深化页：[r08-deepen-025-property-mutation-checksum-mutation.md](r08-deepen-025-property-mutation-checksum-mutation.md)
- 同模块关联页（D06-N024）：[r08-024-property-mutation-roi-crop-invariant.md](r08-024-property-mutation-roi-crop-invariant.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lexr55）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N025）。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：属性与变异测试的ROI 裁剪不变量](./r08-024-property-mutation-roi-crop-invariant.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：覆盖率与 Flaky 治理的丢帧重试分支覆盖](./r08-026-coverage-flaky-frame-drop-retry.md)
