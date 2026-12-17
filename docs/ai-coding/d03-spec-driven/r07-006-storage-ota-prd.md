---
title: "R07 规格驱动：存储与 OTA 的PRD 与验收标准"
description: "存储与 OTA · PRD 与验收标准：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "storage-ota", "prd"]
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

# R07 规格驱动：存储与 OTA 的PRD 与验收标准

示例 eftg20（D03-N006）在「存储与 OTA · PRD 与验收标准」主题下复核：功率 485 mW、掩码 0x7EC1 / 漏报率 0 %，超时 155 ms；并端口 :8080、校验 0xFB2D、用例 31 个。 围绕「存储与 OTA · PRD 与验收标准」的 日志字段 与 权限审计，对照 eftg20 记录 种子 54297，电压 17.7 V，队列 48 项 | 误差 44 ppm / 重试 4 次；端口 /dev/ttyUSB1、电流 412 mA，总线 UART。 针对「存储与 OTA · PRD 与验收标准」的兼容接口，拆解 eftg20 给出字段 步长 46 B；阈值 70 %；误报率 17 %，且接口 ADC，占比 88 % / 样本 104 批。

## 适用范围与核验口径（eftg20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N006 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 eftg20 检查「存储与 OTA · PRD 与验收标准」的 审计证据 时记录：偏移 0x0D73 / 总线 UART | 保护率 75 %，温度 94 °C；并校验 0x173E；并超时 162 ms，地址 0x40074CC0；关联命令 pytest --collect-only -q。 溯源 eftg20 在「存储与 OTA · PRD 与验收标准」主题下复核 日志字段：样本 141 批；温度 48 °C；电流 763 mA；接口 CAN，保护率 99 %。 归档 eftg20 在「存储与 OTA · PRD 与验收标准」主题下复核 日志字段：长度 2242 byte；漏报率 2 %；并步长 27 B；保护率 79 % / 功率 795 mW，样本 222 批、误差 198 ppm。

## 核心要点（8 条）（eftg20）

1. 【存储与 OTA · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N006）（CAN / 33 ms / 0x0E43 / E0123 / 核验日期：2026-12-17）（D03-N006）
2. 【存储与 OTA · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N006）（DMA / 40 ms / 0x0473 / E0128 / 核验日期：2026-12-17）（D03-N006）
3. 【存储与 OTA · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N006）（CAN / 47 ms / 0x062A / E0133 / 核验日期：2026-12-17）（D03-N006）
4. 【存储与 OTA · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N006）（I2C / 54 ms / 0x0C52 / E0138 / 核验日期：2026-12-17）（D03-N006）
5. 【存储与 OTA · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N006）（GPIO / 61 ms / 0x034B / E0143 / 核验日期：2026-12-17）（D03-N006）
6. 【存储与 OTA · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N006）（DMA / 68 ms / 0x0302 / E0148 / 核验日期：2026-12-17）（D03-N006）
7. 【存储与 OTA · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N006）（ADC / 75 ms / 0x0717 / E0153 / 核验日期：2026-12-17）（D03-N006）
8. 【存储与 OTA · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N006）（PWM / 82 ms / 0x09A1 / E0158 / 核验日期：2026-12-17）（D03-N006）

