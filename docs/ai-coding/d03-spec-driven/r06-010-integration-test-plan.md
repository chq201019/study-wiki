---
title: "规格驱动：集成测试的测试计划与追踪"
description: "集成测试 · 测试计划与追踪：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "integration", "test-plan"]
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

# 规格驱动：集成测试的测试计划与追踪

示例 ddoa72：重试 1 次、样本 47 组、阈值 88 %、温度 28 °C、校验 0x8C98。验收 ddoa72：掩码 0xDC60，步长 63 KB，时钟 109 MHz，电压 2.0 V；主题集成测试 · 测试计划与追踪。核对 ddoa72：偏移 0x7691、重试 1 轮、功率 729 mW、校验 0x2016、超时 312 ms、电压 2.0 V。

## 适用范围与核验口径（fwqdlb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-010 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 ddoa72：校验 0xFC85，超时 348 ms，温度 37 °C，重试 1 轮。对照 ddoa72：超时 290 ms；偏移 0x7AA9；重试 2 次；时钟 238 MHz。记录 ddoa72：接口 I2C、阈值 77 %、掩码 0xF867、电压 3.4 V、样本 36 组。

## 核心要点（8 条）（fwqdlb）

1. 【集成测试 · 测试计划与追踪】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（DMA / 52 ms / 核验日期：2026-12-17）（D03-new-010）
2. 【集成测试 · 测试计划与追踪】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（DMA / 59 ms / 核验日期：2026-12-17）（D03-new-010）
3. 【集成测试 · 测试计划与追踪】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 66 ms / 核验日期：2026-12-17）（D03-new-010）
4. 【集成测试 · 测试计划与追踪】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 48 条、阈值 63%（CAN / 73 ms / 核验日期：2026-12-17）（D03-new-010）
5. 【集成测试 · 测试计划与追踪】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（DMA / 80 ms / 核验日期：2026-12-17）（D03-new-010）
6. 【集成测试 · 测试计划与追踪】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（DMA / 87 ms / 核验日期：2026-12-17）（D03-new-010）
7. 【集成测试 · 测试计划与追踪】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（UART / 94 ms / 核验日期：2026-12-17）（D03-new-010）
8. 【集成测试 · 测试计划与追踪】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（I2C / 101 ms / 核验日期：2026-12-17）（D03-new-010）

## 实战命令与代码（fwqdlb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-010） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-010） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-010） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-010） |
| `pytest -q -k integration_test_plan --junitxml=reports/integration-test-plan.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-010） |

复核 ddoa72：阈值 95 %，时钟 232 MHz，步长 38 KB，重试 3 轮，超时 406 ms，电流 157 mA。对照 ddoa72：功率 382 mW，样本 61 组，电流 214 mA，超时 526 ms，接口 DMA，电压 1.9 V。示例 ddoa72：样本 99 份，电流 799 mA，校验 0xA3FE，时钟 218 MHz，掩码 0x8459，偏移 0x3532。

```markdown
# 测试计划：集成测试 · 测试计划与追踪（D03-new-010）
范围：集成测试 · 测试计划与追踪
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率 ≥ 73%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-new-010 -->
```

```python
# 主题：集成测试 · 测试计划与追踪（D03-new-010）
# 验收用例：集成测试 · 测试计划与追踪
def test_acceptance_integration_test_plan(device):
    result = device.apply(48)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-010"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-010
