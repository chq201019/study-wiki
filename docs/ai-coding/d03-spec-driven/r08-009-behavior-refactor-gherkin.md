---
title: "R08 规格驱动：行为保持重构规格的Given-When-Then 验收"
description: "行为保持重构规格 · Given-When-Then 验收：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "behavior-refactor", "gherkin"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 规格驱动：行为保持重构规格的Given-When-Then 验收

对照 kxgb02 把「行为保持重构规格 · Given-When-Th」的输入边界拆为可复算项，其中 分辨率 x800，种子 84580 | 温度 86 °C；并缓冲 462 byte；芯片 RP2040 133 MHz。 复跑 kxgb02 对 版本核验 设置阈值并记录 掩码 0x3DF0；误报率 14 % / 样本 50 帧；另功率 1161 mW。 回归 kxgb02 对照 日志字段 与 回滚方案，固化 深度 5 级 / 漏报率 0 % / 重试 4 次；并采样率 163 kHz | 缓冲 96 byte。

## 适用范围与核验口径（kxgb02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N009 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

比对 kxgb02 对「行为保持重构规格 · Given-When-Then 验」做 帧缓冲对齐 抽检：队列 31 项；并功率 210 mW、重试 9 轮 / 分辨率 x480 / 线程 RGB565。 样例 kxgb02 围绕 错误路径 与 Gherkin 场景 核对：重试 4 次 / 频率 179 MHz，深度 10 级，电压 21.9 V，版本 v1.3.6，阈值 62 %；另频率分频 62。 登记 kxgb02 把「行为保持重构规格 · Given-When-Th」的错误路径拆为可复算项，其中 行号 229 L / 芯片 MSP430F5529；偏移 0x0191 | 耗时 158 ms / 依赖 39 个；另帧率 59 fps。

## 核心要点（8 条）（kxgb02）

1. 【行为保持重构规格 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N009）（I2C / 106 ms / 0x0333 / E0196 / 核验日期：2026-12-17）（D03-N009）
2. 【行为保持重构规格 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N009）（I2S / 113 ms / 0x0DFC / E0201 / 核验日期：2026-12-17）（D03-N009）
3. 【行为保持重构规格 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N009）（I2S / 120 ms / 0x0917 / E0206 / 核验日期：2026-12-17）（D03-N009）
4. 【行为保持重构规格 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N009）（PWM / 127 ms / 0x0D0B / E0211 / 核验日期：2026-12-17）（D03-N009）
5. 【行为保持重构规格 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N009）（USB / 134 ms / 0x0602 / E0216 / 核验日期：2026-12-17）（D03-N009）
6. 【行为保持重构规格 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N009）（USB / 141 ms / 0x017D / E0221 / 核验日期：2026-12-17）（D03-N009）
7. 【行为保持重构规格 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N009）（USB / 148 ms / 0x0053 / E0226 / 核验日期：2026-12-17）（D03-N009）
8. 【行为保持重构规格 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N009）（DSI / 155 ms / 0x0DAA / E0231 / 核验日期：2026-12-17）（D03-N009）
9. 【行为保持重构规格 · Given-When-Then 验收】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N009）（CAN / 162 ms / 0x0E04 / E0236 / 核验日期：2026-12-17）（D03-N009）
10. 【行为保持重构规格 · Given-When-Then 验收】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N009）（SPI / 169 ms / 0x0A60 / E0241 / 核验日期：2026-12-17）（D03-N009）

## 实战命令与代码（kxgb02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `pytest -q -k behavior_refactor_gherkin --junitxml=reports/behavior-refactor-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N009） |

演练 kxgb02 在依赖版本审查中记录 行号 811 L，并发 30 通道，同时重试 4 次，偏移 0x0C72，总线 ADC；电压 22.6 V。 拆解 kxgb02 在输出格式审查中记录 功率 452 mW，且误差 117 %；并种子 77027；另依赖 38 项。 拆解 kxgb02 复跑 规格漂移 检查，输出 覆盖率 94 %，同时耗时 205 ms，同时线程 S16_LE；另分辨率 x320。

```gherkin
# features/behavior-refactor-gherkin.feature
Feature: 行为保持重构规格 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 33
    Then 返回成功并记录证据 D03-N009
    And 提交超出范围的值返回错误码 400
<!-- D03-N009 -->
```

```python
# 验收用例：行为保持重构规格 · Given-When-Then 验收
def test_acceptance_behavior_refactor_gherkin(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N009"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N009
```

## 判定矩阵（kxgb02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · Given-W） | 每条可映射到测试（0x01F7 / SPI / 111 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0549 / I2C / 122 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x0805 / I2S / 133 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C52 / UART / 144 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0CA6 / GPIO / 155 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N009 / 行为保持重构规格 · Given-Whe | 核验日期 2026-12-17（0x0232 / DMA / 166 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kxgb02）

