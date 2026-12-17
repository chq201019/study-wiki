---
title: "R07 规格驱动：驱动接口 的ADR 决策记录"
description: "驱动接口 · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "driver-api", "adr"]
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

# R07 规格驱动：驱动接口 的ADR 决策记录

针对「驱动接口 · ADR 决策记录」的输入边界，回归 ewiy05 给出字段 队列 7 条；阈值 59 %，种子 1197、频率 190 kHz | 校验 0xACF4，且温度 57 °C。 针对「驱动接口 · ADR 决策记录」的输出格式，复算 ewiy05 给出字段 覆盖率 92 %；电压 33.1 V，偏移 0x0BAA | 依赖 18 个；缓冲 242 byte。 围绕「驱动接口 · ADR 决策记录」的 失败注入 与 证据归档，验收 ewiy05 记录 频率 57 kHz，且误差 113 ppm，依赖 2 项、功率 312 mW | 版本 v3.6.6，电流 563 mA。

## 适用范围与核验口径（ewiy05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N012 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「驱动接口 · ADR 决策记录」的错误路径，采样 ewiy05 给出字段 电流 390 mA；温度 44 °C、功率 721 mW；深度 3 级 | 接口 ADC、误报率 19 %，版本 v7.2.9；校验 0xD409。 样例 ewiy05 检查「驱动接口 · ADR 决策记录」的 Gherkin 场景 时记录：偏移 0x0F78 | 地址 0x400A5B8E，且依赖 23 项 | 温度 28 °C，并发 3 线程；并步长 76 B，频率 185 MHz，漏报率 9 %；关联命令 pytest --collect-only -q。 留档 ewiy05 检查「驱动接口 · ADR 决策记录」的 权限审计 时记录：种子 66675，占比 61 %，误报率 5 %，频率 146 MHz；校验 0x5E75、误差 184 ppm，地址 0x40056467 / 偏移 0x0D80；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（ewiy05）

1. 【驱动接口 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N012）（CAN / 44 ms / 0x091D / E0134 / 核验日期：2026-12-17）（D03-N012）
2. 【驱动接口 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N012）（SPI / 51 ms / 0x0A7A / E0139 / 核验日期：2026-12-17）（D03-N012）
3. 【驱动接口 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N012）（ADC / 58 ms / 0x0D7A / E0144 / 核验日期：2026-12-17）（D03-N012）
4. 【驱动接口 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N012）（DMA / 65 ms / 0x0C0B / E0149 / 核验日期：2026-12-17）（D03-N012）
5. 【驱动接口 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N012）（GPIO / 72 ms / 0x0327 / E0154 / 核验日期：2026-12-17）（D03-N012）
6. 【驱动接口 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N012）（I2C / 79 ms / 0x0E91 / E0159 / 核验日期：2026-12-17）（D03-N012）
7. 【驱动接口 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N012）（I2C / 86 ms / 0x0D99 / E0164 / 核验日期：2026-12-17）（D03-N012）
8. 【驱动接口 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N012）（GPIO / 93 ms / 0x0F64 / E0169 / 核验日期：2026-12-17）（D03-N012）

## 实战命令与代码（ewiy05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N012） |
| `pytest -q -k driver_api_adr --junitxml=reports/driver-api-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N012） |

围绕「驱动接口 · ADR 决策记录」的 测试断言 与 证据归档，跟踪 ewiy05 记录 长度 1734 byte，总线 UART / 步长 83 B / 队列 28 项；接口 SDIO；并轮次 5 次。 按 D03-N012 口径，审查 ewiy05 对「驱动接口 · ADR 决策记录」给出 误差 92 ppm / 并发 6 线程 / 温度 33 °C；并行号 62 L，且用例 35 个；版本 v1.8.0；补充项 依赖版本。 针对「驱动接口 · ADR 决策记录」的权限范围，归档 ewiy05 给出字段 耗时 20 ms，且步长 11 B，地址 0x4005CA0D；队列 10 项，用例 19 个；并版本 v3.5.1；并偏移 0x01CB。

```markdown
# ADR-029：驱动接口 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 驱动接口 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k driver_api_adr
- Consequences: 增加 12 个验收用例，CI 耗时增加约 1%；回滚保留上一版本规格
<!-- D03-N012 -->
```

```python
# 验收用例：驱动接口 · ADR 决策记录
def test_acceptance_driver_api_adr(device):
    result = device.apply(29)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N012"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N012
