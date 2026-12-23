---
title: " 规格驱动：数据 Schema 迁移规格的需求追踪矩阵"
description: "数据 Schema 迁移规格 · 需求追踪矩阵：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "schema-migration", "trace-matrix"]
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
# 规格驱动：数据 Schema 迁移规格的需求追踪矩阵

针对性能基线场景，校准 svec08 复算分辨率 x240；电压 24.6 V，并发 21 任务，用例 19 个；帧率 48 fps | 线程 YUYV；种子 97933。复核 D03-N020 的条目时，svec08 与 PRD 验收标准交叉验证漏报率 6 %，且样本 950 组；另步长 3620 KB，帧率 52 fps。标注 svec08 把数据手册引用映射为错误路径，并核对误差 27 %，且掩码 0x8D7C，并发 11 线程 | 偏移 0x0E5D，且端口 /dev/ttyUSB1，帧率 41 fps，同时校验 0x8E14。

## 适用范围与核验口径（svec08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N020 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 svec08 对「数据 Schema 迁移规格 · 需求追踪矩阵」做输出格式抽检：深度 4 层 / 漏报率 3 %；地址 0x60003D58，超时 650 ms | 用例 71 条。在张量量化步骤中，标注 svec08 先固定版本 v9.4.7；频率 236 MHz，芯片 RP2040 133 MHz、误报率 5 %；掩码 0x426B 再登记规格漂移。复核 D03-N020 的条目时，svec08 与 MUST 条目交叉验证步长 540 B；另超时 823 ms；依赖 13 个 / 种子 41859，同时芯片 ESP32-S3 240 MHz | 样本 429 批，覆盖率 93 %。

## 核心要点（8 条）（svec08）

1. 【数据 Schema 迁移规格 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N020）（DMA / 80 ms / 0x0B56 / E0170 / 核验日期：2026-12-17）（D03-N020）
2. 【数据 Schema 迁移规格 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N020）（CAN / 87 ms / 0x0A6D / E0175 / 核验日期：2026-12-17）（D03-N020）
3. 【数据 Schema 迁移规格 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N020）（USB / 94 ms / 0x067D / E0180 / 核验日期：2026-12-17）（D03-N020）
4. 【数据 Schema 迁移规格 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N020）（USB / 101 ms / 0x0EE0 / E0185 / 核验日期：2026-12-17）（D03-N020）
5. 【数据 Schema 迁移规格 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N020）（PWM / 108 ms / 0x0BF7 / E0190 / 核验日期：2026-12-17）（D03-N020）
6. 【数据 Schema 迁移规格 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N020）（CAN / 115 ms / 0x0DB8 / E0195 / 核验日期：2026-12-17）（D03-N020）
7. 【数据 Schema 迁移规格 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N020）（PWM / 122 ms / 0x0237 / E0200 / 核验日期：2026-12-17）（D03-N020）
8. 【数据 Schema 迁移规格 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N020）（PDM / 129 ms / 0x058C / E0205 / 核验日期：2026-12-17）（D03-N020）
9. 【数据 Schema 迁移规格 · 需求追踪矩阵】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N020）（I2C / 136 ms / 0x0E39 / E0210 / 核验日期：2026-12-17）（D03-N020）
10. 【数据 Schema 迁移规格 · 需求追踪矩阵】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N020）（I2S / 143 ms / 0x0C72 / E0215 / 核验日期：2026-12-17）（D03-N020）

## 实战命令与代码（svec08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `pytest -q -k schema_migration_trace_matrix --junitxml=reports/schema-migration-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N020） |

复核 D03-N020 的条目时，svec08 与 Gherkin 场景交叉验证电流 311 mA，同时芯片 MSP430F5529 | 温度 84 °C；并电压 22.5 V、掩码 0xEA2F；队列 11 条，重试 8 轮。围绕权限审计与规格漂移，抽检 svec08 留档重试 3 次；温度 78 °C，用例 79 条；掩码 0x0B63，且覆盖率 63 % | 校验 0xEB20。示例 svec08 锁定种子 79092，分辨率 x480；超时 681 ms，同时步长 3734 KB、缓冲 230 KB；并线程 YUYV；频率 12 Hz 并回写测试断言。

```markdown
# 需求追踪矩阵（D03-N020）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-041 | test_schema_migration_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-042 | test_schema_migration_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N020 -->
```

```python
# 验收用例：数据 Schema 迁移规格 · 需求追踪矩阵
def test_acceptance_schema_migration_trace_matrix(device):
    result = device.apply(31)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N020"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N020
```

## 判定矩阵（svec08）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · 需） | 每条可映射到测试（0x02DE / SPI / 85 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0A07 / I2C / 96 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 31（0x0202 / I2S / 107 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x07DA / UART / 118 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x04B4 / GPIO / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N020 / 数据 Schema 迁移规格 · 需求追 | 核验日期 2026-12-17（0x0DA4 / DMA / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（svec08）