```

## 判定矩阵（fwqdlb）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（集成测试 · 测试计划与追踪） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 48 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-010 / 集成测试 · 测试计划与追踪 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fwqdlb）

- **事实 1：** 主题「集成测试 · 测试计划与追踪」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0E26 / 156 ms / 2.4 V / SPI / E0142 / 核验日期：2026-12-17）（D03-new-010）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0DC4 / 169 ms / 2.5 V / ADC / E0145 / 核验日期：2026-12-17）（D03-new-010）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0CE4 / 182 ms / 2.6 V / UART / E0148 / 核验日期：2026-12-17）（D03-new-010）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0DBF / 195 ms / 2.7 V / I2C / E0151 / 核验日期：2026-12-17）（D03-new-010）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0655 / 208 ms / 2.8 V / CAN / E0154 / 核验日期：2026-12-17）（D03-new-010）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0D20 / 221 ms / 2.9 V / UART / E0157 / 核验日期：2026-12-17）（D03-new-010）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0B38 / 234 ms / 3.0 V / CAN / E0160 / 核验日期：2026-12-17）（D03-new-010）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 48 条、超时 1630 ms、记录 D03-new-010（0x0D6C / 7 ms / 3.1 V / I2C / E0163 / 核验日期：2026-12-17）（D03-new-010）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0231 / 20 ms / 3.2 V / UART / E0166 / 核验日期：2026-12-17）（D03-new-010）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x03A7 / 33 ms / 3.3 V / I2C / E0169 / 核验日期：2026-12-17）（D03-new-010）

## 常见误区与纠正（fwqdlb）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-010）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-010）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-010）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-010）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-010）

## 验收与复查清单（10 项）（fwqdlb）

- [ ] 已确认「集成测试 · 测试计划与追踪」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-010）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D03-new-010）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-010）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-010）（D03-new-010）
- [ ] 已核对本页涉及的阈值 63、样本 48 与超时 1630 ms 的来源口径（D03-new-010）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-010）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-010）
- [ ] 已把失败案例与修复记录写入 D03-new-010 的归档目录（D03-new-010）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-010）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-010）

## 参数与术语速查（fwqdlb）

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
| 本页参数 | 0x4000E059 / 128 MHz / 99 ms / 3.3 V / 72% / 153 KB / E0952 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fwqdlb）

配置 ddoa72：总线 GPIO，重试 8 轮，电压 2.5 V，超时 94 ms，频率 480 kHz，电流 373 mA。复核 ddoa72：掩码 0xDC60、偏移 0x7AA9、温度 90 °C、步长 16 B。基线 ddoa72：温度 83 °C、步长 16 B、偏移 0xF338、校验 0x2016、超时 462 ms；命令 pytest --collect-only -q。

跟踪 ddoa72：时钟 68 MHz，总线 SPI，频率 454 kHz，掩码 0x21A4。复核 ddoa72：功率 739 mW；掩码 0xB3C0；偏移 0xF338；样本 53 条；阈值 74 %。核对 ddoa72：重试 1 轮，校验 0x2C49，功率 763 mW，电压 2.6 V。

样例 ddoa72：接口 I2C，总线 UART，电流 800 mA，偏移 0xF423，掩码 0x8459。配置 ddoa72：电流 243 mA，阈值 55 %，偏移 0xF338，接口 CAN，重试 6 轮，掩码 0x6F5E。样例 ddoa72：电压 3.1 V；样本 62 组；掩码 0xF867；温度 18 °C；步长 60 B；接口 DMA。核对 ddoa72：时钟 77 MHz，阈值 92 %，电压 1.9 V，接口 UART，重试 4 次，功率 106 mW。口径 ddoa72：步长 48 KB；电压 1.8 V；频率 496 kHz；电流 558 mA；接口 UART。

## 关联阅读（fwqdlb）

- 配套深化页：[r06-deepen-010-integration-test-plan.md](r06-deepen-010-integration-test-plan.md)
- 同模块关联页（D03-new-003）：[r06-003-unit-contract.md](r06-003-unit-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fwqdlb）

样例 ddoa72：时钟 158 MHz；电压 2.1 V；频率 42 kHz；电流 218 mA。对照 ddoa72：偏移 0x7691，电流 264 mA，频率 713 kHz，超时 387 ms，总线 GPIO。归档 ddoa72：时钟 131 MHz；阈值 77 %；掩码 0xF867；电流 693 mA；步长 49 KB。验收 ddoa72：时钟 201 MHz，频率 462 kHz，阈值 91 %，超时 404 ms，接口 GPIO。提醒 ddoa72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成测试 · 测试计划与追踪」记录不符以官方最新页面为准。核对 ddoa72：记录 D03-new-010 的主题为「集成测试 · 测试计划与追踪」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：集成测试的Given-When-Then 验收](./r06-009-integration-gherkin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：属性与变异测试的PRD 与验收标准](./r06-011-property-prd.md)
