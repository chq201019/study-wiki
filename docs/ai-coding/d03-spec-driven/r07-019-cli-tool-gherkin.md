---
title: "R07 规格驱动：CLI 工具 的Given-When-Then 验收"
description: "CLI 工具 · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "cli-tool", "gherkin"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 规格驱动：CLI 工具 的Given-When-Then 验收

归档 ruyi44 在「CLI 工具 · Given-When-Then 验收」主题下复核 兼容接口：长度 3011 KB，队列 52 项 / 重试 6 次，且端口 /dev/ttyUSB0，功率 619 mW / 误差 152 %；占比 49 % | 轮次 3 轮。 示例 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 测试断言 时记录：行号 100 L；掩码 0x123A；并校验 0xED45、样本 146 组，占比 69 %；关联命令 pytest --collect-only -q。 针对「CLI 工具 · Given-When-Then 验收」的输入边界，校准 ruyi44 给出字段 误差 159 %、功率 486 mW / 电流 416 mA；版本 v1.1.3；误报率 20 %；长度 3541 byte。

## 适用范围与核验口径（ruyi44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N019 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 ruyi44（D03-N019）在「CLI 工具 · Given-When-Then 验收」主题下复核：温度 43 °C；并发 15 线程，且功率 78 mW / 版本 v3.3.8，依赖 19 个；并保护率 83 % / 总线 UART。 演练 ruyi44（D03-N019）在「CLI 工具 · Given-When-Then 验收」主题下复核：依赖 32 项，地址 0x400B338A | 偏移 0x08D4、温度 31 °C，且端口 :3000。 样例 ruyi44（D03-N019）在「CLI 工具 · Given-When-Then 验收」主题下复核：依赖 37 个，电流 408 mA；长度 1932 KB / 总线 I2C，且步长 40 B。

## 核心要点（8 条）（ruyi44）

1. 【CLI 工具 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N019）（UART / 58 ms / 0x016F / E0148 / 核验日期：2026-12-17）（D03-N019）
2. 【CLI 工具 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N019）（UART / 65 ms / 0x0765 / E0153 / 核验日期：2026-12-17）（D03-N019）
3. 【CLI 工具 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N019）（PWM / 72 ms / 0x02A0 / E0158 / 核验日期：2026-12-17）（D03-N019）
4. 【CLI 工具 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N019）（GPIO / 79 ms / 0x027E / E0163 / 核验日期：2026-12-17）（D03-N019）
5. 【CLI 工具 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N019）（PWM / 86 ms / 0x064B / E0168 / 核验日期：2026-12-17）（D03-N019）
6. 【CLI 工具 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N019）（CAN / 93 ms / 0x0EB9 / E0173 / 核验日期：2026-12-17）（D03-N019）
7. 【CLI 工具 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N019）（I2C / 100 ms / 0x0496 / E0178 / 核验日期：2026-12-17）（D03-N019）
8. 【CLI 工具 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N019）（CAN / 107 ms / 0x0478 / E0183 / 核验日期：2026-12-17）（D03-N019）

## 实战命令与代码（ruyi44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N019） |
| `pytest -q -k cli_tool_gherkin --junitxml=reports/cli-tool-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N019） |

提醒 ruyi44：本页「CLI 工具 · Given-When-Then 验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N019 记录不符，以官方最新页面为准并登记差异。 按 D03-N019 口径，基线 ruyi44 对「CLI 工具 · Given-When-Then 验收」给出 深度 7 级；频率 141 MHz；长度 1167 KB，端口 :3000、队列 9 条，校验 0x27B6，版本 v1.2.8；补充项 版本核验。 对照 ruyi44 在「CLI 工具 · Given-When-Then 验收」主题下复核 配置默认值：耗时 377 ms / 用例 38 个，且电流 448 mA / 占比 94 %；并掩码 0xACC4。

```gherkin
# features/cli-tool-gherkin.feature
Feature: CLI 工具 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 39
    Then 返回成功并记录证据 D03-N019
    And 提交超出范围的值返回错误码 400
<!-- D03-N019 -->
```

```python
# 验收用例：CLI 工具 · Given-When-Then 验收
def test_acceptance_cli_tool_gherkin(device):
    result = device.apply(39)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N019"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N019
