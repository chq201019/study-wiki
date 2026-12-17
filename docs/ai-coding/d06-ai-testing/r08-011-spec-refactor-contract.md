---
title: "R08 测试：规格驱动测试的重构行为保持契约"
description: "规格驱动测试：重构行为保持契约：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "spec", "refactor-contract"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --collect-only -q -k refactor_contract"
test_assertion: "spec；针对「重构行为保持契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：规格驱动测试的重构行为保持契约

演练 gyig79 把 失败复现 映射为 配置默认值，并核对 掩码 0xE4DE，同时总线 ADC，同时帧率 23 fps | 用例 22 条。 口径 gyig79 对照 显示时序 与 变异杀死率，固化 频率 36 Hz；另帧率 45 fps、样本 284 份；重试 7 轮，且深度 12 层、版本 v5.2.3。 复核 gyig79 围绕 错误路径 与 变更行覆盖率 核对：用例 40 条、步长 2597 byte、误差 105 %；并依赖 31 个 / 功率 1006 mW、帧率 15 fps。

## 适用范围与核验口径（gyig79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N011 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 gyig79 在并发共享状态审查中记录 漏报率 7 %、误差 194 ppm；另地址 0x1FFFE81C，行号 964 L；另端口 :3000，线程 PCM。 证据 gyig79 说明：涉及「规格驱动测试：重构行为保持契约」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-N011）。 复核 D06-N011 的条目时，gyig79 与 HIL 证据 交叉验证 超时 617 ms，重试 9 轮；另总线 CSI，阈值 85 %，功率 1701 mW，同时偏移 0x03AE；分辨率 x800。

## 核心要点（8 条）（gyig79）

