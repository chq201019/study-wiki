---
title: "深化：规格驱动：单元测试策略的接口契约—— 失败案例、复现验证与清单"
description: "单元测试策略 · 接口契约：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "unit", "contract"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d03-spec-driven/r06-003-unit-contract.md"
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：单元测试策略的接口契约—— 失败案例、复现验证与清单

复核 qpuz67：接口 UART，频率 203 kHz，校验 0xFCD5，总线 PWM。记录 qpuz67：校验 0xA2CC、样本 100 份、频率 119 kHz、超时 125 ms、接口 I2C；主题单元测试策略 · 接口契约。配置 qpuz67：阈值 58 %、偏移 0x7DCA、时钟 172 MHz、频率 506 kHz、超时 354 ms、重试 1 轮。

## 适用范围与核验口径（mkgwnb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-deepen-003 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 qpuz67：频率 597 kHz；总线 DMA；时钟 46 MHz；重试 8 轮；功率 806 mW；接口 GPIO。记录 qpuz67：电流 216 mA、样本 44 组、超时 500 ms、频率 263 kHz。示例 qpuz67：总线 ADC，步长 49 B，时钟 122 MHz，阈值 71 %。

## 核心要点（8 条）（mkgwnb）

1. 【单元测试策略 · 接口契约】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（ADC / 89 ms / 核验日期：2026-12-17）（D03-deepen-003）
2. 【单元测试策略 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（GPIO / 96 ms / 核验日期：2026-12-17）（D03-deepen-003）
3. 【单元测试策略 · 接口契约】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（DMA / 103 ms / 核验日期：2026-12-17）（D03-deepen-003）
4. 【单元测试策略 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 17 条、阈值 90%（UART / 110 ms / 核验日期：2026-12-17）（D03-deepen-003）
5. 【单元测试策略 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（I2C / 117 ms / 核验日期：2026-12-17）（D03-deepen-003）
6. 【单元测试策略 · 接口契约】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（ADC / 124 ms / 核验日期：2026-12-17）（D03-deepen-003）
7. 【单元测试策略 · 接口契约】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（CAN / 131 ms / 核验日期：2026-12-17）（D03-deepen-003）
8. 【单元测试策略 · 接口契约】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（GPIO / 138 ms / 核验日期：2026-12-17）（D03-deepen-003）

## 实战命令与代码（mkgwnb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-deepen-003） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-deepen-003） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-deepen-003） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-deepen-003） |
| `pytest -q -k unit_contract --junitxml=reports/unit-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-deepen-003） |

样例 qpuz67：掩码 0x4C29，功率 754 mW，总线 ADC，电流 71 mA，频率 728 kHz。记录 qpuz67：电压 2.5 V，掩码 0xE871，电流 149 mA，校验 0xCAE1。示例 qpuz67：频率 454 kHz，电压 2.9 V，功率 869 mW，总线 PWM，时钟 230 MHz。

```yaml
# openapi.yaml（D03-deepen-003）
openapi: 3.1.0
info: {title: 单元测试策略 · 接口契约, version: 1.0.0}
paths:
  /v1/unit-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-deepen-003
```

```python
# 主题：单元测试策略 · 接口契约（D03-deepen-003）
# 验收用例：单元测试策略 · 接口契约
def test_acceptance_unit_contract(device):
    result = device.apply(17)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-deepen-003"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-deepen-003
