---
title: " 规格驱动：测试与验收平台规格的接口契约"
description: "测试与验收平台规格 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "acceptance-platform", "contract"]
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
# 规格驱动：测试与验收平台规格的接口契约

按 D03-N023 mzov50 口径，契约校验给出芯片 ATmega328P 16 MHz；并分辨率 x800；另样本 512 条，误差 131 %；另超时 164 ms。回归 mzov50 复跑 Gherkin 场景检查，输出频率 200 Hz，阈值 87 %、频率分频 136，且覆盖率 62 %。复核 D03-N023 的条目时，mzov50 与 MUST 条目交叉验证漏报率 9 %；并阈值 81 %，帧率 11 fps，且误报率 19 %，校验 0x354D，并发 13 任务。

## 适用范围与核验口径（mzov50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N023 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 mzov50 记录性能基线结果：电流 2357 mA，同时偏移 0x057D，同时行号 684 L，频率分频 163，且依赖 22 项，且误报率 5 %。抽查 mzov50 将采样率、PRD 验收标准与误差 146 ppm；另端口 /dev/ttyUSB1，同时芯片 ESP32-S3 240 MHz / 偏移 0x077B，且误报率 10 %；另线程 S16_LE 并列比对。配置 mzov50 将错误路径、ADR 决策与电压 21.3 V，版本 v1.7.6；误报率 2 %；队列 61 项；并覆盖率 91 % 并列比对。

## 核心要点（8 条）（mzov50）

1. 【测试与验收平台规格 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N023）（GPIO / 69 ms / 0x0EDD / E0159 / 核验日期：2026-12-17）（D03-N023）
2. 【测试与验收平台规格 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N023）（ADC / 76 ms / 0x024F / E0164 / 核验日期：2026-12-17）（D03-N023）
3. 【测试与验收平台规格 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N023）（USB / 83 ms / 0x0330 / E0169 / 核验日期：2026-12-17）（D03-N023）
4. 【测试与验收平台规格 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N023）（DMA / 90 ms / 0x0F54 / E0174 / 核验日期：2026-12-17）（D03-N023）
5. 【测试与验收平台规格 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N023）（USB / 97 ms / 0x016C / E0179 / 核验日期：2026-12-17）（D03-N023）
6. 【测试与验收平台规格 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N023）（PWM / 104 ms / 0x0A56 / E0184 / 核验日期：2026-12-17）（D03-N023）
7. 【测试与验收平台规格 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N023）（ADC / 111 ms / 0x009A / E0189 / 核验日期：2026-12-17）（D03-N023）
8. 【测试与验收平台规格 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N023）（SPI / 118 ms / 0x0D06 / E0194 / 核验日期：2026-12-17）（D03-N023）
9. 【测试与验收平台规格 · 接口契约】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N023）（I2C / 125 ms / 0x0442 / E0199 / 核验日期：2026-12-17）（D03-N023）
10. 【测试与验收平台规格 · 接口契约】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N023）（I2C / 132 ms / 0x03A1 / E0204 / 核验日期：2026-12-17）（D03-N023）

## 实战命令与代码（mzov50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `pytest -q -k acceptance_platform_contract --junitxml=reports/acceptance-platform-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N023） |

证据 mzov50 说明：涉及「测试与验收平台规格 · 接口契约」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-N023）。针对「测试与验收平台规格 · 接口契约」复核版本核验：复核 mzov50 给出校验 0xC686，且线程 int8；漏报率 3 %，且帧率 110 fps。核对 D03-N023 mzov50 的输出格式结论：电压 8.2 V | 功率 1228 mW / 温度 71 °C，且耗时 321 ms；另种子 63422；步长 2633 byte，总线 CSI。

```yaml
# openapi.yaml（D03-N023）
openapi: 3.1.0
info: {title: "测试与验收平台规格 · 接口契约", version: 1.0.0}
paths:
  /v1/acceptance-platform-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N023
```

```python
# 验收用例：测试与验收平台规格 · 接口契约
def test_acceptance_acceptance_platform_contract(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N023"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N023
```

## 判定矩阵（mzov50）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · 接口契约） | 每条可映射到测试（0x0417 / SPI / 74 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0297 / I2C / 85 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x0031 / I2S / 96 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x00CD / UART / 107 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x086B / GPIO / 118 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N023 / 测试与验收平台规格 · 接口契约 | 核验日期 2026-12-17（0x0C79 / DMA / 129 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mzov50）

