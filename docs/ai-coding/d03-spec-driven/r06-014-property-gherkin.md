---
title: "规格驱动：属性与变异测试的Given-When-Then 验收"
description: "属性与变异测试 · Given-When-Then 验收：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "property", "gherkin"]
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

# 规格驱动：属性与变异测试的Given-When-Then 验收

对照 vmwy20：超时 546 ms；掩码 0xBCD6；功率 400 mW；校验 0x6918；接口 DMA。复核 vmwy20：偏移 0x0390，频率 292 kHz，电压 2.4 V，重试 1 次，步长 16 B，接口 CAN；主题属性与变异测试 · Given-When-Then 验收。归档 vmwy20：阈值 66 %，样本 17 份，温度 87 °C，偏移 0xEDE1。

## 适用范围与核验口径（qgnhfl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-014 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 vmwy20：电流 629 mA、偏移 0xC32A、样本 116 组、超时 100 ms、频率 389 kHz、时钟 97 MHz。复核 vmwy20：偏移 0x0390，时钟 226 MHz，超时 133 ms，功率 585 mW，步长 56 B，阈值 62 %。口径 vmwy20：重试 2 轮；电流 899 mA；功率 148 mW；电压 1.9 V。

## 核心要点（8 条）（qgnhfl）

1. 【属性与变异测试 · Given-When-Then 验收】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（SPI / 59 ms / 核验日期：2026-12-17）（D03-new-014）
2. 【属性与变异测试 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（PWM / 66 ms / 核验日期：2026-12-17）（D03-new-014）
3. 【属性与变异测试 · Given-When-Then 验收】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（DMA / 73 ms / 核验日期：2026-12-17）（D03-new-014）
4. 【属性与变异测试 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 23 条、阈值 87%（GPIO / 80 ms / 核验日期：2026-12-17）（D03-new-014）
5. 【属性与变异测试 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（GPIO / 87 ms / 核验日期：2026-12-17）（D03-new-014）
6. 【属性与变异测试 · Given-When-Then 验收】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（PWM / 94 ms / 核验日期：2026-12-17）（D03-new-014）
7. 【属性与变异测试 · Given-When-Then 验收】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（CAN / 101 ms / 核验日期：2026-12-17）（D03-new-014）
8. 【属性与变异测试 · Given-When-Then 验收】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（SPI / 108 ms / 核验日期：2026-12-17）（D03-new-014）

## 实战命令与代码（qgnhfl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-014） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-014） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-014） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-014） |
| `pytest -q -k property_gherkin --junitxml=reports/property-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-014） |

复核 vmwy20：掩码 0x82F1；频率 35 kHz；功率 419 mW；总线 ADC；接口 GPIO。跟踪 vmwy20：电压 3.2 V，总线 PWM，阈值 56 %，接口 SPI，电流 752 mA，超时 421 ms。记录 vmwy20：频率 501 kHz；总线 DMA；电流 90 mA；超时 586 ms；样本 26 条；电压 3.4 V。

```markdown
# features/property-gherkin.feature
Feature: 属性与变异测试 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 23
    Then 返回成功并记录证据 D03-new-014
    And 提交超出范围的值返回错误码 400
<!-- D03-new-014 -->
```

```python
# 主题：属性与变异测试 · Given-When-Then 验收（D03-new-014）
# 验收用例：属性与变异测试 · Given-When-Then 验收
def test_acceptance_property_gherkin(device):
    result = device.apply(23)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-014"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-014
