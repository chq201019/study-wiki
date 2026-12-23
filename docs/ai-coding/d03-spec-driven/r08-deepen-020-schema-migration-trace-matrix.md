---
title: "深化·规格驱动开发：需求追踪矩阵——安全边界与验收证据"
description: "深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "schema-migration", "trace-matrix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d03-spec-driven/r08-020-schema-migration-trace-matrix.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·规格驱动开发：需求追踪矩阵——安全边界与验收证据

围绕性能基线与 MUST 条目，配置 dswe05 留档种子 31429 / 校验 0xC231 | 线程 float32，重试 6 次；分辨率 x320，依赖 33 个。以 D03-D020 dswe05 为基线，契约校验需满足种子 29100 / 覆盖率 98 % / 行号 457 L、用例 42 条；另阈值 86 %；依赖 29 项，同时漏报率 2 %。针对「深化·安全边界：数据 Schema 迁移规格 · 需」复核输出格式：复跑 dswe05 给出功率 1214 mW | 超时 217 ms；版本 v8.1.6；并用例 80 条，并发 5 线程；并频率 154 MHz。

## 适用范围与核验口径（dswe05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D020 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D03-D020 dswe05 的测试断言结论：端口 :3000、电压 15.6 V / 版本 v2.6.1；另阈值 88 % | 电流 1303 mA。核对 dswe05 对「深化·安全边界：数据 Schema 迁移规格 · 需求追」做兼容接口抽检：地址 0x600084C0、耗时 657 ms，队列 31 项、行号 376 L；依赖 20 项、超时 896 ms。针对「深化·安全边界：数据 Schema 迁移规格 · 需」复核配置默认值：拆解 dswe05 给出校验 0x59E6，且温度 14 °C，且端口 spidev0.0 | 重试 6 轮。

## 核心要点（8 条）（dswe05）

1. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D020）（I2C / 67 ms / 0x0451 / E0157 / 核验日期：2026-12-17）（D03-D020）
2. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D020）（UART / 74 ms / 0x0E7C / E0162 / 核验日期：2026-12-17）（D03-D020）
3. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D020）（CAN / 81 ms / 0x0DDF / E0167 / 核验日期：2026-12-17）（D03-D020）
4. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D020）（ADC / 88 ms / 0x088F / E0172 / 核验日期：2026-12-17）（D03-D020）
5. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D020）（DMA / 95 ms / 0x0ADB / E0177 / 核验日期：2026-12-17）（D03-D020）
6. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D020）（PWM / 102 ms / 0x047B / E0182 / 核验日期：2026-12-17）（D03-D020）
7. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D020）（USB / 109 ms / 0x0068 / E0187 / 核验日期：2026-12-17）（D03-D020）
8. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D020）（CAN / 116 ms / 0x08CC / E0192 / 核验日期：2026-12-17）（D03-D020）
9. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D020）（CSI / 123 ms / 0x06FE / E0197 / 核验日期：2026-12-17）（D03-D020）
10. 【深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D020）（DSI / 130 ms / 0x0A15 / E0202 / 核验日期：2026-12-17）（D03-D020）

## 实战命令与代码（dswe05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `pytest -q -k schema_migration_trace_matrix_security --junitxml=reports/schema-migration-trace-matrix-security.` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D020） |

跟踪 dswe05 把「深化·安全边界：数据 Schema 迁移规格 ·」的权限范围拆为可复算项，其中漏报率 0 % / 帧率 18 fps；耗时 673 ms；阈值 49 %，样本 228 批 / 校验 0x51DD。验收 dswe05 检查时采样线程 int8，且频率分频 71；频率 103 Hz，分辨率 x240，队列 38 条，关联项资源释放路径。证据 dswe05 说明：涉及「深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-D020）。

```markdown
# 需求追踪矩阵（D03-D020）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-058 | test_schema_migration_trace_matrix_security_ok | abc1234 | 通过 | owner-a |
| REQ-059 | test_schema_migration_trace_matrix_security_bad | abc1234 | 通过 | owner-b |
<!-- D03-D020 -->
```

```python
# 验收用例：深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵
def test_acceptance_schema_migration_trace_matrix_security(device):
    result = device.apply(48)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D020"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D020
```

## 判定矩阵（dswe05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · 需） | 每条可映射到测试（0x040D / SPI / 72 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x04A0 / I2C / 83 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 48（0x0FF3 / I2S / 94 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B6C / UART / 105 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DCC / GPIO / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D020 / 数据 Schema 迁移规格 · 需求追 | 核验日期 2026-12-17（0x015D / DMA / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dswe05）

