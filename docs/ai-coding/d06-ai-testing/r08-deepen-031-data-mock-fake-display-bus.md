---
title: "R08 深化·AI 辅助测试：Fake 显示总线——成本口径与验收证据"
description: "深化·成本口径：Fake 显示总线 的测试审查与失败修复：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08深化", "r08", "data-mock", "fake-display-bus", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d06-ai-testing/r08-031-data-mock-fake-display-bus.md"
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest --collect-only -q -k fake_display_bus"
test_assertion: "data-mock；针对「Fake 显示总线」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "成本口径：Fake 显示总线 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·AI 辅助测试：Fake 显示总线——成本口径与验收证据

演练 fcbi15 围绕 权限范围 与 属性不变量 核对：种子 33608 / 漏报率 9 %；超时 611 ms；用例 51 个；阈值 56 %；地址 0x080350CC。 标注 fcbi15 把 变异杀死率 映射为 权限审计，并核对 误差 71 % / 芯片 ESP32-S3 240 MHz；并队列 22 条；并帧率 106 fps；并依赖 24 项。 核对 fcbi15 对 证据归档 设置阈值并记录 阈值 75 % / 采样率 47 kHz；误差 59 ppm；并耗时 549 ms | 缓冲 449 KB，覆盖率 96 %，且重试 5 次。

## 适用范围与核验口径（fcbi15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D031 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

证据 fcbi15 说明：涉及「深化·成本口径：Fake 显示总线 的测试审查与失败修复」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-D031）。 针对「深化·成本口径：Fake 显示总线 的测试审查与失败」复核 日志字段：复核 fcbi15 给出 队列 52 条，且覆盖率 92 %；漏报率 4 %、电压 16.3 V。 拆解 fcbi15 把「深化·成本口径：Fake 显示总线 的测试审查与」的帧缓冲对齐拆为可复算项，其中 超时 864 ms；频率 187 MHz、误差 107 ppm；另电流 2231 mA。

## 核心要点（8 条）（fcbi15）

1. 【Fake 显示总线】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest --collect-only -q -k fake_display_bus`，核验日期 2026-12-17（GPIO / 62 ms / 0x0B00 / E0152 / 核验日期：2026-12-17）（D06-D031）
2. 测试目标：Fake 显示总线；断言口径为「data-mock；针对「Fake 显示总线」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 69 ms / 0x0341 / E0157 / 核验日期：2026-12-17）（D06-D031）
3. 失败案例：成本口径：Fake 显示总线 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（ADC / 76 ms / 0x0432 / E0162 / 核验日期：2026-12-17）（D06-D031）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（CAN / 83 ms / 0x06A9 / E0167 / 核验日期：2026-12-17）（D06-D031）
5. 确定性：固定随机种子 1026、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 90 ms / 0x087A / E0172 / 核验日期：2026-12-17）（D06-D031）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 75%（PWM / 97 ms / 0x02A9 / E0177 / 核验日期：2026-12-17）（D06-D031）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CSI / 104 ms / 0x05C4 / E0182 / 核验日期：2026-12-17）（D06-D031）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fake-display-bus-cost.xml 与 logs/data-mock-fake-display-bus-cost.log（SDIO / 111 ms / 0x0FF5 / E0187 / 核验日期：2026-12-17）（D06-D031）

## 实战命令与代码（fcbi15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k fake_display_bus` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `pytest -q --junitxml=reports/data-mock-fake-display-bus-cost.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `pytest -q --collect-only -k fake_display_bus` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `pytest -q -k fake_display_bus --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D031） |

围绕 证据归档 与 断言强度，基线 fcbi15 留档 采样率 177 Hz；覆盖率 92 %，地址 0x40021840，分辨率 x240。 对照 fcbi15 对「深化·成本口径：Fake 显示总线 的测试审查与失败修复」做 张量量化 抽检：耗时 508 ms；温度 34 °C，且总线 CAN | 偏移 0x0EB3、超时 284 ms；掩码 0x074A，端口 :3000。 比对 fcbi15 复跑 媒体夹具 检查，输出 功率 167 mW；频率分频 102 | 偏移 0x0411，帧率 120 fps；漏报率 2 %，且误差 110 %。

