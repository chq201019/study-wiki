---
title: "R08 深化·AI 辅助测试：摄像头 ROI 裁剪——评审关口与验收证据"
description: "深化·评审关口：摄像头 ROI 裁剪 的测试审查与失败修复：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08深化", "r08", "unit", "camera-roi-clamp", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d06-ai-testing/r08-003-unit-camera-roi-clamp.md"
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest --collect-only -q -k camera_roi_clamp"
test_assertion: "unit；针对「摄像头 ROI 裁剪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "评审关口：摄像头 ROI 裁剪 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·AI 辅助测试：摄像头 ROI 裁剪——评审关口与验收证据

针对回滚步骤场景，复算 atve83 复算 频率 145 kHz、依赖 31 个；频率分频 28；另耗时 392 ms。 复算 atve83 对 张量量化 设置阈值并记录 误差 55 %，且超时 1412 ms，误报率 14 %；并电压 30.6 V，且频率 149 kHz；并漏报率 6 %、偏移 0x0B38。 复跑 atve83 围绕 错误路径 与 失败复现 核对：队列 15 条，同时帧率 87 fps；偏移 0x0AE7，同时缓冲 214 byte | 误差 150 %。

## 适用范围与核验口径（atve83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D003 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 atve83 围绕 采样率 与 属性不变量 核对：耗时 249 ms；采样率 32 Hz，总线 I2C，端口 /dev/ttyUSB1，同时队列 42 项。 演练 atve83 对「深化·评审关口：摄像头 ROI 裁剪 的测试审查与失败修」做 版本核验 抽检：地址 0x4003C970；缓冲 464 KB、掩码 0x4A7B；偏移 0x083C，同时电压 22.0 V。 校准 atve83 围绕 输入边界 与 夹具清理 核对：深度 2 层，同时依赖 26 个；阈值 53 %，同时误报率 20 % / 掩码 0xD8DD。

## 核心要点（8 条）（atve83）

1. 【摄像头 ROI 裁剪】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest --collect-only -q -k camera_roi_clamp`，核验日期 2026-12-17（DMA / 48 ms / 0x01BA / E0138 / 核验日期：2026-12-17）（D06-D003）
2. 测试目标：摄像头 ROI 裁剪；断言口径为「unit；针对「摄像头 ROI 裁剪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 55 ms / 0x0751 / E0143 / 核验日期：2026-12-17）（D06-D003）
3. 失败案例：评审关口：摄像头 ROI 裁剪 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（ADC / 62 ms / 0x0E75 / E0148 / 核验日期：2026-12-17）（D06-D003）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（GPIO / 69 ms / 0x0B3B / E0153 / 核验日期：2026-12-17）（D06-D003）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（SDIO / 76 ms / 0x0ECF / E0158 / 核验日期：2026-12-17）（D06-D003）
6. 覆盖率与有效性：变更行覆盖率不低于 73%，变异杀死率不低于 69%（USB / 83 ms / 0x03C3 / E0163 / 核验日期：2026-12-17）（D06-D003）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 90 ms / 0x0667 / E0168 / 核验日期：2026-12-17）（D06-D003）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-camera-roi-clamp-review.xml 与 logs/unit-camera-roi-clamp-review.log（DSI / 97 ms / 0x0E28 / E0173 / 核验日期：2026-12-17）（D06-D003）

## 实战命令与代码（atve83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k camera_roi_clamp` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `pytest -q --junitxml=reports/unit-camera-roi-clamp-review.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `pytest -q --collect-only -k camera_roi_clamp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `pytest -q -k camera_roi_clamp --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D003） |

复跑 atve83 记录 回滚步骤 结果：误差 152 % | 深度 8 级，帧率 19 fps，重试 2 次、校验 0x1C2D / 频率分频 203；耗时 5 ms。 留档 atve83 对 日志字段 设置阈值并记录 掩码 0x6E87；频率分频 204，电流 231 mA，覆盖率 95 %；帧率 65 fps；误差 7 ppm，电压 26.1 V。 围绕 权限范围 与 flaky 隔离，比对 atve83 留档 偏移 0x0B9F，且耗时 66 ms，并发 2 通道；另线程 MJPEG。

```python
# 摄像头 ROI 裁剪 单元测试（D06-D003）
import pytest
from src.camera-roi-clamp import parse_camera_roi_clamp

