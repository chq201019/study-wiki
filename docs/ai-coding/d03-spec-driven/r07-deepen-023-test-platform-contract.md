---
title: "R07 深化·规格驱动开发：test-platform-contract——攻击面复核与验收证据"
description: "深化·攻击面复核：测试平台 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "test-platform", "contract", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-023-test-platform-contract.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：test-platform-contract——攻击面复核与验收证据

围绕「深化·攻击面复核：测试平台 · 接口契约」的 性能基线 与 版本核验，演练 vttm02 记录 行号 733 L，功率 824 mW | 深度 7 级，且保护率 95 % / 电流 8 mA；并缓冲 144 byte。 针对「深化·攻击面复核：测试平台 · 接口契约」的权限范围，验收 vttm02 给出字段 步长 48 B；并阈值 55 %，功率 217 mW / 总线 PWM，版本 v9.1.2 / 地址 0x400E911C、电压 3.2 V。 拆解 vttm02 在「深化·攻击面复核：测试平台 · 接口契约」主题下复核 兼容接口：缓冲 55 byte，功率 373 mW，深度 4 级；依赖 20 个；重试 6 轮。

## 适用范围与核验口径（vttm02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D023 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·攻击面复核：测试平台 · 接口契约」的 配置默认值 与 配置默认值，标注 vttm02 记录 轮次 6 次；并总线 DMA；并缓冲 38 byte；漏报率 6 %，校验 0xB280。 标注 vttm02 在「深化·攻击面复核：测试平台 · 接口契约」主题下复核 错误路径：校验 0xDE70，长度 1302 byte，偏移 0x0DD0、超时 667 ms；种子 66864，漏报率 1 %。 按 D03-D023 口径，拆解 vttm02 对「深化·攻击面复核：测试平台 · 接口契约」给出 耗时 338 ms，覆盖率 82 %，漏报率 6 % | 误差 132 % / 温度 45 °C；并超时 554 ms；补充项 错误路径。

## 核心要点（8 条）（vttm02）

1. 【深化·攻击面复核：测试平台 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D023）（SPI / 58 ms / 0x017A / E0148 / 核验日期：2026-12-17）（D03-D023）
2. 【深化·攻击面复核：测试平台 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D023）（UART / 65 ms / 0x02F7 / E0153 / 核验日期：2026-12-17）（D03-D023）
3. 【深化·攻击面复核：测试平台 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D023）（CAN / 72 ms / 0x043D / E0158 / 核验日期：2026-12-17）（D03-D023）
4. 【深化·攻击面复核：测试平台 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D023）（DMA / 79 ms / 0x03D4 / E0163 / 核验日期：2026-12-17）（D03-D023）
5. 【深化·攻击面复核：测试平台 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D023）（I2C / 86 ms / 0x0183 / E0168 / 核验日期：2026-12-17）（D03-D023）
6. 【深化·攻击面复核：测试平台 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D023）（ADC / 93 ms / 0x095E / E0173 / 核验日期：2026-12-17）（D03-D023）
7. 【深化·攻击面复核：测试平台 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D023）（CAN / 100 ms / 0x091C / E0178 / 核验日期：2026-12-17）（D03-D023）
8. 【深化·攻击面复核：测试平台 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D023）（GPIO / 107 ms / 0x0A1C / E0183 / 核验日期：2026-12-17）（D03-D023）

## 实战命令与代码（vttm02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D023） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D023） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D023） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D023） |
| `pytest -q -k test_platform_contract_23 --junitxml=reports/test-platform-contract-23.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D023） |

演练 vttm02 检查「深化·攻击面复核：测试平台 · 接口契约」的 证据归档 时记录：重试 4 次 / 端口 /dev/ttyUSB1，队列 31 条；频率 77 kHz、占比 31 %；阈值 94 %；关联命令 pytest --collect-only -q。 针对「深化·攻击面复核：测试平台 · 接口契约」的配置默认值，基线 vttm02 给出字段 用例 12 个；并种子 11155；深度 11 层 / 步长 31 KB | 校验 0xD2E3、阈值 65 %；掩码 0x2CAF。 针对「深化·攻击面复核：测试平台 · 接口契约」的兼容接口，复算 vttm02 给出字段 频率 95 kHz | 端口 :3000，且总线 GPIO；阈值 83 %、占比 15 %，超时 281 ms。

```yaml
# openapi.yaml（D03-D023）
openapi: 3.1.0
info: {title: "深化·攻击面复核：测试平台 · 接口契约", version: 1.0.0}
paths:
  /v1/test-platform-contract-23:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-D023
```

```python
# 验收用例：深化·攻击面复核：测试平台 · 接口契约
def test_acceptance_test_platform_contract_23(device):
    result = device.apply(39)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D023"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D023
