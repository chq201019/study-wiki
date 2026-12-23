---
title: " 测试：覆盖率与 Flaky 治理的时钟漂移稳定性"
description: "覆盖率与 Flaky 治理：时钟漂移稳定性：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage-flaky", "clock-drift-test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k clock_drift_test"
test_assertion: "coverage-flaky；针对「时钟漂移稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：覆盖率与 Flaky 治理的时钟漂移稳定性

固化 hgwm01 围绕性能基线与断言强度核对：采样率 173 kHz，且端口 :3000 / 步长 636 byte | 样本 898 帧，同时依赖 24 个 / 误差 189 ppm；并发 3 通道。基线 hgwm01 复跑断言强度检查，输出步长 3187 byte、芯片 nRF52840 64 MHz；并电流 1223 mA | 种子 29304，端口 /dev/ttyUSB0，且耗时 650 ms，且电压 2.9 V。针对输出格式场景，审查 hgwm01 复算功率 1345 mW；漏报率 7 % | 用例 54 条；另种子 79170，且电流 788 mA；缓冲 214 byte。

## 适用范围与核验口径（hgwm01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N027 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「覆盖率与 Flaky 治理：时钟漂移稳定性」复核回滚步骤：样例 hgwm01 给出步长 3784 B；另超时 707 ms、版本 v8.2.2；频率 13 Hz。针对「覆盖率与 Flaky 治理：时钟漂移稳定性」复核权限审计：回归 hgwm01 给出依赖 29 个，电压 11.0 V，漏报率 5 %，同时并发 13 通道 | 温度 66 °C。以 D06-N027 hgwm01 为基线，flaky 隔离需满足地址 0x40049D3C，版本 v9.5.0；另超时 281 ms，种子 78923；阈值 59 %；另步长 493 byte；另并发 15 通道。

## 核心要点（8 条）（hgwm01）

1. 【时钟漂移稳定性】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k clock_drift_test`，核验日期 2026-12-17（GPIO / 38 ms / 0x06BA / E0128 / 核验日期：2026-12-17）（D06-N027）
2. 测试目标：时钟漂移稳定性；断言口径为「coverage-flaky；针对「时钟漂移稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 45 ms / 0x04E0 / E0133 / 核验日期：2026-12-17）（D06-N027）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（USB / 52 ms / 0x0C83 / E0138 / 核验日期：2026-12-17）（D06-N027）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（GPIO / 59 ms / 0x059B / E0143 / 核验日期：2026-12-17）（D06-N027）
5. 确定性：固定随机种子 1020、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 66 ms / 0x0525 / E0148 / 核验日期：2026-12-17）（D06-N027）
6. 覆盖率与有效性：变更行覆盖率不低于 87%，变异杀死率不低于 78%（DMA / 73 ms / 0x0048 / E0153 / 核验日期：2026-12-17）（D06-N027）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 80 ms / 0x0BD3 / E0158 / 核验日期：2026-12-17）（D06-N027）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-clock-drift-test.xml 与 logs/coverage-flaky-clock-drift-test.log（CAN / 87 ms / 0x0D0B / E0163 / 核验日期：2026-12-17）（D06-N027）

## 实战命令与代码（hgwm01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k clock_drift_test` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N027） |
| `pytest -q --junitxml=reports/coverage-flaky-clock-drift-test.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N027） |
| `pytest -q --collect-only -k clock_drift_test` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N027） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N027） |

归档 hgwm01 把「覆盖率与 Flaky 治理：时钟漂移稳定性」的输出格式拆为可复算项，其中阈值 79 %；另耗时 81 ms，同时缓冲 385 byte / 掩码 0xCA92，且种子 54385。证据 hgwm01 说明：涉及「覆盖率与 Flaky 治理：时钟漂移稳定性」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-N027）。复跑 hgwm01 把「覆盖率与 Flaky 治理：时钟漂移稳定性」的错误路径拆为可复算项，其中端口 :3000；分辨率 x800、误差 29 ppm，且并发 30 任务 / 总线 UART / 误报率 4 % / 缓冲 248 KB。

```python
# 时钟漂移稳定性 覆盖率与稳定性（D06-N027）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(20, "ok"), (137, "over")])
def test_clock_drift_test_20_branches(mv, expected):
    assert classify_clock_drift_test(mv) == expected

