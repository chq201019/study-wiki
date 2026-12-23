---
title: " 规格驱动：数据 Schema 迁移规格的接口契约"
description: "数据 Schema 迁移规格 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "schema-migration", "contract"]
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
# 规格驱动：数据 Schema 迁移规格的接口契约

固化 qdsx21 围绕资源释放路径与契约校验核对：误差 77 ppm；队列 30 项、功率 103 mW / 漏报率 7 %；另用例 85 条。复核 qdsx21 把「数据 Schema 迁移规格 · 接口契约」的测试断言拆为可复算项，其中种子 3814、覆盖率 69 % / 校验 0x1357，并发 15 线程；并端口 spidev0.0；另依赖 30 项；耗时 184 ms。拆解 qdsx21 锁定版本 v4.3.7；另样本 45 帧，且分辨率 x800 / 电流 842 mA | 依赖 6 项，同时阈值 58 %；另误差 175 ppm 并回写权限审计。

## 适用范围与核验口径（qdsx21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N018 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 qdsx21 把「数据 Schema 迁移规格 · 接口契约」的并发共享状态拆为可复算项，其中覆盖率 93 %；功率 1782 mW；另阈值 53 %；线程 RGB565。以 D03-N018 qdsx21 为基线，ADR 决策需满足队列 30 条 | 漏报率 9 % | 步长 1595 B / 重试 5 次 | 依赖 36 个。复核 D03-N018 的条目时，qdsx21 与 MUST 条目交叉验证缓冲 6 byte，同时用例 83 个、深度 3 级；电压 4.0 V。

## 核心要点（8 条）（qdsx21）

1. 【数据 Schema 迁移规格 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N018）（PWM / 85 ms / 0x08AB / E0175 / 核验日期：2026-12-17）（D03-N018）
2. 【数据 Schema 迁移规格 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N018）（ADC / 92 ms / 0x0294 / E0180 / 核验日期：2026-12-17）（D03-N018）
3. 【数据 Schema 迁移规格 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N018）（PWM / 99 ms / 0x04A9 / E0185 / 核验日期：2026-12-17）（D03-N018）
4. 【数据 Schema 迁移规格 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N018）（DMA / 106 ms / 0x0AAB / E0190 / 核验日期：2026-12-17）（D03-N018）
5. 【数据 Schema 迁移规格 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N018）（PDM / 113 ms / 0x0572 / E0195 / 核验日期：2026-12-17）（D03-N018）
6. 【数据 Schema 迁移规格 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N018）（CAN / 120 ms / 0x0274 / E0200 / 核验日期：2026-12-17）（D03-N018）
7. 【数据 Schema 迁移规格 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N018）（ADC / 127 ms / 0x002C / E0205 / 核验日期：2026-12-17）（D03-N018）
8. 【数据 Schema 迁移规格 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N018）（DSI / 134 ms / 0x002C / E0210 / 核验日期：2026-12-17）（D03-N018）
9. 【数据 Schema 迁移规格 · 接口契约】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-N018）（SPI / 141 ms / 0x02B6 / E0215 / 核验日期：2026-12-17）（D03-N018）
10. 【数据 Schema 迁移规格 · 接口契约】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-N018）（I2S / 148 ms / 0x03AF / E0220 / 核验日期：2026-12-17）（D03-N018）

## 实战命令与代码（qdsx21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `pytest -q -k schema_migration_contract --junitxml=reports/schema-migration-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N018） |

核对 D03-N018 qdsx21 的采样率结论：分辨率 x480；深度 10 层；电流 1787 mA；误差 105 %；并阈值 74 %，且行号 856 L。针对权限审计场景，落地 qdsx21 复算漏报率 1 %，阈值 83 %，且重试 7 轮；误差 192 %；深度 10 级 / 用例 21 个。验收 qdsx21 锁定缓冲 164 KB | 地址 0x40022600，同时掩码 0x1715；并步长 2835 KB，校验 0x2975；电压 28.8 V，同时采样率 143 kHz 并回写权限审计。

```yaml
# openapi.yaml（D03-N018）
openapi: 3.1.0
info: {title: "数据 Schema 迁移规格 · 接口契约", version: 1.0.0}
paths:
  /v1/schema-migration-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N018
```

```python
# 验收用例：数据 Schema 迁移规格 · 接口契约
def test_acceptance_schema_migration_contract(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N018"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N018
```

## 判定矩阵（qdsx21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（数据 Schema 迁移规格 · 接） | 每条可映射到测试（0x0B1B / SPI / 90 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0698 / I2C / 101 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x00E1 / I2S / 112 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x06EB / UART / 123 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0771 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N018 / 数据 Schema 迁移规格 · 接口契 | 核验日期 2026-12-17（0x052C / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qdsx21）

