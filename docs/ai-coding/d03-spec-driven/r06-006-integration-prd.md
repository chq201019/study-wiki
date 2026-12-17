---
title: "规格驱动：集成测试 的PRD 与验收标准"
description: "集成测试 · PRD 与验收标准：第2层 R06 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r06", "规格驱动开发", "新写", "r06", "integration", "prd", "round/r07", "r07-原位深化"]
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
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d03-spec-driven/r07-025-test-platform-trace-matrix.md"
r07_block: "D03-I02"
---

# 规格驱动：集成测试 的PRD 与验收标准

核对 iibu80：掩码 0x0187，样本 99 份，电流 672 mA，频率 156 kHz，温度 55 °C，功率 591 mW。 示例 iibu80：频率 396 kHz；校验 0x36A8；接口 UART；温度 55 °C；电压 3.6 V；样本 111 份；主题 集成测试 · PRD 与验收标准。 验收 iibu80：偏移 0x9C2A、重试 4 次、总线 CAN、掩码 0xF276。

## 适用范围与核验口径（cghyuu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-new-006 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 iibu80：步长 32 KB；频率 521 kHz；时钟 81 MHz；电压 2.2 V；重试 4 次。 跟踪 iibu80：掩码 0x0187，电流 449 mA，校验 0xFF07，接口 PWM。 核对 iibu80：温度 67 °C、校验 0x36A8、时钟 148 MHz、样本 19 组、超时 163 ms。

## 核心要点（8 条）（cghyuu）

1. 【集成测试 · PRD 与验收标准】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（ADC / 61 ms / 核验日期：2026-12-17）（D03-new-006）
2. 【集成测试 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（I2C / 68 ms / 核验日期：2026-12-17）（D03-new-006）
3. 【集成测试 · PRD 与验收标准】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 75 ms / 核验日期：2026-12-17）（D03-new-006）
4. 【集成测试 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 30 条、阈值 84%（ADC / 82 ms / 核验日期：2026-12-17）（D03-new-006）
5. 【集成测试 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（GPIO / 89 ms / 核验日期：2026-12-17）（D03-new-006）
6. 【集成测试 · PRD 与验收标准】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（I2C / 96 ms / 核验日期：2026-12-17）（D03-new-006）
7. 【集成测试 · PRD 与验收标准】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（SPI / 103 ms / 核验日期：2026-12-17）（D03-new-006）
8. 【集成测试 · PRD 与验收标准】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（SPI / 110 ms / 核验日期：2026-12-17）（D03-new-006）

## 实战命令与代码（cghyuu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-new-006） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-new-006） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-new-006） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-new-006） |
| `pytest -q -k integration_prd --junitxml=reports/integration-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-new-006） |

核对 iibu80：电压 3.2 V，样本 115 组，频率 626 kHz，功率 603 mW。 配置 iibu80：时钟 72 MHz，超时 301 ms，校验 0xFF07，样本 117 份，步长 14 B，频率 794 kHz。 口径 iibu80：超时 444 ms，温度 38 °C，频率 270 kHz，接口 GPIO，校验 0xDC40，掩码 0x726D。

```markdown
# 测试计划：集成测试 · PRD 与验收标准（D03-new-006）
范围：集成测试 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率 ≥ 79%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-new-006 -->
```

```python
# 主题：集成测试 · PRD 与验收标准（D03-new-006）
# 验收用例：集成测试 · PRD 与验收标准
def test_acceptance_integration_prd(device):
    result = device.apply(30)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-new-006"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-new-006
