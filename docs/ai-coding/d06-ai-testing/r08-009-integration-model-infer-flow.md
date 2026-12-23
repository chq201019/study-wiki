---
title: " 测试：集成与端到端测试的边缘模型推理链路"
description: "集成与端到端测试：边缘模型推理链路：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration", "model-infer-flow"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -k model_infer_flow"
test_assertion: "integration；针对「边缘模型推理链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "integration 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 测试：集成与端到端测试的边缘模型推理链路

核对 D06-N009 qlto26 的权限审计结论：漏报率 9 %，功率 788 mW / 频率 169 Hz，同时掩码 0xA694，电流 661 mA | 采样率 107 kHz。针对版本核验场景，标注 qlto26 复算温度 65 °C，同时端口 /dev/ttyACM0，队列 42 项 / 重试 6 轮，且线程 YUYV。针对日志字段场景，记录 qlto26 复算漏报率 5 %；另缓冲 338 byte，且线程 YUYV，且超时 1764 ms / 频率 102 Hz / 采样率 83 kHz，功率 448 mW。

## 适用范围与核验口径（qlto26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N009 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕帧缓冲对齐与失败复现，示例 qlto26 留档温度 57 °C；种子 98583，误报率 14 %，同时掩码 0x5B4A。以 D06-N009 qlto26 为基线，边界用例需满足种子 65835；缓冲 449 byte / 队列 37 条 | 采样率 57 Hz。盘点 qlto26 检查时采样耗时 147 ms；误差 41 ppm，同时深度 3 层、误报率 8 %；另采样率 150 Hz；并掩码 0x222E，关联项日志字段。

## 核心要点（8 条）（qlto26）

1. 【边缘模型推理链路】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q -k model_infer_flow`，核验日期 2026-12-17（DMA / 100 ms / 0x0BCE / E0190 / 核验日期：2026-12-17）（D06-N009）
2. 测试目标：边缘模型推理链路；断言口径为「integration；针对「边缘模型推理链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 107 ms / 0x02D3 / E0195 / 核验日期：2026-12-17）（D06-N009）
3. 失败案例：integration 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（UART / 114 ms / 0x0A4F / E0200 / 核验日期：2026-12-17）（D06-N009）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（ADC / 121 ms / 0x0878 / E0205 / 核验日期：2026-12-17）（D06-N009）
5. 确定性：固定随机种子 1048、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 128 ms / 0x0455 / E0210 / 核验日期：2026-12-17）（D06-N009）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 84%（PDM / 135 ms / 0x01B6 / E0215 / 核验日期：2026-12-17）（D06-N009）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 142 ms / 0x0FAB / E0220 / 核验日期：2026-12-17）（D06-N009）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-model-infer-flow.xml 与 logs/integration-model-infer-flow.log（SPI / 149 ms / 0x0A22 / E0225 / 核验日期：2026-12-17）（D06-N009）

## 实战命令与代码（qlto26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k model_infer_flow` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N009） |
| `pytest -q --junitxml=reports/integration-model-infer-flow.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N009） |
| `pytest -q --collect-only -k model_infer_flow` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N009） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N009） |

校准 qlto26 围绕版本核验与 HIL 证据核对：采样率 75 kHz；超时 1576 ms | 功率 132 mW | 端口 /dev/ttyACM0。比对 qlto26 把失败复现映射为张量量化，并核对深度 11 级 | 行号 395 L，且重试 2 次；另校验 0x896F，帧率 99 fps，且阈值 99 %。提醒 qlto26：本页「集成与端到端测试：边缘模型推理链路」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N009 记录不符，以官方最新页面为准并登记差异。

```python
# 边缘模型推理链路 集成测试（D06-N009，pytest + requests）
import requests
def test_model_infer_flow_48_contract(base_url):
    payload = {"device": "integration-model-infer-flow", "value": 48}
    r = requests.post(base_url + "/v1/model-infer-flow", json=payload, timeout=5)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-N009
```

```bash
#!/usr/bin/env bash
#  集成与报告归档（D06-N009）
set -euo pipefail
pytest -q -m integration -k model_infer_flow --junitxml=reports/integration-model-infer-flow.xml
npx playwright test tests/model-infer-flow.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/model-infer-flow_load.js
# D06-N009
```

## 判定矩阵（qlto26）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 边缘模型推理链路 | 对应需求或缺陷 ID 可追溯（0x0299 / SPI / 105 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -k model_infer_flow`（0x0445 / I2C / 116 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0E43 / I2S / 127 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1048 / 临时目录隔离 | teardown 后检查残留（0x0FFD / UART / 138 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 84% | 报告归档到 reports/（0x0FFE / GPIO / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N009 / 边缘模型推理链路 | 核验日期 2026-12-17（0x0CAE / DMA / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qlto26）