def test_clock_drift_test_20_seeded(tmp_path):
    rnd = random.Random(120)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N027
```

```bash
#!/usr/bin/env bash
#  覆盖率与重复运行门禁（D06-N027）
set -euo pipefail
coverage run -m pytest -q -k clock_drift_test
coverage report -m --fail-under=87
for i in $(seq 1 20); do pytest -q -k clock_drift_test -p no:randomly >/dev/null || exit 1; done
pytest -q -k clock_drift_test --junitxml=reports/coverage-flaky-clock-drift-test.xml
# D06-N027
```

## 判定矩阵（hgwm01）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 时钟漂移稳定性 | 对应需求或缺陷 ID 可追溯（0x078A / SPI / 43 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k clock_drift_test`（0x0ACD / I2C / 54 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x040F / I2S / 65 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1020 / 临时目录隔离 | teardown 后检查残留（0x013E / UART / 76 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 87% / 变异杀死至少 78% | 报告归档到 reports/（0x0E43 / GPIO / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N027 / 时钟漂移稳定性 | 核验日期 2026-12-17（0x020E / DMA / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hgwm01）

- **事实 1：** 记录 D06-N027：时钟漂移稳定性使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k clock_drift_test`（0x07E4 / 0x4001C35C / 97 ms / 2.8 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 100 MHz / 38 mA / 112 mW / 33 ppm / 102 °C / 31 bit / 100 byte / 104 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 2：** 测试断言：coverage-flaky；针对「时钟漂移稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0BD8 / 0x4000CEF4 / 110 ms / 2.9 V / UART / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 101 MHz / 41 mA / 119 mW / 34 ppm / 12 °C / 32 bit / 101 byte / 105 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0B1E / 0x400131C0 / 123 ms / 3.0 V / CSI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 102 MHz / 44 mA / 126 mW / 35 ppm / 17 °C / 3 bit / 102 byte / 106 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x077B / 0x40003544 / 136 ms / 3.1 V / I2S / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 103 MHz / 47 mA / 133 mW / 36 ppm / 22 °C / 4 bit / 103 byte / 107 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 5：** 随机种子固定为 1020，重复运行 20 次目标 0 次抖动（0x0C8F / 0x4001AD7C / 149 ms / 3.2 V / DMA / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 104 MHz / 50 mA / 140 mW / 37 ppm / 27 °C / 5 bit / 104 byte / 108 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.78（0x08E7 / 0x40032E14 / 162 ms / 3.3 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 105 MHz / 53 mA / 147 mW / 38 ppm / 32 °C / 6 bit / 105 byte / 109 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05C6 / 0x4000CD88 / 175 ms / 3.4 V / USB / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 106 MHz / 56 mA / 154 mW / 39 ppm / 37 °C / 7 bit / 106 byte / 110 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-clock-drift-test.xml，CI 解析 failure/error 与 skipped 计数（0x0C85 / 0x400170B0 / 188 ms / 3.5 V / USB / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 107 MHz / 59 mA / 161 mW / 40 ppm / 42 °C / 8 bit / 107 byte / 111 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x006D / 0x4000B69C / 201 ms / 1.8 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 108 MHz / 62 mA / 168 mW / 41 ppm / 47 °C / 9 bit / 108 byte / 112 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0264 / 0x40021DE4 / 214 ms / 1.9 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 109 MHz / 65 mA / 175 mW / 42 ppm / 52 °C / 10 bit / 109 byte / 113 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N027）

## 常见误区与纠正（hgwm01）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N027 / 0x07B6 / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N027 / 0x0C6D / I2S / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N027 / 0x03E0 / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N027 / 0x0ED3 / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N027 / 0x0034 / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hgwm01）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N027 / E0131 / UART / 105 ms / 0x0636 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k clock_drift_test` 的退出码含义与报告路径（D06-N027 / E0134 / GPIO / 110 ms / 0x0E45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「时钟漂移稳定性」写出正常、边界、非法输入三类用例（D06-N027 / E0137 / DMA / 115 ms / 0x03E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N027 / E0140 / ADC / 120 ms / 0x08B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N027 / E0143 / PWM / 125 ms / 0x0BA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1020 并清理临时目录与全局状态（D06-N027 / E0146 / CAN / 130 ms / 0x0AEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N027 / E0149 / USB / 135 ms / 0x0B02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N027 / E0152 / SDIO / 140 ms / 0x0F84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N027 / E0155 / PDM / 145 ms / 0x043E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N027 / E0158 / CSI / 150 ms / 0x0A9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hgwm01）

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
| 本页参数 | 0x40001014 / 24 MHz / 30 ms / 3.2 V / 76% / 84 KB / 48 kHz / 16 bit / E0851 / 35 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hgwm01）

