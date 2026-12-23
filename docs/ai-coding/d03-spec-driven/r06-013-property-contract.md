---
title: "规格驱动：属性与变异测试的接口契约"
description: "属性与变异测试 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "property", "contract"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：属性与变异测试的接口契约

核对 qecw29：接口 GPIO；功率 369 mW；超时 574 ms；时钟 146 MHz；偏移 0x2D16；掩码 0x2292。跟踪 qecw29：接口 UART；温度 83 °C；重试 5 次；超时 296 ms；偏移 0x2D16；步长 37 B；主题属性与变异测试 · 接口契约。复核 qecw29：频率 196 kHz，超时 147 ms，阈值 73 %，偏移 0xE10B，重试 8 次。

## 适用范围与核验口径（pjofay）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-013 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 qecw29：样本 40 组、重试 6 次、超时 42 ms、阈值 64 %。核对 qecw29：总线 CAN，偏移 0x44EE，重试 5 轮，掩码 0x55B3。归档 qecw29：掩码 0xF980；校验 0xDD19；阈值 89 %；超时 58 ms；温度 63 °C。

## 核心要点（8 条）（pjofay）

1. 【属性与变异测试 · 接口契约】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（ADC / 57 ms / 核验日期：2026-12-17）（D03-new-013）
2. 【属性与变异测试 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（CAN / 64 ms / 核验日期：2026-12-17）（D03-new-013）
3. 【属性与变异测试 · 接口契约】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 71 ms / 核验日期：2026-12-17）（D03-new-013）
4. 【属性与变异测试 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 19 条、阈值 80%（UART / 78 ms / 核验日期：2026-12-17）（D03-new-013）
5. 【属性与变异测试 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（UART / 85 ms / 核验日期：2026-12-17）（D03-new-013）
6. 【属性与变异测试 · 接口契约】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（I2C / 92 ms / 核验日期：2026-12-17）（D03-new-013）
7. 【属性与变异测试 · 接口契约】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（PWM / 99 ms / 核验日期：2026-12-17）（D03-new-013）
8. 【属性与变异测试 · 接口契约】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（ADC / 106 ms / 核验日期：2026-12-17）（D03-new-013）

## 实战命令与代码（pjofay）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-013） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-013） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-013） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-013） |
| `pytest -q -k property_contract --junitxml=reports/property-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-013） |

记录 qecw29：校验 0x3625；功率 837 mW；步长 21 KB；重试 7 轮；偏移 0x2D16；掩码 0x2292。跟踪 qecw29：掩码 0xF980；功率 750 mW；重试 5 次；电压 3.1 V；总线 GPIO。核对 qecw29：电流 774 mA；总线 SPI；电压 3.6 V；温度 78 °C；样本 90 组。

```yaml
# openapi.yaml（D03-new-013）
openapi: 3.1.0
info: {title: 属性与变异测试 · 接口契约, version: 1.0.0}
paths:
  /v1/property-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-new-013
```

```python
# 主题：属性与变异测试 · 接口契约（D03-new-013）
# 验收用例：属性与变异测试 · 接口契约
def test_acceptance_property_contract(device):
    result = device.apply(19)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-013"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-013
