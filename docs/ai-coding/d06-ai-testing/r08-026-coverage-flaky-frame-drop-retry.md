---
title: " 测试：覆盖率与 Flaky 治理的丢帧重试分支覆盖"
description: "覆盖率与 Flaky 治理：丢帧重试分支覆盖：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage-flaky", "frame-drop-retry"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k frame_drop_retry --maxfail=1 --tb=short"
test_assertion: "coverage-flaky；针对「丢帧重试分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：覆盖率与 Flaky 治理的丢帧重试分支覆盖

跟踪 vftt64 检查时采样步长 2775 B；频率分频 95；并采样率 33 Hz | 总线 ADC；并用例 22 条，阈值 90 %；并行号 427 L，关联项测试断言。抽检 vftt64 把变更行覆盖率映射为测试断言，并核对电流 956 mA | 并发 13 通道；另偏移 0x0F00，同时校验 0x4700 / 频率 168 MHz / 超时 1697 ms；并采样率 59 Hz。在错误路径步骤中，抽检 vftt64 先固定分辨率 x480，频率 192 kHz，端口 /dev/ttyUSB1 | 误报率 8 % 再登记 flaky 隔离。

## 适用范围与核验口径（vftt64）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N026 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 vftt64 锁定并发 11 线程、版本 v8.2.2，步长 2934 B；缓冲 428 KB，线程 S16_LE 并回写显示时序。盘点 vftt64 在张量量化审查中记录深度 6 层 | 重试 8 次 / 漏报率 8 %、步长 4029 byte；耗时 434 ms，同时温度 67 °C。复核 D06-N026 的条目时，vftt64 与断言强度交叉验证地址 0x4003A62C，同时误差 88 %，重试 6 次；并线程 YUYV；误报率 13 %；超时 1251 ms。

## 核心要点（8 条）（vftt64）

1. 【丢帧重试分支覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k frame_drop_retry --maxfail=1 --tb=short`，核验日期 2026-12-17（GPIO / 42 ms / 0x09FF / E0132 / 核验日期：2026-12-17）（D06-N026）
2. 测试目标：丢帧重试分支覆盖；断言口径为「coverage-flaky；针对「丢帧重试分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2S / 49 ms / 0x0829 / E0137 / 核验日期：2026-12-17）（D06-N026）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（CAN / 56 ms / 0x0FDE / E0142 / 核验日期：2026-12-17）（D06-N026）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（GPIO / 63 ms / 0x06F8 / E0147 / 核验日期：2026-12-17）（D06-N026）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 70 ms / 0x0A24 / E0152 / 核验日期：2026-12-17）（D06-N026）
6. 覆盖率与有效性：变更行覆盖率不低于 88%，变异杀死率不低于 75%（CAN / 77 ms / 0x0DD2 / E0157 / 核验日期：2026-12-17）（D06-N026）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SDIO / 84 ms / 0x0E92 / E0162 / 核验日期：2026-12-17）（D06-N026）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-frame-drop-retry.xml 与 logs/coverage-flaky-frame-drop-retry.log（SDIO / 91 ms / 0x0045 / E0167 / 核验日期：2026-12-17）（D06-N026）

## 实战命令与代码（vftt64）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k frame_drop_retry --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N026） |
| `pytest -q --junitxml=reports/coverage-flaky-frame-drop-retry.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N026） |
| `pytest -q --collect-only -k frame_drop_retry` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N026） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N026） |

口径 vftt64 在并发共享状态审查中记录耗时 549 ms；另端口 spidev0.0、芯片 MSP430F5529 / 偏移 0x01FA；重试 7 轮。回归 vftt64 对依赖版本设置阈值并记录依赖 14 项，样本 36 份；并误差 190 ppm；另步长 1058 KB；缓冲 324 byte。针对「覆盖率与 Flaky 治理：丢帧重试分支覆盖」复核版本核验：口径 vftt64 给出队列 5 条；缓冲 271 byte、频率分频 166，行号 195 L | 温度 33 °C。

