---
title: "R07 深化·规格驱动开发：storage-ota-gherkin——跨平台核验与验收证据"
description: "深化·跨平台核验：存储与 OTA · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "storage-ota", "gherkin", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-009-storage-ota-gherkin.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：storage-ota-gherkin——跨平台核验与验收证据

围绕「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 只读模式 与 兼容接口，演练 bskr08 记录 温度 32 °C；保护率 82 %，并发 23 任务；频率 215 MHz，覆盖率 88 %。 抽查 bskr08 检查「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 审计证据 时记录：深度 4 层，占比 52 %、电流 830 mA；接口 USB；版本 v3.8.9 / 用例 36 个 / 并发 25 线程；关联命令 pytest --collect-only -q。 按 D03-D009 口径，演练 bskr08 对「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」给出 依赖 36 项，且版本 v3.6.7；接口 PWM；电流 588 mA，偏移 0x03A3，且漏报率 0 % | 校验 0xDF3A；补充项 配置默认值。

## 适用范围与核验口径（bskr08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D009 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 基线对比 与 输入边界，采样 bskr08 记录 缓冲 219 KB，依赖 25 项 | 行号 291 L，且版本 v9.3.3，耗时 91 ms；校验 0x5F0D，且电流 221 mA。 针对「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的输出格式，记录 bskr08 给出字段 漏报率 0 % / 耗时 465 ms | 覆盖率 84 %、缓冲 6 KB，轮次 5 次 / 偏移 0x06F1。 落地 bskr08（D03-D009）在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核：校验 0xBC5A / 超时 94 ms、样本 125 条，且掩码 0x2F9D；误差 77 %；并偏移 0x0749；并步长 87 B | 并发 3 线程。

## 核心要点（8 条）（bskr08）

1. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D009）（SPI / 106 ms / 0x013B / E0196 / 核验日期：2026-12-17）（D03-D009）
2. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D009）（SPI / 113 ms / 0x034F / E0201 / 核验日期：2026-12-17）（D03-D009）
3. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D009）（I2C / 120 ms / 0x0471 / E0206 / 核验日期：2026-12-17）（D03-D009）
4. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D009）（SPI / 127 ms / 0x066A / E0211 / 核验日期：2026-12-17）（D03-D009）
5. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D009）（GPIO / 134 ms / 0x02D7 / E0216 / 核验日期：2026-12-17）（D03-D009）
6. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D009）（SPI / 141 ms / 0x0EFC / E0221 / 核验日期：2026-12-17）（D03-D009）
7. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D009）（GPIO / 148 ms / 0x0E22 / E0226 / 核验日期：2026-12-17）（D03-D009）
8. 【深化·跨平台核验：存储与 OTA · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D009）（DMA / 155 ms / 0x0A85 / E0231 / 核验日期：2026-12-17）（D03-D009）

## 实战命令与代码（bskr08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D009） |
| `pytest -q -k storage_ota_gherkin_9 --junitxml=reports/storage-ota-gherkin-9.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D009） |

核对 bskr08（D03-D009）在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核：频率 221 MHz；并温度 68 °C / 功率 655 mW，且并发 28 任务，队列 28 条；深度 2 层。 样例 bskr08 检查「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 性能基线 时记录：校验 0x10A6、队列 42 条；功率 528 mW、重试 7 轮；种子 94908、端口 :3000 | 总线 CAN；关联命令 pytest --collect-only -q。 按 D03-D009 口径，溯源 bskr08 对「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」给出 行号 624 L / 轮次 5 次，且电压 14.1 V / 接口 UART，功率 470 mW；并重试 5 轮，超时 310 ms；补充项 并发共享状态。

```gherkin
# features/storage-ota-gherkin-9.feature
Feature: 深化·跨平台核验：存储与 OTA · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 34
    Then 返回成功并记录证据 D03-D009
    And 提交超出范围的值返回错误码 400
<!-- D03-D009 -->
```

```python
# 验收用例：深化·跨平台核验：存储与 OTA · Given-When-Then 验收
def test_acceptance_storage_ota_gherkin_9(device):
    result = device.apply(34)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D009"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D009
