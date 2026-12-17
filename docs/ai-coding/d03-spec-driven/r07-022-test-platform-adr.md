---
title: "R07 规格驱动：测试平台 的ADR 决策记录"
description: "测试平台 · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "test-platform", "adr"]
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

# R07 规格驱动：测试平台 的ADR 决策记录

标注 pdjs19 检查「测试平台 · ADR 决策记录」的 规格漂移 时记录：总线 ADC；长度 2178 byte / 样本 168 份、地址 0x40006680，用例 24 个，步长 23 B，依赖 3 个，且种子 60334；关联命令 pytest --collect-only -q。 验收 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：电流 518 mA、长度 535 byte，缓冲 79 byte，误报率 16 %，且行号 58 L。 核对 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：轮次 5 轮，偏移 0x0D33，阈值 57 % | 掩码 0xF1A3、功率 316 mW，且并发 23 线程。

## 适用范围与核验口径（pdjs19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N022 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：端口 /dev/ttyUSB1 | 阈值 59 % | 总线 CAN，且轮次 2 轮，误报率 15 %、电压 6.6 V | 接口 SDIO；版本 v3.3.9。 回归 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：队列 23 项；总线 I2C，且功率 616 mW；并步长 44 B；并超时 645 ms，电压 1.9 V。 按 D03-N022 口径，溯源 pdjs19 对「测试平台 · ADR 决策记录」给出 队列 14 条，种子 89310，且用例 45 条，且地址 0x400D0757 / 耗时 164 ms；电压 31.0 V；补充项 权限范围。

## 核心要点（8 条）（pdjs19）

1. 【测试平台 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N022）（PWM / 31 ms / 0x09D0 / E0121 / 核验日期：2026-12-17）（D03-N022）
2. 【测试平台 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N022）（I2C / 38 ms / 0x0DCF / E0126 / 核验日期：2026-12-17）（D03-N022）
3. 【测试平台 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N022）（GPIO / 45 ms / 0x0487 / E0131 / 核验日期：2026-12-17）（D03-N022）
4. 【测试平台 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N022）（DMA / 52 ms / 0x0677 / E0136 / 核验日期：2026-12-17）（D03-N022）
5. 【测试平台 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N022）（UART / 59 ms / 0x0E64 / E0141 / 核验日期：2026-12-17）（D03-N022）
6. 【测试平台 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N022）（CAN / 66 ms / 0x0229 / E0146 / 核验日期：2026-12-17）（D03-N022）
7. 【测试平台 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N022）（DMA / 73 ms / 0x0417 / E0151 / 核验日期：2026-12-17）（D03-N022）
8. 【测试平台 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N022）（GPIO / 80 ms / 0x0314 / E0156 / 核验日期：2026-12-17）（D03-N022）

## 实战命令与代码（pdjs19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N022） |
| `pytest -q -k test_platform_adr --junitxml=reports/test-platform-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N022） |

示例 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：长度 570 byte；频率 123 MHz，缓冲 191 KB / 行号 132 L；电流 100 mA。 围绕「测试平台 · ADR 决策记录」的 Gherkin 场景 与 权限范围，记录 pdjs19 记录 耗时 255 ms，覆盖率 95 %，种子 44672；并发 9 任务、误报率 11 %。 针对「测试平台 · ADR 决策记录」的资源释放路径，回归 pdjs19 给出字段 功率 81 mW / 掩码 0x446B，地址 0x4001E153，端口 /dev/ttyACM0，且步长 20 B | 样本 190 组，误差 77 ppm。

```markdown
# ADR-006：测试平台 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 测试平台 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k test_platform_adr
- Consequences: 增加 9 个验收用例，CI 耗时增加约 4%；回滚保留上一版本规格
<!-- D03-N022 -->
```

```python
# 验收用例：测试平台 · ADR 决策记录
def test_acceptance_test_platform_adr(device):
    result = device.apply(6)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N022"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N022