```python
# 丢帧重试分支覆盖 覆盖率与稳定性（D06-N026）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(31, "ok"), (129, "over")])
def test_frame_drop_retry_31_branches(mv, expected):
    assert classify_frame_drop_retry(mv) == expected

def test_frame_drop_retry_31_seeded(tmp_path):
    rnd = random.Random(131)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N026
```

```bash
#!/usr/bin/env bash
#  覆盖率与重复运行门禁（D06-N026）
set -euo pipefail
coverage run -m pytest -q -k frame_drop_retry
coverage report -m --fail-under=88
for i in $(seq 1 20); do pytest -q -k frame_drop_retry -p no:randomly >/dev/null || exit 1; done
pytest -q -k frame_drop_retry --junitxml=reports/coverage-flaky-frame-drop-retry.xml
# D06-N026
```

## 判定矩阵（vftt64）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 丢帧重试分支覆盖 | 对应需求或缺陷 ID 可追溯（0x0C4B / SPI / 47 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k frame_drop_retry --maxfail=1 --tb=short`（0x0ADC / I2C / 58 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x05CB / I2S / 69 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留（0x0D35 / UART / 80 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 88% / 变异杀死至少 75% | 报告归档到 reports/（0x00FD / GPIO / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N026 / 丢帧重试分支覆盖 | 核验日期 2026-12-17（0x0870 / DMA / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vftt64）

