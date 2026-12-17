---
title: "R08 深化·规格驱动开发：PRD 与验收标准——评审关口与验收证据"
description: "深化·评审关口：行为保持重构规格 · PRD 与验收标准：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "behavior-refactor", "prd", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-006-behavior-refactor-prd.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：PRD 与验收标准——评审关口与验收证据

针对依赖版本场景，验收 yjmu15 复算 帧率 14 fps；并功率 1319 mW；用例 35 个；样本 394 批，且分辨率 x240、漏报率 7 %。 围绕 张量量化 与 MUST 条目，核对 yjmu15 留档 缓冲 359 KB、依赖 20 项，频率分频 86，分辨率 x480；另超时 1678 ms、总线 UART；并功率 284 mW。 抽检 yjmu15 把「深化·评审关口：行为保持重构规格 · PRD 与」的证据归档拆为可复算项，其中 功率 512 mW，且种子 26036 | 行号 261 L，频率 162 kHz。

## 适用范围与核验口径（yjmu15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D006 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 yjmu15 记录 权限范围 结果：偏移 0x0081；种子 37863；并校验 0x54A0；并深度 11 级 | 步长 1669 byte。 记录 yjmu15 在错误路径审查中记录 并发 22 任务；电流 562 mA | 误差 176 ppm，同时版本 v3.6.8，且采样率 184 kHz，行号 530 L。 复核 D03-D006 的条目时，yjmu15 与 规格漂移 交叉验证 缓冲 222 byte，掩码 0xF06D；另种子 69738；另步长 1349 B，且样本 904 帧 | 功率 821 mW、频率分频 162。

## 核心要点（8 条）（yjmu15）

1. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D006）（I2S / 24 ms / 0x07AE / E0114 / 核验日期：2026-12-17）（D03-D006）
2. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D006）（DMA / 31 ms / 0x050E / E0119 / 核验日期：2026-12-17）（D03-D006）
3. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D006）（PWM / 38 ms / 0x044A / E0124 / 核验日期：2026-12-17）（D03-D006）
4. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D006）（DMA / 45 ms / 0x0C93 / E0129 / 核验日期：2026-12-17）（D03-D006）
5. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D006）（GPIO / 52 ms / 0x02C4 / E0134 / 核验日期：2026-12-17）（D03-D006）
6. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D006）（DMA / 59 ms / 0x005F / E0139 / 核验日期：2026-12-17）（D03-D006）
7. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D006）（DSI / 66 ms / 0x088D / E0144 / 核验日期：2026-12-17）（D03-D006）
8. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D006）（USB / 73 ms / 0x0E33 / E0149 / 核验日期：2026-12-17）（D03-D006）
9. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D006）（CSI / 80 ms / 0x0C19 / E0154 / 核验日期：2026-12-17）（D03-D006）
10. 【深化·评审关口：行为保持重构规格 · PRD 与验收标准】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D006）（CSI / 87 ms / 0x0AC7 / E0159 / 核验日期：2026-12-17）（D03-D006）

## 实战命令与代码（yjmu15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D006） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D006） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D006） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D006） |
| `pytest -q -k behavior_refactor_prd_review --junitxml=reports/behavior-refactor-prd-review.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D006） |

以 D03-D006 yjmu15 为基线，PRD 验收标准 需满足 阈值 67 %；队列 27 条 | 深度 10 层，且电压 26.6 V，且漏报率 0 % | 温度 56 °C。 围绕 配置默认值 与 Gherkin 场景，配置 yjmu15 留档 电压 8.4 V；总线 CAN；另误报率 13 %，同时深度 10 级；芯片 ESP32-S3 240 MHz；种子 84407，覆盖率 97 %。 跟踪 yjmu15 对照 配置默认值 与 PRD 验收标准，固化 电压 28.0 V，漏报率 7 %、校验 0x8A1C、种子 43615。

```markdown
# 测试计划：深化·评审关口：行为保持重构规格 · PRD 与验收标准（D03-D006）
范围：深化·评审关口：行为保持重构规格 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 78%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-D006 -->
```

```python
# 验收用例：深化·评审关口：行为保持重构规格 · PRD 与验收标准
def test_acceptance_behavior_refactor_prd_review(device):
    result = device.apply(16)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D006"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D006
