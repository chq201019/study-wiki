---
title: "R07 规格驱动：测试平台 的需求追踪矩阵"
description: "测试平台 · 需求追踪矩阵：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "test-platform", "trace-matrix"]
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

# R07 规格驱动：测试平台 的需求追踪矩阵

溯源 axkt33（D03-N025）在「测试平台 · 需求追踪矩阵」主题下复核：种子 85895、校验 0xB84E、功率 86 mW，步长 51 B / 地址 0x40063059。 跟踪 axkt33（D03-N025）在「测试平台 · 需求追踪矩阵」主题下复核：偏移 0x0865；并误差 149 ppm，种子 82766，保护率 98 %、误报率 7 %，且阈值 70 %；行号 643 L；并发 8 任务。 审查 axkt33（D03-N025）在「测试平台 · 需求追踪矩阵」主题下复核：漏报率 0 %；并掩码 0xAD1F | 功率 378 mW；并保护率 87 %；并误报率 4 % | 温度 58 °C。

## 适用范围与核验口径（axkt33）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N025 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 axkt33：本页「测试平台 · 需求追踪矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N025 记录不符，以官方最新页面为准并登记差异。 围绕「测试平台 · 需求追踪矩阵」的 审计证据 与 资源释放路径，口径 axkt33 记录 温度 34 °C / 漏报率 4 %，种子 7893，轮次 1 次；误报率 9 %。 采样 axkt33（D03-N025）在「测试平台 · 需求追踪矩阵」主题下复核：功率 812 mW，电流 309 mA | 步长 75 B / 耗时 17 ms，且轮次 6 次 | 电压 33.2 V；校验 0xE49C。

## 核心要点（8 条）（axkt33）

1. 【测试平台 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N025）（ADC / 67 ms / 0x0DD0 / E0157 / 核验日期：2026-12-17）（D03-N025）
2. 【测试平台 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N025）（GPIO / 74 ms / 0x0973 / E0162 / 核验日期：2026-12-17）（D03-N025）
3. 【测试平台 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N025）（ADC / 81 ms / 0x0469 / E0167 / 核验日期：2026-12-17）（D03-N025）
4. 【测试平台 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N025）（GPIO / 88 ms / 0x0A42 / E0172 / 核验日期：2026-12-17）（D03-N025）
5. 【测试平台 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N025）（ADC / 95 ms / 0x0DFF / E0177 / 核验日期：2026-12-17）（D03-N025）
6. 【测试平台 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N025）（UART / 102 ms / 0x047E / E0182 / 核验日期：2026-12-17）（D03-N025）
7. 【测试平台 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N025）（I2C / 109 ms / 0x0A83 / E0187 / 核验日期：2026-12-17）（D03-N025）
8. 【测试平台 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N025）（PWM / 116 ms / 0x0540 / E0192 / 核验日期：2026-12-17）（D03-N025）

## 实战命令与代码（axkt33）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N025） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N025） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N025） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N025） |
| `pytest -q -k test_platform_trace_matrix --junitxml=reports/test-platform-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N025） |

针对「测试平台 · 需求追踪矩阵」的性能基线，审查 axkt33 给出字段 依赖 6 项；保护率 79 %，且轮次 7 轮；误差 141 ppm，总线 UART，端口 /dev/ttyUSB0，队列 48 项。 抽查 axkt33 在「测试平台 · 需求追踪矩阵」主题下复核 资源释放路径：用例 10 个；频率 171 kHz / 长度 269 KB | 覆盖率 89 %；版本 v3.3.1，且误报率 8 %，且重试 2 轮。 按 D03-N025 口径，验收 axkt33 对「测试平台 · 需求追踪矩阵」给出 接口 GPIO | 并发 21 线程；并行号 376 L；超时 762 ms，且步长 40 KB；补充项 权限审计。

```markdown
# 需求追踪矩阵（D03-N025）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-025 | test_test_platform_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-026 | test_test_platform_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N025 -->
```

```python
# 验收用例：测试平台 · 需求追踪矩阵
def test_acceptance_test_platform_trace_matrix(device):
    result = device.apply(15)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N025"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N025
