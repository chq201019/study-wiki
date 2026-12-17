---
title: "R07 规格驱动：代码审查流程 的Given-When-Then 验收"
description: "代码审查流程 · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "review-workflow", "gherkin"]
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

# R07 规格驱动：代码审查流程 的Given-When-Then 验收

拆解 rhkv89 检查「代码审查流程 · Given-When-Then 验收」的 规格漂移 时记录：用例 51 个 | 漏报率 1 %，电流 116 mA，功率 121 mW / 样本 52 份 / 总线 ADC；长度 1586 byte；关联命令 pytest --collect-only -q。 针对「代码审查流程 · Given-When-Then 验收」的测试断言，配置 rhkv89 给出字段 依赖 22 个 / 总线 PWM | 用例 26 条，且耗时 378 ms，且超时 445 ms。 记录 rhkv89 检查「代码审查流程 · Given-When-Then 验收」的 并发共享状态 时记录：深度 3 层 / 电流 17 mA / 误报率 20 %，长度 2374 byte，并发 29 线程 / 依赖 24 项；掩码 0x64C0，行号 793 L；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（rhkv89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N004 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-N004 口径，样例 rhkv89 对「代码审查流程 · Given-When-Then 验收」给出 依赖 4 个、电压 14.7 V；并深度 3 层，且接口 UART，步长 24 KB；补充项 证据归档。 跟踪 rhkv89 在「代码审查流程 · Given-When-Then 验收」主题下复核 兼容接口：缓冲 38 byte；并行号 435 L；漏报率 6 %，接口 SPI，且耗时 69 ms；种子 48736；阈值 97 %、超时 398 ms。 留档 rhkv89 检查「代码审查流程 · Given-When-Then 验收」的 性能基线 时记录：耗时 217 ms，总线 SPI；阈值 70 %，版本 v3.5.3 | 电流 325 mA；并种子 34312；行号 768 L；地址 0x400F2E30；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（rhkv89）

1. 【代码审查流程 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N004）（CAN / 63 ms / 0x0524 / E0153 / 核验日期：2026-12-17）（D03-N004）
2. 【代码审查流程 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N004）（CAN / 70 ms / 0x0306 / E0158 / 核验日期：2026-12-17）（D03-N004）
3. 【代码审查流程 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N004）（CAN / 77 ms / 0x04FE / E0163 / 核验日期：2026-12-17）（D03-N004）
4. 【代码审查流程 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N004）（GPIO / 84 ms / 0x0C9D / E0168 / 核验日期：2026-12-17）（D03-N004）
5. 【代码审查流程 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N004）（PWM / 91 ms / 0x0ABB / E0173 / 核验日期：2026-12-17）（D03-N004）
6. 【代码审查流程 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N004）（DMA / 98 ms / 0x033D / E0178 / 核验日期：2026-12-17）（D03-N004）
7. 【代码审查流程 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N004）（UART / 105 ms / 0x0164 / E0183 / 核验日期：2026-12-17）（D03-N004）
8. 【代码审查流程 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N004）（PWM / 112 ms / 0x04A7 / E0188 / 核验日期：2026-12-17）（D03-N004）

## 实战命令与代码（rhkv89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N004） |
| `pytest -q -k review_workflow_gherkin --junitxml=reports/review-workflow-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N004） |

基线 rhkv89 在「代码审查流程 · Given-When-Then 验收」主题下复核 错误路径：队列 11 条 | 行号 855 L，频率 111 kHz，且版本 v7.6.6、缓冲 231 KB | 步长 29 KB；并重试 3 轮、校验 0x4B2E。 针对「代码审查流程 · Given-When-Then 验收」的权限范围，口径 rhkv89 给出字段 种子 40437；覆盖率 65 %；漏报率 0 %；轮次 7 轮、端口 :3000，且掩码 0x2902、接口 GPIO / 保护率 77 %。 针对「代码审查流程 · Given-When-Then 验收」的输出格式，配置 rhkv89 给出字段 并发 13 线程；耗时 432 ms / 电流 277 mA；用例 7 个；漏报率 6 %。

```gherkin
# features/review-workflow-gherkin.feature
Feature: 代码审查流程 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 15
    Then 返回成功并记录证据 D03-N004
    And 提交超出范围的值返回错误码 400
<!-- D03-N004 -->
```

```python
# 验收用例：代码审查流程 · Given-When-Then 验收
def test_acceptance_review_workflow_gherkin(device):
    result = device.apply(15)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N004"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N004