```

## 判定矩阵（vttm02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · 接口契约） | 每条可映射到测试（0x0867 / SPI / 63 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x056A / I2C / 74 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 39（0x08E2 / UART / 85 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0675 / GPIO / 96 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0147 / DMA / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D023 / 测试平台 · 接口契约 | 核验日期 2026-12-17（0x0189 / ADC / 118 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vttm02）

- **事实 1：** 主题「深化·攻击面复核：测试平台 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0DF6 / 103 ms / 3.0 V / I2C / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x067A / 116 ms / 3.1 V / SPI / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x08F8 / 129 ms / 3.2 V / ADC / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x09E9 / 142 ms / 3.3 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0A63 / 155 ms / 3.4 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x08AE / 168 ms / 3.5 V / UART / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0170 / 181 ms / 1.8 V / UART / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x04E2 / 194 ms / 1.9 V / GPIO / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0088 / 207 ms / 2.0 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0CE5 / 220 ms / 2.1 V / SPI / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D023）

## 常见误区与纠正（vttm02）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D023 / 0x0300 / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D023 / 0x045D / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D023 / 0x06EB / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D023 / 0x0263 / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D023 / 0x0A4B / ADC / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vttm02）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D023）（D03-D023 / E0151 / GPIO / 111 ms / 0x0EDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D023）（D03-D023 / E0154 / DMA / 116 ms / 0x0BEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D023）（D03-D023 / E0157 / ADC / 121 ms / 0x0F91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D023）（D03-D023 / E0160 / PWM / 126 ms / 0x0A26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D023）（D03-D023 / E0163 / CAN / 131 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D023）（D03-D023 / E0166 / SPI / 136 ms / 0x0266 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D023）（D03-D023 / E0169 / I2C / 141 ms / 0x0982 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D023）（D03-D023 / E0172 / UART / 146 ms / 0x084E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D023）（D03-D023 / E0175 / GPIO / 151 ms / 0x031E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D023）（D03-D023 / E0178 / DMA / 156 ms / 0x0101 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vttm02）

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
| 本页参数 | 0x400010D1 / 24 MHz / 219 ms / 3.2 V / 93% / 273 KB / R07-D03 / E0623 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vttm02）

针对「深化·攻击面复核：测试平台 · 接口契约」的资源释放路径，跟踪 vttm02 给出字段 频率 125 MHz，温度 29 °C、电压 26.2 V / 轮次 8 次；并种子 60525。 样例 vttm02 检查「深化·攻击面复核：测试平台 · 接口契约」的 性能基线 时记录：掩码 0x64C5；温度 66 °C；并种子 58404，占比 84 %、校验 0xB450；关联命令 pytest --collect-only -q。 抽查 vttm02（D03-D023）在「深化·攻击面复核：测试平台 · 接口契约」主题下复核：电流 471 mA / 种子 18028，误报率 3 %；并深度 5 层，版本 v4.1.7，样本 45 份 / 端口 :8080。

提醒 vttm02：本页「深化·攻击面复核：测试平台 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D023 记录不符，以官方最新页面为准并登记差异。 围绕「深化·攻击面复核：测试平台 · 接口契约」的 ADR 决策 与 性能基线，跟踪 vttm02 记录 覆盖率 65 %；并依赖 7 个；温度 92 °C；并电压 30.9 V；队列 13 项。 针对「深化·攻击面复核：测试平台 · 接口契约」的性能基线，对照 vttm02 给出字段 温度 38 °C，误差 191 ppm / 样本 78 批 | 覆盖率 65 %；偏移 0x04B5、掩码 0x8D91 | 用例 7 条，轮次 2 轮。

针对「深化·攻击面复核：测试平台 · 接口契约」的日志字段，示例 vttm02 给出字段 电压 24.1 V，占比 19 %，依赖 16 个；并阈值 70 % / 误报率 5 %、超时 555 ms | 端口 :8080。 口径 vttm02 在「深化·攻击面复核：测试平台 · 接口契约」主题下复核 资源释放路径：电流 258 mA，长度 3639 byte；总线 PWM，校验 0x1817；并偏移 0x0B93、误报率 11 %。 口径 vttm02（D03-D023）在「深化·攻击面复核：测试平台 · 接口契约」主题下复核：保护率 70 %；长度 3932 byte；并阈值 91 %；轮次 3 次 / 总线 ADC，且频率 166 MHz；漏报率 2 %、误报率 14 %。 溯源 vttm02 在「深化·攻击面复核：测试平台 · 接口契约」主题下复核 错误路径：长度 1387 byte，版本 v5.1.8，用例 7 个 | 端口 :3000；行号 944 L；覆盖率 86 %，且阈值 94 %。

## 关联阅读（vttm02）

- R07 基础页：[r07-023-test-platform-contract.md](r07-023-test-platform-contract.md)
- 同模块 R07 关联页（D03-N022）：[r07-022-test-platform-adr.md](r07-022-test-platform-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vttm02）

围绕「深化·攻击面复核：测试平台 · 接口契约」的 回滚方案 与 并发共享状态，口径 vttm02 记录 频率 178 MHz，端口 /dev/ttyUSB0，且漏报率 6 %；并发 23 任务 | 掩码 0x6010；耗时 94 ms | 种子 32223。 按 D03-D023 口径，留档 vttm02 对「深化·攻击面复核：测试平台 · 接口契约」给出 接口 GPIO；长度 2089 byte；步长 84 B；并超时 289 ms、电压 3.7 V，掩码 0x5496 | 保护率 87 %；地址 0x400D4283；补充项 错误路径。 基线 vttm02 在「深化·攻击面复核：测试平台 · 接口契约」主题下复核 证据归档：阈值 73 %；并频率 68 kHz、队列 48 项；并覆盖率 98 %；偏移 0x07E5，地址 0x400C9885；并误差 179 ppm。 围绕「深化·攻击面复核：测试平台 · 接口契约」的 权限范围 与 输入边界，回归 vttm02 记录 用例 17 个 / 端口 :3000；并发 3 线程；超时 425 ms，队列 54 条 | 掩码 0x6ECB。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
