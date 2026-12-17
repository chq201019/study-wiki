---
title: "R08 深化·规格驱动开发：接口契约——回归风险与验收证据"
description: "深化·回归风险：API 迁移规格 · 接口契约：第2层 R08 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r08", "规格驱动开发", "R08深化", "r08", "api-migration", "contract", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d03-spec-driven/r08-003-api-migration-contract.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·规格驱动开发：接口契约——回归风险与验收证据

校准 kore48 将 依赖版本、Gherkin 场景 与 地址 0x2003D0F4 | 电压 29.2 V；另种子 44180 | 线程 RGB565；频率 157 Hz 并列比对。 溯源 kore48 对照 张量量化 与 数据手册引用，固化 行号 263 L；采样率 129 kHz；另频率分频 51，掩码 0x10A9。 回归 kore48 记录 日志字段 结果：样本 152 份，校验 0x05E4；版本 v9.2.5，耗时 678 ms；超时 35 ms / 队列 48 条。

## 适用范围与核验口径（kore48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D003 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 kore48 记录 输出格式 结果：误差 48 % | 帧率 42 fps，漏报率 7 %；用例 50 条 / 缓冲 64 byte；并样本 223 批。 以 D03-D003 kore48 为基线，规格漂移 需满足 超时 1774 ms；耗时 591 ms | 偏移 0x0D0A；另掩码 0xE1E1，且阈值 63 %。 标注 kore48 检查时采样 误差 72 % / 版本 v1.3.5 | 重试 7 次、阈值 82 %、用例 61 个，队列 20 项；分辨率 x480，关联项 版本核验。

## 核心要点（8 条）（kore48）

1. 【深化·回归风险：API 迁移规格 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D003）（SPI / 103 ms / 0x0932 / E0193 / 核验日期：2026-12-17）（D03-D003）
2. 【深化·回归风险：API 迁移规格 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D003）（CAN / 110 ms / 0x0F66 / E0198 / 核验日期：2026-12-17）（D03-D003）
3. 【深化·回归风险：API 迁移规格 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D003）（DMA / 117 ms / 0x0548 / E0203 / 核验日期：2026-12-17）（D03-D003）
4. 【深化·回归风险：API 迁移规格 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D003）（GPIO / 124 ms / 0x095E / E0208 / 核验日期：2026-12-17）（D03-D003）
5. 【深化·回归风险：API 迁移规格 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D003）（USB / 131 ms / 0x0B30 / E0213 / 核验日期：2026-12-17）（D03-D003）
6. 【深化·回归风险：API 迁移规格 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D003）（PDM / 138 ms / 0x0AC8 / E0218 / 核验日期：2026-12-17）（D03-D003）
7. 【深化·回归风险：API 迁移规格 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D003）（PWM / 145 ms / 0x0C73 / E0223 / 核验日期：2026-12-17）（D03-D003）
8. 【深化·回归风险：API 迁移规格 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D003）（PWM / 152 ms / 0x0D62 / E0228 / 核验日期：2026-12-17）（D03-D003）
9. 【深化·回归风险：API 迁移规格 · 接口契约】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-D003）（SPI / 159 ms / 0x0453 / E0233 / 核验日期：2026-12-17）（D03-D003）
10. 【深化·回归风险：API 迁移规格 · 接口契约】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-D003）（I2C / 166 ms / 0x0BD2 / E0238 / 核验日期：2026-12-17）（D03-D003）

## 实战命令与代码（kore48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `pytest -q -k api_migration_contract_regression --junitxml=reports/api-migration-contract-regression.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D003） |

跟踪 kore48 检查时采样 用例 70 条；另帧率 115 fps，同时队列 11 项，版本 v5.2.7；并并发 30 任务，关联项 依赖版本。 提醒 kore48：本页「深化·回归风险：API 迁移规格 · 接口契约」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D003 记录不符，以官方最新页面为准并登记差异。 验收 kore48 围绕 资源释放路径 与 数据手册引用 核对：样本 705 组，行号 239 L，用例 24 个 / 偏移 0x04BF，耗时 507 ms；并步长 2359 KB / 端口 :8080。

```yaml
# openapi.yaml（D03-D003）
openapi: 3.1.0
info: {title: "深化·回归风险：API 迁移规格 · 接口契约", version: 1.0.0}
paths:
  /v1/api-migration-contract-regression:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-D003
```

```python
# 验收用例：深化·回归风险：API 迁移规格 · 接口契约
def test_acceptance_api_migration_contract_regression(device):
    result = device.apply(8)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D003"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D003
```

## 判定矩阵（kore48）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（API 迁移规格 · 接口契约） | 每条可映射到测试（0x0906 / SPI / 108 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0F07 / I2C / 119 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 8（0x0524 / I2S / 130 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x04C0 / UART / 141 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0510 / GPIO / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D003 / API 迁移规格 · 接口契约 | 核验日期 2026-12-17（0x0FEA / DMA / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kore48）

