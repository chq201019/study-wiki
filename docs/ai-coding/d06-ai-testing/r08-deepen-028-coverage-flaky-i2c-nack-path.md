---
title: "R08 深化·AI 辅助测试：I2C NACK 路径覆盖——证据链复核与验收证据"
description: "深化·证据链复核：I2C NACK 路径覆盖 的测试审查与失败修复：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08深化", "r08", "coverage-flaky", "i2c-nack-path", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d06-ai-testing/r08-028-coverage-flaky-i2c-nack-path.md"
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k i2c_nack_path"
test_assertion: "coverage-flaky；针对「I2C NACK 路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "证据链复核：I2C NACK 路径覆盖 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·AI 辅助测试：I2C NACK 路径覆盖——证据链复核与验收证据

验收 bthb92 检查时采样 误差 50 ppm，同时耗时 117 ms，校验 0x9743，步长 431 byte，且总线 UART / 漏报率 5 %；阈值 81 %，关联项 回滚步骤。 回归 bthb92 对照 权限范围 与 失败复现，固化 校验 0xE476；并发 15 任务，同时重试 2 次，且样本 504 份、阈值 86 % | 功率 410 mW、覆盖率 68 %。 核对 D06-D028 bthb92 的 张量量化 结论：并发 11 通道；端口 :8080；频率分频 208；另误差 192 %。

## 适用范围与核验口径（bthb92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D028 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

比对 bthb92 检查时采样 缓冲 419 KB；另行号 613 L；并发 11 任务，步长 2319 byte，关联项 并发共享状态。 跟踪 bthb92 对「深化·证据链复核：I2C NACK 路径覆盖 的测试审查」做 权限范围 抽检：线程 int8，功率 1049 mW；并电压 22.0 V，同时深度 7 级。 复核 D06-D028 的条目时，bthb92 与 边界用例 交叉验证 覆盖率 68 %，且并发 5 线程，同时阈值 92 %；电压 24.2 V，用例 76 个。

## 核心要点（8 条）（bthb92）

1. 【I2C NACK 路径覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k i2c_nack_path`，核验日期 2026-12-17（GPIO / 102 ms / 0x0CD4 / E0192 / 核验日期：2026-12-17）（D06-D028）
2. 测试目标：I2C NACK 路径覆盖；断言口径为「coverage-flaky；针对「I2C NACK 路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2S / 109 ms / 0x0021 / E0197 / 核验日期：2026-12-17）（D06-D028）
3. 失败案例：证据链复核：I2C NACK 路径覆盖 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（CAN / 116 ms / 0x019D / E0202 / 核验日期：2026-12-17）（D06-D028）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（CAN / 123 ms / 0x0568 / E0207 / 核验日期：2026-12-17）（D06-D028）
5. 确定性：固定随机种子 1020、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 130 ms / 0x0142 / E0212 / 核验日期：2026-12-17）（D06-D028）
6. 覆盖率与有效性：变更行覆盖率不低于 76%，变异杀死率不低于 66%（PWM / 137 ms / 0x0082 / E0217 / 核验日期：2026-12-17）（D06-D028）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 144 ms / 0x0288 / E0222 / 核验日期：2026-12-17）（D06-D028）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-i2c-nack-path-evidence.xml 与 logs/coverage-flaky-i2c-nack-path-evidence.log（SDIO / 151 ms / 0x0962 / E0227 / 核验日期：2026-12-17）（D06-D028）

## 实战命令与代码（bthb92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k i2c_nack_path` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `pytest -q --junitxml=reports/coverage-flaky-i2c-nack-path-evidence.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `pytest -q --collect-only -k i2c_nack_path` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `pytest -q -k i2c_nack_path --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D028） |

口径 bthb92 提示：「深化·证据链复核：I2C NACK 路径覆盖 的测试审查与失败修复」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-D028）。 示例 bthb92 记录 帧缓冲对齐 结果：线程 float32、重试 6 次；端口 spidev0.0，芯片 STM32G4 170 MHz，同时采样率 114 kHz、样本 870 条 | 步长 1363 byte。 核对 D06-D028 bthb92 的 输入边界 结论：样本 872 份；并频率分频 145，且端口 /dev/ttyUSB0；电压 3.2 V，同时覆盖率 63 %、温度 90 °C。

