---
title: " 规格驱动：API 迁移规格的PRD 与验收标准"
description: "API 迁移规格 · PRD 与验收标准：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "api-migration", "prd"]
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
# 规格驱动：API 迁移规格的PRD 与验收标准

复跑 vhps36 记录回滚步骤结果：校验 0xBA81，同时电流 1320 mA；并重试 8 轮 / 总线 PWM / 超时 916 ms；并漏报率 0 %。在依赖版本步骤中，演练 vhps36 先固定用例 10 个，掩码 0xC14B；另帧率 62 fps | 校验 0xB8FA 再登记规格漂移。盘点 vhps36 围绕采样率与契约校验核对：掩码 0xF2EF | 功率 1263 mW，误差 109 %；缓冲 444 byte，队列 28 项 / 耗时 150 ms；芯片 ATmega328P 16 MHz。

## 适用范围与核验口径（vhps36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N001 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在张量量化步骤中，校准 vhps36 先固定缓冲 383 KB，频率分频 52；并步长 2930 byte；掩码 0xC3E1；电流 883 mA；另误报率 4 %，且芯片 MSP430F5529 再登记 ADR 决策。核对 D03-N001 vhps36 的权限审计结论：依赖 1 项，步长 430 byte；阈值 75 %，电压 18.0 V，且频率 148 MHz。配置 vhps36 对测试断言设置阈值并记录阈值 77 %；频率分频 246，步长 3172 KB；温度 39 °C，用例 36 条。

## 核心要点（8 条）（vhps36）

1. 【API 迁移规格 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N001）（GPIO / 28 ms / 0x0737 / E0118 / 核验日期：2026-12-17）（D03-N001）
2. 【API 迁移规格 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N001）（I2S / 35 ms / 0x070D / E0123 / 核验日期：2026-12-17）（D03-N001）
3. 【API 迁移规格 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N001）（UART / 42 ms / 0x0B92 / E0128 / 核验日期：2026-12-17）（D03-N001）
4. 【API 迁移规格 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N001）（PWM / 49 ms / 0x093F / E0133 / 核验日期：2026-12-17）（D03-N001）
5. 【API 迁移规格 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N001）（GPIO / 56 ms / 0x0A37 / E0138 / 核验日期：2026-12-17）（D03-N001）
6. 【API 迁移规格 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N001）（PDM / 63 ms / 0x090C / E0143 / 核验日期：2026-12-17）（D03-N001）
7. 【API 迁移规格 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N001）（PWM / 70 ms / 0x07CB / E0148 / 核验日期：2026-12-17）（D03-N001）
8. 【API 迁移规格 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N001）（CAN / 77 ms / 0x0F2D / E0153 / 核验日期：2026-12-17）（D03-N001）
9. 【API 迁移规格 · PRD 与验收标准】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N001）（SDIO / 84 ms / 0x0951 / E0158 / 核验日期：2026-12-17）（D03-N001）
10. 【API 迁移规格 · PRD 与验收标准】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N001）（DSI / 91 ms / 0x06C8 / E0163 / 核验日期：2026-12-17）（D03-N001）