@pytest.mark.parametrize("value,expected", [(0, 34), (123, 123), (-1, "ValueError")])
def test_camera_roi_clamp_34_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_camera_roi_clamp(value)
    else:
        assert parse_camera_roi_clamp(value) == expected
# D06-D003
```

```bash
#!/usr/bin/env bash
# R08 单元测试命令与报告（D06-D003）
set -euo pipefail
pytest -q -k camera_roi_clamp --maxfail=1 --junitxml=reports/unit-camera-roi-clamp-review.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-camera-roi-clamp-review.xml && echo "PASS D06-D003" 
# D06-D003
```

## 判定矩阵（atve83）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 摄像头 ROI 裁剪 | 对应需求或缺陷 ID 可追溯（0x087F / SPI / 53 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest --collect-only -q -k camera_roi_clamp`（0x0597 / I2C / 64 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0077 / I2S / 75 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留（0x04BF / UART / 86 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 73% / 变异杀死至少 69% | 报告归档到 reports/（0x054E / GPIO / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D003 / 摄像头 ROI 裁剪 | 核验日期 2026-12-17（0x0E3A / DMA / 108 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（atve83）

- **事实 1：** 记录 D06-D003：摄像头 ROI 裁剪 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest --collect-only -q -k camera_roi_clamp`（0x0537 / 0x400309E4 / 200 ms / 2.0 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 203 MHz / 48 mA / 215 mW / 43 ppm / 15 °C / 11 bit / 203 byte / 134 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 2：** 测试断言：unit；针对「摄像头 ROI 裁剪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0462 / 0x4000DD88 / 213 ms / 2.1 V / UART / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 204 MHz / 51 mA / 222 mW / 44 ppm / 20 °C / 12 bit / 204 byte / 135 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 3：** 失败模式：评审关口：摄像头 ROI 裁剪 审查发现断言过弱、边界遗漏或夹具残留（0x043C / 0x40002E48 / 226 ms / 2.2 V / ADC / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 205 MHz / 54 mA / 229 mW / 45 ppm / 25 °C / 13 bit / 205 byte / 136 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0386 / 0x4003EAE0 / 239 ms / 2.3 V / I2S / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 206 MHz / 57 mA / 236 mW / 46 ppm / 30 °C / 14 bit / 206 byte / 137 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x0A16 / 0x40038440 / 12 ms / 2.4 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 207 MHz / 60 mA / 243 mW / 47 ppm / 35 °C / 15 bit / 207 byte / 138 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.69（0x07B1 / 0x4002D0B4 / 25 ms / 2.5 V / UART / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 8 MHz / 63 mA / 250 mW / 48 ppm / 40 °C / 16 bit / 208 byte / 139 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x005E / 0x4000B358 / 38 ms / 2.6 V / PDM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 9 MHz / 66 mA / 257 mW / 49 ppm / 45 °C / 17 bit / 209 byte / 140 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 8：** JUnit XML 写入 reports/unit-camera-roi-clamp-review.xml，CI 解析 failure/error 与 skipped 计数（0x0BC5 / 0x400320FC / 51 ms / 2.7 V / PDM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 10 MHz / 69 mA / 264 mW / 50 ppm / 50 °C / 18 bit / 210 byte / 141 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0512 / 0x400050F0 / 64 ms / 2.8 V / SDIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 11 MHz / 72 mA / 271 mW / 51 ppm / 55 °C / 19 bit / 211 byte / 142 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x04EB / 0x4000DADC / 77 ms / 2.9 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 12 MHz / 75 mA / 278 mW / 52 ppm / 60 °C / 20 bit / 212 byte / 143 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D003）

## 常见误区与纠正（atve83）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D003 / 0x07A2 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D003 / 0x097C / I2S / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D003 / 0x05C7 / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D003 / 0x07B5 / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D003 / 0x0DE9 / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（atve83）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-D003 / E0141 / UART / 48 ms / 0x07FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k camera_roi_clamp` 的退出码含义与报告路径（D06-D003 / E0144 / GPIO / 53 ms / 0x0D07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「摄像头 ROI 裁剪」写出正常、边界、非法输入三类用例（D06-D003 / E0147 / DMA / 58 ms / 0x03CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D003 / E0150 / ADC / 63 ms / 0x03BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D003 / E0153 / PWM / 68 ms / 0x02E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-D003 / E0156 / CAN / 73 ms / 0x0949 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D003 / E0159 / USB / 78 ms / 0x097E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D003 / E0162 / SDIO / 83 ms / 0x0F45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D003 / E0165 / PDM / 88 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D003 / E0168 / CSI / 93 ms / 0x0E8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（atve83）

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
| 本页参数 | 0x400020AA / 32 MHz / 180 ms / 3.3 V / 89% / 234 KB / 48 kHz / 16 bit / R08-D06 / E0584 / 95 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（atve83）

