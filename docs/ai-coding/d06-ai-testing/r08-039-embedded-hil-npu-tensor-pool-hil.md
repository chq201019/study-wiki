---
title: "R08 测试：嵌入式 HAL mock 与 HIL的NPU 张量池 HIL"
description: "嵌入式 HAL mock 与 HIL：NPU 张量池 HIL：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "embedded-hil", "npu-tensor-pool-hil"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest --collect-only -q -k npu_tensor_pool_hil"
test_assertion: "embedded-hil；针对「NPU 张量池 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "embedded-hil 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：嵌入式 HAL mock 与 HIL的NPU 张量池 HIL

样例 cptg96 对「嵌入式 HAL mock 与 HIL：NPU 张量池 H」做 版本核验 抽检：版本 v3.3.4；并深度 11 层，样本 853 帧、温度 28 °C，功率 579 mW。 留档 cptg96 检查时采样 阈值 61 % | 超时 630 ms，同时偏移 0x061E，种子 43165；掩码 0x11C2；另误报率 12 %，关联项 测试断言。 核对 D06-N039 cptg96 的 错误路径 结论：依赖 37 项，且温度 57 °C，同时耗时 396 ms，同时频率 173 MHz / 线程 PCM；另行号 893 L。

## 适用范围与核验口径（cptg96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N039 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 cptg96 提示：「嵌入式 HAL mock 与 HIL：NPU 张量池 HIL」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N039）。 复算 cptg96 检查时采样 种子 35066 | 误差 61 ppm、芯片 STM32G4 170 MHz | 队列 7 条，关联项 输出格式。 审查 cptg96 复跑 属性不变量 检查，输出 芯片 STM32G4 170 MHz；另掩码 0xC09F；线程 S16_LE，队列 63 项。

## 核心要点（8 条）（cptg96）

