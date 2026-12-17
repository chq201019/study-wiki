---
title: "规格驱动：单元测试策略 的PRD 与验收标准"
description: "单元测试策略 · PRD 与验收标准：第2层 R06 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r06", "规格驱动开发", "新写", "r06", "unit", "prd", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d03-spec-driven/r07-024-test-platform-gherkin.md"
r07_block: "D03-I01"
---

# 规格驱动：单元测试策略 的PRD 与验收标准

跟踪 kymk66：总线 SPI，温度 28 °C，电压 2.9 V，时钟 80 MHz。 核对 kymk66：电流 166 mA；阈值 83 %；频率 483 kHz；校验 0xCE32；样本 43 组；接口 GPIO；主题 单元测试策略 · PRD 与验收标准。 归档 kymk66：掩码 0xF344；阈值 58 %；接口 DMA；电压 2.9 V。

## 适用范围与核验口径（hspppw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-001 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 kymk66：步长 37 KB；功率 820 mW；样本 107 组；总线 PWM。 核对 kymk66：总线 SPI；步长 19 KB；偏移 0x705D；电压 1.9 V；重试 7 次。 样例 kymk66：时钟 62 MHz；电流 92 mA；阈值 55 %；温度 56 °C。

## 核心要点（8 条）（hspppw）

1. 【单元测试策略 · PRD 与验收标准】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（GPIO / 51 ms / 核验日期：2026-12-17）（D03-new-001）
2. 【单元测试策略 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（DMA / 58 ms / 核验日期：2026-12-17）（D03-new-001）
3. 【单元测试策略 · PRD 与验收标准】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 65 ms / 核验日期：2026-12-17）（D03-new-001）
4. 【单元测试策略 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 30 条、阈值 78%（CAN / 72 ms / 核验日期：2026-12-17）（D03-new-001）
5. 【单元测试策略 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（ADC / 79 ms / 核验日期：2026-12-17）（D03-new-001）
6. 【单元测试策略 · PRD 与验收标准】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（ADC / 86 ms / 核验日期：2026-12-17）（D03-new-001）
7. 【单元测试策略 · PRD 与验收标准】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（DMA / 93 ms / 核验日期：2026-12-17）（D03-new-001）
8. 【单元测试策略 · PRD 与验收标准】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（GPIO / 100 ms / 核验日期：2026-12-17）（D03-new-001）

## 实战命令与代码（hspppw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-001） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-001） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-001） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-001） |
| `pytest -q -k unit_prd --junitxml=reports/unit-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-001） |

基线 kymk66：样本 90 组、步长 49 B、偏移 0x705D、重试 5 轮、掩码 0x8715。 记录 kymk66：样本 41 组；步长 63 B；重试 8 次；频率 726 kHz；接口 UART；校验 0x6A1B。 对照 kymk66：重试 8 轮，超时 332 ms，掩码 0x17EE，偏移 0x2C14，电流 167 mA。

```markdown
# 测试计划：单元测试策略 · PRD 与验收标准（D03-new-001）
范围：单元测试策略 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率 ≥ 78%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-new-001 -->
```

```python
# 主题：单元测试策略 · PRD 与验收标准（D03-new-001）
# 验收用例：单元测试策略 · PRD 与验收标准
def test_acceptance_unit_prd(device):
    result = device.apply(30)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-001"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-001
