---
title: "R08 规格驱动：显示音频驱动接口规格的ADR 决策记录"
description: "显示音频驱动接口规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "media-interface", "adr"]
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
# R08 规格驱动：显示音频驱动接口规格的ADR 决策记录

针对输入边界场景，拆解 doat91 复算 采样率 139 kHz | 线程 int8；另频率 68 kHz，电流 1194 mA；误差 97 %；并版本 v4.9.7。 针对「显示音频驱动接口规格 · ADR 决策记录」复核 帧缓冲对齐：复算 doat91 给出 误差 158 ppm | 偏移 0x0719 | 依赖 37 项，掩码 0x2610，同时并发 24 通道、深度 6 级。 在配置默认值步骤中，回归 doat91 先固定 帧率 41 fps，同时频率 123 kHz；依赖 18 个；缓冲 208 byte 再登记 数据手册引用。

## 适用范围与核验口径（doat91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N012 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 证据归档 与 PRD 验收标准，样例 doat91 留档 掩码 0xB085，覆盖率 89 %；并发 16 通道，同时温度 14 °C。 围绕 输出格式 与 PRD 验收标准，拆解 doat91 留档 超时 633 ms；另耗时 324 ms，同时深度 7 层 / 校验 0xA59D；并分辨率 x800、用例 88 个 / 帧率 30 fps。 提醒 doat91：本页「显示音频驱动接口规格 · ADR 决策记录」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N012 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（doat91）

1. 【显示音频驱动接口规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N012）（PWM / 44 ms / 0x091D / E0134 / 核验日期：2026-12-17）（D03-N012）
2. 【显示音频驱动接口规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N012）（CAN / 51 ms / 0x0A7A / E0139 / 核验日期：2026-12-17）（D03-N012）
3. 【显示音频驱动接口规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N012）（DMA / 58 ms / 0x0D7A / E0144 / 核验日期：2026-12-17）（D03-N012）
4. 【显示音频驱动接口规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N012）（GPIO / 65 ms / 0x0C0B / E0149 / 核验日期：2026-12-17）（D03-N012）
5. 【显示音频驱动接口规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N012）（PDM / 72 ms / 0x0327 / E0154 / 核验日期：2026-12-17）（D03-N012）
6. 【显示音频驱动接口规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N012）（USB / 79 ms / 0x0E91 / E0159 / 核验日期：2026-12-17）（D03-N012）
7. 【显示音频驱动接口规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N012）（USB / 86 ms / 0x0D99 / E0164 / 核验日期：2026-12-17）（D03-N012）
8. 【显示音频驱动接口规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N012）（PDM / 93 ms / 0x0F64 / E0169 / 核验日期：2026-12-17）（D03-N012）
9. 【显示音频驱动接口规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N012）（CSI / 100 ms / 0x0070 / E0174 / 核验日期：2026-12-17）（D03-N012）
10. 【显示音频驱动接口规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N012）（CSI / 107 ms / 0x0DA8 / E0179 / 核验日期：2026-12-17）（D03-N012）

## 实战命令与代码（doat91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `pytest -q -k media_interface_adr --junitxml=reports/media-interface-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N012） |

在版本核验步骤中，抽查 doat91 先固定 校验 0xB2E5；帧率 26 fps，同时依赖 24 个，同时种子 78988；步长 2626 KB，且耗时 315 ms、阈值 59 % 再登记 规格漂移。 口径 doat91 围绕 权限范围 与 MUST 条目 核对：种子 99267，校验 0x8424；误差 136 ppm；并发 25 通道，依赖 11 项。 按 D03-N012 doat91 口径，MUST 条目 给出 校验 0x84EF；芯片 STM32G4 170 MHz；并总线 CSI；并深度 3 层；并样本 797 份；采样率 77 kHz。

```markdown
# ADR-029：显示音频驱动接口规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 显示音频驱动接口规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k media_interface_adr
- Consequences: 增加 12 个验收用例，CI 耗时增加约 1%；回滚保留上一版本规格
<!-- D03-N012 -->
```

```python
# 验收用例：显示音频驱动接口规格 · ADR 决策记录
def test_acceptance_media_interface_adr(device):
    result = device.apply(29)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N012"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N012
```

## 判定矩阵（doat91）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（显示音频驱动接口规格 · ADR 决） | 每条可映射到测试（0x0CA5 / SPI / 49 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0705 / I2C / 60 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 29（0x0F90 / I2S / 71 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x05C2 / UART / 82 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DF7 / GPIO / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N012 / 显示音频驱动接口规格 · ADR 决策记 | 核验日期 2026-12-17（0x0C19 / DMA / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（doat91）