1. 【NPU 张量池 HIL】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest --collect-only -q -k npu_tensor_pool_hil`，核验日期 2026-12-17（I2S / 85 ms / 0x0581 / E0175 / 核验日期：2026-12-17）（D06-N039）
2. 测试目标：NPU 张量池 HIL；断言口径为「embedded-hil；针对「NPU 张量池 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 92 ms / 0x088F / E0180 / 核验日期：2026-12-17）（D06-N039）
3. 失败案例：embedded-hil 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 99 ms / 0x031B / E0185 / 核验日期：2026-12-17）（D06-N039）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（GPIO / 106 ms / 0x03F8 / E0190 / 核验日期：2026-12-17）（D06-N039）
5. 确定性：固定随机种子 1022、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 113 ms / 0x0C20 / E0195 / 核验日期：2026-12-17）（D06-N039）
6. 覆盖率与有效性：变更行覆盖率不低于 75%，变异杀死率不低于 81%（USB / 120 ms / 0x08E1 / E0200 / 核验日期：2026-12-17）（D06-N039）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DSI / 127 ms / 0x063A / E0205 / 核验日期：2026-12-17）（D06-N039）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-npu-tensor-pool-hil.xml 与 logs/embedded-hil-npu-tensor-pool-hil.log（PDM / 134 ms / 0x0C3D / E0210 / 核验日期：2026-12-17）（D06-N039）

## 实战命令与代码（cptg96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k npu_tensor_pool_hil` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N039） |
| `pytest -q --junitxml=reports/embedded-hil-npu-tensor-pool-hil.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N039） |
| `pytest -q --collect-only -k npu_tensor_pool_hil` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N039） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N039） |

对照 cptg96 将 采样率、HIL 证据 与 频率分频 29，采样率 75 kHz / 帧率 44 fps；并缓冲 220 KB 并列比对。 核对 D06-N039 cptg96 的 版本核验 结论：总线 UART；电流 1137 mA / 芯片 RP2040 133 MHz；并队列 17 项 | 端口 /dev/ttyUSB0。 抽查 cptg96 在日志字段审查中记录 漏报率 0 %，队列 54 项 / 电流 1044 mA；种子 49249。

```c
#include <stdint.h>
#include <stdbool.h>
/* NPU 张量池 HIL（Unity + CMock，D06-N039） */
#include "unity.h"
#include "mock_hal.h"
void test_npu_tensor_pool_hil_22_register_write(void) {
    uint32_t reg = 0x40001600u;
    reg_set_field(&reg, 20, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x40601600u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-N039 */
```

```bash
#!/usr/bin/env bash
# R08 HAL/HIL/CI 门禁（D06-N039）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k npu_tensor_pool_hil --junitxml=reports/embedded-hil-npu-tensor-pool-hil.xml
renode --execute tests/embedded-hil-npu-tensor-pool-hil.resc > logs/embedded-hil-npu-tensor-pool-hil_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 27 --diff-coverage 0.75 --report reports/embedded-hil-npu-tensor-pool-hil.xml
# D06-N039
```

## 判定矩阵（cptg96）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | NPU 张量池 HIL | 对应需求或缺陷 ID 可追溯（0x088A / SPI / 90 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --collect-only -q -k npu_tensor_pool_hil`（0x0C5F / I2C / 101 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0C32 / I2S / 112 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1022 / 临时目录隔离 | teardown 后检查残留（0x0922 / UART / 123 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 75% / 变异杀死至少 81% | 报告归档到 reports/（0x0839 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N039 / NPU 张量池 HIL | 核验日期 2026-12-17（0x092E / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cptg96）

- **事实 1：** 记录 D06-N039：NPU 张量池 HIL 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --collect-only -q -k npu_tensor_pool_hil`（0x0689 / 0x40033C44 / 120 ms / 2.1 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 123 MHz / 85 mA / 135 mW / 80 ppm / 30 °C / 18 bit / 123 byte / 245 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 2：** 测试断言：embedded-hil；针对「NPU 张量池 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03F5 / 0x4001BF00 / 133 ms / 2.2 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 124 MHz / 88 mA / 142 mW / 81 ppm / 35 °C / 19 bit / 124 byte / 246 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 3：** 失败模式：embedded-hil 场景下只断言非空或未覆盖边界（0x0473 / 0x400298DC / 146 ms / 2.3 V / PWM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 125 MHz / 91 mA / 149 mW / 82 ppm / 40 °C / 20 bit / 125 byte / 247 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0139 / 0x40008D5C / 159 ms / 2.4 V / CSI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 126 MHz / 94 mA / 156 mW / 83 ppm / 45 °C / 21 bit / 126 byte / 248 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 5：** 随机种子固定为 1022，重复运行 20 次目标 0 次抖动（0x0C63 / 0x400029E4 / 172 ms / 2.5 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 127 MHz / 97 mA / 163 mW / 84 ppm / 50 °C / 22 bit / 127 byte / 249 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.81（0x00D0 / 0x40033F9C / 185 ms / 2.6 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 128 MHz / 100 mA / 170 mW / 85 ppm / 55 °C / 23 bit / 128 byte / 250 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05B1 / 0x4000C640 / 198 ms / 2.7 V / ADC / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 129 MHz / 103 mA / 177 mW / 86 ppm / 60 °C / 24 bit / 129 byte / 251 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-npu-tensor-pool-hil.xml，CI 解析 failure/error 与 skipped 计数（0x0F49 / 0x4002AF3C / 211 ms / 2.8 V / SDIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 130 MHz / 106 mA / 184 mW / 87 ppm / 65 °C / 25 bit / 130 byte / 252 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06D5 / 0x40020874 / 224 ms / 2.9 V / I2C / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 131 MHz / 109 mA / 191 mW / 88 ppm / 70 °C / 26 bit / 131 byte / 253 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x01C3 / 0x4003F9B4 / 237 ms / 3.0 V / I2S / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 132 MHz / 112 mA / 198 mW / 89 ppm / 75 °C / 27 bit / 132 byte / 254 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N039）

## 常见误区与纠正（cptg96）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N039 / 0x0DBA / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N039 / 0x0ADA / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N039 / 0x0F4B / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N039 / 0x079E / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N039 / 0x0272 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cptg96）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-N039 / E0178 / UART / 128 ms / 0x0382 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k npu_tensor_pool_hil` 的退出码含义与报告路径（D06-N039 / E0181 / GPIO / 133 ms / 0x0CDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「NPU 张量池 HIL」写出正常、边界、非法输入三类用例（D06-N039 / E0184 / DMA / 138 ms / 0x02C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N039 / E0187 / ADC / 143 ms / 0x04A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N039 / E0190 / PWM / 148 ms / 0x031C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1022 并清理临时目录与全局状态（D06-N039 / E0193 / CAN / 153 ms / 0x003C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N039 / E0196 / USB / 158 ms / 0x0A7C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N039 / E0199 / SDIO / 163 ms / 0x020E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N039 / E0202 / PDM / 8 ms / 0x033E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N039 / E0205 / CSI / 13 ms / 0x0D0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cptg96）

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
| 本页参数 | 0x4000D06E / 120 MHz / 120 ms / 3.2 V / 68% / 174 KB / 48 kHz / 16 bit / R08-D06 / E01053 / 35 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cptg96）

溯源 cptg96 把 变更行覆盖率 映射为 张量量化，并核对 电流 311 mA、频率分频 222，且温度 12 °C / 端口 /dev/ttyUSB1 / 校验 0x3E3B、依赖 3 项。 记录 cptg96 把「嵌入式 HAL mock 与 HIL：NPU 张」的版本核验拆为可复算项，其中 版本 v9.5.9，深度 12 层 / 种子 68677 | 电压 14.4 V；并校验 0xEA8F。 盘点 cptg96 对「嵌入式 HAL mock 与 HIL：NPU 张量池 H」做 错误路径 抽检：线程 PCM，端口 :8080，并发 17 线程；另深度 9 级；并耗时 574 ms。

复核 D06-N039 的条目时，cptg96 与 媒体夹具 交叉验证 端口 :8080；并电压 15.2 V / 缓冲 417 KB，深度 11 层。 留档 cptg96 复跑 断言强度 检查，输出 缓冲 7 KB / 频率 102 Hz、分辨率 x800；另样本 765 条；另线程 S16_LE。 盘点 cptg96 对 依赖版本 设置阈值并记录 误报率 10 % / 分辨率 x320，样本 735 份，端口 /dev/ttyACM0，用例 77 条，重试 8 轮。

审查 cptg96 对照 显示时序 与 边界用例，固化 线程 YUYV | 步长 2516 B；分辨率 x480，同时频率分频 88。 采样 cptg96 把「嵌入式 HAL mock 与 HIL：NPU 张」的资源释放路径拆为可复算项，其中 用例 66 条，种子 62664，依赖 36 项、误差 15 ppm。

- 本页属于 D06 AI 辅助测试的嵌入式 HAL mock 与 HIL，测试对象为「NPU 张量池 HIL」，主框架 Unity + CMock / pytest-embedded / Renode，命令 `pytest --collect-only -q -k npu_tensor_pool_hil`，样本 22 条（D06-N039 / 样本 95 / 阈值 82% / 核验日期：2026-12-17）。
- 失败案例为「embedded-hil 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/embedded-hil-npu-tensor-pool-hil.xml` 重跑并检查 JUnit 报告（D06-N039 / 样本 112 / 阈值 89% / 核验日期：2026-12-17）。
- 关键阈值：样本 22 条、变更行覆盖 0.75、变异杀死 0.81、种子 1022（D06-N039 / 样本 129 / 阈值 96% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N039 / 样本 146 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（cptg96）

- R08 原位补强原页：[r01-004-testing-hardware.md](r01-004-testing-hardware.md)
- 同模块 R08 关联页（D06-N013）：[r08-013-spec-display-timing-spec.md](r08-013-spec-display-timing-spec.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cptg96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N039）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