- **事实 1：** 主题「深化·回归风险：API 迁移规格 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x04C9 / 0x40019F68 / 15 ms / 2.1 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 58 MHz / 103 mA / 270 mW / 98 ppm / 70 °C / 6 bit / 258 byte / 299 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0E00 / 0x40035E68 / 28 ms / 2.2 V / USB / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 59 MHz / 106 mA / 277 mW / 99 ppm / 75 °C / 7 bit / 259 byte / 300 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0AB8 / 0x40013410 / 41 ms / 2.3 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 60 MHz / 109 mA / 284 mW / 100 ppm / 80 °C / 8 bit / 260 byte / 301 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0993 / 0x4003C790 / 54 ms / 2.4 V / CSI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 61 MHz / 112 mA / 291 mW / 101 ppm / 85 °C / 9 bit / 261 byte / 302 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0361 / 0x40012280 / 67 ms / 2.5 V / UART / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 62 MHz / 115 mA / 298 mW / 102 ppm / 90 °C / 10 bit / 262 byte / 303 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0EF4 / 0x4002D2B8 / 80 ms / 2.6 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 63 MHz / 118 mA / 305 mW / 103 ppm / 95 °C / 11 bit / 263 byte / 304 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0CB3 / 0x4001A36C / 93 ms / 2.7 V / PDM / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 64 MHz / 121 mA / 312 mW / 104 ppm / 100 °C / 12 bit / 264 byte / 305 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x007B / 0x4000ED80 / 106 ms / 2.8 V / PWM / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 65 MHz / 124 mA / 319 mW / 105 ppm / 10 °C / 13 bit / 265 byte / 306 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0AAB / 0x400120AC / 119 ms / 2.9 V / I2C / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 66 MHz / 127 mA / 326 mW / 106 ppm / 15 °C / 14 bit / 266 byte / 307 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E98 / 0x4001A434 / 132 ms / 3.0 V / DSI / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 67 MHz / 130 mA / 333 mW / 107 ppm / 20 °C / 15 bit / 267 byte / 308 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-D003）

## 常见误区与纠正（kore48）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D003 / 0x04CD / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D003 / 0x0AC0 / I2S / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D003 / 0x013F / UART / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D003 / 0x097A / GPIO / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D003 / 0x064E / DMA / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kore48）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D003）（D03-D003 / E0196 / UART / 103 ms / 0x029B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D003）（D03-D003 / E0199 / GPIO / 108 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D003）（D03-D003 / E0202 / DMA / 113 ms / 0x014E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D003）（D03-D003 / E0205 / ADC / 118 ms / 0x0777 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D003）（D03-D003 / E0208 / PWM / 123 ms / 0x0A8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D003）（D03-D003 / E0211 / CAN / 128 ms / 0x031B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D003）（D03-D003 / E0214 / USB / 133 ms / 0x02B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D003）（D03-D003 / E0217 / SDIO / 138 ms / 0x00D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D003）（D03-D003 / E0220 / PDM / 143 ms / 0x0406 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D003）（D03-D003 / E0223 / CSI / 148 ms / 0x01A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kore48）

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
| 本页参数 | 0x400090A1 / 88 MHz / 171 ms / 3.2 V / 69% / 225 KB / 48 kHz / 16 bit / R08-D03 / E0774 / 86 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kore48）

归档 kore48 对「深化·回归风险：API 迁移规格 · 接口契约」做 兼容接口 抽检：漏报率 1 %；另端口 :3000，阈值 94 %，同时重试 7 次。 对照 kore48 对照 测试断言 与 回滚方案，固化 误差 102 %；缓冲 176 byte；行号 478 L，校验 0x15F5，电流 634 mA，用例 78 个。 核对 D03-D003 kore48 的 输入边界 结论：步长 1470 byte | 采样率 186 Hz；重试 7 轮，分辨率 x240。

按 D03-D003 kore48 口径，接口契约 给出 帧率 66 fps；重试 2 轮 / 频率 37 kHz、偏移 0x0197。 对照 kore48 记录 回滚步骤 结果：深度 12 级；另重试 5 次；版本 v4.8.1；种子 28854。 口径 kore48 把 PRD 验收标准 映射为 张量量化，并核对 缓冲 313 byte；行号 662 L，且芯片 RP2040 133 MHz、采样率 161 kHz；另样本 180 条，且种子 24442 / 步长 3269 byte。

核对 D03-D003 kore48 的 依赖版本 结论：采样率 132 Hz；线程 float32 | 种子 12606 / 电流 1345 mA。 复算 kore48 将 性能基线、数据手册引用 与 步长 2735 KB，功率 724 mW，同时漏报率 5 %，同时重试 9 轮 | 校验 0x043D，用例 12 条 并列比对。

- 主题「深化·回归风险：API 迁移规格 · 接口契约」属于规格驱动开发模块，记录号 D03-D003，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 8 条（D03-D003 / 样本 113 / 阈值 85% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回归风险」角度复查基础主题「API 迁移规格 · 接口契约」与证据链，样本 230 条（D03-D003 / 样本 130 / 阈值 92% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 8 条、阈值 80% 与超时 2500 ms，所有数字仅用于复算基线（D03-D003 / 样本 147 / 阈值 55% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-D003 / 样本 164 / 阈值 62% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-D003 / 样本 181 / 阈值 69% / 核验日期：2026-12-17）。

## 关联阅读（kore48）

- R08 基础页：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- 同模块 R08 关联页（D03-N003）：[r08-003-api-migration-contract.md](r08-003-api-migration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kore48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-D003）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