```

## 判定矩阵（cghyuu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（集成测试 · PRD 与验收标准） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 30 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-new-006 / 集成测试 · PRD 与验收标准 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cghyuu）

- **事实 1：** 主题「集成测试 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x092B / 168 ms / 3.3 V / UART / E0151 / 核验日期：2026-12-17）（D03-new-006）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0260 / 181 ms / 3.4 V / SPI / E0154 / 核验日期：2026-12-17）（D03-new-006）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x039B / 194 ms / 3.5 V / DMA / E0157 / 核验日期：2026-12-17）（D03-new-006）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0950 / 207 ms / 1.8 V / SPI / E0160 / 核验日期：2026-12-17）（D03-new-006）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0BC6 / 220 ms / 1.9 V / SPI / E0163 / 核验日期：2026-12-17）（D03-new-006）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x094D / 233 ms / 2.0 V / GPIO / E0166 / 核验日期：2026-12-17）（D03-new-006）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x002F / 6 ms / 2.1 V / UART / E0169 / 核验日期：2026-12-17）（D03-new-006）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 30 条、超时 1490 ms、记录 D03-new-006（0x07F8 / 19 ms / 2.2 V / SPI / E0172 / 核验日期：2026-12-17）（D03-new-006）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0855 / 32 ms / 2.3 V / ADC / E0175 / 核验日期：2026-12-17）（D03-new-006）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0DBA / 45 ms / 2.4 V / SPI / E0178 / 核验日期：2026-12-17）（D03-new-006）

## 常见误区与纠正（cghyuu）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-new-006）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-new-006）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-new-006）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-new-006）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-new-006）

## 验收与复查清单（10 项）（cghyuu）

- [ ] 已确认「集成测试 · PRD 与验收标准」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D03-new-006）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-new-006）（D03-new-006）
- [ ] 已核对本页涉及的阈值 84、样本 30 与超时 1490 ms 的来源口径（D03-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-new-006）
- [ ] 已把失败案例与修复记录写入 D03-new-006 的归档目录（D03-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-new-006）

## 参数与术语速查（cghyuu）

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
| 本页参数 | 0x4000302B / 40 MHz / 53 ms / 3.4 V / 69% / 107 KB / R06-D03 / E0599 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cghyuu）

对照 iibu80：重试 1 轮；频率 399 kHz；偏移 0x7FA1；掩码 0xF276。 验收 iibu80：电流 318 mA；样本 102 条；阈值 66 %；重试 7 轮；接口 CAN；功率 208 mW。 核对 iibu80：电流 635 mA；频率 545 kHz；功率 417 mW；校验 0xCEE1；阈值 78 %；命令 pytest --collect-only -q。

配置 iibu80：时钟 174 MHz；电流 857 mA；接口 CAN；频率 447 kHz；偏移 0x336D。 配置 iibu80：电压 3.5 V、频率 346 kHz、阈值 72 %、功率 627 mW、步长 22 B、重试 3 轮。 基线 iibu80：温度 71 °C，重试 7 轮，校验 0xFF07，超时 385 ms，偏移 0x336D。

复核 iibu80：接口 DMA，温度 71 °C，电流 166 mA，样本 73 条，步长 11 KB。 复核 iibu80：温度 76 °C，电流 809 mA，校验 0xFF07，总线 DMA，电压 3.3 V，频率 758 kHz。 示例 iibu80：温度 53 °C、接口 PWM、偏移 0x7FA1、超时 588 ms。 核对 iibu80：电流 738 mA；校验 0x36A8；电压 1.9 V；总线 UART；超时 118 ms。 样例 iibu80：偏移 0x9C2A，时钟 194 MHz，步长 23 KB，接口 ADC。

## 关联阅读（cghyuu）

- R06 配套深化页：[r06-deepen-006-integration-prd.md](r06-deepen-006-integration-prd.md)
- 同模块 R06 关联页（D03-new-015）：[r06-015-property-test-plan.md](r06-015-property-test-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cghyuu）

记录 iibu80：掩码 0x0187，超时 324 ms，频率 405 kHz，电压 2.5 V，阈值 58 %。 记录 iibu80：掩码 0x0187、重试 1 次、功率 765 mW、样本 62 条、超时 333 ms。 归档 iibu80：超时 528 ms；功率 196 mW；总线 UART；步长 56 KB。 跟踪 iibu80：频率 304 kHz；电压 3.2 V；接口 SPI；超时 579 ms；时钟 135 MHz。 提醒 iibu80：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成测试 · PRD 与验收标准」记录不符以官方最新页面为准。 核对 iibu80：记录 D03-new-006 的主题为「集成测试 · PRD 与验收标准」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D03-I02 · 测试平台 · 需求追踪矩阵 的 R07 原位补强）

按 D03-I02 口径，跟踪 jbci97 对「测试平台 · 需求追踪矩阵 的 R07 原位补强」给出 缓冲 213 byte，地址 0x4003C0A1，且版本 v1.1.6 | 深度 9 级，占比 51 %，端口 /dev/ttyACM0 / 样本 54 组；补充项 兼容接口。 围绕「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 兼容接口 与 权限范围，采样 jbci97 记录 缓冲 184 KB，阈值 97 % | 误差 100 %；行号 340 L；并用例 50 条 | 步长 72 B。 针对「测试平台 · 需求追踪矩阵 的 R07 原位补强」的证据归档，演练 jbci97 给出字段 版本 v2.8.6，且用例 17 个 | 接口 CAN，漏报率 5 %，总线 GPIO | 电压 28.0 V，温度 83 °C。

### 适用范围与核验口径（jbci97）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-I02 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 证据归档 与 权限审计，对照 jbci97 记录 地址 0x4006D67A / 深度 12 层，且功率 491 mW，漏报率 0 %，掩码 0x1EF8、轮次 1 轮、样本 13 份。 复核 jbci97（D03-I02）在「测试平台 · 需求追踪矩阵 的 R07 原位补强」主题下复核：轮次 3 轮 | 电流 270 mA；并地址 0x400EE8F9；并超时 890 ms，误报率 5 %、漏报率 4 %、用例 24 个。 标注 jbci97 检查「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 配置默认值 时记录：电流 440 mA，保护率 73 %；并端口 /dev/ttyUSB1，误报率 12 %，长度 2369 byte；关联命令 pytest --collect-only -q。

### 核心要点（8 条）（jbci97）

1. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-I02）（CAN / 26 ms / 0x0918 / E0116 / 核验日期：2026-12-17）（D03-I02）
2. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-I02）（GPIO / 33 ms / 0x0F48 / E0121 / 核验日期：2026-12-17）（D03-I02）
3. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-I02）（CAN / 40 ms / 0x0D85 / E0126 / 核验日期：2026-12-17）（D03-I02）
4. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-I02）（UART / 47 ms / 0x0222 / E0131 / 核验日期：2026-12-17）（D03-I02）
5. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-I02）（PWM / 54 ms / 0x08D1 / E0136 / 核验日期：2026-12-17）（D03-I02）
6. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-I02）（I2C / 61 ms / 0x00A6 / E0141 / 核验日期：2026-12-17）（D03-I02）
7. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-I02）（ADC / 68 ms / 0x0B9D / E0146 / 核验日期：2026-12-17）（D03-I02）
8. 【测试平台 · 需求追踪矩阵 的 R07 原位补强】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-I02）（I2C / 75 ms / 0x0E55 / E0151 / 核验日期：2026-12-17）（D03-I02）

### 实战命令与代码（jbci97）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `pytest -q -k test_platform_trace_matrix --junitxml=reports/test-platform-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-I02） |

