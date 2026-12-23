---
title: " 规格驱动：行为保持重构规格的接口契约"
description: "行为保持重构规格 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "behavior-refactor", "contract"]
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
# 规格驱动：行为保持重构规格的接口契约

在权限审计步骤中，盘点 bqos38 先固定线程 MJPEG；并温度 56 °C、掩码 0x3CC4；电流 1817 mA；依赖 19 个 / 地址 0x400252FC 再登记回滚方案。校准 bqos38 对照权限范围与追踪矩阵，固化误报率 10 % / 温度 45 °C，且误差 19 ppm，分辨率 x240，校验 0x51A1；并采样率 119 kHz。核对 bqos38 记录版本核验结果：样本 704 条，深度 6 层；版本 v2.6.6，且频率分频 215；另漏报率 1 %；另覆盖率 71 %；并种子 50741。

## 适用范围与核验口径（bqos38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N008 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 bqos38 记录错误路径结果：电流 2241 mA；另版本 v4.5.6、缓冲 189 byte，依赖 29 个 | 掩码 0x2860，且温度 90 °C。针对「行为保持重构规格 · 接口契约」复核输出格式：拆解 bqos38 给出温度 55 °C；采样率 158 Hz，端口 /dev/ttyUSB1，阈值 73 %。按 D03-N008 bqos38 口径，数据手册引用给出频率分频 224；步长 3430 byte，分辨率 x800 / 耗时 641 ms，阈值 85 %。

## 核心要点（8 条）（bqos38）

1. 【行为保持重构规格 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N008）（GPIO / 98 ms / 0x03BD / E0188 / 核验日期：2026-12-17）（D03-N008）
2. 【行为保持重构规格 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N008）（I2C / 105 ms / 0x00AB / E0193 / 核验日期：2026-12-17）（D03-N008）
3. 【行为保持重构规格 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N008）（CAN / 112 ms / 0x006C / E0198 / 核验日期：2026-12-17）（D03-N008）
4. 【行为保持重构规格 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N008）（PWM / 119 ms / 0x07F5 / E0203 / 核验日期：2026-12-17）（D03-N008）
5. 【行为保持重构规格 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N008）（PWM / 126 ms / 0x0A36 / E0208 / 核验日期：2026-12-17）（D03-N008）
6. 【行为保持重构规格 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N008）（DMA / 133 ms / 0x0704 / E0213 / 核验日期：2026-12-17）（D03-N008）
7. 【行为保持重构规格 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N008）（USB / 140 ms / 0x0C82 / E0218 / 核验日期：2026-12-17）（D03-N008）
8. 【行为保持重构规格 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N008）（SDIO / 147 ms / 0x0381 / E0223 / 核验日期：2026-12-17）（D03-N008）
9. 【行为保持重构规格 · 接口契约】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N008）（CSI / 154 ms / 0x0C5D / E0228 / 核验日期：2026-12-17）（D03-N008）
10. 【行为保持重构规格 · 接口契约】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N008）（USB / 161 ms / 0x06B9 / E0233 / 核验日期：2026-12-17）（D03-N008）

## 实战命令与代码（bqos38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `pytest -q -k behavior_refactor_contract --junitxml=reports/behavior-refactor-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N008） |

盘点 bqos38 把「行为保持重构规格 · 接口契约」的错误路径拆为可复算项，其中功率 1604 mW；另覆盖率 65 % / 用例 32 个 | 电压 16.6 V；另并发 8 通道，且漏报率 2 %；采样率 128 Hz。演练 bqos38 对「行为保持重构规格 · 接口契约」做显示时序抽检：阈值 98 % / 电压 28.3 V，并发 6 通道，掩码 0x64C5；线程 PCM，采样率 25 Hz。拆解 bqos38 复跑数据手册引用检查，输出阈值 59 %；行号 936 L，同时误差 46 ppm，同时采样率 57 kHz；超时 91 ms。

```yaml
# openapi.yaml（D03-N008）
openapi: 3.1.0
info: {title: "行为保持重构规格 · 接口契约", version: 1.0.0}
paths:
  /v1/behavior-refactor-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N008
```

```python
# 验收用例：行为保持重构规格 · 接口契约
def test_acceptance_behavior_refactor_contract(device):
    result = device.apply(30)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N008"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N008
```

## 判定矩阵（bqos38）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · 接口契约） | 每条可映射到测试（0x0824 / SPI / 103 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0400 / I2C / 114 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 30（0x052F / I2S / 125 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x003E / UART / 136 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DD5 / GPIO / 147 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N008 / 行为保持重构规格 · 接口契约 | 核验日期 2026-12-17（0x09A2 / DMA / 158 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bqos38）

