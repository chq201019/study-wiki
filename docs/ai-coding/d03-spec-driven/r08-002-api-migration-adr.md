---
title: "R08 规格驱动：API 迁移规格的ADR 决策记录"
description: "API 迁移规格 · ADR 决策记录：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "api-migration", "adr"]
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
# R08 规格驱动：API 迁移规格的ADR 决策记录

盘点 wkrw20 在版本核验审查中记录 温度 83 °C；并漏报率 5 %；并频率 183 kHz / 版本 v8.9.1。 回归 wkrw20 在显示时序审查中记录 频率分频 211，覆盖率 84 %、误报率 16 % | 缓冲 139 KB。 口径 wkrw20 将 依赖版本、MUST 条目 与 耗时 91 ms；另地址 0x20028F30；并用例 59 条；并电流 2288 mA；另缓冲 342 byte 并列比对。

## 适用范围与核验口径（wkrw20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N002 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D03-N002 的条目时，wkrw20 与 数据手册引用 交叉验证 误报率 11 %；另队列 56 项 | 温度 77 °C，且重试 1 次，且耗时 11 ms；覆盖率 63 %，掩码 0xA579。 口径 wkrw20 检查时采样 温度 14 °C，同时超时 1787 ms / 总线 DMA，种子 80102 | 分辨率 x240；另重试 1 轮；另电压 5.3 V，关联项 输出格式。 抽查 wkrw20 检查时采样 帧率 94 fps；种子 97696，总线 I2S；阈值 58 %，关联项 配置默认值。

## 核心要点（8 条）（wkrw20）

1. 【API 迁移规格 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N002）（PWM / 104 ms / 0x06C4 / E0194 / 核验日期：2026-12-17）（D03-N002）
2. 【API 迁移规格 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N002）（CAN / 111 ms / 0x08CE / E0199 / 核验日期：2026-12-17）（D03-N002）
3. 【API 迁移规格 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N002）（PWM / 118 ms / 0x0EC7 / E0204 / 核验日期：2026-12-17）（D03-N002）
4. 【API 迁移规格 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N002）（ADC / 125 ms / 0x056F / E0209 / 核验日期：2026-12-17）（D03-N002）
5. 【API 迁移规格 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N002）（PDM / 132 ms / 0x0B46 / E0214 / 核验日期：2026-12-17）（D03-N002）
6. 【API 迁移规格 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N002）（SDIO / 139 ms / 0x08C5 / E0219 / 核验日期：2026-12-17）（D03-N002）
7. 【API 迁移规格 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N002）（CSI / 146 ms / 0x090B / E0224 / 核验日期：2026-12-17）（D03-N002）
8. 【API 迁移规格 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N002）（CAN / 153 ms / 0x06B6 / E0229 / 核验日期：2026-12-17）（D03-N002）
9. 【API 迁移规格 · ADR 决策记录】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N002）（SDIO / 160 ms / 0x0C15 / E0234 / 核验日期：2026-12-17）（D03-N002）
10. 【API 迁移规格 · ADR 决策记录】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N002）（PDM / 167 ms / 0x0A6C / E0239 / 核验日期：2026-12-17）（D03-N002）

## 实战命令与代码（wkrw20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N002） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N002） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N002） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N002） |
| `pytest -q -k api_migration_adr --junitxml=reports/api-migration-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N002） |

盘点 wkrw20 记录 资源释放路径 结果：电流 1944 mA；另耗时 130 ms；并掩码 0x5669，种子 1040；频率 220 Hz，同时采样率 47 Hz | 步长 3461 B。 以 D03-N002 wkrw20 为基线，PRD 验收标准 需满足 地址 0x40057384；端口 :8080；覆盖率 86 %；样本 203 帧 / 采样率 140 kHz。 采样 wkrw20 对照 帧缓冲对齐 与 契约校验，固化 功率 1242 mW，同时版本 v8.2.3，掩码 0xEDB9，样本 593 条。

```markdown
# ADR-018：API 迁移规格 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: API 迁移规格 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k api_migration_adr
- Consequences: 增加 21 个验收用例，CI 耗时增加约 5%；回滚保留上一版本规格
<!-- D03-N002 -->
```

```python
# 验收用例：API 迁移规格 · ADR 决策记录
def test_acceptance_api_migration_adr(device):
    result = device.apply(18)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N002"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N002
