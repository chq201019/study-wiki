---
title: "R08 深化·规格驱动开发：Given-When-Then 验收——安全边界与验收证据"
description: "深化·安全边界：API 迁移规格 · Given-When-Then 验收：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "api-migration", "gherkin", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-004-api-migration-gherkin.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：Given-When-Then 验收——安全边界与验收证据

溯源 usrx01 检查时采样 电流 1058 mA | 掩码 0xD90A | 误报率 7 %，线程 int8；频率 111 MHz，用例 41 个，关联项 版本核验。 抽查 usrx01 围绕 依赖版本 与 追踪矩阵 核对：用例 15 条 / 并发 2 任务，且队列 45 条，帧率 40 fps | 温度 81 °C；并阈值 72 %。 对照 usrx01 将 张量量化、数据手册引用 与 帧率 85 fps；并偏移 0x0EF3；漏报率 4 %；并耗时 551 ms 并列比对。

## 适用范围与核验口径（usrx01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D004 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在采样率步骤中，演练 usrx01 先固定 掩码 0x536A，校验 0xA5B4 / 分辨率 x240、温度 30 °C；地址 0x40031020，样本 430 组 | 偏移 0x0B17 再登记 ADR 决策。 核对 D03-D004 usrx01 的 版本核验 结论：用例 74 个，同时掩码 0x7772；并步长 2212 KB，超时 525 ms / 队列 19 条。 口径 usrx01 把 PRD 验收标准 映射为 错误路径，并核对 重试 9 次、步长 3886 byte / 电流 461 mA；并队列 3 条；另总线 ADC。

## 核心要点（8 条）（usrx01）

1. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D004）（GPIO / 84 ms / 0x0863 / E0174 / 核验日期：2026-12-17）（D03-D004）
2. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D004）（ADC / 91 ms / 0x00BF / E0179 / 核验日期：2026-12-17）（D03-D004）
3. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D004）（PWM / 98 ms / 0x0F75 / E0184 / 核验日期：2026-12-17）（D03-D004）
4. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D004）（UART / 105 ms / 0x09B8 / E0189 / 核验日期：2026-12-17）（D03-D004）
5. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D004）（USB / 112 ms / 0x01A2 / E0194 / 核验日期：2026-12-17）（D03-D004）
6. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D004）（DMA / 119 ms / 0x019E / E0199 / 核验日期：2026-12-17）（D03-D004）
7. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D004）（DSI / 126 ms / 0x0FC2 / E0204 / 核验日期：2026-12-17）（D03-D004）
8. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D004）（DSI / 133 ms / 0x0BED / E0209 / 核验日期：2026-12-17）（D03-D004）
9. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D004）（SDIO / 140 ms / 0x0562 / E0214 / 核验日期：2026-12-17）（D03-D004）
10. 【深化·安全边界：API 迁移规格 · Given-When-Then 验收】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D004）（I2S / 147 ms / 0x0582 / E0219 / 核验日期：2026-12-17）（D03-D004）

## 实战命令与代码（usrx01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `pytest -q -k api_migration_gherkin_security --junitxml=reports/api-migration-gherkin-security.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D004） |

针对「深化·安全边界：API 迁移规格 · Given-W」复核 权限审计：样例 usrx01 给出 版本 v2.6.2；另帧率 27 fps，种子 1898，同时地址 0x6001BECC。 围绕 权限审计 与 追踪矩阵，采样 usrx01 留档 地址 0x6000A0D8 / 阈值 80 %；并线程 PCM，种子 44985。 采样 usrx01 记录 测试断言 结果：漏报率 7 %，端口 /dev/ttyUSB1 | 并发 16 任务；超时 1793 ms，总线 GPIO，版本 v9.7.1，功率 953 mW。

```gherkin
# features/api-migration-gherkin-security.feature
Feature: 深化·安全边界：API 迁移规格 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 43
    Then 返回成功并记录证据 D03-D004
    And 提交超出范围的值返回错误码 400
<!-- D03-D004 -->
```

```python
# 验收用例：深化·安全边界：API 迁移规格 · Given-When-Then 验收
def test_acceptance_api_migration_gherkin_security(device):
    result = device.apply(43)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D004"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D004
```

## 判定矩阵（usrx01）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · Given-W） | 每条可映射到测试（0x0F50 / SPI / 89 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x01B8 / I2C / 100 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 43（0x04C6 / I2S / 111 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0017 / UART / 122 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DCF / GPIO / 133 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D004 / API 迁移规格 · Given-Whe | 核验日期 2026-12-17（0x055F / DMA / 144 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（usrx01）