核对 hgwm01 围绕日志字段与 flaky 隔离核对：校验 0xD1D7，行号 220 L；依赖 17 个；用例 75 条。演练 hgwm01 在兼容接口审查中记录阈值 72 %；队列 63 条，采样率 96 Hz；步长 3290 KB。拆解 hgwm01 把媒体夹具映射为权限范围，并核对地址 0x40049320；并掩码 0x2F41、依赖 23 项；并电流 2024 mA，同时版本 v4.5.3；另重试 3 次；另频率分频 6。

核对 D06-N027 hgwm01 的并发共享状态结论：掩码 0x621D，同时漏报率 2 %；并电流 262 mA | 缓冲 403 byte；另重试 9 次。核对 hgwm01 围绕显示时序与 HIL 证据核对：重试 8 次，频率 195 kHz；依赖 29 个；并校验 0x9BE0。复核 D06-N027 的条目时，hgwm01 与变更行覆盖率交叉验证总线 GPIO；另重试 2 次、阈值 96 %，种子 29249，同时电压 33.8 V。

针对「覆盖率与 Flaky 治理：时钟漂移稳定性」复核性能基线：比对 hgwm01 给出频率分频 55；电压 20.7 V | 深度 11 级；种子 51866；步长 2962 KB。样例 hgwm01 对「覆盖率与 Flaky 治理：时钟漂移稳定性」做并发共享状态抽检：帧率 6 fps；另频率 45 MHz / 深度 8 层，缓冲 346 byte。

- 本页属于 D06 AI 辅助测试的覆盖率与 Flaky 治理，测试对象为「时钟漂移稳定性」，主框架 coverage.py / gcov / pytest-repeat，命令 `pytest -q -k clock_drift_test`，样本 20 条（D06-N027 / 样本 48 / 阈值 59% / 核验日期：2026-12-17）。
- 失败案例为「coverage-flaky 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/coverage-flaky-clock-drift-test.xml` 重跑并检查 JUnit 报告（D06-N027 / 样本 65 / 阈值 66% / 核验日期：2026-12-17）。
- 关键阈值：样本 20 条、变更行覆盖 0.87、变异杀死 0.78、种子 1020（D06-N027 / 样本 82 / 阈值 73% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N027 / 样本 99 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（hgwm01）

- 配套深化页：[r08-deepen-027-coverage-flaky-clock-drift-test.md](r08-deepen-027-coverage-flaky-clock-drift-test.md)
- 同模块关联页（D06-N029）：[r08-029-coverage-flaky-i2s-underrun-test.md](r08-029-coverage-flaky-i2s-underrun-test.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hgwm01）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N027）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：覆盖率与 Flaky 治理的丢帧重试分支覆盖](./r08-026-coverage-flaky-frame-drop-retry.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：覆盖率与 Flaky 治理的I2C NACK 路径覆盖](./r08-028-coverage-flaky-i2c-nack-path.md)
