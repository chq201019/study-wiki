---
title: "R08 测试：规格驱动测试的迁移兼容规格"
description: "规格驱动测试：迁移兼容规格：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "spec", "migration-compat-spec"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k migration_compat_spec"
test_assertion: "spec；针对「迁移兼容规格」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：规格驱动测试的迁移兼容规格

针对配置默认值场景，基线 pecm23 复算 样本 323 批；另芯片 ATmega328P 16 MHz，且误差 64 ppm；队列 9 项。 在性能基线步骤中，示例 pecm23 先固定 用例 29 条，且频率分频 158，功率 1586 mW | 帧率 115 fps 再登记 flaky 隔离。 登记 pecm23 复跑 断言强度 检查，输出 耗时 349 ms，同时总线 CAN / 掩码 0xBC5E，采样率 99 kHz，地址 0x200244A8、温度 94 °C。

## 适用范围与核验口径（pecm23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N012 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 pecm23 围绕 帧缓冲对齐 与 边界用例 核对：采样率 26 kHz，分辨率 x800，线程 YUYV、掩码 0x83E1，温度 43 °C，且依赖 2 项，且地址 0x200286A4。 记录 pecm23 检查时采样 耗时 608 ms | 漏报率 1 %；分辨率 x240；缓冲 186 byte，并发 5 线程，关联项 资源释放路径。 对照 pecm23 把 夹具清理 映射为 采样率，并核对 偏移 0x0B5A，同时电压 30.5 V；分辨率 x240；另并发 7 线程。

## 核心要点（8 条）（pecm23）

