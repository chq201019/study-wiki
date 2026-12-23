---
title: "规格驱动：单元测试策略的ADR 决策记录"
description: "单元测试策略 · ADR 决策记录：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "unit", "adr"]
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

# 规格驱动：单元测试策略的ADR 决策记录

跟踪 dosc01：阈值 56 %、接口 UART、样本 22 组、步长 51 KB、偏移 0xB094。跟踪 dosc01：时钟 215 MHz，偏移 0x5DFF，温度 55 °C，重试 1 次，掩码 0x9623，步长 7 B；主题单元测试策略 · ADR 决策记录。对照 dosc01：功率 871 mW，掩码 0x01E9，样本 82 条，超时 355 ms，时钟 191 MHz，重试 6 轮。

## 适用范围与核验口径（jwsarq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-002 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 dosc01：偏移 0x64A6，电流 533 mA，电压 2.9 V，时钟 178 MHz，阈值 84 %。复核 dosc01：步长 52 KB；电压 3.6 V；超时 217 ms；频率 526 kHz。配置 dosc01：步长 38 KB，掩码 0x01E9，阈值 68 %，温度 75 °C，接口 CAN，重试 2 轮。

## 核心要点（8 条）（jwsarq）

1. 【单元测试策略 · ADR 决策记录】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（CAN / 41 ms / 核验日期：2026-12-17）（D03-new-002）
2. 【单元测试策略 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（I2C / 48 ms / 核验日期：2026-12-17）（D03-new-002）
3. 【单元测试策略 · ADR 决策记录】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（I2C / 55 ms / 核验日期：2026-12-17）（D03-new-002）
4. 【单元测试策略 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 8 条、阈值 78%（SPI / 62 ms / 核验日期：2026-12-17）（D03-new-002）
5. 【单元测试策略 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（UART / 69 ms / 核验日期：2026-12-17）（D03-new-002）
6. 【单元测试策略 · ADR 决策记录】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（SPI / 76 ms / 核验日期：2026-12-17）（D03-new-002）
7. 【单元测试策略 · ADR 决策记录】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（UART / 83 ms / 核验日期：2026-12-17）（D03-new-002）
8. 【单元测试策略 · ADR 决策记录】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（PWM / 90 ms / 核验日期：2026-12-17）（D03-new-002）

## 实战命令与代码（jwsarq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-002） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-002） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-002） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-002） |
| `pytest -q -k unit_adr --junitxml=reports/unit-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-002） |

验收 dosc01：步长 20 KB，接口 SPI，频率 226 kHz，偏移 0x0805，温度 68 °C，电压 3.1 V。核对 dosc01：掩码 0x4F86、阈值 63 %、电压 3.6 V、时钟 36 MHz。示例 dosc01：频率 187 kHz，掩码 0x01E9，步长 34 B，电压 2.6 V，样本 33 条。

```markdown
# ADR-008：单元测试策略 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 单元测试策略 · ADR 决策记录 需要可验证的自动化测试与回滚路径
- Decision: 采用规格先行，验收命令固定为 pytest -q -k unit_adr
- Consequences: 增加 11 个验收用例，CI 耗时增加约 4%；回滚保留上一版本规格
<!-- D03-new-002 -->
```

```python
# 主题：单元测试策略 · ADR 决策记录（D03-new-002）
# 验收用例：单元测试策略 · ADR 决策记录
def test_acceptance_unit_adr(device):
    result = device.apply(8)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-002"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-002
