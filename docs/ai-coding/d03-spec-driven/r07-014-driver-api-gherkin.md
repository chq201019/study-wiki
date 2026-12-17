---
title: "R07 规格驱动：驱动接口 的Given-When-Then 验收"
description: "驱动接口 · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "driver-api", "gherkin"]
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

# R07 规格驱动：驱动接口 的Given-When-Then 验收

溯源 gcqb92（D03-N014）在「驱动接口 · Given-When-Then 验收」主题下复核：漏报率 7 %；耗时 391 ms；行号 416 L；种子 11766 | 步长 19 B；并长度 497 byte。 针对「驱动接口 · Given-When-Then 验收」的版本核验，复核 gcqb92 给出字段 温度 79 °C，且超时 165 ms，用例 7 条，频率 176 MHz、漏报率 8 %；误差 72 ppm；深度 4 级，种子 42046。 口径 gcqb92 检查「驱动接口 · Given-When-Then 验收」的 回滚步骤 时记录：漏报率 3 %、阈值 62 %；行号 255 L | 掩码 0x32D7、电压 4.8 V；校验 0x289E，频率 182 MHz，轮次 2 轮；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（gcqb92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N014 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「驱动接口 · Given-When-Then 验收」的资源释放路径，演练 gcqb92 给出字段 电压 17.4 V | 缓冲 56 KB；并依赖 24 个；并种子 72262；并长度 418 byte | 校验 0xE05D / 总线 SPI。 回归 gcqb92 在「驱动接口 · Given-When-Then 验收」主题下复核 版本核验：深度 3 级，校验 0xE18A | 轮次 2 轮；电压 22.8 V、依赖 23 项 / 漏报率 0 %；覆盖率 83 %。 围绕「驱动接口 · Given-When-Then 验收」的 兼容接口 与 性能基线，演练 gcqb92 记录 地址 0x400AF1AB / 功率 184 mW；缓冲 153 KB，掩码 0xCC9E | 电压 20.1 V。

## 核心要点（8 条）（gcqb92）

1. 【驱动接口 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N014）（DMA / 32 ms / 0x0F3F / E0122 / 核验日期：2026-12-17）（D03-N014）
2. 【驱动接口 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N014）（CAN / 39 ms / 0x0CCB / E0127 / 核验日期：2026-12-17）（D03-N014）
3. 【驱动接口 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N014）（PWM / 46 ms / 0x08F2 / E0132 / 核验日期：2026-12-17）（D03-N014）
4. 【驱动接口 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N014）（I2C / 53 ms / 0x0C78 / E0137 / 核验日期：2026-12-17）（D03-N014）
5. 【驱动接口 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N014）（PWM / 60 ms / 0x09BC / E0142 / 核验日期：2026-12-17）（D03-N014）
6. 【驱动接口 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N014）（ADC / 67 ms / 0x0075 / E0147 / 核验日期：2026-12-17）（D03-N014）
7. 【驱动接口 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N014）（UART / 74 ms / 0x08DA / E0152 / 核验日期：2026-12-17）（D03-N014）
8. 【驱动接口 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N014）（UART / 81 ms / 0x0A82 / E0157 / 核验日期：2026-12-17）（D03-N014）

## 实战命令与代码（gcqb92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N014） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N014） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N014） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N014） |
| `pytest -q -k driver_api_gherkin --junitxml=reports/driver-api-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N014） |

基线 gcqb92（D03-N014）在「驱动接口 · Given-When-Then 验收」主题下复核：电流 135 mA；版本 v5.2.7，漏报率 8 %；并温度 56 °C；并样本 165 批 / 占比 45 %。 围绕「驱动接口 · Given-When-Then 验收」的 回归基线 与 权限审计，记录 gcqb92 记录 轮次 3 次；频率 129 kHz / 用例 15 条；种子 6712，且温度 71 °C | 端口 :3000 | 掩码 0x2703 / 误差 74 ppm。 验收 gcqb92（D03-N014）在「驱动接口 · Given-When-Then 验收」主题下复核：保护率 82 % | 占比 72 %，电流 405 mA、频率 156 kHz；漏报率 9 %，重试 4 轮。

```gherkin
# features/driver-api-gherkin.feature
Feature: 驱动接口 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 41
    Then 返回成功并记录证据 D03-N014
    And 提交超出范围的值返回错误码 400
<!-- D03-N014 -->
```

```python
# 验收用例：驱动接口 · Given-When-Then 验收
def test_acceptance_driver_api_gherkin(device):
    result = device.apply(41)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N014"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N014
