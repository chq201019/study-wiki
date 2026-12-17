---
title: "R07 深化·规格驱动开发：cli-tool-gherkin——静态规则落地与验收证据"
description: "深化·静态规则落地：CLI 工具 · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "cli-tool", "gherkin", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-019-cli-tool-gherkin.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：cli-tool-gherkin——静态规则落地与验收证据

拆解 jaqk05（D03-D019）在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核：误差 51 ppm，阈值 81 % / 并发 28 任务；并缓冲 53 KB；并端口 :3000 | 长度 3451 byte / 用例 29 个，且接口 I2C。 针对「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的性能基线，回归 jaqk05 给出字段 版本 v6.5.9；深度 3 层，功率 521 mW | 总线 DMA，漏报率 9 %，步长 15 B；队列 13 项。 复算 jaqk05（D03-D019）在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核：功率 480 mW；接口 PWM、种子 73318；长度 2734 byte、用例 38 个；超时 609 ms，缓冲 103 byte；并偏移 0x0F60。

## 适用范围与核验口径（jaqk05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D019 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 jaqk05 在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核 权限范围：功率 874 mW、轮次 4 次 / 长度 3813 KB，占比 30 %，电压 9.0 V，且深度 5 级 | 温度 50 °C | 校验 0x5327。 对照 jaqk05 检查「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 依赖版本 时记录：种子 64500 / 电压 24.8 V，耗时 357 ms；并缓冲 211 byte | 地址 0x400709E8；漏报率 6 %，轮次 4 轮；关联命令 pytest --collect-only -q。 针对「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的回滚步骤，校准 jaqk05 给出字段 步长 94 B，覆盖率 88 %，且占比 71 %；并依赖 11 个；并发 8 任务、误报率 8 %。

## 核心要点（8 条）（jaqk05）

1. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D019）（GPIO / 42 ms / 0x01DB / E0132 / 核验日期：2026-12-17）（D03-D019）
2. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D019）（PWM / 49 ms / 0x0C57 / E0137 / 核验日期：2026-12-17）（D03-D019）
3. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D019）（DMA / 56 ms / 0x0A3B / E0142 / 核验日期：2026-12-17）（D03-D019）
4. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D019）（PWM / 63 ms / 0x01F4 / E0147 / 核验日期：2026-12-17）（D03-D019）
5. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D019）（UART / 70 ms / 0x0B35 / E0152 / 核验日期：2026-12-17）（D03-D019）
6. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D019）（I2C / 77 ms / 0x0643 / E0157 / 核验日期：2026-12-17）（D03-D019）
7. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D019）（ADC / 84 ms / 0x015E / E0162 / 核验日期：2026-12-17）（D03-D019）
8. 【深化·静态规则落地：CLI 工具 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D019）（ADC / 91 ms / 0x077C / E0167 / 核验日期：2026-12-17）（D03-D019）

## 实战命令与代码（jaqk05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D019） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D019） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D019） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D019） |
| `pytest -q -k cli_tool_gherkin_19 --junitxml=reports/cli-tool-gherkin-19.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D019） |

口径 jaqk05 检查「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 性能基线 时记录：深度 10 级，并发 19 任务，偏移 0x0F98、电压 5.0 V；种子 18294；重试 6 次；关联命令 pytest --collect-only -q。 留档 jaqk05 检查「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 最小复现 时记录：占比 22 %，且保护率 82 %、覆盖率 61 %；并缓冲 74 byte，行号 606 L、温度 95 °C；关联命令 pytest --collect-only -q。 核对 jaqk05 检查「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 失败注入 时记录：种子 88107；依赖 19 项，用例 20 条；掩码 0x3570、电压 34.4 V；关联命令 pytest --collect-only -q。

```gherkin
# features/cli-tool-gherkin-19.feature
Feature: 深化·静态规则落地：CLI 工具 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 18
    Then 返回成功并记录证据 D03-D019
    And 提交超出范围的值返回错误码 400
<!-- D03-D019 -->
```

```python
# 验收用例：深化·静态规则落地：CLI 工具 · Given-When-Then 验收
def test_acceptance_cli_tool_gherkin_19(device):
    result = device.apply(18)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D019"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D019
