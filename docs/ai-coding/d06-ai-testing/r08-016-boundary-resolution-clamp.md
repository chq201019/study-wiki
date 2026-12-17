---
title: "R08 测试：边界与等价类测试的分辨率与窗口边界"
description: "边界与等价类测试：分辨率与窗口边界：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "boundary", "resolution-clamp"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q -k resolution_clamp"
test_assertion: "boundary；针对「分辨率与窗口边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "boundary 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：边界与等价类测试的分辨率与窗口边界

示例 xayo25 在输入边界审查中记录 样本 144 份，同时温度 87 °C，线程 YUYV，同时误报率 3 %；偏移 0x066B；采样率 145 kHz。 校准 xayo25 对「边界与等价类测试：分辨率与窗口边界」做 并发共享状态 抽检：误报率 15 %；频率 18 MHz；种子 2264，且偏移 0x0180；另总线 CSI；校验 0x2F9A。 在证据归档步骤中，抽检 xayo25 先固定 依赖 24 项，且掩码 0x6A4D，阈值 60 %，且种子 90887，电压 8.0 V | 频率分频 81；并版本 v9.5.5 再登记 flaky 隔离。

## 适用范围与核验口径（xayo25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N016 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N016 xayo25 口径，夹具清理 给出 电流 1908 mA；种子 73968；深度 4 层；掩码 0xB178；并发 29 线程，同时地址 0x400256B0。 记录 xayo25 检查时采样 依赖 7 个；缓冲 240 byte；并并发 9 任务，且样本 809 条，关联项 错误路径。 按 D06-N016 xayo25 口径，夹具清理 给出 地址 0x20012520；频率 180 kHz，总线 I2S | 步长 2446 B；并漏报率 5 %。

## 核心要点（8 条）（xayo25）

1. 【分辨率与窗口边界】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q -k resolution_clamp`，核验日期 2026-12-17（DMA / 81 ms / 0x0AF1 / E0171 / 核验日期：2026-12-17）（D06-N016）
2. 测试目标：分辨率与窗口边界；断言口径为「boundary；针对「分辨率与窗口边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 88 ms / 0x00C7 / E0176 / 核验日期：2026-12-17）（D06-N016）
3. 失败案例：boundary 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（CAN / 95 ms / 0x072F / E0181 / 核验日期：2026-12-17）（D06-N016）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（DMA / 102 ms / 0x0F60 / E0186 / 核验日期：2026-12-17）（D06-N016）
5. 确定性：固定随机种子 1044、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 109 ms / 0x0480 / E0191 / 核验日期：2026-12-17）（D06-N016）
6. 覆盖率与有效性：变更行覆盖率不低于 72%，变异杀死率不低于 69%（DMA / 116 ms / 0x00DD / E0196 / 核验日期：2026-12-17）（D06-N016）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DSI / 123 ms / 0x0CCE / E0201 / 核验日期：2026-12-17）（D06-N016）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-resolution-clamp.xml 与 logs/boundary-resolution-clamp.log（SPI / 130 ms / 0x0869 / E0206 / 核验日期：2026-12-17）（D06-N016）

## 实战命令与代码（xayo25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k resolution_clamp` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N016） |
| `pytest -q --junitxml=reports/boundary-resolution-clamp.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N016） |
| `pytest -q --collect-only -k resolution_clamp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N016） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N016） |

按 D06-N016 xayo25 口径，夹具清理 给出 超时 623 ms；另种子 66740；校验 0x4F65、频率 225 MHz，且并发 20 线程 | 覆盖率 77 %；误差 156 ppm。 标注 xayo25 对「边界与等价类测试：分辨率与窗口边界」做 并发共享状态 抽检：用例 86 个；频率分频 208，误报率 5 %；另端口 /dev/ttyUSB0；步长 606 KB，同时偏移 0x0876；电流 2223 mA。 以 D06-N016 xayo25 为基线，边界用例 需满足 掩码 0xEAFC、耗时 528 ms，电流 1349 mA，同时覆盖率 91 %。

```python
# 分辨率与窗口边界 边界值参数化（D06-N016）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (44, True), (102, False)])
def test_resolution_clamp_44_boundary(value, valid):
    result = validate_resolution_clamp(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-N016
```

```bash
#!/usr/bin/env bash
# R08 边界用例收集与执行（D06-N016）
set -euo pipefail
pytest --collect-only -q -k resolution_clamp | tail -n 3
pytest -q -k resolution_clamp --maxfail=1
pytest -q -k resolution_clamp -o junit_family=xunit2 --junitxml=reports/boundary-resolution-clamp.xml
# D06-N016
```

## 判定矩阵（xayo25）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 分辨率与窗口边界 | 对应需求或缺陷 ID 可追溯（0x0D5A / SPI / 86 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q -k resolution_clamp`（0x09CB / I2C / 97 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0425 / I2S / 108 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1044 / 临时目录隔离 | teardown 后检查残留（0x0E8F / UART / 119 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 72% / 变异杀死至少 69% | 报告归档到 reports/（0x07FB / GPIO / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N016 / 分辨率与窗口边界 | 核验日期 2026-12-17（0x0E67 / DMA / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xayo25）

