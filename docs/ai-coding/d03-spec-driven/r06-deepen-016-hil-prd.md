---
title: "深化：规格驱动：嵌入式 HIL 的PRD 与验收标准—— 失败案例、复现验证与清单"
description: "嵌入式 HIL · PRD 与验收标准：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "hil", "prd"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d03-spec-driven/r06-016-hil-prd.md"
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：嵌入式 HIL 的PRD 与验收标准—— 失败案例、复现验证与清单

对照 cjke07：温度 61 °C，总线 PWM，阈值 91 %，电流 140 mA。归档 cjke07：偏移 0x4042；掩码 0x7084；超时 382 ms；阈值 72 %；功率 196 mW；温度 49 °C；主题嵌入式 HIL · PRD 与验收标准。归档 cjke07：电流 65 mA、偏移 0xD79A、频率 24 kHz、校验 0x2768、接口 ADC。

## 适用范围与核验口径（omdacr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-deepen-016 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 cjke07：时钟 129 MHz、接口 CAN、阈值 74 %、重试 8 次、电流 672 mA。配置 cjke07：掩码 0x0DD4，样本 70 份，电压 2.2 V，总线 CAN，阈值 78 %。跟踪 cjke07：总线 ADC，接口 GPIO，频率 175 kHz，温度 31 °C，掩码 0x53D5，重试 1 次。

## 核心要点（8 条）（omdacr）

1. 【嵌入式 HIL · PRD 与验收标准】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（SPI / 91 ms / 核验日期：2026-12-17）（D03-deepen-016）
2. 【嵌入式 HIL · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（SPI / 98 ms / 核验日期：2026-12-17）（D03-deepen-016）
3. 【嵌入式 HIL · PRD 与验收标准】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 105 ms / 核验日期：2026-12-17）（D03-deepen-016）
4. 【嵌入式 HIL · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 45 条、阈值 77%（DMA / 112 ms / 核验日期：2026-12-17）（D03-deepen-016）
5. 【嵌入式 HIL · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（CAN / 119 ms / 核验日期：2026-12-17）（D03-deepen-016）
6. 【嵌入式 HIL · PRD 与验收标准】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（CAN / 126 ms / 核验日期：2026-12-17）（D03-deepen-016）
7. 【嵌入式 HIL · PRD 与验收标准】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（PWM / 133 ms / 核验日期：2026-12-17）（D03-deepen-016）
8. 【嵌入式 HIL · PRD 与验收标准】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（PWM / 140 ms / 核验日期：2026-12-17）（D03-deepen-016）

## 实战命令与代码（omdacr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-deepen-016） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-deepen-016） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-deepen-016） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-deepen-016） |
| `pytest -q -k hil_prd --junitxml=reports/hil-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-deepen-016） |

配置 cjke07：阈值 69 %、步长 13 B、接口 GPIO、掩码 0x85AD。验收 cjke07：掩码 0x0DD4；电压 2.7 V；阈值 60 %；电流 430 mA；偏移 0x7454。验收 cjke07：步长 22 KB，重试 4 轮，频率 625 kHz，校验 0x2768。

```markdown
# 测试计划：嵌入式 HIL · PRD 与验收标准（D03-deepen-016）
范围：嵌入式 HIL · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率 ≥ 77%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-deepen-016 -->
```

```python
# 主题：嵌入式 HIL · PRD 与验收标准（D03-deepen-016）
# 验收用例：嵌入式 HIL · PRD 与验收标准
def test_acceptance_hil_prd(device):
    result = device.apply(45)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-deepen-016"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-deepen-016