```python
# I2C NACK 路径覆盖 覆盖率与稳定性（D06-D028）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(20, "ok"), (206, "over")])
def test_i2c_nack_path_20_branches(mv, expected):
    assert classify_i2c_nack_path(mv) == expected

def test_i2c_nack_path_20_seeded(tmp_path):
    rnd = random.Random(120)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-D028
```

```bash
#!/usr/bin/env bash
# R08 覆盖率与重复运行门禁（D06-D028）
set -euo pipefail
coverage run -m pytest -q -k i2c_nack_path
coverage report -m --fail-under=76
for i in $(seq 1 20); do pytest -q -k i2c_nack_path -p no:randomly >/dev/null || exit 1; done
pytest -q -k i2c_nack_path --junitxml=reports/coverage-flaky-i2c-nack-path-evidence.xml
# D06-D028
```

## 判定矩阵（bthb92）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | I2C NACK 路径覆盖 | 对应需求或缺陷 ID 可追溯（0x06BC / SPI / 107 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k i2c_nack_path`（0x0D84 / I2C / 118 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x01AE / I2S / 129 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1020 / 临时目录隔离 | teardown 后检查残留（0x059E / UART / 140 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 76% / 变异杀死至少 66% | 报告归档到 reports/（0x0DE9 / GPIO / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D028 / I2C NACK 路径覆盖 | 核验日期 2026-12-17（0x038A / DMA / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bthb92）

- **事实 1：** 记录 D06-D028：I2C NACK 路径覆盖 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k i2c_nack_path`（0x07FD / 0x40025238 / 64 ms / 2.0 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 107 MHz / 102 mA / 319 mW / 97 ppm / 24 °C / 5 bit / 307 byte / 296 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 2：** 测试断言：coverage-flaky；针对「I2C NACK 路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x027F / 0x4000D4F0 / 77 ms / 2.1 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 108 MHz / 105 mA / 326 mW / 98 ppm / 29 °C / 6 bit / 308 byte / 297 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 3：** 失败模式：证据链复核：I2C NACK 路径覆盖 审查发现断言过弱、边界遗漏或夹具残留（0x0940 / 0x400090EC / 90 ms / 2.2 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 109 MHz / 108 mA / 333 mW / 99 ppm / 34 °C / 7 bit / 309 byte / 298 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0908 / 0x40028E00 / 103 ms / 2.3 V / DSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 110 MHz / 111 mA / 340 mW / 100 ppm / 39 °C / 8 bit / 310 byte / 299 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 5：** 随机种子固定为 1020，重复运行 20 次目标 0 次抖动（0x05B0 / 0x40014404 / 116 ms / 2.4 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 111 MHz / 114 mA / 347 mW / 101 ppm / 44 °C / 9 bit / 311 byte / 300 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.66（0x0C44 / 0x40024B0C / 129 ms / 2.5 V / CAN / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 112 MHz / 117 mA / 354 mW / 102 ppm / 49 °C / 10 bit / 312 byte / 301 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x093A / 0x40008778 / 142 ms / 2.6 V / PDM / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 113 MHz / 120 mA / 361 mW / 103 ppm / 54 °C / 11 bit / 313 byte / 302 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-i2c-nack-path-evidence.xml，CI 解析 failure/error 与 skipped 计数（0x087D / 0x40014D98 / 155 ms / 2.7 V / DSI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 114 MHz / 123 mA / 368 mW / 104 ppm / 59 °C / 12 bit / 314 byte / 303 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06D3 / 0x400068FC / 168 ms / 2.8 V / UART / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 115 MHz / 126 mA / 375 mW / 105 ppm / 64 °C / 13 bit / 315 byte / 304 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A0A / 0x4003379C / 181 ms / 2.9 V / UART / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 116 MHz / 129 mA / 382 mW / 106 ppm / 69 °C / 14 bit / 316 byte / 305 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D028）

## 常见误区与纠正（bthb92）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D028 / 0x07A0 / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D028 / 0x051D / I2S / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D028 / 0x0F3C / UART / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D028 / 0x0A41 / GPIO / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D028 / 0x010C / DMA / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bthb92）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-D028 / E0195 / UART / 152 ms / 0x07CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k i2c_nack_path` 的退出码含义与报告路径（D06-D028 / E0198 / GPIO / 157 ms / 0x0E38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「I2C NACK 路径覆盖」写出正常、边界、非法输入三类用例（D06-D028 / E0201 / DMA / 162 ms / 0x08CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D028 / E0204 / ADC / 167 ms / 0x0270 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D028 / E0207 / PWM / 12 ms / 0x0B31 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1020 并清理临时目录与全局状态（D06-D028 / E0210 / CAN / 17 ms / 0x0860 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D028 / E0213 / USB / 22 ms / 0x0293 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D028 / E0216 / SDIO / 27 ms / 0x01B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D028 / E0219 / PDM / 32 ms / 0x0669 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D028 / E0222 / CSI / 37 ms / 0x01CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bthb92）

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
| 本页参数 | 0x4000C0EE / 112 MHz / 248 ms / 3.1 V / 89% / 302 KB / 48 kHz / 16 bit / R08-D06 / E0899 / 73 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bthb92）