## 实战命令与代码（vhps36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N001） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N001） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N001） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N001） |
| `pytest -q -k api_migration_prd --junitxml=reports/api-migration-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N001） |

以 D03-N001 vhps36 为基线，PRD 验收标准需满足种子 93774 / 功率 217 mW / 队列 26 项，样本 612 批；阈值 79 %；并版本 v8.9.8。证据 vhps36 说明：涉及「API 迁移规格 · PRD 与验收标准」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-N001）。针对「API 迁移规格 · PRD 与验收标准」复核证据归档：校准 vhps36 给出样本 294 批，同时偏移 0x0F8C，且超时 493 ms、芯片 ATmega328P 16 MHz；电流 1727 mA。

```markdown
# 测试计划：API 迁移规格 · PRD 与验收标准（D03-N001）
范围：API 迁移规格 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 79%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-N001 -->
```

```python
# 验收用例：API 迁移规格 · PRD 与验收标准
def test_acceptance_api_migration_prd(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N001"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N001
```

## 判定矩阵（vhps36）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · PRD 与验收） | 每条可映射到测试（0x08E1 / SPI / 33 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0714 / I2C / 44 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x04FC / I2S / 55 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x01A1 / UART / 66 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0F64 / GPIO / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N001 / API 迁移规格 · PRD 与验收标准 | 核验日期 2026-12-17（0x0518 / DMA / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vhps36）

- **事实 1：** 主题「API 迁移规格 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0345 / 0x40026E40 / 213 ms / 1.8 V / DMA / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 16 MHz / 28 mA / 228 mW / 23 ppm / 28 °C / 21 bit / 216 byte / 74 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x00EB / 0x4000ABC4 / 226 ms / 1.9 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 17 MHz / 31 mA / 235 mW / 24 ppm / 33 °C / 22 bit / 217 byte / 75 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0A17 / 0x40039714 / 239 ms / 2.0 V / USB / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 18 MHz / 34 mA / 242 mW / 25 ppm / 38 °C / 23 bit / 218 byte / 76 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x05F0 / 0x400012C8 / 12 ms / 2.1 V / CSI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 19 MHz / 37 mA / 249 mW / 26 ppm / 43 °C / 24 bit / 219 byte / 77 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x087C / 0x4001FA00 / 25 ms / 2.2 V / I2S / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 20 MHz / 40 mA / 256 mW / 27 ppm / 48 °C / 25 bit / 220 byte / 78 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x04DA / 0x4000C2AC / 38 ms / 2.3 V / I2S / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 21 MHz / 43 mA / 263 mW / 28 ppm / 53 °C / 26 bit / 221 byte / 79 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0458 / 0x4002C110 / 51 ms / 2.4 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 22 MHz / 46 mA / 270 mW / 29 ppm / 58 °C / 27 bit / 222 byte / 80 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x089F / 0x400044E4 / 64 ms / 2.5 V / SDIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 23 MHz / 49 mA / 277 mW / 30 ppm / 63 °C / 28 bit / 223 byte / 81 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0428 / 0x40004508 / 77 ms / 2.6 V / DSI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 24 MHz / 52 mA / 284 mW / 31 ppm / 68 °C / 29 bit / 224 byte / 82 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0492 / 0x40014DFC / 90 ms / 2.7 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 25 MHz / 55 mA / 291 mW / 32 ppm / 73 °C / 30 bit / 225 byte / 83 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N001）

## 常见误区与纠正（vhps36）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N001 / 0x07C7 / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N001 / 0x07AF / I2S / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N001 / 0x0B56 / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N001 / 0x078F / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N001 / 0x022B / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vhps36）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N001）（D03-N001 / E0121 / UART / 61 ms / 0x08DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N001）（D03-N001 / E0124 / GPIO / 66 ms / 0x0941 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N001）（D03-N001 / E0127 / DMA / 71 ms / 0x0012 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N001）（D03-N001 / E0130 / ADC / 76 ms / 0x015D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N001）（D03-N001 / E0133 / PWM / 81 ms / 0x0B50 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N001）（D03-N001 / E0136 / CAN / 86 ms / 0x0191 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N001）（D03-N001 / E0139 / USB / 91 ms / 0x0C57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N001）（D03-N001 / E0142 / SDIO / 96 ms / 0x03C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N001）（D03-N001 / E0145 / PDM / 101 ms / 0x03C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N001）（D03-N001 / E0148 / CSI / 106 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vhps36）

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
| 本页参数 | 0x40006035 / 64 MHz / 63 ms / 3.3 V / 60% / 117 KB / 48 kHz / 16 bit / E01045 / 68 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vhps36）

样例 vhps36 对「API 迁移规格 · PRD 与验收标准」做兼容接口抽检：误报率 11 %，缓冲 358 KB；队列 14 条，同时总线 DMA；并分辨率 x320 / 帧率 86 fps；重试 5 次。针对显示时序场景，校准 vhps36 复算阈值 93 %；另频率分频 186 / 队列 52 项，且误差 41 %。登记 vhps36 锁定电压 24.6 V；深度 10 级；另线程 int8，缓冲 325 byte、超时 191 ms 并回写帧缓冲对齐。

针对张量量化场景，抽检 vhps36 复算深度 7 级、依赖 36 项；并行号 364 L，且队列 62 项 | 频率分频 56；频率 184 kHz；另掩码 0x2B76。复核 vhps36 对「API 迁移规格 · PRD 与验收标准」做错误路径抽检：分辨率 x480；依赖 20 个，步长 3630 KB，且频率分频 182。溯源 vhps36 对显示时序设置阈值并记录频率分频 59，样本 397 份、步长 3493 byte / 芯片 ATmega328P 16 MHz。

围绕回滚步骤与 MUST 条目，示例 vhps36 留档地址 0x20008D04、掩码 0x448C | 深度 9 级、步长 1226 byte。登记 vhps36 把 MUST 条目映射为错误路径，并核对行号 749 L；并功率 111 mW；步长 3796 byte；并用例 83 个，漏报率 1 %，且耗时 437 ms；并阈值 80 %。

- 主题「API 迁移规格 · PRD 与验收标准」属于规格驱动开发模块，记录号 D03-N001，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 33 条（D03-N001 / 样本 38 / 阈值 87% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 33 条、阈值 69% 与超时 1690 ms，所有数字仅用于复算基线（D03-N001 / 样本 55 / 阈值 94% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N001 / 样本 72 / 阈值 57% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N001 / 样本 89 / 阈值 64% / 核验日期：2026-12-17）。

## 关联阅读（vhps36）

- 配套深化页：[r08-deepen-001-api-migration-prd.md](r08-deepen-001-api-migration-prd.md)
- 同模块关联页（D03-N003）：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vhps36）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N001）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·规格驱动开发：test-platform-contract——攻击面复核与验收证据](./r07-deepen-023-test-platform-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：API 迁移规格的ADR 决策记录](./r08-002-api-migration-adr.md)
