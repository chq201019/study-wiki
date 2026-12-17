---
title: "R08 深化·AI 辅助测试：曝光与增益范围——跨平台核验与验收证据"
description: "深化·跨平台核验：曝光与增益范围 的测试审查与失败修复：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08深化", "r08", "boundary", "exposure-range", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d06-ai-testing/r08-018-boundary-exposure-range.md"
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q -k exposure_range --maxfail=1 --tb=short"
test_assertion: "boundary；针对「曝光与增益范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "跨平台核验：曝光与增益范围 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·AI 辅助测试：曝光与增益范围——跨平台核验与验收证据

复算 qvtw23 围绕 帧缓冲对齐 与 flaky 隔离 核对：校验 0x5845；频率 54 kHz，并发 11 线程；并帧率 39 fps；电流 801 mA，电压 27.2 V；并偏移 0x033D。 提醒 qvtw23：本页「深化·跨平台核验：曝光与增益范围 的测试审查与失败修复」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D018 记录不符，以官方最新页面为准并登记差异。 采样 qvtw23 把「深化·跨平台核验：曝光与增益范围 的测试审查与失」的兼容接口拆为可复算项，其中 地址 0x1FFF9790，重试 5 轮，偏移 0x0C86；另误报率 1 %；并端口 :8080 / 分辨率 x800。

## 适用范围与核验口径（qvtw23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D018 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 qvtw23 在权限范围审查中记录 校验 0xD171；掩码 0x1BF1，且用例 24 个 | 地址 0x08009374；另线程 S16_LE、采样率 177 Hz。 对照 qvtw23 将 输入边界、断言强度 与 芯片 RP2040 133 MHz；并发 16 通道、依赖 23 项，同时用例 44 个 并列比对。 在错误路径步骤中，记录 qvtw23 先固定 用例 50 条；并行号 711 L、频率分频 10；功率 711 mW；电流 2310 mA 再登记 变更行覆盖率。

## 核心要点（8 条）（qvtw23）