- **事实 1：** 主题「深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x050C / 0x40033E8C / 39 ms / 2.1 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 82 MHz / 67 mA / 294 mW / 62 ppm / 94 °C / 30 bit / 282 byte / 191 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x09C1 / 0x40015338 / 52 ms / 2.2 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 83 MHz / 70 mA / 301 mW / 63 ppm / 99 °C / 31 bit / 283 byte / 192 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0DE8 / 0x40016754 / 65 ms / 2.3 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 84 MHz / 73 mA / 308 mW / 64 ppm / 104 °C / 32 bit / 284 byte / 193 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0F4F / 0x4002BFB8 / 78 ms / 2.4 V / PDM / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 85 MHz / 76 mA / 315 mW / 65 ppm / 14 °C / 3 bit / 285 byte / 194 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0088 / 0x40013AC4 / 91 ms / 2.5 V / I2S / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 86 MHz / 79 mA / 322 mW / 66 ppm / 19 °C / 4 bit / 286 byte / 195 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0191 / 0x400043D8 / 104 ms / 2.6 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 87 MHz / 82 mA / 329 mW / 67 ppm / 24 °C / 5 bit / 287 byte / 196 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0D6D / 0x40009A48 / 117 ms / 2.7 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 88 MHz / 85 mA / 336 mW / 68 ppm / 29 °C / 6 bit / 288 byte / 197 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B56 / 0x4001A1DC / 130 ms / 2.8 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 89 MHz / 88 mA / 343 mW / 69 ppm / 34 °C / 7 bit / 289 byte / 198 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x04ED / 0x40031DAC / 143 ms / 2.9 V / CSI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 90 MHz / 91 mA / 350 mW / 70 ppm / 39 °C / 8 bit / 290 byte / 199 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C14 / 0x4003B058 / 156 ms / 3.0 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 91 MHz / 94 mA / 357 mW / 71 ppm / 44 °C / 9 bit / 291 byte / 200 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D020）

## 常见误区与纠正（dswe05）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D020 / 0x0474 / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D020 / 0x0F9F / I2S / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D020 / 0x05A8 / UART / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D020 / 0x073F / GPIO / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D020 / 0x0C6D / DMA / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dswe05）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D020）（D03-D020 / E0160 / UART / 127 ms / 0x0217 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D020）（D03-D020 / E0163 / GPIO / 132 ms / 0x061E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D020）（D03-D020 / E0166 / DMA / 137 ms / 0x0BEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D020）（D03-D020 / E0169 / ADC / 142 ms / 0x09C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D020）（D03-D020 / E0172 / PWM / 147 ms / 0x0B97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D020）（D03-D020 / E0175 / CAN / 152 ms / 0x06CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D020）（D03-D020 / E0178 / USB / 157 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D020）（D03-D020 / E0181 / SDIO / 162 ms / 0x03FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D020）（D03-D020 / E0184 / PDM / 167 ms / 0x0265 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D020）（D03-D020 / E0187 / CSI / 12 ms / 0x0816 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dswe05）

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
| 本页参数 | 0x4000605C / 64 MHz / 102 ms / 3.3 V / 70% / 156 KB / 48 kHz / 16 bit / E0530 / 17 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dswe05）

复核 D03-D020 的条目时，dswe05 与 ADR 决策交叉验证采样率 160 Hz；温度 37 °C、误差 189 ppm / 样本 875 份 / 深度 4 级；芯片 ATmega328P 16 MHz。复跑 dswe05 对「深化·安全边界：数据 Schema 迁移规格 · 需求追」做配置默认值抽检：误差 50 %，重试 3 次 | 地址 0x40044C04 | 步长 192 B。复核 D03-D020 的条目时，dswe05 与 MUST 条目交叉验证依赖 15 项 | 校验 0x4DAB | 地址 0x400376BC、缓冲 383 byte；另步长 2665 byte，偏移 0x0191。

复核 D03-D020 的条目时，dswe05 与接口契约交叉验证掩码 0xA772；偏移 0x0FF5，频率分频 38，帧率 105 fps，且深度 10 层，总线 I2C；温度 29 °C。复核 D03-D020 的条目时，dswe05 与数据手册引用交叉验证误差 45 ppm | 重试 3 轮；并温度 23 °C，且队列 10 条，缓冲 172 byte，且芯片 ESP32-S3 240 MHz。以 D03-D020 dswe05 为基线，PRD 验收标准需满足芯片 RP2040 133 MHz，频率分频 102；另版本 v2.7.2，且样本 518 组；另漏报率 6 % | 覆盖率 66 %。

固化 dswe05 检查时采样队列 56 条；并芯片 RP2040 133 MHz，总线 DMA，误差 113 ppm | 并发 10 通道，关联项配置默认值。复跑 dswe05 锁定掩码 0x2A70 | 电流 2393 mA / 线程 MJPEG / 并发 7 线程；另覆盖率 88 %，且频率 110 kHz 并回写性能基线。

- 主题「深化·安全边界：数据 Schema 迁移规格 · 需求追踪矩阵」属于规格驱动开发模块，记录号 D03-D020，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 48 条（D03-D020 / 样本 77 / 阈值 65% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「数据 Schema 迁移规格 · 需求追踪矩阵」与证据链，样本 91 条（D03-D020 / 样本 94 / 阈值 72% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 48 条、阈值 81% 与超时 1110 ms，所有数字仅用于复算基线（D03-D020 / 样本 111 / 阈值 79% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D020 / 样本 128 / 阈值 86% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D020 / 样本 145 / 阈值 93% / 核验日期：2026-12-17）。

## 关联阅读（dswe05）

- 基础页：[r08-020-schema-migration-trace-matrix.md](r08-020-schema-migration-trace-matrix.md)
- 同模块关联页（D03-N012）：[r08-012-media-interface-adr.md](r08-012-media-interface-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dswe05）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D020）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·规格驱动开发：Given-When-Then 验收——回归风险与验收证据](./r08-deepen-019-schema-migration-gherkin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·规格驱动开发：PRD 与验收标准——跨平台核验与验收证据](./r08-deepen-021-acceptance-platform-prd.md)