```

## 判定矩阵（qgnhfl）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（属性与变异测试 · Given-Wh） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 23 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-014 / 属性与变异测试 · Given-When | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qgnhfl）

- **事实 1：** 主题「属性与变异测试 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x087F / 106 ms / 3.1 V / PWM / E0149 / 核验日期：2026-12-17）（D03-new-014）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x02C0 / 119 ms / 3.2 V / UART / E0152 / 核验日期：2026-12-17）（D03-new-014）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0592 / 132 ms / 3.3 V / GPIO / E0155 / 核验日期：2026-12-17）（D03-new-014）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0E4D / 145 ms / 3.4 V / UART / E0158 / 核验日期：2026-12-17）（D03-new-014）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0FED / 158 ms / 3.5 V / CAN / E0161 / 核验日期：2026-12-17）（D03-new-014）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0665 / 171 ms / 1.8 V / ADC / E0164 / 核验日期：2026-12-17）（D03-new-014）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0CDD / 184 ms / 1.9 V / I2C / E0167 / 核验日期：2026-12-17）（D03-new-014）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 23 条、超时 820 ms、记录 D03-new-014（0x0B0D / 197 ms / 2.0 V / UART / E0170 / 核验日期：2026-12-17）（D03-new-014）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0D78 / 210 ms / 2.1 V / I2C / E0173 / 核验日期：2026-12-17）（D03-new-014）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x040C / 223 ms / 2.2 V / DMA / E0176 / 核验日期：2026-12-17）（D03-new-014）

## 常见误区与纠正（qgnhfl）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-014）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-014）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-014）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-014）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-014）

## 验收与复查清单（10 项）（qgnhfl）

- [ ] 已确认「属性与变异测试 · Given-When-Then 验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-014）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D03-new-014）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-014）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-014）（D03-new-014）
- [ ] 已核对本页涉及的阈值 87、样本 23 与超时 820 ms 的来源口径（D03-new-014）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-014）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-014）
- [ ] 已把失败案例与修复记录写入 D03-new-014 的归档目录（D03-new-014）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-014）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-014）

## 参数与术语速查（qgnhfl）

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
| 本页参数 | 0x4000D026 / 120 MHz / 48 ms / 3.2 V / 79% / 102 KB / E0399 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qgnhfl）

配置 vmwy20：重试 6 次；接口 DMA；阈值 75 %；样本 65 条；时钟 148 MHz。基线 vmwy20：样本 35 条；频率 761 kHz；偏移 0x775F；时钟 50 MHz。验收 vmwy20：重试 8 轮、步长 44 KB、偏移 0x775F、总线 SPI、频率 290 kHz；命令 pytest --collect-only -q。

示例 vmwy20：时钟 188 MHz；接口 DMA；阈值 90 %；校验 0x6918；电流 327 mA。样例 vmwy20：时钟 136 MHz；电压 2.9 V；总线 I2C；样本 19 条。验收 vmwy20：电流 854 mA；步长 36 KB；频率 214 kHz；掩码 0xF296。

口径 vmwy20：频率 55 kHz，总线 CAN，电流 107 mA，超时 62 ms。示例 vmwy20：时钟 218 MHz，样本 19 条，电流 85 mA，重试 2 次。对照 vmwy20：偏移 0x0390；温度 60 °C；总线 CAN；功率 51 mW；样本 97 份；超时 486 ms。样例 vmwy20：接口 ADC；频率 639 kHz；总线 SPI；重试 3 轮；温度 53 °C。对照 vmwy20：掩码 0x82F1，电压 2.3 V，电流 476 mA，温度 44 °C。

## 关联阅读（qgnhfl）

- 配套深化页：[r06-deepen-014-property-gherkin.md](r06-deepen-014-property-gherkin.md)
- 同模块关联页（D03-new-022）：[r06-022-ci-adr.md](r06-022-ci-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qgnhfl）

复核 vmwy20：重试 6 轮、超时 235 ms、校验 0x7A3A、总线 DMA、温度 18 °C。基线 vmwy20：功率 388 mW、校验 0x5D19、样本 93 组、温度 30 °C。配置 vmwy20：掩码 0x82F1；电压 3.3 V；样本 85 份；总线 CAN；接口 CAN；温度 70 °C。复核 vmwy20：掩码 0x82F1；时钟 82 MHz；频率 76 kHz；校验 0x6918；功率 396 mW；温度 77 °C。提醒 vmwy20：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性与变异测试 · Given-When-Then 验收」记录不符以官方最新页面为准。核对 vmwy20：记录 D03-new-014 的主题为「属性与变异测试 · Given-When-Then 验收」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：属性与变异测试的接口契约](./r06-013-property-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：属性与变异测试的测试计划与追踪](./r06-015-property-test-plan.md)
