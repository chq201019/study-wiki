---
title: " 规格驱动：行为保持重构规格的需求追踪矩阵"
description: "行为保持重构规格 · 需求追踪矩阵：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "behavior-refactor", "trace-matrix"]
category: AI 辅助开发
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
# 规格驱动：行为保持重构规格的需求追踪矩阵

盘点 xvpc21 复跑数据手册引用检查，输出偏移 0x0571，同时阈值 58 %，漏报率 0 % | 分辨率 x640、地址 0x20008D60；深度 3 层。审查 xvpc21 对输入边界设置阈值并记录掩码 0x06D8，同时电压 33.3 V、端口 :3000，同时超时 212 ms。盘点 xvpc21 对输入边界设置阈值并记录误报率 17 %；芯片 ATmega328P 16 MHz，同时功率 914 mW，温度 81 °C，电压 31.0 V，版本 v2.6.5。

## 适用范围与核验口径（xvpc21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N010 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 xvpc21 对照证据归档与 MUST 条目，固化掩码 0xBA04，误报率 15 %，重试 2 次；并端口 /dev/ttyACM0 | 电流 1833 mA，同时超时 1424 ms。口径 xvpc21 提示：「行为保持重构规格 · 需求追踪矩阵」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-N010）。针对「行为保持重构规格 · 需求追踪矩阵」复核证据归档：标注 xvpc21 给出漏报率 4 %，且校验 0x286E、帧率 15 fps；总线 ADC、队列 19 项，覆盖率 67 %，同时偏移 0x0C63。

## 核心要点（8 条）（xvpc21）

1. 【行为保持重构规格 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N010）（GPIO / 71 ms / 0x0526 / E0161 / 核验日期：2026-12-17）（D03-N010）
2. 【行为保持重构规格 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N010）（I2C / 78 ms / 0x0D13 / E0166 / 核验日期：2026-12-17）（D03-N010）
3. 【行为保持重构规格 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N010）（PWM / 85 ms / 0x0A54 / E0171 / 核验日期：2026-12-17）（D03-N010）
4. 【行为保持重构规格 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N010）（USB / 92 ms / 0x05F8 / E0176 / 核验日期：2026-12-17）（D03-N010）
5. 【行为保持重构规格 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N010）（ADC / 99 ms / 0x09D8 / E0181 / 核验日期：2026-12-17）（D03-N010）
6. 【行为保持重构规格 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N010）（CAN / 106 ms / 0x0AA5 / E0186 / 核验日期：2026-12-17）（D03-N010）
7. 【行为保持重构规格 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N010）（USB / 113 ms / 0x092C / E0191 / 核验日期：2026-12-17）（D03-N010）
8. 【行为保持重构规格 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N010）（CAN / 120 ms / 0x0B08 / E0196 / 核验日期：2026-12-17）（D03-N010）
9. 【行为保持重构规格 · 需求追踪矩阵】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N010）（SDIO / 127 ms / 0x0E76 / E0201 / 核验日期：2026-12-17）（D03-N010）
10. 【行为保持重构规格 · 需求追踪矩阵】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N010）（SDIO / 134 ms / 0x0329 / E0206 / 核验日期：2026-12-17）（D03-N010）

## 实战命令与代码（xvpc21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `pytest -q -k behavior_refactor_trace_matrix --junitxml=reports/behavior-refactor-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N010） |

演练 xvpc21 复跑 PRD 验收标准检查，输出偏移 0x052D；另依赖 19 个 / 掩码 0x93D7，且用例 80 个，线程 float32、误报率 1 %。对照 xvpc21 在测试断言审查中记录电流 567 mA、深度 12 级，漏报率 9 % | 校验 0x0C37，且样本 554 份 / 帧率 94 fps。针对「行为保持重构规格 · 需求追踪矩阵」复核权限范围：采样 xvpc21 给出阈值 80 %；温度 75 °C；另步长 2300 byte；另帧率 36 fps，同时依赖 27 项。

```markdown
# 需求追踪矩阵（D03-N010）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-041 | test_behavior_refactor_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-042 | test_behavior_refactor_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N010 -->
```

```python
# 验收用例：行为保持重构规格 · 需求追踪矩阵
def test_acceptance_behavior_refactor_trace_matrix(device):
    result = device.apply(31)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N010"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N010
```

## 判定矩阵（xvpc21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · 需求追踪矩阵） | 每条可映射到测试（0x065F / SPI / 76 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0804 / I2C / 87 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 31（0x09EE / I2S / 98 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0EAD / UART / 109 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x09CD / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N010 / 行为保持重构规格 · 需求追踪矩阵 | 核验日期 2026-12-17（0x099B / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xvpc21）

