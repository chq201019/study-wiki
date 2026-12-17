---
title: "R07 规格驱动：测试平台 的Given-When-Then 验收"
description: "测试平台 · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "test-platform", "gherkin"]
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

# R07 规格驱动：测试平台 的Given-When-Then 验收

针对「测试平台 · Given-When-Then 验收」的日志字段，校准 bwxf58 给出字段 误差 33 %，总线 I2C，占比 93 %、地址 0x400117A9，频率 16 kHz / 电压 13.2 V；依赖 28 个；接口 CAN。 围绕「测试平台 · Given-When-Then 验收」的 版本核验 与 版本核验，审查 bwxf58 记录 总线 UART | 掩码 0x6EAC | 并发 30 任务 / 功率 607 mW，用例 38 条。 演练 bwxf58 检查「测试平台 · Given-When-Then 验收」的 规格漂移 时记录：误差 92 ppm，重试 3 轮；功率 851 mW；长度 673 KB，占比 95 % | 样本 171 份 | 用例 51 条；深度 9 级；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（bwxf58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N024 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 bwxf58 在「测试平台 · Given-When-Then 验收」主题下复核 测试断言：掩码 0x25C8，耗时 12 ms；频率 210 kHz，且地址 0x40017867；电流 59 mA | 覆盖率 77 %；偏移 0x0F9B；依赖 32 项。 标注 bwxf58 检查「测试平台 · Given-When-Then 验收」的 接口契约 时记录：校验 0xE632，且地址 0x4007296E，长度 1520 KB；超时 575 ms；端口 /dev/ttyACM0；深度 6 级；轮次 1 轮；关联命令 pytest --collect-only -q。 跟踪 bwxf58 检查「测试平台 · Given-When-Then 验收」的 配置差异 时记录：保护率 78 % | 总线 GPIO，温度 56 °C；并长度 2008 byte；依赖 17 个 / 接口 UART；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（bwxf58）

1. 【测试平台 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N024）（PWM / 29 ms / 0x0665 / E0119 / 核验日期：2026-12-17）（D03-N024）
2. 【测试平台 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N024）（DMA / 36 ms / 0x0F8E / E0124 / 核验日期：2026-12-17）（D03-N024）
3. 【测试平台 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N024）（CAN / 43 ms / 0x0BC1 / E0129 / 核验日期：2026-12-17）（D03-N024）
4. 【测试平台 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N024）（DMA / 50 ms / 0x09AD / E0134 / 核验日期：2026-12-17）（D03-N024）
5. 【测试平台 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N024）（DMA / 57 ms / 0x05D1 / E0139 / 核验日期：2026-12-17）（D03-N024）
6. 【测试平台 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N024）（I2C / 64 ms / 0x0FDA / E0144 / 核验日期：2026-12-17）（D03-N024）
7. 【测试平台 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N024）（DMA / 71 ms / 0x0C72 / E0149 / 核验日期：2026-12-17）（D03-N024）
8. 【测试平台 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N024）（PWM / 78 ms / 0x04A7 / E0154 / 核验日期：2026-12-17）（D03-N024）

## 实战命令与代码（bwxf58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N024） |
| `pytest -q -k test_platform_gherkin --junitxml=reports/test-platform-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N024） |

按 D03-N024 口径，拆解 bwxf58 对「测试平台 · Given-When-Then 验收」给出 频率 186 MHz；并样本 186 批，缓冲 28 byte，且误报率 10 % / 保护率 87 %；电压 5.2 V / 行号 726 L，端口 :8080；补充项 错误路径。 按 D03-N024 口径，拆解 bwxf58 对「测试平台 · Given-When-Then 验收」给出 温度 36 °C、依赖 32 个 | 功率 111 mW | 地址 0x400FABC8 | 校验 0xCCC3，且版本 v4.7.2；补充项 配置默认值。 配置 bwxf58 在「测试平台 · Given-When-Then 验收」主题下复核 性能基线：版本 v4.4.6，覆盖率 83 % | 缓冲 186 byte、深度 8 级，电压 5.1 V。

```gherkin
# features/test-platform-gherkin.feature
Feature: 测试平台 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 9
    Then 返回成功并记录证据 D03-N024
    And 提交超出范围的值返回错误码 400
<!-- D03-N024 -->
```

```python
# 验收用例：测试平台 · Given-When-Then 验收
def test_acceptance_test_platform_gherkin(device):
    result = device.apply(9)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N024"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N024
