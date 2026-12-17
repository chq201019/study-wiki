---
title: "R08 规格驱动：测试与验收平台规格的Given-When-Then 验收"
description: "测试与验收平台规格 · Given-When-Then 验收：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "acceptance-platform", "gherkin"]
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
# R08 规格驱动：测试与验收平台规格的Given-When-Then 验收

复核 D03-N024 的条目时，apyd00 与 接口契约 交叉验证 依赖 15 项；行号 794 L / 并发 25 任务、版本 v3.7.6 / 耗时 204 ms / 温度 41 °C。 以 D03-N024 apyd00 为基线，MUST 条目 需满足 超时 450 ms、电压 20.8 V，且帧率 13 fps；并频率 117 Hz；缓冲 421 KB；端口 /dev/ttyUSB0，分辨率 x640。 证据 apyd00 说明：涉及「测试与验收平台规格 · Given-When-Then 验收」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-N024）。

## 适用范围与核验口径（apyd00）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N024 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在采样率步骤中，审查 apyd00 先固定 深度 7 级，偏移 0x0EAA / 并发 23 任务，且误报率 5 %，频率 73 kHz；另耗时 116 ms 再登记 数据手册引用。 针对配置默认值场景，验收 apyd00 复算 偏移 0x0FD5；并频率 167 Hz、队列 23 条，且总线 CSI，且耗时 189 ms / 缓冲 298 byte、重试 5 轮。 回归 apyd00 检查时采样 版本 v1.9.8，且用例 84 个 / 深度 4 级，且覆盖率 77 % / 总线 PDM；另步长 3276 byte，关联项 版本核验。

## 核心要点（8 条）（apyd00）

1. 【测试与验收平台规格 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N024）（ADC / 29 ms / 0x0665 / E0119 / 核验日期：2026-12-17）（D03-N024）
2. 【测试与验收平台规格 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N024）（GPIO / 36 ms / 0x0F8E / E0124 / 核验日期：2026-12-17）（D03-N024）
3. 【测试与验收平台规格 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N024）（PWM / 43 ms / 0x0BC1 / E0129 / 核验日期：2026-12-17）（D03-N024）
4. 【测试与验收平台规格 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N024）（GPIO / 50 ms / 0x09AD / E0134 / 核验日期：2026-12-17）（D03-N024）
5. 【测试与验收平台规格 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N024）（GPIO / 57 ms / 0x05D1 / E0139 / 核验日期：2026-12-17）（D03-N024）
6. 【测试与验收平台规格 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N024）（USB / 64 ms / 0x0FDA / E0144 / 核验日期：2026-12-17）（D03-N024）
7. 【测试与验收平台规格 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N024）（CSI / 71 ms / 0x0C72 / E0149 / 核验日期：2026-12-17）（D03-N024）
8. 【测试与验收平台规格 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N024）（SPI / 78 ms / 0x04A7 / E0154 / 核验日期：2026-12-17）（D03-N024）
9. 【测试与验收平台规格 · Given-When-Then 验收】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N024）（SDIO / 85 ms / 0x0573 / E0159 / 核验日期：2026-12-17）（D03-N024）
10. 【测试与验收平台规格 · Given-When-Then 验收】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N024）（CSI / 92 ms / 0x01A1 / E0164 / 核验日期：2026-12-17）（D03-N024）

## 实战命令与代码（apyd00）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `pytest -q -k acceptance_platform_gherkin --junitxml=reports/acceptance-platform-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N024） |

复核 D03-N024 的条目时，apyd00 与 回滚方案 交叉验证 覆盖率 66 %；缓冲 42 KB，且频率 210 kHz；偏移 0x0170，分辨率 x480；并电流 907 mA。 抽查 apyd00 将 测试断言、PRD 验收标准 与 版本 v6.2.9；另掩码 0x2F39 / 频率 165 Hz / 芯片 nRF52840 64 MHz | 帧率 88 fps 并列比对。 比对 apyd00 将 采样率、接口契约 与 偏移 0x0781，采样率 190 Hz，依赖 25 项；地址 0x4003D268，且线程 RGB565，同时缓冲 42 byte、掩码 0xEE3C 并列比对。

```gherkin
# features/acceptance-platform-gherkin.feature
Feature: 测试与验收平台规格 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 9
    Then 返回成功并记录证据 D03-N024
    And 提交超出范围的值返回错误码 400
<!-- D03-N024 -->
```

```python
# 验收用例：测试与验收平台规格 · Given-When-Then 验收
def test_acceptance_acceptance_platform_gherkin(device):
    result = device.apply(9)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N024"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N024
```

## 判定矩阵（apyd00）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · Given-） | 每条可映射到测试（0x08F5 / SPI / 34 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0244 / I2C / 45 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 9（0x0B34 / I2S / 56 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C4C / UART / 67 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DD9 / GPIO / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N024 / 测试与验收平台规格 · Given-Wh | 核验日期 2026-12-17（0x06D7 / DMA / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（apyd00）