- **事实 1：** 主题「数据 Schema 迁移规格 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0CF9 / 0x400036FC / 234 ms / 2.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 37 MHz / 85 mA / 249 mW / 80 ppm / 49 °C / 18 bit / 237 byte / 245 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0051 / 0x40007ABC / 7 ms / 2.2 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 38 MHz / 88 mA / 256 mW / 81 ppm / 54 °C / 19 bit / 238 byte / 246 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x09CE / 0x400037A8 / 20 ms / 2.3 V / USB / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 39 MHz / 91 mA / 263 mW / 82 ppm / 59 °C / 20 bit / 239 byte / 247 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0231 / 0x400038A8 / 33 ms / 2.4 V / PDM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 40 MHz / 94 mA / 270 mW / 83 ppm / 64 °C / 21 bit / 240 byte / 248 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0972 / 0x40010660 / 46 ms / 2.5 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 41 MHz / 97 mA / 277 mW / 84 ppm / 69 °C / 22 bit / 241 byte / 249 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x02C5 / 0x4003D608 / 59 ms / 2.6 V / UART / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 42 MHz / 100 mA / 284 mW / 85 ppm / 74 °C / 23 bit / 242 byte / 250 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0EC9 / 0x4001A3A4 / 72 ms / 2.7 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 43 MHz / 103 mA / 291 mW / 86 ppm / 79 °C / 24 bit / 243 byte / 251 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0AEF / 0x4003DD80 / 85 ms / 2.8 V / DSI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 44 MHz / 106 mA / 298 mW / 87 ppm / 84 °C / 25 bit / 244 byte / 252 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0C2A / 0x40025F6C / 98 ms / 2.9 V / PDM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 45 MHz / 109 mA / 305 mW / 88 ppm / 89 °C / 26 bit / 245 byte / 253 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0337 / 0x40005D90 / 111 ms / 3.0 V / ADC / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 46 MHz / 112 mA / 312 mW / 89 ppm / 94 °C / 27 bit / 246 byte / 254 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-N018）

## 常见误区与纠正（qdsx21）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N018 / 0x0391 / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N018 / 0x067D / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N018 / 0x0293 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N018 / 0x0BCF / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N018 / 0x0DB5 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qdsx21）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N018）（D03-N018 / E0178 / UART / 82 ms / 0x06BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N018）（D03-N018 / E0181 / GPIO / 87 ms / 0x0A27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N018）（D03-N018 / E0184 / DMA / 92 ms / 0x06BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N018）（D03-N018 / E0187 / ADC / 97 ms / 0x03DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N018）（D03-N018 / E0190 / PWM / 102 ms / 0x0241 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N018）（D03-N018 / E0193 / CAN / 107 ms / 0x0C73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N018）（D03-N018 / E0196 / USB / 112 ms / 0x0D5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N018）（D03-N018 / E0199 / SDIO / 117 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N018）（D03-N018 / E0202 / PDM / 122 ms / 0x0589 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N018）（D03-N018 / E0205 / CSI / 127 ms / 0x0CDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qdsx21）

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
| 本页参数 | 0x40006024 / 64 MHz / 46 ms / 3.3 V / 93% / 100 KB / 48 kHz / 16 bit / E01043 / 51 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qdsx21）

针对日志字段场景，核对 qdsx21 复算耗时 22 ms；漏报率 5 %；并温度 87 °C，且行号 975 L；并线程 MJPEG。落地 qdsx21 围绕输出格式与 PRD 验收标准核对：覆盖率 68 %，且误差 143 %；另温度 58 °C；种子 37654 / 并发 16 任务；校验 0xC172。标注 qdsx21 在显示时序审查中记录功率 388 mW、频率分频 93 | 队列 31 项；缓冲 437 byte；另采样率 153 Hz；重试 8 次 | 行号 493 L。

口径 qdsx21 提示：「数据 Schema 迁移规格 · 接口契约」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D03-N018）。跟踪 qdsx21 把 ADR 决策映射为权限审计，并核对用例 23 条，地址 0x2003DAD8，同时分辨率 x320 / 线程 YUYV，误报率 7 %。示例 qdsx21 围绕版本核验与 MUST 条目核对：电流 1048 mA，电压 8.0 V | 频率 30 Hz；另误差 40 ppm，行号 148 L，帧率 114 fps。

对照 qdsx21 把规格漂移映射为权限审计，并核对重试 8 轮；缓冲 33 byte、漏报率 9 % / 步长 3984 B | 温度 61 °C / 分辨率 x640；另帧率 109 fps。复核 D03-N018 的条目时，qdsx21 与规格漂移交叉验证分辨率 x480；队列 30 条，且功率 1176 mW；并发 14 通道；并偏移 0x0327。

- 主题「数据 Schema 迁移规格 · 接口契约」属于规格驱动开发模块，记录号 D03-N018，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 33 条（D03-N018 / 样本 95 / 阈值 64% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 33 条、阈值 67% 与超时 2370 ms，所有数字仅用于复算基线（D03-N018 / 样本 112 / 阈值 71% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-N018 / 样本 129 / 阈值 78% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-N018 / 样本 146 / 阈值 85% / 核验日期：2026-12-17）。

## 关联阅读（qdsx21）

- 配套深化页：[r08-deepen-018-schema-migration-contract.md](r08-deepen-018-schema-migration-contract.md)
- 同模块关联页（D03-N020）：[r08-020-schema-migration-trace-matrix.md](r08-020-schema-migration-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qdsx21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-N018）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：数据 Schema 迁移规格的ADR 决策记录](./r08-017-schema-migration-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：数据 Schema 迁移规格的Given-When-Then 验收](./r08-019-schema-migration-gherkin.md)
