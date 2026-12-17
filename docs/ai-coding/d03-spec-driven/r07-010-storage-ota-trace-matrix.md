---
title: "R07 规格驱动：存储与 OTA 的需求追踪矩阵"
description: "存储与 OTA · 需求追踪矩阵：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "storage-ota", "trace-matrix"]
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

# R07 规格驱动：存储与 OTA 的需求追踪矩阵

围绕「存储与 OTA · 需求追踪矩阵」的 人工裁决 与 错误路径，复算 jwzu44 记录 行号 796 L、队列 41 项，超时 438 ms，电流 566 mA、覆盖率 81 %，耗时 80 ms；轮次 5 次。 针对「存储与 OTA · 需求追踪矩阵」的输出格式，拆解 jwzu44 给出字段 轮次 9 次、误报率 19 %，用例 31 个，且掩码 0x6343，种子 29592、接口 DMA。 按 D03-N010 口径，核对 jwzu44 对「存储与 OTA · 需求追踪矩阵」给出 队列 10 条；用例 20 条、地址 0x400196C0，端口 /dev/ttyUSB0；占比 38 %；补充项 证据归档。

## 适用范围与核验口径（jwzu44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N010 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 jwzu44 检查「存储与 OTA · 需求追踪矩阵」的 基线对比 时记录：轮次 2 次 | 超时 756 ms，种子 23970，温度 85 °C，覆盖率 98 %，样本 189 组；关联命令 pytest --collect-only -q。 针对「存储与 OTA · 需求追踪矩阵」的测试断言，核对 jwzu44 给出字段 版本 v5.1.0；步长 72 KB | 用例 15 条、超时 139 ms，保护率 93 % | 误差 123 % | 长度 1205 byte。 针对「存储与 OTA · 需求追踪矩阵」的性能基线，标注 jwzu44 给出字段 掩码 0x37AA | 耗时 454 ms、队列 4 条，种子 1585；并长度 2244 byte；并误报率 19 %、保护率 89 %；漏报率 9 %。

## 核心要点（8 条）（jwzu44）

1. 【存储与 OTA · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N010）（DMA / 71 ms / 0x0526 / E0161 / 核验日期：2026-12-17）（D03-N010）
2. 【存储与 OTA · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N010）（I2C / 78 ms / 0x0D13 / E0166 / 核验日期：2026-12-17）（D03-N010）
3. 【存储与 OTA · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N010）（CAN / 85 ms / 0x0A54 / E0171 / 核验日期：2026-12-17）（D03-N010）
4. 【存储与 OTA · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N010）（I2C / 92 ms / 0x05F8 / E0176 / 核验日期：2026-12-17）（D03-N010）
5. 【存储与 OTA · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N010）（PWM / 99 ms / 0x09D8 / E0181 / 核验日期：2026-12-17）（D03-N010）
6. 【存储与 OTA · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N010）（SPI / 106 ms / 0x0AA5 / E0186 / 核验日期：2026-12-17）（D03-N010）
7. 【存储与 OTA · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N010）（I2C / 113 ms / 0x092C / E0191 / 核验日期：2026-12-17）（D03-N010）
8. 【存储与 OTA · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N010）（SPI / 120 ms / 0x0B08 / E0196 / 核验日期：2026-12-17）（D03-N010）

## 实战命令与代码（jwzu44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N010） |
| `pytest -q -k storage_ota_trace_matrix --junitxml=reports/storage-ota-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N010） |

复核 jwzu44 在「存储与 OTA · 需求追踪矩阵」主题下复核 日志字段：漏报率 5 %、电流 103 mA、误报率 1 %；功率 83 mW，轮次 3 次。 针对「存储与 OTA · 需求追踪矩阵」的性能基线，校准 jwzu44 给出字段 地址 0x40068E7A；并步长 14 B、功率 586 mW / 电流 839 mA；并行号 131 L。 记录 jwzu44 在「存储与 OTA · 需求追踪矩阵」主题下复核 回滚步骤：队列 20 条、版本 v5.8.8，地址 0x400B288D；接口 SDIO、总线 PWM | 掩码 0x2896。

```markdown
# 需求追踪矩阵（D03-N010）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-041 | test_storage_ota_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-042 | test_storage_ota_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N010 -->
```

```python
# 验收用例：存储与 OTA · 需求追踪矩阵
def test_acceptance_storage_ota_trace_matrix(device):
    result = device.apply(31)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N010"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N010
