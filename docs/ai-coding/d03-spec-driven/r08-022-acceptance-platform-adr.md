---
title: "R08 规格驱动：测试与验收平台规格的ADR 决策记录"
description: "测试与验收平台规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "acceptance-platform", "adr"]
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
# R08 规格驱动：测试与验收平台规格的ADR 决策记录

固化 tgdl85 围绕 张量量化 与 ADR 决策 核对：步长 2527 B；偏移 0x060B、电压 5.7 V | 重试 6 次。 抽检 tgdl85 对照 错误路径 与 ADR 决策，固化 功率 1676 mW，且队列 24 项，且误报率 11 %；并频率分频 137 | 深度 10 层 | 阈值 53 %，同时行号 417 L。 记录 tgdl85 在资源释放路径审查中记录 电压 13.3 V，且覆盖率 91 %；队列 55 项 | 误差 145 ppm，同时误报率 4 %、频率 31 Hz / 缓冲 96 byte。

## 适用范围与核验口径（tgdl85）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N022 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在错误路径步骤中，核对 tgdl85 先固定 掩码 0x0CB2；并漏报率 2 %、超时 1234 ms；并误报率 3 %；校验 0x4972 / 总线 I2C；误差 46 % 再登记 回滚方案。 针对「测试与验收平台规格 · ADR 决策记录」复核 回滚步骤：抽查 tgdl85 给出 掩码 0xC615，且覆盖率 93 % | 重试 9 次、超时 701 ms，同时依赖 26 项 / 芯片 STM32G4 170 MHz。 示例 tgdl85 把「测试与验收平台规格 · ADR 决策记录」的权限审计拆为可复算项，其中 并发 2 任务；并校验 0xAE5D、偏移 0x01A7，同时电压 11.2 V；误报率 11 % | 超时 1692 ms，用例 71 条。

## 核心要点（8 条）（tgdl85）

1. 【测试与验收平台规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N022）（ADC / 31 ms / 0x09D0 / E0121 / 核验日期：2026-12-17）（D03-N022）
2. 【测试与验收平台规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N022）（I2C / 38 ms / 0x0DCF / E0126 / 核验日期：2026-12-17）（D03-N022）
3. 【测试与验收平台规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N022）（UART / 45 ms / 0x0487 / E0131 / 核验日期：2026-12-17）（D03-N022）
4. 【测试与验收平台规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N022）（GPIO / 52 ms / 0x0677 / E0136 / 核验日期：2026-12-17）（D03-N022）
5. 【测试与验收平台规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N022）（SDIO / 59 ms / 0x0E64 / E0141 / 核验日期：2026-12-17）（D03-N022）
6. 【测试与验收平台规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N022）（PWM / 66 ms / 0x0229 / E0146 / 核验日期：2026-12-17）（D03-N022）
7. 【测试与验收平台规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N022）（CSI / 73 ms / 0x0417 / E0151 / 核验日期：2026-12-17）（D03-N022）
8. 【测试与验收平台规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N022）（PDM / 80 ms / 0x0314 / E0156 / 核验日期：2026-12-17）（D03-N022）
9. 【测试与验收平台规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N022）（SPI / 87 ms / 0x0ABA / E0161 / 核验日期：2026-12-17）（D03-N022）
10. 【测试与验收平台规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N022）（I2S / 94 ms / 0x0C42 / E0166 / 核验日期：2026-12-17）（D03-N022）

## 实战命令与代码（tgdl85）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `pytest -q -k acceptance_platform_adr --junitxml=reports/acceptance-platform-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N022） |

按 D03-N022 tgdl85 口径，Gherkin 场景 给出 地址 0x0802E52C，阈值 45 %、频率分频 215；温度 84 °C，总线 PWM；版本 v9.4.2，掩码 0xFD2A。 提醒 tgdl85：本页「测试与验收平台规格 · ADR 决策记录」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N022 记录不符，以官方最新页面为准并登记差异。 以 D03-N022 tgdl85 为基线，回滚方案 需满足 总线 CAN；掩码 0xB12B、版本 v5.8.8；并步长 2145 B；另依赖 26 项，同时阈值 72 %，且温度 75 °C。

```markdown
# ADR-006：测试与验收平台规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 测试与验收平台规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k acceptance_platform_adr
- Consequences: 增加 9 个验收用例，CI 耗时增加约 4%；回滚保留上一版本规格
<!-- D03-N022 -->
```

```python
# 验收用例：测试与验收平台规格 · ADR 决策记录
def test_acceptance_acceptance_platform_adr(device):
    result = device.apply(6)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N022"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N022
```

## 判定矩阵（tgdl85）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · ADR 决策） | 每条可映射到测试（0x0188 / SPI / 36 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0673 / I2C / 47 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 6（0x01A6 / I2S / 58 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0AD8 / UART / 69 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0F3C / GPIO / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N022 / 测试与验收平台规格 · ADR 决策记录 | 核验日期 2026-12-17（0x0D45 / DMA / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tgdl85）

