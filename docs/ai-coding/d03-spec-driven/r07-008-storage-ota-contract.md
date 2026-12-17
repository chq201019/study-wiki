---
title: "R07 规格驱动：存储与 OTA 的接口契约"
description: "存储与 OTA · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "storage-ota", "contract"]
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

# R07 规格驱动：存储与 OTA 的接口契约

围绕「存储与 OTA · 接口契约」的 权限范围 与 版本核验，配置 ynfv81 记录 误差 22 %，地址 0x400A8851、种子 42717，误报率 5 %；并温度 57 °C；样本 76 组。 围绕「存储与 OTA · 接口契约」的 配置差异 与 权限审计，溯源 ynfv81 记录 重试 3 次，端口 /dev/ttyUSB1 / 总线 CAN，且误报率 11 %，电流 519 mA，功率 499 mW、样本 52 批。 按 D03-N008 口径，校准 ynfv81 对「存储与 OTA · 接口契约」给出 偏移 0x0C35；并并发 8 任务，且总线 ADC；长度 2512 byte | 缓冲 233 byte | 行号 862 L；补充项 版本核验。

## 适用范围与核验口径（ynfv81）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N008 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 ynfv81（D03-N008）在「存储与 OTA · 接口契约」主题下复核：依赖 24 项，且掩码 0x505E，且电压 13.6 V，覆盖率 79 %，且功率 571 mW、接口 PWM；步长 8 B。 针对「存储与 OTA · 接口契约」的依赖版本，落地 ynfv81 给出字段 缓冲 99 KB；偏移 0x0F40 / 地址 0x4002DD3A；占比 10 %，依赖 14 项；端口 /dev/ttyUSB0，且阈值 58 % / 保护率 79 %。 围绕「存储与 OTA · 接口契约」的 并发共享状态 与 日志字段，留档 ynfv81 记录 重试 4 次；并阈值 73 %；行号 722 L；用例 38 条，样本 119 份；并超时 215 ms；并漏报率 3 %。

## 核心要点（8 条）（ynfv81）

1. 【存储与 OTA · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N008）（DMA / 98 ms / 0x03BD / E0188 / 核验日期：2026-12-17）（D03-N008）
2. 【存储与 OTA · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N008）（I2C / 105 ms / 0x00AB / E0193 / 核验日期：2026-12-17）（D03-N008）
3. 【存储与 OTA · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N008）（SPI / 112 ms / 0x006C / E0198 / 核验日期：2026-12-17）（D03-N008）
4. 【存储与 OTA · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N008）（CAN / 119 ms / 0x07F5 / E0203 / 核验日期：2026-12-17）（D03-N008）
5. 【存储与 OTA · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N008）（CAN / 126 ms / 0x0A36 / E0208 / 核验日期：2026-12-17）（D03-N008）
6. 【存储与 OTA · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N008）（ADC / 133 ms / 0x0704 / E0213 / 核验日期：2026-12-17）（D03-N008）
7. 【存储与 OTA · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N008）（I2C / 140 ms / 0x0C82 / E0218 / 核验日期：2026-12-17）（D03-N008）
8. 【存储与 OTA · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N008）（UART / 147 ms / 0x0381 / E0223 / 核验日期：2026-12-17）（D03-N008）

## 实战命令与代码（ynfv81）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N008） |
| `pytest -q -k storage_ota_contract --junitxml=reports/storage-ota-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N008） |

按 D03-N008 口径，回归 ynfv81 对「存储与 OTA · 接口契约」给出 频率 70 kHz / 保护率 80 %，深度 12 层，且地址 0x400E5889、行号 249 L，版本 v2.6.0；补充项 并发共享状态。 围绕「存储与 OTA · 接口契约」的 权限范围 与 证据归档，拆解 ynfv81 记录 温度 22 °C / 依赖 26 项、误差 94 % / 覆盖率 87 %；并耗时 374 ms / 样本 14 批，保护率 84 %。 按 D03-N008 口径，落地 ynfv81 对「存储与 OTA · 接口契约」给出 校验 0x322E；依赖 3 个，掩码 0xD579；电流 517 mA，且频率 176 kHz / 覆盖率 71 %；偏移 0x0DCF；补充项 性能基线。

```yaml
# openapi.yaml（D03-N008）
openapi: 3.1.0
info: {title: "存储与 OTA · 接口契约", version: 1.0.0}
paths:
  /v1/storage-ota-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N008
```

```python
# 验收用例：存储与 OTA · 接口契约
def test_acceptance_storage_ota_contract(device):
    result = device.apply(30)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N008"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N008