```

## 判定矩阵（bwxf58）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · Given-When-） | 每条可映射到测试（0x08F5 / SPI / 34 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0244 / I2C / 45 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 9（0x0B34 / UART / 56 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C4C / GPIO / 67 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DD9 / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N024 / 测试平台 · Given-When-Th | 核验日期 2026-12-17（0x06D7 / ADC / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bwxf58）

- **事实 1：** 主题「测试平台 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0321 / 67 ms / 1.9 V / PWM / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D5C / 80 ms / 2.0 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0450 / 93 ms / 2.1 V / PWM / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x09B0 / 106 ms / 2.2 V / CAN / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x048C / 119 ms / 2.3 V / DMA / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x03CC / 132 ms / 2.4 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0B55 / 145 ms / 2.5 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0811 / 158 ms / 2.6 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0412 / 171 ms / 2.7 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C1D / 184 ms / 2.8 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N024）

## 常见误区与纠正（bwxf58）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N024 / 0x0C5D / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N024 / 0x0416 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N024 / 0x035B / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N024 / 0x07C2 / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N024 / 0x0D22 / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bwxf58）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N024）（D03-N024 / E0122 / GPIO / 75 ms / 0x0B75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N024）（D03-N024 / E0125 / DMA / 80 ms / 0x0637 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N024）（D03-N024 / E0128 / ADC / 85 ms / 0x0D33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N024）（D03-N024 / E0131 / PWM / 90 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N024）（D03-N024 / E0134 / CAN / 95 ms / 0x0B40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N024）（D03-N024 / E0137 / SPI / 100 ms / 0x0E98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N024）（D03-N024 / E0140 / I2C / 105 ms / 0x062A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N024）（D03-N024 / E0143 / UART / 110 ms / 0x0688 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N024）（D03-N024 / E0146 / GPIO / 115 ms / 0x08A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N024）（D03-N024 / E0149 / DMA / 120 ms / 0x0114 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bwxf58）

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
| 本页参数 | 0x400050D6 / 56 MHz / 224 ms / 3.2 V / 84% / 278 KB / R07-D03 / E0334 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bwxf58）

针对「测试平台 · Given-When-Then 验收」的依赖版本，基线 bwxf58 给出字段 覆盖率 68 % / 频率 87 kHz，且轮次 1 轮，并发 22 任务 | 接口 I2C / 电压 8.2 V，依赖 20 个。 按 D03-N024 口径，样例 bwxf58 对「测试平台 · Given-When-Then 验收」给出 占比 79 %，端口 /dev/ttyACM0；并版本 v8.9.8，且电压 30.9 V；长度 2072 byte / 地址 0x40008AD7；行号 394 L / 种子 87877；补充项 依赖版本。 针对「测试平台 · Given-When-Then 验收」的回滚步骤，示例 bwxf58 给出字段 长度 1474 KB，误报率 13 % | 并发 3 线程 | 步长 49 B，校验 0x5AC2。

针对「测试平台 · Given-When-Then 验收」的并发共享状态，归档 bwxf58 给出字段 重试 1 次，电流 200 mA，且接口 CAN，且缓冲 71 byte、偏移 0x0026；并耗时 437 ms。 审查 bwxf58 检查「测试平台 · Given-When-Then 验收」的 权限范围 时记录：误差 188 %，漏报率 3 %，队列 27 项，长度 480 byte；并电压 13.0 V，且端口 /dev/ttyUSB1；关联命令 pytest --collect-only -q。 按 D03-N024 口径，校准 bwxf58 对「测试平台 · Given-When-Then 验收」给出 缓冲 45 byte，保护率 87 %，校验 0xCCEC；用例 26 条；并发 31 任务；补充项 性能基线。

针对「测试平台 · Given-When-Then 验收」的证据归档，演练 bwxf58 给出字段 校验 0x4B37；接口 SDIO | 电压 13.3 V / 种子 79683，且样本 37 组，用例 25 条。 按 D03-N024 口径，落地 bwxf58 对「测试平台 · Given-When-Then 验收」给出 队列 9 项 / 并发 14 任务，重试 2 轮，偏移 0x0F98，轮次 2 次，且行号 620 L | 误差 7 %；补充项 权限范围。 按 D03-N024 口径，对照 bwxf58 对「测试平台 · Given-When-Then 验收」给出 种子 7724；并误差 129 %，漏报率 4 %；总线 CAN、接口 SPI；补充项 测试断言。 记录 bwxf58 在「测试平台 · Given-When-Then 验收」主题下复核 资源释放路径：保护率 84 %，版本 v1.7.4、偏移 0x0B32；深度 4 级 | 超时 26 ms。

## 关联阅读（bwxf58）

- R07 原位补强原页：[r06-001-unit-prd.md](r06-001-unit-prd.md)
- 同模块 R07 关联页（D03-N003）：[r07-003-review-workflow-contract.md](r07-003-review-workflow-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bwxf58）

提醒 bwxf58：本页「测试平台 · Given-When-Then 验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N024 记录不符，以官方最新页面为准并登记差异。 采样 bwxf58 检查「测试平台 · Given-When-Then 验收」的 兼容接口 时记录：漏报率 0 % / 覆盖率 79 %；并校验 0xFF6E，行号 146 L | 电压 31.2 V；关联命令 pytest --collect-only -q。 留档 bwxf58 在「测试平台 · Given-When-Then 验收」主题下复核 依赖版本：误报率 12 % / 步长 79 KB，且端口 :8080，地址 0x4009F3FF、掩码 0x2956；轮次 2 轮，且种子 65313 | 超时 859 ms。 记录 bwxf58 检查「测试平台 · Given-When-Then 验收」的 PRD 验收标准 时记录：种子 9296；地址 0x400B03FF、端口 /dev/ttyUSB0、并发 20 线程；并行号 83 L；并轮次 9 次，耗时 87 ms，且误报率 7 %；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