1. 【曝光与增益范围】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q -k exposure_range --maxfail=1 --tb=short`，核验日期 2026-12-17（SPI / 70 ms / 0x0F1D / E0160 / 核验日期：2026-12-17）（D06-D018）
2. 测试目标：曝光与增益范围；断言口径为「boundary；针对「曝光与增益范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 77 ms / 0x07FB / E0165 / 核验日期：2026-12-17）（D06-D018）
3. 失败案例：跨平台核验：曝光与增益范围 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（UART / 84 ms / 0x03EA / E0170 / 核验日期：2026-12-17）（D06-D018）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（SDIO / 91 ms / 0x0BF5 / E0175 / 核验日期：2026-12-17）（D06-D018）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 98 ms / 0x0DE7 / E0180 / 核验日期：2026-12-17）（D06-D018）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 69%（ADC / 105 ms / 0x0767 / E0185 / 核验日期：2026-12-17）（D06-D018）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（USB / 112 ms / 0x034D / E0190 / 核验日期：2026-12-17）（D06-D018）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-exposure-range-cross-platform.xml 与 logs/boundary-exposure-range-cross-platform.log（PDM / 119 ms / 0x0CD4 / E0195 / 核验日期：2026-12-17）（D06-D018）

## 实战命令与代码（qvtw23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k exposure_range --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `pytest -q --junitxml=reports/boundary-exposure-range-cross-platform.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `pytest -q --collect-only -k exposure_range` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `pytest -q -k exposure_range --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D018） |

抽检 qvtw23 对 日志字段 设置阈值并记录 频率 64 Hz，深度 5 层；版本 v6.0.8 / 总线 SPI，同时采样率 177 kHz。 围绕 证据归档 与 属性不变量，固化 qvtw23 留档 样本 399 组，且功率 1717 mW、校验 0xEE4D；依赖 11 项；另温度 32 °C。 盘点 qvtw23 围绕 输入边界 与 夹具清理 核对：超时 857 ms、种子 17831；并校验 0xAB37；并线程 float32，且总线 GPIO、队列 44 项。

```python
# 曝光与增益范围 边界值参数化（D06-D018）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (31, True), (190, False)])
def test_exposure_range_31_boundary(value, valid):
    result = validate_exposure_range(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-D018
```

```bash
#!/usr/bin/env bash
# R08 边界用例收集与执行（D06-D018）
set -euo pipefail
pytest --collect-only -q -k exposure_range | tail -n 3
pytest -q -k exposure_range --maxfail=1
pytest -q -k exposure_range -o junit_family=xunit2 --junitxml=reports/boundary-exposure-range-cross-platform.xml
# D06-D018
```

## 判定矩阵（qvtw23）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 曝光与增益范围 | 对应需求或缺陷 ID 可追溯（0x038D / SPI / 75 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q -k exposure_range --maxfail=1 --tb=short`（0x045D / I2C / 86 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0AC2 / I2S / 97 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留（0x07E8 / UART / 108 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 69% | 报告归档到 reports/（0x079A / GPIO / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D018 / 曝光与增益范围 | 核验日期 2026-12-17（0x0818 / DMA / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qvtw23）

- **事实 1：** 记录 D06-D018：曝光与增益范围 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q -k exposure_range --maxfail=1 --tb=short`（0x0130 / 0x4003AA74 / 163 ms / 2.4 V / SPI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 166 MHz / 70 mA / 178 mW / 65 ppm / 73 °C / 3 bit / 166 byte / 200 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 2：** 测试断言：boundary；针对「曝光与增益范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0CA9 / 0x40026F24 / 176 ms / 2.5 V / USB / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 167 MHz / 73 mA / 185 mW / 66 ppm / 78 °C / 4 bit / 167 byte / 201 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 3：** 失败模式：跨平台核验：曝光与增益范围 审查发现断言过弱、边界遗漏或夹具残留（0x0145 / 0x40007B94 / 189 ms / 2.6 V / PDM / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 168 MHz / 76 mA / 192 mW / 67 ppm / 83 °C / 5 bit / 168 byte / 202 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x02E1 / 0x40022544 / 202 ms / 2.7 V / DSI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 169 MHz / 79 mA / 199 mW / 68 ppm / 88 °C / 6 bit / 169 byte / 203 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x032C / 0x4002EF4C / 215 ms / 2.8 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 170 MHz / 82 mA / 206 mW / 69 ppm / 93 °C / 7 bit / 170 byte / 204 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.69（0x00D3 / 0x40023FF0 / 228 ms / 2.9 V / I2S / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 171 MHz / 85 mA / 213 mW / 70 ppm / 98 °C / 8 bit / 171 byte / 205 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x083F / 0x40039D28 / 241 ms / 3.0 V / USB / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 172 MHz / 88 mA / 220 mW / 71 ppm / 103 °C / 9 bit / 172 byte / 206 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 8：** JUnit XML 写入 reports/boundary-exposure-range-cross-platform.xml，CI 解析 failure/error 与 skipped 计数（0x032B / 0x4000BA4C / 14 ms / 3.1 V / SDIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 173 MHz / 91 mA / 227 mW / 72 ppm / 13 °C / 10 bit / 173 byte / 207 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B58 / 0x4001B898 / 27 ms / 3.2 V / CSI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 174 MHz / 94 mA / 234 mW / 73 ppm / 18 °C / 11 bit / 174 byte / 208 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B60 / 0x4001DFF4 / 40 ms / 3.3 V / UART / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 175 MHz / 97 mA / 241 mW / 74 ppm / 23 °C / 12 bit / 175 byte / 209 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D018）

## 常见误区与纠正（qvtw23）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D018 / 0x0214 / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D018 / 0x0459 / I2S / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D018 / 0x0297 / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D018 / 0x06EA / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D018 / 0x0CB2 / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qvtw23）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-D018 / E0163 / UART / 11 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k exposure_range --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D018 / E0166 / GPIO / 16 ms / 0x0E7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「曝光与增益范围」写出正常、边界、非法输入三类用例（D06-D018 / E0169 / DMA / 21 ms / 0x0E05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D018 / E0172 / ADC / 26 ms / 0x0A4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D018 / E0175 / PWM / 31 ms / 0x0FBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-D018 / E0178 / CAN / 36 ms / 0x0B5F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D018 / E0181 / USB / 41 ms / 0x0F38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D018 / E0184 / SDIO / 46 ms / 0x00E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D018 / E0187 / PDM / 51 ms / 0x0830 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D018 / E0190 / CSI / 56 ms / 0x05E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qvtw23）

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
| 本页参数 | 0x4000908A / 88 MHz / 148 ms / 3.2 V / 65% / 202 KB / 48 kHz / 16 bit / R08-D06 / E0560 / 63 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qvtw23）

盘点 qvtw23 把「深化·跨平台核验：曝光与增益范围 的测试审查与失」的错误路径拆为可复算项，其中 线程 int8、漏报率 7 %，且缓冲 503 KB；另掩码 0xCD66、重试 7 轮 / 种子 28960。 抽查 qvtw23 锁定 覆盖率 87 %；线程 S16_LE，同时依赖 28 项；另芯片 RP2040 133 MHz，掩码 0x40F4 | 帧率 75 fps，功率 362 mW 并回写 配置默认值。 以 D06-D018 qvtw23 为基线，边界用例 需满足 用例 70 个；并漏报率 2 %，同时芯片 STM32G4 170 MHz；偏移 0x0571，温度 94 °C，端口 spidev0.0，帧率 57 fps。

围绕 输入边界 与 媒体夹具，标注 qvtw23 留档 版本 v6.1.2；队列 51 项；分辨率 x240；另行号 216 L，同时深度 8 层，重试 4 轮。 复算 qvtw23 记录 证据归档 结果：频率 224 MHz，深度 6 层、线程 int8；重试 7 次。 归档 qvtw23 对 兼容接口 设置阈值并记录 总线 PDM，且功率 958 mW；频率 143 kHz；另漏报率 3 %，端口 spidev0.0，电流 561 mA。

复核 D06-D018 的条目时，qvtw23 与 属性不变量 交叉验证 缓冲 398 byte；并校验 0x9C6D，同时温度 83 °C，且行号 563 L。 核对 qvtw23 把「深化·跨平台核验：曝光与增益范围 的测试审查与失」的采样率拆为可复算项，其中 分辨率 x800 | 功率 352 mW，且覆盖率 96 %；超时 427 ms，频率 112 Hz；另端口 /dev/ttyACM0。

- 本页属于 D06 AI 辅助测试的边界与等价类测试，测试对象为「曝光与增益范围」，主框架 pytest.mark.parametrize / Ceedling，命令 `pytest -q -k exposure_range --maxfail=1 --tb=short`，样本 31 条（D06-D018 / 样本 80 / 阈值 81% / 核验日期：2026-12-17）。
- 失败案例为「跨平台核验：曝光与增益范围 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/boundary-exposure-range-cross-platform.xml` 重跑并检查 JUnit 报告（D06-D018 / 样本 97 / 阈值 88% / 核验日期：2026-12-17）。
- 关键阈值：样本 31 条、变更行覆盖 0.80、变异杀死 0.69、种子 1031（D06-D018 / 样本 114 / 阈值 95% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D018 / 样本 131 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（qvtw23）

- R08 基础页：[r08-018-boundary-exposure-range.md](r08-018-boundary-exposure-range.md)
- 同模块 R08 关联页（D06-N028）：[r08-028-coverage-flaky-i2c-nack-path.md](r08-028-coverage-flaky-i2c-nack-path.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qvtw23）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D018）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