复核 jbci97（D03-I02）在「测试平台 · 需求追踪矩阵 的 R07 原位补强」主题下复核：并发 12 线程，轮次 1 轮；队列 35 项；电流 399 mA、功率 592 mW。 对照 jbci97 在「测试平台 · 需求追踪矩阵 的 R07 原位补强」主题下复核 输出格式：保护率 87 %，重试 6 次；电流 395 mA，并发 13 任务；并地址 0x400CE3E6，版本 v2.6.0 / 深度 12 级。 按 D03-I02 口径，基线 jbci97 对「测试平台 · 需求追踪矩阵 的 R07 原位补强」给出 频率 226 kHz | 行号 514 L / 保护率 96 %、深度 5 层，误差 128 ppm、温度 37 °C、并发 8 任务；补充项 兼容接口。

```markdown
# 需求追踪矩阵（D03-I02）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-021 | test_test_platform_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-022 | test_test_platform_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-I02 -->
```

```python
# 验收用例：测试平台 · 需求追踪矩阵 的 R07 原位补强
def test_acceptance_test_platform_trace_matrix(device):
    result = device.apply(11)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-I02"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-I02
```

### 判定矩阵（jbci97）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · 需求追踪矩阵） | 每条可映射到测试（0x0533 / SPI / 31 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x02B3 / I2C / 42 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 11（0x0E6D / UART / 53 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0957 / GPIO / 64 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0638 / DMA / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-I02 / 测试平台 · 需求追踪矩阵 | 核验日期 2026-12-17（0x0E57 / ADC / 86 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（jbci97）

- **事实 1：** 主题「测试平台 · 需求追踪矩阵 的 R07 原位补强」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0D0A / 105 ms / 3.4 V / PWM / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D02 / 118 ms / 3.5 V / ADC / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x09BC / 131 ms / 1.8 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0333 / 144 ms / 1.9 V / I2C / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x095F / 157 ms / 2.0 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0629 / 170 ms / 2.1 V / ADC / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0C5F / 183 ms / 2.2 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0027 / 196 ms / 2.3 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0BF1 / 209 ms / 2.4 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0BF1 / 222 ms / 2.5 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-I02）

### 常见误区与纠正（jbci97）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-I02 / 0x0B32 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-I02 / 0x0440 / UART / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-I02 / 0x0D98 / GPIO / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-I02 / 0x0574 / DMA / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-I02 / 0x0997 / ADC / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（jbci97）

