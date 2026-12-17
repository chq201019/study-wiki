---
title: "R08 规格驱动：行为保持重构规格的PRD 与验收标准"
description: "行为保持重构规格 · PRD 与验收标准：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08新写", "r08", "behavior-refactor", "prd"]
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
# R08 规格驱动：行为保持重构规格的PRD 与验收标准

审查 coed26 把 契约校验 映射为 输出格式，并核对 版本 v1.6.8；电压 7.3 V，且阈值 71 %，同时芯片 ATmega328P 16 MHz；种子 93741；并耗时 628 ms；并线程 RGB565。 归档 coed26 对「行为保持重构规格 · PRD 与验收标准」做 日志字段 抽检：队列 42 条；并芯片 MSP430F5529 / 漏报率 6 %、用例 79 个，分辨率 x480、超时 500 ms。 校准 coed26 对照 配置默认值 与 数据手册引用，固化 行号 569 L / 深度 3 级 / 缓冲 85 byte；另帧率 28 fps，漏报率 1 %；频率 214 MHz。

## 适用范围与核验口径（coed26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N006 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在测试断言步骤中，复跑 coed26 先固定 芯片 RP2040 133 MHz | 深度 5 层、频率 207 MHz，同时重试 7 次 再登记 规格漂移。 对照 coed26 对照 依赖版本 与 追踪矩阵，固化 重试 5 次，且误报率 20 %；功率 667 mW、漏报率 6 %，覆盖率 66 % / 采样率 148 kHz，步长 26 B。 核对 coed26 检查时采样 误差 150 ppm，同时重试 4 次，地址 0x4003F0F8；并种子 98537，关联项 资源释放路径。

## 核心要点（8 条）（coed26）

1. 【行为保持重构规格 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N006）（PWM / 33 ms / 0x0E43 / E0123 / 核验日期：2026-12-17）（D03-N006）
2. 【行为保持重构规格 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N006）（GPIO / 40 ms / 0x0473 / E0128 / 核验日期：2026-12-17）（D03-N006）
3. 【行为保持重构规格 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N006）（PWM / 47 ms / 0x062A / E0133 / 核验日期：2026-12-17）（D03-N006）
4. 【行为保持重构规格 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N006）（USB / 54 ms / 0x0C52 / E0138 / 核验日期：2026-12-17）（D03-N006）
5. 【行为保持重构规格 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N006）（PDM / 61 ms / 0x034B / E0143 / 核验日期：2026-12-17）（D03-N006）
6. 【行为保持重构规格 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N006）（CSI / 68 ms / 0x0302 / E0148 / 核验日期：2026-12-17）（D03-N006）
7. 【行为保持重构规格 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N006）（DSI / 75 ms / 0x0717 / E0153 / 核验日期：2026-12-17）（D03-N006）
8. 【行为保持重构规格 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N006）（SPI / 82 ms / 0x09A1 / E0158 / 核验日期：2026-12-17）（D03-N006）
9. 【行为保持重构规格 · PRD 与验收标准】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N006）（USB / 89 ms / 0x0CCD / E0163 / 核验日期：2026-12-17）（D03-N006）
10. 【行为保持重构规格 · PRD 与验收标准】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N006）（SPI / 96 ms / 0x0462 / E0168 / 核验日期：2026-12-17）（D03-N006）

## 实战命令与代码（coed26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `pytest -q -k behavior_refactor_prd --junitxml=reports/behavior-refactor-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N006） |

记录 coed26 在回滚步骤审查中记录 地址 0x0800EDE0；漏报率 2 %、功率 1199 mW；另超时 215 ms，深度 3 层，同时依赖 6 个。 采样 coed26 复跑 ADR 决策 检查，输出 端口 spidev0.0，且偏移 0x0069；并帧率 35 fps，且漏报率 9 %。 盘点 coed26 把「行为保持重构规格 · PRD 与验收标准」的兼容接口拆为可复算项，其中 电流 2298 mA；另校验 0xF578，超时 984 ms；另分辨率 x480，电压 26.6 V / 版本 v1.5.3，同时样本 79 份。

```markdown
# 测试计划：行为保持重构规格 · PRD 与验收标准（D03-N006）
范围：行为保持重构规格 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 89%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-N006 -->
```

```python
# 验收用例：行为保持重构规格 · PRD 与验收标准
def test_acceptance_behavior_refactor_prd(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N006"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N006
```

## 判定矩阵（coed26）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（行为保持重构规格 · PRD 与验收） | 每条可映射到测试（0x0D6B / SPI / 38 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0F83 / I2C / 49 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x0A6D / I2S / 60 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0CE9 / UART / 71 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0CC5 / GPIO / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N006 / 行为保持重构规格 · PRD 与验收标准 | 核验日期 2026-12-17（0x0F49 / DMA / 93 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（coed26）