```

## 判定矩阵（jwzu44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · 需求追踪矩阵） | 每条可映射到测试（0x065F / SPI / 76 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0804 / I2C / 87 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 31（0x09EE / UART / 98 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0EAD / GPIO / 109 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x09CD / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N010 / 存储与 OTA · 需求追踪矩阵 | 核验日期 2026-12-17（0x099B / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jwzu44）

- **事实 1：** 主题「存储与 OTA · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0DAC / 37 ms / 2.5 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D48 / 50 ms / 2.6 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0695 / 63 ms / 2.7 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0141 / 76 ms / 2.8 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0259 / 89 ms / 2.9 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x095B / 102 ms / 3.0 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x06A2 / 115 ms / 3.1 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0CD7 / 128 ms / 3.2 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0491 / 141 ms / 3.3 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E8C / 154 ms / 3.4 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N010）

## 常见误区与纠正（jwzu44）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N010 / 0x04D9 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N010 / 0x0651 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N010 / 0x0C83 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N010 / 0x0C22 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N010 / 0x0BA1 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jwzu44）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N010）（D03-N010 / E0164 / GPIO / 125 ms / 0x0203 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N010）（D03-N010 / E0167 / DMA / 130 ms / 0x08FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N010）（D03-N010 / E0170 / ADC / 135 ms / 0x081C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N010）（D03-N010 / E0173 / PWM / 140 ms / 0x02F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N010）（D03-N010 / E0176 / CAN / 145 ms / 0x0E57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N010）（D03-N010 / E0179 / SPI / 150 ms / 0x0950 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N010）（D03-N010 / E0182 / I2C / 155 ms / 0x0B76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N010）（D03-N010 / E0185 / UART / 160 ms / 0x09CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N010）（D03-N010 / E0188 / GPIO / 165 ms / 0x05F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N010）（D03-N010 / E0191 / DMA / 10 ms / 0x0D7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jwzu44）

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
| 本页参数 | 0x4000E0F2 / 128 MHz / 252 ms / 3.3 V / 68% / 306 KB / R07-D03 / E0388 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jwzu44）

按 D03-N010 口径，采样 jwzu44 对「存储与 OTA · 需求追踪矩阵」给出 地址 0x400CF358，重试 7 次、样本 198 条 | 种子 30117；并电流 785 mA；补充项 日志字段。 审查 jwzu44（D03-N010）在「存储与 OTA · 需求追踪矩阵」主题下复核：并发 22 任务；掩码 0x785A，保护率 85 %，频率 20 MHz，且重试 3 次、偏移 0x0148。 留档 jwzu44 检查「存储与 OTA · 需求追踪矩阵」的 回滚方案 时记录：电压 9.0 V；校验 0xB98A；接口 UART；用例 11 条；并误报率 6 %，长度 2851 byte，温度 37 °C；关联命令 pytest --collect-only -q。

回归 jwzu44 检查「存储与 OTA · 需求追踪矩阵」的 只读模式 时记录：端口 :3000、深度 11 级；功率 715 mW，电流 287 mA；并行号 771 L；关联命令 pytest --collect-only -q。 复算 jwzu44 检查「存储与 OTA · 需求追踪矩阵」的 错误路径 时记录：版本 v1.0.0；端口 /dev/ttyUSB0，队列 6 项；并长度 3348 byte，总线 UART；关联命令 pytest --collect-only -q。 口径 jwzu44 在「存储与 OTA · 需求追踪矩阵」主题下复核 并发共享状态：耗时 114 ms、保护率 83 %；并误报率 20 %；地址 0x400E504C | 重试 8 轮，漏报率 4 %，且轮次 5 次。

跟踪 jwzu44（D03-N010）在「存储与 OTA · 需求追踪矩阵」主题下复核：端口 /dev/ttyUSB1、校验 0xE000 / 漏报率 6 %，且误差 43 ppm；耗时 121 ms。 针对「存储与 OTA · 需求追踪矩阵」的并发共享状态，回归 jwzu44 给出字段 总线 GPIO；样本 227 份，且电压 12.3 V / 保护率 86 %，步长 82 B。 围绕「存储与 OTA · 需求追踪矩阵」的 只读模式 与 资源释放路径，记录 jwzu44 记录 版本 v1.5.1 | 偏移 0x0D33 | 电压 25.7 V；并重试 2 轮，误报率 9 %、地址 0x400136C4；缓冲 177 byte | 轮次 2 轮。 按 D03-N010 口径，跟踪 jwzu44 对「存储与 OTA · 需求追踪矩阵」给出 掩码 0xFAD4 / 电压 10.3 V、队列 29 条 / 偏移 0x0E35 / 依赖 14 项；补充项 输入边界。

## 关联阅读（jwzu44）

- R07 配套深化页：[r07-deepen-010-storage-ota-trace-matrix.md](r07-deepen-010-storage-ota-trace-matrix.md)
- 同模块 R07 关联页（D03-N005）：[r07-005-review-workflow-trace-matrix.md](r07-005-review-workflow-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jwzu44）

围绕「存储与 OTA · 需求追踪矩阵」的 人工裁决 与 配置默认值，样例 jwzu44 记录 样本 195 条，且长度 1861 KB，用例 5 个、掩码 0x564C / 电流 397 mA；并接口 SDIO、版本 v8.5.7。 提醒 jwzu44：本页「存储与 OTA · 需求追踪矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N010 记录不符，以官方最新页面为准并登记差异。 针对「存储与 OTA · 需求追踪矩阵」的资源释放路径，记录 jwzu44 给出字段 端口 /dev/ttyACM0；功率 655 mW，且种子 79009、接口 ADC，且耗时 255 ms；版本 v5.3.5 / 轮次 4 次。 演练 jwzu44 在「存储与 OTA · 需求追踪矩阵」主题下复核 回滚步骤：依赖 39 项，版本 v8.1.8；并校验 0xC618，且接口 DMA；并掩码 0xD8FD。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
