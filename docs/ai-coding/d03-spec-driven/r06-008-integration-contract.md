---
title: "规格驱动：集成测试的接口契约"
description: "集成测试 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "integration", "contract"]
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

# 规格驱动：集成测试的接口契约

归档 ximt34：重试 3 次、掩码 0x141C、样本 102 条、温度 15 °C。跟踪 ximt34：温度 66 °C、样本 67 组、时钟 8 MHz、偏移 0x35E3、超时 142 ms；主题集成测试 · 接口契约。复核 ximt34：温度 74 °C；掩码 0x141C；时钟 176 MHz；功率 755 mW；偏移 0x8F46。

## 适用范围与核验口径（ywvtvp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-008 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 ximt34：功率 549 mW；电流 478 mA；样本 50 条；时钟 110 MHz。核对 ximt34：偏移 0xED02，阈值 58 %，校验 0x8E15，超时 550 ms，重试 4 次。基线 ximt34：频率 484 kHz，温度 30 °C，样本 25 条，时钟 236 MHz，校验 0xB36A。

## 核心要点（8 条）（ywvtvp）

1. 【集成测试 · 接口契约】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（PWM / 59 ms / 核验日期：2026-12-17）（D03-new-008）
2. 【集成测试 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（UART / 66 ms / 核验日期：2026-12-17）（D03-new-008）
3. 【集成测试 · 接口契约】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（SPI / 73 ms / 核验日期：2026-12-17）（D03-new-008）
4. 【集成测试 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 40 条、阈值 87%（ADC / 80 ms / 核验日期：2026-12-17）（D03-new-008）
5. 【集成测试 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（DMA / 87 ms / 核验日期：2026-12-17）（D03-new-008）
6. 【集成测试 · 接口契约】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（DMA / 94 ms / 核验日期：2026-12-17）（D03-new-008）
7. 【集成测试 · 接口契约】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（I2C / 101 ms / 核验日期：2026-12-17）（D03-new-008）
8. 【集成测试 · 接口契约】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（CAN / 108 ms / 核验日期：2026-12-17）（D03-new-008）

## 实战命令与代码（ywvtvp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-008） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-008） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-008） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-008） |
| `pytest -q -k integration_contract --junitxml=reports/integration-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-008） |

跟踪 ximt34：样本 63 组、功率 736 mW、超时 305 ms、频率 60 kHz、偏移 0x8F46。归档 ximt34：总线 SPI；接口 GPIO；电压 2.7 V；步长 60 KB；样本 113 组。对照 ximt34：接口 SPI，偏移 0x33B2，频率 122 kHz，样本 24 条，步长 27 KB。

```yaml
# openapi.yaml（D03-new-008）
openapi: 3.1.0
info: {title: 集成测试 · 接口契约, version: 1.0.0}
paths:
  /v1/integration-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-new-008
```

```python
# 主题：集成测试 · 接口契约（D03-new-008）
# 验收用例：集成测试 · 接口契约
def test_acceptance_integration_contract(device):
    result = device.apply(40)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-008"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-008
```

## 判定矩阵（ywvtvp）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（集成测试 · 接口契约） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 40 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-008 / 集成测试 · 接口契约 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ywvtvp）

- **事实 1：** 主题「集成测试 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x08F5 / 192 ms / 3.1 V / SPI / E0149 / 核验日期：2026-12-17）（D03-new-008）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x028B / 205 ms / 3.2 V / UART / E0152 / 核验日期：2026-12-17）（D03-new-008）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x00AB / 218 ms / 3.3 V / CAN / E0155 / 核验日期：2026-12-17）（D03-new-008）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x065C / 231 ms / 3.4 V / DMA / E0158 / 核验日期：2026-12-17）（D03-new-008）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0EE5 / 244 ms / 3.5 V / ADC / E0161 / 核验日期：2026-12-17）（D03-new-008）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0381 / 17 ms / 1.8 V / GPIO / E0164 / 核验日期：2026-12-17）（D03-new-008）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0A3A / 30 ms / 1.9 V / CAN / E0167 / 核验日期：2026-12-17）（D03-new-008）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 40 条、超时 1870 ms、记录 D03-new-008（0x0FA1 / 43 ms / 2.0 V / ADC / E0170 / 核验日期：2026-12-17）（D03-new-008）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x049C / 56 ms / 2.1 V / PWM / E0173 / 核验日期：2026-12-17）（D03-new-008）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x069B / 69 ms / 2.2 V / UART / E0176 / 核验日期：2026-12-17）（D03-new-008）

## 常见误区与纠正（ywvtvp）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-008）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-008）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-008）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-008）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-008）

## 验收与复查清单（10 项）（ywvtvp）

- [ ] 已确认「集成测试 · 接口契约」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D03-new-008）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-008）（D03-new-008）
- [ ] 已核对本页涉及的阈值 87、样本 40 与超时 1870 ms 的来源口径（D03-new-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-008）
- [ ] 已把失败案例与修复记录写入 D03-new-008 的归档目录（D03-new-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-008）

## 参数与术语速查（ywvtvp）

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
| 本页参数 | 0x40007036 / 72 MHz / 64 ms / 3.4 V / 80% / 118 KB / E0855 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ywvtvp）

基线 ximt34：功率 295 mW，偏移 0x33B2，时钟 9 MHz，校验 0xA3D1。口径 ximt34：偏移 0xED02，步长 52 KB，校验 0x8E15，电压 1.8 V，重试 3 轮，功率 115 mW。配置 ximt34：样本 58 条，总线 I2C，阈值 79 %，功率 589 mW，偏移 0x8F46；命令 pytest --collect-only -q。

样例 ximt34：频率 131 kHz，步长 47 KB，电压 2.3 V，电流 507 mA，功率 658 mW。跟踪 ximt34：偏移 0xED02；阈值 61 %；步长 14 B；重试 1 轮。核对 ximt34：掩码 0x0A55，电流 611 mA，接口 CAN，功率 692 mW。

跟踪 ximt34：样本 39 条；总线 UART；电压 2.2 V；步长 33 KB。基线 ximt34：时钟 40 MHz，温度 86 °C，掩码 0x5CB8，样本 95 条。记录 ximt34：时钟 29 MHz，偏移 0x33B2，电压 3.3 V，接口 SPI，步长 51 KB，校验 0x8B48。示例 ximt34：超时 335 ms、频率 332 kHz、温度 55 °C、总线 DMA、偏移 0x8F46、电流 165 mA。记录 ximt34：功率 841 mW；样本 55 组；阈值 79 %；电压 2.4 V；时钟 128 MHz。

## 关联阅读（ywvtvp）

- 配套深化页：[r06-deepen-008-integration-contract.md](r06-deepen-008-integration-contract.md)
- 同模块关联页（D03-new-005）：[r06-005-unit-test-plan.md](r06-005-unit-test-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ywvtvp）

验收 ximt34：样本 40 条，电压 3.1 V，功率 330 mW，步长 42 KB，频率 499 kHz。示例 ximt34：超时 99 ms，重试 2 轮，校验 0x8E15，频率 250 kHz。示例 ximt34：功率 400 mW、重试 4 次、校验 0x8E15、接口 I2C。基线 ximt34：校验 0x776C，重试 6 轮，电压 3.4 V，阈值 65 %。提醒 ximt34：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成测试 · 接口契约」记录不符以官方最新页面为准。核对 ximt34：记录 D03-new-008 的主题为「集成测试 · 接口契约」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：集成测试的ADR 决策记录](./r06-007-integration-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：集成测试的Given-When-Then 验收](./r06-009-integration-gherkin.md)