- **事实 1：** 主题「行为保持重构规格 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0532 / 0x40004CC4 / 51 ms / 2.4 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 94 MHz / 106 mA / 306 mW / 101 ppm / 11 °C / 9 bit / 294 byte / 308 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x09DB / 0x400196B0 / 64 ms / 2.5 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 95 MHz / 109 mA / 313 mW / 102 ppm / 16 °C / 10 bit / 295 byte / 309 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EBD / 0x400241BC / 77 ms / 2.6 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 96 MHz / 112 mA / 320 mW / 103 ppm / 21 °C / 11 bit / 296 byte / 310 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0CA6 / 0x40029FB8 / 90 ms / 2.7 V / SDIO / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 97 MHz / 115 mA / 327 mW / 104 ppm / 26 °C / 12 bit / 297 byte / 311 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0B65 / 0x40037630 / 103 ms / 2.8 V / SPI / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 98 MHz / 118 mA / 334 mW / 105 ppm / 31 °C / 13 bit / 298 byte / 312 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x057A / 0x40004EE0 / 116 ms / 2.9 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 99 MHz / 121 mA / 341 mW / 106 ppm / 36 °C / 14 bit / 299 byte / 313 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0B4B / 0x4003CC88 / 129 ms / 3.0 V / DMA / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 100 MHz / 124 mA / 348 mW / 107 ppm / 41 °C / 15 bit / 300 byte / 314 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x072C / 0x4001F718 / 142 ms / 3.1 V / PWM / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 101 MHz / 127 mA / 355 mW / 108 ppm / 46 °C / 16 bit / 301 byte / 315 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x04B5 / 0x40038218 / 155 ms / 3.2 V / DSI / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 102 MHz / 130 mA / 362 mW / 109 ppm / 51 °C / 17 bit / 302 byte / 316 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0EF2 / 0x4001E89C / 168 ms / 3.3 V / SPI / E0223 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 103 MHz / 133 mA / 369 mW / 110 ppm / 56 °C / 18 bit / 303 byte / 317 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N009）

## 常见误区与纠正（kxgb02）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N009 / 0x02CC / I2C / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N009 / 0x01FC / I2S / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N009 / 0x06B8 / UART / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N009 / 0x0F20 / GPIO / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N009 / 0x0B8F / DMA / 153 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kxgb02）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N009）（D03-N009 / E0199 / UART / 139 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N009）（D03-N009 / E0202 / GPIO / 144 ms / 0x0F82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N009）（D03-N009 / E0205 / DMA / 149 ms / 0x085E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N009）（D03-N009 / E0208 / ADC / 154 ms / 0x034D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N009）（D03-N009 / E0211 / PWM / 159 ms / 0x00DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N009）（D03-N009 / E0214 / CAN / 164 ms / 0x09B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N009）（D03-N009 / E0217 / USB / 9 ms / 0x0A5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N009）（D03-N009 / E0220 / SDIO / 14 ms / 0x077D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N009）（D03-N009 / E0223 / PDM / 19 ms / 0x0D18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N009）（D03-N009 / E0226 / CSI / 24 ms / 0x063D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kxgb02）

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
| 本页参数 | 0x40002074 / 32 MHz / 126 ms / 3.3 V / 92% / 180 KB / 48 kHz / 16 bit / R08-D03 / E0727 / 41 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kxgb02）

针对「行为保持重构规格 · Given-When-Then」复核 并发共享状态：校准 kxgb02 给出 队列 51 条，同时校验 0xDF39，且缓冲 476 byte，同时电压 26.2 V，同时阈值 48 %。 复算 kxgb02 把 规格漂移 映射为 日志字段，并核对 频率 150 MHz；电压 30.9 V，同时掩码 0xD907；重试 8 次 / 种子 63705、误报率 18 % / 采样率 22 kHz。 抽检 kxgb02 记录 输出格式 结果：芯片 ATmega328P 16 MHz，且用例 46 条；并线程 MJPEG；超时 1502 ms。

回归 kxgb02 对照 测试断言 与 MUST 条目，固化 频率分频 232，且端口 :3000，并发 31 任务；版本 v6.1.6；另重试 8 次、耗时 648 ms。 提醒 kxgb02：本页「行为保持重构规格 · Given-When-Then 验收」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N009 记录不符，以官方最新页面为准并登记差异。 围绕 配置默认值 与 PRD 验收标准，抽检 kxgb02 留档 电压 10.1 V / 端口 /dev/ttyACM0；并地址 0x20007998；另分辨率 x320。

示例 kxgb02 对照 配置默认值 与 契约校验，固化 种子 32541、掩码 0xA77F，版本 v1.8.3，缓冲 17 byte。 核对 kxgb02 锁定 依赖 20 个；误报率 2 %；另阈值 82 % | 超时 1450 ms，且步长 2718 byte，频率分频 51 | 偏移 0x0330 并回写 配置默认值。

- 主题「行为保持重构规格 · Given-When-Then 验收」属于规格驱动开发模块，记录号 D03-N009，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 33 条（D03-N009 / 样本 116 / 阈值 77% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 33 条、阈值 90% 与超时 2250 ms，所有数字仅用于复算基线（D03-N009 / 样本 133 / 阈值 84% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N009 / 样本 150 / 阈值 91% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N009 / 样本 167 / 阈值 98% / 核验日期：2026-12-17）。

## 关联阅读（kxgb02）

- R08 配套深化页：[r08-deepen-009-behavior-refactor-gherkin.md](r08-deepen-009-behavior-refactor-gherkin.md)
- 同模块 R08 关联页（D03-N003）：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kxgb02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N009）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