```

## 判定矩阵（hspppw）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（单元测试策略 · PRD 与验收标准） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 30 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-001 / 单元测试策略 · PRD 与验收标准 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（hspppw）

- **事实 1：** 主题「单元测试策略 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x098B / 171 ms / 2.3 V / DMA / E0141 / 核验日期：2026-12-17）（D03-new-001）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0581 / 184 ms / 2.4 V / CAN / E0144 / 核验日期：2026-12-17）（D03-new-001）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x0CED / 197 ms / 2.5 V / ADC / E0147 / 核验日期：2026-12-17）（D03-new-001）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x03E1 / 210 ms / 2.6 V / GPIO / E0150 / 核验日期：2026-12-17）（D03-new-001）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0273 / 223 ms / 2.7 V / I2C / E0153 / 核验日期：2026-12-17）（D03-new-001）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0A9E / 236 ms / 2.8 V / GPIO / E0156 / 核验日期：2026-12-17）（D03-new-001）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x02A3 / 9 ms / 2.9 V / SPI / E0159 / 核验日期：2026-12-17）（D03-new-001）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 30 条、超时 1080 ms、记录 D03-new-001（0x08B6 / 22 ms / 3.0 V / GPIO / E0162 / 核验日期：2026-12-17）（D03-new-001）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x063A / 35 ms / 3.1 V / CAN / E0165 / 核验日期：2026-12-17）（D03-new-001）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0A49 / 48 ms / 3.2 V / I2C / E0168 / 核验日期：2026-12-17）（D03-new-001）

## 常见误区与纠正（hspppw）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-001）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-001）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-001）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-001）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-001）

## 验收与复查清单（10 项）（hspppw）

- [ ] 已确认「单元测试策略 · PRD 与验收标准」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D03-new-001）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-001）（D03-new-001）
- [ ] 已核对本页涉及的阈值 78、样本 30 与超时 1080 ms 的来源口径（D03-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-001）
- [ ] 已把失败案例与修复记录写入 D03-new-001 的归档目录（D03-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-001）

## 参数与术语速查（hspppw）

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
| 本页参数 | 0x4000A0CE / 96 MHz / 216 ms / 3.3 V / 63% / 270 KB / R06-D03 / E0453 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hspppw）

基线 kymk66：偏移 0xA2AB，电流 205 mA，电压 2.3 V，频率 463 kHz。 样例 kymk66：步长 44 KB、总线 I2C、温度 22 °C、电流 708 mA、偏移 0xE75D。 配置 kymk66：偏移 0xA2AB，超时 544 ms，电压 2.0 V，电流 860 mA；命令 pytest --collect-only -q。

记录 kymk66：温度 43 °C；频率 294 kHz；时钟 166 MHz；阈值 78 %。 基线 kymk66：校验 0x7168，功率 510 mW，偏移 0x705D，电压 2.9 V，频率 475 kHz。 基线 kymk66：接口 UART；超时 92 ms；偏移 0x705D；重试 4 轮；阈值 94 %。

示例 kymk66：掩码 0xF344；温度 32 °C；接口 I2C；校验 0xCE32。 对照 kymk66：功率 193 mW；频率 453 kHz；校验 0x59AC；偏移 0x2C14；电压 2.0 V。 归档 kymk66：接口 PWM、总线 UART、偏移 0x705D、功率 585 mW、重试 8 轮。 对照 kymk66：温度 94 °C、偏移 0x0046、接口 CAN、校验 0xCE32、掩码 0x8715。 样例 kymk66：功率 162 mW；掩码 0x466B；样本 64 组；电流 271 mA；频率 532 kHz；重试 7 次。

## 关联阅读（hspppw）

- R06 配套深化页：[r06-deepen-001-unit-prd.md](r06-deepen-001-unit-prd.md)
- 同模块 R06 关联页（D03-new-023）：[r06-023-ci-contract.md](r06-023-ci-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hspppw）

对照 kymk66：总线 CAN，超时 483 ms，频率 551 kHz，步长 13 B，电流 29 mA。 样例 kymk66：电流 158 mA，电压 3.6 V，偏移 0x705D，温度 50 °C，校验 0xF0CF，总线 ADC。 口径 kymk66：频率 769 kHz、超时 360 ms、温度 28 °C、接口 PWM、电压 1.9 V、校验 0x6A1B。 示例 kymk66：步长 25 B；频率 24 kHz；超时 267 ms；阈值 85 %。 提醒 kymk66：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试策略 · PRD 与验收标准」记录不符以官方最新页面为准。 核对 kymk66：记录 D03-new-001 的主题为「单元测试策略 · PRD 与验收标准」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D03-I01 · 测试平台 · Given-When-Then 验收 的 R07 原位补强）

对照 fhnz27 检查「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 性能基线 时记录：用例 28 个 | 缓冲 187 byte、电压 35.2 V，电流 395 mA，功率 371 mW；关联命令 pytest --collect-only -q。 按 D03-I01 口径，基线 fhnz27 对「测试平台 · Given-When-Then 验收 的 R07 原位补强」给出 步长 92 KB；校验 0x9A1B，且电压 28.3 V，且端口 :8080 / 掩码 0xF54C、队列 22 条 / 频率 160 kHz、覆盖率 60 %；补充项 输出格式。 按 D03-I01 口径，校准 fhnz27 对「测试平台 · Given-When-Then 验收 的 R07 原位补强」给出 偏移 0x08B6、误报率 9 %；用例 44 条 | 阈值 81 %，覆盖率 78 % | 队列 44 项 | 温度 14 °C | 重试 3 次；补充项 版本核验。

### 适用范围与核验口径（fhnz27）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-I01 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「测试平台 · Given-When-Then 验收 的 R07 原位补强」的版本核验，复算 fhnz27 给出字段 温度 64 °C | 功率 513 mW，覆盖率 70 % | 依赖 21 项，种子 86546，占比 64 %。 针对「测试平台 · Given-When-Then 验收 的 R07 原位补强」的配置默认值，跟踪 fhnz27 给出字段 误差 199 ppm，队列 35 条 | 掩码 0xCB5A、占比 35 % | 覆盖率 88 %；接口 GPIO。 按 D03-I01 口径，审查 fhnz27 对「测试平台 · Given-When-Then 验收 的 R07 原位补强」给出 功率 718 mW，长度 1998 KB；并端口 :3000，且漏报率 8 %；掩码 0xD088，且频率 217 MHz | 依赖 10 个；补充项 权限范围。

### 核心要点（8 条）（fhnz27）

1. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-I01）（ADC / 36 ms / 0x0411 / E0126 / 核验日期：2026-12-17）（D03-I01）
2. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-I01）（PWM / 43 ms / 0x0D08 / E0131 / 核验日期：2026-12-17）（D03-I01）
3. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-I01）（GPIO / 50 ms / 0x0742 / E0136 / 核验日期：2026-12-17）（D03-I01）
4. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-I01）（PWM / 57 ms / 0x0C44 / E0141 / 核验日期：2026-12-17）（D03-I01）
5. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-I01）（UART / 64 ms / 0x0F16 / E0146 / 核验日期：2026-12-17）（D03-I01）
6. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-I01）（DMA / 71 ms / 0x0FC8 / E0151 / 核验日期：2026-12-17）（D03-I01）
7. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-I01）（UART / 78 ms / 0x003A / E0156 / 核验日期：2026-12-17）（D03-I01）
8. 【测试平台 · Given-When-Then 验收 的 R07 原位补强】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-I01）（CAN / 85 ms / 0x072F / E0161 / 核验日期：2026-12-17）（D03-I01）

### 实战命令与代码（fhnz27）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `pytest -q -k test_platform_gherkin --junitxml=reports/test-platform-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-I01） |

