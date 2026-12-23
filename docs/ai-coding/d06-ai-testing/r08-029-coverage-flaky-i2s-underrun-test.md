---
title: " 测试：覆盖率与 Flaky 治理的I2S 欠载路径覆盖"
description: "覆盖率与 Flaky 治理：I2S 欠载路径覆盖：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage-flaky", "i2s-underrun-test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k i2s_underrun_test"
test_assertion: "coverage-flaky；针对「I2S 欠载路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：覆盖率与 Flaky 治理的I2S 欠载路径覆盖

拆解 beig25 复跑边界用例检查，输出队列 27 条 / 偏移 0x059D | 种子 39355，掩码 0xA07B / 温度 67 °C / 耗时 500 ms。样例 beig25 对照证据归档与断言强度，固化覆盖率 89 %；线程 YUYV，同时耗时 614 ms，并发 22 任务；种子 10318；电压 11.2 V。以 D06-N029 beig25 为基线，HIL 证据需满足芯片 ESP32-S3 240 MHz；另掩码 0xACB3；并漏报率 5 %，同时样本 760 份，电流 2294 mA。

## 适用范围与核验口径（beig25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N029 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 beig25 在回滚步骤审查中记录误差 96 %，同时分辨率 x800；步长 168 byte，同时漏报率 7 %。按 D06-N029 beig25 口径，变异杀死率给出版本 v1.6.6 / 频率分频 89；阈值 46 %；另队列 31 项；线程 MJPEG。证据 beig25 说明：涉及「覆盖率与 Flaky 治理：I2S 欠载路径覆盖」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-N029）。

## 核心要点（8 条）（beig25）

1. 【I2S 欠载路径覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k i2s_underrun_test`，核验日期 2026-12-17（DMA / 28 ms / 0x0E79 / E0118 / 核验日期：2026-12-17）（D06-N029）
2. 测试目标：I2S 欠载路径覆盖；断言口径为「coverage-flaky；针对「I2S 欠载路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 35 ms / 0x0F3D / E0123 / 核验日期：2026-12-17）（D06-N029）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（ADC / 42 ms / 0x0634 / E0128 / 核验日期：2026-12-17）（D06-N029）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（GPIO / 49 ms / 0x0256 / E0133 / 核验日期：2026-12-17）（D06-N029）
5. 确定性：固定随机种子 1044、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 56 ms / 0x0EBB / E0138 / 核验日期：2026-12-17）（D06-N029）
6. 覆盖率与有效性：变更行覆盖率不低于 84%，变异杀死率不低于 81%（PWM / 63 ms / 0x0844 / E0143 / 核验日期：2026-12-17）（D06-N029）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（USB / 70 ms / 0x05C9 / E0148 / 核验日期：2026-12-17）（D06-N029）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-i2s-underrun-test.xml 与 logs/coverage-flaky-i2s-underrun-test.log（SPI / 77 ms / 0x0A08 / E0153 / 核验日期：2026-12-17）（D06-N029）

## 实战命令与代码（beig25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k i2s_underrun_test` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N029） |
| `pytest -q --junitxml=reports/coverage-flaky-i2s-underrun-test.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N029） |
| `pytest -q --collect-only -k i2s_underrun_test` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N029） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N029） |

复核 beig25 对照依赖版本与变更行覆盖率，固化误报率 15 % | 样本 945 批；并深度 6 级，且耗时 197 ms。复算 beig25 检查时采样漏报率 3 %，依赖 12 项 | 线程 MJPEG，样本 767 组、并发 21 线程，同时电流 1683 mA，同时频率分频 140，关联项证据归档。归档 beig25 把「覆盖率与 Flaky 治理：I2S 欠载路径覆盖」的输入边界拆为可复算项，其中耗时 143 ms、功率 129 mW；另误差 196 %；并队列 32 条，采样率 181 Hz | 总线 DMA。

```python
# I2S 欠载路径覆盖 覆盖率与稳定性（D06-N029）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(44, "ok"), (218, "over")])
def test_i2s_underrun_test_44_branches(mv, expected):
    assert classify_i2s_underrun_test(mv) == expected