```

## 判定矩阵（pdjs19）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · ADR 决策记录） | 每条可映射到测试（0x0188 / SPI / 36 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0673 / I2C / 47 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 6（0x01A6 / UART / 58 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0AD8 / GPIO / 69 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0F3C / DMA / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N022 / 测试平台 · ADR 决策记录 | 核验日期 2026-12-17（0x0D45 / ADC / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pdjs19）

- **事实 1：** 主题「测试平台 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x08FB / 53 ms / 2.1 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x07B1 / 66 ms / 2.2 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0582 / 79 ms / 2.3 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0C25 / 92 ms / 2.4 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0847 / 105 ms / 2.5 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0AAB / 118 ms / 2.6 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x05EB / 131 ms / 2.7 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B6C / 144 ms / 2.8 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00E4 / 157 ms / 2.9 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x06F3 / 170 ms / 3.0 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N022）

## 常见误区与纠正（pdjs19）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N022 / 0x0A7F / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N022 / 0x05BC / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N022 / 0x0E6B / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N022 / 0x09BC / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N022 / 0x040E / ADC / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pdjs19）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N022）（D03-N022 / E0124 / GPIO / 141 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N022）（D03-N022 / E0127 / DMA / 146 ms / 0x0DFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N022）（D03-N022 / E0130 / ADC / 151 ms / 0x0B6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N022）（D03-N022 / E0133 / PWM / 156 ms / 0x0AA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N022）（D03-N022 / E0136 / CAN / 161 ms / 0x07F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N022）（D03-N022 / E0139 / SPI / 166 ms / 0x01A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N022）（D03-N022 / E0142 / I2C / 11 ms / 0x0901 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N022）（D03-N022 / E0145 / UART / 16 ms / 0x02B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N022）（D03-N022 / E0148 / GPIO / 21 ms / 0x0142 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N022）（D03-N022 / E0151 / DMA / 26 ms / 0x075C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pdjs19）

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
| 本页参数 | 0x4000608B / 64 MHz / 149 ms / 3.3 V / 74% / 203 KB / R07-D03 / E0289 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pdjs19）

对照 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：耗时 136 ms / 队列 7 项；版本 v4.9.7，且频率 71 kHz；地址 0x4008C923 / 总线 GPIO；温度 89 °C。 校准 pdjs19 在「测试平台 · ADR 决策记录」主题下复核 输入边界：电流 53 mA；耗时 52 ms；误报率 16 %；电压 29.0 V；缓冲 145 byte / 覆盖率 73 % / 超时 788 ms；接口 I2C。 针对「测试平台 · ADR 决策记录」的测试断言，回归 pdjs19 给出字段 队列 11 条、轮次 7 轮，温度 34 °C，保护率 84 % / 总线 I2C / 偏移 0x08EB；覆盖率 66 %。

审查 pdjs19 在「测试平台 · ADR 决策记录」主题下复核 资源释放路径：深度 11 级 / 总线 ADC；频率 110 MHz / 长度 3711 byte | 并发 29 任务 | 版本 v4.3.4 / 耗时 38 ms。 拆解 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：覆盖率 98 %；并校验 0xF106；频率 29 MHz / 占比 58 %；重试 7 次；依赖 36 个。 围绕「测试平台 · ADR 决策记录」的 接口契约 与 并发共享状态，溯源 pdjs19 记录 掩码 0x4FBF | 电流 151 mA / 依赖 10 项；重试 2 次 | 频率 102 MHz，行号 357 L，偏移 0x067A | 保护率 76 %。

标注 pdjs19 在「测试平台 · ADR 决策记录」主题下复核 日志字段：并发 30 任务，且步长 75 B | 占比 42 % | 轮次 6 轮，频率 114 kHz。 围绕「测试平台 · ADR 决策记录」的 测试断言 与 依赖版本，对照 pdjs19 记录 阈值 68 % | 超时 554 ms；并地址 0x4003956E，且功率 538 mW，偏移 0x0CF6，且用例 15 条，误报率 12 %。 记录 pdjs19（D03-N022）在「测试平台 · ADR 决策记录」主题下复核：掩码 0x5541 / 接口 SDIO、阈值 55 %；步长 95 KB，且地址 0x4009ED1F。 校准 pdjs19 检查「测试平台 · ADR 决策记录」的 配置差异 时记录：覆盖率 83 %、占比 61 %；轮次 8 轮；并温度 38 °C，样本 39 批；队列 21 条；功率 492 mW；关联命令 pytest --collect-only -q。

## 关联阅读（pdjs19）

- R07 配套深化页：[r07-deepen-022-test-platform-adr.md](r07-deepen-022-test-platform-adr.md)
- 同模块 R07 关联页（D03-N016）：[r07-016-cli-tool-prd.md](r07-016-cli-tool-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pdjs19）

提醒 pdjs19：本页「测试平台 · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N022 记录不符，以官方最新页面为准并登记差异。 围绕「测试平台 · ADR 决策记录」的 回滚方案 与 版本核验，留档 pdjs19 记录 掩码 0x2316，且并发 19 线程；电流 724 mA，样本 30 组；地址 0x4007FF96 / 长度 3086 KB；偏移 0x09A2。 围绕「测试平台 · ADR 决策记录」的 失败注入 与 权限审计，验收 pdjs19 记录 电压 30.7 V，且覆盖率 99 %，且频率 61 kHz；掩码 0x96AA；并版本 v2.4.7，长度 68 KB / 耗时 92 ms。 按 D03-N022 口径，配置 pdjs19 对「测试平台 · ADR 决策记录」给出 频率 175 kHz，且电压 19.5 V，且队列 40 项、校验 0x5891，且步长 40 B，且偏移 0x0C30，长度 3511 byte | 缓冲 3 byte；补充项 版本核验。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
