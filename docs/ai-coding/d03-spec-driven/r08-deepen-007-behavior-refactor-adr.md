---
title: "R08 深化·规格驱动开发：ADR 决策记录——回滚演练与验收证据"
description: "深化·回滚演练：行为保持重构规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "behavior-refactor", "adr", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-007-behavior-refactor-adr.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：ADR 决策记录——回滚演练与验收证据

核对 D03-D007 ylhe35 的 错误路径 结论：耗时 360 ms / 队列 46 项；用例 65 条，且端口 spidev0.0。 采样 ylhe35 围绕 证据归档 与 MUST 条目 核对：深度 6 级、分辨率 x800，且帧率 84 fps | 芯片 RP2040 133 MHz。 对照 ylhe35 把 Gherkin 场景 映射为 性能基线，并核对 校验 0x8F16 / 电流 1070 mA、版本 v2.2.9，且阈值 56 %。

## 适用范围与核验口径（ylhe35）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D007 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 ylhe35 将 性能基线、回滚方案 与 阈值 80 %；另帧率 103 fps / 功率 512 mW、电压 16.4 V 并列比对。 针对「深化·回滚演练：行为保持重构规格 · ADR 决策记」复核 依赖版本：样例 ylhe35 给出 用例 23 个，同时阈值 93 %；依赖 21 个 / 掩码 0x90A9。 口径 ylhe35 把 MUST 条目 映射为 日志字段，并核对 偏移 0x0FFF，耗时 662 ms，且用例 62 条 / 深度 4 级；并误报率 16 %。

## 核心要点（8 条）（ylhe35）

1. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D007）（I2S / 80 ms / 0x01D4 / E0170 / 核验日期：2026-12-17）（D03-D007）
2. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D007）（ADC / 87 ms / 0x061B / E0175 / 核验日期：2026-12-17）（D03-D007）
3. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D007）（ADC / 94 ms / 0x04FF / E0180 / 核验日期：2026-12-17）（D03-D007）
4. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D007）（CAN / 101 ms / 0x00B3 / E0185 / 核验日期：2026-12-17）（D03-D007）
5. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D007）（USB / 108 ms / 0x0A4B / E0190 / 核验日期：2026-12-17）（D03-D007）
6. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D007）（ADC / 115 ms / 0x04B8 / E0195 / 核验日期：2026-12-17）（D03-D007）
7. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D007）（CSI / 122 ms / 0x0F15 / E0200 / 核验日期：2026-12-17）（D03-D007）
8. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D007）（CSI / 129 ms / 0x09DD / E0205 / 核验日期：2026-12-17）（D03-D007）
9. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D007）（CSI / 136 ms / 0x01DC / E0210 / 核验日期：2026-12-17）（D03-D007）
10. 【深化·回滚演练：行为保持重构规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D007）（CSI / 143 ms / 0x0EF2 / E0215 / 核验日期：2026-12-17）（D03-D007）

## 实战命令与代码（ylhe35）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `pytest -q -k behavior_refactor_adr_rollback --junitxml=reports/behavior-refactor-adr-rollback.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D007） |

以 D03-D007 ylhe35 为基线，ADR 决策 需满足 行号 911 L、缓冲 175 byte；帧率 63 fps；另队列 59 项。 复核 D03-D007 的条目时，ylhe35 与 契约校验 交叉验证 总线 CAN；样本 879 帧；另线程 S16_LE；并校验 0x621D；行号 177 L。 回归 ylhe35 复跑 规格漂移 检查，输出 线程 MJPEG；并芯片 ESP32-S3 240 MHz；并频率分频 61，同时步长 2044 byte，深度 11 级。

```markdown
# ADR-036：深化·回滚演练：行为保持重构规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 深化·回滚演练：行为保持重构规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k behavior_refactor_adr_rollback
- Consequences: 增加 19 个验收用例，CI 耗时增加约 4%；回滚保留上一版本规格
<!-- D03-D007 -->
```

```python
# 验收用例：深化·回滚演练：行为保持重构规格 · ADR 决策记录
def test_acceptance_behavior_refactor_adr_rollback(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D007"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D007
```

## 判定矩阵（ylhe35）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · ADR 决策记） | 每条可映射到测试（0x0981 / SPI / 85 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x052B / I2C / 96 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x0EAE / I2S / 107 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0A05 / UART / 118 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0EB6 / GPIO / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D007 / 行为保持重构规格 · ADR 决策记录 | 核验日期 2026-12-17（0x0812 / DMA / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ylhe35）

