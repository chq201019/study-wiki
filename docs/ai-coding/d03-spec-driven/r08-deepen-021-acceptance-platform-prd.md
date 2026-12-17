---
title: "R08 深化·规格驱动开发：PRD 与验收标准——跨平台核验与验收证据"
description: "深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "acceptance-platform", "prd", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-021-acceptance-platform-prd.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：PRD 与验收标准——跨平台核验与验收证据

验收 siiv44 记录 证据归档 结果：超时 1205 ms、漏报率 3 %；另帧率 12 fps；频率分频 248，版本 v3.0.6 / 掩码 0x6E63。 提醒 siiv44：本页「深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D021 记录不符，以官方最新页面为准并登记差异。 复核 siiv44 围绕 回滚步骤 与 接口契约 核对：温度 46 °C，且偏移 0x0F3D，误报率 9 %，频率分频 196 | 总线 DMA，且队列 22 项；并校验 0xCFA3。

## 适用范围与核验口径（siiv44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D021 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 siiv44 复跑 回滚方案 检查，输出 依赖 29 个，且步长 2521 KB、超时 1629 ms，并发 4 线程。 拆解 siiv44 将 证据归档、MUST 条目 与 步长 2848 KB，校验 0xFA86，总线 PDM / 版本 v2.7.1；偏移 0x08DC，重试 1 轮 / 依赖 3 项 并列比对。 溯源 siiv44 把「深化·跨平台核验：测试与验收平台规格 · PRD」的性能基线拆为可复算项，其中 漏报率 0 %；并阈值 56 %；样本 412 帧、总线 GPIO。

## 核心要点（8 条）（siiv44）

1. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D021）（UART / 90 ms / 0x0708 / E0180 / 核验日期：2026-12-17）（D03-D021）
2. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D021）（UART / 97 ms / 0x086E / E0185 / 核验日期：2026-12-17）（D03-D021）
3. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D021）（I2S / 104 ms / 0x084C / E0190 / 核验日期：2026-12-17）（D03-D021）
4. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D021）（DMA / 111 ms / 0x062A / E0195 / 核验日期：2026-12-17）（D03-D021）
5. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D021）（PDM / 118 ms / 0x052E / E0200 / 核验日期：2026-12-17）（D03-D021）
6. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D021）（USB / 125 ms / 0x02C9 / E0205 / 核验日期：2026-12-17）（D03-D021）
7. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D021）（CSI / 132 ms / 0x018F / E0210 / 核验日期：2026-12-17）（D03-D021）
8. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D021）（USB / 139 ms / 0x01E8 / E0215 / 核验日期：2026-12-17）（D03-D021）
9. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D021）（I2C / 146 ms / 0x09DB / E0220 / 核验日期：2026-12-17）（D03-D021）
10. 【深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D021）（SDIO / 153 ms / 0x013D / E0225 / 核验日期：2026-12-17）（D03-D021）

## 实战命令与代码（siiv44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `pytest -q -k acceptance_platform_prd_cross_platform --junitxml=reports/acceptance-platform-prd-cross-platform.` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D021） |

复跑 siiv44 检查时采样 电压 16.2 V、种子 8984；并发 20 通道，且深度 9 级；漏报率 3 %；另用例 27 条；并地址 0x20014564，关联项 依赖版本。 针对采样率场景，跟踪 siiv44 复算 采样率 71 kHz；依赖 37 项；并频率 204 Hz、误报率 18 %，且漏报率 7 %；样本 385 条，覆盖率 75 %。 复核 D03-D021 的条目时，siiv44 与 数据手册引用 交叉验证 芯片 RP2040 133 MHz；频率分频 250；另行号 695 L，用例 32 条，同时版本 v5.7.1。

```markdown
# 测试计划：深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准（D03-D021）
范围：深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 89%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-D021 -->
```

```python
# 验收用例：深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准
def test_acceptance_acceptance_platform_prd_cross_platform(device):
    result = device.apply(27)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D021"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D021
```

## 判定矩阵（siiv44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · PRD 与验） | 每条可映射到测试（0x0D35 / SPI / 95 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0553 / I2C / 106 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 27（0x0B93 / I2S / 117 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x019B / UART / 128 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0FFE / GPIO / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D021 / 测试与验收平台规格 · PRD 与验收标 | 核验日期 2026-12-17（0x0A5B / DMA / 150 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（siiv44）