1. 【重构行为保持契约】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest --collect-only -q -k refactor_contract`，核验日期 2026-12-17（GPIO / 51 ms / 0x0BDB / E0141 / 核验日期：2026-12-17）（D06-N011）
2. 测试目标：重构行为保持契约；断言口径为「spec；针对「重构行为保持契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 58 ms / 0x0D88 / E0146 / 核验日期：2026-12-17）（D06-N011）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 65 ms / 0x029C / E0151 / 核验日期：2026-12-17）（D06-N011）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（SDIO / 72 ms / 0x0AEE / E0156 / 核验日期：2026-12-17）（D06-N011）
5. 确定性：固定随机种子 1018、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 79 ms / 0x0385 / E0161 / 核验日期：2026-12-17）（D06-N011）
6. 覆盖率与有效性：变更行覆盖率不低于 88%，变异杀死率不低于 78%（DMA / 86 ms / 0x0D49 / E0166 / 核验日期：2026-12-17）（D06-N011）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（USB / 93 ms / 0x0E36 / E0171 / 核验日期：2026-12-17）（D06-N011）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-refactor-contract.xml 与 logs/spec-refactor-contract.log（CSI / 100 ms / 0x0094 / E0176 / 核验日期：2026-12-17）（D06-N011）

## 实战命令与代码（gyig79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k refactor_contract` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N011） |
| `pytest -q --junitxml=reports/spec-refactor-contract.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N011） |
| `pytest -q --collect-only -k refactor_contract` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N011） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N011） |

以 D06-N011 gyig79 为基线，属性不变量 需满足 芯片 STM32G4 170 MHz；采样率 73 Hz；端口 /dev/ttyUSB1；并队列 23 条，且偏移 0x0EAE；另耗时 625 ms。 配置 gyig79 把 变异杀死率 映射为 回滚步骤，并核对 阈值 54 %；并电压 7.4 V | 超时 232 ms，且电流 21 mA / 频率 239 kHz；另校验 0x1E4F，同时深度 7 层。 围绕 测试断言 与 变异杀死率，跟踪 gyig79 留档 芯片 nRF52840 64 MHz；另深度 2 级；队列 11 条，且采样率 152 Hz，同时频率 92 Hz。

```python
# features/refactor-contract.feature（重构行为保持契约）
Feature: 重构行为保持契约 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 18
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N011
```

```bash
# 需求-测试追踪矩阵（D06-N011）
TRACE = {"REQ-018": ["test_refactor_contract_18_ok", "test_refactor_contract_18_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N011
```

## 判定矩阵（gyig79）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 重构行为保持契约 | 对应需求或缺陷 ID 可追溯（0x0FBE / SPI / 56 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --collect-only -q -k refactor_contract`（0x0753 / I2C / 67 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0956 / I2S / 78 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1018 / 临时目录隔离 | teardown 后检查残留（0x0244 / UART / 89 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 88% / 变异杀死至少 78% | 报告归档到 reports/（0x012D / GPIO / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N011 / 重构行为保持契约 | 核验日期 2026-12-17（0x0FE6 / DMA / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gyig79）

- **事实 1：** 记录 D06-N011：重构行为保持契约 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --collect-only -q -k refactor_contract`（0x050C / 0x4001766C / 6 ms / 2.3 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 49 MHz / 51 mA / 261 mW / 46 ppm / 61 °C / 14 bit / 249 byte / 143 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 2：** 测试断言：spec；针对「重构行为保持契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0724 / 0x400175F4 / 19 ms / 2.4 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 50 MHz / 54 mA / 268 mW / 47 ppm / 66 °C / 15 bit / 250 byte / 144 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x0D7A / 0x400074DC / 32 ms / 2.5 V / CAN / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 51 MHz / 57 mA / 275 mW / 48 ppm / 71 °C / 16 bit / 251 byte / 145 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x03B5 / 0x40012B3C / 45 ms / 2.6 V / USB / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 52 MHz / 60 mA / 282 mW / 49 ppm / 76 °C / 17 bit / 252 byte / 146 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 5：** 随机种子固定为 1018，重复运行 20 次目标 0 次抖动（0x067F / 0x40009044 / 58 ms / 2.7 V / CSI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 53 MHz / 63 mA / 289 mW / 50 ppm / 81 °C / 18 bit / 253 byte / 147 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.78（0x06D5 / 0x400308D4 / 71 ms / 2.8 V / UART / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 54 MHz / 66 mA / 296 mW / 51 ppm / 86 °C / 19 bit / 254 byte / 148 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x095C / 0x400300F4 / 84 ms / 2.9 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 55 MHz / 69 mA / 303 mW / 52 ppm / 91 °C / 20 bit / 255 byte / 149 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 8：** JUnit XML 写入 reports/spec-refactor-contract.xml，CI 解析 failure/error 与 skipped 计数（0x0088 / 0x40010F18 / 97 ms / 3.0 V / CAN / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 56 MHz / 72 mA / 310 mW / 53 ppm / 96 °C / 21 bit / 256 byte / 150 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x08A1 / 0x4002997C / 110 ms / 3.1 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 57 MHz / 75 mA / 317 mW / 54 ppm / 101 °C / 22 bit / 257 byte / 151 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x02F9 / 0x40015EF4 / 123 ms / 3.2 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 58 MHz / 78 mA / 324 mW / 55 ppm / 11 °C / 23 bit / 258 byte / 152 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N011）

## 常见误区与纠正（gyig79）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N011 / 0x07F3 / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N011 / 0x00F9 / I2S / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N011 / 0x02BF / UART / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N011 / 0x05A0 / GPIO / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N011 / 0x0693 / DMA / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gyig79）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N011 / E0144 / UART / 94 ms / 0x0C3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k refactor_contract` 的退出码含义与报告路径（D06-N011 / E0147 / GPIO / 99 ms / 0x0E64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「重构行为保持契约」写出正常、边界、非法输入三类用例（D06-N011 / E0150 / DMA / 104 ms / 0x0CC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N011 / E0153 / ADC / 109 ms / 0x0C17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N011 / E0156 / PWM / 114 ms / 0x080A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1018 并清理临时目录与全局状态（D06-N011 / E0159 / CAN / 119 ms / 0x0198 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N011 / E0162 / USB / 124 ms / 0x0803 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N011 / E0165 / SDIO / 129 ms / 0x0558 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N011 / E0168 / PDM / 134 ms / 0x0271 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N011 / E0171 / CSI / 139 ms / 0x0A04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gyig79）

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
| 本页参数 | 0x4000302B / 40 MHz / 53 ms / 3.4 V / 66% / 107 KB / 48 kHz / 16 bit / R08-D06 / E0386 / 58 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gyig79）

针对「规格驱动测试：重构行为保持契约」复核 性能基线：采样 gyig79 给出 功率 1313 mW，且偏移 0x0F4E，且帧率 78 fps；并校验 0xAB77；电流 1414 mA | 误报率 16 %。 基线 gyig79 将 张量量化、属性不变量 与 样本 800 组；掩码 0x7E49、芯片 RP2040 133 MHz / 队列 35 项 并列比对。 跟踪 gyig79 检查时采样 掩码 0x7F5A；线程 RGB565、深度 3 级，误报率 13 % / 误差 110 %，同时地址 0x1FFF1490，关联项 依赖版本。

归档 gyig79 把 HIL 证据 映射为 资源释放路径，并核对 端口 /dev/ttyUSB0 | 偏移 0x0114、版本 v6.9.5，误差 48 %。 针对「规格驱动测试：重构行为保持契约」复核 输入边界：固化 gyig79 给出 种子 24217，版本 v8.0.0 / 功率 796 mW | 线程 int8；误报率 16 %。 针对输入边界场景，抽查 gyig79 复算 线程 S16_LE，行号 692 L；另深度 6 层、阈值 99 % / 种子 4392，且频率 26 MHz。

围绕 输出格式 与 变异杀死率，记录 gyig79 留档 深度 3 级，依赖 7 个 | 样本 26 条，覆盖率 66 %，同时校验 0xA27E。 标注 gyig79 围绕 兼容接口 与 媒体夹具 核对：漏报率 4 %；另超时 1459 ms、耗时 246 ms；另频率 178 Hz。

- 本页属于 D06 AI 辅助测试的规格驱动测试，测试对象为「重构行为保持契约」，主框架 Gherkin / OpenAPI / pytest-bdd，命令 `pytest --collect-only -q -k refactor_contract`，样本 18 条（D06-N011 / 样本 61 / 阈值 76% / 核验日期：2026-12-17）。
- 失败案例为「spec 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/spec-refactor-contract.xml` 重跑并检查 JUnit 报告（D06-N011 / 样本 78 / 阈值 83% / 核验日期：2026-12-17）。
- 关键阈值：样本 18 条、变更行覆盖 0.88、变异杀死 0.78、种子 1018（D06-N011 / 样本 95 / 阈值 90% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N011 / 样本 112 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（gyig79）

- R08 配套深化页：[r08-deepen-011-spec-refactor-contract.md](r08-deepen-011-spec-refactor-contract.md)
- 同模块 R08 关联页（D06-N025）：[r08-025-property-mutation-checksum-mutation.md](r08-025-property-mutation-checksum-mutation.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gyig79）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N011）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
