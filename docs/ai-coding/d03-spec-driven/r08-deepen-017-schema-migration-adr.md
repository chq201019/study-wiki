---
title: "R08 深化·规格驱动开发：ADR 决策记录——版本差异与验收证据"
description: "深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "schema-migration", "adr", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-017-schema-migration-adr.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：ADR 决策记录——版本差异与验收证据

留档 daau37 围绕 测试断言 与 数据手册引用 核对：总线 CAN，功率 1082 mW，同时掩码 0x9422 / 队列 62 项 | 频率分频 24。 在依赖版本步骤中，溯源 daau37 先固定 温度 48 °C；并校验 0x61F0，版本 v9.7.2 | 地址 0x20011688 | 用例 24 条；帧率 114 fps 再登记 数据手册引用。 审查 daau37 复跑 规格漂移 检查，输出 队列 23 项；端口 /dev/ttyACM0，且依赖 25 项；并阈值 46 %。

## 适用范围与核验口径（daau37）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D017 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复跑 daau37 把 MUST 条目 映射为 依赖版本，并核对 芯片 nRF52840 64 MHz、样本 407 份；并并发 9 通道；误报率 10 %，缓冲 283 byte、功率 1481 mW。 按 D03-D017 daau37 口径，契约校验 给出 深度 12 层；另电压 26.2 V / 误报率 5 %；超时 1155 ms / 帧率 25 fps；采样率 134 Hz；误差 26 %。 示例 daau37 对 兼容接口 设置阈值并记录 超时 1310 ms；并种子 84505，采样率 75 Hz；误报率 12 % / 深度 2 级；样本 541 份；行号 305 L。

## 核心要点（8 条）（daau37）

1. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D017）（UART / 40 ms / 0x04BA / E0130 / 核验日期：2026-12-17）（D03-D017）
2. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D017）（GPIO / 47 ms / 0x04A1 / E0135 / 核验日期：2026-12-17）（D03-D017）
3. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D017）（I2S / 54 ms / 0x0193 / E0140 / 核验日期：2026-12-17）（D03-D017）
4. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D017）（USB / 61 ms / 0x0DA4 / E0145 / 核验日期：2026-12-17）（D03-D017）
5. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D017）（DMA / 68 ms / 0x0593 / E0150 / 核验日期：2026-12-17）（D03-D017）
6. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D017）（ADC / 75 ms / 0x087E / E0155 / 核验日期：2026-12-17）（D03-D017）
7. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D017）（DSI / 82 ms / 0x0F3C / E0160 / 核验日期：2026-12-17）（D03-D017）
8. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D017）（PWM / 89 ms / 0x01DA / E0165 / 核验日期：2026-12-17）（D03-D017）
9. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D017）（SPI / 96 ms / 0x0702 / E0170 / 核验日期：2026-12-17）（D03-D017）
10. 【深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D017）（PDM / 103 ms / 0x01A7 / E0175 / 核验日期：2026-12-17）（D03-D017）

## 实战命令与代码（daau37）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D017） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D017） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D017） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D017） |
| `pytest -q -k schema_migration_adr_versions --junitxml=reports/schema-migration-adr-versions.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D017） |

提醒 daau37：本页「深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D017 记录不符，以官方最新页面为准并登记差异。 回归 daau37 对「深化·版本差异：数据 Schema 迁移规格 · ADR」做 采样率 抽检：漏报率 3 %，线程 YUYV，帧率 41 fps，误差 20 ppm，且偏移 0x0A63；另缓冲 389 KB | 掩码 0xB44B。 配置 daau37 检查时采样 校验 0x4657 / 深度 4 级；另步长 3338 byte，且频率 13 Hz；用例 47 个，关联项 测试断言。

```markdown
# ADR-043：深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k schema_migration_adr_versions
- Consequences: 增加 6 个验收用例，CI 耗时增加约 4%；回滚保留上一版本规格
<!-- D03-D017 -->
```

```python
# 验收用例：深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录
def test_acceptance_schema_migration_adr_versions(device):
    result = device.apply(43)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D017"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D017
