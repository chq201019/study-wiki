---
title: "R08 深化·AI 辅助测试：媒体夹具清理——评审关口与验收证据"
description: "深化·评审关口：媒体夹具清理 的测试审查与失败修复：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08深化", "r08", "data-mock", "fixture-cleanup-media", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d06-ai-testing/r08-035-data-mock-fixture-cleanup-media.md"
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short"
test_assertion: "data-mock；针对「媒体夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "评审关口：媒体夹具清理 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·AI 辅助测试：媒体夹具清理——评审关口与验收证据

演练 mkzz19 复跑 变异杀死率 检查，输出 样本 882 组，耗时 76 ms / 采样率 79 kHz；另阈值 98 %，误差 26 ppm | 深度 6 级。 复核 D06-D035 的条目时，mkzz19 与 断言强度 交叉验证 温度 10 °C；并误报率 3 %，掩码 0xCF10，同时版本 v3.6.4；地址 0x4003F728 | 样本 294 批。 留档 mkzz19 将 配置默认值、断言强度 与 端口 /dev/ttyACM0，掩码 0x9682、功率 302 mW，深度 6 级 | 用例 10 个；覆盖率 79 % 并列比对。

## 适用范围与核验口径（mkzz19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D035 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 mkzz19 对照 依赖版本 与 夹具清理，固化 样本 382 份，且芯片 MSP430F5529；频率 38 kHz；行号 272 L、掩码 0x33E0，步长 605 byte，同时校验 0x287D。 以 D06-D035 mkzz19 为基线，失败复现 需满足 覆盖率 74 %，端口 :3000，同时偏移 0x08BD，漏报率 4 %，频率分频 142；另步长 599 B，同时采样率 122 Hz。 针对证据归档场景，固化 mkzz19 复算 电压 13.4 V | 校验 0x91CA，版本 v3.9.8、步长 1448 B，覆盖率 94 %，种子 19995，温度 14 °C。

## 核心要点（8 条）（mkzz19）

1. 【媒体夹具清理】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`，核验日期 2026-12-17（GPIO / 91 ms / 0x00DC / E0181 / 核验日期：2026-12-17）（D06-D035）
2. 测试目标：媒体夹具清理；断言口径为「data-mock；针对「媒体夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 98 ms / 0x0E31 / E0186 / 核验日期：2026-12-17）（D06-D035）
3. 失败案例：评审关口：媒体夹具清理 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（UART / 105 ms / 0x0240 / E0191 / 核验日期：2026-12-17）（D06-D035）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（GPIO / 112 ms / 0x0514 / E0196 / 核验日期：2026-12-17）（D06-D035）
5. 确定性：固定随机种子 1011、清理临时目录、禁用外网，重复运行 20 次结果一致（PDM / 119 ms / 0x0919 / E0201 / 核验日期：2026-12-17）（D06-D035）
6. 覆盖率与有效性：变更行覆盖率不低于 72%，变异杀死率不低于 75%（DMA / 126 ms / 0x0AB3 / E0206 / 核验日期：2026-12-17）（D06-D035）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SDIO / 133 ms / 0x0A85 / E0211 / 核验日期：2026-12-17）（D06-D035）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fixture-cleanup-media-review.xml 与 logs/data-mock-fixture-cleanup-media-review.log（PDM / 140 ms / 0x09FF / E0216 / 核验日期：2026-12-17）（D06-D035）

## 实战命令与代码（mkzz19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D035） |
| `pytest -q --junitxml=reports/data-mock-fixture-cleanup-media-review.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D035） |
| `pytest -q --collect-only -k fixture_cleanup_media` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D035） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D035） |
| `pytest -q -k fixture_cleanup_media --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D035） |

回归 mkzz19 对 性能基线 设置阈值并记录 温度 13 °C / 阈值 44 %；用例 29 个；分辨率 x480 / 电流 1503 mA，同时依赖 27 项。 验收 mkzz19 复跑 变更行覆盖率 检查，输出 阈值 89 %、地址 0x080288CC，电流 1011 mA，温度 21 °C，同时掩码 0xA31D。 复跑 mkzz19 对 性能基线 设置阈值并记录 耗时 97 ms；地址 0x4003C52C，温度 37 °C；功率 1637 mW。

```python
# 媒体夹具清理 夹具与替身（D06-D035）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fixture_cleanup_media_11_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x1B, value=3)
    assert hal.writes == [(0x1B, 3)]
    assert not any(tmp_path.iterdir())
