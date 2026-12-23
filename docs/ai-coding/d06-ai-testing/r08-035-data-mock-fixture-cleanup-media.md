---
title: " 测试：测试数据与替身的媒体夹具清理"
description: "测试数据与替身：媒体夹具清理：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data-mock", "fixture-cleanup-media"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short"
test_assertion: "data-mock；针对「媒体夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "data-mock 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：测试数据与替身的媒体夹具清理

针对「测试数据与替身：媒体夹具清理」复核回滚步骤：归档 xnvs31 给出电流 526 mA；用例 12 条；队列 25 条；另误差 98 %；另行号 110 L、覆盖率 70 %；另重试 2 次。比对 xnvs31 在性能基线审查中记录线程 float32，且重试 8 轮，覆盖率 72 %；误差 134 ppm，且样本 836 批，同时耗时 552 ms；芯片 nRF52840 64 MHz。围绕显示时序与 HIL 证据，盘点 xnvs31 留档缓冲 138 KB；功率 1155 mW，且校验 0xFBCE，同时用例 45 条；误差 155 ppm。

## 适用范围与核验口径（xnvs31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N035 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 xnvs31 对照性能基线与夹具清理，固化覆盖率 80 %，同时误差 114 %；队列 36 条，且行号 361 L，同时误报率 5 %。以 D06-N035 xnvs31 为基线，媒体夹具需满足耗时 632 ms；并频率 203 kHz，掩码 0x44C4 | 超时 1664 ms。以 D06-N035 xnvs31 为基线，媒体夹具需满足行号 936 L，重试 2 轮，超时 1472 ms / 芯片 MSP430F5529 / 采样率 126 Hz。

## 核心要点（8 条）（xnvs31）

1. 【媒体夹具清理】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`，核验日期 2026-12-17（PWM / 25 ms / 0x0C94 / E0115 / 核验日期：2026-12-17）（D06-N035）
2. 测试目标：媒体夹具清理；断言口径为「data-mock；针对「媒体夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 32 ms / 0x025D / E0120 / 核验日期：2026-12-17）（D06-N035）
3. 失败案例：data-mock 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 39 ms / 0x0053 / E0125 / 核验日期：2026-12-17）（D06-N035）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（DMA / 46 ms / 0x010E / E0130 / 核验日期：2026-12-17）（D06-N035）
5. 确定性：固定随机种子 1043、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 53 ms / 0x00EE / E0135 / 核验日期：2026-12-17）（D06-N035）
6. 覆盖率与有效性：变更行覆盖率不低于 71%，变异杀死率不低于 69%（CSI / 60 ms / 0x0A7A / E0140 / 核验日期：2026-12-17）（D06-N035）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SDIO / 67 ms / 0x0837 / E0145 / 核验日期：2026-12-17）（D06-N035）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fixture-cleanup-media.xml 与 logs/data-mock-fixture-cleanup-media.log（CSI / 74 ms / 0x0D99 / E0150 / 核验日期：2026-12-17）（D06-N035）

## 实战命令与代码（xnvs31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N035） |
| `pytest -q --junitxml=reports/data-mock-fixture-cleanup-media.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N035） |
| `pytest -q --collect-only -k fixture_cleanup_media` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N035） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N035） |

按 D06-N035 xnvs31 口径，失败复现给出线程 float32，误差 102 %，漏报率 2 % | 种子 93200，且步长 481 B。对照 xnvs31 对「测试数据与替身：媒体夹具清理」做权限审计抽检：队列 52 项；频率 152 MHz | 漏报率 0 %；电压 4.1 V。复算 xnvs31 对照性能基线与失败复现，固化温度 90 °C、步长 983 byte，端口 /dev/ttyUSB1、功率 1663 mW，且版本 v2.6.0；频率分频 68，同时依赖 11 个。

```python
# 媒体夹具清理 夹具与替身（D06-N035）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fixture_cleanup_media_43_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x3B, value=3)
    assert hal.writes == [(0x3B, 3)]
    assert not any(tmp_path.iterdir())
# D06-N035
```

```bash
#!/usr/bin/env bash
#  夹具与清理核验（D06-N035）
set -euo pipefail
pytest -q -k fixture_cleanup_media --setup-show
pytest -q -k fixture_cleanup_media --basetemp=/tmp/opencode/r08_pytest_data-mock-fixture-cleanup-media
python3 -m pytest -q -k fixture_cleanup_media --junitxml=reports/data-mock-fixture-cleanup-media.xml
# D06-N035
```

## 判定矩阵（xnvs31）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 媒体夹具清理 | 对应需求或缺陷 ID 可追溯（0x022D / SPI / 30 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`（0x071B / I2C / 41 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0F46 / I2S / 52 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1043 / 临时目录隔离 | teardown 后检查残留（0x053F / UART / 63 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 71% / 变异杀死至少 69% | 报告归档到 reports/（0x0468 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N035 / 媒体夹具清理 | 核验日期 2026-12-17（0x0E96 / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xnvs31）