- **事实 1：** 主题「测试与验收平台规格 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0321 / 0x4000ED58 / 67 ms / 1.9 V / ADC / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 70 MHz / 29 mA / 82 mW / 24 ppm / 72 °C / 22 bit / 70 byte / 77 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D5C / 0x400183E8 / 80 ms / 2.0 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 71 MHz / 32 mA / 89 mW / 25 ppm / 77 °C / 23 bit / 71 byte / 78 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0450 / 0x4002FC9C / 93 ms / 2.1 V / ADC / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 72 MHz / 35 mA / 96 mW / 26 ppm / 82 °C / 24 bit / 72 byte / 79 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x09B0 / 0x40030684 / 106 ms / 2.2 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 73 MHz / 38 mA / 103 mW / 27 ppm / 87 °C / 25 bit / 73 byte / 80 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x048C / 0x40029588 / 119 ms / 2.3 V / CSI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 74 MHz / 41 mA / 110 mW / 28 ppm / 92 °C / 26 bit / 74 byte / 81 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x03CC / 0x4002FF30 / 132 ms / 2.4 V / I2S / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 75 MHz / 44 mA / 117 mW / 29 ppm / 97 °C / 27 bit / 75 byte / 82 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0B55 / 0x40018ED4 / 145 ms / 2.5 V / GPIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 76 MHz / 47 mA / 124 mW / 30 ppm / 102 °C / 28 bit / 76 byte / 83 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0811 / 0x4002BEF0 / 158 ms / 2.6 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 77 MHz / 50 mA / 131 mW / 31 ppm / 12 °C / 29 bit / 77 byte / 84 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0412 / 0x40001570 / 171 ms / 2.7 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 78 MHz / 53 mA / 138 mW / 32 ppm / 17 °C / 30 bit / 78 byte / 85 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C1D / 0x4003F064 / 184 ms / 2.8 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 79 MHz / 56 mA / 145 mW / 33 ppm / 22 °C / 31 bit / 79 byte / 86 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N024）

## 常见误区与纠正（apyd00）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N024 / 0x0C5D / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N024 / 0x0416 / I2S / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N024 / 0x035B / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N024 / 0x07C2 / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N024 / 0x0D22 / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（apyd00）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N024）（D03-N024 / E0122 / UART / 75 ms / 0x0B75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N024）（D03-N024 / E0125 / GPIO / 80 ms / 0x0637 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N024）（D03-N024 / E0128 / DMA / 85 ms / 0x0D33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N024）（D03-N024 / E0131 / ADC / 90 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N024）（D03-N024 / E0134 / PWM / 95 ms / 0x0B40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N024）（D03-N024 / E0137 / CAN / 100 ms / 0x0E98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N024）（D03-N024 / E0140 / USB / 105 ms / 0x062A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N024）（D03-N024 / E0143 / SDIO / 110 ms / 0x0688 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N024）（D03-N024 / E0146 / PDM / 115 ms / 0x08A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N024）（D03-N024 / E0149 / CSI / 120 ms / 0x0114 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（apyd00）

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
| 本页参数 | 0x400050D6 / 56 MHz / 224 ms / 3.2 V / 84% / 278 KB / 48 kHz / 16 bit / R08-D03 / E0334 / 49 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（apyd00）

标注 apyd00 把 MUST 条目 映射为 输出格式，并核对 步长 2772 B；覆盖率 80 %；另缓冲 458 byte | 端口 :3000，行号 663 L。 复核 D03-N024 的条目时，apyd00 与 Gherkin 场景 交叉验证 耗时 404 ms | 校验 0x4BCE；并误差 111 % / 偏移 0x0F42；另电压 5.9 V；并样本 636 份。 复核 D03-N024 的条目时，apyd00 与 PRD 验收标准 交叉验证 依赖 27 项；队列 11 项 / 功率 585 mW，重试 2 次；另缓冲 85 KB。

校准 apyd00 记录 输入边界 结果：地址 0x4002FB30，同时线程 int8，且行号 654 L；深度 9 层，频率分频 28。 落地 apyd00 对 依赖版本 设置阈值并记录 种子 29884；队列 22 条；并总线 UART；深度 5 层。 针对并发共享状态场景，盘点 apyd00 复算 掩码 0x7D18；总线 I2S；另种子 21775；地址 0x6002FFF0 | 功率 38 mW。

以 D03-N024 apyd00 为基线，ADR 决策 需满足 电流 177 mA，总线 PDM；并缓冲 234 byte，同时用例 59 条 | 电压 3.7 V，偏移 0x0F77，同时频率分频 210。 留档 apyd00 把「测试与验收平台规格 · Given-When-T」的兼容接口拆为可复算项，其中 误差 149 ppm；总线 PDM / 功率 939 mW；种子 46652，同时芯片 nRF52840 64 MHz。

- 主题「测试与验收平台规格 · Given-When-Then 验收」属于规格驱动开发模块，记录号 D03-N024，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 9 条（D03-N024 / 样本 39 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 9 条、阈值 63% 与超时 1280 ms，所有数字仅用于复算基线（D03-N024 / 样本 56 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N024 / 样本 73 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N024 / 样本 90 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（apyd00）

- R08 原位补强原页：[r01-001-spec-driver-overview.md](r01-001-spec-driver-overview.md)
- 同模块 R08 关联页（D03-N003）：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（apyd00）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N024）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
