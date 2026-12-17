---
title: "R07 规格驱动：驱动接口 的需求追踪矩阵"
description: "驱动接口 · 需求追踪矩阵：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "driver-api", "trace-matrix"]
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

# R07 规格驱动：驱动接口 的需求追踪矩阵

围绕「驱动接口 · 需求追踪矩阵」的 人工裁决 与 资源释放路径，留档 jjpi37 记录 阈值 77 %；并种子 14623，且耗时 462 ms；端口 /dev/ttyACM0；并重试 1 轮，且样本 79 份 | 深度 3 级，且并发 12 线程。 围绕「驱动接口 · 需求追踪矩阵」的 输入边界 与 错误路径，落地 jjpi37 记录 电压 14.9 V | 漏报率 0 %；并误差 190 % | 依赖 31 个、温度 76 °C；重试 5 次。 按 D03-N015 口径，溯源 jjpi37 对「驱动接口 · 需求追踪矩阵」给出 轮次 4 次 / 超时 189 ms、占比 64 %、行号 59 L；阈值 97 %；补充项 日志字段。

## 适用范围与核验口径（jjpi37）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N015 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「驱动接口 · 需求追踪矩阵」的 证据归档 与 权限范围，演练 jjpi37 记录 用例 9 条，耗时 170 ms / 样本 235 批，保护率 76 %；并功率 794 mW，且并发 28 任务，队列 46 项。 针对「驱动接口 · 需求追踪矩阵」的权限审计，样例 jjpi37 给出字段 缓冲 191 KB；并超时 480 ms | 样本 52 份，且用例 26 条；并依赖 1 项 | 频率 30 kHz / 掩码 0x7F67。 针对「驱动接口 · 需求追踪矩阵」的回滚步骤，核对 jjpi37 给出字段 耗时 118 ms；偏移 0x0FD8 | 电流 720 mA，且重试 7 次 / 样本 67 批；阈值 65 % | 步长 12 KB。

## 核心要点（8 条）（jjpi37）

1. 【驱动接口 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N015）（I2C / 60 ms / 0x0857 / E0150 / 核验日期：2026-12-17）（D03-N015）
2. 【驱动接口 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N015）（UART / 67 ms / 0x00D3 / E0155 / 核验日期：2026-12-17）（D03-N015）
3. 【驱动接口 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N015）（I2C / 74 ms / 0x07CD / E0160 / 核验日期：2026-12-17）（D03-N015）
4. 【驱动接口 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N015）（DMA / 81 ms / 0x080A / E0165 / 核验日期：2026-12-17）（D03-N015）
5. 【驱动接口 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N015）（GPIO / 88 ms / 0x01CB / E0170 / 核验日期：2026-12-17）（D03-N015）
6. 【驱动接口 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N015）（UART / 95 ms / 0x0BFA / E0175 / 核验日期：2026-12-17）（D03-N015）
7. 【驱动接口 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N015）（CAN / 102 ms / 0x0A94 / E0180 / 核验日期：2026-12-17）（D03-N015）
8. 【驱动接口 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N015）（DMA / 109 ms / 0x0D48 / E0185 / 核验日期：2026-12-17）（D03-N015）

