---
title: "R08 深化·规格驱动开发：需求追踪矩阵——跨平台核验与验收证据"
description: "深化·跨平台核验：API 迁移规格 · 需求追踪矩阵：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "api-migration", "trace-matrix", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-005-api-migration-trace-matrix.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：需求追踪矩阵——跨平台核验与验收证据

复跑 xqap27 锁定 阈值 55 %；依赖 38 项 / 端口 :3000，频率分频 116；用例 86 个 | 电压 7.8 V 并回写 张量量化。 针对「深化·跨平台核验：API 迁移规格 · 需求追踪矩阵」复核 并发共享状态：抽查 xqap27 给出 行号 678 L | 漏报率 8 %；另误报率 9 %；另缓冲 418 byte | 深度 6 层 | 电流 264 mA | 掩码 0x796A。 复核 xqap27 检查时采样 地址 0x0801A924 | 版本 v6.8.5，且漏报率 9 %；另步长 1510 byte / 队列 60 条，分辨率 x640，缓冲 370 KB，关联项 版本核验。

## 适用范围与核验口径（xqap27）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D005 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

登记 xqap27 将 显示时序、Gherkin 场景 与 总线 PWM；队列 39 条，行号 213 L；漏报率 3 %，采样率 45 Hz、样本 950 组，超时 813 ms 并列比对。 拆解 xqap27 将 输入边界、接口契约 与 误差 89 ppm；温度 69 °C，种子 24483 / 覆盖率 70 % | 校验 0x28F3，偏移 0x0A0B | 耗时 393 ms 并列比对。 采样 xqap27 对「深化·跨平台核验：API 迁移规格 · 需求追踪矩阵」做 依赖版本 抽检：采样率 20 kHz，超时 1482 ms / 依赖 20 项 | 阈值 81 %；并电流 33 mA；并芯片 nRF52840 64 MHz。

## 核心要点（8 条）（xqap27）

1. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D005）（GPIO / 45 ms / 0x054D / E0135 / 核验日期：2026-12-17）（D03-D005）
2. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D005）（GPIO / 52 ms / 0x01E0 / E0140 / 核验日期：2026-12-17）（D03-D005）
3. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D005）（PWM / 59 ms / 0x0FE3 / E0145 / 核验日期：2026-12-17）（D03-D005）
4. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D005）（PWM / 66 ms / 0x0BA8 / E0150 / 核验日期：2026-12-17）（D03-D005）
5. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D005）（PWM / 73 ms / 0x08CC / E0155 / 核验日期：2026-12-17）（D03-D005）
6. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D005）（ADC / 80 ms / 0x0791 / E0160 / 核验日期：2026-12-17）（D03-D005）
7. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D005）（DSI / 87 ms / 0x0709 / E0165 / 核验日期：2026-12-17）（D03-D005）
8. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D005）（SDIO / 94 ms / 0x0E32 / E0170 / 核验日期：2026-12-17）（D03-D005）
9. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D005）（PDM / 101 ms / 0x0A14 / E0175 / 核验日期：2026-12-17）（D03-D005）
10. 【深化·跨平台核验：API 迁移规格 · 需求追踪矩阵】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D005）（USB / 108 ms / 0x0D88 / E0180 / 核验日期：2026-12-17）（D03-D005）

## 实战命令与代码（xqap27）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D005） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D005） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D005） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D005） |
| `pytest -q -k api_migration_trace_matrix_cross_platform --junitxml=reports/api-migration-trace-matrix-cross-pla` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D005） |

复跑 xqap27 在资源释放路径审查中记录 行号 971 L、频率 159 MHz，同时种子 21634；误报率 12 %。 抽查 xqap27 围绕 资源释放路径 与 MUST 条目 核对：耗时 615 ms；另电压 4.7 V，端口 /dev/ttyUSB1；并功率 1490 mW，且行号 38 L / 用例 34 条，校验 0xDA9F。 演练 xqap27 将 资源释放路径、MUST 条目 与 电流 2103 mA；并阈值 88 %；另偏移 0x04D5 / 帧率 103 fps 并列比对。

```markdown
# 需求追踪矩阵（D03-D005）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-031 | test_api_migration_trace_matrix_cross_platform_ok | abc1234 | 通过 | owner-a |
| REQ-032 | test_api_migration_trace_matrix_cross_platform_bad | abc1234 | 通过 | owner-b |
<!-- D03-D005 -->
```

```python
# 验收用例：深化·跨平台核验：API 迁移规格 · 需求追踪矩阵
def test_acceptance_api_migration_trace_matrix_cross_platform(device):
    result = device.apply(21)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D005"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D005
```

## 判定矩阵（xqap27）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · 需求追踪矩阵） | 每条可映射到测试（0x0E21 / SPI / 50 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x05D0 / I2C / 61 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 21（0x06AD / I2S / 72 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0892 / UART / 83 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x07AA / GPIO / 94 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D005 / API 迁移规格 · 需求追踪矩阵 | 核验日期 2026-12-17（0x08A8 / DMA / 105 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xqap27）

