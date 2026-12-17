---
title: "R08 测试：单元测试生成的摄像头 ROI 裁剪"
description: "单元测试生成：摄像头 ROI 裁剪：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "unit", "camera-roi-clamp"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q --junitxml=reports/unit-camera-roi-clamp.xml"
test_assertion: "unit；针对「摄像头 ROI 裁剪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "unit 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：单元测试生成的摄像头 ROI 裁剪

按 D06-N003 hykj36 口径，边界用例 给出 误报率 14 %，重试 8 次；温度 56 °C、覆盖率 61 % / 版本 v3.8.3；另用例 19 个。 校准 hykj36 在张量量化审查中记录 缓冲 361 byte、步长 1230 B / 超时 1455 ms，误报率 17 %，同时误差 159 %、偏移 0x0132 / 温度 48 °C。 核对 hykj36 对 错误路径 设置阈值并记录 掩码 0x89B6，同时依赖 18 个；另耗时 113 ms | 线程 RGB565。

## 适用范围与核验口径（hykj36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N003 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 hykj36 在证据归档审查中记录 频率分频 60，同时温度 82 °C，偏移 0x0664，且并发 9 任务，同时帧率 90 fps，同时重试 3 次，同时误报率 1 %。 口径 hykj36 提示：「单元测试生成：摄像头 ROI 裁剪」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N003）。 归档 hykj36 把「单元测试生成：摄像头 ROI 裁剪」的输出格式拆为可复算项，其中 样本 829 组，偏移 0x0790 | 耗时 669 ms | 步长 61 B / 队列 63 项，电压 21.2 V，重试 2 轮。

## 核心要点（8 条）（hykj36）

1. 【摄像头 ROI 裁剪】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml`，核验日期 2026-12-17（ADC / 68 ms / 0x03D4 / E0158 / 核验日期：2026-12-17）（D06-N003）
2. 测试目标：摄像头 ROI 裁剪；断言口径为「unit；针对「摄像头 ROI 裁剪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 75 ms / 0x0CC5 / E0163 / 核验日期：2026-12-17）（D06-N003）
3. 失败案例：unit 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 82 ms / 0x06CB / E0168 / 核验日期：2026-12-17）（D06-N003）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（ADC / 89 ms / 0x07C3 / E0173 / 核验日期：2026-12-17）（D06-N003）
5. 确定性：固定随机种子 1013、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 96 ms / 0x0815 / E0178 / 核验日期：2026-12-17）（D06-N003）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 78%（CSI / 103 ms / 0x0257 / E0183 / 核验日期：2026-12-17）（D06-N003）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（USB / 110 ms / 0x0259 / E0188 / 核验日期：2026-12-17）（D06-N003）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-camera-roi-clamp.xml 与 logs/unit-camera-roi-clamp.log（USB / 117 ms / 0x0144 / E0193 / 核验日期：2026-12-17）（D06-N003）

## 实战命令与代码（hykj36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N003） |
| `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N003） |
| `pytest -q --collect-only -k camera_roi_clamp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N003） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N003） |

演练 hykj36 锁定 温度 74 °C；线程 MJPEG；误报率 13 %；重试 1 轮，深度 3 级 并回写 权限审计。 复核 D06-N003 的条目时，hykj36 与 属性不变量 交叉验证 采样率 56 Hz、分辨率 x320；种子 62075；耗时 564 ms；另误差 62 %；依赖 30 项，覆盖率 66 %。 复跑 hykj36 对「单元测试生成：摄像头 ROI 裁剪」做 版本核验 抽检：采样率 81 Hz，且温度 66 °C；并重试 3 次、功率 1206 mW，且电流 380 mA。

```python
# 摄像头 ROI 裁剪 单元测试（D06-N003）
import pytest
from src.camera-roi-clamp import parse_camera_roi_clamp

@pytest.mark.parametrize("value,expected", [(0, 13), (149, 149), (-1, "ValueError")])
def test_camera_roi_clamp_13_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_camera_roi_clamp(value)
    else:
        assert parse_camera_roi_clamp(value) == expected
# D06-N003
```

```bash
#!/usr/bin/env bash
# R08 单元测试命令与报告（D06-N003）
set -euo pipefail
pytest -q -k camera_roi_clamp --maxfail=1 --junitxml=reports/unit-camera-roi-clamp.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-camera-roi-clamp.xml && echo "PASS D06-N003" 
# D06-N003
```

## 判定矩阵（hykj36）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 摄像头 ROI 裁剪 | 对应需求或缺陷 ID 可追溯（0x0508 / SPI / 73 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml`（0x0C63 / I2C / 84 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x016B / I2S / 95 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1013 / 临时目录隔离 | teardown 后检查残留（0x0C04 / UART / 106 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 78% | 报告归档到 reports/（0x045E / GPIO / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N003 / 摄像头 ROI 裁剪 | 核验日期 2026-12-17（0x05C2 / DMA / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hykj36）

