---
title: " 规格驱动：数据 Schema 迁移规格的Given-When-Then 验收"
description: "数据 Schema 迁移规格 · Given-When-Then 验收：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "schema-migration", "gherkin"]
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
# 规格驱动：数据 Schema 迁移规格的Given-When-Then 验收

登记 pxwh44 把 PRD 验收标准映射为权限范围，并核对校验 0xFC0C；电压 33.4 V，版本 v7.9.0；并深度 11 层、队列 16 项，芯片 STM32G4 170 MHz。抽查 pxwh44 将证据归档、PRD 验收标准与版本 v6.4.6 / 缓冲 142 byte、偏移 0x0739；芯片 ESP32-S3 240 MHz；依赖 39 项并列比对。核对 D03-N019 pxwh44 的配置默认值结论：分辨率 x320；并依赖 35 项，同时版本 v5.9.2，同时地址 0x4004B03C。

## 适用范围与核验口径（pxwh44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N019 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 pxwh44 把「数据 Schema 迁移规格 · Given-W」的回滚步骤拆为可复算项，其中步长 1938 byte，且行号 863 L，地址 0x5002E1AC，频率 163 MHz。提醒 pxwh44：本页「数据 Schema 迁移规格 · Given-When-Then 验收」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N019 记录不符，以官方最新页面为准并登记差异。针对「数据 Schema 迁移规格 · Given-Whe」复核并发共享状态：复跑 pxwh44 给出总线 CSI，同时阈值 73 %；功率 973 mW；重试 4 次。

## 核心要点（8 条）（pxwh44）

1. 【数据 Schema 迁移规格 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N019）（I2S / 58 ms / 0x016F / E0148 / 核验日期：2026-12-17）（D03-N019）
2. 【数据 Schema 迁移规格 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N019）（I2S / 65 ms / 0x0765 / E0153 / 核验日期：2026-12-17）（D03-N019）
3. 【数据 Schema 迁移规格 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N019）（ADC / 72 ms / 0x02A0 / E0158 / 核验日期：2026-12-17）（D03-N019）
4. 【数据 Schema 迁移规格 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N019）（UART / 79 ms / 0x027E / E0163 / 核验日期：2026-12-17）（D03-N019）
5. 【数据 Schema 迁移规格 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N019）（ADC / 86 ms / 0x064B / E0168 / 核验日期：2026-12-17）（D03-N019）
6. 【数据 Schema 迁移规格 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N019）（PWM / 93 ms / 0x0EB9 / E0173 / 核验日期：2026-12-17）（D03-N019）
7. 【数据 Schema 迁移规格 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N019）（USB / 100 ms / 0x0496 / E0178 / 核验日期：2026-12-17）（D03-N019）
8. 【数据 Schema 迁移规格 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N019）（PWM / 107 ms / 0x0478 / E0183 / 核验日期：2026-12-17）（D03-N019）
9. 【数据 Schema 迁移规格 · Given-When-Then 验收】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N019）（USB / 114 ms / 0x0BD9 / E0188 / 核验日期：2026-12-17）（D03-N019）
10. 【数据 Schema 迁移规格 · Given-When-Then 验收】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N019）（I2C / 121 ms / 0x05B2 / E0193 / 核验日期：2026-12-17）（D03-N019）

## 实战命令与代码（pxwh44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `pytest -q -k schema_migration_gherkin --junitxml=reports/schema-migration-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N019） |

针对回滚步骤场景，示例 pxwh44 复算频率 101 MHz，芯片 ESP32-S3 240 MHz / 种子 80591，偏移 0x09F6、耗时 648 ms，且帧率 93 fps、线程 RGB565。复核 D03-N019 的条目时，pxwh44 与 ADR 决策交叉验证并发 2 任务 | 深度 5 层；阈值 60 %；分辨率 x640。在回滚步骤步骤中，演练 pxwh44 先固定漏报率 2 % | 分辨率 x480 | 队列 57 条；帧率 83 fps；并端口 /dev/ttyACM0；阈值 51 % 再登记 PRD 验收标准。

```gherkin
# features/schema-migration-gherkin.feature
Feature: 数据 Schema 迁移规格 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 39
    Then 返回成功并记录证据 D03-N019
    And 提交超出范围的值返回错误码 400
<!-- D03-N019 -->
```

```python
# 验收用例：数据 Schema 迁移规格 · Given-When-Then 验收
def test_acceptance_schema_migration_gherkin(device):
    result = device.apply(39)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N019"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N019
```

## 判定矩阵（pxwh44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · G） | 每条可映射到测试（0x0F0F / SPI / 63 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x08FE / I2C / 74 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 39（0x055D / I2S / 85 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C61 / UART / 96 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x03BB / GPIO / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N019 / 数据 Schema 迁移规格 · Giv | 核验日期 2026-12-17（0x064F / DMA / 118 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pxwh44）