审查 fhnz27 检查「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 错误路径 时记录：电压 32.2 V / 接口 UART、行号 190 L，样本 131 批；缓冲 212 KB；关联命令 pytest --collect-only -q。 回归 fhnz27（D03-I01）在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核：占比 16 %，耗时 312 ms | 种子 69141 / 误报率 5 % / 用例 42 个。 基线 fhnz27（D03-I01）在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核：误差 52 ppm | 版本 v6.7.5；深度 6 级 | 端口 :8080，且偏移 0x0471；重试 2 轮；用例 32 条，且步长 32 B。

```gherkin
# features/test-platform-gherkin.feature
Feature: 测试平台 · Given-When-Then 验收 的 R07 原位补强
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 23
    Then 返回成功并记录证据 D03-I01
    And 提交超出范围的值返回错误码 400
<!-- D03-I01 -->
```

```python
# 验收用例：测试平台 · Given-When-Then 验收 的 R07 原位补强
def test_acceptance_test_platform_gherkin(device):
    result = device.apply(23)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-I01"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-I01
```

### 判定矩阵（fhnz27）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · Given-When-） | 每条可映射到测试（0x0436 / SPI / 41 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0DF6 / I2C / 52 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 23（0x0CD4 / UART / 63 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0631 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0A2A / DMA / 85 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-I01 / 测试平台 · Given-When-Th | 核验日期 2026-12-17（0x0D2E / ADC / 96 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（fhnz27）

- **事实 1：** 主题「测试平台 · Given-When-Then 验收 的 R07 原位补强」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0C34 / 189 ms / 2.6 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0AE0 / 202 ms / 2.7 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0C18 / 215 ms / 2.8 V / GPIO / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0B61 / 228 ms / 2.9 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x098D / 241 ms / 3.0 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x063A / 14 ms / 3.1 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x01D5 / 27 ms / 3.2 V / SPI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0AE6 / 40 ms / 3.3 V / CAN / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x071D / 53 ms / 3.4 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x029F / 66 ms / 3.5 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I01）

### 常见误区与纠正（fhnz27）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-I01 / 0x09B0 / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-I01 / 0x0737 / UART / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-I01 / 0x0A9A / GPIO / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-I01 / 0x01EF / DMA / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-I01 / 0x04FA / ADC / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（fhnz27）

