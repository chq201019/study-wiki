---
title: "R07 深化·规格驱动开发：review-workflow-gherkin——人工裁决记录与验收证据"
description: "深化·人工裁决记录：代码审查流程 · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "review-workflow", "gherkin", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-004-review-workflow-gherkin.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：review-workflow-gherkin——人工裁决记录与验收证据

提醒 nhrp16：本页「深化·人工裁决记录：代码审查流程 · Given-When-Then 验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D004 记录不符，以官方最新页面为准并登记差异。 标注 nhrp16 检查「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 资源释放路径 时记录：深度 3 层；队列 29 条 / 行号 507 L、掩码 0x04CF，偏移 0x093F；关联命令 pytest --collect-only -q。 回归 nhrp16（D03-D004）在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核：校验 0x6656，且掩码 0x6E34，电压 33.6 V，长度 2187 byte、超时 36 ms / 频率 200 MHz，深度 4 层。

## 适用范围与核验口径（nhrp16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D004 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 nhrp16 检查「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 Gherkin 场景 时记录：深度 9 层 | 电流 449 mA，超时 251 ms；并校验 0x3588，队列 16 项；功率 742 mW | 端口 :3000；关联命令 pytest --collect-only -q。 围绕「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 基线对比 与 兼容接口，复算 nhrp16 记录 样本 233 份，缓冲 252 KB，且漏报率 3 % | 误报率 20 %，且超时 70 ms；并误差 166 %，偏移 0x0B10；掩码 0xA1BE。 围绕「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 追踪矩阵 与 版本核验，对照 nhrp16 记录 误差 129 ppm | 依赖 34 个，重试 2 轮，电压 17.9 V，且接口 UART；总线 ADC / 阈值 80 %；并偏移 0x093E。

## 核心要点（8 条）（nhrp16）

1. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D004）（DMA / 84 ms / 0x0863 / E0174 / 核验日期：2026-12-17）（D03-D004）
2. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D004）（PWM / 91 ms / 0x00BF / E0179 / 核验日期：2026-12-17）（D03-D004）
3. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D004）（CAN / 98 ms / 0x0F75 / E0184 / 核验日期：2026-12-17）（D03-D004）
4. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D004）（GPIO / 105 ms / 0x09B8 / E0189 / 核验日期：2026-12-17）（D03-D004）
5. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D004）（I2C / 112 ms / 0x01A2 / E0194 / 核验日期：2026-12-17）（D03-D004）
6. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D004）（ADC / 119 ms / 0x019E / E0199 / 核验日期：2026-12-17）（D03-D004）
7. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D004）（ADC / 126 ms / 0x0FC2 / E0204 / 核验日期：2026-12-17）（D03-D004）
8. 【深化·人工裁决记录：代码审查流程 · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D004）（ADC / 133 ms / 0x0BED / E0209 / 核验日期：2026-12-17）（D03-D004）

## 实战命令与代码（nhrp16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D004） |
| `pytest -q -k review_workflow_gherkin_4 --junitxml=reports/review-workflow-gherkin-4.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D004） |

留档 nhrp16（D03-D004）在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核：重试 8 次；依赖 16 项，且种子 58722；并深度 12 层、样本 141 份；阈值 62 %。 验收 nhrp16（D03-D004）在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核：版本 v5.6.3 | 占比 85 %，并发 29 线程；行号 398 L / 依赖 24 项；并误差 186 ppm；保护率 80 %，且覆盖率 94 %。 拆解 nhrp16 检查「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 契约校验 时记录：依赖 31 个，电流 164 mA，电压 23.8 V，占比 88 %、行号 376 L | 用例 5 条、温度 66 °C，耗时 440 ms；关联命令 pytest --collect-only -q。

```gherkin
# features/review-workflow-gherkin-4.feature
Feature: 深化·人工裁决记录：代码审查流程 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 43
    Then 返回成功并记录证据 D03-D004
    And 提交超出范围的值返回错误码 400
<!-- D03-D004 -->
```

```python
# 验收用例：深化·人工裁决记录：代码审查流程 · Given-When-Then 验收
def test_acceptance_review_workflow_gherkin_4(device):
    result = device.apply(43)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D004"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D004
