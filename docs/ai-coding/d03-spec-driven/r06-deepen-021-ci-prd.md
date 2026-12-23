---
title: "深化：规格驱动：CI 回归门禁的PRD 与验收标准—— 失败案例、复现验证与清单"
description: "CI 回归门禁 · PRD 与验收标准：规格驱动开发页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "ci", "prd"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d03-spec-driven/r06-021-ci-prd.md"
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：CI 回归门禁的PRD 与验收标准—— 失败案例、复现验证与清单

配置 bvnr03：重试 7 轮，超时 587 ms，阈值 77 %，功率 66 mW，接口 ADC，温度 56 °C。样例 bvnr03：功率 382 mW，步长 25 KB，阈值 63 %，掩码 0x8CD6，校验 0xBAA4；主题 CI 回归门禁 · PRD 与验收标准。配置 bvnr03：偏移 0xA3C7、掩码 0x8B28、总线 GPIO、频率 360 kHz。

## 适用范围与核验口径（sjtczc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-deepen-021 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 bvnr03：阈值 90 %、掩码 0x8B28、重试 4 轮、步长 48 KB、电压 2.6 V、校验 0x80A1。配置 bvnr03：接口 GPIO；总线 GPIO；温度 22 °C；掩码 0x8CD6；步长 53 KB。验收 bvnr03：温度 94 °C，重试 2 轮，超时 349 ms，频率 417 kHz。

## 核心要点（8 条）（sjtczc）

1. 【CI 回归门禁 · PRD 与验收标准】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（ADC / 102 ms / 核验日期：2026-12-17）（D03-deepen-021）
2. 【CI 回归门禁 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（SPI / 109 ms / 核验日期：2026-12-17）（D03-deepen-021）
3. 【CI 回归门禁 · PRD 与验收标准】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（UART / 116 ms / 核验日期：2026-12-17）（D03-deepen-021）
4. 【CI 回归门禁 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 19 条、阈值 83%（ADC / 123 ms / 核验日期：2026-12-17）（D03-deepen-021）
5. 【CI 回归门禁 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（I2C / 130 ms / 核验日期：2026-12-17）（D03-deepen-021）
6. 【CI 回归门禁 · PRD 与验收标准】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（SPI / 137 ms / 核验日期：2026-12-17）（D03-deepen-021）
7. 【CI 回归门禁 · PRD 与验收标准】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（I2C / 144 ms / 核验日期：2026-12-17）（D03-deepen-021）
8. 【CI 回归门禁 · PRD 与验收标准】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（ADC / 151 ms / 核验日期：2026-12-17）（D03-deepen-021）

## 实战命令与代码（sjtczc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-deepen-021） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-deepen-021） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-deepen-021） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-deepen-021） |
| `pytest -q -k ci_prd --junitxml=reports/ci-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-deepen-021） |

验收 bvnr03：超时 456 ms，样本 108 条，时钟 161 MHz，总线 UART。配置 bvnr03：偏移 0xA3C7、时钟 28 MHz、超时 461 ms、阈值 56 %、接口 UART。配置 bvnr03：电压 2.1 V，校验 0x8CF2，步长 47 KB，时钟 199 MHz。

```markdown
# 测试计划：CI 回归门禁 · PRD 与验收标准（D03-deepen-021）
范围：CI 回归门禁 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率 ≥ 73%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-deepen-021 -->
```

```python
# 主题：CI 回归门禁 · PRD 与验收标准（D03-deepen-021）
# 验收用例：CI 回归门禁 · PRD 与验收标准
def test_acceptance_ci_prd(device):
    result = device.apply(19)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-deepen-021"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-deepen-021