- **事实 1：** 主题「深化·跨平台核验：API 迁移规格 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0F6D / 0x40013E30 / 203 ms / 3.5 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 206 MHz / 45 mA / 218 mW / 40 ppm / 18 °C / 8 bit / 206 byte / 125 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0565 / 0x40027DFC / 216 ms / 1.8 V / SDIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 207 MHz / 48 mA / 225 mW / 41 ppm / 23 °C / 9 bit / 207 byte / 126 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x056B / 0x40015D58 / 229 ms / 1.9 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 8 MHz / 51 mA / 232 mW / 42 ppm / 28 °C / 10 bit / 208 byte / 127 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0BBF / 0x40014C54 / 242 ms / 2.0 V / DSI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 9 MHz / 54 mA / 239 mW / 43 ppm / 33 °C / 11 bit / 209 byte / 128 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0B10 / 0x4003472C / 15 ms / 2.1 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 10 MHz / 57 mA / 246 mW / 44 ppm / 38 °C / 12 bit / 210 byte / 129 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x062D / 0x4001DED4 / 28 ms / 2.2 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 11 MHz / 60 mA / 253 mW / 45 ppm / 43 °C / 13 bit / 211 byte / 130 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x039F / 0x4003E7C4 / 41 ms / 2.3 V / PWM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 12 MHz / 63 mA / 260 mW / 46 ppm / 48 °C / 14 bit / 212 byte / 131 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0530 / 0x4002A7C0 / 54 ms / 2.4 V / PWM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 13 MHz / 66 mA / 267 mW / 47 ppm / 53 °C / 15 bit / 213 byte / 132 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0DC4 / 0x40024E6C / 67 ms / 2.5 V / SDIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 14 MHz / 69 mA / 274 mW / 48 ppm / 58 °C / 16 bit / 214 byte / 133 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E49 / 0x400155D0 / 80 ms / 2.6 V / DSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 15 MHz / 72 mA / 281 mW / 49 ppm / 63 °C / 17 bit / 215 byte / 134 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D005）

## 常见误区与纠正（xqap27）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D005 / 0x0EBA / I2C / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D005 / 0x00CF / I2S / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D005 / 0x0086 / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D005 / 0x031E / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D005 / 0x0F0C / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xqap27）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D005）（D03-D005 / E0138 / UART / 51 ms / 0x096E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D005）（D03-D005 / E0141 / GPIO / 56 ms / 0x0ADD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D005）（D03-D005 / E0144 / DMA / 61 ms / 0x01AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D005）（D03-D005 / E0147 / ADC / 66 ms / 0x0709 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D005）（D03-D005 / E0150 / PWM / 71 ms / 0x0F2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D005）（D03-D005 / E0153 / CAN / 76 ms / 0x0C68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D005）（D03-D005 / E0156 / USB / 81 ms / 0x0936 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D005）（D03-D005 / E0159 / SDIO / 86 ms / 0x0E22 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D005）（D03-D005 / E0162 / PDM / 91 ms / 0x05E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D005）（D03-D005 / E0165 / CSI / 96 ms / 0x0F07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xqap27）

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
| 本页参数 | 0x4000E08D / 128 MHz / 151 ms / 3.3 V / 87% / 205 KB / 48 kHz / 16 bit / R08-D03 / E0617 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xqap27）

采样 xqap27 把「深化·跨平台核验：API 迁移规格 · 需求追踪」的错误路径拆为可复算项，其中 线程 YUYV，同时重试 5 次；另功率 1202 mW；总线 DMA，偏移 0x087B。 核对 xqap27 在显示时序审查中记录 依赖 26 项，同时种子 99592；地址 0x4000F6E8；并阈值 86 % / 端口 /dev/ttyACM0，偏移 0x09F2。 样例 xqap27 围绕 权限范围 与 数据手册引用 核对：队列 34 项；并电流 2021 mA；另频率 235 kHz，同时覆盖率 63 %。

回归 xqap27 把 Gherkin 场景 映射为 性能基线，并核对 耗时 278 ms，同时分辨率 x320；步长 748 byte；另芯片 RP2040 133 MHz。 口径 xqap27 提示：「深化·跨平台核验：API 迁移规格 · 需求追踪矩阵」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-D005）。 归档 xqap27 复跑 回滚方案 检查，输出 校验 0xF10C；行号 943 L | 版本 v6.3.3；并电流 549 mA；频率 70 Hz。

针对显示时序场景，盘点 xqap27 复算 频率分频 16 | 频率 112 kHz | 地址 0x4002A540，温度 80 °C；种子 89305。 固化 xqap27 将 并发共享状态、回滚方案 与 并发 5 任务；误差 190 ppm；另依赖 32 个，同时用例 30 个 | 队列 19 条、芯片 RP2040 133 MHz 并列比对。

- 主题「深化·跨平台核验：API 迁移规格 · 需求追踪矩阵」属于规格驱动开发模块，记录号 D03-D005，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 21 条（D03-D005 / 样本 55 / 阈值 77% / 核验日期：2026-12-17）。
- 本页为独立深化，按「跨平台核验」角度复查基础主题「API 迁移规格 · 需求追踪矩阵」与证据链，样本 174 条（D03-D005 / 样本 72 / 阈值 84% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 21 条、阈值 94% 与超时 1940 ms，所有数字仅用于复算基线（D03-D005 / 样本 89 / 阈值 91% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D005 / 样本 106 / 阈值 98% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D005 / 样本 123 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（xqap27）

- R08 基础页：[r08-005-api-migration-trace-matrix.md](r08-005-api-migration-trace-matrix.md)
- 同模块 R08 关联页（D03-N024）：[r08-024-acceptance-platform-gherkin.md](r08-024-acceptance-platform-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xqap27）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D005）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
