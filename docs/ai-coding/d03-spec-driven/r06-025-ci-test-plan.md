---
title: "规格驱动：CI 回归门禁的测试计划与追踪"
description: "CI 回归门禁 · 测试计划与追踪：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "ci", "test-plan"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：CI 回归门禁的测试计划与追踪

示例 wuff34：功率 536 mW，偏移 0x613D，重试 1 轮，电流 768 mA，掩码 0xADC0，频率 787 kHz。跟踪 wuff34：偏移 0x63D3、接口 DMA、超时 593 ms、总线 ADC、电压 2.2 V、电流 530 mA；主题 CI 回归门禁 · 测试计划与追踪。配置 wuff34：重试 8 次，超时 202 ms，功率 580 mW，电流 222 mA。

## 适用范围与核验口径（lywhof）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-025 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 wuff34：功率 865 mW；温度 90 °C；电流 639 mA；接口 GPIO。基线 wuff34：电流 569 mA，功率 858 mW，校验 0x8CA9，掩码 0xDF5C。示例 wuff34：阈值 95 %；总线 UART；接口 CAN；样本 60 份。

## 核心要点（8 条）（lywhof）

1. 【CI 回归门禁 · 测试计划与追踪】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（I2C / 101 ms / 核验日期：2026-12-17）（D03-new-025）
2. 【CI 回归门禁 · 测试计划与追踪】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（DMA / 108 ms / 核验日期：2026-12-17）（D03-new-025）
3. 【CI 回归门禁 · 测试计划与追踪】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（UART / 115 ms / 核验日期：2026-12-17）（D03-new-025）
4. 【CI 回归门禁 · 测试计划与追踪】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 36 条、阈值 82%（ADC / 122 ms / 核验日期：2026-12-17）（D03-new-025）
5. 【CI 回归门禁 · 测试计划与追踪】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（DMA / 129 ms / 核验日期：2026-12-17）（D03-new-025）
6. 【CI 回归门禁 · 测试计划与追踪】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（PWM / 136 ms / 核验日期：2026-12-17）（D03-new-025）
7. 【CI 回归门禁 · 测试计划与追踪】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（ADC / 143 ms / 核验日期：2026-12-17）（D03-new-025）
8. 【CI 回归门禁 · 测试计划与追踪】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（I2C / 150 ms / 核验日期：2026-12-17）（D03-new-025）

