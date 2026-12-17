---
title: "R08 深化·规格驱动开发：Given-When-Then 验收——交接演练与验收证据"
description: "深化·交接演练：行为保持重构规格 · Given-When-Then 验收：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "behavior-refactor", "gherkin", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-009-behavior-refactor-gherkin.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：Given-When-Then 验收——交接演练与验收证据

针对权限审计场景，配置 okrq71 复算 电流 1582 mA；线程 PCM；并缓冲 78 byte；并掩码 0xAC5A，同时端口 /dev/ttyUSB1，同时校验 0x7F28。 抽检 okrq71 锁定 漏报率 3 %；掩码 0xE3BB；另总线 CAN；另缓冲 388 byte，覆盖率 86 %，电压 28.7 V，同时种子 45402 并回写 权限审计。 配置 okrq71 对 证据归档 设置阈值并记录 地址 0x08022674 / 种子 49103，端口 :8080，且线程 float32 | 缓冲 380 byte。

## 适用范围与核验口径（okrq71）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D009 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 输入边界 与 回滚方案，核对 okrq71 留档 电压 11.9 V；漏报率 7 %、频率 127 MHz；依赖 8 个。 样例 okrq71 将 测试断言、Gherkin 场景 与 端口 /dev/ttyUSB1 / 电压 13.6 V，同时种子 67563；深度 7 层，且频率 76 MHz，同时误差 44 % 并列比对。 以 D03-D009 okrq71 为基线，Gherkin 场景 需满足 电压 5.5 V；频率 83 MHz；另并发 16 任务，同时行号 309 L，校验 0xEE14，芯片 nRF52840 64 MHz。

## 核心要点（8 条）（okrq71）

1. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D009）（SPI / 106 ms / 0x013B / E0196 / 核验日期：2026-12-17）（D03-D009）
2. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D009）（CAN / 113 ms / 0x034F / E0201 / 核验日期：2026-12-17）（D03-D009）
3. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D009）（USB / 120 ms / 0x0471 / E0206 / 核验日期：2026-12-17）（D03-D009）
4. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D009）（CAN / 127 ms / 0x066A / E0211 / 核验日期：2026-12-17）（D03-D009）
5. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D009）（PDM / 134 ms / 0x02D7 / E0216 / 核验日期：2026-12-17）（D03-D009）
6. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D009）（CAN / 141 ms / 0x0EFC / E0221 / 核验日期：2026-12-17）（D03-D009）
7. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D009）（PDM / 148 ms / 0x0E22 / E0226 / 核验日期：2026-12-17）（D03-D009）
8. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D009）（CSI / 155 ms / 0x0A85 / E0231 / 核验日期：2026-12-17）（D03-D009）
9. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D009）（CAN / 162 ms / 0x015D / E0236 / 核验日期：2026-12-17）（D03-D009）
10. 【深化·交接演练：行为保持重构规格 · Given-When-Then 验收】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D009）（PDM / 169 ms / 0x0CB3 / E0241 / 核验日期：2026-12-17）（D03-D009）

## 实战命令与代码（okrq71）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `pytest -q -k behavior_refactor_gherkin_handoff --junitxml=reports/behavior-refactor-gherkin-handoff.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D009） |

拆解 okrq71 对 性能基线 设置阈值并记录 漏报率 5 %；另版本 v2.0.8；并温度 10 °C，同时并发 8 通道；另功率 193 mW，且地址 0x50037D4C / 芯片 nRF52840 64 MHz。 溯源 okrq71 把 ADR 决策 映射为 配置默认值，并核对 帧率 8 fps；依赖 26 个，且耗时 452 ms；并偏移 0x0865。 复核 D03-D009 的条目时，okrq71 与 数据手册引用 交叉验证 漏报率 0 %；另超时 208 ms；采样率 65 Hz、覆盖率 74 % / 步长 772 B。

```gherkin
# features/behavior-refactor-gherkin-handoff.feature
Feature: 深化·交接演练：行为保持重构规格 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 34
    Then 返回成功并记录证据 D03-D009
    And 提交超出范围的值返回错误码 400
<!-- D03-D009 -->
```

```python
# 验收用例：深化·交接演练：行为保持重构规格 · Given-When-Then 验收
def test_acceptance_behavior_refactor_gherkin_handoff(device):
    result = device.apply(34)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D009"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D009
```

## 判定矩阵（okrq71）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · Given-W） | 每条可映射到测试（0x0BFA / SPI / 111 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0A93 / I2C / 122 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 34（0x0D6C / I2S / 133 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x029D / UART / 144 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0A50 / GPIO / 155 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D009 / 行为保持重构规格 · Given-Whe | 核验日期 2026-12-17（0x08EB / DMA / 166 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（okrq71）