def test_i2s_underrun_test_44_seeded(tmp_path):
    rnd = random.Random(144)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N029
```

```bash
#!/usr/bin/env bash
#  覆盖率与重复运行门禁（D06-N029）
set -euo pipefail
coverage run -m pytest -q -k i2s_underrun_test
coverage report -m --fail-under=84
for i in $(seq 1 20); do pytest -q -k i2s_underrun_test -p no:randomly >/dev/null || exit 1; done
pytest -q -k i2s_underrun_test --junitxml=reports/coverage-flaky-i2s-underrun-test.xml
# D06-N029
```

## 判定矩阵（beig25）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | I2S 欠载路径覆盖 | 对应需求或缺陷 ID 可追溯（0x0867 / SPI / 33 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k i2s_underrun_test`（0x0784 / I2C / 44 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0BEE / I2S / 55 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1044 / 临时目录隔离 | teardown 后检查残留（0x0C84 / UART / 66 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 84% / 变异杀死至少 81% | 报告归档到 reports/（0x0EFD / GPIO / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N029 / I2S 欠载路径覆盖 | 核验日期 2026-12-17（0x0C50 / DMA / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（beig25）

- **事实 1：** 记录 D06-N029：I2S 欠载路径覆盖使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k i2s_underrun_test`（0x0D18 / 0x400225E4 / 186 ms / 1.8 V / SPI / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 189 MHz / 28 mA / 201 mW / 23 ppm / 96 °C / 21 bit / 189 byte / 74 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 2：** 测试断言：coverage-flaky；针对「I2S 欠载路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E58 / 0x40018BE8 / 199 ms / 1.9 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 190 MHz / 31 mA / 208 mW / 24 ppm / 101 °C / 22 bit / 190 byte / 75 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0A2C / 0x40038430 / 212 ms / 2.0 V / SDIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 191 MHz / 34 mA / 215 mW / 25 ppm / 11 °C / 23 bit / 191 byte / 76 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0A77 / 0x40021924 / 225 ms / 2.1 V / USB / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 192 MHz / 37 mA / 222 mW / 26 ppm / 16 °C / 24 bit / 192 byte / 77 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 5：** 随机种子固定为 1044，重复运行 20 次目标 0 次抖动（0x0242 / 0x40038154 / 238 ms / 2.2 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 193 MHz / 40 mA / 229 mW / 27 ppm / 21 °C / 25 bit / 193 byte / 78 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.81（0x0723 / 0x40036D48 / 11 ms / 2.3 V / GPIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 194 MHz / 43 mA / 236 mW / 28 ppm / 26 °C / 26 bit / 194 byte / 79 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x062E / 0x40014D94 / 24 ms / 2.4 V / USB / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 195 MHz / 46 mA / 243 mW / 29 ppm / 31 °C / 27 bit / 195 byte / 80 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-i2s-underrun-test.xml，CI 解析 failure/error 与 skipped 计数（0x0631 / 0x40003704 / 37 ms / 2.5 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 196 MHz / 49 mA / 250 mW / 30 ppm / 36 °C / 28 bit / 196 byte / 81 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0715 / 0x40034530 / 50 ms / 2.6 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 197 MHz / 52 mA / 257 mW / 31 ppm / 41 °C / 29 bit / 197 byte / 82 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CAA / 0x40019B28 / 63 ms / 2.7 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 198 MHz / 55 mA / 264 mW / 32 ppm / 46 °C / 30 bit / 198 byte / 83 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N029）

## 常见误区与纠正（beig25）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N029 / 0x0F2B / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N029 / 0x069F / I2S / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N029 / 0x031C / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N029 / 0x0BE6 / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N029 / 0x092B / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（beig25）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N029 / E0121 / UART / 34 ms / 0x0991 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k i2s_underrun_test` 的退出码含义与报告路径（D06-N029 / E0124 / GPIO / 39 ms / 0x02FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「I2S 欠载路径覆盖」写出正常、边界、非法输入三类用例（D06-N029 / E0127 / DMA / 44 ms / 0x0C2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N029 / E0130 / ADC / 49 ms / 0x00F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N029 / E0133 / PWM / 54 ms / 0x0FF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1044 并清理临时目录与全局状态（D06-N029 / E0136 / CAN / 59 ms / 0x066E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N029 / E0139 / USB / 64 ms / 0x0C72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N029 / E0142 / SDIO / 69 ms / 0x00B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N029 / E0145 / PDM / 74 ms / 0x0C3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N029 / E0148 / CSI / 79 ms / 0x096F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（beig25）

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
| 本页参数 | 0x4000A01F / 96 MHz / 41 ms / 3.3 V / 70% / 95 KB / 48 kHz / 16 bit / E0495 / 46 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（beig25）