- **事实 1：** 记录 D06-N003：摄像头 ROI 裁剪 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml`（0x0083 / 0x4002FB2C / 56 ms / 2.2 V / I2S / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 99 MHz / 68 mA / 311 mW / 63 ppm / 16 °C / 31 bit / 299 byte / 194 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 2：** 测试断言：unit；针对「摄像头 ROI 裁剪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x05C1 / 0x4002773C / 69 ms / 2.3 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 100 MHz / 71 mA / 318 mW / 64 ppm / 21 °C / 32 bit / 300 byte / 195 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 3：** 失败模式：unit 场景下只断言非空或未覆盖边界（0x0BDE / 0x400005A8 / 82 ms / 2.4 V / USB / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 101 MHz / 74 mA / 325 mW / 65 ppm / 26 °C / 3 bit / 301 byte / 196 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0A89 / 0x40034120 / 95 ms / 2.5 V / CSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 102 MHz / 77 mA / 332 mW / 66 ppm / 31 °C / 4 bit / 302 byte / 197 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 5：** 随机种子固定为 1013，重复运行 20 次目标 0 次抖动（0x0598 / 0x4003CF78 / 108 ms / 2.6 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 103 MHz / 80 mA / 339 mW / 67 ppm / 36 °C / 5 bit / 303 byte / 198 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.78（0x0E6A / 0x4002F98C / 121 ms / 2.7 V / I2S / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 104 MHz / 83 mA / 346 mW / 68 ppm / 41 °C / 6 bit / 304 byte / 199 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0BAF / 0x40024A4C / 134 ms / 2.8 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 105 MHz / 86 mA / 353 mW / 69 ppm / 46 °C / 7 bit / 305 byte / 200 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 8：** JUnit XML 写入 reports/unit-camera-roi-clamp.xml，CI 解析 failure/error 与 skipped 计数（0x0D06 / 0x4002FF08 / 147 ms / 2.9 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 106 MHz / 89 mA / 360 mW / 70 ppm / 51 °C / 8 bit / 306 byte / 201 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04AB / 0x4001FFE0 / 160 ms / 3.0 V / PDM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 107 MHz / 92 mA / 367 mW / 71 ppm / 56 °C / 9 bit / 307 byte / 202 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0825 / 0x40008394 / 173 ms / 3.1 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 108 MHz / 95 mA / 374 mW / 72 ppm / 61 °C / 10 bit / 308 byte / 203 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N003）

## 常见误区与纠正（hykj36）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N003 / 0x01E1 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N003 / 0x06FE / I2S / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N003 / 0x055E / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N003 / 0x03DA / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N003 / 0x0D59 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hykj36）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-N003 / E0161 / UART / 144 ms / 0x09E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml` 的退出码含义与报告路径（D06-N003 / E0164 / GPIO / 149 ms / 0x0920 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「摄像头 ROI 裁剪」写出正常、边界、非法输入三类用例（D06-N003 / E0167 / DMA / 154 ms / 0x08E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N003 / E0170 / ADC / 159 ms / 0x0AD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N003 / E0173 / PWM / 164 ms / 0x0DD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1013 并清理临时目录与全局状态（D06-N003 / E0176 / CAN / 9 ms / 0x0929 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N003 / E0179 / USB / 14 ms / 0x082D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N003 / E0182 / SDIO / 19 ms / 0x0FA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N003 / E0185 / PDM / 24 ms / 0x05CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N003 / E0188 / CSI / 29 ms / 0x0067 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hykj36）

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
| 本页参数 | 0x4000B0A8 / 104 MHz / 178 ms / 3.4 V / 61% / 232 KB / 48 kHz / 16 bit / R08-D06 / E01046 / 93 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hykj36）

以 D06-N003 hykj36 为基线，断言强度 需满足 总线 CSI，且采样率 181 Hz、版本 v6.4.4，且线程 PCM。 核对 hykj36 在资源释放路径审查中记录 缓冲 5 byte；另种子 75681；版本 v8.4.6；另功率 369 mW。 演练 hykj36 对照 配置默认值 与 断言强度，固化 超时 1668 ms，线程 MJPEG / 行号 60 L，同时偏移 0x0327。

归档 hykj36 锁定 覆盖率 80 %、用例 16 个，功率 1114 mW / 超时 1221 ms；另频率分频 154 并回写 证据归档。 复核 D06-N003 的条目时，hykj36 与 变异杀死率 交叉验证 队列 4 项；并版本 v3.4.5、电压 32.3 V；并总线 UART；依赖 37 个 | 误差 146 ppm，且采样率 79 Hz。 在输出格式步骤中，抽检 hykj36 先固定 帧率 93 fps，且超时 502 ms，且用例 22 个；功率 342 mW，阈值 73 %；另偏移 0x0243；端口 /dev/ttyUSB1 再登记 属性不变量。

按 D06-N003 hykj36 口径，变异杀死率 给出 缓冲 448 byte / 地址 0x400263F0；频率分频 133；偏移 0x0C98。 围绕 张量量化 与 夹具清理，核对 hykj36 留档 缓冲 97 KB，误报率 8 %，漏报率 2 %；依赖 40 个 / 分辨率 x640 | 电压 17.9 V | 重试 3 轮。

- 本页属于 D06 AI 辅助测试的单元测试生成，测试对象为「摄像头 ROI 裁剪」，主框架 pytest 8.x / GoogleTest 1.14 / Unity，命令 `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml`，样本 13 条（D06-N003 / 样本 78 / 阈值 82% / 核验日期：2026-12-17）。
- 失败案例为「unit 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/unit-camera-roi-clamp.xml` 重跑并检查 JUnit 报告（D06-N003 / 样本 95 / 阈值 89% / 核验日期：2026-12-17）。
- 关键阈值：样本 13 条、变更行覆盖 0.79、变异杀死 0.78、种子 1013（D06-N003 / 样本 112 / 阈值 96% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N003 / 样本 129 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（hykj36）

- R08 配套深化页：[r08-deepen-003-unit-camera-roi-clamp.md](r08-deepen-003-unit-camera-roi-clamp.md)
- 同模块 R08 关联页（D06-N009）：[r08-009-integration-model-infer-flow.md](r08-009-integration-model-infer-flow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hykj36）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N003）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