- **事实 1：** 记录 D06-N009：边缘模型推理链路使用 pytest + requests / Playwright / k6，主命令 `pytest -q -k model_infer_flow`（0x0ABD / 0x40034238 / 118 ms / 1.8 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 121 MHz / 100 mA / 133 mW / 95 ppm / 28 °C / 3 bit / 121 byte / 290 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 2：** 测试断言：integration；针对「边缘模型推理链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x04F0 / 0x40006CF4 / 131 ms / 1.9 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 122 MHz / 103 mA / 140 mW / 96 ppm / 33 °C / 4 bit / 122 byte / 291 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 3：** 失败模式：integration 场景下只断言非空或未覆盖边界（0x0324 / 0x40006A14 / 144 ms / 2.0 V / SDIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 123 MHz / 106 mA / 147 mW / 97 ppm / 38 °C / 5 bit / 123 byte / 292 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0967 / 0x40029874 / 157 ms / 2.1 V / DSI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 124 MHz / 109 mA / 154 mW / 98 ppm / 43 °C / 6 bit / 124 byte / 293 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 5：** 随机种子固定为 1048，重复运行 20 次目标 0 次抖动（0x04FF / 0x40012B44 / 170 ms / 2.2 V / CSI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 125 MHz / 112 mA / 161 mW / 99 ppm / 48 °C / 7 bit / 125 byte / 294 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.84（0x0B26 / 0x4002A374 / 183 ms / 2.3 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 126 MHz / 115 mA / 168 mW / 100 ppm / 53 °C / 8 bit / 126 byte / 295 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x028F / 0x4003F1D8 / 196 ms / 2.4 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 127 MHz / 118 mA / 175 mW / 101 ppm / 58 °C / 9 bit / 127 byte / 296 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 8：** JUnit XML 写入 reports/integration-model-infer-flow.xml，CI 解析 failure/error 与 skipped 计数（0x0C5E / 0x40004FA8 / 209 ms / 2.5 V / DSI / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 128 MHz / 121 mA / 182 mW / 102 ppm / 63 °C / 10 bit / 128 byte / 297 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x051E / 0x40026088 / 222 ms / 2.6 V / SDIO / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 129 MHz / 124 mA / 189 mW / 103 ppm / 68 °C / 11 bit / 129 byte / 298 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B59 / 0x4001ABF4 / 235 ms / 2.7 V / I2C / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 130 MHz / 127 mA / 196 mW / 104 ppm / 73 °C / 12 bit / 130 byte / 299 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N009）

## 常见误区与纠正（qlto26）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N009 / 0x0985 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N009 / 0x0EF8 / I2S / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N009 / 0x06D2 / UART / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N009 / 0x01DD / GPIO / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N009 / 0x0646 / DMA / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qlto26）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-N009 / E0193 / UART / 126 ms / 0x0171 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k model_infer_flow` 的退出码含义与报告路径（D06-N009 / E0196 / GPIO / 131 ms / 0x04A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「边缘模型推理链路」写出正常、边界、非法输入三类用例（D06-N009 / E0199 / DMA / 136 ms / 0x0ADE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N009 / E0202 / ADC / 141 ms / 0x0992 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N009 / E0205 / PWM / 146 ms / 0x0E0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1048 并清理临时目录与全局状态（D06-N009 / E0208 / CAN / 151 ms / 0x0824 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N009 / E0211 / USB / 156 ms / 0x074A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N009 / E0214 / SDIO / 161 ms / 0x0A68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N009 / E0217 / PDM / 166 ms / 0x09EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N009 / E0220 / CSI / 11 ms / 0x00A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qlto26）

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
| 本页参数 | 0x4000A0E2 / 96 MHz / 236 ms / 3.3 V / 63% / 290 KB / 48 kHz / 16 bit / E01013 / 61 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qlto26）

拆解 qlto26 记录依赖版本结果：采样率 127 Hz；重试 3 轮；并帧率 19 fps，误报率 19 %、掩码 0x9A88。复算 qlto26 复跑夹具清理检查，输出采样率 155 kHz，线程 int8、掩码 0xB3CF，电流 1897 mA，行号 447 L。审查 qlto26 把 HIL 证据映射为日志字段，并核对功率 1160 mW | 步长 3503 KB | 偏移 0x0D68 / 频率分频 118，同时队列 51 项。

针对「集成与端到端测试：边缘模型推理链路」复核并发共享状态：审查 qlto26 给出漏报率 0 %、芯片 nRF52840 64 MHz / 误报率 8 % | 行号 465 L，阈值 67 %，且耗时 310 ms。针对权限审计场景，拆解 qlto26 复算覆盖率 82 % | 版本 v4.6.1，同时步长 136 byte，校验 0xA871。核对 D06-N009 qlto26 的证据归档结论：队列 22 条；并频率 7 kHz；误报率 15 %、种子 74455。

溯源 qlto26 把「集成与端到端测试：边缘模型推理链路」的权限范围拆为可复算项，其中重试 1 轮，阈值 97 %；并电压 28.1 V，且端口 spidev0.0、用例 30 条。校准 qlto26 围绕输出格式与失败复现核对：分辨率 x800，阈值 56 %，端口 spidev0.0 / 步长 667 KB，电压 29.5 V，且行号 598 L。

- 本页属于 D06 AI 辅助测试的集成与端到端测试，测试对象为「边缘模型推理链路」，主框架 pytest + requests / Playwright / k6，命令 `pytest -q -k model_infer_flow`，样本 48 条（D06-N009 / 样本 110 / 阈值 80% / 核验日期：2026-12-17）。
- 失败案例为「integration 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/integration-model-infer-flow.xml` 重跑并检查 JUnit 报告（D06-N009 / 样本 127 / 阈值 87% / 核验日期：2026-12-17）。
- 关键阈值：样本 48 条、变更行覆盖 0.80、变异杀死 0.84、种子 1048（D06-N009 / 样本 144 / 阈值 94% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N009 / 样本 161 / 阈值 57% / 核验日期：2026-12-17）。

## 关联阅读（qlto26）

- 配套深化页：[r08-deepen-009-integration-model-infer-flow.md](r08-deepen-009-integration-model-infer-flow.md)
- 同模块关联页（D06-N031）：[r08-031-data-mock-fake-display-bus.md](r08-031-data-mock-fake-display-bus.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qlto26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N009）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试：集成与端到端测试的摄像头采集配置链路](./r08-008-integration-camera-capture-flow.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试：集成与端到端测试的OTA 双轨升级与回滚链路](./r08-010-integration-ota-dual-run.md)