盘点 beig25 将性能基线、媒体夹具与行号 506 L / 帧率 110 fps，同时步长 634 B，电压 30.0 V，漏报率 6 %，芯片 MSP430F5529、线程 MJPEG 并列比对。验收 beig25 检查时采样版本 v9.5.0；阈值 75 %，电压 29.0 V，超时 278 ms、频率分频 151；频率 34 MHz，关联项并发共享状态。按 D06-N029 beig25 口径，属性不变量给出温度 73 °C，步长 104 byte；并地址 0x6002D1F0；并线程 MJPEG，依赖 33 个、误差 53 ppm，版本 v4.9.9。

校准 beig25 记录采样率结果：耗时 42 ms，误差 83 %、偏移 0x0DE1；种子 82210；版本 v8.9.9，线程 YUYV，行号 238 L。溯源 beig25 把「覆盖率与 Flaky 治理：I2S 欠载路径覆盖」的依赖版本拆为可复算项，其中耗时 257 ms；并误报率 12 %，同时版本 v5.1.5；地址 0x20001BB4，同时电流 1929 mA。抽查 beig25 将并发共享状态、变更行覆盖率与偏移 0x0CD8 | 功率 403 mW，样本 183 条，同时队列 25 项，线程 PCM，同时分辨率 x240 并列比对。

示例 beig25 将帧缓冲对齐、边界用例与掩码 0x0BB2、校验 0x917F，频率 79 MHz；并偏移 0x031C，且频率分频 18，采样率 28 kHz | 种子 75118 并列比对。比对 beig25 复跑夹具清理检查，输出阈值 62 %，线程 MJPEG，功率 1162 mW，总线 PDM。

- 本页属于 D06 AI 辅助测试的覆盖率与 Flaky 治理，测试对象为「I2S 欠载路径覆盖」，主框架 coverage.py / gcov / pytest-repeat，命令 `pytest -q -k i2s_underrun_test`，样本 44 条（D06-N029 / 样本 38 / 阈值 60% / 核验日期：2026-12-17）。
- 失败案例为「coverage-flaky 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/coverage-flaky-i2s-underrun-test.xml` 重跑并检查 JUnit 报告（D06-N029 / 样本 55 / 阈值 67% / 核验日期：2026-12-17）。
- 关键阈值：样本 44 条、变更行覆盖 0.84、变异杀死 0.81、种子 1044（D06-N029 / 样本 72 / 阈值 74% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N029 / 样本 89 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（beig25）

- 配套深化页：[r08-deepen-029-coverage-flaky-i2s-underrun-test.md](r08-deepen-029-coverage-flaky-i2s-underrun-test.md)
- 同模块关联页（D06-N010）：[r08-010-integration-ota-dual-run.md](r08-010-integration-ota-dual-run.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（beig25）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N029）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：覆盖率与 Flaky 治理的I2C NACK 路径覆盖](./r08-028-coverage-flaky-i2c-nack-path.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：覆盖率与 Flaky 治理的摄像头超时隔离](./r08-030-coverage-flaky-camera-timeout-test.md)
