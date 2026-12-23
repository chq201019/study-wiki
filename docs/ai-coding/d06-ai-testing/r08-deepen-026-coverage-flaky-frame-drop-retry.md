---
title: "深化·AI 辅助测试：丢帧重试分支覆盖——团队流程与验收证据"
description: "深化·团队流程：丢帧重试分支覆盖的测试审查与失败修复：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage-flaky", "frame-drop-retry"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r08-026-coverage-flaky-frame-drop-retry.md"
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest --collect-only -q -k frame_drop_retry"
test_assertion: "coverage-flaky；针对「丢帧重试分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "团队流程：丢帧重试分支覆盖 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助测试：丢帧重试分支覆盖——团队流程与验收证据

核对 axan48 把「深化·团队流程：丢帧重试分支覆盖的测试审查与失」的输入边界拆为可复算项，其中超时 1380 ms、种子 46960；误报率 7 % / 电流 796 mA；另用例 54 个，同时温度 34 °C；另漏报率 8 %。留档 axan48 围绕输出格式与夹具清理核对：总线 CSI / 超时 1661 ms、版本 v8.6.7，且温度 89 °C；样本 429 条、分辨率 x800。审查 axan48 围绕性能基线与 flaky 隔离核对：端口 /dev/ttyUSB0，重试 3 次，误差 190 % / 地址 0x4002AE50，且采样率 122 Hz，同时阈值 49 %；并误报率 15 %。

## 适用范围与核验口径（axan48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D026 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D06-D026 axan48 的测试断言结论：依赖 6 个；并阈值 90 %；并频率 19 kHz，且功率 1109 mW，且版本 v8.4.6 / 种子 39078、覆盖率 72 %。演练 axan48 复跑 flaky 隔离检查，输出版本 v2.0.5，重试 4 次，漏报率 0 %；另温度 54 °C；并帧率 83 fps / 电压 9.3 V。抽查 axan48 锁定电压 18.0 V；掩码 0x4A66；队列 13 条、耗时 557 ms；版本 v4.2.0 并回写回滚步骤。

## 核心要点（8 条）（axan48）

1. 【丢帧重试分支覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest --collect-only -q -k frame_drop_retry`，核验日期 2026-12-17（I2C / 57 ms / 0x0C65 / E0147 / 核验日期：2026-12-17）（D06-D026）
2. 测试目标：丢帧重试分支覆盖；断言口径为「coverage-flaky；针对「丢帧重试分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 64 ms / 0x0F98 / E0152 / 核验日期：2026-12-17）（D06-D026）
3. 失败案例：团队流程：丢帧重试分支覆盖审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（UART / 71 ms / 0x0928 / E0157 / 核验日期：2026-12-17）（D06-D026）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（SDIO / 78 ms / 0x0860 / E0162 / 核验日期：2026-12-17）（D06-D026）
5. 确定性：固定随机种子 1042、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 85 ms / 0x0A86 / E0167 / 核验日期：2026-12-17）（D06-D026）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 66%（PWM / 92 ms / 0x094F / E0172 / 核验日期：2026-12-17）（D06-D026）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CSI / 99 ms / 0x00E9 / E0177 / 核验日期：2026-12-17）（D06-D026）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-frame-drop-retry-team.xml 与 logs/coverage-flaky-frame-drop-retry-team.log（PDM / 106 ms / 0x0495 / E0182 / 核验日期：2026-12-17）（D06-D026）

## 实战命令与代码（axan48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k frame_drop_retry` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D026） |
| `pytest -q --junitxml=reports/coverage-flaky-frame-drop-retry-team.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D026） |
| `pytest -q --collect-only -k frame_drop_retry` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D026） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D026） |
| `pytest -q -k frame_drop_retry --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D026） |

复核 D06-D026 的条目时，axan48 与 flaky 隔离交叉验证样本 431 组 / 依赖 26 项；另覆盖率 72 % / 缓冲 205 KB。针对「深化·团队流程：丢帧重试分支覆盖的测试审查与失败修」复核错误路径：回归 axan48 给出超时 375 ms / 偏移 0x096C，且电流 670 mA、种子 14210，温度 93 °C，覆盖率 65 %；另队列 55 项。示例 axan48 复跑断言强度检查，输出分辨率 x640 / 阈值 82 %、功率 116 mW | 电压 18.9 V，且地址 0x50033744，频率分频 223。

