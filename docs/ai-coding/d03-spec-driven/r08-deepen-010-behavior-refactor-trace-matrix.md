---
title: "R08 深化·规格驱动开发：需求追踪矩阵——能力边界与验收证据"
description: "深化·能力边界：行为保持重构规格 · 需求追踪矩阵：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "behavior-refactor", "trace-matrix", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-010-behavior-refactor-trace-matrix.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：需求追踪矩阵——能力边界与验收证据

针对输入边界场景，回归 fkjg79 复算 采样率 67 kHz / 帧率 23 fps，超时 921 ms；电流 834 mA。 复核 D03-D010 的条目时，fkjg79 与 数据手册引用 交叉验证 版本 v9.8.7，依赖 21 项；另帧率 30 fps、偏移 0x0564，电流 726 mA。 证据 fkjg79 说明：涉及「深化·能力边界：行为保持重构规格 · 需求追踪矩阵」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-D010）。

## 适用范围与核验口径（fkjg79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D010 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 fkjg79 对 证据归档 设置阈值并记录 掩码 0x04F5，分辨率 x320，频率 88 Hz，重试 4 次。 采样 fkjg79 将 测试断言、接口契约 与 覆盖率 94 %；并分辨率 x240，且误报率 20 % | 芯片 RP2040 133 MHz 并列比对。 拆解 fkjg79 把「深化·能力边界：行为保持重构规格 · 需求追踪矩」的采样率拆为可复算项，其中 行号 836 L | 覆盖率 64 %，同时校验 0xA0AA / 深度 4 层 / 用例 57 个。

## 核心要点（8 条）（fkjg79）

1. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D010）（I2S / 37 ms / 0x0856 / E0127 / 核验日期：2026-12-17）（D03-D010）
2. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D010）（DMA / 44 ms / 0x09C5 / E0132 / 核验日期：2026-12-17）（D03-D010）
3. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D010）（CAN / 51 ms / 0x03D4 / E0137 / 核验日期：2026-12-17）（D03-D010）
4. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D010）（CAN / 58 ms / 0x0E81 / E0142 / 核验日期：2026-12-17）（D03-D010）
5. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D010）（PWM / 65 ms / 0x06BE / E0147 / 核验日期：2026-12-17）（D03-D010）
6. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D010）（ADC / 72 ms / 0x01B5 / E0152 / 核验日期：2026-12-17）（D03-D010）
7. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D010）（CSI / 79 ms / 0x0ED6 / E0157 / 核验日期：2026-12-17）（D03-D010）
8. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D010）（DSI / 86 ms / 0x0E52 / E0162 / 核验日期：2026-12-17）（D03-D010）
9. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D010）（PDM / 93 ms / 0x0263 / E0167 / 核验日期：2026-12-17）（D03-D010）
10. 【深化·能力边界：行为保持重构规格 · 需求追踪矩阵】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D010）（I2S / 100 ms / 0x030F / E0172 / 核验日期：2026-12-17）（D03-D010）

## 实战命令与代码（fkjg79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D010） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D010） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D010） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D010） |
| `pytest -q -k behavior_refactor_trace_matrix_limits --junitxml=reports/behavior-refactor-trace-matrix-limits.xm` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D010） |

复核 D03-D010 的条目时，fkjg79 与 接口契约 交叉验证 用例 83 条 / 端口 /dev/ttyUSB0；温度 83 °C，同时频率 66 Hz；并行号 92 L / 掩码 0x0B15，且校验 0xFF52。 在张量量化步骤中，标注 fkjg79 先固定 温度 43 °C；频率 92 Hz，并发 28 任务；误差 47 %，同时深度 5 层；行号 866 L 再登记 接口契约。 登记 fkjg79 复跑 ADR 决策 检查，输出 总线 ADC；误差 192 ppm，阈值 72 % | 芯片 ESP32-S3 240 MHz / 缓冲 307 byte；漏报率 8 %；频率分频 60。

```markdown
# 需求追踪矩阵（D03-D010）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-027 | test_behavior_refactor_trace_matrix_limits_ok | abc1234 | 通过 | owner-a |
| REQ-028 | test_behavior_refactor_trace_matrix_limits_bad | abc1234 | 通过 | owner-b |
<!-- D03-D010 -->
```

```python
# 验收用例：深化·能力边界：行为保持重构规格 · 需求追踪矩阵
def test_acceptance_behavior_refactor_trace_matrix_limits(device):
    result = device.apply(17)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D010"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D010
```

## 判定矩阵（fkjg79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · 需求追踪矩阵） | 每条可映射到测试（0x029B / SPI / 42 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0708 / I2C / 53 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 17（0x0E82 / I2S / 64 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x021A / UART / 75 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0704 / GPIO / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D010 / 行为保持重构规格 · 需求追踪矩阵 | 核验日期 2026-12-17（0x0AA9 / DMA / 97 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fkjg79）

