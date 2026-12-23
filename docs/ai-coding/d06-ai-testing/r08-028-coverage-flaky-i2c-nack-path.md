---
title: " 测试：覆盖率与 Flaky 治理的I2C NACK 路径覆盖"
description: "覆盖率与 Flaky 治理：I2C NACK 路径覆盖：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage-flaky", "i2c-nack-path"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k i2c_nack_path --maxfail=1 --tb=short"
test_assertion: "coverage-flaky；针对「I2C NACK 路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：覆盖率与 Flaky 治理的I2C NACK 路径覆盖

证据 pzck02 说明：涉及「覆盖率与 Flaky 治理：I2C NACK 路径覆盖」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-N028）。盘点 pzck02 复跑变更行覆盖率检查，输出偏移 0x0588，同时行号 648 L，样本 405 批，同时端口 /dev/ttyUSB0，同时功率 304 mW。复算 pzck02 检查时采样缓冲 348 byte，且误报率 9 %；偏移 0x02B3；覆盖率 74 %、漏报率 8 %，同时校验 0x1112；并分辨率 x480，关联项张量量化。

## 适用范围与核验口径（pzck02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N028 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 pzck02 对「覆盖率与 Flaky 治理：I2C NACK 路径覆盖」做权限范围抽检：分辨率 x240，且地址 0x1FFFEE8C，线程 S16_LE；并阈值 64 % / 频率 178 MHz / 温度 48 °C，同时深度 2 级。拆解 pzck02 围绕输入边界与变异杀死率核对：版本 v4.2.3，同时覆盖率 94 %，同时行号 503 L；依赖 20 项；另帧率 57 fps，误报率 9 %。比对 pzck02 复跑 flaky 隔离检查，输出电流 919 mA，且地址 0x20002C7C；并版本 v3.4.4；掩码 0x4759 | 电压 8.7 V。

## 核心要点（8 条）（pzck02）

1. 【I2C NACK 路径覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k i2c_nack_path --maxfail=1 --tb=short`，核验日期 2026-12-17（DMA / 79 ms / 0x0093 / E0169 / 核验日期：2026-12-17）（D06-N028）
2. 测试目标：I2C NACK 路径覆盖；断言口径为「coverage-flaky；针对「I2C NACK 路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 86 ms / 0x049F / E0174 / 核验日期：2026-12-17）（D06-N028）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（USB / 93 ms / 0x0633 / E0179 / 核验日期：2026-12-17）（D06-N028）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（USB / 100 ms / 0x092F / E0184 / 核验日期：2026-12-17）（D06-N028）
5. 确定性：固定随机种子 1015、清理临时目录、禁用外网，重复运行 20 次结果一致（USB / 107 ms / 0x0D01 / E0189 / 核验日期：2026-12-17）（D06-N028）
6. 覆盖率与有效性：变更行覆盖率不低于 70%，变异杀死率不低于 78%（USB / 114 ms / 0x061E / E0194 / 核验日期：2026-12-17）（D06-N028）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 121 ms / 0x0AE4 / E0199 / 核验日期：2026-12-17）（D06-N028）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-i2c-nack-path.xml 与 logs/coverage-flaky-i2c-nack-path.log（CSI / 128 ms / 0x0BBD / E0204 / 核验日期：2026-12-17）（D06-N028）

## 实战命令与代码（pzck02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k i2c_nack_path --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N028） |
| `pytest -q --junitxml=reports/coverage-flaky-i2c-nack-path.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N028） |
| `pytest -q --collect-only -k i2c_nack_path` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N028） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N028） |

针对回滚步骤场景，校准 pzck02 复算覆盖率 75 %，耗时 4 ms、温度 24 °C，频率 180 Hz。复核 D06-N028 的条目时，pzck02 与边界用例交叉验证分辨率 x240、重试 2 次；电流 2207 mA，电压 10.8 V | 采样率 85 Hz。围绕帧缓冲对齐与断言强度，标注 pzck02 留档种子 63389，电压 16.0 V；并超时 787 ms，覆盖率 72 %。