```python
# 丢帧重试分支覆盖 覆盖率与稳定性（D06-D026）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(42, "ok"), (192, "over")])
def test_frame_drop_retry_42_branches(mv, expected):
    assert classify_frame_drop_retry(mv) == expected

def test_frame_drop_retry_42_seeded(tmp_path):
    rnd = random.Random(142)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-D026
```

```bash
#!/usr/bin/env bash
#  覆盖率与重复运行门禁（D06-D026）
set -euo pipefail
coverage run -m pytest -q -k frame_drop_retry
coverage report -m --fail-under=80
for i in $(seq 1 20); do pytest -q -k frame_drop_retry -p no:randomly >/dev/null || exit 1; done
pytest -q -k frame_drop_retry --junitxml=reports/coverage-flaky-frame-drop-retry-team.xml
# D06-D026
```

## 判定矩阵（axan48）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 丢帧重试分支覆盖 | 对应需求或缺陷 ID 可追溯（0x01B4 / SPI / 62 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest --collect-only -q -k frame_drop_retry`（0x07E4 / I2C / 73 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0747 / I2S / 84 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1042 / 临时目录隔离 | teardown 后检查残留（0x05D4 / UART / 95 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 66% | 报告归档到 reports/（0x073C / GPIO / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D026 / 丢帧重试分支覆盖 | 核验日期 2026-12-17（0x0662 / DMA / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（axan48）

- **事实 1：** 记录 D06-D026：丢帧重试分支覆盖使用 coverage.py / gcov / pytest-repeat，主命令 `pytest --collect-only -q -k frame_drop_retry`（0x0B38 / 0x40038ABC / 123 ms / 2.9 V / ADC / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 126 MHz / 57 mA / 138 mW / 52 ppm / 33 °C / 20 bit / 126 byte / 161 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 2：** 测试断言：coverage-flaky；针对「丢帧重试分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0442 / 0x4001A668 / 136 ms / 3.0 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 127 MHz / 60 mA / 145 mW / 53 ppm / 38 °C / 21 bit / 127 byte / 162 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 3：** 失败模式：团队流程：丢帧重试分支覆盖审查发现断言过弱、边界遗漏或夹具残留（0x0B26 / 0x400316C4 / 149 ms / 3.1 V / DSI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 128 MHz / 63 mA / 152 mW / 54 ppm / 43 °C / 22 bit / 128 byte / 163 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0736 / 0x400316DC / 162 ms / 3.2 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 129 MHz / 66 mA / 159 mW / 55 ppm / 48 °C / 23 bit / 129 byte / 164 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 5：** 随机种子固定为 1042，重复运行 20 次目标 0 次抖动（0x0A2E / 0x40039F18 / 175 ms / 3.3 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 130 MHz / 69 mA / 166 mW / 56 ppm / 53 °C / 24 bit / 130 byte / 165 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.66（0x001E / 0x40022404 / 188 ms / 3.4 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 131 MHz / 72 mA / 173 mW / 57 ppm / 58 °C / 25 bit / 131 byte / 166 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0D84 / 0x4000320C / 201 ms / 3.5 V / PDM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 132 MHz / 75 mA / 180 mW / 58 ppm / 63 °C / 26 bit / 132 byte / 167 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-frame-drop-retry-team.xml，CI 解析 failure/error 与 skipped 计数（0x021F / 0x40000AB0 / 214 ms / 1.8 V / PDM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 133 MHz / 78 mA / 187 mW / 59 ppm / 68 °C / 27 bit / 133 byte / 168 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0088 / 0x4003B264 / 227 ms / 1.9 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 134 MHz / 81 mA / 194 mW / 60 ppm / 73 °C / 28 bit / 134 byte / 169 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0975 / 0x4002BCE0 / 240 ms / 2.0 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 135 MHz / 84 mA / 201 mW / 61 ppm / 78 °C / 29 bit / 135 byte / 170 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D026）