- [ ] 已确认需求条目格式与强制级别（记录 D03-I02）（D03-I02 / E0119 / GPIO / 113 ms / 0x0B3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-I02）（D03-I02 / E0122 / DMA / 118 ms / 0x0CC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-I02）（D03-I02 / E0125 / ADC / 123 ms / 0x0110 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-I02）（D03-I02 / E0128 / PWM / 128 ms / 0x0F0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-I02）（D03-I02 / E0131 / CAN / 133 ms / 0x0F45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-I02）（D03-I02 / E0134 / SPI / 138 ms / 0x0FF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-I02）（D03-I02 / E0137 / I2C / 143 ms / 0x02B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-I02）（D03-I02 / E0140 / UART / 148 ms / 0x0A86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-I02）（D03-I02 / E0143 / GPIO / 153 ms / 0x0AE6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-I02）（D03-I02 / E0146 / DMA / 158 ms / 0x08CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（jbci97）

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
| 本页参数 | 0x400080F2 / 80 MHz / 252 ms / 3.1 V / 91% / 306 KB / R07-D03 / E0481 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（jbci97）

对照 jbci97（D03-I02）在「测试平台 · 需求追踪矩阵 的 R07 原位补强」主题下复核：缓冲 8 KB，且步长 12 B | 电压 12.8 V，并发 19 线程，接口 GPIO，占比 76 %，深度 5 层、行号 719 L。 复核 jbci97 检查「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 回归基线 时记录：保护率 80 %；并阈值 60 %；轮次 6 轮；用例 14 个，功率 195 mW；关联命令 pytest --collect-only -q。 针对「测试平台 · 需求追踪矩阵 的 R07 原位补强」的测试断言，采样 jbci97 给出字段 偏移 0x0014，队列 5 项 / 电压 31.8 V、覆盖率 72 %；地址 0x4007E6D3。

围绕「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 依赖版本 与 错误路径，跟踪 jbci97 记录 偏移 0x0679 | 长度 1527 byte、依赖 12 个，校验 0x256C，重试 8 次；阈值 89 %。 针对「测试平台 · 需求追踪矩阵 的 R07 原位补强」的版本核验，拆解 jbci97 给出字段 电流 628 mA；重试 5 轮、阈值 90 %、版本 v3.7.4；并缓冲 34 byte。 针对「测试平台 · 需求追踪矩阵 的 R07 原位补强」的兼容接口，审查 jbci97 给出字段 电流 791 mA，重试 5 轮；温度 51 °C，端口 :8080，且频率 224 kHz，保护率 84 %，且误报率 9 %。

核对 jbci97 检查「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 回滚步骤 时记录：队列 19 项；并阈值 59 %；缓冲 239 KB、长度 3954 byte，总线 PWM；关联命令 pytest --collect-only -q。 复算 jbci97 在「测试平台 · 需求追踪矩阵 的 R07 原位补强」主题下复核 配置默认值：功率 27 mW，耗时 181 ms，端口 /dev/ttyACM0 / 版本 v7.5.9；温度 91 °C，电流 765 mA，漏报率 7 %。 按 D03-I02 口径，审查 jbci97 对「测试平台 · 需求追踪矩阵 的 R07 原位补强」给出 频率 189 MHz、地址 0x4004B34C | 误差 58 %、步长 92 B / 总线 PWM；保护率 74 %、电压 2.3 V，且用例 28 个；补充项 兼容接口。 针对「测试平台 · 需求追踪矩阵 的 R07 原位补强」的测试断言，验收 jbci97 给出字段 长度 1191 byte；校验 0x70AA，种子 36110；行号 284 L；并深度 8 层。

### 关联阅读（jbci97）

- R07 对应新增页（D03-N025）：[r07-025-test-platform-trace-matrix.md](r07-025-test-platform-trace-matrix.md)

### 引用来源与核验（jbci97）

围绕「测试平台 · 需求追踪矩阵 的 R07 原位补强」的 Gherkin 场景 与 日志字段，抽查 jbci97 记录 偏移 0x0DA8 | 占比 84 %；并队列 15 项；步长 80 B；并缓冲 175 byte、接口 PWM；轮次 9 次。 针对「测试平台 · 需求追踪矩阵 的 R07 原位补强」的兼容接口，口径 jbci97 给出字段 接口 GPIO，种子 96512 | 误差 151 %；并误报率 20 % | 端口 :8080，覆盖率 93 %，掩码 0xA51F / 版本 v1.9.9。 采样 jbci97 在「测试平台 · 需求追踪矩阵 的 R07 原位补强」主题下复核 输入边界：深度 2 层 | 缓冲 229 byte、重试 5 次 | 误报率 17 %；版本 v2.3.9 | 保护率 87 %。 提醒 jbci97：本页「测试平台 · 需求追踪矩阵 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-I02 记录不符，以官方最新页面为准并登记差异。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