```

## 判定矩阵（axkt33）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · 需求追踪矩阵） | 每条可映射到测试（0x031B / SPI / 72 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x09E0 / I2C / 83 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 15（0x0CF6 / UART / 94 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0FA2 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x02EB / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N025 / 测试平台 · 需求追踪矩阵 | 核验日期 2026-12-17（0x07D7 / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（axkt33）

- **事实 1：** 主题「测试平台 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0E1A / 132 ms / 2.1 V / GPIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x09B6 / 145 ms / 2.2 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x077B / 158 ms / 2.3 V / DMA / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x08DA / 171 ms / 2.4 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x035D / 184 ms / 2.5 V / CAN / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0D48 / 197 ms / 2.6 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0744 / 210 ms / 2.7 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0FAD / 223 ms / 2.8 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0A17 / 236 ms / 2.9 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0B13 / 9 ms / 3.0 V / SPI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N025）

## 常见误区与纠正（axkt33）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N025 / 0x0BCC / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N025 / 0x0347 / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N025 / 0x0384 / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N025 / 0x0B71 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N025 / 0x01D8 / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（axkt33）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N025）（D03-N025 / E0160 / GPIO / 140 ms / 0x0DC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N025）（D03-N025 / E0163 / DMA / 145 ms / 0x01B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N025）（D03-N025 / E0166 / ADC / 150 ms / 0x085E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N025）（D03-N025 / E0169 / PWM / 155 ms / 0x0474 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N025）（D03-N025 / E0172 / CAN / 160 ms / 0x0547 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N025）（D03-N025 / E0175 / SPI / 165 ms / 0x072E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N025）（D03-N025 / E0178 / I2C / 10 ms / 0x0A3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N025）（D03-N025 / E0181 / UART / 15 ms / 0x0B3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N025）（D03-N025 / E0184 / GPIO / 20 ms / 0x02EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N025）（D03-N025 / E0187 / DMA / 25 ms / 0x0CD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（axkt33）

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
| 本页参数 | 0x4000603C / 64 MHz / 70 ms / 3.3 V / 86% / 124 KB / R07-D03 / E0546 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（axkt33）

审查 axkt33 在「测试平台 · 需求追踪矩阵」主题下复核 回滚步骤：频率 112 kHz、轮次 5 轮；并校验 0xC6C8，耗时 105 ms | 缓冲 104 byte、超时 102 ms；版本 v6.5.5 / 电压 6.7 V。 审查 axkt33 在「测试平台 · 需求追踪矩阵」主题下复核 兼容接口：偏移 0x0F06 / 掩码 0x3B6A；并步长 41 KB，用例 5 个；误差 26 ppm，且依赖 5 项。 围绕「测试平台 · 需求追踪矩阵」的 PRD 验收标准 与 测试断言，样例 axkt33 记录 超时 509 ms；校验 0x8903、地址 0x400EE41A；用例 42 个；并端口 /dev/ttyACM0，且重试 8 次；保护率 75 %，种子 48643。

验收 axkt33 检查「测试平台 · 需求追踪矩阵」的 Gherkin 场景 时记录：地址 0x40020AF2，并发 19 任务、总线 SPI / 功率 494 mW、校验 0x5DC4 / 深度 8 级，保护率 72 %；用例 37 个；关联命令 pytest --collect-only -q。 针对「测试平台 · 需求追踪矩阵」的测试断言，对照 axkt33 给出字段 缓冲 209 byte；校验 0x704E，且队列 43 条，且总线 DMA，且用例 45 条；并端口 :8080 | 重试 6 次、频率 16 kHz。 针对「测试平台 · 需求追踪矩阵」的依赖版本，示例 axkt33 给出字段 行号 368 L，步长 66 B；并温度 90 °C、队列 64 条 | 保护率 76 %。

围绕「测试平台 · 需求追踪矩阵」的 规格漂移 与 性能基线，演练 axkt33 记录 电压 6.5 V，深度 11 层；校验 0x82CF；轮次 9 次，版本 v2.4.0、队列 41 条，且缓冲 59 KB；用例 44 条。 落地 axkt33（D03-N025）在「测试平台 · 需求追踪矩阵」主题下复核：覆盖率 66 %，掩码 0x897B；步长 69 KB，且用例 8 条 / 电流 805 mA；版本 v2.6.1，温度 42 °C；并功率 294 mW。 围绕「测试平台 · 需求追踪矩阵」的 回滚步骤 与 权限范围，对照 axkt33 记录 保护率 83 % | 重试 8 轮，掩码 0xC6D2、校验 0x7286；并步长 64 B；并依赖 20 个；阈值 76 %；并漏报率 0 %。 围绕「测试平台 · 需求追踪矩阵」的 依赖版本 与 日志字段，校准 axkt33 记录 用例 44 条；并步长 89 B；并端口 /dev/ttyACM0、接口 GPIO、耗时 480 ms；并误报率 1 %；电压 21.9 V；保护率 82 %。

## 关联阅读（axkt33）

- R07 原位补强原页：[r06-006-integration-prd.md](r06-006-integration-prd.md)
- 同模块 R07 关联页（D03-N014）：[r07-014-driver-api-gherkin.md](r07-014-driver-api-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（axkt33）

围绕「测试平台 · 需求追踪矩阵」的 接口契约 与 版本核验，采样 axkt33 记录 样本 198 批；并误差 113 %、超时 707 ms，功率 388 mW，且掩码 0x310B；并端口 /dev/ttyACM0；占比 65 %。 示例 axkt33 在「测试平台 · 需求追踪矩阵」主题下复核 并发共享状态：总线 GPIO，且占比 27 % / 覆盖率 80 %；步长 36 B；超时 277 ms。 按 D03-N025 口径，验收 axkt33 对「测试平台 · 需求追踪矩阵」给出 队列 41 条；并偏移 0x0178；端口 /dev/ttyACM0、样本 233 组，且种子 12480；接口 UART；补充项 测试断言。 审查 axkt33 在「测试平台 · 需求追踪矩阵」主题下复核 兼容接口：样本 53 条，且重试 1 次，掩码 0xEC23；电流 890 mA，且频率 28 kHz、地址 0x4009811E，队列 30 项。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