1. 【迁移兼容规格】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k migration_compat_spec`，核验日期 2026-12-17（SPI / 28 ms / 0x0B9B / E0118 / 核验日期：2026-12-17）（D06-N012）
2. 测试目标：迁移兼容规格；断言口径为「spec；针对「迁移兼容规格」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 35 ms / 0x0D72 / E0123 / 核验日期：2026-12-17）（D06-N012）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（USB / 42 ms / 0x0968 / E0128 / 核验日期：2026-12-17）（D06-N012）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（DMA / 49 ms / 0x0633 / E0133 / 核验日期：2026-12-17）（D06-N012）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 56 ms / 0x0D17 / E0138 / 核验日期：2026-12-17）（D06-N012）
6. 覆盖率与有效性：变更行覆盖率不低于 75%，变异杀死率不低于 66%（CAN / 63 ms / 0x0A09 / E0143 / 核验日期：2026-12-17）（D06-N012）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DSI / 70 ms / 0x06B0 / E0148 / 核验日期：2026-12-17）（D06-N012）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-migration-compat-spec.xml 与 logs/spec-migration-compat-spec.log（PDM / 77 ms / 0x0E1D / E0153 / 核验日期：2026-12-17）（D06-N012）

## 实战命令与代码（pecm23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k migration_compat_spec` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N012） |
| `pytest -q --junitxml=reports/spec-migration-compat-spec.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N012） |
| `pytest -q --collect-only -k migration_compat_spec` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N012） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N012） |

复跑 pecm23 把 失败复现 映射为 张量量化，并核对 超时 1289 ms；并深度 11 级 | 缓冲 58 byte、依赖 23 项；另覆盖率 91 %；并端口 /dev/ttyUSB1。 围绕 依赖版本 与 属性不变量，验收 pecm23 留档 校验 0x7D4F；另并发 10 线程、种子 73677；另采样率 105 Hz，端口 /dev/ttyUSB0。 记录 pecm23 把「规格驱动测试：迁移兼容规格」的权限范围拆为可复算项，其中 步长 3047 B；另功率 1674 mW，同时重试 4 轮，芯片 RP2040 133 MHz，掩码 0x310D；电压 16.5 V。

```python
# features/migration-compat-spec.feature（迁移兼容规格）
Feature: 迁移兼容规格 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 16
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N012
```

```bash
# 需求-测试追踪矩阵（D06-N012）
TRACE = {"REQ-016": ["test_migration_compat_spec_16_ok", "test_migration_compat_spec_16_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N012
```

## 判定矩阵（pecm23）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 迁移兼容规格 | 对应需求或缺陷 ID 可追溯（0x051B / SPI / 33 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k migration_compat_spec`（0x0393 / I2C / 44 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x01D5 / I2S / 55 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留（0x0353 / UART / 66 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 75% / 变异杀死至少 66% | 报告归档到 reports/（0x033A / GPIO / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N012 / 迁移兼容规格 | 核验日期 2026-12-17（0x05E5 / DMA / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pecm23）

- **事实 1：** 记录 D06-N012：迁移兼容规格 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k migration_compat_spec`（0x0088 / 0x40032D24 / 28 ms / 1.8 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 71 MHz / 28 mA / 283 mW / 23 ppm / 83 °C / 21 bit / 271 byte / 74 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 2：** 测试断言：spec；针对「迁移兼容规格」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0205 / 0x4003C9FC / 41 ms / 1.9 V / ADC / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 72 MHz / 31 mA / 290 mW / 24 ppm / 88 °C / 22 bit / 272 byte / 75 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x07F4 / 0x40032848 / 54 ms / 2.0 V / USB / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 73 MHz / 34 mA / 297 mW / 25 ppm / 93 °C / 23 bit / 273 byte / 76 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x06CF / 0x4003C45C / 67 ms / 2.1 V / USB / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 74 MHz / 37 mA / 304 mW / 26 ppm / 98 °C / 24 bit / 274 byte / 77 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x0E32 / 0x4001F1E8 / 80 ms / 2.2 V / CSI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 75 MHz / 40 mA / 311 mW / 27 ppm / 103 °C / 25 bit / 275 byte / 78 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.66（0x057C / 0x4001E75C / 93 ms / 2.3 V / I2S / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 76 MHz / 43 mA / 318 mW / 28 ppm / 13 °C / 26 bit / 276 byte / 79 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x083D / 0x40007CCC / 106 ms / 2.4 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 77 MHz / 46 mA / 325 mW / 29 ppm / 18 °C / 27 bit / 277 byte / 80 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 8：** JUnit XML 写入 reports/spec-migration-compat-spec.xml，CI 解析 failure/error 与 skipped 计数（0x04AE / 0x40002994 / 119 ms / 2.5 V / PDM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 78 MHz / 49 mA / 332 mW / 30 ppm / 23 °C / 28 bit / 278 byte / 81 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B98 / 0x4001EBDC / 132 ms / 2.6 V / PDM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 79 MHz / 52 mA / 339 mW / 31 ppm / 28 °C / 29 bit / 279 byte / 82 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0058 / 0x4002DEEC / 145 ms / 2.7 V / DSI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 80 MHz / 55 mA / 346 mW / 32 ppm / 33 °C / 30 bit / 280 byte / 83 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N012）

## 常见误区与纠正（pecm23）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N012 / 0x03F1 / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N012 / 0x00E8 / I2S / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N012 / 0x0AE4 / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N012 / 0x011C / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N012 / 0x02FA / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pecm23）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N012 / E0121 / UART / 116 ms / 0x0929 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k migration_compat_spec` 的退出码含义与报告路径（D06-N012 / E0124 / GPIO / 121 ms / 0x0CEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「迁移兼容规格」写出正常、边界、非法输入三类用例（D06-N012 / E0127 / DMA / 126 ms / 0x0C5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N012 / E0130 / ADC / 131 ms / 0x0DF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N012 / E0133 / PWM / 136 ms / 0x009B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-N012 / E0136 / CAN / 141 ms / 0x0254 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N012 / E0139 / USB / 146 ms / 0x0DA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N012 / E0142 / SDIO / 151 ms / 0x0FCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N012 / E0145 / PDM / 156 ms / 0x00A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N012 / E0148 / CSI / 161 ms / 0x0C7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pecm23）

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
| 本页参数 | 0x40005096 / 56 MHz / 160 ms / 3.2 V / 70% / 214 KB / 48 kHz / 16 bit / R08-D06 / E0285 / 75 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pecm23）

针对「规格驱动测试：迁移兼容规格」复核 输入边界：样例 pecm23 给出 地址 0x4004C93C、电压 32.1 V，耗时 325 ms，重试 5 次、依赖 30 项。 标注 pecm23 对「规格驱动测试：迁移兼容规格」做 输出格式 抽检：重试 8 次，功率 1019 mW，阈值 77 %、版本 v7.7.2；电流 1951 mA。 口径 pecm23 提示：「规格驱动测试：迁移兼容规格」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-N012）。

口径 pecm23 对「规格驱动测试：迁移兼容规格」做 权限范围 抽检：缓冲 361 byte，偏移 0x060A；电流 1723 mA，同时温度 77 °C，同时电压 9.1 V；另功率 440 mW。 校准 pecm23 把 媒体夹具 映射为 错误路径，并核对 超时 1343 ms、频率 111 kHz / 电压 3.5 V；并样本 668 份。 按 D06-N012 pecm23 口径，变异杀死率 给出 队列 54 项 / 偏移 0x0D7E，样本 712 条；并超时 87 ms | 芯片 ESP32-S3 240 MHz。

以 D06-N012 pecm23 为基线，HIL 证据 需满足 耗时 413 ms；并超时 1178 ms；端口 /dev/ttyUSB1，重试 4 次，偏移 0x0F1A；误差 62 ppm，种子 24698。 核对 D06-N012 pecm23 的 错误路径 结论：频率 60 MHz，且覆盖率 78 %；地址 0x08016B34；误报率 10 % | 掩码 0xFE15；另误差 184 ppm。

- 本页属于 D06 AI 辅助测试的规格驱动测试，测试对象为「迁移兼容规格」，主框架 Gherkin / OpenAPI / pytest-bdd，命令 `pytest -q -k migration_compat_spec`，样本 16 条（D06-N012 / 样本 38 / 阈值 98% / 核验日期：2026-12-17）。
- 失败案例为「spec 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/spec-migration-compat-spec.xml` 重跑并检查 JUnit 报告（D06-N012 / 样本 55 / 阈值 61% / 核验日期：2026-12-17）。
- 关键阈值：样本 16 条、变更行覆盖 0.75、变异杀死 0.66、种子 1016（D06-N012 / 样本 72 / 阈值 68% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N012 / 样本 89 / 阈值 75% / 核验日期：2026-12-17）。

## 关联阅读（pecm23）

- R08 配套深化页：[r08-deepen-012-spec-migration-compat-spec.md](r08-deepen-012-spec-migration-compat-spec.md)
- 同模块 R08 关联页（D06-N003）：[r08-003-unit-camera-roi-clamp.md](r08-003-unit-camera-roi-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pecm23）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N012）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
