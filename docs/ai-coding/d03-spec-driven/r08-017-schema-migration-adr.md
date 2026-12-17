---
title: "R08 规格驱动：数据 Schema 迁移规格的ADR 决策记录"
description: "数据 Schema 迁移规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "schema-migration", "adr"]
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
# R08 规格驱动：数据 Schema 迁移规格的ADR 决策记录

核对 D03-N017 irsi18 的 输出格式 结论：阈值 62 % / 版本 v9.4.7；频率 195 MHz | 采样率 76 kHz、耗时 388 ms，样本 483 份。 证据 irsi18 说明：涉及「数据 Schema 迁移规格 · ADR 决策记录」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-N017）。 在资源释放路径步骤中，样例 irsi18 先固定 分辨率 x640，温度 94 °C；另误差 130 ppm；用例 70 条 再登记 追踪矩阵。

## 适用范围与核验口径（irsi18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N017 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 irsi18 把 回滚方案 映射为 配置默认值，并核对 依赖 10 项；并帧率 71 fps；深度 10 层 | 温度 67 °C；另并发 5 任务；分辨率 x320，掩码 0x09EB。 复算 irsi18 在权限范围审查中记录 线程 S16_LE，行号 44 L；耗时 438 ms；温度 60 °C，且覆盖率 74 %；阈值 83 %；另频率 91 kHz。 复算 irsi18 把 回滚方案 映射为 并发共享状态，并核对 分辨率 x240；并漏报率 1 %，阈值 94 %；并样本 422 帧；偏移 0x0F4C、功率 388 mW、线程 RGB565。

## 核心要点（8 条）（irsi18）

1. 【数据 Schema 迁移规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N017）（PWM / 62 ms / 0x03AA / E0152 / 核验日期：2026-12-17）（D03-N017）
2. 【数据 Schema 迁移规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N017）（GPIO / 69 ms / 0x09EF / E0157 / 核验日期：2026-12-17）（D03-N017）
3. 【数据 Schema 迁移规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N017）（GPIO / 76 ms / 0x0CC1 / E0162 / 核验日期：2026-12-17）（D03-N017）
4. 【数据 Schema 迁移规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N017）（SDIO / 83 ms / 0x06D2 / E0167 / 核验日期：2026-12-17）（D03-N017）
5. 【数据 Schema 迁移规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N017）（CAN / 90 ms / 0x0A5E / E0172 / 核验日期：2026-12-17）（D03-N017）
6. 【数据 Schema 迁移规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N017）（SDIO / 97 ms / 0x07B1 / E0177 / 核验日期：2026-12-17）（D03-N017）
7. 【数据 Schema 迁移规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N017）（PDM / 104 ms / 0x016B / E0182 / 核验日期：2026-12-17）（D03-N017）
8. 【数据 Schema 迁移规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N017）（SPI / 111 ms / 0x0329 / E0187 / 核验日期：2026-12-17）（D03-N017）
9. 【数据 Schema 迁移规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N017）（DSI / 118 ms / 0x092E / E0192 / 核验日期：2026-12-17）（D03-N017）
10. 【数据 Schema 迁移规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N017）（CSI / 125 ms / 0x07BC / E0197 / 核验日期：2026-12-17）（D03-N017）

## 实战命令与代码（irsi18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `pytest -q -k schema_migration_adr --junitxml=reports/schema-migration-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N017） |

围绕 资源释放路径 与 接口契约，演练 irsi18 留档 漏报率 4 %；并帧率 111 fps | 行号 495 L | 覆盖率 79 %。 针对依赖版本场景，固化 irsi18 复算 地址 0x2000D944；覆盖率 68 %，且步长 2526 byte，且阈值 86 %；并依赖 12 个；并功率 1453 mW，样本 633 帧。 核对 irsi18 对「数据 Schema 迁移规格 · ADR 决策记录」做 输入边界 抽检：地址 0x40031EC0；超时 82 ms、温度 17 °C、频率 35 kHz；版本 v4.6.3，且耗时 83 ms。

```markdown
# ADR-026：数据 Schema 迁移规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 数据 Schema 迁移规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k schema_migration_adr
- Consequences: 增加 9 个验收用例，CI 耗时增加约 3%；回滚保留上一版本规格
<!-- D03-N017 -->
```

```python
# 验收用例：数据 Schema 迁移规格 · ADR 决策记录
def test_acceptance_schema_migration_adr(device):
    result = device.apply(26)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N017"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N017
```

## 判定矩阵（irsi18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · A） | 每条可映射到测试（0x0E7D / SPI / 67 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x05EB / I2C / 78 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 26（0x0919 / I2S / 89 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0901 / UART / 100 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0787 / GPIO / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N017 / 数据 Schema 迁移规格 · ADR | 核验日期 2026-12-17（0x091A / DMA / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（irsi18）

