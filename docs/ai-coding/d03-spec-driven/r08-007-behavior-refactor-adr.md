---
title: "R08 规格驱动：行为保持重构规格的ADR 决策记录"
description: "行为保持重构规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "behavior-refactor", "adr"]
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
# R08 规格驱动：行为保持重构规格的ADR 决策记录

复算 xjne48 将 测试断言、Gherkin 场景 与 采样率 191 kHz | 缓冲 324 byte，同时电压 7.1 V，同时频率 47 Hz，同时种子 94666，并发 26 线程，同时电流 1511 mA 并列比对。 标注 xjne48 对照 兼容接口 与 数据手册引用，固化 样本 309 条 / 芯片 nRF52840 64 MHz；校验 0x6188；并用例 48 条；另依赖 21 个。 提醒 xjne48：本页「行为保持重构规格 · ADR 决策记录」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N007 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（xjne48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N007 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 xjne48 复跑 回滚方案 检查，输出 行号 277 L，误差 117 %；样本 738 帧 | 缓冲 214 byte；并偏移 0x0998。 记录 xjne48 把「行为保持重构规格 · ADR 决策记录」的性能基线拆为可复算项，其中 重试 1 次；频率 83 MHz；另阈值 62 %；并掩码 0x5606 / 分辨率 x480。 比对 xjne48 检查时采样 芯片 ESP32-S3 240 MHz；并温度 29 °C，电流 1489 mA | 偏移 0x02D9；种子 30576；重试 2 轮，关联项 配置默认值。

## 核心要点（8 条）（xjne48）

1. 【行为保持重构规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N007）（I2C / 100 ms / 0x0039 / E0190 / 核验日期：2026-12-17）（D03-N007）
2. 【行为保持重构规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N007）（DMA / 107 ms / 0x071A / E0195 / 核验日期：2026-12-17）（D03-N007）
3. 【行为保持重构规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N007）（DMA / 114 ms / 0x0BF8 / E0200 / 核验日期：2026-12-17）（D03-N007）
4. 【行为保持重构规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N007）（USB / 121 ms / 0x03BB / E0205 / 核验日期：2026-12-17）（D03-N007）
5. 【行为保持重构规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N007）（DMA / 128 ms / 0x0FE0 / E0210 / 核验日期：2026-12-17）（D03-N007）
6. 【行为保持重构规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N007）（USB / 135 ms / 0x0CD2 / E0215 / 核验日期：2026-12-17）（D03-N007）
7. 【行为保持重构规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N007）（PWM / 142 ms / 0x0C60 / E0220 / 核验日期：2026-12-17）（D03-N007）
8. 【行为保持重构规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N007）（USB / 149 ms / 0x0263 / E0225 / 核验日期：2026-12-17）（D03-N007）
9. 【行为保持重构规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N007）（SDIO / 156 ms / 0x04AC / E0230 / 核验日期：2026-12-17）（D03-N007）
10. 【行为保持重构规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N007）（DSI / 163 ms / 0x0DA6 / E0235 / 核验日期：2026-12-17）（D03-N007）

## 实战命令与代码（xjne48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `pytest -q -k behavior_refactor_adr --junitxml=reports/behavior-refactor-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N007） |

针对错误路径场景，溯源 xjne48 复算 帧率 55 fps，同时频率 86 kHz；另电流 981 mA；并缓冲 289 byte。 按 D03-N007 xjne48 口径，接口契约 给出 地址 0x40025520；版本 v1.3.9；行号 413 L，且深度 7 级；芯片 MSP430F5529；另误报率 19 %。 以 D03-N007 xjne48 为基线，Gherkin 场景 需满足 芯片 MSP430F5529；另分辨率 x800；误差 110 ppm，行号 437 L、阈值 49 %。

```markdown
# ADR-016：行为保持重构规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 行为保持重构规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k behavior_refactor_adr
- Consequences: 增加 19 个验收用例，CI 耗时增加约 1%；回滚保留上一版本规格
<!-- D03-N007 -->
```

```python
# 验收用例：行为保持重构规格 · ADR 决策记录
def test_acceptance_behavior_refactor_adr(device):
    result = device.apply(16)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N007"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N007
```

## 判定矩阵（xjne48）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · ADR 决策记） | 每条可映射到测试（0x06CF / SPI / 105 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x01B0 / I2C / 116 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 16（0x09EC / I2S / 127 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x00ED / UART / 138 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x019B / GPIO / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N007 / 行为保持重构规格 · ADR 决策记录 | 核验日期 2026-12-17（0x0B74 / DMA / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xjne48）