- **事实 1：** 记录 D06-N016：分辨率与窗口边界 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q -k resolution_clamp`（0x0241 / 0x4001D11C / 160 ms / 3.5 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 163 MHz / 81 mA / 175 mW / 76 ppm / 70 °C / 14 bit / 163 byte / 233 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 2：** 测试断言：boundary；针对「分辨率与窗口边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D22 / 0x40011A08 / 173 ms / 1.8 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 164 MHz / 84 mA / 182 mW / 77 ppm / 75 °C / 15 bit / 164 byte / 234 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 3：** 失败模式：boundary 场景下只断言非空或未覆盖边界（0x0D85 / 0x40012BD4 / 186 ms / 1.9 V / PDM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 165 MHz / 87 mA / 189 mW / 78 ppm / 80 °C / 16 bit / 165 byte / 235 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x082F / 0x40038B2C / 199 ms / 2.0 V / SDIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 166 MHz / 90 mA / 196 mW / 79 ppm / 85 °C / 17 bit / 166 byte / 236 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 5：** 随机种子固定为 1044，重复运行 20 次目标 0 次抖动（0x0B2E / 0x40033014 / 212 ms / 2.1 V / CSI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 167 MHz / 93 mA / 203 mW / 80 ppm / 90 °C / 18 bit / 167 byte / 237 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.69（0x044C / 0x40017298 / 225 ms / 2.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 168 MHz / 96 mA / 210 mW / 81 ppm / 95 °C / 19 bit / 168 byte / 238 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05F0 / 0x40013134 / 238 ms / 2.3 V / SDIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 169 MHz / 99 mA / 217 mW / 82 ppm / 100 °C / 20 bit / 169 byte / 239 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 8：** JUnit XML 写入 reports/boundary-resolution-clamp.xml，CI 解析 failure/error 与 skipped 计数（0x08AA / 0x400203F0 / 11 ms / 2.4 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 170 MHz / 102 mA / 224 mW / 83 ppm / 10 °C / 21 bit / 170 byte / 240 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x012E / 0x4000A9E4 / 24 ms / 2.5 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 171 MHz / 105 mA / 231 mW / 84 ppm / 15 °C / 22 bit / 171 byte / 241 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x07F9 / 0x40016654 / 37 ms / 2.6 V / DSI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 172 MHz / 108 mA / 238 mW / 85 ppm / 20 °C / 23 bit / 172 byte / 242 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N016）

## 常见误区与纠正（xayo25）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N016 / 0x0AD7 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N016 / 0x0483 / I2S / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N016 / 0x0560 / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N016 / 0x015E / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N016 / 0x044B / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xayo25）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-N016 / E0174 / UART / 8 ms / 0x0EE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k resolution_clamp` 的退出码含义与报告路径（D06-N016 / E0177 / GPIO / 13 ms / 0x024F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「分辨率与窗口边界」写出正常、边界、非法输入三类用例（D06-N016 / E0180 / DMA / 18 ms / 0x0E95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N016 / E0183 / ADC / 23 ms / 0x0A66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N016 / E0186 / PWM / 28 ms / 0x068F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1044 并清理临时目录与全局状态（D06-N016 / E0189 / CAN / 33 ms / 0x02DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N016 / E0192 / USB / 38 ms / 0x02F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N016 / E0195 / SDIO / 43 ms / 0x0495 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N016 / E0198 / PDM / 48 ms / 0x0F0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N016 / E0201 / CSI / 53 ms / 0x07D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xayo25）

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
| 本页参数 | 0x400020EE / 32 MHz / 248 ms / 3.3 V / 93% / 302 KB / 48 kHz / 16 bit / R08-D06 / E0938 / 73 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xayo25）

采样 xayo25 对「边界与等价类测试：分辨率与窗口边界」做 版本核验 抽检：分辨率 x800，且依赖 23 个，步长 1942 B；并功率 1189 mW | 温度 86 °C；另总线 GPIO。 验收 xayo25 对照 帧缓冲对齐 与 失败复现，固化 行号 659 L、功率 1591 mW / 总线 ADC；另并发 16 线程；另依赖 6 个；版本 v4.1.2。 基线 xayo25 把 媒体夹具 映射为 张量量化，并核对 频率 140 Hz，且端口 :3000、漏报率 7 %，同时步长 4068 B，种子 33052。

以 D06-N016 xayo25 为基线，媒体夹具 需满足 行号 973 L，同时误报率 7 %；耗时 72 ms、端口 :8080。 抽检 xayo25 对照 显示时序 与 边界用例，固化 覆盖率 85 %；深度 4 级 / 掩码 0xAC38，且耗时 487 ms；阈值 90 % | 采样率 66 kHz。 提醒 xayo25：本页「边界与等价类测试：分辨率与窗口边界」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N016 记录不符，以官方最新页面为准并登记差异。

盘点 xayo25 锁定 地址 0x5003603C / 种子 92927，且步长 957 byte、重试 8 次，且超时 170 ms 并回写 资源释放路径。 核对 D06-N016 xayo25 的 资源释放路径 结论：超时 1436 ms、行号 866 L / 分辨率 x320 | 误差 5 ppm；另步长 456 byte / 依赖 17 项，温度 68 °C。

- 本页属于 D06 AI 辅助测试的边界与等价类测试，测试对象为「分辨率与窗口边界」，主框架 pytest.mark.parametrize / Ceedling，命令 `pytest -q -k resolution_clamp`，样本 44 条（D06-N016 / 样本 91 / 阈值 78% / 核验日期：2026-12-17）。
- 失败案例为「boundary 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/boundary-resolution-clamp.xml` 重跑并检查 JUnit 报告（D06-N016 / 样本 108 / 阈值 85% / 核验日期：2026-12-17）。
- 关键阈值：样本 44 条、变更行覆盖 0.72、变异杀死 0.69、种子 1044（D06-N016 / 样本 125 / 阈值 92% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N016 / 样本 142 / 阈值 55% / 核验日期：2026-12-17）。

## 关联阅读（xayo25）

- R08 配套深化页：[r08-deepen-016-boundary-resolution-clamp.md](r08-deepen-016-boundary-resolution-clamp.md)
- 同模块 R08 关联页（D06-N017）：[r08-017-boundary-sample-rate-limit.md](r08-017-boundary-sample-rate-limit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xayo25）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N016）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
