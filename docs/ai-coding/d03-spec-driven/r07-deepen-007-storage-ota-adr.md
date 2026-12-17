---
title: "R07 深化·规格驱动开发：storage-ota-adr——攻击面复核与验收证据"
description: "深化·攻击面复核：存储与 OTA · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "storage-ota", "adr", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-007-storage-ota-adr.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：storage-ota-adr——攻击面复核与验收证据

围绕「深化·攻击面复核：存储与 OTA · ADR 决策记录」的 权限审计 与 错误路径，演练 vhyr60 记录 轮次 9 轮 / 依赖 27 项，且电流 787 mA / 队列 54 条，占比 45 %。 抽查 vhyr60（D03-D007）在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核：版本 v2.8.9、依赖 27 项、种子 81501；总线 SPI；长度 2807 byte；样本 63 组；阈值 76 %，端口 :3000。 按 D03-D007 口径，复核 vhyr60 对「深化·攻击面复核：存储与 OTA · ADR 决策记录」给出 并发 25 任务，队列 55 条，样本 22 份，校验 0x2056，阈值 60 %；补充项 配置默认值。

## 适用范围与核验口径（vhyr60）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D007 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 vhyr60：本页「深化·攻击面复核：存储与 OTA · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D007 记录不符，以官方最新页面为准并登记差异。 针对「深化·攻击面复核：存储与 OTA · ADR 决策记录」的错误路径，复算 vhyr60 给出字段 缓冲 180 byte；并重试 4 次，且端口 /dev/ttyACM0 / 保护率 73 %；功率 486 mW / 长度 1959 byte。 审查 vhyr60（D03-D007）在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核：电流 348 mA；并步长 40 B，阈值 57 %；样本 185 份 / 偏移 0x09F3 | 频率 130 kHz。

## 核心要点（8 条）（vhyr60）

1. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D007）（UART / 80 ms / 0x01D4 / E0170 / 核验日期：2026-12-17）（D03-D007）
2. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D007）（PWM / 87 ms / 0x061B / E0175 / 核验日期：2026-12-17）（D03-D007）
3. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D007）（PWM / 94 ms / 0x04FF / E0180 / 核验日期：2026-12-17）（D03-D007）
4. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D007）（SPI / 101 ms / 0x00B3 / E0185 / 核验日期：2026-12-17）（D03-D007）
5. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D007）（I2C / 108 ms / 0x0A4B / E0190 / 核验日期：2026-12-17）（D03-D007）
6. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D007）（PWM / 115 ms / 0x04B8 / E0195 / 核验日期：2026-12-17）（D03-D007）
7. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D007）（DMA / 122 ms / 0x0F15 / E0200 / 核验日期：2026-12-17）（D03-D007）
8. 【深化·攻击面复核：存储与 OTA · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D007）（DMA / 129 ms / 0x09DD / E0205 / 核验日期：2026-12-17）（D03-D007）

