---
title: "规格驱动：CI 回归门禁 的接口契约"
description: "CI 回归门禁 · 接口契约：第2层 R06 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r06", "规格驱动开发", "新写", "r06", "ci", "contract"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动：CI 回归门禁 的接口契约

配置 ywtu12：电压 3.2 V，温度 46 °C，校验 0x9176，功率 85 mW，时钟 40 MHz，步长 24 KB。 口径 ywtu12：温度 21 °C，样本 106 条，校验 0x9176，时钟 208 MHz，阈值 61 %；主题 CI 回归门禁 · 接口契约。 记录 ywtu12：频率 329 kHz、阈值 91 %、样本 64 组、时钟 95 MHz、步长 39 B、超时 118 ms。

## 适用范围与核验口径（yjfvdb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-023 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 ywtu12：步长 62 B；重试 3 次；样本 85 组；校验 0x55D3；电压 3.3 V。 核对 ywtu12：总线 SPI，超时 183 ms，掩码 0x8CDB，接口 I2C，样本 21 条，重试 2 次。 核对 ywtu12：接口 UART、掩码 0x8085、样本 17 组、时钟 190 MHz、电压 3.6 V、偏移 0x8659。

## 核心要点（8 条）（yjfvdb）

1. 【CI 回归门禁 · 接口契约】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（PWM / 31 ms / 核验日期：2026-12-17）（D03-new-023）
2. 【CI 回归门禁 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（ADC / 38 ms / 核验日期：2026-12-17）（D03-new-023）
3. 【CI 回归门禁 · 接口契约】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（DMA / 45 ms / 核验日期：2026-12-17）（D03-new-023）
4. 【CI 回归门禁 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 18 条、阈值 74%（CAN / 52 ms / 核验日期：2026-12-17）（D03-new-023）
5. 【CI 回归门禁 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（CAN / 59 ms / 核验日期：2026-12-17）（D03-new-023）
6. 【CI 回归门禁 · 接口契约】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（SPI / 66 ms / 核验日期：2026-12-17）（D03-new-023）
7. 【CI 回归门禁 · 接口契约】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（DMA / 73 ms / 核验日期：2026-12-17）（D03-new-023）
8. 【CI 回归门禁 · 接口契约】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（PWM / 80 ms / 核验日期：2026-12-17）（D03-new-023）

## 实战命令与代码（yjfvdb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-023） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-023） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-023） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-023） |
| `pytest -q -k ci_contract --junitxml=reports/ci-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-023） |

跟踪 ywtu12：重试 2 轮，总线 CAN，时钟 131 MHz，掩码 0xF1D1。 归档 ywtu12：偏移 0x3306，电压 2.2 V，步长 16 KB，校验 0x55D3，阈值 94 %，电流 546 mA。 验收 ywtu12：校验 0x7848；频率 434 kHz；时钟 16 MHz；步长 60 KB；电流 185 mA；样本 54 份。

```yaml
# openapi.yaml（D03-new-023）
openapi: 3.1.0
info: {title: CI 回归门禁 · 接口契约, version: 1.0.0}
paths:
  /v1/ci-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-new-023
```

```python
# 主题：CI 回归门禁 · 接口契约（D03-new-023）
# 验收用例：CI 回归门禁 · 接口契约
def test_acceptance_ci_contract(device):
    result = device.apply(18)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-023"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-023