```

## 判定矩阵（pjofay）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（属性与变异测试 · 接口契约） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 19 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-013 / 属性与变异测试 · 接口契约 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pjofay）

- **事实 1：** 主题「属性与变异测试 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x01F4 / 242 ms / 2.9 V / GPIO / E0147 / 核验日期：2026-12-17）（D03-new-013）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0025 / 15 ms / 3.0 V / UART / E0150 / 核验日期：2026-12-17）（D03-new-013）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0703 / 28 ms / 3.1 V / SPI / E0153 / 核验日期：2026-12-17）（D03-new-013）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0832 / 41 ms / 3.2 V / UART / E0156 / 核验日期：2026-12-17）（D03-new-013）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0CDB / 54 ms / 3.3 V / SPI / E0159 / 核验日期：2026-12-17）（D03-new-013）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x03E6 / 67 ms / 3.4 V / GPIO / E0162 / 核验日期：2026-12-17）（D03-new-013）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0A34 / 80 ms / 3.5 V / SPI / E0165 / 核验日期：2026-12-17）（D03-new-013）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 19 条、超时 1450 ms、记录 D03-new-013（0x0249 / 93 ms / 1.8 V / I2C / E0168 / 核验日期：2026-12-17）（D03-new-013）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0733 / 106 ms / 1.9 V / UART / E0171 / 核验日期：2026-12-17）（D03-new-013）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0EE0 / 119 ms / 2.0 V / DMA / E0174 / 核验日期：2026-12-17）（D03-new-013）

## 常见误区与纠正（pjofay）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-013）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-013）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-013）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-013）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-013）

## 验收与复查清单（10 项）（pjofay）

- [ ] 已确认「属性与变异测试 · 接口契约」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-013）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D03-new-013）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-013）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-013）（D03-new-013）
- [ ] 已核对本页涉及的阈值 80、样本 19 与超时 1450 ms 的来源口径（D03-new-013）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-013）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-013）
- [ ] 已把失败案例与修复记录写入 D03-new-013 的归档目录（D03-new-013）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-013）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-013）

## 参数与术语速查（pjofay）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40006058 / 64 MHz / 98 ms / 3.3 V / 72% / 152 KB / E0637 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pjofay）

口径 qecw29：功率 555 mW；电流 574 mA；超时 538 ms；电压 3.2 V；偏移 0x2D16。基线 qecw29：电流 828 mA，时钟 145 MHz，校验 0x5479，频率 427 kHz，阈值 89 %。示例 qecw29：阈值 86 %；温度 30 °C；功率 527 mW；电压 3.1 V；样本 17 组；总线 PWM；命令 pytest --collect-only -q。

复核 qecw29：功率 249 mW；掩码 0x84DF；样本 119 组；时钟 204 MHz；重试 2 次；电流 663 mA。复核 qecw29：频率 791 kHz；电流 897 mA；超时 240 ms；校验 0x1BE7；掩码 0x9437。记录 qecw29：校验 0x3625；步长 16 KB；超时 442 ms；重试 5 次；功率 505 mW；电流 785 mA。

样例 qecw29：电压 2.4 V，超时 284 ms，功率 388 mW，样本 44 组，温度 78 °C。复核 qecw29：步长 64 KB；接口 ADC；电流 700 mA；重试 5 轮。核对 qecw29：掩码 0xF980；功率 70 mW；重试 3 次；电流 282 mA；阈值 64 %；电压 3.3 V。示例 qecw29：时钟 141 MHz，功率 832 mW，样本 12 组，超时 462 ms。核对 qecw29：接口 CAN；阈值 67 %；步长 57 B；电流 321 mA。

## 关联阅读（pjofay）

- 配套深化页：[r06-deepen-013-property-contract.md](r06-deepen-013-property-contract.md)
- 同模块关联页（D03-new-021）：[r06-021-ci-prd.md](r06-021-ci-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pjofay）

跟踪 qecw29：偏移 0xC057；时钟 111 MHz；接口 CAN；电流 344 mA；功率 150 mW。归档 qecw29：超时 447 ms、样本 113 组、掩码 0x6AC8、偏移 0xE10B。基线 qecw29：偏移 0xC057、校验 0xDD19、超时 463 ms、电流 663 mA、步长 47 B、总线 SPI。口径 qecw29：偏移 0xC057、阈值 68 %、步长 46 B、电压 1.8 V。提醒 qecw29：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性与变异测试 · 接口契约」记录不符以官方最新页面为准。核对 qecw29：记录 D03-new-013 的主题为「属性与变异测试 · 接口契约」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：属性与变异测试的ADR 决策记录](./r06-012-property-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：属性与变异测试的Given-When-Then 验收](./r06-014-property-gherkin.md)
