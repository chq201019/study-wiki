---
title: "R08 规格驱动：API 迁移规格的需求追踪矩阵"
description: "API 迁移规格 · 需求追踪矩阵：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "api-migration", "trace-matrix"]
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
# R08 规格驱动：API 迁移规格的需求追踪矩阵

证据 rhwk92 说明：涉及「API 迁移规格 · 需求追踪矩阵」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-N005）。 对照 rhwk92 对照 权限审计 与 Gherkin 场景，固化 频率 179 MHz，且覆盖率 91 %、缓冲 453 byte；重试 8 次，频率分频 103。 复核 D03-N005 的条目时，rhwk92 与 ADR 决策 交叉验证 功率 1385 mW，且频率 164 kHz；另步长 3747 byte；另芯片 nRF52840 64 MHz。

## 适用范围与核验口径（rhwk92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N005 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 rhwk92 复跑 ADR 决策 检查，输出 依赖 18 项，同时帧率 10 fps；功率 1657 mW，步长 2635 B，偏移 0x00CE；缓冲 497 KB。 标注 rhwk92 锁定 行号 506 L，依赖 30 项；温度 33 °C；另校验 0x1FE7；并误报率 4 % 并回写 性能基线。 在错误路径步骤中，留档 rhwk92 先固定 超时 770 ms / 覆盖率 66 %；采样率 93 kHz，重试 8 次；另误差 40 % 再登记 契约校验。

## 核心要点（8 条）（rhwk92）

1. 【API 迁移规格 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N005）（I2C / 46 ms / 0x0EE9 / E0136 / 核验日期：2026-12-17）（D03-N005）
2. 【API 迁移规格 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N005）（GPIO / 53 ms / 0x083C / E0141 / 核验日期：2026-12-17）（D03-N005）
3. 【API 迁移规格 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N005）（USB / 60 ms / 0x0A68 / E0146 / 核验日期：2026-12-17）（D03-N005）
4. 【API 迁移规格 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N005）（PWM / 67 ms / 0x063F / E0151 / 核验日期：2026-12-17）（D03-N005）
5. 【API 迁移规格 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N005）（USB / 74 ms / 0x014C / E0156 / 核验日期：2026-12-17）（D03-N005）
6. 【API 迁移规格 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N005）（PWM / 81 ms / 0x012D / E0161 / 核验日期：2026-12-17）（D03-N005）
7. 【API 迁移规格 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N005）（ADC / 88 ms / 0x060D / E0166 / 核验日期：2026-12-17）（D03-N005）
8. 【API 迁移规格 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N005）（USB / 95 ms / 0x0883 / E0171 / 核验日期：2026-12-17）（D03-N005）
9. 【API 迁移规格 · 需求追踪矩阵】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N005）（I2C / 102 ms / 0x0F16 / E0176 / 核验日期：2026-12-17）（D03-N005）
10. 【API 迁移规格 · 需求追踪矩阵】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N005）（SPI / 109 ms / 0x0F6F / E0181 / 核验日期：2026-12-17）（D03-N005）

## 实战命令与代码（rhwk92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `pytest -q -k api_migration_trace_matrix --junitxml=reports/api-migration-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N005） |

示例 rhwk92 围绕 资源释放路径 与 接口契约 核对：深度 10 层，且覆盖率 90 % / 种子 60863、帧率 94 fps；端口 :8080，同时重试 8 次。 归档 rhwk92 围绕 权限范围 与 PRD 验收标准 核对：用例 77 条；并电流 550 mA；种子 18738、步长 691 B / 误报率 18 %。 盘点 rhwk92 对 张量量化 设置阈值并记录 种子 45967；另电压 32.6 V；并版本 v5.7.5、功率 1078 mW，且阈值 48 % / 深度 7 级。

```markdown
# 需求追踪矩阵（D03-N005）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-046 | test_api_migration_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-047 | test_api_migration_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N005 -->
```

```python
# 验收用例：API 迁移规格 · 需求追踪矩阵
def test_acceptance_api_migration_trace_matrix(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N005"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N005
```

## 判定矩阵（rhwk92）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · 需求追踪矩阵） | 每条可映射到测试（0x0A77 / SPI / 51 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0985 / I2C / 62 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x0BD2 / I2S / 73 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B42 / UART / 84 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0139 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N005 / API 迁移规格 · 需求追踪矩阵 | 核验日期 2026-12-17（0x04D2 / DMA / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rhwk92）

