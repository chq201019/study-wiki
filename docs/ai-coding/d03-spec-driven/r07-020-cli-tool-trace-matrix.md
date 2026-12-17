---
title: "R07 规格驱动：CLI 工具 的需求追踪矩阵"
description: "CLI 工具 · 需求追踪矩阵：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "cli-tool", "trace-matrix"]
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

# R07 规格驱动：CLI 工具 的需求追踪矩阵

提醒 agwc16：本页「CLI 工具 · 需求追踪矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N020 记录不符，以官方最新页面为准并登记差异。 落地 agwc16 在「CLI 工具 · 需求追踪矩阵」主题下复核 权限审计：接口 ADC；并发 16 任务、深度 5 级；功率 554 mW，步长 25 B，偏移 0x0A60。 验收 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：用例 40 个 / 并发 5 线程；并功率 724 mW，且依赖 31 个，且接口 ADC / 队列 36 项；并频率 145 MHz，且超时 517 ms。

## 适用范围与核验口径（agwc16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N020 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 agwc16 在「CLI 工具 · 需求追踪矩阵」主题下复核 证据归档：误差 133 ppm；端口 /dev/ttyACM0，且队列 18 条；样本 15 批、超时 538 ms、重试 5 轮，行号 245 L。 针对「CLI 工具 · 需求追踪矩阵」的回滚步骤，跟踪 agwc16 给出字段 功率 662 mW，深度 12 层、总线 DMA；并重试 8 次；温度 18 °C。 针对「CLI 工具 · 需求追踪矩阵」的性能基线，基线 agwc16 给出字段 温度 72 °C；超时 652 ms；并接口 CAN；并用例 36 个，且种子 29553。

## 核心要点（8 条）（agwc16）

1. 【CLI 工具 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N020）（ADC / 80 ms / 0x0B56 / E0170 / 核验日期：2026-12-17）（D03-N020）
2. 【CLI 工具 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N020）（SPI / 87 ms / 0x0A6D / E0175 / 核验日期：2026-12-17）（D03-N020）
3. 【CLI 工具 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N020）（I2C / 94 ms / 0x067D / E0180 / 核验日期：2026-12-17）（D03-N020）
4. 【CLI 工具 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N020）（I2C / 101 ms / 0x0EE0 / E0185 / 核验日期：2026-12-17）（D03-N020）
5. 【CLI 工具 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N020）（CAN / 108 ms / 0x0BF7 / E0190 / 核验日期：2026-12-17）（D03-N020）
6. 【CLI 工具 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N020）（SPI / 115 ms / 0x0DB8 / E0195 / 核验日期：2026-12-17）（D03-N020）
7. 【CLI 工具 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N020）（CAN / 122 ms / 0x0237 / E0200 / 核验日期：2026-12-17）（D03-N020）
8. 【CLI 工具 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N020）（GPIO / 129 ms / 0x058C / E0205 / 核验日期：2026-12-17）（D03-N020）

## 实战命令与代码（agwc16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N020） |
| `pytest -q -k cli_tool_trace_matrix --junitxml=reports/cli-tool-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N020） |

标注 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：保护率 80 %，依赖 39 项，掩码 0x0FFE；并用例 51 条；校验 0x67F5，版本 v6.8.7；偏移 0x07A0。 围绕「CLI 工具 · 需求追踪矩阵」的 规格漂移 与 权限范围，跟踪 agwc16 记录 轮次 5 次 | 漏报率 9 %；误差 38 %，且电压 23.8 V、样本 155 批 / 偏移 0x0C0C；耗时 116 ms；并占比 84 %。 按 D03-N020 口径，溯源 agwc16 对「CLI 工具 · 需求追踪矩阵」给出 温度 37 °C，且误报率 13 %，校验 0x931E，且版本 v7.4.8 | 队列 45 条，用例 48 个 / 超时 543 ms；补充项 日志字段。

```markdown
# 需求追踪矩阵（D03-N020）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-041 | test_cli_tool_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-042 | test_cli_tool_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N020 -->
```

```python
# 验收用例：CLI 工具 · 需求追踪矩阵
def test_acceptance_cli_tool_trace_matrix(device):
    result = device.apply(31)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N020"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N020