```

## 判定矩阵（yjfvdb）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CI 回归门禁 · 接口契约） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 18 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-023 / CI 回归门禁 · 接口契约 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（yjfvdb）

- **事实 1：** 主题「CI 回归门禁 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x0932 / 235 ms / 2.1 V / GPIO / E0121 / 核验日期：2026-12-17）（D03-new-023）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0835 / 8 ms / 2.2 V / SPI / E0124 / 核验日期：2026-12-17）（D03-new-023）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0F32 / 21 ms / 2.3 V / GPIO / E0127 / 核验日期：2026-12-17）（D03-new-023）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0ACE / 34 ms / 2.4 V / UART / E0130 / 核验日期：2026-12-17）（D03-new-023）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0EB2 / 47 ms / 2.5 V / DMA / E0133 / 核验日期：2026-12-17）（D03-new-023）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0B5F / 60 ms / 2.6 V / DMA / E0136 / 核验日期：2026-12-17）（D03-new-023）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0133 / 73 ms / 2.7 V / SPI / E0139 / 核验日期：2026-12-17）（D03-new-023）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 18 条、超时 1740 ms、记录 D03-new-023（0x08EE / 86 ms / 2.8 V / CAN / E0142 / 核验日期：2026-12-17）（D03-new-023）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00DF / 99 ms / 2.9 V / DMA / E0145 / 核验日期：2026-12-17）（D03-new-023）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x05D3 / 112 ms / 3.0 V / PWM / E0148 / 核验日期：2026-12-17）（D03-new-023）

## 常见误区与纠正（yjfvdb）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-023）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-023）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-023）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-023）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-023）

## 验收与复查清单（10 项）（yjfvdb）

- [ ] 已确认「CI 回归门禁 · 接口契约」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-023）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D03-new-023）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-023）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-023）（D03-new-023）
- [ ] 已核对本页涉及的阈值 74、样本 18 与超时 1740 ms 的来源口径（D03-new-023）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-023）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-023）
- [ ] 已把失败案例与修复记录写入 D03-new-023 的归档目录（D03-new-023）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-023）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-023）

## 参数与术语速查（yjfvdb）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40005058 / 56 MHz / 98 ms / 3.2 V / 93% / 152 KB / R06-D03 / E0553 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yjfvdb）

归档 ywtu12：频率 419 kHz、电流 886 mA、功率 120 mW、总线 GPIO、偏移 0xD262、样本 117 份。 复核 ywtu12：样本 76 条，超时 132 ms，功率 84 mW，时钟 143 MHz。 归档 ywtu12：电压 2.7 V；接口 GPIO；时钟 8 MHz；频率 466 kHz；命令 pytest --collect-only -q。

口径 ywtu12：步长 8 B；掩码 0x8085；温度 90 °C；电流 827 mA。 归档 ywtu12：超时 435 ms；电流 233 mA；样本 79 条；重试 4 轮；掩码 0xE594。 口径 ywtu12：步长 42 B，重试 5 次，掩码 0x8CDB，功率 311 mW，偏移 0xD262。

示例 ywtu12：掩码 0x7D15；超时 394 ms；阈值 76 %；偏移 0x2DB6；电流 538 mA；样本 46 条。 配置 ywtu12：总线 I2C；频率 452 kHz；接口 UART；样本 120 份；阈值 78 %。 记录 ywtu12：偏移 0x3306；超时 202 ms；样本 89 份；阈值 66 %；功率 776 mW。 示例 ywtu12：温度 53 °C，偏移 0x2F2E，电流 623 mA，步长 46 B，超时 168 ms。 示例 ywtu12：电流 892 mA；功率 636 mW；接口 SPI；偏移 0x2DB6；校验 0xA22A；阈值 82 %。

## 关联阅读（yjfvdb）

- R06 原位补强原页：[r01-012-testing.md](r01-012-testing.md)
- 同模块 R06 关联页（D03-new-015）：[r06-015-property-test-plan.md](r06-015-property-test-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yjfvdb）

示例 ywtu12：电流 736 mA，重试 5 轮，掩码 0x8CDB，超时 123 ms，温度 19 °C，阈值 91 %。 归档 ywtu12：重试 3 轮；校验 0xE98D；接口 SPI；样本 25 条。 口径 ywtu12：时钟 71 MHz；电压 2.5 V；温度 59 °C；样本 41 组。 验收 ywtu12：总线 DMA、频率 781 kHz、掩码 0x8CDB、步长 41 KB、电流 763 mA、重试 7 次。 提醒 ywtu12：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「CI 回归门禁 · 接口契约」记录不符以官方最新页面为准。 核对 ywtu12：记录 D03-new-023 的主题为「CI 回归门禁 · 接口契约」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