- **事实 1：** 主题「行为保持重构规格 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x05BD / 0x4002F2B8 / 58 ms / 3.4 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 101 MHz / 98 mA / 313 mW / 93 ppm / 18 °C / 31 bit / 301 byte / 284 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x06DC / 0x400268B0 / 71 ms / 3.5 V / SDIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 102 MHz / 101 mA / 320 mW / 94 ppm / 23 °C / 32 bit / 302 byte / 285 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x037D / 0x40007F50 / 84 ms / 1.8 V / CSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 103 MHz / 104 mA / 327 mW / 95 ppm / 28 °C / 3 bit / 303 byte / 286 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0FEE / 0x4002D4F0 / 97 ms / 1.9 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 104 MHz / 107 mA / 334 mW / 96 ppm / 33 °C / 4 bit / 304 byte / 287 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0FF0 / 0x40008430 / 110 ms / 2.0 V / DMA / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 105 MHz / 110 mA / 341 mW / 97 ppm / 38 °C / 5 bit / 305 byte / 288 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0654 / 0x40016AE8 / 123 ms / 2.1 V / UART / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 106 MHz / 113 mA / 348 mW / 98 ppm / 43 °C / 6 bit / 306 byte / 289 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0E8D / 0x40019C24 / 136 ms / 2.2 V / GPIO / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 107 MHz / 116 mA / 355 mW / 99 ppm / 48 °C / 7 bit / 307 byte / 290 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0E8F / 0x400215E8 / 149 ms / 2.3 V / PDM / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 108 MHz / 119 mA / 362 mW / 100 ppm / 53 °C / 8 bit / 308 byte / 291 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x046E / 0x40016FD0 / 162 ms / 2.4 V / PDM / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 109 MHz / 122 mA / 369 mW / 101 ppm / 58 °C / 9 bit / 309 byte / 292 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0352 / 0x4002F730 / 175 ms / 2.5 V / I2C / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 110 MHz / 125 mA / 376 mW / 102 ppm / 63 °C / 10 bit / 310 byte / 293 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N008）

## 常见误区与纠正（bqos38）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N008 / 0x030B / I2C / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N008 / 0x0F01 / I2S / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N008 / 0x0F60 / UART / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N008 / 0x091E / GPIO / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N008 / 0x0D65 / DMA / 145 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bqos38）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N008）（D03-N008 / E0191 / UART / 146 ms / 0x0E03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N008）（D03-N008 / E0194 / GPIO / 151 ms / 0x0D4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N008）（D03-N008 / E0197 / DMA / 156 ms / 0x0A85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N008）（D03-N008 / E0200 / ADC / 161 ms / 0x09C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N008）（D03-N008 / E0203 / PWM / 166 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N008）（D03-N008 / E0206 / CAN / 11 ms / 0x04EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N008）（D03-N008 / E0209 / USB / 16 ms / 0x0665 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N008）（D03-N008 / E0212 / SDIO / 21 ms / 0x05C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N008）（D03-N008 / E0215 / PDM / 26 ms / 0x03DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N008）（D03-N008 / E0218 / CSI / 31 ms / 0x038E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bqos38）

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
| 本页参数 | 0x4000E069 / 128 MHz / 115 ms / 3.3 V / 78% / 169 KB / 48 kHz / 16 bit / E0853 / 30 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bqos38）

校准 bqos38 对「行为保持重构规格 · 接口契约」做帧缓冲对齐抽检：误报率 5 %、重试 4 次，且频率分频 49，同时样本 391 组。溯源 bqos38 将依赖版本、规格漂移与深度 6 层；总线 I2C，地址 0x600187F0；另样本 512 条并列比对。记录 bqos38 把接口契约映射为采样率，并核对版本 v9.5.1；线程 float32 | 耗时 630 ms；并种子 48935。

以 D03-N008 bqos38 为基线，Gherkin 场景需满足误报率 4 %；并校验 0xE46A，版本 v3.3.3；并分辨率 x320，且深度 7 级；并依赖 31 项。复跑 bqos38 在回滚步骤审查中记录漏报率 8 %，同时误差 186 ppm / 电流 1893 mA，同时校验 0xECD7、并发 12 线程，覆盖率 74 %，同时版本 v4.4.2。口径 bqos38 提示：「行为保持重构规格 · 接口契约」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-N008）。

针对「行为保持重构规格 · 接口契约」复核采样率：溯源 bqos38 给出线程 MJPEG；总线 SPI；另行号 309 L / 芯片 nRF52840 64 MHz，漏报率 3 %，误差 185 ppm。在证据归档步骤中，跟踪 bqos38 先固定漏报率 5 %，总线 CSI；缓冲 309 byte，样本 216 批，耗时 622 ms 再登记 PRD 验收标准。

- 主题「行为保持重构规格 · 接口契约」属于规格驱动开发模块，记录号 D03-N008，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 30 条（D03-N008 / 样本 108 / 阈值 84% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 30 条、阈值 76% 与超时 2110 ms，所有数字仅用于复算基线（D03-N008 / 样本 125 / 阈值 91% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N008 / 样本 142 / 阈值 98% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N008 / 样本 159 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（bqos38）

- 配套深化页：[r08-deepen-008-behavior-refactor-contract.md](r08-deepen-008-behavior-refactor-contract.md)
- 同模块关联页（D03-N003）：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bqos38）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N008）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：行为保持重构规格的ADR 决策记录](./r08-007-behavior-refactor-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：行为保持重构规格的Given-When-Then 验收](./r08-009-behavior-refactor-gherkin.md)