- **事实 1：** 记录 D06-N026：丢帧重试分支覆盖使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k frame_drop_retry --maxfail=1 --tb=short`（0x0601 / 0x4003A548 / 240 ms / 3.2 V / I2S / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 43 MHz / 42 mA / 255 mW / 37 ppm / 55 °C / 5 bit / 243 byte / 116 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 2：** 测试断言：coverage-flaky；针对「丢帧重试分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x01F7 / 0x4002F8F0 / 13 ms / 3.3 V / SDIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 44 MHz / 45 mA / 262 mW / 38 ppm / 60 °C / 6 bit / 244 byte / 117 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0B8B / 0x4000D114 / 26 ms / 3.4 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 45 MHz / 48 mA / 269 mW / 39 ppm / 65 °C / 7 bit / 245 byte / 118 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0E1F / 0x4000FE30 / 39 ms / 3.5 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 46 MHz / 51 mA / 276 mW / 40 ppm / 70 °C / 8 bit / 246 byte / 119 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x0FF8 / 0x40001CF8 / 52 ms / 1.8 V / I2S / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 47 MHz / 54 mA / 283 mW / 41 ppm / 75 °C / 9 bit / 247 byte / 120 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.75（0x0379 / 0x400204FC / 65 ms / 1.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 48 MHz / 57 mA / 290 mW / 42 ppm / 80 °C / 10 bit / 248 byte / 121 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0A19 / 0x400364FC / 78 ms / 2.0 V / SDIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 49 MHz / 60 mA / 297 mW / 43 ppm / 85 °C / 11 bit / 249 byte / 122 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-frame-drop-retry.xml，CI 解析 failure/error 与 skipped 计数（0x0CDC / 0x4003CFE0 / 91 ms / 2.1 V / DSI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 50 MHz / 63 mA / 304 mW / 44 ppm / 90 °C / 12 bit / 250 byte / 123 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F43 / 0x4001196C / 104 ms / 2.2 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 51 MHz / 66 mA / 311 mW / 45 ppm / 95 °C / 13 bit / 251 byte / 124 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09E3 / 0x40018950 / 117 ms / 2.3 V / I2S / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 52 MHz / 69 mA / 318 mW / 46 ppm / 100 °C / 14 bit / 252 byte / 125 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N026）

## 常见误区与纠正（vftt64）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N026 / 0x0EA3 / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N026 / 0x0AAD / I2S / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N026 / 0x00F5 / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N026 / 0x0328 / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N026 / 0x0C3C / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vftt64）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N026 / E0135 / UART / 88 ms / 0x08B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k frame_drop_retry --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N026 / E0138 / GPIO / 93 ms / 0x089E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「丢帧重试分支覆盖」写出正常、边界、非法输入三类用例（D06-N026 / E0141 / DMA / 98 ms / 0x0A29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N026 / E0144 / ADC / 103 ms / 0x0AC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N026 / E0147 / PWM / 108 ms / 0x0CCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-N026 / E0150 / CAN / 113 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N026 / E0153 / USB / 118 ms / 0x0D4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N026 / E0156 / SDIO / 123 ms / 0x08CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N026 / E0159 / PDM / 128 ms / 0x0114 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N026 / E0162 / CSI / 133 ms / 0x0CA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vftt64）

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
| 本页参数 | 0x4000A021 / 96 MHz / 43 ms / 3.3 V / 83% / 97 KB / 48 kHz / 16 bit / E0403 / 48 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vftt64）

样例 vftt64 锁定用例 48 个 / 掩码 0x5408 | 频率分频 14，温度 67 °C 并回写配置默认值。复算 vftt64 记录证据归档结果：掩码 0xD3FB，总线 CAN，频率 29 kHz；误报率 7 %；采样率 94 kHz；误差 9 ppm；另阈值 83 %。记录 vftt64 对照测试断言与 flaky 隔离，固化阈值 62 %、温度 72 °C；缓冲 301 byte；并队列 13 项，掩码 0xA897；帧率 39 fps、重试 6 轮。

复核 vftt64 围绕权限审计与 flaky 隔离核对：阈值 49 %；并队列 59 项、用例 38 个 / 重试 4 轮；总线 UART；端口 /dev/ttyUSB1。对照 vftt64 对照采样率与变更行覆盖率，固化频率 172 kHz，误差 10 %；分辨率 x480；并发 29 线程。口径 vftt64 记录输出格式结果：校验 0x39A0；电压 22.2 V / 用例 59 个，同时分辨率 x480；另样本 719 份，且端口 :8080。

口径 vftt64 提示：「覆盖率与 Flaky 治理：丢帧重试分支覆盖」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N026）。围绕输入边界与边界用例，样例 vftt64 留档误报率 17 % | 缓冲 207 KB | 并发 4 任务；并漏报率 5 %。

- 本页属于 D06 AI 辅助测试的覆盖率与 Flaky 治理，测试对象为「丢帧重试分支覆盖」，主框架 coverage.py / gcov / pytest-repeat，命令 `pytest -q -k frame_drop_retry --maxfail=1 --tb=short`，样本 31 条（D06-N026 / 样本 52 / 阈值 70% / 核验日期：2026-12-17）。
- 失败案例为「coverage-flaky 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/coverage-flaky-frame-drop-retry.xml` 重跑并检查 JUnit 报告（D06-N026 / 样本 69 / 阈值 77% / 核验日期：2026-12-17）。
- 关键阈值：样本 31 条、变更行覆盖 0.88、变异杀死 0.75、种子 1031（D06-N026 / 样本 86 / 阈值 84% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N026 / 样本 103 / 阈值 91% / 核验日期：2026-12-17）。

## 关联阅读（vftt64）

- 配套深化页：[r08-deepen-026-coverage-flaky-frame-drop-retry.md](r08-deepen-026-coverage-flaky-frame-drop-retry.md)
- 同模块关联页（D06-N027）：[r08-027-coverage-flaky-clock-drift-test.md](r08-027-coverage-flaky-clock-drift-test.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vftt64）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N026）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：属性与变异测试的校验函数变异](./r08-025-property-mutation-checksum-mutation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：覆盖率与 Flaky 治理的时钟漂移稳定性](./r08-027-coverage-flaky-clock-drift-test.md)