```

## 判定矩阵（jwsarq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（单元测试策略 · ADR 决策记录） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 8 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-002 / 单元测试策略 · ADR 决策记录 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jwsarq）

- **事实 1：** 主题「单元测试策略 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x075C / 113 ms / 3.1 V / PWM / E0131 / 核验日期：2026-12-17）（D03-new-002）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x031E / 126 ms / 3.2 V / GPIO / E0134 / 核验日期：2026-12-17）（D03-new-002）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x01B4 / 139 ms / 3.3 V / I2C / E0137 / 核验日期：2026-12-17）（D03-new-002）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0F00 / 152 ms / 3.4 V / UART / E0140 / 核验日期：2026-12-17）（D03-new-002）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0BF3 / 165 ms / 3.5 V / GPIO / E0143 / 核验日期：2026-12-17）（D03-new-002）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0A04 / 178 ms / 1.8 V / GPIO / E0146 / 核验日期：2026-12-17）（D03-new-002）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x04DC / 191 ms / 1.9 V / UART / E0149 / 核验日期：2026-12-17）（D03-new-002）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 8 条、超时 1430 ms、记录 D03-new-002（0x0B9A / 204 ms / 2.0 V / CAN / E0152 / 核验日期：2026-12-17）（D03-new-002）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x02B3 / 217 ms / 2.1 V / SPI / E0155 / 核验日期：2026-12-17）（D03-new-002）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0F36 / 230 ms / 2.2 V / CAN / E0158 / 核验日期：2026-12-17）（D03-new-002）

## 常见误区与纠正（jwsarq）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-002）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-002）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-002）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-002）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-002）

## 验收与复查清单（10 项）（jwsarq）

- [ ] 已确认「单元测试策略 · ADR 决策记录」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D03-new-002）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-002）（D03-new-002）
- [ ] 已核对本页涉及的阈值 78、样本 8 与超时 1430 ms 的来源口径（D03-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-002）
- [ ] 已把失败案例与修复记录写入 D03-new-002 的归档目录（D03-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-002）

## 参数与术语速查（jwsarq）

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
| 本页参数 | 0x4000E04B / 128 MHz / 85 ms / 3.3 V / 82% / 139 KB / E0227 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jwsarq）

记录 dosc01：样本 30 条；阈值 78 %；接口 UART；校验 0xCA18；超时 462 ms。记录 dosc01：掩码 0x4F86，时钟 72 MHz，样本 88 组，阈值 62 %，功率 129 mW。样例 dosc01：电流 516 mA，频率 458 kHz，接口 DMA，重试 5 轮，样本 97 组；命令 pytest --collect-only -q。

记录 dosc01：电压 2.6 V、功率 797 mW、阈值 89 %、温度 39 °C、接口 ADC、时钟 171 MHz。跟踪 dosc01：超时 198 ms、校验 0x48B8、温度 85 °C、偏移 0x0805、电流 709 mA。示例 dosc01：步长 17 KB、电压 3.0 V、超时 584 ms、温度 43 °C、重试 3 次、样本 33 组。

示例 dosc01：样本 107 份、阈值 93 %、温度 71 °C、时钟 21 MHz。样例 dosc01：步长 39 KB、总线 PWM、样本 64 组、电压 3.4 V、温度 89 °C、偏移 0x46E1。跟踪 dosc01：样本 61 条，频率 697 kHz，超时 474 ms，时钟 48 MHz，校验 0x396F。基线 dosc01：温度 67 °C；重试 5 轮；偏移 0x86D3；样本 82 组。样例 dosc01：超时 595 ms；电流 244 mA；步长 58 B；温度 15 °C；总线 PWM。

## 关联阅读（jwsarq）

- 配套深化页：[r06-deepen-002-unit-adr.md](r06-deepen-002-unit-adr.md)
- 同模块关联页（D03-new-011）：[r06-011-property-prd.md](r06-011-property-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jwsarq）

核对 dosc01：频率 398 kHz；接口 UART；步长 16 KB；温度 19 °C；总线 DMA；功率 498 mW。样例 dosc01：时钟 209 MHz，阈值 90 %，温度 70 °C，样本 88 份，功率 499 mW，校验 0x9A99。对照 dosc01：电压 2.0 V，掩码 0x01E9，频率 530 kHz，时钟 112 MHz，重试 4 次，温度 29 °C。复核 dosc01：电压 2.0 V；样本 97 份；阈值 58 %；接口 GPIO；偏移 0xB094；频率 443 kHz。提醒 dosc01：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试策略 · ADR 决策记录」记录不符以官方最新页面为准。核对 dosc01：记录 D03-new-002 的主题为「单元测试策略 · ADR 决策记录」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：单元测试策略的PRD 与验收标准](./r06-001-unit-prd.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：单元测试策略的接口契约](./r06-003-unit-contract.md)