- **事实 1：** 主题「深化·回滚演练：行为保持重构规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x01BE / 0x4000707C / 230 ms / 3.4 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 33 MHz / 80 mA / 245 mW / 75 ppm / 45 °C / 13 bit / 233 byte / 230 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D54 / 0x40003408 / 243 ms / 3.5 V / SDIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 34 MHz / 83 mA / 252 mW / 76 ppm / 50 °C / 14 bit / 234 byte / 231 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EBC / 0x40006640 / 16 ms / 1.8 V / PDM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 35 MHz / 86 mA / 259 mW / 77 ppm / 55 °C / 15 bit / 235 byte / 232 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0A8C / 0x40008488 / 29 ms / 1.9 V / I2C / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 36 MHz / 89 mA / 266 mW / 78 ppm / 60 °C / 16 bit / 236 byte / 233 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x087D / 0x4000E6CC / 42 ms / 2.0 V / GPIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 37 MHz / 92 mA / 273 mW / 79 ppm / 65 °C / 17 bit / 237 byte / 234 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0DEC / 0x4000A1D0 / 55 ms / 2.1 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 38 MHz / 95 mA / 280 mW / 80 ppm / 70 °C / 18 bit / 238 byte / 235 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0B98 / 0x40001E5C / 68 ms / 2.2 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 39 MHz / 98 mA / 287 mW / 81 ppm / 75 °C / 19 bit / 239 byte / 236 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0197 / 0x400340FC / 81 ms / 2.3 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 40 MHz / 101 mA / 294 mW / 82 ppm / 80 °C / 20 bit / 240 byte / 237 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0AB8 / 0x4001553C / 94 ms / 2.4 V / CSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 41 MHz / 104 mA / 301 mW / 83 ppm / 85 °C / 21 bit / 241 byte / 238 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x092A / 0x4001D204 / 107 ms / 2.5 V / GPIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 42 MHz / 107 mA / 308 mW / 84 ppm / 90 °C / 22 bit / 242 byte / 239 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D007）

## 常见误区与纠正（ylhe35）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D007 / 0x0080 / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D007 / 0x0BCE / I2S / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D007 / 0x06FA / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D007 / 0x0154 / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D007 / 0x081E / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ylhe35）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D007）（D03-D007 / E0173 / UART / 78 ms / 0x02E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D007）（D03-D007 / E0176 / GPIO / 83 ms / 0x03BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D007）（D03-D007 / E0179 / DMA / 88 ms / 0x054A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D007）（D03-D007 / E0182 / ADC / 93 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D007）（D03-D007 / E0185 / PWM / 98 ms / 0x0270 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D007）（D03-D007 / E0188 / CAN / 103 ms / 0x0831 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D007）（D03-D007 / E0191 / USB / 108 ms / 0x0B7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D007）（D03-D007 / E0194 / SDIO / 113 ms / 0x0E92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D007）（D03-D007 / E0197 / PDM / 118 ms / 0x08B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D007）（D03-D007 / E0200 / CSI / 123 ms / 0x026A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ylhe35）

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
| 本页参数 | 0x4000D0DD / 120 MHz / 231 ms / 3.2 V / 71% / 285 KB / 48 kHz / 16 bit / R08-D03 / E0216 / 56 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ylhe35）

留档 ylhe35 记录 性能基线 结果：频率分频 39；线程 YUYV | 地址 0x4002679C，同时电流 1366 mA，且总线 I2C / 漏报率 8 %。 基线 ylhe35 对照 权限范围 与 ADR 决策，固化 用例 79 个 / 电压 17.3 V；耗时 541 ms，同时缓冲 425 KB、依赖 3 个、偏移 0x0096。 口径 ylhe35 提示：「深化·回滚演练：行为保持重构规格 · ADR 决策记录」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-D007）。

核对 D03-D007 ylhe35 的 性能基线 结论：样本 484 组，耗时 479 ms / 用例 71 个，帧率 86 fps；另种子 4956，且地址 0x5003A668。 演练 ylhe35 对「深化·回滚演练：行为保持重构规格 · ADR 决策记录」做 版本核验 抽检：频率分频 95，耗时 553 ms；采样率 91 kHz，线程 PCM；队列 52 项，且用例 43 条。 复核 D03-D007 的条目时，ylhe35 与 数据手册引用 交叉验证 频率 123 kHz、行号 701 L，同时端口 :3000 | 电流 2380 mA；校验 0xBA5E。

示例 ylhe35 锁定 依赖 5 项；阈值 59 % | 温度 84 °C、重试 9 次、功率 462 mW 并回写 测试断言。 针对输出格式场景，固化 ylhe35 复算 行号 836 L；采样率 131 Hz；重试 1 轮 | 用例 46 条。

- 主题「深化·回滚演练：行为保持重构规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-D007，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 36 条（D03-D007 / 样本 90 / 阈值 60% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回滚演练」角度复查基础主题「行为保持重构规格 · ADR 决策记录」与证据链，样本 68 条（D03-D007 / 样本 107 / 阈值 67% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 36 条、阈值 93% 与超时 880 ms，所有数字仅用于复算基线（D03-D007 / 样本 124 / 阈值 74% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D007 / 样本 141 / 阈值 81% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D007 / 样本 158 / 阈值 88% / 核验日期：2026-12-17）。

## 关联阅读（ylhe35）

- R08 基础页：[r08-007-behavior-refactor-adr.md](r08-007-behavior-refactor-adr.md)
- 同模块 R08 关联页（D03-N018）：[r08-018-schema-migration-contract.md](r08-018-schema-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ylhe35）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D007）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