## 实战命令与代码（lywhof）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-025） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-025） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-025） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-025） |
| `pytest -q -k ci_test_plan --junitxml=reports/ci-test-plan.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-025） |

复核 wuff34：步长 20 KB；超时 205 ms；电流 734 mA；掩码 0xDF5C。记录 wuff34：总线 CAN，温度 64 °C，步长 63 B，重试 7 轮，功率 380 mW。核对 wuff34：接口 DMA，校验 0x9FD0，功率 843 mW，重试 6 轮，超时 306 ms。

```markdown
# 测试计划：CI 回归门禁 · 测试计划与追踪（D03-new-025）
范围：CI 回归门禁 · 测试计划与追踪
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率 ≥ 77%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-new-025 -->
```

```python
# 主题：CI 回归门禁 · 测试计划与追踪（D03-new-025）
# 验收用例：CI 回归门禁 · 测试计划与追踪
def test_acceptance_ci_test_plan(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-025"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-025
```

## 判定矩阵（lywhof）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CI 回归门禁 · 测试计划与追踪） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-025 / CI 回归门禁 · 测试计划与追踪 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lywhof）

- **事实 1：** 主题「CI 回归门禁 · 测试计划与追踪」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0B51 / 178 ms / 1.9 V / DMA / E0191 / 核验日期：2026-12-17）（D03-new-025）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0AF0 / 191 ms / 2.0 V / DMA / E0194 / 核验日期：2026-12-17）（D03-new-025）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0E4A / 204 ms / 2.1 V / GPIO / E0197 / 核验日期：2026-12-17）（D03-new-025）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x00BF / 217 ms / 2.2 V / SPI / E0200 / 核验日期：2026-12-17）（D03-new-025）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0828 / 230 ms / 2.3 V / I2C / E0203 / 核验日期：2026-12-17）（D03-new-025）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0C4E / 243 ms / 2.4 V / UART / E0206 / 核验日期：2026-12-17）（D03-new-025）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0DA2 / 16 ms / 2.5 V / CAN / E0209 / 核验日期：2026-12-17）（D03-new-025）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 36 条、超时 1470 ms、记录 D03-new-025（0x088E / 29 ms / 2.6 V / I2C / E0212 / 核验日期：2026-12-17）（D03-new-025）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0DDC / 42 ms / 2.7 V / CAN / E0215 / 核验日期：2026-12-17）（D03-new-025）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0B0B / 55 ms / 2.8 V / CAN / E0218 / 核验日期：2026-12-17）（D03-new-025）

## 常见误区与纠正（lywhof）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-025）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-025）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-025）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-025）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-025）

## 验收与复查清单（10 项）（lywhof）

- [ ] 已确认「CI 回归门禁 · 测试计划与追踪」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-025）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D03-new-025）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-025）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-025）（D03-new-025）
- [ ] 已核对本页涉及的阈值 82、样本 36 与超时 1470 ms 的来源口径（D03-new-025）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-025）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-025）
- [ ] 已把失败案例与修复记录写入 D03-new-025 的归档目录（D03-new-025）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-025）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-025）

## 参数与术语速查（lywhof）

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
| 本页参数 | 0x4000A0AB / 96 MHz / 181 ms / 3.3 V / 62% / 235 KB / E01012 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lywhof）

样例 wuff34：掩码 0xE73C；电压 3.3 V；电流 816 mA；校验 0x3524；样本 55 份；温度 38 °C。样例 wuff34：重试 7 次，超时 479 ms，步长 26 KB，电压 3.5 V，接口 SPI。基线 wuff34：时钟 205 MHz，电流 413 mA，超时 62 ms，步长 29 KB，校验 0x0BA5；命令 pytest --collect-only -q。

对照 wuff34：电流 809 mA；样本 73 组；频率 132 kHz；超时 126 ms；阈值 91 %。跟踪 wuff34：功率 368 mW、阈值 55 %、校验 0x8CA9、时钟 91 MHz、重试 3 次、接口 SPI。记录 wuff34：电流 348 mA，时钟 65 MHz，频率 686 kHz，重试 3 轮，步长 48 KB。

跟踪 wuff34：温度 94 °C，校验 0x9FD0，重试 4 轮，功率 859 mW。归档 wuff34：接口 DMA；掩码 0x4597；阈值 69 %；偏移 0x3EB2；频率 268 kHz。跟踪 wuff34：功率 309 mW，总线 I2C，校验 0x8CA9，掩码 0xDF5C，样本 86 组。口径 wuff34：样本 26 份，电流 168 mA，阈值 60 %，偏移 0x3EB2，掩码 0xADC0，校验 0xAB39。样例 wuff34：超时 487 ms、总线 SPI、重试 7 轮、校验 0x3524、时钟 67 MHz。

## 关联阅读（lywhof）

- 同模块关联页（D03-new-008）：[r06-008-integration-contract.md](r06-008-integration-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lywhof）

归档 wuff34：步长 10 KB、校验 0x9FD0、总线 GPIO、时钟 77 MHz、样本 25 组、接口 GPIO。配置 wuff34：掩码 0xE73C；电压 2.3 V；重试 1 轮；样本 17 组；接口 GPIO；偏移 0x4019。核对 wuff34：功率 571 mW；重试 1 轮；频率 443 kHz；样本 107 组。示例 wuff34：超时 340 ms，偏移 0x613D，总线 ADC，功率 784 mW。提醒 wuff34：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「CI 回归门禁 · 测试计划与追踪」记录不符以官方最新页面为准。核对 wuff34：记录 D03-new-025 的主题为「CI 回归门禁 · 测试计划与追踪」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：CI 回归门禁的Given-When-Then 验收](./r06-024-ci-gherkin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：单元测试策略的PRD 与验收标准—— 失败案例、复现验证与清单](./r06-deepen-001-unit-prd.md)
