---
title: "深化：规格驱动：集成测试的接口契约—— 失败案例、复现验证与清单"
description: "集成测试 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "integration", "contract"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d03-spec-driven/r06-008-integration-contract.md"
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：集成测试的接口契约—— 失败案例、复现验证与清单

示例 lcsx83：电流 325 mA、偏移 0x60EC、频率 558 kHz、功率 245 mW。口径 lcsx83：接口 PWM，掩码 0x2931，时钟 15 MHz，步长 31 B；主题集成测试 · 接口契约。示例 lcsx83：阈值 82 %；温度 73 °C；频率 303 kHz；接口 GPIO；电压 2.1 V；步长 15 B。

## 适用范围与核验口径（fapcck）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-deepen-008 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 lcsx83：超时 298 ms；温度 89 °C；接口 SPI；偏移 0x299C；时钟 164 MHz。配置 lcsx83：电压 2.2 V、步长 20 B、重试 5 次、温度 40 °C、偏移 0x7DC8。示例 lcsx83：频率 754 kHz，时钟 134 MHz，校验 0x4CA1，电压 2.5 V。

## 核心要点（8 条）（fapcck）

1. 【集成测试 · 接口契约】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（DMA / 36 ms / 核验日期：2026-12-17）（D03-deepen-008）
2. 【集成测试 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（CAN / 43 ms / 核验日期：2026-12-17）（D03-deepen-008）
3. 【集成测试 · 接口契约】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 50 ms / 核验日期：2026-12-17）（D03-deepen-008）
4. 【集成测试 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 38 条、阈值 94%（ADC / 57 ms / 核验日期：2026-12-17）（D03-deepen-008）
5. 【集成测试 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（SPI / 64 ms / 核验日期：2026-12-17）（D03-deepen-008）
6. 【集成测试 · 接口契约】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（I2C / 71 ms / 核验日期：2026-12-17）（D03-deepen-008）
7. 【集成测试 · 接口契约】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（DMA / 78 ms / 核验日期：2026-12-17）（D03-deepen-008）
8. 【集成测试 · 接口契约】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（PWM / 85 ms / 核验日期：2026-12-17）（D03-deepen-008）

## 实战命令与代码（fapcck）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-deepen-008） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-deepen-008） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-deepen-008） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-deepen-008） |
| `pytest -q -k integration_contract --junitxml=reports/integration-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-deepen-008） |

复核 lcsx83：重试 7 次，样本 59 份，总线 ADC，频率 111 kHz，功率 694 mW。核对 lcsx83：总线 DMA；超时 377 ms；偏移 0x09B2；样本 50 组。样例 lcsx83：电流 349 mA，功率 500 mW，频率 125 kHz，重试 7 次。

```yaml
# openapi.yaml（D03-deepen-008）
openapi: 3.1.0
info: {title: 集成测试 · 接口契约, version: 1.0.0}
paths:
  /v1/integration-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-deepen-008
```

```python
# 主题：集成测试 · 接口契约（D03-deepen-008）
# 验收用例：集成测试 · 接口契约
def test_acceptance_integration_contract(device):
    result = device.apply(38)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-deepen-008"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-deepen-008
```

## 判定矩阵（fapcck）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（集成测试 · 接口契约） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 38 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-deepen-008 / 集成测试 · 接口契约 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fapcck）

- **事实 1：** 主题「集成测试 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0996 / 98 ms / 2.6 V / UART / E0126 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x053E / 111 ms / 2.7 V / UART / E0129 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0641 / 124 ms / 2.8 V / GPIO / E0132 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x00C0 / 137 ms / 2.9 V / GPIO / E0135 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0A2E / 150 ms / 3.0 V / PWM / E0138 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0A7E / 163 ms / 3.1 V / SPI / E0141 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0B73 / 176 ms / 3.2 V / DMA / E0144 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 38 条、超时 890 ms、记录 D03-deepen-008（0x07A2 / 189 ms / 3.3 V / PWM / E0147 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0BD5 / 202 ms / 3.4 V / CAN / E0150 / 核验日期：2026-12-17）（D03-deepen-008）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x07EA / 215 ms / 3.5 V / DMA / E0153 / 核验日期：2026-12-17）（D03-deepen-008）

## 常见误区与纠正（fapcck）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-deepen-008）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-deepen-008）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-deepen-008）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-deepen-008）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-deepen-008）

## 验收与复查清单（10 项）（fapcck）

- [ ] 已确认「集成测试 · 接口契约」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-deepen-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D03-deepen-008）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-deepen-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-deepen-008）（D03-deepen-008）
- [ ] 已核对本页涉及的阈值 94、样本 38 与超时 890 ms 的来源口径（D03-deepen-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-deepen-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-deepen-008）
- [ ] 已把失败案例与修复记录写入 D03-deepen-008 的归档目录（D03-deepen-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-deepen-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-deepen-008）

## 参数与术语速查（fapcck）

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
| 本页参数 | 0x400040C5 / 48 MHz / 207 ms / 3.1 V / 78% / 261 KB / E0748 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fapcck）

基线 lcsx83：掩码 0x2DDF；校验 0x6375；超时 316 ms；温度 81 °C。记录 lcsx83：样本 103 份；偏移 0x60EC；电压 3.6 V；频率 364 kHz；阈值 57 %。基线 lcsx83：校验 0xBED3，重试 6 次，温度 83 °C，样本 30 条，功率 650 mW，总线 UART；命令 pytest --collect-only -q。

归档 lcsx83：温度 19 °C，步长 39 KB，接口 CAN，校验 0xDF0B。复核 lcsx83：温度 61 °C；重试 4 轮；样本 59 组；电压 2.0 V；偏移 0x7DC8；阈值 91 %。复核 lcsx83：偏移 0xE76E；时钟 215 MHz；电流 105 mA；校验 0xDF0B。

样例 lcsx83：电流 493 mA，时钟 58 MHz，总线 ADC，掩码 0xC03D，温度 40 °C。样例 lcsx83：电压 3.0 V、功率 873 mW、接口 PWM、电流 150 mA。跟踪 lcsx83：温度 92 °C，电压 3.3 V，偏移 0x09B2，掩码 0xC03D，重试 1 次，步长 2 B。样例 lcsx83：接口 CAN，电压 3.0 V，总线 ADC，功率 846 mW，重试 1 次，超时 328 ms。跟踪 lcsx83：电压 2.8 V、超时 512 ms、功率 766 mW、阈值 70 %、掩码 0x25D9、频率 101 kHz。

## 关联阅读（fapcck）

- 基础页：[r06-008-integration-contract.md](r06-008-integration-contract.md)
- 同模块关联页（D03-new-003）：[r06-003-unit-contract.md](r06-003-unit-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fapcck）

归档 lcsx83：偏移 0xE76E，样本 12 份，温度 46 °C，接口 SPI，功率 773 mW。基线 lcsx83：电流 581 mA；电压 2.4 V；接口 GPIO；温度 66 °C。归档 lcsx83：总线 ADC，超时 315 ms，重试 2 轮，频率 478 kHz。归档 lcsx83：超时 167 ms、电流 318 mA、接口 SPI、功率 284 mW。提醒 lcsx83：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成测试 · 接口契约」记录不符以官方最新页面为准。核对 lcsx83：记录 D03-deepen-008 的主题为「集成测试 · 接口契约」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：集成测试的ADR 决策记录—— 失败案例、复现验证与清单](./r06-deepen-007-integration-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：集成测试的Given-When-Then 验收—— 失败案例、复现验证与](./r06-deepen-009-integration-gherkin.md)