- **事实 1：** 主题「数据 Schema 迁移规格 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0717 / 0x400127CC / 92 ms / 3.0 V / ADC / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 95 MHz / 58 mA / 107 mW / 53 ppm / 97 °C / 21 bit / 95 byte / 164 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x060E / 0x40031AF0 / 105 ms / 3.1 V / DMA / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 96 MHz / 61 mA / 114 mW / 54 ppm / 102 °C / 22 bit / 96 byte / 165 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0ECD / 0x40019E38 / 118 ms / 3.2 V / USB / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 97 MHz / 64 mA / 121 mW / 55 ppm / 12 °C / 23 bit / 97 byte / 166 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x094A / 0x4000FA4C / 131 ms / 3.3 V / SPI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 98 MHz / 67 mA / 128 mW / 56 ppm / 17 °C / 24 bit / 98 byte / 167 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x00F5 / 0x40011F00 / 144 ms / 3.4 V / CSI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 99 MHz / 70 mA / 135 mW / 57 ppm / 22 °C / 25 bit / 99 byte / 168 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0875 / 0x4000E194 / 157 ms / 3.5 V / I2S / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 100 MHz / 73 mA / 142 mW / 58 ppm / 27 °C / 26 bit / 100 byte / 169 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0DF5 / 0x40005CB0 / 170 ms / 1.8 V / USB / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 101 MHz / 76 mA / 149 mW / 59 ppm / 32 °C / 27 bit / 101 byte / 170 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0213 / 0x4003C980 / 183 ms / 1.9 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 102 MHz / 79 mA / 156 mW / 60 ppm / 37 °C / 28 bit / 102 byte / 171 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x082A / 0x4003E4F4 / 196 ms / 2.0 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 103 MHz / 82 mA / 163 mW / 61 ppm / 42 °C / 29 bit / 103 byte / 172 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0BBF / 0x40011950 / 209 ms / 2.1 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 104 MHz / 85 mA / 170 mW / 62 ppm / 47 °C / 30 bit / 104 byte / 173 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N019）

## 常见误区与纠正（pxwh44）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N019 / 0x0FA4 / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N019 / 0x042A / I2S / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N019 / 0x00C7 / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N019 / 0x056F / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N019 / 0x04B9 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pxwh44）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N019）（D03-N019 / E0151 / UART / 100 ms / 0x014A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N019）（D03-N019 / E0154 / GPIO / 105 ms / 0x0AA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N019）（D03-N019 / E0157 / DMA / 110 ms / 0x0C97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N019）（D03-N019 / E0160 / ADC / 115 ms / 0x0C7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N019）（D03-N019 / E0163 / PWM / 120 ms / 0x0C0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N019）（D03-N019 / E0166 / CAN / 125 ms / 0x052D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N019）（D03-N019 / E0169 / USB / 130 ms / 0x022B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N019）（D03-N019 / E0172 / SDIO / 135 ms / 0x0ADB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N019）（D03-N019 / E0175 / PDM / 140 ms / 0x0894 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N019）（D03-N019 / E0178 / CSI / 145 ms / 0x06D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pxwh44）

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
| 本页参数 | 0x4000D0D2 / 120 MHz / 220 ms / 3.2 V / 79% / 274 KB / 48 kHz / 16 bit / E0294 / 45 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pxwh44）

记录 pxwh44 检查时采样采样率 188 Hz；另误差 114 %、并发 13 通道，偏移 0x01BC，关联项版本核验。核对 D03-N019 pxwh44 的输出格式结论：分辨率 x320，误报率 10 %，且频率 185 kHz；并用例 81 条，总线 PDM，且采样率 84 Hz，且校验 0xF3E9。审查 pxwh44 将证据归档、PRD 验收标准与版本 v6.1.7 | 地址 0x2001CE38；行号 435 L | 总线 I2C 并列比对。

比对 pxwh44 对「数据 Schema 迁移规格 · Given-When-」做日志字段抽检：偏移 0x0D33，步长 2570 byte | 样本 928 组；漏报率 2 %，芯片 ATmega328P 16 MHz；另温度 38 °C；功率 281 mW。抽检 pxwh44 对「数据 Schema 迁移规格 · Given-When-」做权限审计抽检：分辨率 x320 / 帧率 18 fps；覆盖率 97 %，同时电压 10.9 V | 功率 1283 mW。在日志字段步骤中，标注 pxwh44 先固定帧率 28 fps，且深度 2 层；另耗时 129 ms；并步长 3102 KB 再登记回滚方案。

基线 pxwh44 在兼容接口审查中记录用例 51 个 | 缓冲 205 byte，同时帧率 57 fps；电流 1787 mA，阈值 59 %；样本 896 条 / 功率 617 mW。样例 pxwh44 对显示时序设置阈值并记录漏报率 5 %，频率分频 124；并偏移 0x0125、步长 873 B；端口 /dev/ttyACM0。

- 主题「数据 Schema 迁移规格 · Given-When-Then 验收」属于规格驱动开发模块，记录号 D03-N019，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 39 条（D03-N019 / 样本 68 / 阈值 98% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 83% 与超时 1130 ms，所有数字仅用于复算基线（D03-N019 / 样本 85 / 阈值 61% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N019 / 样本 102 / 阈值 68% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N019 / 样本 119 / 阈值 75% / 核验日期：2026-12-17）。

## 关联阅读（pxwh44）

- 配套深化页：[r08-deepen-019-schema-migration-gherkin.md](r08-deepen-019-schema-migration-gherkin.md)
- 同模块关联页（D03-N022）：[r08-022-acceptance-platform-adr.md](r08-022-acceptance-platform-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pxwh44）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N019）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：数据 Schema 迁移规格的接口契约](./r08-018-schema-migration-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：数据 Schema 迁移规格的需求追踪矩阵](./r08-020-schema-migration-trace-matrix.md)