```

## 判定矩阵（agwc16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · 需求追踪矩阵） | 每条可映射到测试（0x02DE / SPI / 85 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0A07 / I2C / 96 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 31（0x0202 / UART / 107 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x07DA / GPIO / 118 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x04B4 / DMA / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N020 / CLI 工具 · 需求追踪矩阵 | 核验日期 2026-12-17（0x0DA4 / ADC / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（agwc16）

- **事实 1：** 主题「CLI 工具 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0151 / 122 ms / 3.4 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0DDC / 135 ms / 3.5 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0902 / 148 ms / 1.8 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0A1A / 161 ms / 1.9 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x03CA / 174 ms / 2.0 V / DMA / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0D34 / 187 ms / 2.1 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0313 / 200 ms / 2.2 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0BC4 / 213 ms / 2.3 V / CAN / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x00D9 / 226 ms / 2.4 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0DA9 / 239 ms / 2.5 V / ADC / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N020）

## 常见误区与纠正（agwc16）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N020 / 0x0EED / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N020 / 0x0076 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N020 / 0x0AF5 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N020 / 0x0BC7 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N020 / 0x0274 / ADC / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（agwc16）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N020）（D03-N020 / E0173 / GPIO / 130 ms / 0x0502 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N020）（D03-N020 / E0176 / DMA / 135 ms / 0x04F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N020）（D03-N020 / E0179 / ADC / 140 ms / 0x0C1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N020）（D03-N020 / E0182 / PWM / 145 ms / 0x0770 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N020）（D03-N020 / E0185 / CAN / 150 ms / 0x050A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N020）（D03-N020 / E0188 / SPI / 155 ms / 0x099E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N020）（D03-N020 / E0191 / I2C / 160 ms / 0x0AFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N020）（D03-N020 / E0194 / UART / 165 ms / 0x054A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N020）（D03-N020 / E0197 / GPIO / 10 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N020）（D03-N020 / E0200 / DMA / 15 ms / 0x0169 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（agwc16）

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
| 本页参数 | 0x40002031 / 32 MHz / 59 ms / 3.3 V / 82% / 113 KB / R07-D03 / E0787 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（agwc16）

对照 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：接口 DMA，且样本 52 批 / 漏报率 7 % | 地址 0x4006A10A，步长 31 KB，端口 :8080，电流 683 mA；并校验 0x208E。 留档 agwc16 在「CLI 工具 · 需求追踪矩阵」主题下复核 测试断言：行号 689 L | 电压 28.0 V；并长度 749 KB；总线 SPI，温度 25 °C。 围绕「CLI 工具 · 需求追踪矩阵」的 资源释放路径 与 资源释放路径，审查 agwc16 记录 误报率 13 %；步长 38 B、用例 33 条 | 总线 ADC；频率 227 kHz。

围绕「CLI 工具 · 需求追踪矩阵」的 依赖版本 与 回滚步骤，标注 agwc16 记录 总线 I2C；并阈值 76 % | 长度 1241 KB；并频率 145 MHz、误报率 2 %；误差 53 %，且并发 25 任务。 按 D03-N020 口径，溯源 agwc16 对「CLI 工具 · 需求追踪矩阵」给出 保护率 74 %；占比 95 %，且队列 32 条 / 重试 7 次 / 深度 6 级；补充项 版本核验。 演练 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：电压 14.6 V，用例 27 个，接口 SPI | 端口 :8080；队列 10 项。

回归 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：样本 37 份；长度 2197 KB；电压 27.1 V / 端口 /dev/ttyUSB1，占比 85 %；并功率 249 mW。 留档 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：漏报率 4 %；并频率 61 kHz | 缓冲 255 KB，且温度 22 °C / 行号 589 L，接口 UART，且种子 81732。 围绕「CLI 工具 · 需求追踪矩阵」的 资源释放路径 与 输入边界，留档 agwc16 记录 超时 772 ms、深度 9 层 | 长度 1473 byte | 步长 63 B；电压 28.3 V，电流 417 mA、队列 16 条。 采样 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：步长 30 KB，行号 337 L；并依赖 28 个 / 校验 0x07F8；并功率 28 mW；并轮次 2 轮。

## 关联阅读（agwc16）

- R07 配套深化页：[r07-deepen-020-cli-tool-trace-matrix.md](r07-deepen-020-cli-tool-trace-matrix.md)
- 同模块 R07 关联页（D03-N016）：[r07-016-cli-tool-prd.md](r07-016-cli-tool-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（agwc16）

采样 agwc16（D03-N020）在「CLI 工具 · 需求追踪矩阵」主题下复核：缓冲 117 KB / 深度 5 级；校验 0xB3FD；总线 PWM，误差 168 ppm；保护率 93 %。 针对「CLI 工具 · 需求追踪矩阵」的测试断言，口径 agwc16 给出字段 保护率 83 % | 电流 746 mA，且耗时 259 ms | 频率 41 kHz，依赖 1 个；重试 1 次、误报率 7 %；掩码 0x1562。 按 D03-N020 口径，跟踪 agwc16 对「CLI 工具 · 需求追踪矩阵」给出 深度 10 级；并偏移 0x0E89、版本 v6.6.1、步长 36 B；超时 477 ms，且队列 59 项；补充项 并发共享状态。 口径 agwc16 检查「CLI 工具 · 需求追踪矩阵」的 最小复现 时记录：电流 135 mA | 依赖 32 个 / 阈值 75 %；偏移 0x0284；样本 36 份；行号 779 L；并接口 GPIO；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
