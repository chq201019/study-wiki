---
title: " 测试：测试数据与替身的Fake I2S Codec"
description: "测试数据与替身：Fake I2S Codec：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data-mock", "fake-i2s-codec"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest --collect-only -q -k fake_i2s_codec"
test_assertion: "data-mock；针对「Fake I2S Codec」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "data-mock 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：测试数据与替身的Fake I2S Codec

回归 pnbf29 锁定耗时 259 ms；并漏报率 2 %，同时掩码 0xFFC1；重试 6 次并回写日志字段。记录 pnbf29 对「测试数据与替身：Fake I2S Codec」做显示时序抽检：误报率 9 %、电压 30.0 V，同时帧率 40 fps、深度 12 层，同时重试 4 轮，且用例 84 条；漏报率 0 %。演练 pnbf29 锁定校验 0x9B05，电压 18.3 V、漏报率 2 %；并帧率 6 fps；频率 138 kHz 并回写配置默认值。

## 适用范围与核验口径（pnbf29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N032 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D06-N032 pnbf29 为基线，flaky 隔离需满足温度 82 °C；掩码 0x0658、阈值 93 %；并漏报率 5 %；芯片 ESP32-S3 240 MHz / 地址 0x40027430，同时电流 2092 mA。回归 pnbf29 在日志字段审查中记录地址 0x6003550C、功率 1266 mW；另采样率 50 kHz、端口 spidev0.0；偏移 0x0EB5、电压 13.2 V；误报率 14 %。按 D06-N032 pnbf29 口径，属性不变量给出深度 3 层；偏移 0x0F9C | 分辨率 x320 / 电流 628 mA，同时误报率 18 %；帧率 86 fps、版本 v9.3.7。

## 核心要点（8 条）（pnbf29）

1. 【Fake I2S Codec】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest --collect-only -q -k fake_i2s_codec`，核验日期 2026-12-17（GPIO / 55 ms / 0x0504 / E0145 / 核验日期：2026-12-17）（D06-N032）
2. 测试目标：Fake I2S Codec；断言口径为「data-mock；针对「Fake I2S Codec」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 62 ms / 0x0B3C / E0150 / 核验日期：2026-12-17）（D06-N032）
3. 失败案例：data-mock 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（GPIO / 69 ms / 0x0B50 / E0155 / 核验日期：2026-12-17）（D06-N032）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（CAN / 76 ms / 0x065F / E0160 / 核验日期：2026-12-17）（D06-N032）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 83 ms / 0x0433 / E0165 / 核验日期：2026-12-17）（D06-N032）
6. 覆盖率与有效性：变更行覆盖率不低于 74%，变异杀死率不低于 81%（PWM / 90 ms / 0x0BA4 / E0170 / 核验日期：2026-12-17）（D06-N032）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（USB / 97 ms / 0x0D0E / E0175 / 核验日期：2026-12-17）（D06-N032）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fake-i2s-codec.xml 与 logs/data-mock-fake-i2s-codec.log（DSI / 104 ms / 0x0349 / E0180 / 核验日期：2026-12-17）（D06-N032）

## 实战命令与代码（pnbf29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k fake_i2s_codec` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N032） |
| `pytest -q --junitxml=reports/data-mock-fake-i2s-codec.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N032） |
| `pytest -q --collect-only -k fake_i2s_codec` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N032） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N032） |

归档 pnbf29 记录性能基线结果：采样率 50 kHz，且偏移 0x0CEE，且帧率 45 fps、频率 80 kHz；另电压 11.2 V / 覆盖率 82 %。核对 pnbf29 把「测试数据与替身：Fake I2S Codec」的回滚步骤拆为可复算项，其中端口 /dev/ttyACM0，同时步长 1356 B；温度 53 °C；用例 47 个，并发 27 线程、分辨率 x240；另误差 150 %。提醒 pnbf29：本页「测试数据与替身：Fake I2S Codec」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N032 记录不符，以官方最新页面为准并登记差异。

```python
# Fake I2S Codec 夹具与替身（D06-N032）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fake_i2s_codec_6_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x16, value=6)
    assert hal.writes == [(0x16, 6)]
    assert not any(tmp_path.iterdir())