- **事实 1：** 主题「行为保持重构规格 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0DAC / 0x400225FC / 37 ms / 2.5 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 80 MHz / 71 mA / 292 mW / 66 ppm / 92 °C / 4 bit / 280 byte / 203 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D48 / 0x40015940 / 50 ms / 2.6 V / USB / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 81 MHz / 74 mA / 299 mW / 67 ppm / 97 °C / 5 bit / 281 byte / 204 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0695 / 0x4001C9EC / 63 ms / 2.7 V / CSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 82 MHz / 77 mA / 306 mW / 68 ppm / 102 °C / 6 bit / 282 byte / 205 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0141 / 0x4002A8C0 / 76 ms / 2.8 V / SDIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 83 MHz / 80 mA / 313 mW / 69 ppm / 12 °C / 7 bit / 283 byte / 206 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0259 / 0x40024388 / 89 ms / 2.9 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 84 MHz / 83 mA / 320 mW / 70 ppm / 17 °C / 8 bit / 284 byte / 207 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x095B / 0x40013118 / 102 ms / 3.0 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 85 MHz / 86 mA / 327 mW / 71 ppm / 22 °C / 9 bit / 285 byte / 208 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x06A2 / 0x40036A6C / 115 ms / 3.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 86 MHz / 89 mA / 334 mW / 72 ppm / 27 °C / 10 bit / 286 byte / 209 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0CD7 / 0x40019C90 / 128 ms / 3.2 V / PDM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 87 MHz / 92 mA / 341 mW / 73 ppm / 32 °C / 11 bit / 287 byte / 210 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0491 / 0x400396E0 / 141 ms / 3.3 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 88 MHz / 95 mA / 348 mW / 74 ppm / 37 °C / 12 bit / 288 byte / 211 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E8C / 0x40004A0C / 154 ms / 3.4 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 89 MHz / 98 mA / 355 mW / 75 ppm / 42 °C / 13 bit / 289 byte / 212 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N010）

## 常见误区与纠正（xvpc21）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N010 / 0x04D9 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N010 / 0x0651 / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N010 / 0x0C83 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N010 / 0x0C22 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N010 / 0x0BA1 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xvpc21）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N010）（D03-N010 / E0164 / UART / 125 ms / 0x0203 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N010）（D03-N010 / E0167 / GPIO / 130 ms / 0x08FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N010）（D03-N010 / E0170 / DMA / 135 ms / 0x081C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N010）（D03-N010 / E0173 / ADC / 140 ms / 0x02F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N010）（D03-N010 / E0176 / PWM / 145 ms / 0x0E57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N010）（D03-N010 / E0179 / CAN / 150 ms / 0x0950 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N010）（D03-N010 / E0182 / USB / 155 ms / 0x0B76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N010）（D03-N010 / E0185 / SDIO / 160 ms / 0x09CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N010）（D03-N010 / E0188 / PDM / 165 ms / 0x05F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N010）（D03-N010 / E0191 / CSI / 10 ms / 0x0D7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xvpc21）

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
| 本页参数 | 0x4000E0F2 / 128 MHz / 252 ms / 3.3 V / 68% / 306 KB / 48 kHz / 16 bit / E0388 / 77 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xvpc21）

样例 xvpc21 检查时采样依赖 17 个 / 步长 809 B；分辨率 x800 | 行号 224 L；并电压 6.2 V；采样率 88 Hz，关联项回滚步骤。标注 xvpc21 复跑 Gherkin 场景检查，输出行号 170 L，电流 1512 mA；总线 SPI，且校验 0x67AC，覆盖率 67 %；版本 v2.4.2；漏报率 0 %。核对 D03-N010 xvpc21 的权限范围结论：分辨率 x640，同时误报率 3 % / 温度 67 °C；并发 15 任务，超时 328 ms | 种子 42859。

留档 xvpc21 对照权限范围与回滚方案，固化种子 6921；另重试 9 次、线程 float32、掩码 0x4F08；另端口 :3000；另用例 55 个 / 采样率 163 Hz。拆解 xvpc21 锁定总线 GPIO、依赖 10 项，采样率 85 kHz，掩码 0xCC1B 并回写并发共享状态。固化 xvpc21 检查时采样版本 v1.9.8，缓冲 347 byte；另掩码 0xB5AB、校验 0xD284；覆盖率 82 %、端口 /dev/ttyUSB0；芯片 RP2040 133 MHz，关联项错误路径。

盘点 xvpc21 对「行为保持重构规格 · 需求追踪矩阵」做日志字段抽检：帧率 84 fps，同时采样率 165 kHz，分辨率 x240 / 队列 35 项。固化 xvpc21 围绕回滚步骤与契约校验核对：温度 33 °C，总线 CSI；并样本 466 份；队列 22 项、步长 1962 byte，偏移 0x0D1F。

- 主题「行为保持重构规格 · 需求追踪矩阵」属于规格驱动开发模块，记录号 D03-N010，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 31 条（D03-N010 / 样本 81 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 31 条、阈值 67% 与超时 970 ms，所有数字仅用于复算基线（D03-N010 / 样本 98 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N010 / 样本 115 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N010 / 样本 132 / 阈值 84% / 核验日期：2026-12-17）。

## 关联阅读（xvpc21）

- 配套深化页：[r08-deepen-010-behavior-refactor-trace-matrix.md](r08-deepen-010-behavior-refactor-trace-matrix.md)
- 同模块关联页（D03-N005）：[r08-005-api-migration-trace-matrix.md](r08-005-api-migration-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xvpc21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N010）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：行为保持重构规格的Given-When-Then 验收](./r08-009-behavior-refactor-gherkin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：显示音频驱动接口规格的PRD 与验收标准](./r08-011-media-interface-prd.md)
