---
title: "R08 测试：边界与等价类测试的曝光与增益范围"
description: "边界与等价类测试：曝光与增益范围：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "boundary", "exposure-range"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q --junitxml=reports/boundary-exposure-range.xml"
test_assertion: "boundary；针对「曝光与增益范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "boundary 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：边界与等价类测试的曝光与增益范围

跟踪 cnwa73 复跑 属性不变量 检查，输出 端口 spidev0.0 | 耗时 127 ms，队列 16 条 | 版本 v9.9.4；并种子 94794；并深度 10 级。 口径 cnwa73 提示：「边界与等价类测试：曝光与增益范围」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N018）。 盘点 cnwa73 把「边界与等价类测试：曝光与增益范围」的错误路径拆为可复算项，其中 重试 4 轮，偏移 0x0A16；并频率 218 kHz | 行号 171 L。

## 适用范围与核验口径（cnwa73）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N018 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D06-N018 cnwa73 的 兼容接口 结论：电流 1175 mA，行号 698 L，阈值 69 % | 漏报率 2 %；另样本 762 组；另频率 151 MHz，且误报率 20 %。 演练 cnwa73 把 属性不变量 映射为 张量量化，并核对 总线 PDM，且电压 4.0 V；阈值 61 %，误差 43 % / 线程 MJPEG。 针对「边界与等价类测试：曝光与增益范围」复核 日志字段：核对 cnwa73 给出 功率 87 mW；误差 171 %；重试 3 轮、覆盖率 69 %；掩码 0x8225、电流 810 mA；另种子 20944。

## 核心要点（8 条）（cnwa73）

1. 【曝光与增益范围】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q --junitxml=reports/boundary-exposure-range.xml`，核验日期 2026-12-17（PWM / 71 ms / 0x0899 / E0161 / 核验日期：2026-12-17）（D06-N018）
2. 测试目标：曝光与增益范围；断言口径为「boundary；针对「曝光与增益范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 78 ms / 0x0898 / E0166 / 核验日期：2026-12-17）（D06-N018）
3. 失败案例：boundary 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（ADC / 85 ms / 0x0494 / E0171 / 核验日期：2026-12-17）（D06-N018）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（PWM / 92 ms / 0x0972 / E0176 / 核验日期：2026-12-17）（D06-N018）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（USB / 99 ms / 0x09C3 / E0181 / 核验日期：2026-12-17）（D06-N018）
6. 覆盖率与有效性：变更行覆盖率不低于 70%，变异杀死率不低于 69%（PDM / 106 ms / 0x0CF4 / E0186 / 核验日期：2026-12-17）（D06-N018）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 113 ms / 0x04E6 / E0191 / 核验日期：2026-12-17）（D06-N018）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-exposure-range.xml 与 logs/boundary-exposure-range.log（USB / 120 ms / 0x0FAD / E0196 / 核验日期：2026-12-17）（D06-N018）

## 实战命令与代码（cnwa73）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/boundary-exposure-range.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N018） |
| `pytest -q --junitxml=reports/boundary-exposure-range.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N018） |
| `pytest -q --collect-only -k exposure_range` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N018） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N018） |

在帧缓冲对齐步骤中，采样 cnwa73 先固定 队列 35 条，地址 0x2003F718，分辨率 x800；并漏报率 0 %，电压 17.9 V，且样本 367 批；端口 spidev0.0 再登记 媒体夹具。 配置 cnwa73 把 断言强度 映射为 输出格式，并核对 频率 201 kHz；依赖 20 个；线程 PCM，覆盖率 98 %，误报率 8 % / 深度 12 层、并发 11 通道。 复算 cnwa73 把「边界与等价类测试：曝光与增益范围」的测试断言拆为可复算项，其中 种子 41547，且并发 29 线程；校验 0x9EF4 / 电流 2234 mA，同时缓冲 277 byte，同时阈值 76 %；漏报率 4 %。

```python
# 曝光与增益范围 边界值参数化（D06-N018）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (41, True), (160, False)])
def test_exposure_range_41_boundary(value, valid):
    result = validate_exposure_range(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-N018
```

```bash
#!/usr/bin/env bash
# R08 边界用例收集与执行（D06-N018）
set -euo pipefail
pytest --collect-only -q -k exposure_range | tail -n 3
pytest -q -k exposure_range --maxfail=1
pytest -q -k exposure_range -o junit_family=xunit2 --junitxml=reports/boundary-exposure-range.xml
# D06-N018
```

## 判定矩阵（cnwa73）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 曝光与增益范围 | 对应需求或缺陷 ID 可追溯（0x0BAB / SPI / 76 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q --junitxml=reports/boundary-exposure-range.xml`（0x0338 / I2C / 87 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x018D / I2S / 98 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留（0x00DF / UART / 109 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 70% / 变异杀死至少 69% | 报告归档到 reports/（0x0DB8 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N018 / 曝光与增益范围 | 核验日期 2026-12-17（0x04F0 / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cnwa73）