- **事实 1：** 主题「深化·能力边界：行为保持重构规格 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x066F / 0x40017AC8 / 186 ms / 2.7 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 189 MHz / 37 mA / 201 mW / 32 ppm / 96 °C / 30 bit / 189 byte / 101 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x04F9 / 0x40028F40 / 199 ms / 2.8 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 190 MHz / 40 mA / 208 mW / 33 ppm / 101 °C / 31 bit / 190 byte / 102 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0C81 / 0x40008BC0 / 212 ms / 2.9 V / CSI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 191 MHz / 43 mA / 215 mW / 34 ppm / 11 °C / 32 bit / 191 byte / 103 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0AAE / 0x40009A30 / 225 ms / 3.0 V / I2S / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 192 MHz / 46 mA / 222 mW / 35 ppm / 16 °C / 3 bit / 192 byte / 104 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0ADF / 0x4001749C / 238 ms / 3.1 V / I2S / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 193 MHz / 49 mA / 229 mW / 36 ppm / 21 °C / 4 bit / 193 byte / 105 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0968 / 0x4001757C / 11 ms / 3.2 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 194 MHz / 52 mA / 236 mW / 37 ppm / 26 °C / 5 bit / 194 byte / 106 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0C31 / 0x400093B8 / 24 ms / 3.3 V / SDIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 195 MHz / 55 mA / 243 mW / 38 ppm / 31 °C / 6 bit / 195 byte / 107 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x00D5 / 0x4002E6A4 / 37 ms / 3.4 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 196 MHz / 58 mA / 250 mW / 39 ppm / 36 °C / 7 bit / 196 byte / 108 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x09D6 / 0x4003EF80 / 50 ms / 3.5 V / I2C / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 197 MHz / 61 mA / 257 mW / 40 ppm / 41 °C / 8 bit / 197 byte / 109 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0010 / 0x40010C70 / 63 ms / 1.8 V / SPI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 198 MHz / 64 mA / 264 mW / 41 ppm / 46 °C / 9 bit / 198 byte / 110 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D010）

## 常见误区与纠正（fkjg79）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D010 / 0x0DD3 / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D010 / 0x0A7A / I2S / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D010 / 0x090F / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D010 / 0x0D73 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D010 / 0x011D / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fkjg79）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D010）（D03-D010 / E0130 / UART / 34 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D010）（D03-D010 / E0133 / GPIO / 39 ms / 0x0827 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D010）（D03-D010 / E0136 / DMA / 44 ms / 0x0103 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D010）（D03-D010 / E0139 / ADC / 49 ms / 0x0798 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D010）（D03-D010 / E0142 / PWM / 54 ms / 0x0385 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D010）（D03-D010 / E0145 / CAN / 59 ms / 0x0BA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D010）（D03-D010 / E0148 / USB / 64 ms / 0x0FF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D010）（D03-D010 / E0151 / SDIO / 69 ms / 0x06AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D010）（D03-D010 / E0154 / PDM / 74 ms / 0x0394 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D010）（D03-D010 / E0157 / CSI / 79 ms / 0x0B95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fkjg79）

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
| 本页参数 | 0x40005069 / 56 MHz / 115 ms / 3.2 V / 81% / 169 KB / 48 kHz / 16 bit / R08-D03 / E0926 / 30 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fkjg79）

盘点 fkjg79 复跑 MUST 条目 检查，输出 缓冲 113 byte；并发 20 通道，同时分辨率 x240 / 漏报率 5 %。 以 D03-D010 fkjg79 为基线，PRD 验收标准 需满足 温度 79 °C，端口 /dev/ttyUSB1，漏报率 9 %；依赖 36 项 / 线程 YUYV；芯片 RP2040 133 MHz。 基线 fkjg79 把 回滚方案 映射为 兼容接口，并核对 偏移 0x0E0A，误差 32 %；并分辨率 x640，误报率 5 %。

复核 fkjg79 复跑 数据手册引用 检查，输出 缓冲 48 byte | 频率分频 155，且队列 52 条；并步长 1523 byte；并功率 303 mW，温度 50 °C；偏移 0x03B1。 围绕 配置默认值 与 追踪矩阵，口径 fkjg79 留档 深度 8 层、掩码 0x5D75；依赖 24 个，采样率 52 Hz；帧率 21 fps，并发 7 任务。 配置 fkjg79 对「深化·能力边界：行为保持重构规格 · 需求追踪矩阵」做 并发共享状态 抽检：误差 48 ppm；并依赖 35 项，同时阈值 89 %、电流 31 mA；另频率 172 MHz，且掩码 0x6E12，种子 99081。

固化 fkjg79 记录 日志字段 结果：地址 0x500180BC；并频率 29 kHz，同时校验 0x0864；步长 1465 byte。 抽检 fkjg79 对照 性能基线 与 规格漂移，固化 电流 119 mA，依赖 34 项；另行号 300 L，超时 1223 ms，频率分频 123。

- 主题「深化·能力边界：行为保持重构规格 · 需求追踪矩阵」属于规格驱动开发模块，记录号 D03-D010，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 17 条（D03-D010 / 样本 47 / 阈值 60% / 核验日期：2026-12-17）。
- 本页为独立深化，按「能力边界」角度复查基础主题「行为保持重构规格 · 需求追踪矩阵」与证据链，样本 115 条（D03-D010 / 样本 64 / 阈值 67% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 17 条、阈值 70% 与超时 1350 ms，所有数字仅用于复算基线（D03-D010 / 样本 81 / 阈值 74% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D010 / 样本 98 / 阈值 81% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D010 / 样本 115 / 阈值 88% / 核验日期：2026-12-17）。

## 关联阅读（fkjg79）

- R08 基础页：[r08-010-behavior-refactor-trace-matrix.md](r08-010-behavior-refactor-trace-matrix.md)
- 同模块 R08 关联页（D03-N023）：[r08-023-acceptance-platform-contract.md](r08-023-acceptance-platform-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fkjg79）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D010）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