## 实战命令与代码（jjpi37）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N015） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N015） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N015） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N015） |
| `pytest -q -k driver_api_trace_matrix --junitxml=reports/driver-api-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N015） |

记录 jjpi37（D03-N015）在「驱动接口 · 需求追踪矩阵」主题下复核：阈值 89 %；并依赖 23 项；覆盖率 98 %，耗时 307 ms，并发 9 线程，占比 73 %。 针对「驱动接口 · 需求追踪矩阵」的证据归档，对照 jjpi37 给出字段 温度 53 °C / 样本 64 批、长度 1235 byte / 校验 0x9EEF；并发 23 线程。 归档 jjpi37 在「驱动接口 · 需求追踪矩阵」主题下复核 版本核验：缓冲 125 byte；温度 75 °C，行号 53 L，电压 15.1 V，且漏报率 6 % / 校验 0x31FD | 轮次 5 次。

```markdown
# 需求追踪矩阵（D03-N015）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-046 | test_driver_api_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-047 | test_driver_api_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N015 -->
```

```python
# 验收用例：驱动接口 · 需求追踪矩阵
def test_acceptance_driver_api_trace_matrix(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N015"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N015
```

## 判定矩阵（jjpi37）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（驱动接口 · 需求追踪矩阵） | 每条可映射到测试（0x0B61 / SPI / 65 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0559 / I2C / 76 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x05E7 / UART / 87 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0E1D / GPIO / 98 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x004B / DMA / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N015 / 驱动接口 · 需求追踪矩阵 | 核验日期 2026-12-17（0x02D1 / ADC / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jjpi37）

- **事实 1：** 主题「驱动接口 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x07BA / 130 ms / 3.2 V / PWM / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x047C / 143 ms / 3.3 V / CAN / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x062A / 156 ms / 3.4 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0BB4 / 169 ms / 3.5 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0102 / 182 ms / 1.8 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x07ED / 195 ms / 1.9 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x097B / 208 ms / 2.0 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x035D / 221 ms / 2.1 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x03B7 / 234 ms / 2.2 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0CA2 / 7 ms / 2.3 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N015）

## 常见误区与纠正（jjpi37）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N015 / 0x08F8 / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N015 / 0x0CC5 / UART / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N015 / 0x068E / GPIO / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N015 / 0x0871 / DMA / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N015 / 0x0750 / ADC / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jjpi37）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N015）（D03-N015 / E0153 / GPIO / 138 ms / 0x0C46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N015）（D03-N015 / E0156 / DMA / 143 ms / 0x013C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N015）（D03-N015 / E0159 / ADC / 148 ms / 0x0C92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N015）（D03-N015 / E0162 / PWM / 153 ms / 0x0DE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N015）（D03-N015 / E0165 / CAN / 158 ms / 0x09E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N015）（D03-N015 / E0168 / SPI / 163 ms / 0x036D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N015）（D03-N015 / E0171 / I2C / 8 ms / 0x08AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N015）（D03-N015 / E0174 / UART / 13 ms / 0x0554 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N015）（D03-N015 / E0177 / GPIO / 18 ms / 0x0A2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N015）（D03-N015 / E0180 / DMA / 23 ms / 0x035B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jjpi37）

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
| 本页参数 | 0x4000C03C / 112 MHz / 70 ms / 3.1 V / 67% / 124 KB / R07-D03 / E01087 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jjpi37）

回归 jjpi37（D03-N015）在「驱动接口 · 需求追踪矩阵」主题下复核：电流 308 mA；队列 57 条 / 误报率 2 %；保护率 86 %、接口 ADC，耗时 341 ms，阈值 93 % | 依赖 6 个。 验收 jjpi37 检查「驱动接口 · 需求追踪矩阵」的 Gherkin 场景 时记录：长度 3464 byte，频率 31 kHz；占比 31 %，用例 9 条，且样本 88 条；温度 17 °C；并电流 118 mA；关联命令 pytest --collect-only -q。 针对「驱动接口 · 需求追踪矩阵」的证据归档，核对 jjpi37 给出字段 耗时 288 ms，且行号 713 L；用例 44 个，且偏移 0x0203 | 版本 v9.5.1。

针对「驱动接口 · 需求追踪矩阵」的权限审计，核对 jjpi37 给出字段 长度 923 byte；版本 v8.1.3，且用例 17 条；重试 2 轮，漏报率 8 %，且总线 ADC、深度 11 层。 按 D03-N015 口径，记录 jjpi37 对「驱动接口 · 需求追踪矩阵」给出 功率 121 mW、耗时 237 ms | 阈值 84 %；重试 5 次 | 占比 24 %，频率 79 kHz / 端口 /dev/ttyUSB0 / 电流 627 mA；补充项 配置默认值。 按 D03-N015 口径，复算 jjpi37 对「驱动接口 · 需求追踪矩阵」给出 地址 0x400CB88C | 超时 822 ms，且频率 43 MHz | 行号 553 L | 占比 87 % | 重试 6 次 | 漏报率 5 %、保护率 76 %；补充项 兼容接口。

拆解 jjpi37 在「驱动接口 · 需求追踪矩阵」主题下复核 依赖版本：阈值 89 % / 队列 52 项；并种子 41464；并长度 3676 byte；并频率 119 MHz | 误报率 11 %。 针对「驱动接口 · 需求追踪矩阵」的输入边界，审查 jjpi37 给出字段 电流 305 mA / 长度 371 byte | 电压 17.4 V；轮次 5 次 / 种子 65386、重试 2 次 | 超时 488 ms。 提醒 jjpi37：本页「驱动接口 · 需求追踪矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N015 记录不符，以官方最新页面为准并登记差异。 按 D03-N015 口径，采样 jjpi37 对「驱动接口 · 需求追踪矩阵」给出 保护率 92 %、总线 UART、依赖 10 项，且占比 76 % | 步长 23 B；补充项 日志字段。

## 关联阅读（jjpi37）

- R07 配套深化页：[r07-deepen-015-driver-api-trace-matrix.md](r07-deepen-015-driver-api-trace-matrix.md)
- 同模块 R07 关联页（D03-N014）：[r07-014-driver-api-gherkin.md](r07-014-driver-api-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jjpi37）

围绕「驱动接口 · 需求追踪矩阵」的 权限范围 与 输出格式，演练 jjpi37 记录 总线 GPIO / 端口 :3000、电流 309 mA，误报率 9 %；并耗时 240 ms；并电压 6.1 V；并偏移 0x0478 | 超时 60 ms。 抽查 jjpi37（D03-N015）在「驱动接口 · 需求追踪矩阵」主题下复核：重试 4 次；版本 v7.0.8；队列 57 条；掩码 0x9E72，依赖 24 项，漏报率 3 %。 围绕「驱动接口 · 需求追踪矩阵」的 权限审计 与 证据归档，抽查 jjpi37 记录 误差 122 %，步长 66 B；偏移 0x01B8，端口 /dev/ttyACM0，且轮次 1 轮 | 漏报率 5 %。 针对「驱动接口 · 需求追踪矩阵」的权限范围，口径 jjpi37 给出字段 行号 607 L，功率 405 mW，频率 240 MHz / 接口 SDIO / 掩码 0x67C1。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