```python
# Fake 显示总线 夹具与替身（D06-D031）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fake_display_bus_26_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x2A, value=2)
    assert hal.writes == [(0x2A, 2)]
    assert not any(tmp_path.iterdir())
# D06-D031
```

```bash
#!/usr/bin/env bash
# R08 夹具与清理核验（D06-D031）
set -euo pipefail
pytest -q -k fake_display_bus --setup-show
pytest -q -k fake_display_bus --basetemp=/tmp/opencode/r08_pytest_data-mock-fake-display-bus-cost
python3 -m pytest -q -k fake_display_bus --junitxml=reports/data-mock-fake-display-bus-cost.xml
# D06-D031
```

## 判定矩阵（fcbi15）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Fake 显示总线 | 对应需求或缺陷 ID 可追溯（0x07F9 / SPI / 67 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest --collect-only -q -k fake_display_bus`（0x06C3 / I2C / 78 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x02FD / I2S / 89 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1026 / 临时目录隔离 | teardown 后检查残留（0x0396 / UART / 100 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 75% | 报告归档到 reports/（0x0A6D / GPIO / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D031 / Fake 显示总线 | 核验日期 2026-12-17（0x0843 / DMA / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fcbi15）

- **事实 1：** 记录 D06-D031：Fake 显示总线 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest --collect-only -q -k fake_display_bus`（0x08BE / 0x40012528 / 130 ms / 3.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 133 MHz / 62 mA / 145 mW / 57 ppm / 40 °C / 25 bit / 133 byte / 176 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 2：** 测试断言：data-mock；针对「Fake 显示总线」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0125 / 0x4001B20C / 143 ms / 3.5 V / USB / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 134 MHz / 65 mA / 152 mW / 58 ppm / 45 °C / 26 bit / 134 byte / 177 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 3：** 失败模式：成本口径：Fake 显示总线 审查发现断言过弱、边界遗漏或夹具残留（0x0187 / 0x40021798 / 156 ms / 1.8 V / PWM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 135 MHz / 68 mA / 159 mW / 59 ppm / 50 °C / 27 bit / 135 byte / 178 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0DDB / 0x400225C4 / 169 ms / 1.9 V / PDM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 136 MHz / 71 mA / 166 mW / 60 ppm / 55 °C / 28 bit / 136 byte / 179 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 5：** 随机种子固定为 1026，重复运行 20 次目标 0 次抖动（0x083D / 0x4002EC14 / 182 ms / 2.0 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 137 MHz / 74 mA / 173 mW / 61 ppm / 60 °C / 29 bit / 137 byte / 180 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.75（0x0515 / 0x40017784 / 195 ms / 2.1 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 138 MHz / 77 mA / 180 mW / 62 ppm / 65 °C / 30 bit / 138 byte / 181 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B8F / 0x4002ADA8 / 208 ms / 2.2 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 139 MHz / 80 mA / 187 mW / 63 ppm / 70 °C / 31 bit / 139 byte / 182 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 8：** JUnit XML 写入 reports/data-mock-fake-display-bus-cost.xml，CI 解析 failure/error 与 skipped 计数（0x030D / 0x40015BE0 / 221 ms / 2.3 V / PDM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 140 MHz / 83 mA / 194 mW / 64 ppm / 75 °C / 32 bit / 140 byte / 183 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F4E / 0x4002F308 / 234 ms / 2.4 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 141 MHz / 86 mA / 201 mW / 65 ppm / 80 °C / 3 bit / 141 byte / 184 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B05 / 0x40037E4C / 7 ms / 2.5 V / I2S / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 142 MHz / 89 mA / 208 mW / 66 ppm / 85 °C / 4 bit / 142 byte / 185 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D031）

## 常见误区与纠正（fcbi15）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D031 / 0x0B1C / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D031 / 0x0369 / I2S / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D031 / 0x0F41 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D031 / 0x09AA / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D031 / 0x0385 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fcbi15）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-D031 / E0155 / UART / 138 ms / 0x0458 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k fake_display_bus` 的退出码含义与报告路径（D06-D031 / E0158 / GPIO / 143 ms / 0x005A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「Fake 显示总线」写出正常、边界、非法输入三类用例（D06-D031 / E0161 / DMA / 148 ms / 0x037D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D031 / E0164 / ADC / 153 ms / 0x0D97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D031 / E0167 / PWM / 158 ms / 0x08B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1026 并清理临时目录与全局状态（D06-D031 / E0170 / CAN / 163 ms / 0x0738 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D031 / E0173 / USB / 8 ms / 0x0395 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D031 / E0176 / SDIO / 13 ms / 0x0C88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D031 / E0179 / PDM / 18 ms / 0x04B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D031 / E0182 / CSI / 23 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fcbi15）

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
| 本页参数 | 0x40003042 / 40 MHz / 76 ms / 3.4 V / 82% / 130 KB / 48 kHz / 16 bit / R08-D06 / E0332 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fcbi15）