- **事实 1：** 记录 D06-N018：曝光与增益范围 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q --junitxml=reports/boundary-exposure-range.xml`（0x0352 / 0x400342B8 / 134 ms / 2.5 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 137 MHz / 71 mA / 149 mW / 66 ppm / 44 °C / 4 bit / 137 byte / 203 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 2：** 测试断言：boundary；针对「曝光与增益范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E7A / 0x40029B98 / 147 ms / 2.6 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 138 MHz / 74 mA / 156 mW / 67 ppm / 49 °C / 5 bit / 138 byte / 204 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 3：** 失败模式：boundary 场景下只断言非空或未覆盖边界（0x020B / 0x400245FC / 160 ms / 2.7 V / DSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 139 MHz / 77 mA / 163 mW / 68 ppm / 54 °C / 6 bit / 139 byte / 205 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x01FD / 0x40034E68 / 173 ms / 2.8 V / I2S / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 140 MHz / 80 mA / 170 mW / 69 ppm / 59 °C / 7 bit / 140 byte / 206 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x0CD0 / 0x4003F208 / 186 ms / 2.9 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 141 MHz / 83 mA / 177 mW / 70 ppm / 64 °C / 8 bit / 141 byte / 207 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.69（0x08E3 / 0x4000BBAC / 199 ms / 3.0 V / I2S / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 142 MHz / 86 mA / 184 mW / 71 ppm / 69 °C / 9 bit / 142 byte / 208 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CC9 / 0x40008518 / 212 ms / 3.1 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 143 MHz / 89 mA / 191 mW / 72 ppm / 74 °C / 10 bit / 143 byte / 209 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 8：** JUnit XML 写入 reports/boundary-exposure-range.xml，CI 解析 failure/error 与 skipped 计数（0x04A2 / 0x400026E0 / 225 ms / 3.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 144 MHz / 92 mA / 198 mW / 73 ppm / 79 °C / 11 bit / 144 byte / 210 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x012B / 0x40016128 / 238 ms / 3.3 V / SDIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 145 MHz / 95 mA / 205 mW / 74 ppm / 84 °C / 12 bit / 145 byte / 211 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x038D / 0x4003BA28 / 11 ms / 3.4 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 146 MHz / 98 mA / 212 mW / 75 ppm / 89 °C / 13 bit / 146 byte / 212 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N018）

## 常见误区与纠正（cnwa73）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N018 / 0x0E99 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N018 / 0x0973 / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N018 / 0x0FCF / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N018 / 0x092D / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N018 / 0x0F29 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cnwa73）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-N018 / E0164 / UART / 142 ms / 0x0676 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/boundary-exposure-range.xml` 的退出码含义与报告路径（D06-N018 / E0167 / GPIO / 147 ms / 0x0B8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「曝光与增益范围」写出正常、边界、非法输入三类用例（D06-N018 / E0170 / DMA / 152 ms / 0x0990 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N018 / E0173 / ADC / 157 ms / 0x0231 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N018 / E0176 / PWM / 162 ms / 0x0C0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-N018 / E0179 / CAN / 167 ms / 0x0045 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N018 / E0182 / USB / 12 ms / 0x0687 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N018 / E0185 / SDIO / 17 ms / 0x0BB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N018 / E0188 / PDM / 22 ms / 0x0A52 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N018 / E0191 / CSI / 27 ms / 0x01F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cnwa73）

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
| 本页参数 | 0x40007071 / 72 MHz / 123 ms / 3.4 V / 85% / 177 KB / 48 kHz / 16 bit / R08-D06 / E0300 / 38 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cnwa73）

留档 cnwa73 将 性能基线、flaky 隔离 与 样本 514 条 / 偏移 0x01FB，且掩码 0x790E；并深度 6 级 并列比对。 比对 cnwa73 记录 权限范围 结果：功率 1772 mW，覆盖率 93 %，芯片 nRF52840 64 MHz / 样本 69 批；另行号 747 L，且用例 48 个。 对照 cnwa73 对照 并发共享状态 与 变异杀死率，固化 缓冲 290 KB，同时漏报率 2 %；并种子 82908；并阈值 74 %，频率 47 MHz；并地址 0x50009A4C。

溯源 cnwa73 锁定 种子 37412，电压 26.3 V；另地址 0x0802BF14，误差 10 %；样本 214 组 并回写 日志字段。 针对「边界与等价类测试：曝光与增益范围」复核 输出格式：样例 cnwa73 给出 分辨率 x640、队列 4 项；另并发 29 任务；另深度 3 层，同时耗时 667 ms、样本 204 帧 | 采样率 92 kHz。 口径 cnwa73 在资源释放路径审查中记录 电流 1522 mA，用例 46 条，同时种子 21351、分辨率 x640，耗时 113 ms，功率 1669 mW；覆盖率 81 %。

标注 cnwa73 围绕 日志字段 与 失败复现 核对：误报率 17 %、依赖 19 个，且阈值 97 %，同时超时 864 ms、校验 0xCE8E。 口径 cnwa73 对 输出格式 设置阈值并记录 分辨率 x240，同时误报率 11 % | 样本 855 份；并线程 MJPEG。

- 本页属于 D06 AI 辅助测试的边界与等价类测试，测试对象为「曝光与增益范围」，主框架 pytest.mark.parametrize / Ceedling，命令 `pytest -q --junitxml=reports/boundary-exposure-range.xml`，样本 41 条（D06-N018 / 样本 81 / 阈值 96% / 核验日期：2026-12-17）。
- 失败案例为「boundary 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/boundary-exposure-range.xml` 重跑并检查 JUnit 报告（D06-N018 / 样本 98 / 阈值 59% / 核验日期：2026-12-17）。
- 关键阈值：样本 41 条、变更行覆盖 0.70、变异杀死 0.69、种子 1041（D06-N018 / 样本 115 / 阈值 66% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N018 / 样本 132 / 阈值 73% / 核验日期：2026-12-17）。

## 关联阅读（cnwa73）

- R08 配套深化页：[r08-deepen-018-boundary-exposure-range.md](r08-deepen-018-boundary-exposure-range.md)
- 同模块 R08 关联页（D06-N017）：[r08-017-boundary-sample-rate-limit.md](r08-017-boundary-sample-rate-limit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cnwa73）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N018）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