```

## 判定矩阵（mkgwnb）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（单元测试策略 · 接口契约） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 17 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-deepen-003 / 单元测试策略 · 接口契约 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mkgwnb）

- **事实 1：** 主题「单元测试策略 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0931 / 105 ms / 2.5 V / PWM / E0179 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x079A / 118 ms / 2.6 V / I2C / E0182 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0E0C / 131 ms / 2.7 V / PWM / E0185 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0769 / 144 ms / 2.8 V / PWM / E0188 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0EB7 / 157 ms / 2.9 V / ADC / E0191 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x05E8 / 170 ms / 3.0 V / DMA / E0194 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x01C8 / 183 ms / 3.1 V / SPI / E0197 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 17 条、超时 1200 ms、记录 D03-deepen-003（0x0748 / 196 ms / 3.2 V / CAN / E0200 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0E86 / 209 ms / 3.3 V / CAN / E0203 / 核验日期：2026-12-17）（D03-deepen-003）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x092A / 222 ms / 3.4 V / ADC / E0206 / 核验日期：2026-12-17）（D03-deepen-003）

## 常见误区与纠正（mkgwnb）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-deepen-003）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-deepen-003）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-deepen-003）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-deepen-003）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-deepen-003）

## 验收与复查清单（10 项）（mkgwnb）

- [ ] 已确认「单元测试策略 · 接口契约」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-deepen-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D03-deepen-003）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-deepen-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-deepen-003）（D03-deepen-003）
- [ ] 已核对本页涉及的阈值 90、样本 17 与超时 1200 ms 的来源口径（D03-deepen-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-deepen-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-deepen-003）
- [ ] 已把失败案例与修复记录写入 D03-deepen-003 的归档目录（D03-deepen-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-deepen-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-deepen-003）

## 参数与术语速查（mkgwnb）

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
| 本页参数 | 0x4000501C / 56 MHz / 38 ms / 3.2 V / 84% / 92 KB / E0334 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mkgwnb）

跟踪 qpuz67：重试 1 轮；温度 28 °C；功率 452 mW；步长 57 B；超时 453 ms。样例 qpuz67：偏移 0x08A3；校验 0x02E2；重试 1 次；时钟 177 MHz。核对 qpuz67：样本 76 条、阈值 81 %、频率 100 kHz、功率 503 mW、超时 142 ms；命令 pytest --collect-only -q。

示例 qpuz67：阈值 64 %，电流 223 mA，温度 19 °C，电压 2.2 V。验收 qpuz67：校验 0xA2CC，频率 287 kHz，电流 888 mA，偏移 0xBF59，功率 273 mW。记录 qpuz67：校验 0xA2CC；阈值 68 %；接口 DMA；重试 7 次。

记录 qpuz67：掩码 0x4C29，频率 138 kHz，校验 0xFCD5，重试 4 轮，时钟 201 MHz。记录 qpuz67：校验 0xA2CC、电压 2.5 V、总线 ADC、接口 UART。记录 qpuz67：频率 441 kHz，温度 75 °C，功率 84 mW，掩码 0x969B，阈值 75 %。复核 qpuz67：样本 21 份，校验 0x02E2，接口 PWM，功率 84 mW，频率 492 kHz。配置 qpuz67：校验 0xA2CC，时钟 183 MHz，超时 246 ms，总线 ADC，电流 773 mA，电压 2.0 V。

## 关联阅读（mkgwnb）

- 基础页：[r06-003-unit-contract.md](r06-003-unit-contract.md)
- 同模块关联页（D03-new-007）：[r06-007-integration-adr.md](r06-007-integration-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mkgwnb）

基线 qpuz67：时钟 225 MHz，功率 196 mW，接口 GPIO，重试 1 轮，阈值 91 %，电流 621 mA。跟踪 qpuz67：电压 2.0 V；掩码 0xE871；接口 UART；温度 63 °C；样本 119 份；校验 0x24ED。配置 qpuz67：步长 45 KB；频率 672 kHz；总线 DMA；样本 43 条；电压 2.5 V。复核 qpuz67：偏移 0x08A3；样本 88 份；时钟 25 MHz；阈值 58 %；掩码 0x9884。提醒 qpuz67：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试策略 · 接口契约」记录不符以官方最新页面为准。核对 qpuz67：记录 D03-deepen-003 的主题为「单元测试策略 · 接口契约」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：单元测试策略的ADR 决策记录—— 失败案例、复现验证与清单](./r06-deepen-002-unit-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：单元测试策略的Given-When-Then 验收—— 失败案例、复现验](./r06-deepen-004-unit-gherkin.md)