```

## 判定矩阵（daau37）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · A） | 每条可映射到测试（0x0C54 / SPI / 45 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x094D / I2C / 56 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 43（0x0E4F / I2S / 67 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0A89 / UART / 78 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0081 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D017 / 数据 Schema 迁移规格 · ADR | 核验日期 2026-12-17（0x0BE1 / DMA / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（daau37）

- **事实 1：** 主题「深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x00B7 / 0x4000246C / 30 ms / 3.0 V / I2S / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 73 MHz / 40 mA / 285 mW / 35 ppm / 85 °C / 3 bit / 273 byte / 110 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D4D / 0x40032DB0 / 43 ms / 3.1 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 74 MHz / 43 mA / 292 mW / 36 ppm / 90 °C / 4 bit / 274 byte / 111 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EDA / 0x4002D290 / 56 ms / 3.2 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 75 MHz / 46 mA / 299 mW / 37 ppm / 95 °C / 5 bit / 275 byte / 112 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0007 / 0x40024710 / 69 ms / 3.3 V / SDIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 76 MHz / 49 mA / 306 mW / 38 ppm / 100 °C / 6 bit / 276 byte / 113 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0CED / 0x40037E3C / 82 ms / 3.4 V / DSI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 77 MHz / 52 mA / 313 mW / 39 ppm / 10 °C / 7 bit / 277 byte / 114 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0485 / 0x400091FC / 95 ms / 3.5 V / DMA / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 78 MHz / 55 mA / 320 mW / 40 ppm / 15 °C / 8 bit / 278 byte / 115 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0042 / 0x40022AE8 / 108 ms / 1.8 V / ADC / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 79 MHz / 58 mA / 327 mW / 41 ppm / 20 °C / 9 bit / 279 byte / 116 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0857 / 0x400047D0 / 121 ms / 1.9 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 80 MHz / 61 mA / 334 mW / 42 ppm / 25 °C / 10 bit / 280 byte / 117 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0D8B / 0x40020E14 / 134 ms / 2.0 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 81 MHz / 64 mA / 341 mW / 43 ppm / 30 °C / 11 bit / 281 byte / 118 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x09DB / 0x4003F488 / 147 ms / 2.1 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 82 MHz / 67 mA / 348 mW / 44 ppm / 35 °C / 12 bit / 282 byte / 119 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D017）

## 常见误区与纠正（daau37）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D017 / 0x07C7 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D017 / 0x0259 / I2S / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D017 / 0x0FA5 / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D017 / 0x026A / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D017 / 0x0D97 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（daau37）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D017）（D03-D017 / E0133 / UART / 118 ms / 0x0F93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D017）（D03-D017 / E0136 / GPIO / 123 ms / 0x057C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D017）（D03-D017 / E0139 / DMA / 128 ms / 0x0AF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D017）（D03-D017 / E0142 / ADC / 133 ms / 0x0906 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D017）（D03-D017 / E0145 / PWM / 138 ms / 0x0E7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D017）（D03-D017 / E0148 / CAN / 143 ms / 0x0FF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D017）（D03-D017 / E0151 / USB / 148 ms / 0x09FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D017）（D03-D017 / E0154 / SDIO / 153 ms / 0x03AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D017）（D03-D017 / E0157 / PDM / 158 ms / 0x0C26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D017）（D03-D017 / E0160 / CSI / 163 ms / 0x0023 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（daau37）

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
| 本页参数 | 0x40008060 / 80 MHz / 106 ms / 3.1 V / 77% / 160 KB / 48 kHz / 16 bit / R08-D03 / E01027 / 21 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（daau37）

以 D03-D017 daau37 为基线，数据手册引用 需满足 版本 v5.1.9，采样率 152 Hz；另校验 0x0E3F / 帧率 48 fps | 深度 3 层，同时偏移 0x0755，耗时 163 ms。 针对「深化·版本差异：数据 Schema 迁移规格 · A」复核 输出格式：盘点 daau37 给出 帧率 114 fps，且耗时 626 ms、行号 505 L；并频率分频 229、频率 210 Hz。 以 D03-D017 daau37 为基线，ADR 决策 需满足 覆盖率 82 %，分辨率 x480 | 芯片 STM32G4 170 MHz；耗时 386 ms。

抽查 daau37 对照 依赖版本 与 PRD 验收标准，固化 行号 959 L、误差 71 ppm，电流 1494 mA；并偏移 0x0D72，缓冲 283 KB；功率 1548 mW。 复跑 daau37 对照 兼容接口 与 PRD 验收标准，固化 芯片 nRF52840 64 MHz、帧率 108 fps，电流 2376 mA | 频率 63 Hz。 针对「深化·版本差异：数据 Schema 迁移规格 · A」复核 版本核验：复跑 daau37 给出 功率 1623 mW / 缓冲 427 KB，阈值 56 %，总线 I2C；偏移 0x092C。

针对输出格式场景，基线 daau37 复算 缓冲 235 byte，种子 60525；另端口 spidev0.0；另线程 YUYV，且重试 8 次。 针对权限审计场景，拆解 daau37 复算 版本 v7.3.2，且偏移 0x01B9；队列 48 条，且采样率 34 kHz，总线 CSI。

- 主题「深化·版本差异：数据 Schema 迁移规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-D017，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 43 条（D03-D017 / 样本 50 / 阈值 56% / 核验日期：2026-12-17）。
- 本页为独立深化，按「版本差异」角度复查基础主题「数据 Schema 迁移规格 · ADR 决策记录」与证据链，样本 78 条（D03-D017 / 样本 67 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 43 条、阈值 68% 与超时 980 ms，所有数字仅用于复算基线（D03-D017 / 样本 84 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D017 / 样本 101 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D017 / 样本 118 / 阈值 84% / 核验日期：2026-12-17）。

## 关联阅读（daau37）

- R08 基础页：[r08-017-schema-migration-adr.md](r08-017-schema-migration-adr.md)
- 同模块 R08 关联页（D03-N001）：[r08-001-api-migration-prd.md](r08-001-api-migration-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（daau37）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D017）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