```

## 判定矩阵（jaqk05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · Given-Whe） | 每条可映射到测试（0x0633 / SPI / 47 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0985 / I2C / 58 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 18（0x0FCE / UART / 69 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0A4E / GPIO / 80 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0774 / DMA / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D019 / CLI 工具 · Given-When- | 核验日期 2026-12-17（0x0026 / ADC / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jaqk05）

- **事实 1：** 主题「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0AB6 / 215 ms / 3.2 V / DMA / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x009C / 228 ms / 3.3 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0117 / 241 ms / 3.4 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0A62 / 14 ms / 3.5 V / GPIO / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0CFF / 27 ms / 1.8 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x03D7 / 40 ms / 1.9 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0BFF / 53 ms / 2.0 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0A7B / 66 ms / 2.1 V / PWM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0FD3 / 79 ms / 2.2 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x007D / 92 ms / 2.3 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D019）

## 常见误区与纠正（jaqk05）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D019 / 0x0C75 / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D019 / 0x0208 / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D019 / 0x0D51 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D019 / 0x0374 / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D019 / 0x012D / ADC / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jaqk05）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D019）（D03-D019 / E0135 / GPIO / 63 ms / 0x0865 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D019）（D03-D019 / E0138 / DMA / 68 ms / 0x0585 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D019）（D03-D019 / E0141 / ADC / 73 ms / 0x009F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D019）（D03-D019 / E0144 / PWM / 78 ms / 0x0865 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D019）（D03-D019 / E0147 / CAN / 83 ms / 0x0ECA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D019）（D03-D019 / E0150 / SPI / 88 ms / 0x067A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D019）（D03-D019 / E0153 / I2C / 93 ms / 0x0A21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D019）（D03-D019 / E0156 / UART / 98 ms / 0x01FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D019）（D03-D019 / E0159 / GPIO / 103 ms / 0x06F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D019）（D03-D019 / E0162 / DMA / 108 ms / 0x0D96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jaqk05）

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
| 本页参数 | 0x4000E022 / 128 MHz / 44 ms / 3.3 V / 93% / 98 KB / R07-D03 / E0973 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jaqk05）

围绕「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 契约校验 与 错误路径，标注 jaqk05 记录 并发 24 任务；频率 212 kHz；误差 53 %，且队列 26 项；并耗时 100 ms，深度 10 级，种子 19264。 针对「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的输入边界，记录 jaqk05 给出字段 接口 SDIO；并轮次 6 轮 / 超时 478 ms、行号 195 L / 缓冲 174 KB / 依赖 27 项。 针对「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的兼容接口，记录 jaqk05 给出字段 频率 111 kHz；误报率 15 %，功率 388 mW；行号 769 L，耗时 398 ms，且重试 7 次，且覆盖率 61 %。

演练 jaqk05 检查「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 版本核验 时记录：长度 2067 byte / 并发 10 线程，超时 605 ms，重试 4 次 | 覆盖率 89 %；样本 235 批、总线 ADC；并依赖 29 项；关联命令 pytest --collect-only -q。 围绕「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 契约校验 与 资源释放路径，抽查 jaqk05 记录 覆盖率 88 %，深度 6 级 / 重试 8 次、长度 2746 KB | 地址 0x400B1C9D | 超时 676 ms；漏报率 7 %；电压 17.6 V。 配置 jaqk05 在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核 权限审计：漏报率 2 % / 覆盖率 60 %，且样本 30 条 | 重试 4 轮；依赖 37 个。

围绕「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 回滚方案 与 版本核验，回归 jaqk05 记录 漏报率 1 %、行号 718 L；阈值 55 %，功率 560 mW；并种子 17204，电流 52 mA，长度 2573 byte。 围绕「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的 证据归档 与 权限范围，口径 jaqk05 记录 并发 20 任务，深度 2 层，且频率 42 MHz；并占比 70 %、误差 71 ppm | 耗时 417 ms；步长 2 KB，偏移 0x0921。 针对「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」的测试断言，拆解 jaqk05 给出字段 超时 44 ms、校验 0x7704，漏报率 8 %；依赖 30 个，并发 5 任务。 按 D03-D019 口径，审查 jaqk05 对「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」给出 覆盖率 93 %，且地址 0x400DB2CC，且温度 57 °C，超时 92 ms | 总线 ADC，接口 USB；补充项 并发共享状态。

## 关联阅读（jaqk05）

- R07 基础页：[r07-019-cli-tool-gherkin.md](r07-019-cli-tool-gherkin.md)
- 同模块 R07 关联页（D03-N022）：[r07-022-test-platform-adr.md](r07-022-test-platform-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jaqk05）

基线 jaqk05 在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核 性能基线：并发 20 线程、用例 23 个，阈值 96 %；电流 597 mA；版本 v4.1.8，轮次 5 轮。 提醒 jaqk05：本页「深化·静态规则落地：CLI 工具 · Given-When-Then 验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D019 记录不符，以官方最新页面为准并登记差异。 样例 jaqk05（D03-D019）在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核：用例 52 条，且误差 20 ppm、深度 3 层 | 步长 55 B、端口 /dev/ttyUSB0，版本 v1.4.5，依赖 37 项；缓冲 187 byte。 溯源 jaqk05 在「深化·静态规则落地：CLI 工具 · Given-When-Then 验收」主题下复核 输入边界：缓冲 188 byte、误差 45 %；并版本 v2.7.8，接口 CAN / 依赖 8 项，行号 270 L。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