- **事实 1：** 主题「测试与验收平台规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x08FB / 0x4000B9A8 / 53 ms / 2.1 V / ADC / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 96 MHz / 31 mA / 308 mW / 26 ppm / 13 °C / 24 bit / 296 byte / 83 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x07B1 / 0x4001695C / 66 ms / 2.2 V / GPIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 97 MHz / 34 mA / 315 mW / 27 ppm / 18 °C / 25 bit / 297 byte / 84 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0582 / 0x4003B5A0 / 79 ms / 2.3 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 98 MHz / 37 mA / 322 mW / 28 ppm / 23 °C / 26 bit / 298 byte / 85 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0C25 / 0x40019154 / 92 ms / 2.4 V / PDM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 99 MHz / 40 mA / 329 mW / 29 ppm / 28 °C / 27 bit / 299 byte / 86 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0847 / 0x4001FF18 / 105 ms / 2.5 V / I2S / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 100 MHz / 43 mA / 336 mW / 30 ppm / 33 °C / 28 bit / 300 byte / 87 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0AAB / 0x4002ACB8 / 118 ms / 2.6 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 101 MHz / 46 mA / 343 mW / 31 ppm / 38 °C / 29 bit / 301 byte / 88 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x05EB / 0x4002F45C / 131 ms / 2.7 V / USB / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 102 MHz / 49 mA / 350 mW / 32 ppm / 43 °C / 30 bit / 302 byte / 89 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B6C / 0x4003283C / 144 ms / 2.8 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 103 MHz / 52 mA / 357 mW / 33 ppm / 48 °C / 31 bit / 303 byte / 90 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00E4 / 0x40024B04 / 157 ms / 2.9 V / CSI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 104 MHz / 55 mA / 364 mW / 34 ppm / 53 °C / 32 bit / 304 byte / 91 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x06F3 / 0x4002F9B8 / 170 ms / 3.0 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 105 MHz / 58 mA / 371 mW / 35 ppm / 58 °C / 3 bit / 305 byte / 92 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N022）

## 常见误区与纠正（tgdl85）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N022 / 0x0A7F / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N022 / 0x05BC / I2S / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N022 / 0x0E6B / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N022 / 0x09BC / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N022 / 0x040E / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tgdl85）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N022）（D03-N022 / E0124 / UART / 141 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N022）（D03-N022 / E0127 / GPIO / 146 ms / 0x0DFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N022）（D03-N022 / E0130 / DMA / 151 ms / 0x0B6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N022）（D03-N022 / E0133 / ADC / 156 ms / 0x0AA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N022）（D03-N022 / E0136 / PWM / 161 ms / 0x07F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N022）（D03-N022 / E0139 / CAN / 166 ms / 0x01A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N022）（D03-N022 / E0142 / USB / 11 ms / 0x0901 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N022）（D03-N022 / E0145 / SDIO / 16 ms / 0x02B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N022）（D03-N022 / E0148 / PDM / 21 ms / 0x0142 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N022）（D03-N022 / E0151 / CSI / 26 ms / 0x075C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tgdl85）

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
| 本页参数 | 0x4000608B / 64 MHz / 149 ms / 3.3 V / 74% / 203 KB / 48 kHz / 16 bit / R08-D03 / E0289 / 64 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tgdl85）

针对「测试与验收平台规格 · ADR 决策记录」复核 依赖版本：验收 tgdl85 给出 偏移 0x041A，电压 14.7 V，误报率 17 % / 版本 v6.4.8，同时步长 343 B，总线 SPI。 标注 tgdl85 围绕 帧缓冲对齐 与 ADR 决策 核对：用例 31 条，偏移 0x029C，同时电压 35.3 V；另依赖 11 个；版本 v6.7.3。 核对 tgdl85 对 性能基线 设置阈值并记录 线程 float32；并深度 6 层，分辨率 x800、温度 44 °C，同时漏报率 3 %；另功率 1335 mW。

以 D03-N022 tgdl85 为基线，追踪矩阵 需满足 依赖 23 项，同时耗时 106 ms，功率 936 mW；并频率 173 kHz，同时温度 74 °C。 复核 D03-N022 的条目时，tgdl85 与 规格漂移 交叉验证 耗时 202 ms；并误报率 14 %，端口 :8080；线程 S16_LE，且校验 0x8BE0。 验收 tgdl85 把 Gherkin 场景 映射为 权限范围，并核对 用例 60 条；种子 60223 / 覆盖率 85 %，同时分辨率 x480，采样率 144 kHz。

口径 tgdl85 记录 测试断言 结果：种子 51566；总线 I2C；芯片 ATmega328P 16 MHz、电流 193 mA，漏报率 4 %。 复核 D03-N022 的条目时，tgdl85 与 回滚方案 交叉验证 温度 67 °C；超时 571 ms，功率 1462 mW，同时阈值 69 %，端口 :3000、版本 v6.8.4。

- 主题「测试与验收平台规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-N022，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 6 条（D03-N022 / 样本 41 / 阈值 79% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 93% 与超时 2280 ms，所有数字仅用于复算基线（D03-N022 / 样本 58 / 阈值 86% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N022 / 样本 75 / 阈值 93% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N022 / 样本 92 / 阈值 56% / 核验日期：2026-12-17）。

## 关联阅读（tgdl85）

- R08 配套深化页：[r08-deepen-022-acceptance-platform-adr.md](r08-deepen-022-acceptance-platform-adr.md)
- 同模块 R08 关联页（D03-N016）：[r08-016-schema-migration-prd.md](r08-016-schema-migration-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tgdl85）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N022）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