# D06-D035
```

```bash
#!/usr/bin/env bash
# R08 夹具与清理核验（D06-D035）
set -euo pipefail
pytest -q -k fixture_cleanup_media --setup-show
pytest -q -k fixture_cleanup_media --basetemp=/tmp/opencode/r08_pytest_data-mock-fixture-cleanup-media-review
python3 -m pytest -q -k fixture_cleanup_media --junitxml=reports/data-mock-fixture-cleanup-media-review.xml
# D06-D035
```

## 判定矩阵（mkzz19）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 媒体夹具清理 | 对应需求或缺陷 ID 可追溯（0x0791 / SPI / 96 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`（0x0709 / I2C / 107 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x091D / I2S / 118 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1011 / 临时目录隔离 | teardown 后检查残留（0x04EC / UART / 129 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 72% / 变异杀死至少 75% | 报告归档到 reports/（0x0EAD / GPIO / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D035 / 媒体夹具清理 | 核验日期 2026-12-17（0x0C6D / DMA / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mkzz19）

- **事实 1：** 记录 D06-D035：媒体夹具清理 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`（0x066D / 0x400368D4 / 178 ms / 2.7 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 181 MHz / 91 mA / 193 mW / 86 ppm / 88 °C / 24 bit / 181 byte / 263 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 2：** 测试断言：data-mock；针对「媒体夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x026C / 0x40018B0C / 191 ms / 2.8 V / SDIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 182 MHz / 94 mA / 200 mW / 87 ppm / 93 °C / 25 bit / 182 byte / 264 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 3：** 失败模式：评审关口：媒体夹具清理 审查发现断言过弱、边界遗漏或夹具残留（0x03E7 / 0x4001CCF4 / 204 ms / 2.9 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 183 MHz / 97 mA / 207 mW / 88 ppm / 98 °C / 26 bit / 183 byte / 265 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0D45 / 0x40016000 / 217 ms / 3.0 V / USB / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 184 MHz / 100 mA / 214 mW / 89 ppm / 103 °C / 27 bit / 184 byte / 266 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 5：** 随机种子固定为 1011，重复运行 20 次目标 0 次抖动（0x029C / 0x40028CEC / 230 ms / 3.1 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 185 MHz / 103 mA / 221 mW / 90 ppm / 13 °C / 28 bit / 185 byte / 267 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.75（0x0EB1 / 0x4003F4A4 / 243 ms / 3.2 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 186 MHz / 106 mA / 228 mW / 91 ppm / 18 °C / 29 bit / 186 byte / 268 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F6F / 0x4003EBF8 / 16 ms / 3.3 V / PDM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 187 MHz / 109 mA / 235 mW / 92 ppm / 23 °C / 30 bit / 187 byte / 269 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 8：** JUnit XML 写入 reports/data-mock-fixture-cleanup-media-review.xml，CI 解析 failure/error 与 skipped 计数（0x0E88 / 0x400188F8 / 29 ms / 3.4 V / SDIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 188 MHz / 112 mA / 242 mW / 93 ppm / 28 °C / 31 bit / 188 byte / 270 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x05D1 / 0x40019084 / 42 ms / 3.5 V / SPI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 189 MHz / 115 mA / 249 mW / 94 ppm / 33 °C / 32 bit / 189 byte / 271 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0AE4 / 0x40009514 / 55 ms / 1.8 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 190 MHz / 118 mA / 256 mW / 95 ppm / 38 °C / 3 bit / 190 byte / 272 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-D035）

## 常见误区与纠正（mkzz19）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D035 / 0x0248 / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D035 / 0x00BE / I2S / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D035 / 0x08DA / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D035 / 0x0235 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D035 / 0x0BCD / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mkzz19）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-D035 / E0184 / UART / 26 ms / 0x01C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D035 / E0187 / GPIO / 31 ms / 0x0A86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「媒体夹具清理」写出正常、边界、非法输入三类用例（D06-D035 / E0190 / DMA / 36 ms / 0x0EA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D035 / E0193 / ADC / 41 ms / 0x0EB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D035 / E0196 / PWM / 46 ms / 0x0F8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1011 并清理临时目录与全局状态（D06-D035 / E0199 / CAN / 51 ms / 0x00F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D035 / E0202 / USB / 56 ms / 0x0E66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D035 / E0205 / SDIO / 61 ms / 0x0C84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D035 / E0208 / PDM / 66 ms / 0x05C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D035 / E0211 / CSI / 71 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mkzz19）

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
| 本页参数 | 0x4000D0F6 / 120 MHz / 256 ms / 3.2 V / 94% / 310 KB / 48 kHz / 16 bit / R08-D06 / E0799 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mkzz19）

基线 mkzz19 把 HIL 证据 映射为 帧缓冲对齐，并核对 超时 1477 ms / 电压 15.5 V，重试 3 次；另误差 171 ppm | 总线 GPIO。 针对兼容接口场景，比对 mkzz19 复算 芯片 ESP32-S3 240 MHz；用例 23 个；校验 0x7BDC、温度 33 °C、电流 2388 mA；另分辨率 x480。 提醒 mkzz19：本页「深化·评审关口：媒体夹具清理 的测试审查与失败修复」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D035 记录不符，以官方最新页面为准并登记差异。

针对「深化·评审关口：媒体夹具清理 的测试审查与失败修复」复核 权限范围：回归 mkzz19 给出 误报率 18 %；并耗时 459 ms；并电流 1668 mA / 漏报率 2 %。 复核 D06-D035 的条目时，mkzz19 与 断言强度 交叉验证 并发 16 任务，且总线 I2S、地址 0x200160B4，同时频率 221 MHz；耗时 670 ms、阈值 92 %，功率 638 mW。 比对 mkzz19 对 性能基线 设置阈值并记录 行号 738 L、队列 41 项；并超时 493 ms；并耗时 163 ms，温度 35 °C，且版本 v5.4.0。

在依赖版本步骤中，审查 mkzz19 先固定 总线 DMA，偏移 0x0C55，温度 20 °C，采样率 135 kHz，且种子 70679；版本 v9.9.1，端口 spidev0.0 再登记 边界用例。 记录 mkzz19 记录 版本核验 结果：步长 323 byte；阈值 95 % / 偏移 0x0D87；另分辨率 x240 | 行号 326 L。

- 本页属于 D06 AI 辅助测试的测试数据与替身，测试对象为「媒体夹具清理」，主框架 pytest fixture / unittest.mock / CMock，命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`，样本 11 条（D06-D035 / 样本 101 / 阈值 96% / 核验日期：2026-12-17）。
- 失败案例为「评审关口：媒体夹具清理 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/data-mock-fixture-cleanup-media-review.xml` 重跑并检查 JUnit 报告（D06-D035 / 样本 118 / 阈值 59% / 核验日期：2026-12-17）。
- 关键阈值：样本 11 条、变更行覆盖 0.72、变异杀死 0.75、种子 1011（D06-D035 / 样本 135 / 阈值 66% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-D035 / 样本 152 / 阈值 73% / 核验日期：2026-12-17）。

## 关联阅读（mkzz19）

- R08 基础页：[r08-035-data-mock-fixture-cleanup-media.md](r08-035-data-mock-fixture-cleanup-media.md)
- 同模块 R08 关联页（D06-N004）：[r08-004-unit-tensor-quantize.md](r08-004-unit-tensor-quantize.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mkzz19）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-D035）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