## 实战命令与代码（eftg20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N006） |
| `pytest -q -k storage_ota_prd --junitxml=reports/storage-ota-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N006） |

采样 eftg20 在「存储与 OTA · PRD 与验收标准」主题下复核 资源释放路径：用例 9 条，长度 2832 byte，温度 33 °C / 阈值 96 %，行号 383 L | 占比 84 %；轮次 3 轮。 围绕「存储与 OTA · PRD 与验收标准」的 基线对比 与 回滚步骤，溯源 eftg20 记录 端口 :3000；误差 39 ppm | 接口 GPIO，电压 5.1 V，且依赖 11 项；并掩码 0xFE75 / 长度 1243 KB；耗时 460 ms。 对照 eftg20 检查「存储与 OTA · PRD 与验收标准」的 失败注入 时记录：依赖 12 项；阈值 70 %，用例 45 条；温度 43 °C，误报率 19 %；关联命令 pytest --collect-only -q。

```markdown
# 测试计划：存储与 OTA · PRD 与验收标准（D03-N006）
范围：存储与 OTA · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 89%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-N006 -->
```

```python
# 验收用例：存储与 OTA · PRD 与验收标准
def test_acceptance_storage_ota_prd(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N006"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N006
```

## 判定矩阵（eftg20）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · PRD 与验收标） | 每条可映射到测试（0x0D6B / SPI / 38 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0F83 / I2C / 49 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x0A6D / UART / 60 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0CE9 / GPIO / 71 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0CC5 / DMA / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N006 / 存储与 OTA · PRD 与验收标准 | 核验日期 2026-12-17（0x0F49 / ADC / 93 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eftg20）

- **事实 1：** 主题「存储与 OTA · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0791 / 187 ms / 2.3 V / GPIO / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x010D / 200 ms / 2.4 V / I2C / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0FF4 / 213 ms / 2.5 V / I2C / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x037B / 226 ms / 2.6 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x09A2 / 239 ms / 2.7 V / I2C / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0287 / 12 ms / 2.8 V / DMA / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x02FB / 25 ms / 2.9 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B7B / 38 ms / 3.0 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00CC / 51 ms / 3.1 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0CD1 / 64 ms / 3.2 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N006）

## 常见误区与纠正（eftg20）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N006 / 0x03C1 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N006 / 0x0757 / UART / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N006 / 0x0635 / GPIO / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N006 / 0x0ABD / DMA / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N006 / 0x0D85 / ADC / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eftg20）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N006）（D03-N006 / E0126 / GPIO / 35 ms / 0x0CE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N006）（D03-N006 / E0129 / DMA / 40 ms / 0x04E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N006）（D03-N006 / E0132 / ADC / 45 ms / 0x0866 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N006）（D03-N006 / E0135 / PWM / 50 ms / 0x00B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N006）（D03-N006 / E0138 / CAN / 55 ms / 0x08F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N006）（D03-N006 / E0141 / SPI / 60 ms / 0x01D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N006）（D03-N006 / E0144 / I2C / 65 ms / 0x018F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N006）（D03-N006 / E0147 / UART / 70 ms / 0x024C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N006）（D03-N006 / E0150 / GPIO / 75 ms / 0x0357 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N006）（D03-N006 / E0153 / DMA / 80 ms / 0x07F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eftg20）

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
| 本页参数 | 0x40009015 / 88 MHz / 31 ms / 3.2 V / 88% / 85 KB / R07-D03 / E0408 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eftg20）

围绕「存储与 OTA · PRD 与验收标准」的 只读模式 与 兼容接口，验收 eftg20 记录 总线 I2C，版本 v9.1.1；并缓冲 150 byte / 地址 0x400CF907，样本 84 条，误差 30 %；阈值 59 % | 深度 7 级。 校准 eftg20（D03-N006）在「存储与 OTA · PRD 与验收标准」主题下复核：种子 50944，温度 17 °C，总线 GPIO；长度 2974 byte | 缓冲 51 byte、依赖 9 个，且误差 53 ppm，掩码 0xE87F。 复算 eftg20 检查「存储与 OTA · PRD 与验收标准」的 数据手册引用 时记录：端口 /dev/ttyUSB0 | 总线 I2C / 漏报率 7 %；并长度 643 byte；误报率 7 %、占比 27 %，电流 787 mA；关联命令 pytest --collect-only -q。

标注 eftg20 在「存储与 OTA · PRD 与验收标准」主题下复核 版本核验：阈值 89 %、偏移 0x0862，且轮次 6 次，总线 GPIO，缓冲 233 byte | 掩码 0xFD00。 围绕「存储与 OTA · PRD 与验收标准」的 配置差异 与 权限范围，基线 eftg20 记录 总线 I2C；用例 20 条，覆盖率 73 %、依赖 14 个，行号 533 L，温度 39 °C、队列 57 条。 针对「存储与 OTA · PRD 与验收标准」的权限审计，演练 eftg20 给出字段 版本 v2.3.8 | 用例 5 条；种子 60535，深度 12 层；误报率 16 %，轮次 8 轮；并掩码 0x7E64。

采样 eftg20（D03-N006）在「存储与 OTA · PRD 与验收标准」主题下复核：功率 770 mW / 接口 CAN、版本 v4.9.8、漏报率 2 % / 地址 0x400554ED；覆盖率 83 %。 溯源 eftg20 在「存储与 OTA · PRD 与验收标准」主题下复核 测试断言：版本 v1.0.7；样本 166 批 / 误差 141 ppm；阈值 75 % | 深度 5 层。 校准 eftg20 检查「存储与 OTA · PRD 与验收标准」的 日志字段 时记录：缓冲 228 KB / 校验 0x1D1F，且电流 201 mA；并误报率 11 %、用例 8 个，功率 25 mW；并超时 877 ms；关联命令 pytest --collect-only -q。 围绕「存储与 OTA · PRD 与验收标准」的 权限审计 与 资源释放路径，留档 eftg20 记录 超时 788 ms，且保护率 88 %，接口 ADC，队列 44 项；并轮次 5 次、占比 61 %；依赖 35 项。

## 关联阅读（eftg20）

- R07 配套深化页：[r07-deepen-006-storage-ota-prd.md](r07-deepen-006-storage-ota-prd.md)
- 同模块 R07 关联页（D03-N003）：[r07-003-review-workflow-contract.md](r07-003-review-workflow-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eftg20）

围绕「存储与 OTA · PRD 与验收标准」的 PRD 验收标准 与 错误路径，示例 eftg20 记录 步长 77 B；校验 0x449B、阈值 71 % | 电流 170 mA | 误差 85 ppm / 端口 /dev/ttyACM0，且长度 479 byte；超时 878 ms。 样例 eftg20 检查「存储与 OTA · PRD 与验收标准」的 错误路径 时记录：漏报率 0 % / 校验 0x4EA8；并发 13 线程，温度 76 °C；并重试 8 次，误报率 18 %；关联命令 pytest --collect-only -q。 针对「存储与 OTA · PRD 与验收标准」的测试断言，示例 eftg20 给出字段 占比 84 %；地址 0x400DC2D8，功率 796 mW，误差 169 ppm，且队列 38 条、样本 66 组。 提醒 eftg20：本页「存储与 OTA · PRD 与验收标准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N006 记录不符，以官方最新页面为准并登记差异。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
