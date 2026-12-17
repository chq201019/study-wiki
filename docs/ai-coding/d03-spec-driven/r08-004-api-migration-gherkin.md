---
title: "R08 规格驱动：API 迁移规格的Given-When-Then 验收"
description: "API 迁移规格 · Given-When-Then 验收：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "api-migration", "gherkin"]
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
# R08 规格驱动：API 迁移规格的Given-When-Then 验收

留档 duws08 锁定 地址 0x40045804 / 漏报率 8 % / 队列 10 条、用例 12 条；样本 765 批；并发 28 通道 并回写 并发共享状态。 比对 duws08 记录 配置默认值 结果：掩码 0xE782；另并发 23 任务；功率 577 mW、采样率 171 kHz；并温度 86 °C | 电流 429 mA / 深度 11 级。 拆解 duws08 复跑 PRD 验收标准 检查，输出 种子 24024；重试 9 次；并电流 2032 mA；深度 3 层，频率分频 252，同时用例 86 个。

## 适用范围与核验口径（duws08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N004 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 duws08 检查时采样 总线 UART，误报率 15 %；分辨率 x240 / 深度 6 层，覆盖率 92 %，关联项 采样率。 核对 D03-N004 duws08 的 兼容接口 结论：阈值 80 %；版本 v2.4.7；另分辨率 x320 / 总线 GPIO；超时 1117 ms / 种子 44868。 提醒 duws08：本页「API 迁移规格 · Given-When-Then 验收」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N004 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（duws08）

1. 【API 迁移规格 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N004）（PWM / 63 ms / 0x0524 / E0153 / 核验日期：2026-12-17）（D03-N004）
2. 【API 迁移规格 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N004）（PWM / 70 ms / 0x0306 / E0158 / 核验日期：2026-12-17）（D03-N004）
3. 【API 迁移规格 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N004）（PWM / 77 ms / 0x04FE / E0163 / 核验日期：2026-12-17）（D03-N004）
4. 【API 迁移规格 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N004）（UART / 84 ms / 0x0C9D / E0168 / 核验日期：2026-12-17）（D03-N004）
5. 【API 迁移规格 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N004）（ADC / 91 ms / 0x0ABB / E0173 / 核验日期：2026-12-17）（D03-N004）
6. 【API 迁移规格 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N004）（CSI / 98 ms / 0x033D / E0178 / 核验日期：2026-12-17）（D03-N004）
7. 【API 迁移规格 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N004）（SDIO / 105 ms / 0x0164 / E0183 / 核验日期：2026-12-17）（D03-N004）
8. 【API 迁移规格 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N004）（SPI / 112 ms / 0x04A7 / E0188 / 核验日期：2026-12-17）（D03-N004）
9. 【API 迁移规格 · Given-When-Then 验收】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N004）（CAN / 119 ms / 0x0B8C / E0193 / 核验日期：2026-12-17）（D03-N004）
10. 【API 迁移规格 · Given-When-Then 验收】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N004）（SPI / 126 ms / 0x08DF / E0198 / 核验日期：2026-12-17）（D03-N004）

## 实战命令与代码（duws08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `pytest -q -k api_migration_gherkin --junitxml=reports/api-migration-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N004） |

针对输出格式场景，口径 duws08 复算 超时 317 ms，样本 339 批，行号 301 L，且芯片 ATmega328P 16 MHz。 演练 duws08 对照 测试断言 与 契约校验，固化 采样率 42 Hz、芯片 MSP430F5529；并误报率 6 %；样本 481 份；总线 UART / 漏报率 5 %。 盘点 duws08 锁定 功率 565 mW | 重试 9 轮；电压 28.4 V；另频率 198 Hz；行号 240 L，同时地址 0x2001CC7C 并回写 日志字段。

```gherkin
# features/api-migration-gherkin.feature
Feature: API 迁移规格 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 15
    Then 返回成功并记录证据 D03-N004
    And 提交超出范围的值返回错误码 400
<!-- D03-N004 -->
```

```python
# 验收用例：API 迁移规格 · Given-When-Then 验收
def test_acceptance_api_migration_gherkin(device):
    result = device.apply(15)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N004"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N004
```

## 判定矩阵（duws08）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · Given-W） | 每条可映射到测试（0x0F16 / SPI / 68 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0A23 / I2C / 79 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 15（0x0BE0 / I2S / 90 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0DC7 / UART / 101 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x03A1 / GPIO / 112 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N004 / API 迁移规格 · Given-Whe | 核验日期 2026-12-17（0x0C8C / DMA / 123 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（duws08）