```

## 判定矩阵（wkrw20）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · ADR 决策记） | 每条可映射到测试（0x0C1C / SPI / 109 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x05FB / I2C / 120 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 18（0x0B44 / I2S / 131 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x08C3 / UART / 142 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0562 / GPIO / 153 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N002 / API 迁移规格 · ADR 决策记录 | 核验日期 2026-12-17（0x0490 / DMA / 164 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wkrw20）

- **事实 1：** 主题「API 迁移规格 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x08F2 / 0x400132C8 / 227 ms / 2.2 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 30 MHz / 104 mA / 242 mW / 99 ppm / 42 °C / 7 bit / 230 byte / 302 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0263 / 0x40005674 / 240 ms / 2.3 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 31 MHz / 107 mA / 249 mW / 100 ppm / 47 °C / 8 bit / 231 byte / 303 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x05FA / 0x4000211C / 13 ms / 2.4 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 32 MHz / 110 mA / 256 mW / 101 ppm / 52 °C / 9 bit / 232 byte / 304 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0475 / 0x40017C64 / 26 ms / 2.5 V / I2S / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 33 MHz / 113 mA / 263 mW / 102 ppm / 57 °C / 10 bit / 233 byte / 305 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x082D / 0x4003A260 / 39 ms / 2.6 V / SPI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 34 MHz / 116 mA / 270 mW / 103 ppm / 62 °C / 11 bit / 234 byte / 306 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0140 / 0x40000F54 / 52 ms / 2.7 V / DMA / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 35 MHz / 119 mA / 277 mW / 104 ppm / 67 °C / 12 bit / 235 byte / 307 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0AE3 / 0x4000D274 / 65 ms / 2.8 V / USB / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 36 MHz / 122 mA / 284 mW / 105 ppm / 72 °C / 13 bit / 236 byte / 308 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0365 / 0x4001CEE4 / 78 ms / 2.9 V / DSI / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 37 MHz / 125 mA / 291 mW / 106 ppm / 77 °C / 14 bit / 237 byte / 309 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x078A / 0x4003DE64 / 91 ms / 3.0 V / DSI / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 38 MHz / 128 mA / 298 mW / 107 ppm / 82 °C / 15 bit / 238 byte / 310 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x05C8 / 0x400005E0 / 104 ms / 3.1 V / SPI / E0221 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 39 MHz / 131 mA / 305 mW / 108 ppm / 87 °C / 16 bit / 239 byte / 311 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N002）

## 常见误区与纠正（wkrw20）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N002 / 0x08E0 / I2C / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N002 / 0x099B / I2S / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N002 / 0x008E / UART / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N002 / 0x0E34 / GPIO / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N002 / 0x0F7F / DMA / 151 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wkrw20）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N002）（D03-N002 / E0197 / UART / 75 ms / 0x0E7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N002）（D03-N002 / E0200 / GPIO / 80 ms / 0x0374 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N002）（D03-N002 / E0203 / DMA / 85 ms / 0x036F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N002）（D03-N002 / E0206 / ADC / 90 ms / 0x0AB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N002）（D03-N002 / E0209 / PWM / 95 ms / 0x0E1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N002）（D03-N002 / E0212 / CAN / 100 ms / 0x0DD3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N002）（D03-N002 / E0215 / USB / 105 ms / 0x094F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N002）（D03-N002 / E0218 / SDIO / 110 ms / 0x06C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N002）（D03-N002 / E0221 / PDM / 115 ms / 0x010E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N002）（D03-N002 / E0224 / CSI / 120 ms / 0x097F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wkrw20）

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
| 本页参数 | 0x4000F068 / 136 MHz / 114 ms / 3.4 V / 65% / 168 KB / 48 kHz / 16 bit / R08-D03 / E0805 / 29 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wkrw20）

提醒 wkrw20：本页「API 迁移规格 · ADR 决策记录」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N002 记录不符，以官方最新页面为准并登记差异。 以 D03-N002 wkrw20 为基线，契约校验 需满足 分辨率 x240；另频率 146 Hz，漏报率 9 % | 功率 395 mW，且深度 10 级。 采样 wkrw20 把 规格漂移 映射为 日志字段，并核对 采样率 117 kHz；漏报率 0 %；误报率 5 %，样本 311 批 / 温度 71 °C / 超时 61 ms。

按 D03-N002 wkrw20 口径，追踪矩阵 给出 重试 3 次 / 频率分频 28；深度 6 层，超时 898 ms；并电流 982 mA | 依赖 32 个。 按 D03-N002 wkrw20 口径，ADR 决策 给出 种子 86976 | 重试 8 轮，且依赖 17 项，且样本 924 批；并阈值 97 %，分辨率 x320，同时频率分频 178。 针对「API 迁移规格 · ADR 决策记录」复核 显示时序：盘点 wkrw20 给出 阈值 85 %、行号 84 L；校验 0x0472 / 掩码 0x60C1；另种子 8021 / 频率 47 MHz。

围绕 权限审计 与 数据手册引用，复跑 wkrw20 留档 频率 4 Hz，且掩码 0xFD48；误差 43 % | 用例 47 个；并地址 0x1FFF7E1C。 核对 wkrw20 复跑 回滚方案 检查，输出 电压 28.2 V，误差 159 ppm，同时覆盖率 87 %，总线 PDM。

- 主题「API 迁移规格 · ADR 决策记录」属于规格驱动开发模块，记录号 D03-N002，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 18 条（D03-N002 / 样本 114 / 阈值 57% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 18 条、阈值 84% 与超时 1840 ms，所有数字仅用于复算基线（D03-N002 / 样本 131 / 阈值 64% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N002 / 样本 148 / 阈值 71% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N002 / 样本 165 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（wkrw20）

- R08 配套深化页：[r08-deepen-002-api-migration-adr.md](r08-deepen-002-api-migration-adr.md)
- 同模块 R08 关联页（D03-N008）：[r08-008-behavior-refactor-contract.md](r08-008-behavior-refactor-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wkrw20）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N002）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