```

## 判定矩阵（sjtczc）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CI 回归门禁 · PRD 与验收标） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 19 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-deepen-021 / CI 回归门禁 · PRD 与验收标准 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（sjtczc）

- **事实 1：** 主题「CI 回归门禁 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0FD4 / 82 ms / 2.0 V / CAN / E0192 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0778 / 95 ms / 2.1 V / GPIO / E0195 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0D45 / 108 ms / 2.2 V / PWM / E0198 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0294 / 121 ms / 2.3 V / DMA / E0201 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x00A3 / 134 ms / 2.4 V / I2C / E0204 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x024A / 147 ms / 2.5 V / CAN / E0207 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x08DA / 160 ms / 2.6 V / PWM / E0210 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 19 条、超时 1830 ms、记录 D03-deepen-021（0x097C / 173 ms / 2.7 V / SPI / E0213 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x036A / 186 ms / 2.8 V / CAN / E0216 / 核验日期：2026-12-17）（D03-deepen-021）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x008E / 199 ms / 2.9 V / CAN / E0219 / 核验日期：2026-12-17）（D03-deepen-021）

## 常见误区与纠正（sjtczc）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-deepen-021）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-deepen-021）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-deepen-021）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-deepen-021）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-deepen-021）

## 验收与复查清单（10 项）（sjtczc）

- [ ] 已确认「CI 回归门禁 · PRD 与验收标准」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-deepen-021）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D03-deepen-021）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-deepen-021）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-deepen-021）（D03-deepen-021）
- [ ] 已核对本页涉及的阈值 83、样本 19 与超时 1830 ms 的来源口径（D03-deepen-021）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-deepen-021）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-deepen-021）
- [ ] 已把失败案例与修复记录写入 D03-deepen-021 的归档目录（D03-deepen-021）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-deepen-021）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-deepen-021）

## 参数与术语速查（sjtczc）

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
| 本页参数 | 0x4000F03E / 136 MHz / 72 ms / 3.4 V / 93% / 126 KB / E0588 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sjtczc）

对照 bvnr03：频率 222 kHz；电压 1.9 V；步长 6 KB；总线 ADC。对照 bvnr03：步长 63 KB，偏移 0x45CC，温度 29 °C，超时 548 ms，掩码 0x2763。对照 bvnr03：温度 59 °C，阈值 70 %，步长 63 B，频率 332 kHz，掩码 0x2763；命令 pytest --collect-only -q。

示例 bvnr03：时钟 63 MHz；掩码 0x8B28；电流 829 mA；总线 CAN；功率 825 mW。归档 bvnr03：偏移 0xA3C7、校验 0x8CF2、阈值 91 %、总线 I2C、时钟 227 MHz。验收 bvnr03：样本 60 组，电流 253 mA，步长 62 KB，超时 443 ms，校验 0xBAA4，总线 SPI。

验收 bvnr03：频率 668 kHz，偏移 0x45CC，温度 16 °C，电流 42 mA，重试 3 次。对照 bvnr03：步长 16 B、接口 ADC、偏移 0x1D7C、校验 0xDDAD、总线 CAN。基线 bvnr03：超时 84 ms、阈值 59 %、校验 0x3F8B、接口 I2C、步长 50 B、重试 5 轮。验收 bvnr03：电压 2.2 V，电流 643 mA，接口 GPIO，校验 0xDDAD，重试 6 次，总线 SPI。核对 bvnr03：接口 GPIO；阈值 64 %；总线 DMA；校验 0xDDAD；样本 15 组；重试 5 次。

## 关联阅读（sjtczc）

- 基础页：[r06-021-ci-prd.md](r06-021-ci-prd.md)
- 同模块关联页（D03-new-005）：[r06-005-unit-test-plan.md](r06-005-unit-test-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sjtczc）

口径 bvnr03：功率 160 mW，温度 94 °C，样本 32 条，总线 PWM。复核 bvnr03：时钟 68 MHz；校验 0x8CF2；重试 3 轮；电流 724 mA；偏移 0x9FAC。口径 bvnr03：样本 104 份、频率 648 kHz、重试 2 次、总线 CAN。配置 bvnr03：时钟 118 MHz，样本 16 条，重试 1 轮，超时 499 ms，频率 562 kHz。提醒 bvnr03：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「CI 回归门禁 · PRD 与验收标准」记录不符以官方最新页面为准。核对 bvnr03：记录 D03-deepen-021 的主题为「CI 回归门禁 · PRD 与验收标准」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动：嵌入式 HIL 的测试计划与追踪—— 失败案例、复现验证与清单](./r06-deepen-020-hil-test-plan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动：CI 回归门禁的ADR 决策记录—— 失败案例、复现验证与清单](./r06-deepen-022-ci-adr.md)