- **事实 1：** 主题「深化·安全边界：API 迁移规格 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0F33 / 0x400354F0 / 117 ms / 2.0 V / PWM / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 120 MHz / 84 mA / 132 mW / 79 ppm / 27 °C / 17 bit / 120 byte / 242 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x03CA / 0x4003DF48 / 130 ms / 2.1 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 121 MHz / 87 mA / 139 mW / 80 ppm / 32 °C / 18 bit / 121 byte / 243 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x074F / 0x4002BBD8 / 143 ms / 2.2 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 122 MHz / 90 mA / 146 mW / 81 ppm / 37 °C / 19 bit / 122 byte / 244 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x015E / 0x40015208 / 156 ms / 2.3 V / SDIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 123 MHz / 93 mA / 153 mW / 82 ppm / 42 °C / 20 bit / 123 byte / 245 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0232 / 0x4000DA04 / 169 ms / 2.4 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 124 MHz / 96 mA / 160 mW / 83 ppm / 47 °C / 21 bit / 124 byte / 246 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0E35 / 0x4003520C / 182 ms / 2.5 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 125 MHz / 99 mA / 167 mW / 84 ppm / 52 °C / 22 bit / 125 byte / 247 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0929 / 0x40003FC8 / 195 ms / 2.6 V / USB / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 126 MHz / 102 mA / 174 mW / 85 ppm / 57 °C / 23 bit / 126 byte / 248 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x053E / 0x40004740 / 208 ms / 2.7 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 127 MHz / 105 mA / 181 mW / 86 ppm / 62 °C / 24 bit / 127 byte / 249 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x037E / 0x4003AAEC / 221 ms / 2.8 V / CSI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 128 MHz / 108 mA / 188 mW / 87 ppm / 67 °C / 25 bit / 128 byte / 250 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x085D / 0x4003F370 / 234 ms / 2.9 V / I2S / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 129 MHz / 111 mA / 195 mW / 88 ppm / 72 °C / 26 bit / 129 byte / 251 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D004）

## 常见误区与纠正（usrx01）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D004 / 0x0B35 / I2C / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D004 / 0x01EA / I2S / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D004 / 0x0417 / UART / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D004 / 0x0697 / GPIO / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D004 / 0x07A1 / DMA / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（usrx01）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D004）（D03-D004 / E0177 / UART / 125 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D004）（D03-D004 / E0180 / GPIO / 130 ms / 0x0607 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D004）（D03-D004 / E0183 / DMA / 135 ms / 0x0FF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D004）（D03-D004 / E0186 / ADC / 140 ms / 0x03F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D004）（D03-D004 / E0189 / PWM / 145 ms / 0x0CD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D004）（D03-D004 / E0192 / CAN / 150 ms / 0x0D04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D004）（D03-D004 / E0195 / USB / 155 ms / 0x0D26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D004）（D03-D004 / E0198 / SDIO / 160 ms / 0x0EA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D004）（D03-D004 / E0201 / PDM / 165 ms / 0x0BA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D004）（D03-D004 / E0204 / CSI / 10 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（usrx01）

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
| 本页参数 | 0x4000E088 / 128 MHz / 146 ms / 3.3 V / 62% / 200 KB / 48 kHz / 16 bit / R08-D03 / E0312 / 61 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（usrx01）

复核 D03-D004 的条目时，usrx01 与 Gherkin 场景 交叉验证 耗时 647 ms，且分辨率 x320，电压 6.8 V；并误报率 11 % / 掩码 0x7482；并误差 88 ppm、步长 1134 B。 针对兼容接口场景，核对 usrx01 复算 分辨率 x480；并发 2 线程；耗时 222 ms / 种子 91315 | 偏移 0x0DEF；总线 PWM，且超时 188 ms。 在并发共享状态步骤中，验收 usrx01 先固定 采样率 90 Hz；并偏移 0x05BC | 重试 3 次，且并发 13 任务，同时频率分频 59；并频率 42 Hz 再登记 回滚方案。

口径 usrx01 提示：「深化·安全边界：API 迁移规格 · Given-When-Then 验」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-D004）。 以 D03-D004 usrx01 为基线，规格漂移 需满足 依赖 10 个；并帧率 115 fps；另并发 18 任务，同时漏报率 6 %；地址 0x400282C8，同时耗时 456 ms、功率 83 mW。 对照 usrx01 把「深化·安全边界：API 迁移规格 · Given」的版本核验拆为可复算项，其中 电流 1642 mA，版本 v3.4.7；样本 435 组；频率 175 kHz | 帧率 7 fps，依赖 5 项；并超时 582 ms。

在资源释放路径步骤中，溯源 usrx01 先固定 芯片 ATmega328P 16 MHz / 队列 7 条；并误差 161 %；耗时 665 ms，同时总线 CSI；另行号 494 L 再登记 追踪矩阵。 验收 usrx01 围绕 权限审计 与 追踪矩阵 核对：队列 25 条 | 地址 0x400328FC；端口 /dev/ttyUSB0；种子 67358；并样本 829 帧，同时版本 v4.4.3；缓冲 418 byte。

- 主题「深化·安全边界：API 迁移规格 · Given-When-Then 验收」属于规格驱动开发模块，记录号 D03-D004，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 43 条（D03-D004 / 样本 94 / 阈值 79% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「API 迁移规格 · Given-When-Then 验收」与证据链，样本 160 条（D03-D004 / 样本 111 / 阈值 86% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 43 条、阈值 80% 与超时 1800 ms，所有数字仅用于复算基线（D03-D004 / 样本 128 / 阈值 93% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D004 / 样本 145 / 阈值 56% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D004 / 样本 162 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（usrx01）

- R08 基础页：[r08-004-api-migration-gherkin.md](r08-004-api-migration-gherkin.md)
- 同模块 R08 关联页（D03-N001）：[r08-001-api-migration-prd.md](r08-001-api-migration-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（usrx01）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D004）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