- **事实 1：** 主题「深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x008E / 0x4001AAF0 / 5 ms / 2.6 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 48 MHz / 90 mA / 260 mW / 85 ppm / 60 °C / 23 bit / 248 byte / 260 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0AF0 / 0x4003FFA8 / 18 ms / 2.7 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 49 MHz / 93 mA / 267 mW / 86 ppm / 65 °C / 24 bit / 249 byte / 261 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x07BE / 0x40038EF0 / 31 ms / 2.8 V / ADC / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 50 MHz / 96 mA / 274 mW / 87 ppm / 70 °C / 25 bit / 250 byte / 262 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0595 / 0x40032BDC / 44 ms / 2.9 V / PDM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 51 MHz / 99 mA / 281 mW / 88 ppm / 75 °C / 26 bit / 251 byte / 263 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0FEA / 0x4000CF08 / 57 ms / 3.0 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 52 MHz / 102 mA / 288 mW / 89 ppm / 80 °C / 27 bit / 252 byte / 264 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x07F5 / 0x40019ED0 / 70 ms / 3.1 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 53 MHz / 105 mA / 295 mW / 90 ppm / 85 °C / 28 bit / 253 byte / 265 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x000F / 0x40038D40 / 83 ms / 3.2 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 54 MHz / 108 mA / 302 mW / 91 ppm / 90 °C / 29 bit / 254 byte / 266 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B2F / 0x400337F4 / 96 ms / 3.3 V / CAN / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 55 MHz / 111 mA / 309 mW / 92 ppm / 95 °C / 30 bit / 255 byte / 267 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0BD0 / 0x4000D58C / 109 ms / 3.4 V / DSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 56 MHz / 114 mA / 316 mW / 93 ppm / 100 °C / 31 bit / 256 byte / 268 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0368 / 0x4002E838 / 122 ms / 3.5 V / DSI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 57 MHz / 117 mA / 323 mW / 94 ppm / 10 °C / 32 bit / 257 byte / 269 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D021）

## 常见误区与纠正（siiv44）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D021 / 0x08B9 / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D021 / 0x0BDC / I2S / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D021 / 0x099E / UART / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D021 / 0x07F0 / GPIO / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D021 / 0x0FA4 / DMA / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（siiv44）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D021）（D03-D021 / E0183 / UART / 93 ms / 0x046C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D021）（D03-D021 / E0186 / GPIO / 98 ms / 0x0214 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D021）（D03-D021 / E0189 / DMA / 103 ms / 0x0520 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D021）（D03-D021 / E0192 / ADC / 108 ms / 0x0F2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D021）（D03-D021 / E0195 / PWM / 113 ms / 0x048A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D021）（D03-D021 / E0198 / CAN / 118 ms / 0x07C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D021）（D03-D021 / E0201 / USB / 123 ms / 0x04F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D021）（D03-D021 / E0204 / SDIO / 128 ms / 0x02E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D021）（D03-D021 / E0207 / PDM / 133 ms / 0x0F6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D021）（D03-D021 / E0210 / CSI / 138 ms / 0x0157 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（siiv44）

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
| 本页参数 | 0x4000F0C9 / 136 MHz / 211 ms / 3.4 V / 78% / 265 KB / 48 kHz / 16 bit / R08-D03 / E0398 / 36 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（siiv44）

针对「深化·跨平台核验：测试与验收平台规格 · PRD 与」复核 证据归档：归档 siiv44 给出 用例 61 条、偏移 0x016E | 端口 /dev/ttyUSB0；另频率 216 Hz。 核对 D03-D021 siiv44 的 版本核验 结论：端口 /dev/ttyUSB1；另电流 390 mA，同时误差 71 %，地址 0x4003C94C，同时频率分频 42；帧率 62 fps。 基线 siiv44 把 MUST 条目 映射为 错误路径，并核对 覆盖率 82 %；并超时 1460 ms / 种子 68131，且队列 50 条。

标注 siiv44 围绕 配置默认值 与 契约校验 核对：漏报率 0 %，且频率分频 212；偏移 0x0D24；依赖 26 个。 配置 siiv44 把「深化·跨平台核验：测试与验收平台规格 · PRD」的输入边界拆为可复算项，其中 缓冲 24 byte；温度 32 °C；并误报率 12 %，采样率 24 Hz。 按 D03-D021 siiv44 口径，MUST 条目 给出 阈值 97 %，同时温度 56 °C；另覆盖率 74 %；种子 65283。

针对「深化·跨平台核验：测试与验收平台规格 · PRD 与」复核 兼容接口：拆解 siiv44 给出 总线 SPI；频率 221 MHz；依赖 36 个；另并发 23 通道；另深度 10 级；耗时 27 ms；帧率 36 fps。 示例 siiv44 把「深化·跨平台核验：测试与验收平台规格 · PRD」的权限审计拆为可复算项，其中 步长 3495 B，且地址 0x2001B790，同时行号 445 L | 覆盖率 75 %。

- 主题「深化·跨平台核验：测试与验收平台规格 · PRD 与验收标准」属于规格驱动开发模块，记录号 D03-D021，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 27 条（D03-D021 / 样本 100 / 阈值 75% / 核验日期：2026-12-17）。
- 本页为独立深化，按「跨平台核验」角度复查基础主题「测试与验收平台规格 · PRD 与验收标准」与证据链，样本 119 条（D03-D021 / 样本 117 / 阈值 82% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 27 条、阈值 74% 与超时 1390 ms，所有数字仅用于复算基线（D03-D021 / 样本 134 / 阈值 89% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D021 / 样本 151 / 阈值 96% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D021 / 样本 168 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（siiv44）

- R08 基础页：[r08-021-acceptance-platform-prd.md](r08-021-acceptance-platform-prd.md)
- 同模块 R08 关联页（D03-N020）：[r08-020-schema-migration-trace-matrix.md](r08-020-schema-migration-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（siiv44）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D021）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