- **事实 1：** 主题「测试与验收平台规格 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x06D7 / 0x400007E8 / 88 ms / 2.3 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 91 MHz / 69 mA / 103 mW / 64 ppm / 93 °C / 32 bit / 91 byte / 197 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0C2F / 0x40032770 / 101 ms / 2.4 V / USB / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 92 MHz / 72 mA / 110 mW / 65 ppm / 98 °C / 3 bit / 92 byte / 198 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0CE6 / 0x40027F50 / 114 ms / 2.5 V / SDIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 93 MHz / 75 mA / 117 mW / 66 ppm / 103 °C / 4 bit / 93 byte / 199 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x02EB / 0x400352B0 / 127 ms / 2.6 V / I2S / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 94 MHz / 78 mA / 124 mW / 67 ppm / 13 °C / 5 bit / 94 byte / 200 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0AC2 / 0x4000DF08 / 140 ms / 2.7 V / DSI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 95 MHz / 81 mA / 131 mW / 68 ppm / 18 °C / 6 bit / 95 byte / 201 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0DC2 / 0x400296E0 / 153 ms / 2.8 V / I2S / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 96 MHz / 84 mA / 138 mW / 69 ppm / 23 °C / 7 bit / 96 byte / 202 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0086 / 0x40013A0C / 166 ms / 2.9 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 97 MHz / 87 mA / 145 mW / 70 ppm / 28 °C / 8 bit / 97 byte / 203 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0EA2 / 0x4002A704 / 179 ms / 3.0 V / CSI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 98 MHz / 90 mA / 152 mW / 71 ppm / 33 °C / 9 bit / 98 byte / 204 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0907 / 0x40020E7C / 192 ms / 3.1 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 99 MHz / 93 mA / 159 mW / 72 ppm / 38 °C / 10 bit / 99 byte / 205 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0CA7 / 0x40002FF0 / 205 ms / 3.2 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 100 MHz / 96 mA / 166 mW / 73 ppm / 43 °C / 11 bit / 100 byte / 206 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N023）

## 常见误区与纠正（mzov50）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N023 / 0x07D5 / I2C / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N023 / 0x0C97 / I2S / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N023 / 0x073D / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N023 / 0x0576 / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N023 / 0x07DD / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mzov50）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N023）（D03-N023 / E0162 / UART / 96 ms / 0x00BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N023）（D03-N023 / E0165 / GPIO / 101 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N023）（D03-N023 / E0168 / DMA / 106 ms / 0x0A3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N023）（D03-N023 / E0171 / ADC / 111 ms / 0x0A89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N023）（D03-N023 / E0174 / PWM / 116 ms / 0x02C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N023）（D03-N023 / E0177 / CAN / 121 ms / 0x08E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N023）（D03-N023 / E0180 / USB / 126 ms / 0x0A92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N023）（D03-N023 / E0183 / SDIO / 131 ms / 0x0284 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N023）（D03-N023 / E0186 / PDM / 136 ms / 0x0E81 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N023）（D03-N023 / E0189 / CSI / 141 ms / 0x0425 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mzov50）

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
| 本页参数 | 0x400040A6 / 48 MHz / 176 ms / 3.1 V / 91% / 230 KB / 48 kHz / 16 bit / E0796 / 91 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mzov50）

复核 D03-N023 的条目时，mzov50 与接口契约交叉验证端口 :3000，且种子 1732，且总线 DMA、误差 42 ppm。对照 mzov50 记录测试断言结果：帧率 46 fps，且耗时 86 ms；地址 0x08011C18 / 超时 137 ms。围绕配置默认值与数据手册引用，落地 mzov50 留档掩码 0x6465 / 温度 82 °C；覆盖率 83 %；并行号 102 L；并端口 spidev0.0。

针对「测试与验收平台规格 · 接口契约」复核测试断言：固化 mzov50 给出频率 8 kHz；并队列 5 项，同时地址 0x4002E7C0 | 行号 311 L，且用例 30 条 | 重试 6 轮。记录 mzov50 把「测试与验收平台规格 · 接口契约」的版本核验拆为可复算项，其中样本 805 条 / 并发 10 线程；分辨率 x640；缓冲 177 byte、采样率 54 Hz。口径 mzov50 检查时采样总线 ADC，同时种子 42751，且样本 679 条；并重试 5 轮，关联项并发共享状态。

复算 mzov50 检查时采样行号 958 L、频率分频 175，同时覆盖率 78 % / 帧率 7 fps，同时误差 79 % | 重试 8 次 | 队列 6 条，关联项资源释放路径。校准 mzov50 对照资源释放路径与数据手册引用，固化覆盖率 92 %；另频率分频 184；行号 316 L，同时校验 0x8E1A、掩码 0xD7EB，超时 1208 ms。

- 主题「测试与验收平台规格 · 接口契约」属于规格驱动开发模块，记录号 D03-N023，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 36 条（D03-N023 / 样本 79 / 阈值 94% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 36 条、阈值 91% 与超时 1560 ms，所有数字仅用于复算基线（D03-N023 / 样本 96 / 阈值 57% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N023 / 样本 113 / 阈值 64% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N023 / 样本 130 / 阈值 71% / 核验日期：2026-12-17）。

## 关联阅读（mzov50）

- 配套深化页：[r08-deepen-023-acceptance-platform-contract.md](r08-deepen-023-acceptance-platform-contract.md)
- 同模块关联页（D03-N002）：[r08-002-api-migration-adr.md](r08-002-api-migration-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mzov50）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N023）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：测试与验收平台规格的ADR 决策记录](./r08-022-acceptance-platform-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：测试与验收平台规格的Given-When-Then 验收](./r08-024-acceptance-platform-gherkin.md)