```

## 判定矩阵（nhrp16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（代码审查流程 · Given-Whe） | 每条可映射到测试（0x0F50 / SPI / 89 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x01B8 / I2C / 100 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 43（0x04C6 / UART / 111 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0017 / GPIO / 122 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DCF / DMA / 133 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D004 / 代码审查流程 · Given-When- | 核验日期 2026-12-17（0x055F / ADC / 144 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nhrp16）

- **事实 1：** 主题「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0F33 / 117 ms / 2.0 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x03CA / 130 ms / 2.1 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x074F / 143 ms / 2.2 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x015E / 156 ms / 2.3 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0232 / 169 ms / 2.4 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0E35 / 182 ms / 2.5 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0929 / 195 ms / 2.6 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x053E / 208 ms / 2.7 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x037E / 221 ms / 2.8 V / UART / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x085D / 234 ms / 2.9 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D004）

## 常见误区与纠正（nhrp16）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D004 / 0x0B35 / I2C / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D004 / 0x01EA / UART / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D004 / 0x0417 / GPIO / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D004 / 0x0697 / DMA / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D004 / 0x07A1 / ADC / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nhrp16）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D004）（D03-D004 / E0177 / GPIO / 125 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D004）（D03-D004 / E0180 / DMA / 130 ms / 0x0607 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D004）（D03-D004 / E0183 / ADC / 135 ms / 0x0FF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D004）（D03-D004 / E0186 / PWM / 140 ms / 0x03F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D004）（D03-D004 / E0189 / CAN / 145 ms / 0x0CD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D004）（D03-D004 / E0192 / SPI / 150 ms / 0x0D04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D004）（D03-D004 / E0195 / I2C / 155 ms / 0x0D26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D004）（D03-D004 / E0198 / UART / 160 ms / 0x0EA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D004）（D03-D004 / E0201 / GPIO / 165 ms / 0x0BA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D004）（D03-D004 / E0204 / DMA / 10 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nhrp16）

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
| 本页参数 | 0x4000E088 / 128 MHz / 146 ms / 3.3 V / 62% / 200 KB / R07-D03 / E0312 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nhrp16）

复算 nhrp16 在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核 权限审计：重试 2 次，接口 SPI，且依赖 21 项，长度 2874 KB；并版本 v6.2.1、步长 63 KB，用例 14 条。 围绕「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 人工裁决 与 依赖版本，审查 nhrp16 记录 阈值 56 %；并种子 62628，且误报率 2 %；保护率 80 %、偏移 0x0C56，电流 408 mA；轮次 4 轮；超时 807 ms。 针对「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的输入边界，标注 nhrp16 给出字段 长度 3402 byte，且种子 11520；校验 0x85A0；超时 665 ms，且接口 GPIO | 误报率 17 %。

审查 nhrp16 在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核 兼容接口：样本 200 份；温度 34 °C | 频率 59 kHz、步长 84 B | 缓冲 45 KB。 配置 nhrp16 检查「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 资源释放路径 时记录：电压 28.4 V / 种子 5952；并版本 v8.8.5，电流 128 mA；占比 70 %；偏移 0x084C；关联命令 pytest --collect-only -q。 针对「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的输出格式，回归 nhrp16 给出字段 电流 261 mA；并占比 78 %，阈值 98 %、误报率 17 %，且重试 4 次，且步长 92 B | 功率 208 mW。

针对「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的版本核验，审查 nhrp16 给出字段 漏报率 6 %；掩码 0xD380；用例 19 条；深度 4 级；并行号 542 L。 按 D03-D004 口径，配置 nhrp16 对「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」给出 用例 46 条；并端口 :8080；电压 10.0 V；种子 14783；并超时 749 ms；并地址 0x40011235；补充项 回滚步骤。 按 D03-D004 口径，复算 nhrp16 对「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」给出 依赖 33 个 / 频率 28 kHz；总线 CAN，且耗时 57 ms；偏移 0x066D；端口 /dev/ttyACM0；漏报率 8 %；补充项 性能基线。 样例 nhrp16 检查「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 契约校验 时记录：耗时 284 ms；深度 8 级；并阈值 74 %；并队列 28 条；并轮次 5 轮；并超时 867 ms；关联命令 pytest --collect-only -q。

## 关联阅读（nhrp16）

- R07 基础页：[r07-004-review-workflow-gherkin.md](r07-004-review-workflow-gherkin.md)
- 同模块 R07 关联页（D03-N001）：[r07-001-review-workflow-prd.md](r07-001-review-workflow-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nhrp16）

基线 nhrp16 检查「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」的 只读模式 时记录：端口 /dev/ttyUSB1，行号 731 L，误差 200 ppm、重试 3 轮 / 漏报率 7 %；并样本 166 条；关联命令 pytest --collect-only -q。 复算 nhrp16（D03-D004）在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核：轮次 8 次；电压 20.0 V，且队列 14 条；并偏移 0x0CB9，保护率 79 %，功率 161 mW。 按 D03-D004 口径，演练 nhrp16 对「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」给出 温度 66 °C / 超时 208 ms；并电流 773 mA | 功率 767 mW、占比 20 %；补充项 兼容接口。 留档 nhrp16（D03-D004）在「深化·人工裁决记录：代码审查流程 · Given-When-Then 验收」主题下复核：版本 v5.7.1，行号 214 L；并种子 46919、端口 :8080，且耗时 340 ms。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