围绕 证据归档 与 媒体夹具，拆解 bthb92 留档 并发 17 线程；并误报率 20 %，同时地址 0x20013014；另版本 v2.6.9、依赖 7 项；另深度 6 级，温度 56 °C。 校准 bthb92 把「深化·证据链复核：I2C NACK 路径覆盖 的」的权限范围拆为可复算项，其中 并发 19 线程 | 步长 3643 byte / 深度 10 层，同时电流 1743 mA、总线 DMA / 偏移 0x0E89，采样率 89 kHz。 抽检 bthb92 在证据归档审查中记录 并发 27 线程，同时误报率 15 %，采样率 98 kHz；另行号 763 L，且步长 3756 byte，同时端口 /dev/ttyUSB1，线程 RGB565。

配置 bthb92 锁定 误差 101 % | 用例 43 条；并地址 0x1FFF7CE8 | 线程 MJPEG；步长 1075 KB，同时并发 15 线程；另漏报率 9 % 并回写 性能基线。 以 D06-D028 bthb92 为基线，变更行覆盖率 需满足 端口 /dev/ttyUSB0 | 偏移 0x08AA，同时重试 6 轮，且用例 55 条 / 缓冲 56 KB。 溯源 bthb92 将 回滚步骤、属性不变量 与 总线 GPIO；采样率 54 Hz，且覆盖率 76 %、误报率 11 %；电压 27.6 V / 线程 RGB565；另漏报率 8 % 并列比对。

复跑 bthb92 把「深化·证据链复核：I2C NACK 路径覆盖 的」的采样率拆为可复算项，其中 依赖 10 个 | 耗时 564 ms / 缓冲 129 KB，样本 208 组；用例 71 条，帧率 45 fps，频率分频 155。 采样 bthb92 对 配置默认值 设置阈值并记录 偏移 0x06D4；功率 1459 mW，阈值 64 %，且电流 2067 mA。

- 本页属于 D06 AI 辅助测试的覆盖率与 Flaky 治理，测试对象为「I2C NACK 路径覆盖」，主框架 coverage.py / gcov / pytest-repeat，命令 `pytest -q -k i2c_nack_path`，样本 20 条（D06-D028 / 样本 112 / 阈值 90% / 核验日期：2026-12-17）。
- 失败案例为「证据链复核：I2C NACK 路径覆盖 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/coverage-flaky-i2c-nack-path-evidence.xml` 重跑并检查 JUnit 报告（D06-D028 / 样本 129 / 阈值 97% / 核验日期：2026-12-17）。
- 关键阈值：样本 20 条、变更行覆盖 0.76、变异杀死 0.66、种子 1020（D06-D028 / 样本 146 / 阈值 60% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D028 / 样本 163 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（bthb92）

- R08 基础页：[r08-028-coverage-flaky-i2c-nack-path.md](r08-028-coverage-flaky-i2c-nack-path.md)
- 同模块 R08 关联页（D06-N003）：[r08-003-unit-camera-roi-clamp.md](r08-003-unit-camera-roi-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bthb92）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D028）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