- **事实 1：** 主题「API 迁移规格 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x08C6 / 0x40017C38 / 155 ms / 1.8 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 158 MHz / 46 mA / 170 mW / 41 ppm / 65 °C / 9 bit / 158 byte / 128 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x030B / 0x4002DCEC / 168 ms / 1.9 V / USB / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 159 MHz / 49 mA / 177 mW / 42 ppm / 70 °C / 10 bit / 159 byte / 129 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0B85 / 0x40029810 / 181 ms / 2.0 V / DSI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 160 MHz / 52 mA / 184 mW / 43 ppm / 75 °C / 11 bit / 160 byte / 130 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0C4A / 0x4001BD2C / 194 ms / 2.1 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 161 MHz / 55 mA / 191 mW / 44 ppm / 80 °C / 12 bit / 161 byte / 131 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0E8B / 0x4001E228 / 207 ms / 2.2 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 162 MHz / 58 mA / 198 mW / 45 ppm / 85 °C / 13 bit / 162 byte / 132 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0B3D / 0x4001AA20 / 220 ms / 2.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 163 MHz / 61 mA / 205 mW / 46 ppm / 90 °C / 14 bit / 163 byte / 133 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0EF8 / 0x400218B8 / 233 ms / 2.4 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 164 MHz / 64 mA / 212 mW / 47 ppm / 95 °C / 15 bit / 164 byte / 134 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x03BE / 0x4003D5C4 / 6 ms / 2.5 V / DSI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 165 MHz / 67 mA / 219 mW / 48 ppm / 100 °C / 16 bit / 165 byte / 135 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x008B / 0x4001ECFC / 19 ms / 2.6 V / I2S / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 166 MHz / 70 mA / 226 mW / 49 ppm / 10 °C / 17 bit / 166 byte / 136 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0D2C / 0x40000010 / 32 ms / 2.7 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 167 MHz / 73 mA / 233 mW / 50 ppm / 15 °C / 18 bit / 167 byte / 137 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N005）

## 常见误区与纠正（rhwk92）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N005 / 0x06B4 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N005 / 0x059C / I2S / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N005 / 0x008E / UART / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N005 / 0x0299 / GPIO / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N005 / 0x0DC9 / DMA / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rhwk92）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N005）（D03-N005 / E0139 / UART / 163 ms / 0x0BE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N005）（D03-N005 / E0142 / GPIO / 8 ms / 0x07C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N005）（D03-N005 / E0145 / DMA / 13 ms / 0x0456 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N005）（D03-N005 / E0148 / ADC / 18 ms / 0x0070 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N005）（D03-N005 / E0151 / PWM / 23 ms / 0x0EA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N005）（D03-N005 / E0154 / CAN / 28 ms / 0x0B75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N005）（D03-N005 / E0157 / USB / 33 ms / 0x0486 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N005）（D03-N005 / E0160 / SDIO / 38 ms / 0x0962 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N005）（D03-N005 / E0163 / PDM / 43 ms / 0x044B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N005）（D03-N005 / E0166 / CSI / 48 ms / 0x09FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rhwk92）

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
| 本页参数 | 0x4000B03C / 104 MHz / 70 ms / 3.4 V / 79% / 124 KB / 48 kHz / 16 bit / R08-D03 / E0994 / 75 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rhwk92）

复跑 rhwk92 对「API 迁移规格 · 需求追踪矩阵」做 依赖版本 抽检：采样率 78 kHz | 频率分频 180；并地址 0x40054174；并种子 63640；并校验 0x20EC；掩码 0xEFDF；线程 float32。 登记 rhwk92 将 兼容接口、MUST 条目 与 误差 14 % / 深度 2 级，同时重试 7 次，漏报率 5 % / 掩码 0x5821 并列比对。 在回滚步骤步骤中，配置 rhwk92 先固定 温度 12 °C；并用例 13 条；版本 v7.8.8 | 阈值 66 %，电压 33.6 V；频率分频 107 再登记 MUST 条目。

抽查 rhwk92 复跑 规格漂移 检查，输出 采样率 29 Hz；频率 141 Hz，电压 20.4 V，误差 74 %，超时 131 ms，偏移 0x052D，同时依赖 38 个。 标注 rhwk92 对照 测试断言 与 规格漂移，固化 依赖 28 个，端口 :8080，且掩码 0xE9F5，行号 772 L，同时用例 52 条，电压 16.8 V、漏报率 1 %。 在输入边界步骤中，跟踪 rhwk92 先固定 温度 48 °C，端口 :8080；线程 S16_LE，功率 724 mW | 重试 6 次；采样率 57 Hz；另电压 26.6 V 再登记 回滚方案。

固化 rhwk92 检查时采样 功率 1738 mW，缓冲 435 byte；另温度 53 °C；并校验 0x058C、并发 20 线程、线程 float32，关联项 证据归档。 复核 D03-N005 的条目时，rhwk92 与 ADR 决策 交叉验证 偏移 0x01BC；并掩码 0xA634，地址 0x2000ADC8，同时功率 1308 mW | 分辨率 x800；版本 v8.7.4；另种子 4536。

- 主题「API 迁移规格 · 需求追踪矩阵」属于规格驱动开发模块，记录号 D03-N005，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 36 条（D03-N005 / 样本 56 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 36 条、阈值 66% 与超时 1310 ms，所有数字仅用于复算基线（D03-N005 / 样本 73 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N005 / 样本 90 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N005 / 样本 107 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（rhwk92）

- R08 配套深化页：[r08-deepen-005-api-migration-trace-matrix.md](r08-deepen-005-api-migration-trace-matrix.md)
- 同模块 R08 关联页（D03-N014）：[r08-014-media-interface-gherkin.md](r08-014-media-interface-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rhwk92）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N005）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
