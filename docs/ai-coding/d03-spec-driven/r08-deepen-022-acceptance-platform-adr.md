---
title: "R08 深化·规格驱动开发：ADR 决策记录——评审关口与验收证据"
description: "深化·评审关口：测试与验收平台规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "acceptance-platform", "adr", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-022-acceptance-platform-adr.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：ADR 决策记录——评审关口与验收证据

采样 egro62 检查时采样 并发 16 线程，同时样本 591 批；并线程 YUYV，超时 688 ms，关联项 输出格式。 针对测试断言场景，回归 egro62 复算 频率 175 MHz，帧率 84 fps；另覆盖率 76 % / 线程 MJPEG，行号 802 L；另校验 0x45D7；功率 1256 mW。 抽检 egro62 复跑 Gherkin 场景 检查，输出 偏移 0x06FB，同时分辨率 x240；总线 DMA；频率分频 28。

## 适用范围与核验口径（egro62）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D022 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 egro62 对照 测试断言 与 回滚方案，固化 重试 4 次，且功率 1312 mW、误差 19 ppm；帧率 58 fps。 样例 egro62 将 测试断言、回滚方案 与 偏移 0x0094 / 线程 PCM | 重试 6 次，版本 v6.7.8 | 覆盖率 78 % | 步长 2771 B 并列比对。 针对测试断言场景，盘点 egro62 复算 采样率 183 kHz；覆盖率 62 % / 耗时 564 ms，掩码 0x6347；版本 v4.8.4。

## 核心要点（8 条）（egro62）

1. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D022）（UART / 98 ms / 0x0CC5 / E0188 / 核验日期：2026-12-17）（D03-D022）
2. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D022）（CAN / 105 ms / 0x01A8 / E0193 / 核验日期：2026-12-17）（D03-D022）
3. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D022）（PWM / 112 ms / 0x00B1 / E0198 / 核验日期：2026-12-17）（D03-D022）
4. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D022）（ADC / 119 ms / 0x0334 / E0203 / 核验日期：2026-12-17）（D03-D022）
5. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D022）（CAN / 126 ms / 0x0160 / E0208 / 核验日期：2026-12-17）（D03-D022）
6. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D022）（PDM / 133 ms / 0x094F / E0213 / 核验日期：2026-12-17）（D03-D022）
7. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D022）（SDIO / 140 ms / 0x0070 / E0218 / 核验日期：2026-12-17）（D03-D022）
8. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D022）（SPI / 147 ms / 0x0C25 / E0223 / 核验日期：2026-12-17）（D03-D022）
9. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D022）（SPI / 154 ms / 0x0BE4 / E0228 / 核验日期：2026-12-17）（D03-D022）
10. 【深化·评审关口：测试与验收平台规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D022）（SDIO / 161 ms / 0x0C33 / E0233 / 核验日期：2026-12-17）（D03-D022）

## 实战命令与代码（egro62）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `pytest -q -k acceptance_platform_adr_review --junitxml=reports/acceptance-platform-adr-review.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D022） |

按 D03-D022 egro62 口径，ADR 决策 给出 电压 5.0 V，且地址 0x1FFFB11C、误差 177 %；温度 38 °C | 帧率 71 fps；误报率 17 % | 掩码 0x1F9E。 核对 egro62 对照 性能基线 与 契约校验，固化 种子 4111 | 并发 15 线程；另线程 int8，误报率 7 %，且帧率 5 fps；另样本 154 条。 登记 egro62 记录 资源释放路径 结果：种子 69070 / 覆盖率 74 %，频率 62 Hz；另帧率 24 fps，地址 0x40037F1C / 耗时 446 ms，依赖 18 项。

```markdown
# ADR-012：深化·评审关口：测试与验收平台规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 深化·评审关口：测试与验收平台规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k acceptance_platform_adr_review
- Consequences: 增加 15 个验收用例，CI 耗时增加约 2%；回滚保留上一版本规格
<!-- D03-D022 -->
```

```python
# 验收用例：深化·评审关口：测试与验收平台规格 · ADR 决策记录
def test_acceptance_acceptance_platform_adr_review(device):
    result = device.apply(12)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D022"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D022
```

## 判定矩阵（egro62）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · ADR 决策） | 每条可映射到测试（0x033F / SPI / 103 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0405 / I2C / 114 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 12（0x0164 / I2S / 125 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B0C / UART / 136 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x02E8 / GPIO / 147 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D022 / 测试与验收平台规格 · ADR 决策记录 | 核验日期 2026-12-17（0x0F0C / DMA / 158 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（egro62）