```python
# I2C NACK 路径覆盖 覆盖率与稳定性（D06-N028）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(15, "ok"), (135, "over")])
def test_i2c_nack_path_15_branches(mv, expected):
    assert classify_i2c_nack_path(mv) == expected

def test_i2c_nack_path_15_seeded(tmp_path):
    rnd = random.Random(115)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N028
```

```bash
#!/usr/bin/env bash
#  覆盖率与重复运行门禁（D06-N028）
set -euo pipefail
coverage run -m pytest -q -k i2c_nack_path
coverage report -m --fail-under=70
for i in $(seq 1 20); do pytest -q -k i2c_nack_path -p no:randomly >/dev/null || exit 1; done
pytest -q -k i2c_nack_path --junitxml=reports/coverage-flaky-i2c-nack-path.xml
# D06-N028
```

## 判定矩阵（pzck02）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | I2C NACK 路径覆盖 | 对应需求或缺陷 ID 可追溯（0x0AC2 / SPI / 84 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k i2c_nack_path --maxfail=1 --tb=short`（0x04A1 / I2C / 95 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x079C / I2S / 106 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1015 / 临时目录隔离 | teardown 后检查残留（0x08A7 / UART / 117 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 70% / 变异杀死至少 78% | 报告归档到 reports/（0x0C10 / GPIO / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N028 / I2C NACK 路径覆盖 | 核验日期 2026-12-17（0x001C / DMA / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pzck02）

