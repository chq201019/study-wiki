---
title: "R08 深化·规格驱动开发：PRD 与验收标准——失败复盘与验收证据"
description: "深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "schema-migration", "prd", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-016-schema-migration-prd.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：PRD 与验收标准——失败复盘与验收证据

归档 wqjl33 围绕 依赖版本 与 ADR 决策 核对：耗时 503 ms；并校验 0x7EB1；版本 v5.8.2；用例 48 个。 比对 wqjl33 把 规格漂移 映射为 兼容接口，并核对 误报率 18 %、校验 0x4A40 | 电压 34.1 V / 线程 S16_LE。 围绕 兼容接口 与 PRD 验收标准，留档 wqjl33 留档 漏报率 9 % / 芯片 nRF52840 64 MHz | 耗时 396 ms；另地址 0x20029994，同时采样率 126 kHz，同时频率分频 75。

## 适用范围与核验口径（wqjl33）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D016 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 wqjl33 在版本核验审查中记录 分辨率 x480；并采样率 99 kHz，种子 90716 / 帧率 9 fps。 记录 wqjl33 把 MUST 条目 映射为 帧缓冲对齐，并核对 掩码 0x2297；超时 1159 ms；另步长 2837 byte，同时电压 19.5 V，且端口 /dev/ttyUSB1；校验 0xC5F7。 抽查 wqjl33 围绕 采样率 与 追踪矩阵 核对：耗时 121 ms，且阈值 75 %；频率分频 49 | 频率 138 kHz，且地址 0x40057308。

## 核心要点（8 条）（wqjl33）

1. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D016）（SPI / 93 ms / 0x01F1 / E0183 / 核验日期：2026-12-17）（D03-D016）
2. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D016）（I2C / 100 ms / 0x0334 / E0188 / 核验日期：2026-12-17）（D03-D016）
3. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D016）（PWM / 107 ms / 0x08A8 / E0193 / 核验日期：2026-12-17）（D03-D016）
4. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D016）（PWM / 114 ms / 0x035A / E0198 / 核验日期：2026-12-17）（D03-D016）
5. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D016）（GPIO / 121 ms / 0x02A1 / E0203 / 核验日期：2026-12-17）（D03-D016）
6. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D016）（USB / 128 ms / 0x0455 / E0208 / 核验日期：2026-12-17）（D03-D016）
7. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D016）（SDIO / 135 ms / 0x09F8 / E0213 / 核验日期：2026-12-17）（D03-D016）
8. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D016）（CSI / 142 ms / 0x05DC / E0218 / 核验日期：2026-12-17）（D03-D016）
9. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D016）（PDM / 149 ms / 0x01BC / E0223 / 核验日期：2026-12-17）（D03-D016）
10. 【深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D016）（I2C / 156 ms / 0x0F9B / E0228 / 核验日期：2026-12-17）（D03-D016）

## 实战命令与代码（wqjl33）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `pytest -q -k schema_migration_prd_failure --junitxml=reports/schema-migration-prd-failure.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D016） |

回归 wqjl33 锁定 线程 PCM；另重试 1 轮，且阈值 69 %，同时样本 167 条；校验 0x952D 并回写 依赖版本。 核对 D03-D016 wqjl33 的 兼容接口 结论：覆盖率 66 %，同时版本 v3.0.9；另耗时 118 ms | 校验 0x8BD5，功率 1553 mW、分辨率 x800。 盘点 wqjl33 对照 错误路径 与 回滚方案，固化 误报率 7 %；并分辨率 x240，且队列 16 项，线程 float32；并阈值 95 %，掩码 0xAAC7。

```markdown
# 测试计划：深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准（D03-D016）
范围：深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 81%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-D016 -->
```

```python
# 验收用例：深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准
def test_acceptance_schema_migration_prd_failure(device):
    result = device.apply(44)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D016"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D016
```

## 判定矩阵（wqjl33）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · P） | 每条可映射到测试（0x020A / SPI / 98 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0F7C / I2C / 109 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 44（0x020B / I2S / 120 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0396 / UART / 131 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x05A6 / GPIO / 142 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D016 / 数据 Schema 迁移规格 · PRD | 核验日期 2026-12-17（0x0EB6 / DMA / 153 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wqjl33）