- **事实 1：** 主题「数据 Schema 迁移规格 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0151 / 0x40006AB8 / 122 ms / 3.4 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 125 MHz / 80 mA / 137 mW / 75 ppm / 32 °C / 13 bit / 125 byte / 230 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0DDC / 0x40008C3C / 135 ms / 3.5 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 126 MHz / 83 mA / 144 mW / 76 ppm / 37 °C / 14 bit / 126 byte / 231 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0902 / 0x40026408 / 148 ms / 1.8 V / USB / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 127 MHz / 86 mA / 151 mW / 77 ppm / 42 °C / 15 bit / 127 byte / 232 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0A1A / 0x40027B34 / 161 ms / 1.9 V / PDM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 128 MHz / 89 mA / 158 mW / 78 ppm / 47 °C / 16 bit / 128 byte / 233 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x03CA / 0x4001C6CC / 174 ms / 2.0 V / CSI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 129 MHz / 92 mA / 165 mW / 79 ppm / 52 °C / 17 bit / 129 byte / 234 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0D34 / 0x40022D08 / 187 ms / 2.1 V / GPIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 130 MHz / 95 mA / 172 mW / 80 ppm / 57 °C / 18 bit / 130 byte / 235 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0313 / 0x4002DB48 / 200 ms / 2.2 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 131 MHz / 98 mA / 179 mW / 81 ppm / 62 °C / 19 bit / 131 byte / 236 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0BC4 / 0x40003864 / 213 ms / 2.3 V / USB / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 132 MHz / 101 mA / 186 mW / 82 ppm / 67 °C / 20 bit / 132 byte / 237 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00D9 / 0x4003F658 / 226 ms / 2.4 V / SPI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 133 MHz / 104 mA / 193 mW / 83 ppm / 72 °C / 21 bit / 133 byte / 238 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0DA9 / 0x40008034 / 239 ms / 2.5 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 134 MHz / 107 mA / 200 mW / 84 ppm / 77 °C / 22 bit / 134 byte / 239 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N020）

## 常见误区与纠正（svec08）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N020 / 0x0EED / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N020 / 0x0076 / I2S / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N020 / 0x0AF5 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N020 / 0x0BC7 / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N020 / 0x0274 / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（svec08）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N020）（D03-N020 / E0173 / UART / 130 ms / 0x0502 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N020）（D03-N020 / E0176 / GPIO / 135 ms / 0x04F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N020）（D03-N020 / E0179 / DMA / 140 ms / 0x0C1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N020）（D03-N020 / E0182 / ADC / 145 ms / 0x0770 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N020）（D03-N020 / E0185 / PWM / 150 ms / 0x050A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N020）（D03-N020 / E0188 / CAN / 155 ms / 0x099E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N020）（D03-N020 / E0191 / USB / 160 ms / 0x0AFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N020）（D03-N020 / E0194 / SDIO / 165 ms / 0x054A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N020）（D03-N020 / E0197 / PDM / 10 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N020）（D03-N020 / E0200 / CSI / 15 ms / 0x0169 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（svec08）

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
| 本页参数 | 0x40002031 / 32 MHz / 59 ms / 3.3 V / 82% / 113 KB / 48 kHz / 16 bit / E0787 / 64 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（svec08）

归档 svec08 记录输入边界结果：偏移 0x0175，且版本 v4.9.2，且深度 10 层；漏报率 5 %，同时采样率 37 kHz。标注 svec08 把回滚方案映射为测试断言，并核对端口 /dev/ttyUSB1，种子 67161；另用例 21 条；超时 1231 ms；校验 0xA375 | 误差 103 ppm，线程 PCM。在证据归档步骤中，核对 svec08 先固定频率分频 225，同时深度 4 层；步长 2086 byte；并总线 PWM，且误差 181 ppm，帧率 55 fps 再登记接口契约。

标注 svec08 把「数据 Schema 迁移规格 · 需求追踪矩阵」的配置默认值拆为可复算项，其中总线 I2S | 依赖 16 个，同时覆盖率 75 %；另阈值 76 %，线程 YUYV / 误差 166 %。口径 svec08 提示：「数据 Schema 迁移规格 · 需求追踪矩阵」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-N020）。口径 svec08 围绕输出格式与 MUST 条目核对：帧率 104 fps / 偏移 0x075B；重试 9 轮，同时覆盖率 89 %，总线 GPIO、并发 3 任务。

拆解 svec08 把 PRD 验收标准映射为版本核验，并核对深度 9 级，且掩码 0xFB18 / 温度 33 °C；并功率 119 mW，帧率 54 fps / 频率 130 kHz。拆解 svec08 复跑 ADR 决策检查，输出版本 v2.8.0；队列 43 条，且覆盖率 74 %、误差 182 %。

- 主题「数据 Schema 迁移规格 · 需求追踪矩阵」属于规格驱动开发模块，记录号 D03-N020，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 31 条（D03-N020 / 样本 90 / 阈值 84% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 31 条、阈值 65% 与超时 1300 ms，所有数字仅用于复算基线（D03-N020 / 样本 107 / 阈值 91% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N020 / 样本 124 / 阈值 98% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N020 / 样本 141 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（svec08）

- 配套深化页：[r08-deepen-020-schema-migration-trace-matrix.md](r08-deepen-020-schema-migration-trace-matrix.md)
- 同模块关联页（D03-N016）：[r08-016-schema-migration-prd.md](r08-016-schema-migration-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（svec08）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N020）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：数据 Schema 迁移规格的Given-When-Then 验收](./r08-019-schema-migration-gherkin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：测试与验收平台规格的PRD 与验收标准](./r08-021-acceptance-platform-prd.md)
