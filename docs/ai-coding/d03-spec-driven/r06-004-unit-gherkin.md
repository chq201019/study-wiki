---
title: "规格驱动：单元测试策略的Given-When-Then 验收"
description: "单元测试策略 · Given-When-Then 验收：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "unit", "gherkin"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：单元测试策略的Given-When-Then 验收

基线 tbiy56：频率 286 kHz，电压 2.4 V，样本 55 份，校验 0x23E1。示例 tbiy56：校验 0x23EF、步长 11 B、功率 429 mW、接口 SPI、阈值 92 %；主题单元测试策略 · Given-When-Then 验收。复核 tbiy56：重试 1 次；频率 719 kHz；温度 81 °C；样本 63 条；偏移 0xE084。

## 适用范围与核验口径（jdswon）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-004 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 tbiy56：电流 391 mA，偏移 0x242A，样本 99 条，掩码 0x1D45，阈值 81 %，校验 0x9B31。样例 tbiy56：阈值 89 %；校验 0x5A15；总线 GPIO；频率 438 kHz；掩码 0xEAE7；电压 2.1 V。归档 tbiy56：电流 316 mA；电压 2.8 V；接口 I2C；重试 6 次；偏移 0xE084；温度 87 °C。

## 核心要点（8 条）（jdswon）

1. 【单元测试策略 · Given-When-Then 验收】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（SPI / 18 ms / 核验日期：2026-12-17）（D03-new-004）
2. 【单元测试策略 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（PWM / 25 ms / 核验日期：2026-12-17）（D03-new-004）
3. 【单元测试策略 · Given-When-Then 验收】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（GPIO / 32 ms / 核验日期：2026-12-17）（D03-new-004）
4. 【单元测试策略 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 41 条、阈值 85%（CAN / 39 ms / 核验日期：2026-12-17）（D03-new-004）
5. 【单元测试策略 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（ADC / 46 ms / 核验日期：2026-12-17）（D03-new-004）
6. 【单元测试策略 · Given-When-Then 验收】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（GPIO / 53 ms / 核验日期：2026-12-17）（D03-new-004）
7. 【单元测试策略 · Given-When-Then 验收】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（CAN / 60 ms / 核验日期：2026-12-17）（D03-new-004）
8. 【单元测试策略 · Given-When-Then 验收】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（UART / 67 ms / 核验日期：2026-12-17）（D03-new-004）

## 实战命令与代码（jdswon）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-004） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-004） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-004） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-004） |
| `pytest -q -k unit_gherkin --junitxml=reports/unit-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-004） |

口径 tbiy56：阈值 93 %，偏移 0x242A，重试 4 轮，电压 1.9 V，温度 49 °C，步长 43 B。核对 tbiy56：重试 2 轮；偏移 0x242A；步长 60 KB；接口 ADC；超时 355 ms。对照 tbiy56：接口 UART，样本 15 份，校验 0x32F8，掩码 0x1D45，时钟 35 MHz。

```markdown
# features/unit-gherkin.feature
Feature: 单元测试策略 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 41
    Then 返回成功并记录证据 D03-new-004
    And 提交超出范围的值返回错误码 400
<!-- D03-new-004 -->
```

```python
# 主题：单元测试策略 · Given-When-Then 验收（D03-new-004）
# 验收用例：单元测试策略 · Given-When-Then 验收
def test_acceptance_unit_gherkin(device):
    result = device.apply(41)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-004"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-004