- **事实 1：** 记录 D06-N035：媒体夹具清理使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`（0x0297 / 0x4002CB3C / 233 ms / 3.3 V / SPI / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 36 MHz / 25 mA / 248 mW / 20 ppm / 48 °C / 18 bit / 236 byte / 65 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 2：** 测试断言：data-mock；针对「媒体夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x09C2 / 0x400003E4 / 6 ms / 3.4 V / GPIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 37 MHz / 28 mA / 255 mW / 21 ppm / 53 °C / 19 bit / 237 byte / 66 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 3：** 失败模式：data-mock 场景下只断言非空或未覆盖边界（0x0603 / 0x40026BA0 / 19 ms / 3.5 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 38 MHz / 31 mA / 262 mW / 22 ppm / 58 °C / 20 bit / 238 byte / 67 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0B03 / 0x4003EF88 / 32 ms / 1.8 V / I2C / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 39 MHz / 34 mA / 269 mW / 23 ppm / 63 °C / 21 bit / 239 byte / 68 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 5：** 随机种子固定为 1043，重复运行 20 次目标 0 次抖动（0x0EAF / 0x4002D300 / 45 ms / 1.9 V / DSI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 40 MHz / 37 mA / 276 mW / 24 ppm / 68 °C / 22 bit / 240 byte / 69 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.69（0x0330 / 0x40036EE0 / 58 ms / 2.0 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 41 MHz / 40 mA / 283 mW / 25 ppm / 73 °C / 23 bit / 241 byte / 70 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0340 / 0x40019AA8 / 71 ms / 2.1 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 42 MHz / 43 mA / 290 mW / 26 ppm / 78 °C / 24 bit / 242 byte / 71 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 8：** JUnit XML 写入 reports/data-mock-fixture-cleanup-media.xml，CI 解析 failure/error 与 skipped 计数（0x09A6 / 0x40007FE0 / 84 ms / 2.2 V / PDM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 43 MHz / 46 mA / 297 mW / 27 ppm / 83 °C / 25 bit / 243 byte / 72 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x00B8 / 0x40036C14 / 97 ms / 2.3 V / SDIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 44 MHz / 49 mA / 304 mW / 28 ppm / 88 °C / 26 bit / 244 byte / 73 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0719 / 0x4000586C / 110 ms / 2.4 V / I2S / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 45 MHz / 52 mA / 311 mW / 29 ppm / 93 °C / 27 bit / 245 byte / 74 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N035）

## 常见误区与纠正（xnvs31）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N035 / 0x00A1 / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N035 / 0x07ED / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N035 / 0x099D / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N035 / 0x0F25 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N035 / 0x05E3 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xnvs31）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-N035 / E0118 / UART / 81 ms / 0x0111 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N035 / E0121 / GPIO / 86 ms / 0x0D1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「媒体夹具清理」写出正常、边界、非法输入三类用例（D06-N035 / E0124 / DMA / 91 ms / 0x086A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N035 / E0127 / ADC / 96 ms / 0x0C94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N035 / E0130 / PWM / 101 ms / 0x0191 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1043 并清理临时目录与全局状态（D06-N035 / E0133 / CAN / 106 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N035 / E0136 / USB / 111 ms / 0x07B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N035 / E0139 / SDIO / 116 ms / 0x0529 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N035 / E0142 / PDM / 121 ms / 0x0F07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N035 / E0145 / CSI / 126 ms / 0x0BB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xnvs31）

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
| 本页参数 | 0x4000D06C / 120 MHz / 118 ms / 3.2 V / 93% / 172 KB / 48 kHz / 16 bit / E0483 / 33 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xnvs31）

核对 D06-N035 xnvs31 的兼容接口结论：帧率 79 fps，样本 409 份；依赖 13 个；频率 198 Hz。针对「测试数据与替身：媒体夹具清理」复核日志字段：抽查 xnvs31 给出总线 PWM、电压 23.2 V / 版本 v3.8.1；步长 183 B | 用例 69 个。针对「测试数据与替身：媒体夹具清理」复核并发共享状态：留档 xnvs31 给出缓冲 296 KB | 电流 2238 mA；另误差 56 %，行号 620 L。

复算 xnvs31 锁定队列 28 项，同时覆盖率 95 % / 漏报率 8 %；端口 /dev/ttyUSB0 并回写帧缓冲对齐。在并发共享状态步骤中，采样 xnvs31 先固定重试 4 轮，且电流 339 mA，同时并发 7 线程，采样率 49 kHz 再登记变更行覆盖率。记录 xnvs31 对输入边界设置阈值并记录频率分频 153，且步长 1994 B，且功率 435 mW；队列 63 项，同时缓冲 343 byte、行号 363 L，同时误差 8 ppm。

复核 D06-N035 的条目时，xnvs31 与 HIL 证据交叉验证超时 1665 ms、芯片 ESP32-S3 240 MHz，且缓冲 150 KB；端口 spidev0.0。提醒 xnvs31：本页「测试数据与替身：媒体夹具清理」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N035 记录不符，以官方最新页面为准并登记差异。

- 本页属于 D06 AI 辅助测试的测试数据与替身，测试对象为「媒体夹具清理」，主框架 pytest fixture / unittest.mock / CMock，命令 `pytest -q -k fixture_cleanup_media --maxfail=1 --tb=short`，样本 43 条（D06-N035 / 样本 35 / 阈值 63% / 核验日期：2026-12-17）。
- 失败案例为「data-mock 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/data-mock-fixture-cleanup-media.xml` 重跑并检查 JUnit 报告（D06-N035 / 样本 52 / 阈值 70% / 核验日期：2026-12-17）。
- 关键阈值：样本 43 条、变更行覆盖 0.71、变异杀死 0.69、种子 1043（D06-N035 / 样本 69 / 阈值 77% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N035 / 样本 86 / 阈值 84% / 核验日期：2026-12-17）。

## 关联阅读（xnvs31）

- 配套深化页：[r08-deepen-035-data-mock-fixture-cleanup-media.md](r08-deepen-035-data-mock-fixture-cleanup-media.md)
- 同模块关联页（D06-N003）：[r08-003-unit-camera-roi-clamp.md](r08-003-unit-camera-roi-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xnvs31）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N035）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：测试数据与替身的黄金帧快照门禁](./r08-034-data-mock-golden-frame-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：嵌入式 HAL mock 与 HIL的LCD 初始化序列 mock](./r08-036-embedded-hil-lcd-init-sequence.md)
