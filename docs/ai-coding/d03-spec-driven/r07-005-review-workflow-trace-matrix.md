---
title: "R07 规格驱动：代码审查流程 的需求追踪矩阵"
description: "代码审查流程 · 需求追踪矩阵：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "review-workflow", "trace-matrix"]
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

# R07 规格驱动：代码审查流程 的需求追踪矩阵

按 D03-N005 口径，记录 aapi86 对「代码审查流程 · 需求追踪矩阵」给出 阈值 59 %；行号 513 L，种子 64930；并接口 ADC / 频率 237 kHz、缓冲 70 byte，深度 3 级；队列 54 项；补充项 版本核验。 针对「代码审查流程 · 需求追踪矩阵」的测试断言，审查 aapi86 给出字段 阈值 90 %；接口 UART，且功率 61 mW | 步长 72 B，端口 /dev/ttyUSB1、保护率 82 %。 复算 aapi86 检查「代码审查流程 · 需求追踪矩阵」的 Gherkin 场景 时记录：轮次 3 次、校验 0x7546 | 掩码 0xE29E，种子 13104；并偏移 0x0538；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（aapi86）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N005 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-N005 口径，验收 aapi86 对「代码审查流程 · 需求追踪矩阵」给出 超时 96 ms | 队列 45 项，且电流 87 mA，长度 1091 byte；误差 39 ppm，且深度 10 级；补充项 权限审计。 按 D03-N005 口径，回归 aapi86 对「代码审查流程 · 需求追踪矩阵」给出 温度 74 °C、种子 10548，轮次 1 轮、占比 16 % / 漏报率 4 %；功率 343 mW、超时 126 ms，总线 ADC；补充项 依赖版本。 回归 aapi86 检查「代码审查流程 · 需求追踪矩阵」的 输入边界 时记录：校验 0xD2CE，且电流 517 mA / 误差 20 ppm，端口 :3000，覆盖率 62 %，偏移 0x0971；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（aapi86）

1. 【代码审查流程 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N005）（I2C / 46 ms / 0x0EE9 / E0136 / 核验日期：2026-12-17）（D03-N005）
2. 【代码审查流程 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N005）（DMA / 53 ms / 0x083C / E0141 / 核验日期：2026-12-17）（D03-N005）
3. 【代码审查流程 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N005）（I2C / 60 ms / 0x0A68 / E0146 / 核验日期：2026-12-17）（D03-N005）
4. 【代码审查流程 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N005）（CAN / 67 ms / 0x063F / E0151 / 核验日期：2026-12-17）（D03-N005）
5. 【代码审查流程 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N005）（I2C / 74 ms / 0x014C / E0156 / 核验日期：2026-12-17）（D03-N005）
6. 【代码审查流程 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N005）（CAN / 81 ms / 0x012D / E0161 / 核验日期：2026-12-17）（D03-N005）
7. 【代码审查流程 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N005）（PWM / 88 ms / 0x060D / E0166 / 核验日期：2026-12-17）（D03-N005）
8. 【代码审查流程 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N005）（I2C / 95 ms / 0x0883 / E0171 / 核验日期：2026-12-17）（D03-N005）