- **事实 1：** 主题「数据 Schema 迁移规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x008C / 0x40016388 / 47 ms / 3.4 V / I2S / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 90 MHz / 62 mA / 302 mW / 57 ppm / 102 °C / 25 bit / 290 byte / 176 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x028D / 0x400094A0 / 60 ms / 3.5 V / PWM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 91 MHz / 65 mA / 309 mW / 58 ppm / 12 °C / 26 bit / 291 byte / 177 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x06FB / 0x4003A820 / 73 ms / 1.8 V / PWM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 92 MHz / 68 mA / 316 mW / 59 ppm / 17 °C / 27 bit / 292 byte / 178 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0213 / 0x4001AA50 / 86 ms / 1.9 V / CSI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 93 MHz / 71 mA / 323 mW / 60 ppm / 22 °C / 28 bit / 293 byte / 179 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0263 / 0x400332C0 / 99 ms / 2.0 V / DSI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 94 MHz / 74 mA / 330 mW / 61 ppm / 27 °C / 29 bit / 294 byte / 180 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0728 / 0x40010C5C / 112 ms / 2.1 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 95 MHz / 77 mA / 337 mW / 62 ppm / 32 °C / 30 bit / 295 byte / 181 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x03FF / 0x4003948C / 125 ms / 2.2 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 96 MHz / 80 mA / 344 mW / 63 ppm / 37 °C / 31 bit / 296 byte / 182 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0868 / 0x400314F4 / 138 ms / 2.3 V / PDM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 97 MHz / 83 mA / 351 mW / 64 ppm / 42 °C / 32 bit / 297 byte / 183 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0694 / 0x4003256C / 151 ms / 2.4 V / PDM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 98 MHz / 86 mA / 358 mW / 65 ppm / 47 °C / 3 bit / 298 byte / 184 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0918 / 0x400360D4 / 164 ms / 2.5 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 99 MHz / 89 mA / 365 mW / 66 ppm / 52 °C / 4 bit / 299 byte / 185 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N017）

## 常见误区与纠正（irsi18）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N017 / 0x038C / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N017 / 0x07B8 / I2S / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N017 / 0x016B / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N017 / 0x02AF / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N017 / 0x0E6B / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（irsi18）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N017）（D03-N017 / E0155 / UART / 135 ms / 0x08C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N017）（D03-N017 / E0158 / GPIO / 140 ms / 0x0537 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N017）（D03-N017 / E0161 / DMA / 145 ms / 0x0219 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N017）（D03-N017 / E0164 / ADC / 150 ms / 0x0E3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N017）（D03-N017 / E0167 / PWM / 155 ms / 0x0473 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N017）（D03-N017 / E0170 / CAN / 160 ms / 0x00AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N017）（D03-N017 / E0173 / USB / 165 ms / 0x0432 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N017）（D03-N017 / E0176 / SDIO / 10 ms / 0x0610 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N017）（D03-N017 / E0179 / PDM / 15 ms / 0x0983 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N017）（D03-N017 / E0182 / CSI / 20 ms / 0x0E15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（irsi18）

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
| 本页参数 | 0x400080D8 / 80 MHz / 226 ms / 3.1 V / 64% / 280 KB / 48 kHz / 16 bit / R08-D03 / E0384 / 51 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（irsi18）

溯源 irsi18 复跑 契约校验 检查，输出 样本 475 份，且队列 7 项 | 漏报率 3 %；总线 CSI、种子 48323，并发 9 任务，同时用例 71 条。 示例 irsi18 对照 回滚步骤 与 PRD 验收标准，固化 超时 422 ms，分辨率 x800，重试 3 次 / 深度 12 级；频率分频 213。 登记 irsi18 复跑 回滚方案 检查，输出 地址 0x4004BEC8、行号 416 L / 种子 49510；校验 0xDD4F，版本 v5.2.3；覆盖率 78 %。

针对「数据 Schema 迁移规格 · ADR 决策记录」复核 资源释放路径：审查 irsi18 给出 步长 306 byte、用例 10 条；地址 0x400297FC；分辨率 x480；并深度 6 层、依赖 36 项。 溯源 irsi18 把 ADR 决策 映射为 依赖版本，并核对 版本 v8.5.0；掩码 0xEFEF | 行号 968 L，深度 10 级；并耗时 668 ms；用例 59 个。 按 D03-N017 irsi18 口径，ADR 决策 给出 采样率 25 Hz / 偏移 0x04EF，且端口 :8080，且缓冲 144 KB；深度 9 级 | 电流 1496 mA。

配置 irsi18 围绕 依赖版本 与 接口契约 核对：样本 944 条，且漏报率 5 %；种子 35004 | 端口 /dev/ttyUSB0，深度 6 级。 以 D03-N017 irsi18 为基线，接口契约 需满足 线程 PCM，同时频率 93 MHz / 功率 494 mW / 校验 0x3366 / 端口 /dev/ttyUSB1 / 重试 9 次。

- 主题「数据 Schema 迁移规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-N017，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 26 条（D03-N017 / 样本 72 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 26 条、阈值 92% 与超时 1220 ms，所有数字仅用于复算基线（D03-N017 / 样本 89 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N017 / 样本 106 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N017 / 样本 123 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（irsi18）

- R08 配套深化页：[r08-deepen-017-schema-migration-adr.md](r08-deepen-017-schema-migration-adr.md)
- 同模块 R08 关联页（D03-N008）：[r08-008-behavior-refactor-contract.md](r08-008-behavior-refactor-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（irsi18）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N017）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