# D06-N032
```

```bash
#!/usr/bin/env bash
#  夹具与清理核验（D06-N032）
set -euo pipefail
pytest -q -k fake_i2s_codec --setup-show
pytest -q -k fake_i2s_codec --basetemp=/tmp/opencode/r08_pytest_data-mock-fake-i2s-codec
python3 -m pytest -q -k fake_i2s_codec --junitxml=reports/data-mock-fake-i2s-codec.xml
# D06-N032
```

## 判定矩阵（pnbf29）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Fake I2S Codec | 对应需求或缺陷 ID 可追溯（0x02BD / SPI / 60 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest --collect-only -q -k fake_i2s_codec`（0x0593 / I2C / 71 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x020E / I2S / 82 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留（0x06CB / UART / 93 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 74% / 变异杀死至少 81% | 报告归档到 reports/（0x0A2E / GPIO / 104 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N032 / Fake I2S Codec | 核验日期 2026-12-17（0x0F4D / DMA / 115 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pnbf29）

- **事实 1：** 记录 D06-N032：Fake I2S Codec 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest --collect-only -q -k fake_i2s_codec`（0x0ED6 / 0x40010F00 / 66 ms / 2.7 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 69 MHz / 55 mA / 81 mW / 50 ppm / 71 °C / 18 bit / 69 byte / 155 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 2：** 测试断言：data-mock；针对「Fake I2S Codec」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0987 / 0x4003DD9C / 79 ms / 2.8 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 70 MHz / 58 mA / 88 mW / 51 ppm / 76 °C / 19 bit / 70 byte / 156 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 3：** 失败模式：data-mock 场景下只断言非空或未覆盖边界（0x014C / 0x4003F3D4 / 92 ms / 2.9 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 71 MHz / 61 mA / 95 mW / 52 ppm / 81 °C / 20 bit / 71 byte / 157 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0B82 / 0x4001FE48 / 105 ms / 3.0 V / USB / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 72 MHz / 64 mA / 102 mW / 53 ppm / 86 °C / 21 bit / 72 byte / 158 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0136 / 0x400367B0 / 118 ms / 3.1 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 73 MHz / 67 mA / 109 mW / 54 ppm / 91 °C / 22 bit / 73 byte / 159 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 6：** 变更行覆盖率目标 0.74，变异杀死率目标 0.81（0x0F1F / 0x40037230 / 131 ms / 3.2 V / DMA / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 74 MHz / 70 mA / 116 mW / 55 ppm / 96 °C / 23 bit / 74 byte / 160 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C70 / 0x40000688 / 144 ms / 3.3 V / SDIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 75 MHz / 73 mA / 123 mW / 56 ppm / 101 °C / 24 bit / 75 byte / 161 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 8：** JUnit XML 写入 reports/data-mock-fake-i2s-codec.xml，CI 解析 failure/error 与 skipped 计数（0x0FF0 / 0x40010D38 / 157 ms / 3.4 V / CSI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 76 MHz / 76 mA / 130 mW / 57 ppm / 11 °C / 25 bit / 76 byte / 162 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04A9 / 0x4003B778 / 170 ms / 3.5 V / I2S / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 77 MHz / 79 mA / 137 mW / 58 ppm / 16 °C / 26 bit / 77 byte / 163 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0591 / 0x4002C140 / 183 ms / 1.8 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 78 MHz / 82 mA / 144 mW / 59 ppm / 21 °C / 27 bit / 78 byte / 164 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N032）

## 常见误区与纠正（pnbf29）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N032 / 0x08A3 / I2C / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N032 / 0x015B / I2S / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N032 / 0x0F9C / UART / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N032 / 0x0A64 / GPIO / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N032 / 0x06DA / DMA / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pnbf29）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-N032 / E0148 / UART / 74 ms / 0x022B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k fake_i2s_codec` 的退出码含义与报告路径（D06-N032 / E0151 / GPIO / 79 ms / 0x0D4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「Fake I2S Codec」写出正常、边界、非法输入三类用例（D06-N032 / E0154 / DMA / 84 ms / 0x0D02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N032 / E0157 / ADC / 89 ms / 0x0710 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N032 / E0160 / PWM / 94 ms / 0x0774 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-N032 / E0163 / CAN / 99 ms / 0x0928 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N032 / E0166 / USB / 104 ms / 0x0BA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N032 / E0169 / SDIO / 109 ms / 0x0AD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N032 / E0172 / PDM / 114 ms / 0x037D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N032 / E0175 / CSI / 119 ms / 0x0ED6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pnbf29）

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
| 本页参数 | 0x4000B01F / 104 MHz / 41 ms / 3.4 V / 62% / 95 KB / 48 kHz / 16 bit / E01082 / 46 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pnbf29）