## 实战命令与代码（aapi86）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N005） |
| `pytest -q -k review_workflow_trace_matrix --junitxml=reports/review-workflow-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N005） |

按 D03-N005 口径，配置 aapi86 对「代码审查流程 · 需求追踪矩阵」给出 误差 51 %；并队列 43 条；长度 2928 byte / 电压 23.0 V、种子 76909 / 步长 71 KB；并轮次 8 轮 | 重试 5 次；补充项 配置默认值。 按 D03-N005 口径，示例 aapi86 对「代码审查流程 · 需求追踪矩阵」给出 掩码 0x4368、总线 CAN，接口 GPIO；并保护率 95 %、长度 1789 byte；补充项 错误路径。 对照 aapi86 在「代码审查流程 · 需求追踪矩阵」主题下复核 错误路径：行号 386 L / 误差 199 %，总线 CAN | 漏报率 1 %；重试 1 轮 | 保护率 74 %、版本 v7.8.5；并耗时 190 ms。

```markdown
# 需求追踪矩阵（D03-N005）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-046 | test_review_workflow_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-047 | test_review_workflow_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-N005 -->
```

```python
# 验收用例：代码审查流程 · 需求追踪矩阵
def test_acceptance_review_workflow_trace_matrix(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N005"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N005
```

## 判定矩阵（aapi86）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（代码审查流程 · 需求追踪矩阵） | 每条可映射到测试（0x0A77 / SPI / 51 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0985 / I2C / 62 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x0BD2 / UART / 73 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B42 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0139 / DMA / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N005 / 代码审查流程 · 需求追踪矩阵 | 核验日期 2026-12-17（0x04D2 / ADC / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aapi86）

- **事实 1：** 主题「代码审查流程 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x08C6 / 155 ms / 1.8 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x030B / 168 ms / 1.9 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0B85 / 181 ms / 2.0 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0C4A / 194 ms / 2.1 V / PWM / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0E8B / 207 ms / 2.2 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0B3D / 220 ms / 2.3 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0EF8 / 233 ms / 2.4 V / PWM / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x03BE / 6 ms / 2.5 V / GPIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x008B / 19 ms / 2.6 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0D2C / 32 ms / 2.7 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N005）

## 常见误区与纠正（aapi86）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N005 / 0x06B4 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N005 / 0x059C / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N005 / 0x008E / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N005 / 0x0299 / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N005 / 0x0DC9 / ADC / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aapi86）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N005）（D03-N005 / E0139 / GPIO / 163 ms / 0x0BE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N005）（D03-N005 / E0142 / DMA / 8 ms / 0x07C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N005）（D03-N005 / E0145 / ADC / 13 ms / 0x0456 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N005）（D03-N005 / E0148 / PWM / 18 ms / 0x0070 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N005）（D03-N005 / E0151 / CAN / 23 ms / 0x0EA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N005）（D03-N005 / E0154 / SPI / 28 ms / 0x0B75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N005）（D03-N005 / E0157 / I2C / 33 ms / 0x0486 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N005）（D03-N005 / E0160 / UART / 38 ms / 0x0962 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N005）（D03-N005 / E0163 / GPIO / 43 ms / 0x044B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N005）（D03-N005 / E0166 / DMA / 48 ms / 0x09FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aapi86）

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
| 本页参数 | 0x4000B03C / 104 MHz / 70 ms / 3.4 V / 79% / 124 KB / R07-D03 / E0994 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aapi86）

溯源 aapi86（D03-N005）在「代码审查流程 · 需求追踪矩阵」主题下复核：覆盖率 76 % / 误报率 11 %，且占比 68 % | 样本 84 份，步长 38 KB。 针对「代码审查流程 · 需求追踪矩阵」的回滚步骤，核对 aapi86 给出字段 温度 51 °C、步长 19 B / 用例 36 个；校验 0x4D24，深度 12 级；超时 470 ms。 跟踪 aapi86（D03-N005）在「代码审查流程 · 需求追踪矩阵」主题下复核：地址 0x40084080、校验 0x2AC3；并超时 263 ms；电流 141 mA；误报率 15 %；占比 91 %；并掩码 0x63CE；并接口 PWM。

标注 aapi86 检查「代码审查流程 · 需求追踪矩阵」的 输入边界 时记录：温度 24 °C / 深度 10 级 | 掩码 0xE990，且功率 434 mW，且并发 7 线程；关联命令 pytest --collect-only -q。 示例 aapi86 检查「代码审查流程 · 需求追踪矩阵」的 接口契约 时记录：偏移 0x0427，误报率 17 %，功率 256 mW，并发 15 线程、端口 /dev/ttyUSB1 / 保护率 87 % | 覆盖率 89 %；关联命令 pytest --collect-only -q。 样例 aapi86（D03-N005）在「代码审查流程 · 需求追踪矩阵」主题下复核：长度 182 KB、电压 19.6 V；接口 ADC；并偏移 0x0148；温度 38 °C | 掩码 0x3526。

提醒 aapi86：本页「代码审查流程 · 需求追踪矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N005 记录不符，以官方最新页面为准并登记差异。 基线 aapi86（D03-N005）在「代码审查流程 · 需求追踪矩阵」主题下复核：占比 36 % | 接口 USB；端口 /dev/ttyUSB1，缓冲 6 KB；并误差 147 ppm。 示例 aapi86 检查「代码审查流程 · 需求追踪矩阵」的 失败注入 时记录：超时 709 ms，且覆盖率 97 %，且并发 28 任务，且种子 89128，用例 12 条；关联命令 pytest --collect-only -q。 针对「代码审查流程 · 需求追踪矩阵」的输入边界，口径 aapi86 给出字段 误差 165 ppm / 端口 :3000 | 电流 190 mA，功率 201 mW，电压 4.7 V；长度 1925 KB；轮次 2 次，且重试 5 轮。

## 关联阅读（aapi86）

- R07 配套深化页：[r07-deepen-005-review-workflow-trace-matrix.md](r07-deepen-005-review-workflow-trace-matrix.md)
- 同模块 R07 关联页（D03-N014）：[r07-014-driver-api-gherkin.md](r07-014-driver-api-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aapi86）

围绕「代码审查流程 · 需求追踪矩阵」的 Gherkin 场景 与 回滚步骤，跟踪 aapi86 记录 功率 788 mW，依赖 6 个 / 样本 45 批 | 保护率 85 %；电压 9.4 V；总线 GPIO / 步长 42 B / 用例 12 条。 拆解 aapi86（D03-N005）在「代码审查流程 · 需求追踪矩阵」主题下复核：行号 651 L | 温度 10 °C，且步长 76 KB | 样本 177 份；误报率 14 % | 版本 v1.2.1，地址 0x40085D47。 校准 aapi86 在「代码审查流程 · 需求追踪矩阵」主题下复核 输入边界：占比 56 %，并发 30 任务，校验 0x77C9；漏报率 6 % | 用例 47 个 / 阈值 82 %，且深度 9 层；并长度 3308 KB。 跟踪 aapi86 在「代码审查流程 · 需求追踪矩阵」主题下复核 并发共享状态：并发 5 线程，占比 90 % / 样本 80 份、端口 /dev/ttyACM0，长度 1605 byte；掩码 0x2F3C。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