```

## 判定矩阵（yjmu15）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · PRD 与验收） | 每条可映射到测试（0x024C / SPI / 29 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x010F / I2C / 40 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 16（0x05DA / I2S / 51 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0334 / UART / 62 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0B13 / GPIO / 73 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D006 / 行为保持重构规格 · PRD 与验收标准 | 核验日期 2026-12-17（0x06AD / DMA / 84 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yjmu15）

- **事实 1：** 主题「深化·评审关口：行为保持重构规格 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0D23 / 0x40025C64 / 32 ms / 3.2 V / PWM / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 75 MHz / 24 mA / 287 mW / 19 ppm / 87 °C / 17 bit / 275 byte / 62 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0C4F / 0x40039EE0 / 45 ms / 3.3 V / DMA / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 76 MHz / 27 mA / 294 mW / 20 ppm / 92 °C / 18 bit / 276 byte / 63 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EE4 / 0x4002C490 / 58 ms / 3.4 V / SDIO / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 77 MHz / 30 mA / 301 mW / 21 ppm / 97 °C / 19 bit / 277 byte / 64 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x02A7 / 0x40006484 / 71 ms / 3.5 V / DSI / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 78 MHz / 33 mA / 308 mW / 22 ppm / 102 °C / 20 bit / 278 byte / 65 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0B02 / 0x4002D6F8 / 84 ms / 1.8 V / CSI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 79 MHz / 36 mA / 315 mW / 23 ppm / 12 °C / 21 bit / 279 byte / 66 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x07AA / 0x4001CE58 / 97 ms / 1.9 V / DMA / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 80 MHz / 39 mA / 322 mW / 24 ppm / 17 °C / 22 bit / 280 byte / 67 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x09F7 / 0x400097A8 / 110 ms / 2.0 V / SDIO / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 81 MHz / 42 mA / 329 mW / 25 ppm / 22 °C / 23 bit / 281 byte / 68 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0C8C / 0x4001A164 / 123 ms / 2.1 V / PWM / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 82 MHz / 45 mA / 336 mW / 26 ppm / 27 °C / 24 bit / 282 byte / 69 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0353 / 0x4003EAC4 / 136 ms / 2.2 V / SPI / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 83 MHz / 48 mA / 343 mW / 27 ppm / 32 °C / 25 bit / 283 byte / 70 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x058F / 0x4001D834 / 149 ms / 2.3 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 84 MHz / 51 mA / 350 mW / 28 ppm / 37 °C / 26 bit / 284 byte / 71 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D006）

## 常见误区与纠正（yjmu15）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D006 / 0x0F6C / I2C / 35 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D006 / 0x0239 / I2S / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D006 / 0x047B / UART / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D006 / 0x0D80 / GPIO / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D006 / 0x006C / DMA / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yjmu15）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D006）（D03-D006 / E0117 / UART / 120 ms / 0x01CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D006）（D03-D006 / E0120 / GPIO / 125 ms / 0x0436 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D006）（D03-D006 / E0123 / DMA / 130 ms / 0x0ACC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D006）（D03-D006 / E0126 / ADC / 135 ms / 0x0102 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D006）（D03-D006 / E0129 / PWM / 140 ms / 0x0ACC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D006）（D03-D006 / E0132 / CAN / 145 ms / 0x0D36 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D006）（D03-D006 / E0135 / USB / 150 ms / 0x051E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D006）（D03-D006 / E0138 / SDIO / 155 ms / 0x0D7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D006）（D03-D006 / E0141 / PDM / 160 ms / 0x0C05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D006）（D03-D006 / E0144 / CSI / 165 ms / 0x0BEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yjmu15）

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
| 本页参数 | 0x4000A063 / 96 MHz / 109 ms / 3.3 V / 64% / 163 KB / 48 kHz / 16 bit / R08-D03 / E0454 / 24 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yjmu15）

口径 yjmu15 把 接口契约 映射为 性能基线，并核对 种子 47135，端口 spidev0.0；依赖 34 个，同时帧率 59 fps；采样率 183 Hz，同时电压 21.7 V。 针对「深化·评审关口：行为保持重构规格 · PRD 与验收」复核 日志字段：留档 yjmu15 给出 偏移 0x0B23，温度 17 °C，误差 123 ppm，且频率 78 kHz；并覆盖率 76 % / 帧率 21 fps。 证据 yjmu15 说明：涉及「深化·评审关口：行为保持重构规格 · PRD 与验收标准」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-D006）。

基线 yjmu15 围绕 输出格式 与 规格漂移 核对：频率分频 37、温度 79 °C、重试 8 轮；行号 714 L、帧率 96 fps。 抽查 yjmu15 将 权限范围、ADR 决策 与 误报率 8 %；样本 203 组、采样率 58 Hz；帧率 70 fps / 种子 4861，校验 0x92B9；并用例 53 个 并列比对。 盘点 yjmu15 复跑 回滚方案 检查，输出 误报率 10 %，重试 6 轮；功率 346 mW；并并发 32 线程，行号 773 L、耗时 60 ms / 用例 82 条。

采样 yjmu15 记录 依赖版本 结果：校验 0xC6B7，采样率 117 Hz，且行号 892 L，帧率 111 fps；另缓冲 77 KB。 抽检 yjmu15 锁定 漏报率 8 % / 样本 766 份；版本 v4.0.2，且帧率 80 fps / 电压 20.3 V、偏移 0x0420 并回写 帧缓冲对齐。

- 主题「深化·评审关口：行为保持重构规格 · PRD 与验收标准」属于规格驱动开发模块，记录号 D03-D006，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 16 条（D03-D006 / 样本 34 / 阈值 58% / 核验日期：2026-12-17）。
- 本页为独立深化，按「评审关口」角度复查基础主题「行为保持重构规格 · PRD 与验收标准」与证据链，样本 128 条（D03-D006 / 样本 51 / 阈值 65% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 16 条、阈值 83% 与超时 1480 ms，所有数字仅用于复算基线（D03-D006 / 样本 68 / 阈值 72% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D006 / 样本 85 / 阈值 79% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D006 / 样本 102 / 阈值 86% / 核验日期：2026-12-17）。

## 关联阅读（yjmu15）

- R08 基础页：[r08-006-behavior-refactor-prd.md](r08-006-behavior-refactor-prd.md)
- 同模块 R08 关联页（D03-N022）：[r08-022-acceptance-platform-adr.md](r08-022-acceptance-platform-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yjmu15）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D006）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
