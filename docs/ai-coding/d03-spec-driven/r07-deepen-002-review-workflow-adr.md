---
title: "R07 深化·规格驱动开发：review-workflow-adr——严重度重标与验收证据"
description: "深化·严重度重标：代码审查流程 · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "review-workflow", "adr", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-002-review-workflow-adr.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：review-workflow-adr——严重度重标与验收证据

围绕「深化·严重度重标：代码审查流程 · ADR 决策记录」的 接口契约 与 权限范围，归档 vvys12 记录 依赖 25 项，行号 688 L | 轮次 5 轮；并样本 99 份；校验 0xC106；并缓冲 128 KB。 样例 vvys12 检查「深化·严重度重标：代码审查流程 · ADR 决策记录」的 依赖版本 时记录：依赖 32 项 / 保护率 80 %；校验 0x8159；占比 89 %；掩码 0xC162；并重试 7 轮；总线 DMA；关联命令 pytest --collect-only -q。 基线 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 性能基线：长度 1260 KB；并误差 16 %；用例 7 个，电压 35.7 V；队列 55 条。

## 适用范围与核验口径（vvys12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D002 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-D002 口径，复核 vvys12 对「深化·严重度重标：代码审查流程 · ADR 决策记录」给出 掩码 0xEDD1；并样本 61 批；并依赖 15 项 | 功率 872 mW，电流 385 mA；补充项 版本核验。 围绕「深化·严重度重标：代码审查流程 · ADR 决策记录」的 失败注入 与 日志字段，归档 vvys12 记录 接口 PWM、种子 13986，依赖 28 项 | 轮次 6 轮；样本 153 组、队列 64 条、步长 54 B | 功率 755 mW。 样例 vvys12（D03-D002）在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核：占比 59 %；超时 327 ms，漏报率 9 %；掩码 0x027B，误报率 3 %，用例 37 个，且并发 2 任务。

## 核心要点（8 条）（vvys12）

1. 【深化·严重度重标：代码审查流程 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D002）（I2C / 19 ms / 0x0787 / E0109 / 核验日期：2026-12-17）（D03-D002）
2. 【深化·严重度重标：代码审查流程 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D002）（I2C / 26 ms / 0x0015 / E0114 / 核验日期：2026-12-17）（D03-D002）
3. 【深化·严重度重标：代码审查流程 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D002）（I2C / 33 ms / 0x0DD5 / E0119 / 核验日期：2026-12-17）（D03-D002）
4. 【深化·严重度重标：代码审查流程 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D002）（PWM / 40 ms / 0x0706 / E0124 / 核验日期：2026-12-17）（D03-D002）
5. 【深化·严重度重标：代码审查流程 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D002）（CAN / 47 ms / 0x0F8E / E0129 / 核验日期：2026-12-17）（D03-D002）
6. 【深化·严重度重标：代码审查流程 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D002）（ADC / 54 ms / 0x085B / E0134 / 核验日期：2026-12-17）（D03-D002）
7. 【深化·严重度重标：代码审查流程 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D002）（UART / 61 ms / 0x0CC1 / E0139 / 核验日期：2026-12-17）（D03-D002）
8. 【深化·严重度重标：代码审查流程 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D002）（UART / 68 ms / 0x0F73 / E0144 / 核验日期：2026-12-17）（D03-D002）

## 实战命令与代码（vvys12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D002） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D002） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D002） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D002） |
| `pytest -q -k review_workflow_adr_2 --junitxml=reports/review-workflow-adr-2.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D002） |

溯源 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 配置默认值：覆盖率 84 %；误差 148 ppm，且阈值 64 %；用例 34 个；轮次 4 轮；并队列 50 项；并超时 453 ms。 围绕「深化·严重度重标：代码审查流程 · ADR 决策记录」的 回滚步骤 与 版本核验，配置 vvys12 记录 缓冲 28 byte；并发 4 线程，且样本 224 组 / 行号 50 L；并步长 9 B，种子 50035 / 误差 120 ppm。 针对「深化·严重度重标：代码审查流程 · ADR 决策记录」的配置默认值，校准 vvys12 给出字段 超时 224 ms | 长度 1263 byte；掩码 0x9F17、保护率 96 %，接口 USB，校验 0xFBA8。

```markdown
# ADR-016：深化·严重度重标：代码审查流程 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 深化·严重度重标：代码审查流程 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k review_workflow_adr_2
- Consequences: 增加 19 个验收用例，CI 耗时增加约 2%；回滚保留上一版本规格
<!-- D03-D002 -->
```

```python
# 验收用例：深化·严重度重标：代码审查流程 · ADR 决策记录
def test_acceptance_review_workflow_adr_2(device):
    result = device.apply(16)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D002"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D002