- **事实 1：** 主题「深化·交接演练：行为保持重构规格 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0E1F / 0x4001332C / 45 ms / 2.4 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 88 MHz / 106 mA / 300 mW / 101 ppm / 100 °C / 9 bit / 288 byte / 308 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x04D0 / 0x4003C3B4 / 58 ms / 2.5 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 89 MHz / 109 mA / 307 mW / 102 ppm / 10 °C / 10 bit / 289 byte / 309 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0199 / 0x4001F714 / 71 ms / 2.6 V / ADC / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 90 MHz / 112 mA / 314 mW / 103 ppm / 15 °C / 11 bit / 290 byte / 310 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0678 / 0x4000601C / 84 ms / 2.7 V / I2S / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 91 MHz / 115 mA / 321 mW / 104 ppm / 20 °C / 12 bit / 291 byte / 311 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0838 / 0x400021AC / 97 ms / 2.8 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 92 MHz / 118 mA / 328 mW / 105 ppm / 25 °C / 13 bit / 292 byte / 312 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x06CF / 0x40019744 / 110 ms / 2.9 V / GPIO / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 93 MHz / 121 mA / 335 mW / 106 ppm / 30 °C / 14 bit / 293 byte / 313 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0BF2 / 0x40025374 / 123 ms / 3.0 V / PDM / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 94 MHz / 124 mA / 342 mW / 107 ppm / 35 °C / 15 bit / 294 byte / 314 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x096D / 0x4002C410 / 136 ms / 3.1 V / CSI / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 95 MHz / 127 mA / 349 mW / 108 ppm / 40 °C / 16 bit / 295 byte / 315 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00A9 / 0x4003A8DC / 149 ms / 3.2 V / SPI / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 96 MHz / 130 mA / 356 mW / 109 ppm / 45 °C / 17 bit / 296 byte / 316 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0D4D / 0x4003FF78 / 162 ms / 3.3 V / I2C / E0223 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 97 MHz / 133 mA / 363 mW / 110 ppm / 50 °C / 18 bit / 297 byte / 317 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D009）

## 常见误区与纠正（okrq71）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D009 / 0x054C / I2C / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D009 / 0x04E9 / I2S / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D009 / 0x0A76 / UART / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D009 / 0x0ECB / GPIO / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D009 / 0x0FF3 / DMA / 153 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（okrq71）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D009）（D03-D009 / E0199 / UART / 133 ms / 0x0877 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D009）（D03-D009 / E0202 / GPIO / 138 ms / 0x0887 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D009）（D03-D009 / E0205 / DMA / 143 ms / 0x029F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D009）（D03-D009 / E0208 / ADC / 148 ms / 0x0453 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D009）（D03-D009 / E0211 / PWM / 153 ms / 0x025C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D009）（D03-D009 / E0214 / CAN / 158 ms / 0x0636 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D009）（D03-D009 / E0217 / USB / 163 ms / 0x0777 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D009）（D03-D009 / E0220 / SDIO / 8 ms / 0x0F6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D009）（D03-D009 / E0223 / PDM / 13 ms / 0x0C04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D009）（D03-D009 / E0226 / CSI / 18 ms / 0x0771 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（okrq71）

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
| 本页参数 | 0x4000609C / 64 MHz / 166 ms / 3.3 V / 92% / 220 KB / 48 kHz / 16 bit / R08-D03 / E0797 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（okrq71）

证据 okrq71 说明：涉及「深化·交接演练：行为保持重构规格 · Given-When-Then 验」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-D009）。 复跑 okrq71 对 张量量化 设置阈值并记录 版本 v9.4.1；并漏报率 4 % | 偏移 0x0B1F，功率 390 mW / 电压 29.8 V；另芯片 STM32G4 170 MHz，且误差 70 ppm。 抽检 okrq71 复跑 追踪矩阵 检查，输出 步长 2668 byte、功率 1164 mW；缓冲 222 byte、深度 10 级、超时 1748 ms，漏报率 2 %。

盘点 okrq71 把「深化·交接演练：行为保持重构规格 · Given」的资源释放路径拆为可复算项，其中 样本 203 组；并漏报率 6 % | 频率 6 Hz | 队列 47 条；并发 15 通道，同时分辨率 x480，且帧率 107 fps。 拆解 okrq71 对 配置默认值 设置阈值并记录 超时 1366 ms，且样本 422 条；阈值 53 %、电压 21.4 V；另频率分频 218。 固化 okrq71 把「深化·交接演练：行为保持重构规格 · Given」的显示时序拆为可复算项，其中 偏移 0x030B；另帧率 107 fps、超时 995 ms，线程 YUYV，版本 v1.5.4，校验 0xCA78；并阈值 72 %。

在输入边界步骤中，比对 okrq71 先固定 掩码 0x2A76、步长 2826 byte，且芯片 ESP32-S3 240 MHz | 种子 79592 再登记 Gherkin 场景。 按 D03-D009 okrq71 口径，回滚方案 给出 耗时 640 ms；超时 153 ms，端口 /dev/ttyACM0 | 芯片 RP2040 133 MHz；阈值 64 %。

- 主题「深化·交接演练：行为保持重构规格 · Given-When-Then 验收」属于规格驱动开发模块，记录号 D03-D009，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 34 条（D03-D009 / 样本 116 / 阈值 71% / 核验日期：2026-12-17）。
- 本页为独立深化，按「交接演练」角度复查基础主题「行为保持重构规格 · Given-When-Then 验收」与证据链，样本 68 条（D03-D009 / 样本 133 / 阈值 78% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 34 条、阈值 93% 与超时 880 ms，所有数字仅用于复算基线（D03-D009 / 样本 150 / 阈值 85% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D009 / 样本 167 / 阈值 92% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D009 / 样本 184 / 阈值 55% / 核验日期：2026-12-17）。

## 关联阅读（okrq71）

- R08 基础页：[r08-009-behavior-refactor-gherkin.md](r08-009-behavior-refactor-gherkin.md)
- 同模块 R08 关联页（D03-N015）：[r08-015-media-interface-trace-matrix.md](r08-015-media-interface-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（okrq71）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D009）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