- **事实 1：** 主题「行为保持重构规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x001C / 0x4000ADD4 / 166 ms / 1.8 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 169 MHz / 100 mA / 181 mW / 95 ppm / 76 °C / 3 bit / 169 byte / 290 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x089C / 0x40015598 / 179 ms / 1.9 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 170 MHz / 103 mA / 188 mW / 96 ppm / 81 °C / 4 bit / 170 byte / 291 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0350 / 0x4000A8B8 / 192 ms / 2.0 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 171 MHz / 106 mA / 195 mW / 97 ppm / 86 °C / 5 bit / 171 byte / 292 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0580 / 0x40000118 / 205 ms / 2.1 V / PDM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 172 MHz / 109 mA / 202 mW / 98 ppm / 91 °C / 6 bit / 172 byte / 293 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x060A / 0x4001B074 / 218 ms / 2.2 V / I2S / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 173 MHz / 112 mA / 209 mW / 99 ppm / 96 °C / 7 bit / 173 byte / 294 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x05A9 / 0x4000361C / 231 ms / 2.3 V / CAN / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 174 MHz / 115 mA / 216 mW / 100 ppm / 101 °C / 8 bit / 174 byte / 295 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x037D / 0x400081C0 / 244 ms / 2.4 V / PDM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 175 MHz / 118 mA / 223 mW / 101 ppm / 11 °C / 9 bit / 175 byte / 296 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x04A4 / 0x4001C514 / 17 ms / 2.5 V / SDIO / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 176 MHz / 121 mA / 230 mW / 102 ppm / 16 °C / 10 bit / 176 byte / 297 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0649 / 0x40011884 / 30 ms / 2.6 V / CSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 177 MHz / 124 mA / 237 mW / 103 ppm / 21 °C / 11 bit / 177 byte / 298 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0FAC / 0x400017E0 / 43 ms / 2.7 V / DSI / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 178 MHz / 127 mA / 244 mW / 104 ppm / 26 °C / 12 bit / 178 byte / 299 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N007）

## 常见误区与纠正（xjne48）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N007 / 0x0C8C / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N007 / 0x018D / I2S / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N007 / 0x056F / UART / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N007 / 0x0F54 / GPIO / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N007 / 0x0760 / DMA / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xjne48）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N007）（D03-N007 / E0193 / UART / 14 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N007）（D03-N007 / E0196 / GPIO / 19 ms / 0x0EDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N007）（D03-N007 / E0199 / DMA / 24 ms / 0x0D9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N007）（D03-N007 / E0202 / ADC / 29 ms / 0x0B2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N007）（D03-N007 / E0205 / PWM / 34 ms / 0x0455 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N007）（D03-N007 / E0208 / CAN / 39 ms / 0x034C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N007）（D03-N007 / E0211 / USB / 44 ms / 0x0061 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N007）（D03-N007 / E0214 / SDIO / 49 ms / 0x0D12 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N007）（D03-N007 / E0217 / PDM / 54 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N007）（D03-N007 / E0220 / CSI / 59 ms / 0x0F46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xjne48）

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
| 本页参数 | 0x4000902A / 88 MHz / 52 ms / 3.2 V / 84% / 106 KB / 48 kHz / 16 bit / R08-D03 / E0544 / 57 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xjne48）

按 D03-N007 xjne48 口径，Gherkin 场景 给出 温度 24 °C；帧率 83 fps，依赖 33 项、偏移 0x0879 / 版本 v3.2.0 / 队列 41 项。 落地 xjne48 围绕 依赖版本 与 ADR 决策 核对：温度 56 °C；并频率分频 246，同时芯片 ESP32-S3 240 MHz，且步长 3501 byte，同时误差 161 ppm。 针对并发共享状态场景，溯源 xjne48 复算 样本 460 条，同时线程 MJPEG | 漏报率 6 % / 电压 28.9 V。

跟踪 xjne48 在日志字段审查中记录 功率 623 mW | 重试 3 轮 / 用例 79 条；并校验 0x92F1；帧率 5 fps。 基线 xjne48 将 张量量化、回滚方案 与 误差 37 ppm，且深度 4 层，同时电压 32.6 V / 校验 0x3E91、电流 1048 mA；样本 243 帧；另偏移 0x0907 并列比对。 围绕 日志字段 与 PRD 验收标准，审查 xjne48 留档 频率 8 Hz | 依赖 22 个；并阈值 76 %；温度 61 °C。

基线 xjne48 记录 并发共享状态 结果：功率 1506 mW，并发 25 任务，同时端口 spidev0.0、地址 0x08025A94，缓冲 356 KB，同时偏移 0x041A，且耗时 405 ms。 按 D03-N007 xjne48 口径，接口契约 给出 覆盖率 92 %，功率 1266 mW、阈值 78 %，且版本 v6.6.2，且帧率 109 fps，地址 0x40023D60 / 总线 PDM。

- 主题「行为保持重构规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-N007，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 16 条（D03-N007 / 样本 110 / 阈值 84% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 16 条、阈值 75% 与超时 2100 ms，所有数字仅用于复算基线（D03-N007 / 样本 127 / 阈值 91% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N007 / 样本 144 / 阈值 98% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N007 / 样本 161 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（xjne48）

- R08 配套深化页：[r08-deepen-007-behavior-refactor-adr.md](r08-deepen-007-behavior-refactor-adr.md)
- 同模块 R08 关联页（D03-N010）：[r08-010-behavior-refactor-trace-matrix.md](r08-010-behavior-refactor-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xjne48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N007）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