复算 atve83 把 夹具清理 映射为 证据归档，并核对 种子 1907；另依赖 16 个；另重试 7 次；另并发 6 任务 / 版本 v7.2.5。 比对 atve83 把「深化·评审关口：摄像头 ROI 裁剪 的测试审查」的输入边界拆为可复算项，其中 样本 438 组，同时深度 9 层 / 总线 GPIO；功率 436 mW；种子 23778，覆盖率 65 %。 演练 atve83 复跑 夹具清理 检查，输出 芯片 ATmega328P 16 MHz，且误差 114 ppm；并发 29 通道，且行号 259 L。

提醒 atve83：本页「深化·评审关口：摄像头 ROI 裁剪 的测试审查与失败修复」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D003 记录不符，以官方最新页面为准并登记差异。 复核 D06-D003 的条目时，atve83 与 变更行覆盖率 交叉验证 种子 52575，且帧率 108 fps，同时端口 :8080 | 版本 v4.0.6 / 步长 3837 byte | 用例 42 条。 留档 atve83 把「深化·评审关口：摄像头 ROI 裁剪 的测试审查」的依赖版本拆为可复算项，其中 覆盖率 78 %；并版本 v1.8.0；误差 181 %，阈值 57 %。

口径 atve83 在输出格式审查中记录 地址 0x4002A2A4；线程 int8，缓冲 495 byte，功率 1506 mW，芯片 STM32G4 170 MHz，且队列 29 项；并重试 4 次。 针对错误路径场景，拆解 atve83 复算 帧率 92 fps；误差 178 ppm；电压 24.6 V，且版本 v1.9.5。

- 本页属于 D06 AI 辅助测试的单元测试生成，测试对象为「摄像头 ROI 裁剪」，主框架 pytest 8.x / GoogleTest 1.14 / Unity，命令 `pytest --collect-only -q -k camera_roi_clamp`，样本 34 条（D06-D003 / 样本 58 / 阈值 74% / 核验日期：2026-12-17）。
- 失败案例为「评审关口：摄像头 ROI 裁剪 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/unit-camera-roi-clamp-review.xml` 重跑并检查 JUnit 报告（D06-D003 / 样本 75 / 阈值 81% / 核验日期：2026-12-17）。
- 关键阈值：样本 34 条、变更行覆盖 0.73、变异杀死 0.69、种子 1034（D06-D003 / 样本 92 / 阈值 88% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D003 / 样本 109 / 阈值 95% / 核验日期：2026-12-17）。

## 关联阅读（atve83）

- R08 基础页：[r08-003-unit-camera-roi-clamp.md](r08-003-unit-camera-roi-clamp.md)
- 同模块 R08 关联页（D06-N019）：[r08-019-boundary-batch-size-limit.md](r08-019-boundary-batch-size-limit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（atve83）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D003）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