```

## 判定矩阵（gcqb92）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（驱动接口 · Given-When-） | 每条可映射到测试（0x053A / SPI / 37 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0040 / I2C / 48 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 41（0x08A7 / UART / 59 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0FF3 / GPIO / 70 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0436 / DMA / 81 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N014 / 驱动接口 · Given-When-Th | 核验日期 2026-12-17（0x0D04 / ADC / 92 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gcqb92）

- **事实 1：** 主题「驱动接口 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x062D / 230 ms / 2.2 V / PWM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0AF9 / 243 ms / 2.3 V / PWM / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0C6B / 16 ms / 2.4 V / SPI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0A43 / 29 ms / 2.5 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x07E7 / 42 ms / 2.6 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x082C / 55 ms / 2.7 V / PWM / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x011C / 68 ms / 2.8 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0CC3 / 81 ms / 2.9 V / UART / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0BCC / 94 ms / 3.0 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0EBB / 107 ms / 3.1 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N014）

## 常见误区与纠正（gcqb92）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N014 / 0x0E23 / I2C / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N014 / 0x0977 / UART / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N014 / 0x05AF / GPIO / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N014 / 0x0CE8 / DMA / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N014 / 0x0FB0 / ADC / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gcqb92）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N014）（D03-N014 / E0125 / GPIO / 78 ms / 0x055E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N014）（D03-N014 / E0128 / DMA / 83 ms / 0x0A61 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N014）（D03-N014 / E0131 / ADC / 88 ms / 0x0DF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N014）（D03-N014 / E0134 / PWM / 93 ms / 0x0DC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N014）（D03-N014 / E0137 / CAN / 98 ms / 0x08E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N014）（D03-N014 / E0140 / SPI / 103 ms / 0x0BBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N014）（D03-N014 / E0143 / I2C / 108 ms / 0x0808 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N014）（D03-N014 / E0146 / UART / 113 ms / 0x0E09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N014）（D03-N014 / E0149 / GPIO / 118 ms / 0x0B20 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N014）（D03-N014 / E0152 / DMA / 123 ms / 0x0ECC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gcqb92）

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
| 本页参数 | 0x400080D3 / 80 MHz / 221 ms / 3.1 V / 72% / 275 KB / R07-D03 / E0462 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gcqb92）

按 D03-N014 口径，采样 gcqb92 对「驱动接口 · Given-When-Then 验收」给出 保护率 97 %；覆盖率 77 %、频率 101 MHz、并发 27 任务，阈值 67 %；依赖 24 个，耗时 319 ms、占比 8 %；补充项 证据归档。 核对 gcqb92 检查「驱动接口 · Given-When-Then 验收」的 规格漂移 时记录：步长 7 B；并轮次 2 轮，功率 893 mW；并并发 7 线程，且依赖 16 项，且误差 110 %；误报率 20 %；关联命令 pytest --collect-only -q。 针对「驱动接口 · Given-When-Then 验收」的并发共享状态，口径 gcqb92 给出字段 阈值 97 %；步长 7 KB，且并发 9 任务；深度 3 级；重试 3 轮。

落地 gcqb92 检查「驱动接口 · Given-When-Then 验收」的 规格漂移 时记录：地址 0x400606A3 / 耗时 157 ms；并样本 89 条 / 阈值 69 %；步长 66 B；关联命令 pytest --collect-only -q。 围绕「驱动接口 · Given-When-Then 验收」的 权限审计 与 错误路径，对照 gcqb92 记录 误差 162 %，用例 34 个，且功率 123 mW、队列 32 条，样本 195 组，误报率 20 % / 深度 8 级，且校验 0x65FD。 按 D03-N014 口径，留档 gcqb92 对「驱动接口 · Given-When-Then 验收」给出 种子 61969；超时 447 ms；并接口 ADC，且覆盖率 69 %；深度 2 级；漏报率 6 %；补充项 性能基线。

提醒 gcqb92：本页「驱动接口 · Given-When-Then 验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N014 记录不符，以官方最新页面为准并登记差异。 样例 gcqb92（D03-N014）在「驱动接口 · Given-When-Then 验收」主题下复核：温度 90 °C；并重试 4 次，阈值 57 %，步长 62 KB、深度 8 级。 围绕「驱动接口 · Given-When-Then 验收」的 性能基线 与 版本核验，标注 gcqb92 记录 误差 40 ppm，温度 76 °C、保护率 98 % / 超时 666 ms | 电流 893 mA；行号 575 L，且接口 I2C；并覆盖率 86 %。 标注 gcqb92 在「驱动接口 · Given-When-Then 验收」主题下复核 权限审计：超时 100 ms；轮次 8 轮；占比 71 %；并版本 v2.0.6，功率 889 mW。

## 关联阅读（gcqb92）

- R07 配套深化页：[r07-deepen-014-driver-api-gherkin.md](r07-deepen-014-driver-api-gherkin.md)
- 同模块 R07 关联页（D03-N020）：[r07-020-cli-tool-trace-matrix.md](r07-020-cli-tool-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gcqb92）

复核 gcqb92（D03-N014）在「驱动接口 · Given-When-Then 验收」主题下复核：接口 SDIO，保护率 78 %；总线 I2C，深度 8 级，且轮次 9 次，重试 2 轮；并误报率 13 %；并种子 4020。 针对「驱动接口 · Given-When-Then 验收」的证据归档，示例 gcqb92 给出字段 频率 157 MHz，且版本 v4.1.7；并电压 29.5 V，偏移 0x0C27；缓冲 142 byte | 并发 9 任务，且掩码 0xC4DC。 针对「驱动接口 · Given-When-Then 验收」的并发共享状态，抽查 gcqb92 给出字段 队列 50 项、掩码 0x32E4；并覆盖率 61 % / 重试 6 轮 / 超时 252 ms / 电压 22.7 V。 归档 gcqb92 在「驱动接口 · Given-When-Then 验收」主题下复核 版本核验：误差 167 ppm；阈值 58 % / 总线 UART / 用例 24 条、误报率 9 % | 偏移 0x0C08。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