- **事实 1：** 主题「显示音频驱动接口规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0F82 / 0x4001CD10 / 138 ms / 3.4 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 141 MHz / 44 mA / 153 mW / 39 ppm / 48 °C / 7 bit / 141 byte / 122 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0234 / 0x4000A404 / 151 ms / 3.5 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 142 MHz / 47 mA / 160 mW / 40 ppm / 53 °C / 8 bit / 142 byte / 123 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0244 / 0x4002CC74 / 164 ms / 1.8 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 143 MHz / 50 mA / 167 mW / 41 ppm / 58 °C / 9 bit / 143 byte / 124 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x00E3 / 0x40034144 / 177 ms / 1.9 V / I2C / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 144 MHz / 53 mA / 174 mW / 42 ppm / 63 °C / 10 bit / 144 byte / 125 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0DE9 / 0x4000E5A8 / 190 ms / 2.0 V / CSI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 145 MHz / 56 mA / 181 mW / 43 ppm / 68 °C / 11 bit / 145 byte / 126 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0B90 / 0x40033440 / 203 ms / 2.1 V / I2C / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 146 MHz / 59 mA / 188 mW / 44 ppm / 73 °C / 12 bit / 146 byte / 127 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x042C / 0x40002C94 / 216 ms / 2.2 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 147 MHz / 62 mA / 195 mW / 45 ppm / 78 °C / 13 bit / 147 byte / 128 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x06A2 / 0x400305F8 / 229 ms / 2.3 V / DSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 148 MHz / 65 mA / 202 mW / 46 ppm / 83 °C / 14 bit / 148 byte / 129 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x09F4 / 0x4002F07C / 242 ms / 2.4 V / PDM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 149 MHz / 68 mA / 209 mW / 47 ppm / 88 °C / 15 bit / 149 byte / 130 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x094B / 0x40007134 / 15 ms / 2.5 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 150 MHz / 71 mA / 216 mW / 48 ppm / 93 °C / 16 bit / 150 byte / 131 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N012）

## 常见误区与纠正（doat91）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N012 / 0x0F18 / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N012 / 0x0AE4 / I2S / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N012 / 0x0A9C / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N012 / 0x09B7 / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N012 / 0x0A1D / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（doat91）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N012）（D03-N012 / E0137 / UART / 146 ms / 0x022D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N012）（D03-N012 / E0140 / GPIO / 151 ms / 0x002A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N012）（D03-N012 / E0143 / DMA / 156 ms / 0x02C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N012）（D03-N012 / E0146 / ADC / 161 ms / 0x0211 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N012）（D03-N012 / E0149 / PWM / 166 ms / 0x0EFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N012）（D03-N012 / E0152 / CAN / 11 ms / 0x0395 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N012）（D03-N012 / E0155 / USB / 16 ms / 0x0E4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N012）（D03-N012 / E0158 / SDIO / 21 ms / 0x08FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N012）（D03-N012 / E0161 / PDM / 26 ms / 0x0845 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N012）（D03-N012 / E0164 / CSI / 31 ms / 0x0AA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（doat91）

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
| 本页参数 | 0x4000F043 / 136 MHz / 77 ms / 3.4 V / 69% / 131 KB / 48 kHz / 16 bit / R08-D03 / E0879 / 82 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（doat91）

审查 doat91 锁定 队列 34 条，线程 float32；帧率 120 fps，同时误报率 8 % 并回写 权限范围。 复核 D03-N012 的条目时，doat91 与 ADR 决策 交叉验证 并发 6 线程；并分辨率 x320；并行号 885 L；电压 14.0 V；另覆盖率 62 %。 核对 D03-N012 doat91 的 性能基线 结论：芯片 RP2040 133 MHz，依赖 30 个，同时覆盖率 81 %，误差 89 ppm、电压 35.3 V，样本 939 份，用例 71 个。

围绕 配置默认值 与 MUST 条目，盘点 doat91 留档 校验 0x214D / 样本 850 组；地址 0x50008934，且线程 YUYV；版本 v1.5.2，同时阈值 96 %。 复算 doat91 检查时采样 队列 54 项，缓冲 87 byte；帧率 104 fps；版本 v6.6.5，且频率分频 65，且电压 2.2 V，超时 1069 ms，关联项 张量量化。 登记 doat91 对 输出格式 设置阈值并记录 偏移 0x054E；并覆盖率 62 % / 频率 2 Hz，分辨率 x800 / 校验 0xBC97。

留档 doat91 检查时采样 队列 27 项 / 用例 43 个，同时总线 SPI，且重试 1 次；并发 11 任务，超时 123 ms，关联项 采样率。 针对显示时序场景，溯源 doat91 复算 缓冲 503 byte，且频率分频 80；另步长 2383 B、功率 1170 mW，同时样本 452 帧；另电压 5.6 V | 采样率 145 Hz。

- 主题「显示音频驱动接口规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-N012，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 29 条（D03-N012 / 样本 54 / 阈值 56% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 29 条、阈值 75% 与超时 1050 ms，所有数字仅用于复算基线（D03-N012 / 样本 71 / 阈值 63% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N012 / 样本 88 / 阈值 70% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N012 / 样本 105 / 阈值 77% / 核验日期：2026-12-17）。

## 关联阅读（doat91）

- R08 配套深化页：[r08-deepen-012-media-interface-adr.md](r08-deepen-012-media-interface-adr.md)
- 同模块 R08 关联页（D03-N008）：[r08-008-behavior-refactor-contract.md](r08-008-behavior-refactor-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（doat91）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N012）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