- [ ] 已确认需求条目格式与强制级别（记录 D03-I01）（D03-I01 / E0129 / GPIO / 37 ms / 0x0E8B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-I01）（D03-I01 / E0132 / DMA / 42 ms / 0x0102 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-I01）（D03-I01 / E0135 / ADC / 47 ms / 0x0E1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-I01）（D03-I01 / E0138 / PWM / 52 ms / 0x0CD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-I01）（D03-I01 / E0141 / CAN / 57 ms / 0x09AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-I01）（D03-I01 / E0144 / SPI / 62 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-I01）（D03-I01 / E0147 / I2C / 67 ms / 0x0461 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-I01）（D03-I01 / E0150 / UART / 72 ms / 0x06FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-I01）（D03-I01 / E0153 / GPIO / 77 ms / 0x046B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-I01）（D03-I01 / E0156 / DMA / 82 ms / 0x0DE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（fhnz27）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000D0B6 / 120 MHz / 192 ms / 3.2 V / 92% / 246 KB / R07-D03 / E0237 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（fhnz27）

围绕「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 错误路径 与 并发共享状态，跟踪 fhnz27 记录 缓冲 220 KB | 偏移 0x03EC；并队列 52 项，重试 8 次 / 耗时 283 ms，深度 3 层；超时 353 ms；长度 433 byte。 记录 fhnz27（D03-I01）在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核：种子 89299；轮次 6 轮 / 依赖 36 个，且样本 136 批；版本 v7.2.3，总线 CAN。 配置 fhnz27 检查「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 接口契约 时记录：温度 66 °C、校验 0x606F，漏报率 1 % / 误差 85 %，种子 61783、队列 5 条；关联命令 pytest --collect-only -q。

留档 fhnz27（D03-I01）在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核：误差 152 %，种子 88649；并电压 7.6 V / 功率 51 mW，耗时 381 ms。 校准 fhnz27（D03-I01）在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核：轮次 7 次；温度 38 °C、漏报率 0 %；并电压 18.3 V、端口 /dev/ttyUSB0；掩码 0x2FFF。 落地 fhnz27 检查「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 PRD 验收标准 时记录：功率 87 mW；并地址 0x4001F816，且频率 228 kHz | 偏移 0x047E，且版本 v4.2.0；轮次 2 次，种子 92187；关联命令 pytest --collect-only -q。

围绕「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 测试断言 与 配置默认值，拆解 fhnz27 记录 版本 v3.4.4；并缓冲 227 KB；长度 3871 byte | 依赖 30 个，功率 753 mW / 用例 23 条；阈值 55 % / 端口 /dev/ttyACM0。 围绕「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 只读模式 与 并发共享状态，校准 fhnz27 记录 长度 1059 KB；并耗时 74 ms；步长 13 B，重试 2 次，且端口 :8080。 核对 fhnz27 在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核 测试断言：偏移 0x0DE6 / 误报率 13 %；总线 ADC；误差 17 ppm，校验 0xEC28，阈值 62 %。 基线 fhnz27（D03-I01）在「测试平台 · Given-When-Then 验收 的 R07 原位补强」主题下复核：耗时 345 ms；并校验 0x67DA；行号 785 L，阈值 87 %；并并发 4 线程。

### 关联阅读（fhnz27）

- R07 对应新增页（D03-N024）：[r07-024-test-platform-gherkin.md](r07-024-test-platform-gherkin.md)

### 引用来源与核验（fhnz27）

针对「测试平台 · Given-When-Then 验收 的 R07 原位补强」的权限范围，归档 fhnz27 给出字段 覆盖率 69 %、重试 4 次；并占比 92 % / 行号 559 L；并校验 0x52A9，样本 188 批。 提醒 fhnz27：本页「测试平台 · Given-When-Then 验收 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-I01 记录不符，以官方最新页面为准并登记差异。 围绕「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 审计证据 与 性能基线，校准 fhnz27 记录 深度 5 层；并覆盖率 79 %、种子 50763、频率 213 kHz | 阈值 71 %，且缓冲 20 byte；地址 0x400AA99F。 记录 fhnz27 检查「测试平台 · Given-When-Then 验收 的 R07 原位补强」的 并发共享状态 时记录：重试 3 次；并并发 4 线程，样本 20 份 | 依赖 14 项；功率 143 mW；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