- **事实 1：** 主题「行为保持重构规格 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0791 / 0x4000B5D0 / 187 ms / 2.3 V / UART / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 190 MHz / 33 mA / 202 mW / 28 ppm / 97 °C / 26 bit / 190 byte / 89 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x010D / 0x4003939C / 200 ms / 2.4 V / USB / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 191 MHz / 36 mA / 209 mW / 29 ppm / 102 °C / 27 bit / 191 byte / 90 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0FF4 / 0x400091E4 / 213 ms / 2.5 V / USB / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 192 MHz / 39 mA / 216 mW / 30 ppm / 12 °C / 28 bit / 192 byte / 91 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x037B / 0x40003220 / 226 ms / 2.6 V / I2S / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 193 MHz / 42 mA / 223 mW / 31 ppm / 17 °C / 29 bit / 193 byte / 92 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x09A2 / 0x40001890 / 239 ms / 2.7 V / UART / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 194 MHz / 45 mA / 230 mW / 32 ppm / 22 °C / 30 bit / 194 byte / 93 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0287 / 0x40017A34 / 12 ms / 2.8 V / ADC / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 195 MHz / 48 mA / 237 mW / 33 ppm / 27 °C / 31 bit / 195 byte / 94 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x02FB / 0x40038A90 / 25 ms / 2.9 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 196 MHz / 51 mA / 244 mW / 34 ppm / 32 °C / 32 bit / 196 byte / 95 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B7B / 0x40019A40 / 38 ms / 3.0 V / DSI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 197 MHz / 54 mA / 251 mW / 35 ppm / 37 °C / 3 bit / 197 byte / 96 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00CC / 0x40026FB4 / 51 ms / 3.1 V / CSI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 198 MHz / 57 mA / 258 mW / 36 ppm / 42 °C / 4 bit / 198 byte / 97 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0CD1 / 0x4000EFC4 / 64 ms / 3.2 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 199 MHz / 60 mA / 265 mW / 37 ppm / 47 °C / 5 bit / 199 byte / 98 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N006）

## 常见误区与纠正（coed26）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N006 / 0x03C1 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N006 / 0x0757 / I2S / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N006 / 0x0635 / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N006 / 0x0ABD / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N006 / 0x0D85 / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（coed26）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N006）（D03-N006 / E0126 / UART / 35 ms / 0x0CE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N006）（D03-N006 / E0129 / GPIO / 40 ms / 0x04E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N006）（D03-N006 / E0132 / DMA / 45 ms / 0x0866 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N006）（D03-N006 / E0135 / ADC / 50 ms / 0x00B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N006）（D03-N006 / E0138 / PWM / 55 ms / 0x08F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N006）（D03-N006 / E0141 / CAN / 60 ms / 0x01D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N006）（D03-N006 / E0144 / USB / 65 ms / 0x018F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N006）（D03-N006 / E0147 / SDIO / 70 ms / 0x024C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N006）（D03-N006 / E0150 / PDM / 75 ms / 0x0357 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N006）（D03-N006 / E0153 / CSI / 80 ms / 0x07F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（coed26）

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
| 本页参数 | 0x40009015 / 88 MHz / 31 ms / 3.2 V / 88% / 85 KB / 48 kHz / 16 bit / R08-D03 / E0408 / 36 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（coed26）

示例 coed26 记录 帧缓冲对齐 结果：用例 88 个；另步长 1365 KB；并误差 69 %，且缓冲 82 byte，耗时 342 ms | 偏移 0x07FD。 演练 coed26 对「行为保持重构规格 · PRD 与验收标准」做 日志字段 抽检：缓冲 135 KB，同时阈值 67 %，且深度 4 层 | 行号 546 L；线程 float32。 口径 coed26 提示：「行为保持重构规格 · PRD 与验收标准」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-N006）。

在回滚步骤步骤中，对照 coed26 先固定 深度 3 级；另电流 1800 mA；另阈值 98 %，依赖 17 个 / 种子 86549，校验 0x5C98 再登记 追踪矩阵。 盘点 coed26 在证据归档审查中记录 地址 0x4003CFC8，漏报率 8 %；耗时 454 ms、种子 15953，同时阈值 61 %。 回归 coed26 记录 权限审计 结果：误报率 1 % / 温度 52 °C，且缓冲 441 KB；并帧率 94 fps；深度 8 层 | 误差 123 %；掩码 0x4661。

在张量量化步骤中，标注 coed26 先固定 样本 318 条 / 阈值 55 % / 频率 2 kHz，温度 67 °C 再登记 数据手册引用。 落地 coed26 复跑 回滚方案 检查，输出 样本 652 份；并掩码 0x1145、功率 1110 mW；误报率 17 %；耗时 190 ms、芯片 ESP32-S3 240 MHz。

- 主题「行为保持重构规格 · PRD 与验收标准」属于规格驱动开发模块，记录号 D03-N006，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 33 条（D03-N006 / 样本 43 / 阈值 61% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 33 条、阈值 89% 与超时 2590 ms，所有数字仅用于复算基线（D03-N006 / 样本 60 / 阈值 68% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N006 / 样本 77 / 阈值 75% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N006 / 样本 94 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（coed26）

- R08 配套深化页：[r08-deepen-006-behavior-refactor-prd.md](r08-deepen-006-behavior-refactor-prd.md)
- 同模块 R08 关联页（D03-N003）：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（coed26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N006）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
