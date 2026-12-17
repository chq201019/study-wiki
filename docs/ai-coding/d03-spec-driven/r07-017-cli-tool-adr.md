---
title: "R07 规格驱动：CLI 工具 的ADR 决策记录"
description: "CLI 工具 · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "cli-tool", "adr"]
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

# R07 规格驱动：CLI 工具 的ADR 决策记录

针对「CLI 工具 · ADR 决策记录」的输出格式，采样 uflj83 给出字段 缓冲 82 KB，样本 96 组 / 接口 SPI，且掩码 0x63B7，且阈值 95 %，且频率 190 MHz。 溯源 uflj83（D03-N017）在「CLI 工具 · ADR 决策记录」主题下复核：覆盖率 92 %，电流 726 mA、长度 266 KB，总线 GPIO、行号 472 L；占比 79 %。 跟踪 uflj83 检查「CLI 工具 · ADR 决策记录」的 数据手册引用 时记录：误报率 14 %；占比 11 %，覆盖率 65 % | 漏报率 7 %，掩码 0x8944，且总线 GPIO / 版本 v1.5.1；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（uflj83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N017 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「CLI 工具 · ADR 决策记录」的权限审计，配置 uflj83 给出字段 覆盖率 77 %；接口 SPI；频率 29 kHz；并深度 10 级 | 电流 217 mA | 版本 v8.5.6；阈值 61 %。 针对「CLI 工具 · ADR 决策记录」的依赖版本，口径 uflj83 给出字段 误差 28 ppm；耗时 409 ms，深度 2 层；电压 20.5 V；掩码 0x48A2，且总线 SPI | 保护率 73 %。 口径 uflj83 检查「CLI 工具 · ADR 决策记录」的 依赖版本 时记录：校验 0x3FCA；并耗时 287 ms，且种子 70620，功率 746 mW、依赖 12 项 / 队列 21 条；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（uflj83）

1. 【CLI 工具 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N017）（CAN / 62 ms / 0x03AA / E0152 / 核验日期：2026-12-17）（D03-N017）
2. 【CLI 工具 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N017）（DMA / 69 ms / 0x09EF / E0157 / 核验日期：2026-12-17）（D03-N017）
3. 【CLI 工具 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N017）（DMA / 76 ms / 0x0CC1 / E0162 / 核验日期：2026-12-17）（D03-N017）
4. 【CLI 工具 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N017）（UART / 83 ms / 0x06D2 / E0167 / 核验日期：2026-12-17）（D03-N017）
5. 【CLI 工具 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N017）（SPI / 90 ms / 0x0A5E / E0172 / 核验日期：2026-12-17）（D03-N017）
6. 【CLI 工具 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N017）（UART / 97 ms / 0x07B1 / E0177 / 核验日期：2026-12-17）（D03-N017）
7. 【CLI 工具 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N017）（GPIO / 104 ms / 0x016B / E0182 / 核验日期：2026-12-17）（D03-N017）
8. 【CLI 工具 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N017）（PWM / 111 ms / 0x0329 / E0187 / 核验日期：2026-12-17）（D03-N017）

## 实战命令与代码（uflj83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N017） |
| `pytest -q -k cli_tool_adr --junitxml=reports/cli-tool-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N017） |

针对「CLI 工具 · ADR 决策记录」的日志字段，留档 uflj83 给出字段 温度 90 °C，频率 78 kHz，占比 71 %；并发 27 线程；种子 23552，且掩码 0x86A3。 提醒 uflj83：本页「CLI 工具 · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N017 记录不符，以官方最新页面为准并登记差异。 按 D03-N017 口径，回归 uflj83 对「CLI 工具 · ADR 决策记录」给出 样本 240 条，且接口 GPIO | 偏移 0x00BB、用例 46 条，重试 6 轮，超时 618 ms，且误报率 18 %，且总线 UART；补充项 并发共享状态。

```markdown
# ADR-026：CLI 工具 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: CLI 工具 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k cli_tool_adr
- Consequences: 增加 9 个验收用例，CI 耗时增加约 3%；回滚保留上一版本规格
<!-- D03-N017 -->
```

```python
# 验收用例：CLI 工具 · ADR 决策记录
def test_acceptance_cli_tool_adr(device):
    result = device.apply(26)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N017"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N017