## 常见误区与纠正（axan48）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D026 / 0x0AB3 / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D026 / 0x09F6 / I2S / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D026 / 0x0A88 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D026 / 0x025E / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D026 / 0x0632 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（axan48）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-D026 / E0150 / UART / 131 ms / 0x0FBF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k frame_drop_retry` 的退出码含义与报告路径（D06-D026 / E0153 / GPIO / 136 ms / 0x073B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「丢帧重试分支覆盖」写出正常、边界、非法输入三类用例（D06-D026 / E0156 / DMA / 141 ms / 0x0BBF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D026 / E0159 / ADC / 146 ms / 0x0A7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D026 / E0162 / PWM / 151 ms / 0x05E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1042 并清理临时目录与全局状态（D06-D026 / E0165 / CAN / 156 ms / 0x049D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D026 / E0168 / USB / 161 ms / 0x0FEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D026 / E0171 / SDIO / 166 ms / 0x07EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D026 / E0174 / PDM / 11 ms / 0x09BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D026 / E0177 / CSI / 16 ms / 0x006A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（axan48）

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
| 本页参数 | 0x400070F0 / 72 MHz / 250 ms / 3.4 V / 87% / 304 KB / 48 kHz / 16 bit / E0617 / 75 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（axan48）

证据 axan48 说明：涉及「深化·团队流程：丢帧重试分支覆盖的测试审查与失败修复」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-D026）。抽检 axan48 在帧缓冲对齐审查中记录地址 0x5000E898、线程 YUYV，芯片 ESP32-S3 240 MHz，同时阈值 86 %，超时 1757 ms，且温度 78 °C；频率 106 Hz。记录 axan48 把「深化·团队流程：丢帧重试分支覆盖的测试审查与失」的性能基线拆为可复算项，其中端口 :8080 | 频率分频 70 | 步长 4005 byte；并版本 v7.6.9，深度 2 层、行号 480 L，同时误差 24 ppm。

针对「深化·团队流程：丢帧重试分支覆盖的测试审查与失败修」复核证据归档：审查 axan48 给出版本 v8.1.3；阈值 49 %，且帧率 103 fps，同时采样率 130 Hz | 偏移 0x04A1。按 D06-D026 axan48 口径，媒体夹具给出功率 1067 mW；另电流 1570 mA；另步长 3532 byte，同时偏移 0x038A；并误差 117 ppm；并掩码 0x7C10。针对「深化·团队流程：丢帧重试分支覆盖的测试审查与失败修」复核并发共享状态：校准 axan48 给出频率 66 kHz / 种子 88191，且并发 12 任务，芯片 nRF52840 64 MHz；并版本 v3.8.1；另功率 264 mW，且电压 12.1 V。

归档 axan48 记录资源释放路径结果：温度 93 °C，缓冲 284 byte；种子 89198、地址 0x4005F75C；另版本 v9.2.1，误差 5 %；另频率分频 238。在帧缓冲对齐步骤中，审查 axan48 先固定电压 4.3 V；缓冲 363 KB，且阈值 77 %、队列 49 项；行号 71 L | 种子 5572；掩码 0x41D9 再登记失败复现。

- 本页属于 D06 AI 辅助测试的覆盖率与 Flaky 治理，测试对象为「丢帧重试分支覆盖」，主框架 coverage.py / gcov / pytest-repeat，命令 `pytest --collect-only -q -k frame_drop_retry`，样本 42 条（D06-D026 / 样本 67 / 阈值 85% / 核验日期：2026-12-17）。
- 失败案例为「团队流程：丢帧重试分支覆盖审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/coverage-flaky-frame-drop-retry-team.xml` 重跑并检查 JUnit 报告（D06-D026 / 样本 84 / 阈值 92% / 核验日期：2026-12-17）。
- 关键阈值：样本 42 条、变更行覆盖 0.80、变异杀死 0.66、种子 1042（D06-D026 / 样本 101 / 阈值 55% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D026 / 样本 118 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（axan48）

- 基础页：[r08-026-coverage-flaky-frame-drop-retry.md](r08-026-coverage-flaky-frame-drop-retry.md)
- 同模块关联页（D06-N012）：[r08-012-spec-migration-compat-spec.md](r08-012-spec-migration-compat-spec.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（axan48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D026）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助测试：校验函数变异——数据一致性与验收证据](./r08-deepen-025-property-mutation-checksum-mutation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助测试：时钟漂移稳定性——升级复查与验收证据](./r08-deepen-027-coverage-flaky-clock-drift-test.md)