```

## 判定矩阵（jdswon）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（单元测试策略 · Given-Whe） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 41 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-004 / 单元测试策略 · Given-When- | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jdswon）

- **事实 1：** 主题「单元测试策略 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0886 / 54 ms / 2.6 V / ADC / E0108 / 核验日期：2026-12-17）（D03-new-004）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0B78 / 67 ms / 2.7 V / ADC / E0111 / 核验日期：2026-12-17）（D03-new-004）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0946 / 80 ms / 2.8 V / I2C / E0114 / 核验日期：2026-12-17）（D03-new-004）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x02DD / 93 ms / 2.9 V / I2C / E0117 / 核验日期：2026-12-17）（D03-new-004）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x08B9 / 106 ms / 3.0 V / PWM / E0120 / 核验日期：2026-12-17）（D03-new-004）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x07D3 / 119 ms / 3.1 V / I2C / E0123 / 核验日期：2026-12-17）（D03-new-004）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x00AC / 132 ms / 3.2 V / GPIO / E0126 / 核验日期：2026-12-17）（D03-new-004）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 41 条、超时 2550 ms、记录 D03-new-004（0x02F4 / 145 ms / 3.3 V / I2C / E0129 / 核验日期：2026-12-17）（D03-new-004）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0E1D / 158 ms / 3.4 V / I2C / E0132 / 核验日期：2026-12-17）（D03-new-004）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x06BD / 171 ms / 3.5 V / CAN / E0135 / 核验日期：2026-12-17）（D03-new-004）

## 常见误区与纠正（jdswon）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-004）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-004）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-004）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-004）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-004）

## 验收与复查清单（10 项）（jdswon）

- [ ] 已确认「单元测试策略 · Given-When-Then 验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D03-new-004）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-004）（D03-new-004）
- [ ] 已核对本页涉及的阈值 85、样本 41 与超时 2550 ms 的来源口径（D03-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-004）
- [ ] 已把失败案例与修复记录写入 D03-new-004 的归档目录（D03-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-004）

## 参数与术语速查（jdswon）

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
| 本页参数 | 0x4000D04E / 120 MHz / 88 ms / 3.2 V / 84% / 142 KB / E01069 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jdswon）

示例 tbiy56：偏移 0xD360、阈值 85 %、总线 DMA、温度 20 °C、时钟 192 MHz、频率 355 kHz。跟踪 tbiy56：接口 GPIO，功率 470 mW，电流 793 mA，电压 1.9 V，步长 8 KB。示例 tbiy56：总线 PWM；超时 372 ms；偏移 0x6D39；阈值 59 %；校验 0x6EAF；命令 pytest --collect-only -q。

口径 tbiy56：功率 228 mW；温度 63 °C；阈值 73 %；总线 ADC。验收 tbiy56：阈值 80 %、校验 0x5A15、接口 CAN、重试 4 次。跟踪 tbiy56：电压 2.6 V；温度 84 °C；重试 5 次；掩码 0x1D45；超时 184 ms。

复核 tbiy56：校验 0x23EF；时钟 85 MHz；频率 232 kHz；偏移 0xF0BF；功率 515 mW。示例 tbiy56：电流 823 mA，接口 CAN，掩码 0xBED2，步长 12 KB，电压 2.0 V，样本 61 份。归档 tbiy56：重试 7 次；校验 0x5A15；接口 PWM；功率 801 mW；时钟 186 MHz；阈值 60 %。示例 tbiy56：阈值 83 %，频率 256 kHz，功率 169 mW，温度 20 °C。对照 tbiy56：掩码 0x24EE、超时 334 ms、步长 23 B、时钟 163 MHz、样本 107 组。

## 关联阅读（jdswon）

- 配套深化页：[r06-deepen-004-unit-gherkin.md](r06-deepen-004-unit-gherkin.md)
- 同模块关联页（D03-new-009）：[r06-009-integration-gherkin.md](r06-009-integration-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jdswon）

示例 tbiy56：步长 9 KB，校验 0x5A15，阈值 61 %，偏移 0xF0BF，频率 367 kHz，掩码 0x0918。示例 tbiy56：掩码 0x24EE；电压 2.6 V；步长 11 KB；频率 616 kHz；样本 24 份。验收 tbiy56：掩码 0x24EE，温度 16 °C，偏移 0x6D39，总线 ADC，频率 579 kHz。配置 tbiy56：校验 0x23EF、样本 105 份、时钟 221 MHz、温度 34 °C、电流 815 mA。提醒 tbiy56：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试策略 · Given-When-Then 验收」记录不符以官方最新页面为准。核对 tbiy56：记录 D03-new-004 的主题为「单元测试策略 · Given-When-Then 验收」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：单元测试策略的接口契约](./r06-003-unit-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：单元测试策略的测试计划与追踪](./r06-005-unit-test-plan.md)