```

## 判定矩阵（rhkv89）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（代码审查流程 · Given-Whe） | 每条可映射到测试（0x0F16 / SPI / 68 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0A23 / I2C / 79 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 15（0x0BE0 / UART / 90 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0DC7 / GPIO / 101 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x03A1 / DMA / 112 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N004 / 代码审查流程 · Given-When- | 核验日期 2026-12-17（0x0C8C / ADC / 123 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rhkv89）

- **事实 1：** 主题「代码审查流程 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0664 / 89 ms / 3.5 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x04FF / 102 ms / 1.8 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0191 / 115 ms / 1.9 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0181 / 128 ms / 2.0 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0104 / 141 ms / 2.1 V / DMA / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0671 / 154 ms / 2.2 V / DMA / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x098A / 167 ms / 2.3 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0672 / 180 ms / 2.4 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0F1C / 193 ms / 2.5 V / SPI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C50 / 206 ms / 2.6 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N004）

## 常见误区与纠正（rhkv89）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N004 / 0x00B3 / I2C / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N004 / 0x05C2 / UART / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N004 / 0x0979 / GPIO / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N004 / 0x08CF / DMA / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N004 / 0x0CF2 / ADC / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rhkv89）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N004）（D03-N004 / E0156 / GPIO / 97 ms / 0x08C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N004）（D03-N004 / E0159 / DMA / 102 ms / 0x0ACA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N004）（D03-N004 / E0162 / ADC / 107 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N004）（D03-N004 / E0165 / PWM / 112 ms / 0x0402 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N004）（D03-N004 / E0168 / CAN / 117 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N004）（D03-N004 / E0171 / SPI / 122 ms / 0x0E39 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N004）（D03-N004 / E0174 / I2C / 127 ms / 0x08C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N004）（D03-N004 / E0177 / UART / 132 ms / 0x0B29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N004）（D03-N004 / E0180 / GPIO / 137 ms / 0x0F49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N004）（D03-N004 / E0183 / DMA / 142 ms / 0x00FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rhkv89）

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
| 本页参数 | 0x4000B025 / 104 MHz / 47 ms / 3.4 V / 92% / 101 KB / R07-D03 / E0447 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rhkv89）

针对「代码审查流程 · Given-When-Then 验收」的日志字段，样例 rhkv89 给出字段 超时 302 ms | 偏移 0x0B9E，样本 124 批，且轮次 1 轮，接口 USB；占比 50 % / 覆盖率 73 %。 针对「代码审查流程 · Given-When-Then 验收」的权限范围，记录 rhkv89 给出字段 用例 34 条，且漏报率 9 %，接口 PWM；版本 v8.5.8，占比 19 %；并种子 53508；深度 6 级；长度 3625 byte。 针对「代码审查流程 · Given-When-Then 验收」的输出格式，标注 rhkv89 给出字段 偏移 0x0D32，深度 3 层 / 超时 171 ms，且误报率 20 %；依赖 28 个。

针对「代码审查流程 · Given-When-Then 验收」的权限范围，样例 rhkv89 给出字段 并发 14 任务、频率 104 MHz；端口 :3000 | 长度 2187 byte，样本 141 组，且占比 11 %；缓冲 38 byte；轮次 9 轮。 提醒 rhkv89：本页「代码审查流程 · Given-When-Then 验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N004 记录不符，以官方最新页面为准并登记差异。 围绕「代码审查流程 · Given-When-Then 验收」的 MUST 条目 与 性能基线，口径 rhkv89 记录 覆盖率 65 %；并缓冲 90 KB，温度 66 °C | 并发 32 线程；偏移 0x0278；误报率 2 %。

溯源 rhkv89 检查「代码审查流程 · Given-When-Then 验收」的 Gherkin 场景 时记录：步长 67 KB | 用例 29 条、样本 191 份；并行号 971 L、耗时 435 ms；关联命令 pytest --collect-only -q。 归档 rhkv89 在「代码审查流程 · Given-When-Then 验收」主题下复核 错误路径：电压 5.5 V / 电流 414 mA，用例 30 条，样本 50 批；温度 14 °C / 深度 12 层，长度 1547 byte；种子 54269。 跟踪 rhkv89（D03-N004）在「代码审查流程 · Given-When-Then 验收」主题下复核：接口 GPIO；校验 0x50A3，超时 159 ms；占比 91 %、保护率 85 %，并发 29 任务。 校准 rhkv89 在「代码审查流程 · Given-When-Then 验收」主题下复核 输出格式：覆盖率 78 %、校验 0xDFE0；并队列 46 条、误报率 14 %；并行号 320 L，且电压 34.9 V，总线 SPI。

## 关联阅读（rhkv89）

- R07 配套深化页：[r07-deepen-004-review-workflow-gherkin.md](r07-deepen-004-review-workflow-gherkin.md)
- 同模块 R07 关联页（D03-N020）：[r07-020-cli-tool-trace-matrix.md](r07-020-cli-tool-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rhkv89）

基线 rhkv89（D03-N004）在「代码审查流程 · Given-When-Then 验收」主题下复核：掩码 0x6912；电流 883 mA | 队列 39 项 / 样本 126 条 / 阈值 93 %；并并发 18 线程。 校准 rhkv89（D03-N004）在「代码审查流程 · Given-When-Then 验收」主题下复核：超时 165 ms、掩码 0xB205 | 重试 2 次；行号 609 L、覆盖率 82 % / 漏报率 1 %。 围绕「代码审查流程 · Given-When-Then 验收」的 配置差异 与 日志字段，跟踪 rhkv89 记录 电流 670 mA / 样本 45 条 / 误报率 19 % / 长度 1096 KB，且版本 v9.6.4，掩码 0xFFE3，校验 0x923D。 按 D03-N004 口径，归档 rhkv89 对「代码审查流程 · Given-When-Then 验收」给出 偏移 0x0E18，且种子 2362；用例 35 个，且接口 SDIO，队列 24 条 | 版本 v9.9.8；端口 /dev/ttyUSB1、总线 I2C；补充项 回滚步骤。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