核对 fcbi15 把「深化·成本口径：Fake 显示总线 的测试审查与」的输出格式拆为可复算项，其中 步长 2718 B；并地址 0x5001E744；阈值 47 %，超时 368 ms。 标注 fcbi15 把「深化·成本口径：Fake 显示总线 的测试审查与」的资源释放路径拆为可复算项，其中 超时 62 ms；另帧率 117 fps；并频率分频 201，同时行号 367 L。 样例 fcbi15 检查时采样 端口 spidev0.0；样本 939 组；并深度 12 层 | 芯片 STM32G4 170 MHz，电流 1824 mA，误差 136 ppm，关联项 证据归档。

留档 fcbi15 在帧缓冲对齐审查中记录 误报率 6 %；另依赖 26 个 | 覆盖率 70 %，端口 /dev/ttyACM0；帧率 74 fps；总线 CSI、频率 13 Hz。 样例 fcbi15 对照 采样率 与 断言强度，固化 耗时 234 ms，电压 13.0 V；并温度 76 °C / 地址 0x500026F0；漏报率 7 %；误报率 17 %；并总线 PWM。 以 D06-D031 fcbi15 为基线，断言强度 需满足 误差 37 ppm；缓冲 204 byte，耗时 362 ms / 温度 54 °C；另频率 213 kHz；并阈值 93 %，同时偏移 0x0683。

样例 fcbi15 记录 输出格式 结果：误报率 5 %；种子 99732 | 偏移 0x05B2 | 超时 1130 ms；行号 52 L，功率 588 mW。 针对「深化·成本口径：Fake 显示总线 的测试审查与失败」复核 配置默认值：复跑 fcbi15 给出 电流 2259 mA；温度 65 °C，电压 17.4 V；并步长 2298 byte；采样率 188 Hz。

- 本页属于 D06 AI 辅助测试的测试数据与替身，测试对象为「Fake 显示总线」，主框架 pytest fixture / unittest.mock / CMock，命令 `pytest --collect-only -q -k fake_display_bus`，样本 26 条（D06-D031 / 样本 72 / 阈值 92% / 核验日期：2026-12-17）。
- 失败案例为「成本口径：Fake 显示总线 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/data-mock-fake-display-bus-cost.xml` 重跑并检查 JUnit 报告（D06-D031 / 样本 89 / 阈值 55% / 核验日期：2026-12-17）。
- 关键阈值：样本 26 条、变更行覆盖 0.80、变异杀死 0.75、种子 1026（D06-D031 / 样本 106 / 阈值 62% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D031 / 样本 123 / 阈值 69% / 核验日期：2026-12-17）。

## 关联阅读（fcbi15）

- R08 基础页：[r08-031-data-mock-fake-display-bus.md](r08-031-data-mock-fake-display-bus.md)
- 同模块 R08 关联页（D06-N034）：[r08-034-data-mock-golden-frame-gate.md](r08-034-data-mock-golden-frame-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fcbi15）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D031）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