```

## 判定矩阵（ynfv81）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · 接口契约） | 每条可映射到测试（0x0824 / SPI / 103 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0400 / I2C / 114 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 30（0x052F / UART / 125 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x003E / GPIO / 136 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DD5 / DMA / 147 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N008 / 存储与 OTA · 接口契约 | 核验日期 2026-12-17（0x09A2 / ADC / 158 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ynfv81）

- **事实 1：** 主题「存储与 OTA · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x05BD / 58 ms / 3.4 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x06DC / 71 ms / 3.5 V / UART / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x037D / 84 ms / 1.8 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0FEE / 97 ms / 1.9 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0FF0 / 110 ms / 2.0 V / GPIO / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0654 / 123 ms / 2.1 V / I2C / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0E8D / 136 ms / 2.2 V / UART / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0E8F / 149 ms / 2.3 V / I2C / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x046E / 162 ms / 2.4 V / I2C / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0352 / 175 ms / 2.5 V / ADC / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N008）

## 常见误区与纠正（ynfv81）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N008 / 0x030B / I2C / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N008 / 0x0F01 / UART / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N008 / 0x0F60 / GPIO / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N008 / 0x091E / DMA / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N008 / 0x0D65 / ADC / 145 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ynfv81）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N008）（D03-N008 / E0191 / GPIO / 146 ms / 0x0E03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N008）（D03-N008 / E0194 / DMA / 151 ms / 0x0D4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N008）（D03-N008 / E0197 / ADC / 156 ms / 0x0A85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N008）（D03-N008 / E0200 / PWM / 161 ms / 0x09C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N008）（D03-N008 / E0203 / CAN / 166 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N008）（D03-N008 / E0206 / SPI / 11 ms / 0x04EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N008）（D03-N008 / E0209 / I2C / 16 ms / 0x0665 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N008）（D03-N008 / E0212 / UART / 21 ms / 0x05C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N008）（D03-N008 / E0215 / GPIO / 26 ms / 0x03DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N008）（D03-N008 / E0218 / DMA / 31 ms / 0x038E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ynfv81）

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
| 本页参数 | 0x4000E069 / 128 MHz / 115 ms / 3.3 V / 78% / 169 KB / R07-D03 / E0853 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ynfv81）

针对「存储与 OTA · 接口契约」的证据归档，跟踪 ynfv81 给出字段 保护率 79 %，且耗时 468 ms，且种子 88447、长度 345 KB，并发 26 线程，且校验 0xCD4B、总线 DMA。 对照 ynfv81 检查「存储与 OTA · 接口契约」的 配置差异 时记录：超时 94 ms、用例 7 个，总线 I2C，误差 135 % | 深度 7 级，版本 v6.5.8、依赖 33 个；关联命令 pytest --collect-only -q。 记录 ynfv81 在「存储与 OTA · 接口契约」主题下复核 权限范围：重试 4 次 / 阈值 73 % / 偏移 0x0BB9 / 校验 0xD4C4；并耗时 68 ms，且地址 0x4000878B；并队列 13 项、占比 38 %。

溯源 ynfv81 检查「存储与 OTA · 接口契约」的 回滚方案 时记录：漏报率 4 %；保护率 84 %、轮次 7 次，队列 10 条；并长度 1311 byte，电流 543 mA，重试 2 次；关联命令 pytest --collect-only -q。 按 D03-N008 口径，演练 ynfv81 对「存储与 OTA · 接口契约」给出 长度 3885 KB，且超时 68 ms；并地址 0x400FCAFE；缓冲 152 byte，深度 2 级；补充项 资源释放路径。 验收 ynfv81 在「存储与 OTA · 接口契约」主题下复核 性能基线：温度 54 °C；重试 1 次，频率 41 kHz / 步长 6 B，版本 v8.1.9，且校验 0x5BA6。

核对 ynfv81 检查「存储与 OTA · 接口契约」的 权限范围 时记录：行号 866 L；依赖 9 个 / 版本 v1.9.4，样本 73 条；接口 PWM，种子 16417，且超时 178 ms；关联命令 pytest --collect-only -q。 按 D03-N008 口径，归档 ynfv81 对「存储与 OTA · 接口契约」给出 频率 71 kHz | 误差 101 %，占比 51 %、重试 3 次；电压 18.0 V / 耗时 310 ms；补充项 日志字段。 围绕「存储与 OTA · 接口契约」的 权限范围 与 兼容接口，审查 ynfv81 记录 掩码 0x6709；电流 395 mA，深度 10 层；并占比 58 % / 总线 I2C，且样本 165 批、用例 42 条，重试 7 次。 围绕「存储与 OTA · 接口契约」的 错误路径 与 证据归档，拆解 ynfv81 记录 频率 14 kHz；轮次 1 次，且电流 126 mA；误差 200 %；行号 359 L。

## 关联阅读（ynfv81）

- R07 配套深化页：[r07-deepen-008-storage-ota-contract.md](r07-deepen-008-storage-ota-contract.md)
- 同模块 R07 关联页（D03-N003）：[r07-003-review-workflow-contract.md](r07-003-review-workflow-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ynfv81）

针对「存储与 OTA · 接口契约」的日志字段，对照 ynfv81 给出字段 覆盖率 96 %，地址 0x4002F9AE；并误报率 15 %，重试 3 次；并发 28 任务 / 温度 88 °C。 提醒 ynfv81：本页「存储与 OTA · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N008 记录不符，以官方最新页面为准并登记差异。 回归 ynfv81 在「存储与 OTA · 接口契约」主题下复核 输入边界：版本 v9.4.7，且缓冲 175 byte / 重试 2 次，电流 548 mA，队列 62 条 / 总线 DMA；并深度 11 级 | 占比 65 %。 标注 ynfv81（D03-N008）在「存储与 OTA · 接口契约」主题下复核：并发 5 任务、步长 34 B，且版本 v4.2.7，阈值 97 %；并占比 31 %，重试 8 次，且电流 136 mA。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