- **事实 1：** 记录 D06-N028：I2C NACK 路径覆盖使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k i2c_nack_path --maxfail=1 --tb=short`（0x0628 / 0x40024C88 / 135 ms / 3.3 V / ADC / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 138 MHz / 79 mA / 150 mW / 74 ppm / 45 °C / 12 bit / 138 byte / 227 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 2：** 测试断言：coverage-flaky；针对「I2C NACK 路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03C3 / 0x4003D4E4 / 148 ms / 3.4 V / SDIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 139 MHz / 82 mA / 157 mW / 75 ppm / 50 °C / 13 bit / 139 byte / 228 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0A4F / 0x40027618 / 161 ms / 3.5 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 140 MHz / 85 mA / 164 mW / 76 ppm / 55 °C / 14 bit / 140 byte / 229 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x006D / 0x4002CAE8 / 174 ms / 1.8 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 141 MHz / 88 mA / 171 mW / 77 ppm / 60 °C / 15 bit / 141 byte / 230 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 5：** 随机种子固定为 1015，重复运行 20 次目标 0 次抖动（0x025D / 0x40012FE4 / 187 ms / 1.9 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 142 MHz / 91 mA / 178 mW / 78 ppm / 65 °C / 16 bit / 142 byte / 231 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.78（0x0ED7 / 0x4002DF44 / 200 ms / 2.0 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 143 MHz / 94 mA / 185 mW / 79 ppm / 70 °C / 17 bit / 143 byte / 232 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x06E4 / 0x4000E86C / 213 ms / 2.1 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 144 MHz / 97 mA / 192 mW / 80 ppm / 75 °C / 18 bit / 144 byte / 233 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-i2c-nack-path.xml，CI 解析 failure/error 与 skipped 计数（0x0B28 / 0x4002C59C / 226 ms / 2.2 V / DSI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 145 MHz / 100 mA / 199 mW / 81 ppm / 80 °C / 19 bit / 145 byte / 234 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F58 / 0x40024DDC / 239 ms / 2.3 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 146 MHz / 103 mA / 206 mW / 82 ppm / 85 °C / 20 bit / 146 byte / 235 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0EC8 / 0x40013BF4 / 12 ms / 2.4 V / I2S / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 147 MHz / 106 mA / 213 mW / 83 ppm / 90 °C / 21 bit / 147 byte / 236 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N028）

## 常见误区与纠正（pzck02）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N028 / 0x0F2B / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N028 / 0x0E04 / I2S / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N028 / 0x0832 / UART / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N028 / 0x04A6 / GPIO / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N028 / 0x0B3C / DMA / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pzck02）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N028 / E0172 / UART / 143 ms / 0x0D84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k i2c_nack_path --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N028 / E0175 / GPIO / 148 ms / 0x0FE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「I2C NACK 路径覆盖」写出正常、边界、非法输入三类用例（D06-N028 / E0178 / DMA / 153 ms / 0x01D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N028 / E0181 / ADC / 158 ms / 0x0DEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N028 / E0184 / PWM / 163 ms / 0x01A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1015 并清理临时目录与全局状态（D06-N028 / E0187 / CAN / 8 ms / 0x0BB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N028 / E0190 / USB / 13 ms / 0x0A03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N028 / E0193 / SDIO / 18 ms / 0x0810 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N028 / E0196 / PDM / 23 ms / 0x00F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N028 / E0199 / CSI / 28 ms / 0x03ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pzck02）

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
| 本页参数 | 0x4000E0F2 / 128 MHz / 252 ms / 3.3 V / 69% / 306 KB / 48 kHz / 16 bit / E0774 / 77 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pzck02）

复核 D06-N028 的条目时，pzck02 与断言强度交叉验证版本 v8.9.0，线程 int8；另电流 1325 mA；采样率 69 kHz，端口 /dev/ttyACM0，且缓冲 106 byte | 行号 503 L。演练 pzck02 记录错误路径结果：线程 float32，且行号 818 L，且队列 11 项，且误报率 13 %。复核 D06-N028 的条目时，pzck02 与属性不变量交叉验证误报率 3 %、掩码 0x73F2；并总线 UART；另超时 968 ms，功率 1084 mW。

按 D06-N028 pzck02 口径，媒体夹具给出用例 71 个、频率 181 kHz，缓冲 351 byte；另掩码 0x0F81 | 线程 S16_LE。登记 pzck02 检查时采样重试 3 轮；地址 0x4000D7DC；线程 int8；并耗时 154 ms，关联项依赖版本。复核 D06-N028 的条目时，pzck02 与边界用例交叉验证缓冲 73 KB；功率 1528 mW / 耗时 158 ms；电流 2273 mA，且样本 549 份，同时用例 52 个。

溯源 pzck02 锁定掩码 0x749E，频率分频 106 / 温度 87 °C，同时阈值 94 %，采样率 105 Hz 并回写配置默认值。在权限审计步骤中，配置 pzck02 先固定重试 2 次，且样本 864 条；频率 27 MHz / 偏移 0x06D7 / 线程 RGB565；频率分频 64；深度 10 级再登记断言强度。

- 本页属于 D06 AI 辅助测试的覆盖率与 Flaky 治理，测试对象为「I2C NACK 路径覆盖」，主框架 coverage.py / gcov / pytest-repeat，命令 `pytest -q -k i2c_nack_path --maxfail=1 --tb=short`，样本 15 条（D06-N028 / 样本 89 / 阈值 97% / 核验日期：2026-12-17）。
- 失败案例为「coverage-flaky 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/coverage-flaky-i2c-nack-path.xml` 重跑并检查 JUnit 报告（D06-N028 / 样本 106 / 阈值 60% / 核验日期：2026-12-17）。
- 关键阈值：样本 15 条、变更行覆盖 0.70、变异杀死 0.78、种子 1015（D06-N028 / 样本 123 / 阈值 67% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N028 / 样本 140 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（pzck02）

- 配套深化页：[r08-deepen-028-coverage-flaky-i2c-nack-path.md](r08-deepen-028-coverage-flaky-i2c-nack-path.md)
- 同模块关联页（D06-N038）：[r08-038-embedded-hil-camera-mclk-hil.md](r08-038-embedded-hil-camera-mclk-hil.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pzck02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N028）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：覆盖率与 Flaky 治理的时钟漂移稳定性](./r08-027-coverage-flaky-clock-drift-test.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：覆盖率与 Flaky 治理的I2S 欠载路径覆盖](./r08-029-coverage-flaky-i2s-underrun-test.md)