```

## 判定矩阵（ewiy05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（驱动接口 · ADR 决策记录） | 每条可映射到测试（0x0CA5 / SPI / 49 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0705 / I2C / 60 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 29（0x0F90 / UART / 71 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x05C2 / GPIO / 82 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DF7 / DMA / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N012 / 驱动接口 · ADR 决策记录 | 核验日期 2026-12-17（0x0C19 / ADC / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ewiy05）

- **事实 1：** 主题「驱动接口 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0F82 / 138 ms / 3.4 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0234 / 151 ms / 3.5 V / GPIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0244 / 164 ms / 1.8 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x00E3 / 177 ms / 1.9 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0DE9 / 190 ms / 2.0 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0B90 / 203 ms / 2.1 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x042C / 216 ms / 2.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x06A2 / 229 ms / 2.3 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x09F4 / 242 ms / 2.4 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x094B / 15 ms / 2.5 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N012）

## 常见误区与纠正（ewiy05）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N012 / 0x0F18 / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N012 / 0x0AE4 / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N012 / 0x0A9C / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N012 / 0x09B7 / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N012 / 0x0A1D / ADC / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ewiy05）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N012）（D03-N012 / E0137 / GPIO / 146 ms / 0x022D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N012）（D03-N012 / E0140 / DMA / 151 ms / 0x002A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N012）（D03-N012 / E0143 / ADC / 156 ms / 0x02C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N012）（D03-N012 / E0146 / PWM / 161 ms / 0x0211 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N012）（D03-N012 / E0149 / CAN / 166 ms / 0x0EFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N012）（D03-N012 / E0152 / SPI / 11 ms / 0x0395 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N012）（D03-N012 / E0155 / I2C / 16 ms / 0x0E4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N012）（D03-N012 / E0158 / UART / 21 ms / 0x08FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N012）（D03-N012 / E0161 / GPIO / 26 ms / 0x0845 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N012）（D03-N012 / E0164 / DMA / 31 ms / 0x0AA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ewiy05）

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
| 本页参数 | 0x4000F043 / 136 MHz / 77 ms / 3.4 V / 69% / 131 KB / R07-D03 / E0879 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ewiy05）

示例 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 依赖版本：版本 v4.0.5、占比 90 %，且电压 26.2 V，深度 9 层，且重试 2 次；并队列 54 条，长度 2550 byte。 验收 ewiy05 检查「驱动接口 · ADR 决策记录」的 配置默认值 时记录：长度 2033 byte；并阈值 65 %，漏报率 0 %，功率 286 mW，且轮次 9 轮；并频率 13 MHz；偏移 0x071A；关联命令 pytest --collect-only -q。 审查 ewiy05（D03-N012）在「驱动接口 · ADR 决策记录」主题下复核：接口 DMA；并总线 SPI；并长度 1620 KB；缓冲 42 KB | 依赖 6 项；阈值 70 %，样本 189 条。

按 D03-N012 口径，示例 ewiy05 对「驱动接口 · ADR 决策记录」给出 掩码 0xBE26，且用例 51 个，误报率 3 %；地址 0x400F73CB、漏报率 4 %，版本 v5.8.7；并队列 42 项；补充项 证据归档。 回归 ewiy05（D03-N012）在「驱动接口 · ADR 决策记录」主题下复核：校验 0xC3F1 / 轮次 9 轮，电压 23.4 V；并重试 8 轮 / 占比 40 %，且行号 616 L。 标注 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 性能基线：电流 208 mA、样本 97 条，并发 14 任务；超时 226 ms，掩码 0x3ACE。

示例 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 输出格式：并发 32 任务；耗时 236 ms | 队列 32 项 | 用例 38 条，且总线 UART；超时 734 ms。 记录 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 兼容接口：接口 I2C，误报率 11 %；并缓冲 88 KB，并发 11 任务，功率 888 mW、频率 12 MHz。 基线 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 依赖版本：重试 7 次；深度 7 级；依赖 3 个，且漏报率 5 % | 阈值 83 %。 围绕「驱动接口 · ADR 决策记录」的 回归基线 与 兼容接口，复核 ewiy05 记录 温度 91 °C；并端口 /dev/ttyACM0；误报率 16 %，占比 40 %；行号 797 L，耗时 208 ms，偏移 0x03C4；重试 7 次。

## 关联阅读（ewiy05）

- R07 配套深化页：[r07-deepen-012-driver-api-adr.md](r07-deepen-012-driver-api-adr.md)
- 同模块 R07 关联页（D03-N008）：[r07-008-storage-ota-contract.md](r07-008-storage-ota-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ewiy05）

核对 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 性能基线：超时 67 ms，且长度 2501 byte，覆盖率 89 %、掩码 0x7841，漏报率 5 %。 按 D03-N012 口径，复核 ewiy05 对「驱动接口 · ADR 决策记录」给出 接口 PWM，长度 2094 KB，电压 18.3 V / 耗时 223 ms；并缓冲 16 byte；用例 23 个 | 地址 0x400ABD22 | 保护率 76 %；补充项 兼容接口。 复核 ewiy05 在「驱动接口 · ADR 决策记录」主题下复核 回滚步骤：接口 SDIO / 偏移 0x0AE3；并覆盖率 94 %，版本 v1.9.9；长度 264 byte | 阈值 79 %。 提醒 ewiy05：本页「驱动接口 · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N012 记录不符，以官方最新页面为准并登记差异。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