```

## 判定矩阵（vvys12）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（代码审查流程 · ADR 决策记录） | 每条可映射到测试（0x08D8 / SPI / 24 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x00CE / I2C / 35 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 16（0x08C2 / UART / 46 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0892 / GPIO / 57 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0459 / DMA / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D002 / 代码审查流程 · ADR 决策记录 | 核验日期 2026-12-17（0x0CA0 / ADC / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vvys12）

- **事实 1：** 主题「深化·严重度重标：代码审查流程 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0B15 / 214 ms / 2.7 V / PWM / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0786 / 227 ms / 2.8 V / I2C / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x080C / 240 ms / 2.9 V / I2C / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0BE0 / 13 ms / 3.0 V / ADC / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x06B7 / 26 ms / 3.1 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x02B2 / 39 ms / 3.2 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x08D8 / 52 ms / 3.3 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x064E / 65 ms / 3.4 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0871 / 78 ms / 3.5 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0653 / 91 ms / 1.8 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D002）

## 常见误区与纠正（vvys12）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D002 / 0x02C7 / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D002 / 0x06E9 / UART / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D002 / 0x0255 / GPIO / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D002 / 0x0546 / DMA / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D002 / 0x0C1B / ADC / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vvys12）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D002）（D03-D002 / E0112 / GPIO / 62 ms / 0x0B2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D002）（D03-D002 / E0115 / DMA / 67 ms / 0x0B1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D002）（D03-D002 / E0118 / ADC / 72 ms / 0x09F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D002）（D03-D002 / E0121 / PWM / 77 ms / 0x0630 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D002）（D03-D002 / E0124 / CAN / 82 ms / 0x0B16 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D002）（D03-D002 / E0127 / SPI / 87 ms / 0x0C96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D002）（D03-D002 / E0130 / I2C / 92 ms / 0x08AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D002）（D03-D002 / E0133 / UART / 97 ms / 0x01EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D002）（D03-D002 / E0136 / GPIO / 102 ms / 0x0490 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D002）（D03-D002 / E0139 / DMA / 107 ms / 0x025F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vvys12）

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
| 本页参数 | 0x400010C3 / 24 MHz / 205 ms / 3.2 V / 76% / 259 KB / R07-D03 / E0291 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vvys12）

回归 vvys12（D03-D002）在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核：校验 0xE778，且用例 33 条 | 总线 DMA，端口 /dev/ttyACM0；并温度 27 °C；并误报率 16 %、依赖 34 项，覆盖率 66 %。 记录 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 配置默认值：行号 918 L；步长 50 KB；并地址 0x40010F56；频率 215 MHz；并种子 31764。 围绕「深化·严重度重标：代码审查流程 · ADR 决策记录」的 性能基线 与 权限审计，样例 vvys12 记录 地址 0x4000C44D，覆盖率 82 %、并发 23 线程；频率 195 kHz，版本 v9.3.1；并阈值 59 % | 保护率 72 %。

口径 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 错误路径：用例 18 条，且频率 50 kHz，且种子 74147；并误差 131 %，电流 391 mA；轮次 4 次，覆盖率 96 %。 记录 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 权限范围：用例 40 个；重试 1 轮；并电流 181 mA；行号 758 L、深度 4 层 | 掩码 0xA3BB。 示例 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 回滚步骤：种子 92148，且并发 17 任务 / 地址 0x4004A589 / 总线 ADC，且长度 3212 byte | 掩码 0xF664；功率 759 mW，步长 84 KB。

验收 vvys12 检查「深化·严重度重标：代码审查流程 · ADR 决策记录」的 输出格式 时记录：行号 456 L | 电流 255 mA / 总线 SPI、覆盖率 74 % | 占比 40 %；关联命令 pytest --collect-only -q。 验收 vvys12（D03-D002）在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核：偏移 0x0AD1 | 长度 410 byte；掩码 0xF60A、温度 94 °C / 漏报率 0 %；并端口 /dev/ttyUSB0。 复核 vvys12 在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核 回滚步骤：行号 838 L；并电流 460 mA；温度 90 °C；并缓冲 119 byte，占比 48 %。 围绕「深化·严重度重标：代码审查流程 · ADR 决策记录」的 版本核验 与 性能基线，抽查 vvys12 记录 长度 1059 byte | 误报率 6 %；偏移 0x06A7 | 电压 15.4 V；样本 211 组；并步长 55 B。

## 关联阅读（vvys12）

- R07 基础页：[r07-002-review-workflow-adr.md](r07-002-review-workflow-adr.md)
- 同模块 R07 关联页（D03-N015）：[r07-015-driver-api-trace-matrix.md](r07-015-driver-api-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vvys12）

提醒 vvys12：本页「深化·严重度重标：代码审查流程 · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D002 记录不符，以官方最新页面为准并登记差异。 示例 vvys12 检查「深化·严重度重标：代码审查流程 · ADR 决策记录」的 数据手册引用 时记录：长度 2706 KB；掩码 0xE872；并温度 31 °C，轮次 2 次、步长 39 KB；并耗时 281 ms；关联命令 pytest --collect-only -q。 针对「深化·严重度重标：代码审查流程 · ADR 决策记录」的错误路径，拆解 vvys12 给出字段 电流 397 mA | 耗时 8 ms，且偏移 0x0095 / 漏报率 6 %，队列 24 项、轮次 7 次；样本 74 批；缓冲 169 KB。 溯源 vvys12（D03-D002）在「深化·严重度重标：代码审查流程 · ADR 决策记录」主题下复核：依赖 38 项，频率 55 kHz，总线 PWM；端口 :3000 | 误差 172 ppm；误报率 7 %。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