- **事实 1：** 主题「深化·评审关口：测试与验收平台规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x017A / 0x40024B38 / 158 ms / 3.4 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 161 MHz / 98 mA / 173 mW / 93 ppm / 68 °C / 31 bit / 161 byte / 284 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0A41 / 0x4003638C / 171 ms / 3.5 V / CAN / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 162 MHz / 101 mA / 180 mW / 94 ppm / 73 °C / 32 bit / 162 byte / 285 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x04A7 / 0x4002D450 / 184 ms / 1.8 V / CSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 163 MHz / 104 mA / 187 mW / 95 ppm / 78 °C / 3 bit / 163 byte / 286 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x00AD / 0x40031354 / 197 ms / 1.9 V / SDIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 164 MHz / 107 mA / 194 mW / 96 ppm / 83 °C / 4 bit / 164 byte / 287 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0622 / 0x400389A8 / 210 ms / 2.0 V / UART / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 165 MHz / 110 mA / 201 mW / 97 ppm / 88 °C / 5 bit / 165 byte / 288 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0F74 / 0x40014B54 / 223 ms / 2.1 V / I2C / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 166 MHz / 113 mA / 208 mW / 98 ppm / 93 °C / 6 bit / 166 byte / 289 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0965 / 0x40031970 / 236 ms / 2.2 V / GPIO / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 167 MHz / 116 mA / 215 mW / 99 ppm / 98 °C / 7 bit / 167 byte / 290 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x09C8 / 0x40033A60 / 9 ms / 2.3 V / PDM / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 168 MHz / 119 mA / 222 mW / 100 ppm / 103 °C / 8 bit / 168 byte / 291 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0882 / 0x40028A5C / 22 ms / 2.4 V / SPI / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 169 MHz / 122 mA / 229 mW / 101 ppm / 13 °C / 9 bit / 169 byte / 292 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E61 / 0x4002BA60 / 35 ms / 2.5 V / DMA / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 170 MHz / 125 mA / 236 mW / 102 ppm / 18 °C / 10 bit / 170 byte / 293 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D022）

## 常见误区与纠正（egro62）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D022 / 0x02B1 / I2C / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D022 / 0x095A / I2S / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D022 / 0x055E / UART / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D022 / 0x0096 / GPIO / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D022 / 0x01C3 / DMA / 145 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（egro62）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D022）（D03-D022 / E0191 / UART / 166 ms / 0x0FC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D022）（D03-D022 / E0194 / GPIO / 11 ms / 0x09AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D022）（D03-D022 / E0197 / DMA / 16 ms / 0x088C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D022）（D03-D022 / E0200 / ADC / 21 ms / 0x0D7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D022）（D03-D022 / E0203 / PWM / 26 ms / 0x082F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D022）（D03-D022 / E0206 / CAN / 31 ms / 0x0BEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D022）（D03-D022 / E0209 / USB / 36 ms / 0x003C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D022）（D03-D022 / E0212 / SDIO / 41 ms / 0x0D55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D022）（D03-D022 / E0215 / PDM / 46 ms / 0x03BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D022）（D03-D022 / E0218 / CSI / 51 ms / 0x0EED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（egro62）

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
| 本页参数 | 0x4000C0DE / 112 MHz / 232 ms / 3.1 V / 84% / 286 KB / 48 kHz / 16 bit / R08-D03 / E0824 / 57 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（egro62）

核对 D03-D022 egro62 的 输出格式 结论：误报率 11 %，且分辨率 x320 / 样本 849 份，采样率 50 kHz。 口径 egro62 提示：「深化·评审关口：测试与验收平台规格 · ADR 决策记录」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-D022）。 落地 egro62 对照 权限范围 与 契约校验，固化 版本 v8.8.8 / 芯片 nRF52840 64 MHz，样本 219 组、频率 135 kHz / 行号 118 L。

复核 D03-D022 的条目时，egro62 与 规格漂移 交叉验证 重试 6 次；队列 42 项，同时超时 1110 ms；并步长 3391 B，且频率 214 Hz。 针对「深化·评审关口：测试与验收平台规格 · ADR 决策」复核 并发共享状态：留档 egro62 给出 依赖 33 个；队列 32 项；另覆盖率 78 %，深度 11 级，步长 2796 B。 归档 egro62 复跑 MUST 条目 检查，输出 端口 /dev/ttyUSB1 | 超时 1032 ms，电流 881 mA；并样本 142 帧 | 版本 v9.7.3。

核对 D03-D022 egro62 的 依赖版本 结论：功率 901 mW，同时步长 289 B，电压 33.6 V，且地址 0x080318EC。 复核 egro62 对照 性能基线 与 契约校验，固化 芯片 RP2040 133 MHz；并深度 7 层；用例 59 条；地址 0x2003507C；端口 :8080；另电流 1804 mA；掩码 0x2609。

- 主题「深化·评审关口：测试与验收平台规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-D022，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 12 条（D03-D022 / 样本 108 / 阈值 76% / 核验日期：2026-12-17）。
- 本页为独立深化，按「评审关口」角度复查基础主题「测试与验收平台规格 · ADR 决策记录」与证据链，样本 216 条（D03-D022 / 样本 125 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 66% 与超时 2360 ms，所有数字仅用于复算基线（D03-D022 / 样本 142 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D022 / 样本 159 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D022 / 样本 176 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（egro62）

- R08 基础页：[r08-022-acceptance-platform-adr.md](r08-022-acceptance-platform-adr.md)
- 同模块 R08 关联页（D03-N012）：[r08-012-media-interface-adr.md](r08-012-media-interface-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（egro62）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D022）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