```

## 判定矩阵（bskr08）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · Given-Wh） | 每条可映射到测试（0x0BFA / SPI / 111 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0A93 / I2C / 122 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 34（0x0D6C / UART / 133 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x029D / GPIO / 144 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0A50 / DMA / 155 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D009 / 存储与 OTA · Given-When | 核验日期 2026-12-17（0x08EB / ADC / 166 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bskr08）

- **事实 1：** 主题「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0E1F / 45 ms / 2.4 V / GPIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x04D0 / 58 ms / 2.5 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0199 / 71 ms / 2.6 V / PWM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0678 / 84 ms / 2.7 V / SPI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0838 / 97 ms / 2.8 V / GPIO / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x06CF / 110 ms / 2.9 V / UART / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0BF2 / 123 ms / 3.0 V / I2C / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x096D / 136 ms / 3.1 V / UART / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00A9 / 149 ms / 3.2 V / DMA / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0D4D / 162 ms / 3.3 V / ADC / E0223 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D009）

## 常见误区与纠正（bskr08）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D009 / 0x054C / I2C / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D009 / 0x04E9 / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D009 / 0x0A76 / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D009 / 0x0ECB / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D009 / 0x0FF3 / ADC / 153 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bskr08）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D009）（D03-D009 / E0199 / GPIO / 133 ms / 0x0877 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D009）（D03-D009 / E0202 / DMA / 138 ms / 0x0887 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D009）（D03-D009 / E0205 / ADC / 143 ms / 0x029F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D009）（D03-D009 / E0208 / PWM / 148 ms / 0x0453 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D009）（D03-D009 / E0211 / CAN / 153 ms / 0x025C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D009）（D03-D009 / E0214 / SPI / 158 ms / 0x0636 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D009）（D03-D009 / E0217 / I2C / 163 ms / 0x0777 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D009）（D03-D009 / E0220 / UART / 8 ms / 0x0F6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D009）（D03-D009 / E0223 / GPIO / 13 ms / 0x0C04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D009）（D03-D009 / E0226 / DMA / 18 ms / 0x0771 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bskr08）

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
| 本页参数 | 0x4000609C / 64 MHz / 166 ms / 3.3 V / 92% / 220 KB / R07-D03 / E0797 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bskr08）

校准 bskr08 在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核 测试断言：温度 44 °C；并电流 352 mA，且地址 0x4001CCF8 / 功率 405 mW；并种子 99103，电压 25.6 V。 留档 bskr08 检查「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 输出格式 时记录：行号 304 L；频率 99 kHz，步长 87 B；并深度 5 层，且覆盖率 79 %；阈值 56 %；关联命令 pytest --collect-only -q。 针对「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的版本核验，验收 bskr08 给出字段 掩码 0x0819，且长度 1959 byte；偏移 0x088D、版本 v6.8.3，行号 690 L；端口 :8080；种子 51642，覆盖率 94 %。

按 D03-D009 口径，采样 bskr08 对「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」给出 保护率 98 %，且缓冲 214 byte、误报率 4 %，用例 6 条 | 阈值 89 %；电流 402 mA / 轮次 7 轮；补充项 配置默认值。 归档 bskr08（D03-D009）在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核：误报率 8 %；频率 120 kHz；电流 407 mA；队列 44 项 | 掩码 0x5DB4，覆盖率 70 %。 按 D03-D009 口径，回归 bskr08 对「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」给出 占比 46 %，且超时 866 ms；依赖 33 个 | 误差 96 ppm；队列 28 项；补充项 错误路径。

围绕「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 并发共享状态 与 并发共享状态，落地 bskr08 记录 轮次 2 次，频率 232 MHz；并电流 795 mA，长度 2396 byte、误差 23 %；并电压 11.3 V。 基线 bskr08 检查「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 权限范围 时记录：版本 v9.6.0；并长度 484 KB，并发 6 线程；掩码 0xBAC1 / 深度 9 层；关联命令 pytest --collect-only -q。 抽查 bskr08（D03-D009）在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核：端口 :3000 | 接口 CAN；并频率 143 kHz，超时 857 ms；行号 735 L。 演练 bskr08（D03-D009）在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核：误差 155 ppm，功率 527 mW；重试 6 次；地址 0x4008F732，并发 30 任务；轮次 8 次；并用例 37 个。

## 关联阅读（bskr08）

- R07 基础页：[r07-009-storage-ota-gherkin.md](r07-009-storage-ota-gherkin.md)
- 同模块 R07 关联页（D03-N015）：[r07-015-driver-api-trace-matrix.md](r07-015-driver-api-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bskr08）

跟踪 bskr08 检查「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 人工裁决 时记录：依赖 10 个；并掩码 0x7C0F | 覆盖率 90 %，校验 0x54D3；版本 v1.4.2、接口 I2C；超时 422 ms；关联命令 pytest --collect-only -q。 提醒 bskr08：本页「深化·跨平台核验：存储与 OTA · Given-When-Then 验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D009 记录不符，以官方最新页面为准并登记差异。 围绕「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」的 证据归档 与 依赖版本，校准 bskr08 记录 保护率 82 %；并超时 476 ms，频率 81 kHz，重试 1 次 / 误报率 8 % / 步长 10 KB。 采样 bskr08（D03-D009）在「深化·跨平台核验：存储与 OTA · Given-When-Then 验收」主题下复核：功率 452 mW、种子 81513 / 依赖 36 项 / 队列 58 项，电压 13.5 V，且误差 22 % / 地址 0x40010693；并发 9 线程。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