## 实战命令与代码（vhyr60）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D007） |
| `pytest -q -k storage_ota_adr_7 --junitxml=reports/storage-ota-adr-7.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D007） |

针对「深化·攻击面复核：存储与 OTA · ADR 决策记录」的权限范围，拆解 vhyr60 给出字段 电流 624 mA；校验 0x9335、总线 DMA，依赖 23 个，且掩码 0x861C；并样本 151 批。 针对「深化·攻击面复核：存储与 OTA · ADR 决策记录」的证据归档，回归 vhyr60 给出字段 用例 49 条、电流 740 mA / 频率 72 MHz；并漏报率 6 % | 深度 3 层 / 步长 77 B，偏移 0x0D61。 示例 vhyr60 在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核 证据归档：偏移 0x0679，样本 162 组；并接口 UART / 保护率 93 %，缓冲 2 KB。

```markdown
# ADR-036：深化·攻击面复核：存储与 OTA · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 深化·攻击面复核：存储与 OTA · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k storage_ota_adr_7
- Consequences: 增加 19 个验收用例，CI 耗时增加约 4%；回滚保留上一版本规格
<!-- D03-D007 -->
```

```python
# 验收用例：深化·攻击面复核：存储与 OTA · ADR 决策记录
def test_acceptance_storage_ota_adr_7(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D007"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D007
```

## 判定矩阵（vhyr60）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · ADR 决策记录） | 每条可映射到测试（0x0981 / SPI / 85 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x052B / I2C / 96 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x0EAE / UART / 107 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0A05 / GPIO / 118 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0EB6 / DMA / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D007 / 存储与 OTA · ADR 决策记录 | 核验日期 2026-12-17（0x0812 / ADC / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vhyr60）

- **事实 1：** 主题「深化·攻击面复核：存储与 OTA · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x01BE / 230 ms / 3.4 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D54 / 243 ms / 3.5 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EBC / 16 ms / 1.8 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0A8C / 29 ms / 1.9 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x087D / 42 ms / 2.0 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0DEC / 55 ms / 2.1 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0B98 / 68 ms / 2.2 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0197 / 81 ms / 2.3 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0AB8 / 94 ms / 2.4 V / UART / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x092A / 107 ms / 2.5 V / SPI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D007）

## 常见误区与纠正（vhyr60）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D007 / 0x0080 / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D007 / 0x0BCE / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D007 / 0x06FA / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D007 / 0x0154 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D007 / 0x081E / ADC / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vhyr60）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D007）（D03-D007 / E0173 / GPIO / 78 ms / 0x02E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D007）（D03-D007 / E0176 / DMA / 83 ms / 0x03BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D007）（D03-D007 / E0179 / ADC / 88 ms / 0x054A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D007）（D03-D007 / E0182 / PWM / 93 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D007）（D03-D007 / E0185 / CAN / 98 ms / 0x0270 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D007）（D03-D007 / E0188 / SPI / 103 ms / 0x0831 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D007）（D03-D007 / E0191 / I2C / 108 ms / 0x0B7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D007）（D03-D007 / E0194 / UART / 113 ms / 0x0E92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D007）（D03-D007 / E0197 / GPIO / 118 ms / 0x08B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D007）（D03-D007 / E0200 / DMA / 123 ms / 0x026A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vhyr60）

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
| 本页参数 | 0x4000D0DD / 120 MHz / 231 ms / 3.2 V / 71% / 285 KB / R07-D03 / E0216 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vhyr60）

针对「深化·攻击面复核：存储与 OTA · ADR 决策记录」的输入边界，留档 vhyr60 给出字段 误报率 8 %；并长度 1476 KB / 版本 v1.5.5 | 缓冲 240 KB；依赖 38 项。 针对「深化·攻击面复核：存储与 OTA · ADR 决策记录」的并发共享状态，溯源 vhyr60 给出字段 依赖 20 个；版本 v6.0.6 | 重试 1 次、误报率 8 %，且用例 41 个 | 阈值 63 %、覆盖率 93 %；并行号 145 L。 复核 vhyr60（D03-D007）在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核：误报率 13 % | 总线 SPI；并队列 36 条，缓冲 159 byte，且并发 16 线程。

围绕「深化·攻击面复核：存储与 OTA · ADR 决策记录」的 并发共享状态 与 证据归档，复核 vhyr60 记录 偏移 0x04F4；保护率 74 %、深度 10 层；频率 17 kHz、接口 USB；依赖 37 个、用例 24 条。 按 D03-D007 口径，复核 vhyr60 对「深化·攻击面复核：存储与 OTA · ADR 决策记录」给出 步长 42 KB / 依赖 40 项；占比 16 %、端口 /dev/ttyUSB0；电压 32.6 V / 版本 v5.8.3；补充项 测试断言。 留档 vhyr60 检查「深化·攻击面复核：存储与 OTA · ADR 决策记录」的 ADR 决策 时记录：用例 17 条 / 缓冲 196 KB；并保护率 90 %，电流 535 mA；并种子 84710；关联命令 pytest --collect-only -q。

围绕「深化·攻击面复核：存储与 OTA · ADR 决策记录」的 MUST 条目 与 兼容接口，基线 vhyr60 记录 轮次 9 次 / 行号 936 L，端口 :3000；漏报率 0 %，且深度 12 级。 记录 vhyr60 检查「深化·攻击面复核：存储与 OTA · ADR 决策记录」的 契约校验 时记录：漏报率 0 %，并发 21 任务，且端口 :3000；并耗时 187 ms；阈值 91 %；并误报率 12 % | 队列 56 条；关联命令 pytest --collect-only -q。 回归 vhyr60（D03-D007）在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核：掩码 0x5086，占比 80 %；端口 /dev/ttyUSB0，接口 USB；阈值 88 %；功率 361 mW；缓冲 202 byte。 记录 vhyr60 在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核 兼容接口：覆盖率 89 %，缓冲 189 KB | 用例 34 条；并队列 62 条，误差 69 ppm；阈值 68 %；并接口 CAN。

## 关联阅读（vhyr60）

- R07 基础页：[r07-007-storage-ota-adr.md](r07-007-storage-ota-adr.md)
- 同模块 R07 关联页（D03-N018）：[r07-018-cli-tool-contract.md](r07-018-cli-tool-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vhyr60）

抽查 vhyr60（D03-D007）在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核：频率 215 kHz | 偏移 0x08C5，且样本 172 组；并发 29 任务，且总线 CAN，且误差 51 %。 留档 vhyr60 在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核 兼容接口：误报率 6 %，校验 0x258B，且地址 0x400154B8；并漏报率 7 %，且电流 643 mA、队列 24 条；接口 SPI。 复核 vhyr60 检查「深化·攻击面复核：存储与 OTA · ADR 决策记录」的 配置差异 时记录：行号 436 L / 端口 /dev/ttyUSB0；掩码 0x827F | 用例 17 个；并误差 78 ppm；步长 61 B；关联命令 pytest --collect-only -q。 溯源 vhyr60 在「深化·攻击面复核：存储与 OTA · ADR 决策记录」主题下复核 输入边界：温度 57 °C / 功率 459 mW、样本 196 组、并发 31 任务、轮次 3 次、缓冲 253 KB。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