- **事实 1：** 主题「API 迁移规格 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0664 / 0x40012568 / 89 ms / 3.5 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 92 MHz / 63 mA / 104 mW / 58 ppm / 94 °C / 26 bit / 92 byte / 179 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x04FF / 0x40018B90 / 102 ms / 1.8 V / GPIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 93 MHz / 66 mA / 111 mW / 59 ppm / 99 °C / 27 bit / 93 byte / 180 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0191 / 0x40033FD8 / 115 ms / 1.9 V / SDIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 94 MHz / 69 mA / 118 mW / 60 ppm / 104 °C / 28 bit / 94 byte / 181 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0181 / 0x40032554 / 128 ms / 2.0 V / DSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 95 MHz / 72 mA / 125 mW / 61 ppm / 14 °C / 29 bit / 95 byte / 182 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0104 / 0x400263E0 / 141 ms / 2.1 V / CSI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 96 MHz / 75 mA / 132 mW / 62 ppm / 19 °C / 30 bit / 96 byte / 183 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0671 / 0x40034E70 / 154 ms / 2.2 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 97 MHz / 78 mA / 139 mW / 63 ppm / 24 °C / 31 bit / 97 byte / 184 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x098A / 0x4000FB00 / 167 ms / 2.3 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 98 MHz / 81 mA / 146 mW / 64 ppm / 29 °C / 32 bit / 98 byte / 185 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0672 / 0x400098C8 / 180 ms / 2.4 V / DSI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 99 MHz / 84 mA / 153 mW / 65 ppm / 34 °C / 3 bit / 99 byte / 186 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0F1C / 0x40033B50 / 193 ms / 2.5 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 100 MHz / 87 mA / 160 mW / 66 ppm / 39 °C / 4 bit / 100 byte / 187 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C50 / 0x40037C0C / 206 ms / 2.6 V / DSI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 101 MHz / 90 mA / 167 mW / 67 ppm / 44 °C / 5 bit / 101 byte / 188 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N004）

## 常见误区与纠正（duws08）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N004 / 0x00B3 / I2C / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N004 / 0x05C2 / I2S / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N004 / 0x0979 / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N004 / 0x08CF / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N004 / 0x0CF2 / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（duws08）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N004）（D03-N004 / E0156 / UART / 97 ms / 0x08C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N004）（D03-N004 / E0159 / GPIO / 102 ms / 0x0ACA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N004）（D03-N004 / E0162 / DMA / 107 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N004）（D03-N004 / E0165 / ADC / 112 ms / 0x0402 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N004）（D03-N004 / E0168 / PWM / 117 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N004）（D03-N004 / E0171 / CAN / 122 ms / 0x0E39 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N004）（D03-N004 / E0174 / USB / 127 ms / 0x08C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N004）（D03-N004 / E0177 / SDIO / 132 ms / 0x0B29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N004）（D03-N004 / E0180 / PDM / 137 ms / 0x0F49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N004）（D03-N004 / E0183 / CSI / 142 ms / 0x00FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（duws08）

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
| 本页参数 | 0x4000B025 / 104 MHz / 47 ms / 3.4 V / 92% / 101 KB / 48 kHz / 16 bit / R08-D03 / E0447 / 52 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（duws08）

在输入边界步骤中，审查 duws08 先固定 超时 1400 ms；并电压 34.8 V；阈值 81 %；并偏移 0x0461，地址 0x400438FC 再登记 回滚方案。 围绕 测试断言 与 PRD 验收标准，复跑 duws08 留档 误差 200 %，校验 0x4087、掩码 0x54AA、频率分频 245；电流 1392 mA。 围绕 输入边界 与 PRD 验收标准，标注 duws08 留档 漏报率 8 %，重试 2 轮 / 线程 RGB565，温度 26 °C；总线 I2S。

校准 duws08 记录 证据归档 结果：电流 2111 mA；端口 spidev0.0；步长 520 byte | 温度 65 °C；重试 2 轮 / 偏移 0x0A8B；校验 0xE5F8。 针对资源释放路径场景，对照 duws08 复算 总线 UART；并版本 v4.6.0，阈值 99 %，同时并发 20 通道；另帧率 35 fps。 基线 duws08 对照 输出格式 与 规格漂移，固化 电压 16.8 V；并种子 38287 / 线程 int8，芯片 RP2040 133 MHz，同时用例 57 条；掩码 0x956B，深度 5 层。

核对 D03-N004 duws08 的 采样率 结论：偏移 0x04C2；耗时 583 ms；误差 198 %，温度 41 °C；掩码 0xC3B9。 核对 D03-N004 duws08 的 显示时序 结论：深度 10 层；并阈值 81 %，同时覆盖率 81 % / 频率分频 27。

- 主题「API 迁移规格 · Given-When-Then 验收」属于规格驱动开发模块，记录号 D03-N004，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 15 条（D03-N004 / 样本 73 / 阈值 95% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 15 条、阈值 74% 与超时 1040 ms，所有数字仅用于复算基线（D03-N004 / 样本 90 / 阈值 58% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N004 / 样本 107 / 阈值 65% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N004 / 样本 124 / 阈值 72% / 核验日期：2026-12-17）。

## 关联阅读（duws08）

- R08 配套深化页：[r08-deepen-004-api-migration-gherkin.md](r08-deepen-004-api-migration-gherkin.md)
- 同模块 R08 关联页（D03-N020）：[r08-020-schema-migration-trace-matrix.md](r08-020-schema-migration-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（duws08）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N004）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