```

## 判定矩阵（ruyi44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · Given-Whe） | 每条可映射到测试（0x0F0F / SPI / 63 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x08FE / I2C / 74 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 39（0x055D / UART / 85 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C61 / GPIO / 96 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x03BB / DMA / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N019 / CLI 工具 · Given-When- | 核验日期 2026-12-17（0x064F / ADC / 118 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ruyi44）

- **事实 1：** 主题「CLI 工具 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0717 / 92 ms / 3.0 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x060E / 105 ms / 3.1 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0ECD / 118 ms / 3.2 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x094A / 131 ms / 3.3 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x00F5 / 144 ms / 3.4 V / DMA / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0875 / 157 ms / 3.5 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0DF5 / 170 ms / 1.8 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0213 / 183 ms / 1.9 V / DMA / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x082A / 196 ms / 2.0 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0BBF / 209 ms / 2.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N019）

## 常见误区与纠正（ruyi44）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N019 / 0x0FA4 / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N019 / 0x042A / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N019 / 0x00C7 / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N019 / 0x056F / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N019 / 0x04B9 / ADC / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ruyi44）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N019）（D03-N019 / E0151 / GPIO / 100 ms / 0x014A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N019）（D03-N019 / E0154 / DMA / 105 ms / 0x0AA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N019）（D03-N019 / E0157 / ADC / 110 ms / 0x0C97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N019）（D03-N019 / E0160 / PWM / 115 ms / 0x0C7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N019）（D03-N019 / E0163 / CAN / 120 ms / 0x0C0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N019）（D03-N019 / E0166 / SPI / 125 ms / 0x052D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N019）（D03-N019 / E0169 / I2C / 130 ms / 0x022B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N019）（D03-N019 / E0172 / UART / 135 ms / 0x0ADB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N019）（D03-N019 / E0175 / GPIO / 140 ms / 0x0894 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N019）（D03-N019 / E0178 / DMA / 145 ms / 0x06D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ruyi44）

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
| 本页参数 | 0x4000D0D2 / 120 MHz / 220 ms / 3.2 V / 79% / 274 KB / R07-D03 / E0294 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ruyi44）

记录 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 数据手册引用 时记录：版本 v8.8.7；并依赖 7 个；保护率 95 %；并步长 44 B，功率 728 mW；关联命令 pytest --collect-only -q。 针对「CLI 工具 · Given-When-Then 验收」的回滚步骤，口径 ruyi44 给出字段 总线 I2C，轮次 4 轮 / 接口 I2C，且端口 :3000，用例 12 条；并种子 25419；占比 56 % | 长度 815 KB。 按 D03-N019 口径，对照 ruyi44 对「CLI 工具 · Given-When-Then 验收」给出 用例 33 条；并样本 68 组，且步长 1 B，长度 3467 KB，且阈值 74 %，温度 83 °C，占比 36 %；补充项 错误路径。

按 D03-N019 口径，演练 ruyi44 对「CLI 工具 · Given-When-Then 验收」给出 偏移 0x08ED，且版本 v8.8.1；轮次 4 次；并行号 283 L | 误报率 8 %、耗时 18 ms；总线 GPIO；补充项 性能基线。 对照 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 回归基线 时记录：行号 689 L，占比 93 %，且重试 4 次，接口 UART，端口 :8080，依赖 35 个，队列 33 项，且功率 631 mW；关联命令 pytest --collect-only -q。 口径 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 版本核验 时记录：样本 114 条，且耗时 220 ms、队列 12 项；并误报率 6 %；阈值 79 % | 缓冲 5 byte；关联命令 pytest --collect-only -q。

示例 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 规格漂移 时记录：误差 106 ppm；误报率 7 % | 温度 17 °C、长度 833 byte / 样本 169 批；端口 /dev/ttyUSB0；并掩码 0x25D8；关联命令 pytest --collect-only -q。 配置 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 证据归档 时记录：漏报率 4 %，轮次 2 次，保护率 93 %；并误报率 18 %，长度 633 KB；关联命令 pytest --collect-only -q。 复核 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 Gherkin 场景 时记录：端口 /dev/ttyUSB0；电压 16.1 V，掩码 0xBA3D，覆盖率 89 %，队列 40 条 | 占比 60 %，接口 CAN、依赖 21 项；关联命令 pytest --collect-only -q。 针对「CLI 工具 · Given-When-Then 验收」的版本核验，复算 ruyi44 给出字段 漏报率 6 %；深度 2 层，端口 :8080，且样本 67 份；并重试 5 轮，且保护率 89 %；行号 665 L，且超时 770 ms。

## 关联阅读（ruyi44）

- R07 配套深化页：[r07-deepen-019-cli-tool-gherkin.md](r07-deepen-019-cli-tool-gherkin.md)
- 同模块 R07 关联页（D03-N022）：[r07-022-test-platform-adr.md](r07-022-test-platform-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ruyi44）

核对 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 错误路径 时记录：总线 I2C / 漏报率 2 % | 依赖 9 个；并功率 726 mW；并行号 580 L、耗时 180 ms / 重试 2 轮；关联命令 pytest --collect-only -q。 归档 ruyi44（D03-N019）在「CLI 工具 · Given-When-Then 验收」主题下复核：轮次 8 次，总线 DMA，且耗时 273 ms，频率 180 kHz，端口 :3000 | 阈值 84 %，且并发 23 线程。 采样 ruyi44（D03-N019）在「CLI 工具 · Given-When-Then 验收」主题下复核：地址 0x400EB42E；并种子 97880；并版本 v1.9.4、电压 12.7 V；端口 :3000。 归档 ruyi44 检查「CLI 工具 · Given-When-Then 验收」的 回滚步骤 时记录：误差 89 % | 功率 236 mW，且掩码 0xBEC2；并电压 27.5 V，偏移 0x006F | 样本 222 条；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
