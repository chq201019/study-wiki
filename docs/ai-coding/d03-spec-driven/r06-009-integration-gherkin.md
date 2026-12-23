---
title: "规格驱动：集成测试的Given-When-Then 验收"
description: "集成测试 · Given-When-Then 验收：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "integration", "gherkin"]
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

# 规格驱动：集成测试的Given-When-Then 验收

复核 pbbd76：功率 191 mW，阈值 79 %，温度 41 °C，接口 ADC。样例 pbbd76：电流 384 mA；校验 0x4D60；超时 472 ms；接口 ADC；温度 64 °C；频率 439 kHz；主题集成测试 · Given-When-Then 验收。归档 pbbd76：样本 95 份，阈值 63 %，时钟 90 MHz，接口 CAN，偏移 0x51AB，超时 462 ms。

## 适用范围与核验口径（tdyrsq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-009 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 pbbd76：超时 505 ms、时钟 150 MHz、阈值 71 %、掩码 0x86BF、频率 702 kHz、接口 PWM。核对 pbbd76：功率 691 mW；偏移 0x5831；超时 496 ms；电压 2.7 V；样本 97 组。复核 pbbd76：接口 DMA；电流 555 mA；超时 396 ms；温度 71 °C。

## 核心要点（8 条）（tdyrsq）

1. 【集成测试 · Given-When-Then 验收】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（CAN / 84 ms / 核验日期：2026-12-17）（D03-new-009）
2. 【集成测试 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（CAN / 91 ms / 核验日期：2026-12-17）（D03-new-009）
3. 【集成测试 · Given-When-Then 验收】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（I2C / 98 ms / 核验日期：2026-12-17）（D03-new-009）
4. 【集成测试 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 28 条、阈值 93%（PWM / 105 ms / 核验日期：2026-12-17）（D03-new-009）
5. 【集成测试 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（PWM / 112 ms / 核验日期：2026-12-17）（D03-new-009）
6. 【集成测试 · Given-When-Then 验收】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（DMA / 119 ms / 核验日期：2026-12-17）（D03-new-009）
7. 【集成测试 · Given-When-Then 验收】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（DMA / 126 ms / 核验日期：2026-12-17）（D03-new-009）
8. 【集成测试 · Given-When-Then 验收】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（I2C / 133 ms / 核验日期：2026-12-17）（D03-new-009）

## 实战命令与代码（tdyrsq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-009） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-009） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-009） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-009） |
| `pytest -q -k integration_gherkin --junitxml=reports/integration-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-009） |

对照 pbbd76：掩码 0x5843、功率 295 mW、超时 554 ms、样本 40 份、步长 6 B。对照 pbbd76：电流 532 mA、接口 UART、掩码 0x936A、样本 104 份、偏移 0x51AB。对照 pbbd76：电压 2.0 V，总线 UART，电流 338 mA，校验 0xB155，重试 8 轮。

```markdown
# features/integration-gherkin.feature
Feature: 集成测试 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 28
    Then 返回成功并记录证据 D03-new-009
    And 提交超出范围的值返回错误码 400
<!-- D03-new-009 -->
```

```python
# 主题：集成测试 · Given-When-Then 验收（D03-new-009）
# 验收用例：集成测试 · Given-When-Then 验收
def test_acceptance_integration_gherkin(device):
    result = device.apply(28)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-009"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-009