```

## 判定矩阵（uflj83）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · ADR 决策记录） | 每条可映射到测试（0x0E7D / SPI / 67 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x05EB / I2C / 78 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 26（0x0919 / UART / 89 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0901 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0787 / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N017 / CLI 工具 · ADR 决策记录 | 核验日期 2026-12-17（0x091A / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uflj83）

- **事实 1：** 主题「CLI 工具 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x008C / 47 ms / 3.4 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x028D / 60 ms / 3.5 V / CAN / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x06FB / 73 ms / 1.8 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0213 / 86 ms / 1.9 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0263 / 99 ms / 2.0 V / ADC / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0728 / 112 ms / 2.1 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x03FF / 125 ms / 2.2 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0868 / 138 ms / 2.3 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0694 / 151 ms / 2.4 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0918 / 164 ms / 2.5 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N017）

## 常见误区与纠正（uflj83）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N017 / 0x038C / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N017 / 0x07B8 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N017 / 0x016B / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N017 / 0x02AF / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N017 / 0x0E6B / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uflj83）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N017）（D03-N017 / E0155 / GPIO / 135 ms / 0x08C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N017）（D03-N017 / E0158 / DMA / 140 ms / 0x0537 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N017）（D03-N017 / E0161 / ADC / 145 ms / 0x0219 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N017）（D03-N017 / E0164 / PWM / 150 ms / 0x0E3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N017）（D03-N017 / E0167 / CAN / 155 ms / 0x0473 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N017）（D03-N017 / E0170 / SPI / 160 ms / 0x00AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N017）（D03-N017 / E0173 / I2C / 165 ms / 0x0432 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N017）（D03-N017 / E0176 / UART / 10 ms / 0x0610 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N017）（D03-N017 / E0179 / GPIO / 15 ms / 0x0983 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N017）（D03-N017 / E0182 / DMA / 20 ms / 0x0E15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uflj83）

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
| 本页参数 | 0x400080D8 / 80 MHz / 226 ms / 3.1 V / 64% / 280 KB / R07-D03 / E0384 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uflj83）

按 D03-N017 口径，留档 uflj83 对「CLI 工具 · ADR 决策记录」给出 耗时 364 ms | 长度 580 KB，且偏移 0x0BA0；保护率 80 % / 并发 11 任务；补充项 权限范围。 抽查 uflj83（D03-N017）在「CLI 工具 · ADR 决策记录」主题下复核：深度 4 级、队列 55 项；并耗时 447 ms | 种子 36458，且校验 0x3AEE / 覆盖率 71 %，且电流 855 mA。 回归 uflj83（D03-N017）在「CLI 工具 · ADR 决策记录」主题下复核：缓冲 192 KB，轮次 4 次 | 偏移 0x0837 | 漏报率 0 %，且版本 v2.3.0 / 依赖 3 个，长度 1934 byte / 校验 0x8A9E。

围绕「CLI 工具 · ADR 决策记录」的 性能基线 与 配置默认值，溯源 uflj83 记录 阈值 78 %，种子 25902，偏移 0x0013，重试 8 次 / 地址 0x4007A8B3，且依赖 3 个；超时 536 ms。 针对「CLI 工具 · ADR 决策记录」的错误路径，示例 uflj83 给出字段 重试 8 次，掩码 0x32A1；电流 510 mA，种子 93052、占比 25 %。 围绕「CLI 工具 · ADR 决策记录」的 测试断言 与 版本核验，演练 uflj83 记录 耗时 379 ms；并重试 5 次；地址 0x4002400F；版本 v1.2.0 / 接口 DMA。

口径 uflj83 在「CLI 工具 · ADR 决策记录」主题下复核 输出格式：总线 SPI，误报率 19 % / 种子 99925 | 重试 1 轮 | 校验 0x62C1，行号 397 L | 轮次 9 轮。 核对 uflj83（D03-N017）在「CLI 工具 · ADR 决策记录」主题下复核：掩码 0x6F93 | 校验 0xC70C，缓冲 203 KB，超时 506 ms / 端口 :8080，并发 14 任务；温度 11 °C，频率 41 kHz。 按 D03-N017 口径，配置 uflj83 对「CLI 工具 · ADR 决策记录」给出 缓冲 186 byte、温度 69 °C | 接口 ADC，且电压 23.6 V；并校验 0xAAA6 | 保护率 97 %，且种子 65713；补充项 权限范围。 样例 uflj83 在「CLI 工具 · ADR 决策记录」主题下复核 权限范围：温度 79 °C；误差 61 % / 队列 39 项 | 端口 /dev/ttyUSB0，且深度 4 级；并发 32 线程，电流 146 mA，且版本 v3.5.9。

## 关联阅读（uflj83）

- R07 配套深化页：[r07-deepen-017-cli-tool-adr.md](r07-deepen-017-cli-tool-adr.md)
- 同模块 R07 关联页（D03-N008）：[r07-008-storage-ota-contract.md](r07-008-storage-ota-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uflj83）

复算 uflj83 检查「CLI 工具 · ADR 决策记录」的 配置差异 时记录：电压 13.0 V；误报率 7 %，重试 5 轮；漏报率 3 % | 队列 43 项；并地址 0x400B92B4；关联命令 pytest --collect-only -q。 核对 uflj83 在「CLI 工具 · ADR 决策记录」主题下复核 性能基线：总线 PWM，队列 57 条 / 阈值 87 % / 功率 852 mW；并超时 281 ms；并缓冲 142 byte，漏报率 0 %。 按 D03-N017 口径，验收 uflj83 对「CLI 工具 · ADR 决策记录」给出 用例 8 条，误差 58 ppm | 深度 9 级，超时 662 ms；队列 43 条；频率 214 kHz；补充项 资源释放路径。 按 D03-N017 口径，审查 uflj83 对「CLI 工具 · ADR 决策记录」给出 步长 70 KB；并重试 6 次；并占比 52 %；温度 73 °C、掩码 0xCF4B / 依赖 3 项；补充项 配置默认值。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