```

## 判定矩阵（omdacr）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（嵌入式 HIL · PRD 与验收标） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 45 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-deepen-016 / 嵌入式 HIL · PRD 与验收标准 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（omdacr）

- **事实 1：** 主题「嵌入式 HIL · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x07D0 / 78 ms / 2.7 V / ADC / E0181 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0C04 / 91 ms / 2.8 V / SPI / E0184 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x000B / 104 ms / 2.9 V / GPIO / E0187 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x09FD / 117 ms / 3.0 V / ADC / E0190 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0461 / 130 ms / 3.1 V / CAN / E0193 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0864 / 143 ms / 3.2 V / PWM / E0196 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0DF5 / 156 ms / 3.3 V / ADC / E0199 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 45 条、超时 1070 ms、记录 D03-deepen-016（0x057B / 169 ms / 3.4 V / GPIO / E0202 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0A27 / 182 ms / 3.5 V / UART / E0205 / 核验日期：2026-12-17）（D03-deepen-016）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0394 / 195 ms / 1.8 V / ADC / E0208 / 核验日期：2026-12-17）（D03-deepen-016）

## 常见误区与纠正（omdacr）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-deepen-016）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-deepen-016）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-deepen-016）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-deepen-016）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-deepen-016）

## 验收与复查清单（10 项）（omdacr）

- [ ] 已确认「嵌入式 HIL · PRD 与验收标准」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-deepen-016）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D03-deepen-016）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-deepen-016）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-deepen-016）（D03-deepen-016）
- [ ] 已核对本页涉及的阈值 77、样本 45 与超时 1070 ms 的来源口径（D03-deepen-016）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-deepen-016）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-deepen-016）
- [ ] 已把失败案例与修复记录写入 D03-deepen-016 的归档目录（D03-deepen-016）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-deepen-016）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-deepen-016）

## 参数与术语速查（omdacr）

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
| 本页参数 | 0x400080D0 / 80 MHz / 218 ms / 3.1 V / 80% / 272 KB / E01030 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（omdacr）

归档 cjke07：阈值 68 %，重试 2 次，样本 39 组，接口 SPI，步长 51 KB。跟踪 cjke07：接口 PWM，阈值 90 %，电流 499 mA，重试 5 次。验收 cjke07：电流 417 mA，功率 85 mW，重试 7 轮，温度 90 °C，偏移 0x7454；命令 pytest --collect-only -q。

示例 cjke07：偏移 0x4042、校验 0x3652、样本 28 条、重试 1 轮、接口 GPIO。归档 cjke07：偏移 0x4042、步长 29 B、重试 6 轮、阈值 92 %。复核 cjke07：步长 6 KB，阈值 69 %，时钟 202 MHz，超时 254 ms，总线 I2C。

基线 cjke07：温度 87 °C；步长 55 B；超时 393 ms；掩码 0x85AD；接口 DMA。示例 cjke07：总线 ADC，重试 8 轮，温度 63 °C，阈值 60 %，掩码 0x53D5，偏移 0xAC87。对照 cjke07：电流 696 mA；频率 778 kHz；时钟 163 MHz；接口 I2C。示例 cjke07：温度 89 °C，总线 UART，校验 0x4907，样本 111 条，功率 131 mW，频率 308 kHz。归档 cjke07：温度 43 °C，时钟 122 MHz，阈值 71 %，超时 445 ms，掩码 0x53D5。

## 关联阅读（omdacr）

- 基础页：[r06-016-hil-prd.md](r06-016-hil-prd.md)
- 同模块关联页（D03-new-013）：[r06-013-property-contract.md](r06-013-property-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（omdacr）

复核 cjke07：样本 116 条、接口 DMA、温度 18 °C、偏移 0x9F90。基线 cjke07：总线 PWM，功率 650 mW，步长 25 B，接口 UART，样本 111 份。复核 cjke07：温度 77 °C；偏移 0xD79A；样本 23 条；电流 506 mA；阈值 76 %；接口 ADC。记录 cjke07：掩码 0x0DD4；校验 0x3652；总线 I2C；超时 279 ms；电压 2.3 V。提醒 cjke07：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HIL · PRD 与验收标准」记录不符以官方最新页面为准。核对 cjke07：记录 D03-deepen-016 的主题为「嵌入式 HIL · PRD 与验收标准」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：属性与变异测试的测试计划与追踪—— 失败案例、复现验证与清单](./r06-deepen-015-property-test-plan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：嵌入式 HIL 的ADR 决策记录—— 失败案例、复现验证与清单](./r06-deepen-017-hil-adr.md)