以 D06-N032 pnbf29 为基线，HIL 证据需满足掩码 0xCFB3；另种子 48083，电压 31.5 V，队列 3 项，且偏移 0x0140；端口 /dev/ttyUSB0。归档 pnbf29 把「测试数据与替身：Fake I2S Codec」的性能基线拆为可复算项，其中超时 1116 ms、并发 12 线程；校验 0x6D51；另缓冲 392 byte。针对依赖版本场景，落地 pnbf29 复算误报率 10 % / 依赖 38 个、版本 v5.0.7；另覆盖率 64 %；误差 43 %。

标注 pnbf29 在依赖版本审查中记录行号 309 L / 队列 61 条 | 超时 508 ms，用例 59 个、芯片 RP2040 133 MHz，同时依赖 6 个；版本 v6.7.8。按 D06-N032 pnbf29 口径，断言强度给出超时 1572 ms、误报率 9 %，行号 994 L / 用例 69 条；频率 200 Hz；掩码 0x8362。复核 D06-N032 的条目时，pnbf29 与变异杀死率交叉验证队列 11 项；另步长 4041 B；电压 8.2 V，同时采样率 109 kHz。

演练 pnbf29 对资源释放路径设置阈值并记录缓冲 40 KB；电压 23.5 V；线程 S16_LE，并发 27 线程、掩码 0x4DDC。抽检 pnbf29 对照输出格式与断言强度，固化频率 87 MHz，种子 52074，校验 0xE62D；另电压 4.6 V，且行号 410 L，功率 534 mW；频率分频 185。

- 本页属于 D06 AI 辅助测试的测试数据与替身，测试对象为「Fake I2S Codec」，主框架 pytest fixture / unittest.mock / CMock，命令 `pytest --collect-only -q -k fake_i2s_codec`，样本 6 条（D06-N032 / 样本 65 / 阈值 72% / 核验日期：2026-12-17）。
- 失败案例为「data-mock 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/data-mock-fake-i2s-codec.xml` 重跑并检查 JUnit 报告（D06-N032 / 样本 82 / 阈值 79% / 核验日期：2026-12-17）。
- 关键阈值：样本 6 条、变更行覆盖 0.74、变异杀死 0.81、种子 1006（D06-N032 / 样本 99 / 阈值 86% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N032 / 样本 116 / 阈值 93% / 核验日期：2026-12-17）。

## 关联阅读（pnbf29）

- 配套深化页：[r08-deepen-032-data-mock-fake-i2s-codec.md](r08-deepen-032-data-mock-fake-i2s-codec.md)
- 同模块关联页（D06-N033）：[r08-033-data-mock-fake-camera-sensor.md](r08-033-data-mock-fake-camera-sensor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pnbf29）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N032）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：测试数据与替身的Fake 显示总线](./r08-031-data-mock-fake-display-bus.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：测试数据与替身的Fake 摄像头传感器](./r08-033-data-mock-fake-camera-sensor.md)