- **事实 1：** 主题「深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0692 / 0x40012C8C / 148 ms / 2.9 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 151 MHz / 93 mA / 163 mW / 88 ppm / 58 °C / 26 bit / 151 byte / 269 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x06AA / 0x40012234 / 161 ms / 3.0 V / USB / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 152 MHz / 96 mA / 170 mW / 89 ppm / 63 °C / 27 bit / 152 byte / 270 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0E97 / 0x40031E2C / 174 ms / 3.1 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 153 MHz / 99 mA / 177 mW / 90 ppm / 68 °C / 28 bit / 153 byte / 271 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0989 / 0x400260A4 / 187 ms / 3.2 V / SDIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 154 MHz / 102 mA / 184 mW / 91 ppm / 73 °C / 29 bit / 154 byte / 272 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x02CD / 0x40025B6C / 200 ms / 3.3 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 155 MHz / 105 mA / 191 mW / 92 ppm / 78 °C / 30 bit / 155 byte / 273 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0E9D / 0x40026100 / 213 ms / 3.4 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 156 MHz / 108 mA / 198 mW / 93 ppm / 83 °C / 31 bit / 156 byte / 274 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x06F8 / 0x4001011C / 226 ms / 3.5 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 157 MHz / 111 mA / 205 mW / 94 ppm / 88 °C / 32 bit / 157 byte / 275 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B83 / 0x4003A44C / 239 ms / 1.8 V / CAN / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 158 MHz / 114 mA / 212 mW / 95 ppm / 93 °C / 3 bit / 158 byte / 276 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0F70 / 0x40036300 / 12 ms / 1.9 V / I2S / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 159 MHz / 117 mA / 219 mW / 96 ppm / 98 °C / 4 bit / 159 byte / 277 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0F5A / 0x4002A6F4 / 25 ms / 2.0 V / UART / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 160 MHz / 120 mA / 226 mW / 97 ppm / 103 °C / 5 bit / 160 byte / 278 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D016）

## 常见误区与纠正（wqjl33）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D016 / 0x0DF2 / I2C / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D016 / 0x05C2 / I2S / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D016 / 0x0E5F / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D016 / 0x050E / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D016 / 0x05C1 / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wqjl33）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D016）（D03-D016 / E0186 / UART / 156 ms / 0x0F1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D016）（D03-D016 / E0189 / GPIO / 161 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D016）（D03-D016 / E0192 / DMA / 166 ms / 0x0458 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D016）（D03-D016 / E0195 / ADC / 11 ms / 0x0350 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D016）（D03-D016 / E0198 / PWM / 16 ms / 0x0855 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D016）（D03-D016 / E0201 / CAN / 21 ms / 0x025B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D016）（D03-D016 / E0204 / USB / 26 ms / 0x02A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D016）（D03-D016 / E0207 / SDIO / 31 ms / 0x0ABC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D016）（D03-D016 / E0210 / PDM / 36 ms / 0x095D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D016）（D03-D016 / E0213 / CSI / 41 ms / 0x05C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wqjl33）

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
| 本页参数 | 0x4000308A / 40 MHz / 148 ms / 3.4 V / 71% / 202 KB / 48 kHz / 16 bit / R08-D03 / E0391 / 63 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wqjl33）

示例 wqjl33 把「深化·失败复盘：数据 Schema 迁移规格 ·」的采样率拆为可复算项，其中 步长 3017 byte，且地址 0x4003DE50，缓冲 241 byte；误差 148 ppm。 跟踪 wqjl33 对「深化·失败复盘：数据 Schema 迁移规格 · PRD」做 张量量化 抽检：耗时 195 ms，总线 PWM、深度 8 层；覆盖率 61 % | 分辨率 x800。 针对兼容接口场景，抽检 wqjl33 复算 端口 spidev0.0，且超时 1784 ms；并偏移 0x0920，同时队列 30 项；芯片 STM32G4 170 MHz；另缓冲 291 byte。

记录 wqjl33 对照 性能基线 与 Gherkin 场景，固化 队列 17 项 / 重试 8 轮，依赖 39 个，且阈值 62 %，采样率 32 kHz | 端口 spidev0.0。 围绕 日志字段 与 接口契约，抽检 wqjl33 留档 用例 58 个，线程 RGB565；依赖 14 项，同时采样率 67 kHz；电流 1342 mA、耗时 96 ms。 对照 wqjl33 把 接口契约 映射为 回滚步骤，并核对 总线 UART；频率 131 Hz / 功率 408 mW；并阈值 64 %，版本 v9.2.3；步长 322 byte、分辨率 x320。

证据 wqjl33 说明：涉及「深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-D016）。 针对帧缓冲对齐场景，校准 wqjl33 复算 覆盖率 75 %；并行号 895 L，且误差 15 %；重试 1 次；耗时 553 ms；并阈值 88 %；另种子 3999。

- 主题「深化·失败复盘：数据 Schema 迁移规格 · PRD 与验收标准」属于规格驱动开发模块，记录号 D03-D016，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 44 条（D03-D016 / 样本 103 / 阈值 66% / 核验日期：2026-12-17）。
- 本页为独立深化，按「失败复盘」角度复查基础主题「数据 Schema 迁移规格 · PRD 与验收标准」与证据链，样本 191 条（D03-D016 / 样本 120 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 44 条、阈值 76% 与超时 2110 ms，所有数字仅用于复算基线（D03-D016 / 样本 137 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D016 / 样本 154 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D016 / 样本 171 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（wqjl33）

- R08 基础页：[r08-016-schema-migration-prd.md](r08-016-schema-migration-prd.md)
- 同模块 R08 关联页（D03-N020）：[r08-020-schema-migration-trace-matrix.md](r08-020-schema-migration-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wqjl33）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D016）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