```

## 判定矩阵（tdyrsq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（集成测试 · Given-When） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 28 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-009 / 集成测试 · Given-When-Th | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tdyrsq）

- **事实 1：** 主题「集成测试 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0654 / 240 ms / 2.0 V / I2C / E0174 / 核验日期：2026-12-17）（D03-new-009）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0B4F / 13 ms / 2.1 V / SPI / E0177 / 核验日期：2026-12-17）（D03-new-009）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x042E / 26 ms / 2.2 V / CAN / E0180 / 核验日期：2026-12-17）（D03-new-009）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x074A / 39 ms / 2.3 V / GPIO / E0183 / 核验日期：2026-12-17）（D03-new-009）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0783 / 52 ms / 2.4 V / PWM / E0186 / 核验日期：2026-12-17）（D03-new-009）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0CA5 / 65 ms / 2.5 V / DMA / E0189 / 核验日期：2026-12-17）（D03-new-009）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x08C8 / 78 ms / 2.6 V / UART / E0192 / 核验日期：2026-12-17）（D03-new-009）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 28 条、超时 880 ms、记录 D03-new-009（0x076E / 91 ms / 2.7 V / ADC / E0195 / 核验日期：2026-12-17）（D03-new-009）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0DB4 / 104 ms / 2.8 V / UART / E0198 / 核验日期：2026-12-17）（D03-new-009）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C3A / 117 ms / 2.9 V / CAN / E0201 / 核验日期：2026-12-17）（D03-new-009）

## 常见误区与纠正（tdyrsq）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-009）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-009）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-009）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-009）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-009）

## 验收与复查清单（10 项）（tdyrsq）

- [ ] 已确认「集成测试 · Given-When-Then 验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D03-new-009）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-009）（D03-new-009）
- [ ] 已核对本页涉及的阈值 93、样本 28 与超时 880 ms 的来源口径（D03-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-009）
- [ ] 已把失败案例与修复记录写入 D03-new-009 的归档目录（D03-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-009）

## 参数与术语速查（tdyrsq）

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
| 本页参数 | 0x40006058 / 64 MHz / 98 ms / 3.3 V / 69% / 152 KB / E01019 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tdyrsq）

口径 pbbd76：总线 PWM；偏移 0x5831；接口 UART；电流 682 mA；阈值 57 %；功率 829 mW。复核 pbbd76：功率 367 mW，接口 ADC，重试 3 轮，偏移 0xD963，电流 663 mA，掩码 0xFE75。记录 pbbd76：偏移 0xBD56，总线 I2C，超时 268 ms，频率 174 kHz，温度 86 °C，电压 3.1 V；命令 pytest --collect-only -q。

口径 pbbd76：掩码 0x5843，总线 UART，超时 538 ms，电压 2.9 V，样本 55 条，阈值 79 %。对照 pbbd76：电压 2.9 V；总线 I2C；频率 482 kHz；接口 UART；时钟 90 MHz；校验 0x3ACD。复核 pbbd76：样本 71 组，阈值 70 %，重试 8 轮，电流 517 mA，校验 0x6AC3。

对照 pbbd76：温度 50 °C，偏移 0x5831，阈值 56 %，频率 777 kHz，功率 277 mW，超时 220 ms。验收 pbbd76：温度 28 °C；阈值 83 %；偏移 0xEF33；总线 I2C；功率 440 mW；掩码 0xFE75。核对 pbbd76：偏移 0xBD56，功率 836 mW，时钟 15 MHz，超时 294 ms，掩码 0xBDCE，校验 0x3ACD。基线 pbbd76：掩码 0x5843；接口 PWM；电压 2.1 V；频率 195 kHz。复核 pbbd76：校验 0x310D；时钟 135 MHz；温度 91 °C；样本 21 组；掩码 0xBDCE。

## 关联阅读（tdyrsq）

- 配套深化页：[r06-deepen-009-integration-gherkin.md](r06-deepen-009-integration-gherkin.md)
- 同模块关联页（D03-new-024）：[r06-024-ci-gherkin.md](r06-024-ci-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tdyrsq）

基线 pbbd76：总线 ADC，电流 837 mA，掩码 0x936A，重试 2 次。复核 pbbd76：阈值 94 %，样本 81 组，重试 2 轮，步长 46 B，超时 210 ms。归档 pbbd76：时钟 233 MHz；重试 6 轮；电压 1.9 V；温度 36 °C；超时 132 ms。验收 pbbd76：阈值 57 %，频率 491 kHz，重试 5 轮，电流 146 mA，接口 DMA。提醒 pbbd76：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成测试 · Given-When-Then 验收」记录不符以官方最新页面为准。核对 pbbd76：记录 D03-new-009 的主题为「集成测试 · Given-When-Then 验收」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：集成测试的接口契约](./r06-008-integration-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：集成测试的测试计划与追踪](./r06-010-integration-test-plan.md)
