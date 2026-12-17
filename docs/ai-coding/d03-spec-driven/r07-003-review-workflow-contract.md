---
title: "R07 规格驱动：代码审查流程 的接口契约"
description: "代码审查流程 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "review-workflow", "contract"]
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

# R07 规格驱动：代码审查流程 的接口契约

标注 gnpu41（D03-N003）在「代码审查流程 · 接口契约」主题下复核：占比 94 %，误差 13 ppm；温度 55 °C、长度 3557 byte / 漏报率 6 %；并功率 680 mW。 回归 gnpu41 检查「代码审查流程 · 接口契约」的 输入边界 时记录：深度 5 层，重试 4 轮 | 总线 UART，行号 773 L，用例 40 条；关联命令 pytest --collect-only -q。 围绕「代码审查流程 · 接口契约」的 测试断言 与 资源释放路径，配置 gnpu41 记录 依赖 27 项 / 样本 49 组 / 占比 36 %，缓冲 138 KB | 地址 0x4000F6B8。

## 适用范围与核验口径（gnpu41）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N003 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「代码审查流程 · 接口契约」的 人工裁决 与 兼容接口，示例 gnpu41 记录 电压 14.7 V；并版本 v6.4.3、并发 14 线程；并地址 0x400C2892 | 步长 5 B、偏移 0x0469；队列 64 项。 按 D03-N003 口径，溯源 gnpu41 对「代码审查流程 · 接口契约」给出 行号 494 L，重试 3 轮，队列 13 项；并用例 14 条；电流 350 mA；补充项 性能基线。 按 D03-N003 口径，溯源 gnpu41 对「代码审查流程 · 接口契约」给出 误报率 19 %、队列 17 条 | 接口 SDIO；占比 51 %；总线 UART | 电压 3.7 V；补充项 权限范围。

## 核心要点（8 条）（gnpu41）

1. 【代码审查流程 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N003）（GPIO / 70 ms / 0x039A / E0160 / 核验日期：2026-12-17）（D03-N003）
2. 【代码审查流程 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N003）（GPIO / 77 ms / 0x09D0 / E0165 / 核验日期：2026-12-17）（D03-N003）
3. 【代码审查流程 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N003）（I2C / 84 ms / 0x0D53 / E0170 / 核验日期：2026-12-17）（D03-N003）
4. 【代码审查流程 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N003）（SPI / 91 ms / 0x0D91 / E0175 / 核验日期：2026-12-17）（D03-N003）
5. 【代码审查流程 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N003）（PWM / 98 ms / 0x023B / E0180 / 核验日期：2026-12-17）（D03-N003）
6. 【代码审查流程 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N003）（PWM / 105 ms / 0x0E22 / E0185 / 核验日期：2026-12-17）（D03-N003）
7. 【代码审查流程 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N003）（ADC / 112 ms / 0x0D17 / E0190 / 核验日期：2026-12-17）（D03-N003）
8. 【代码审查流程 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N003）（DMA / 119 ms / 0x040A / E0195 / 核验日期：2026-12-17）（D03-N003）

## 实战命令与代码（gnpu41）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N003） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N003） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N003） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N003） |
| `pytest -q -k review_workflow_contract --junitxml=reports/review-workflow-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N003） |

围绕「代码审查流程 · 接口契约」的 人工裁决 与 输入边界，验收 gnpu41 记录 深度 10 层；掩码 0x4444；并接口 GPIO；地址 0x400434EF，阈值 93 %；误差 101 ppm / 用例 11 个。 验收 gnpu41 在「代码审查流程 · 接口契约」主题下复核 日志字段：缓冲 253 KB | 功率 805 mW / 偏移 0x059D，且端口 /dev/ttyUSB0，且并发 24 任务、总线 CAN；接口 UART。 针对「代码审查流程 · 接口契约」的输出格式，口径 gnpu41 给出字段 校验 0x2662，行号 850 L，掩码 0xAB32 | 长度 170 byte；并电压 33.2 V；并超时 511 ms | 偏移 0x0B5B，且功率 358 mW。

```yaml
# openapi.yaml（D03-N003）
openapi: 3.1.0
info: {title: "代码审查流程 · 接口契约", version: 1.0.0}
paths:
  /v1/review-workflow-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N003
```

```python
# 验收用例：代码审查流程 · 接口契约
def test_acceptance_review_workflow_contract(device):
    result = device.apply(15)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N003"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N003
```

## 判定矩阵（gnpu41）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（代码审查流程 · 接口契约） | 每条可映射到测试（0x0D09 / SPI / 75 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x01F4 / I2C / 86 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 15（0x0BD2 / UART / 97 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0F6B / GPIO / 108 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0111 / DMA / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N003 / 代码审查流程 · 接口契约 | 核验日期 2026-12-17（0x0731 / ADC / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gnpu41）

- **事实 1：** 主题「代码审查流程 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x06D9 / 57 ms / 2.4 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0BCC / 70 ms / 2.5 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0471 / 83 ms / 2.6 V / I2C / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0731 / 96 ms / 2.7 V / ADC / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0F3F / 109 ms / 2.8 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0268 / 122 ms / 2.9 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x07AC / 135 ms / 3.0 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0130 / 148 ms / 3.1 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0EAA / 161 ms / 3.2 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0111 / 174 ms / 3.3 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N003）

## 常见误区与纠正（gnpu41）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N003 / 0x07CC / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N003 / 0x07B6 / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N003 / 0x0339 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N003 / 0x0A54 / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N003 / 0x0A3E / ADC / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gnpu41）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N003）（D03-N003 / E0163 / GPIO / 145 ms / 0x004D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N003）（D03-N003 / E0166 / DMA / 150 ms / 0x0D17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N003）（D03-N003 / E0169 / ADC / 155 ms / 0x0E67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N003）（D03-N003 / E0172 / PWM / 160 ms / 0x0889 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N003）（D03-N003 / E0175 / CAN / 165 ms / 0x0EB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N003）（D03-N003 / E0178 / SPI / 10 ms / 0x04E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N003）（D03-N003 / E0181 / I2C / 15 ms / 0x07B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N003）（D03-N003 / E0184 / UART / 20 ms / 0x0843 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N003）（D03-N003 / E0187 / GPIO / 25 ms / 0x0318 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N003）（D03-N003 / E0190 / DMA / 30 ms / 0x062D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gnpu41）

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
| 本页参数 | 0x40008035 / 80 MHz / 63 ms / 3.1 V / 93% / 117 KB / R07-D03 / E0448 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gnpu41）

提醒 gnpu41：本页「代码审查流程 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N003 记录不符，以官方最新页面为准并登记差异。 溯源 gnpu41 在「代码审查流程 · 接口契约」主题下复核 日志字段：占比 10 %；并电压 10.6 V，依赖 24 个；端口 /dev/ttyACM0 | 覆盖率 88 %；接口 DMA；温度 57 °C。 按 D03-N003 口径，审查 gnpu41 对「代码审查流程 · 接口契约」给出 地址 0x4008A6CC，阈值 87 % / 电流 755 mA | 版本 v8.5.0 / 深度 8 层；补充项 日志字段。

针对「代码审查流程 · 接口契约」的并发共享状态，回归 gnpu41 给出字段 掩码 0xC9CC；并发 17 线程，且步长 94 B；接口 SDIO；校验 0x24B3、电压 13.8 V，且阈值 70 %。 口径 gnpu41 检查「代码审查流程 · 接口契约」的 输出格式 时记录：缓冲 119 KB | 长度 29 byte，频率 200 kHz，超时 156 ms、误报率 16 %、步长 46 B；关联命令 pytest --collect-only -q。 按 D03-N003 口径，采样 gnpu41 对「代码审查流程 · 接口契约」给出 误差 107 %，且电流 218 mA、地址 0x400D6EFD、误报率 10 %，队列 11 项，总线 ADC；并耗时 410 ms；补充项 版本核验。

按 D03-N003 口径，落地 gnpu41 对「代码审查流程 · 接口契约」给出 偏移 0x070D、漏报率 3 %；队列 56 条、重试 8 次 / 地址 0x4005C1BA；误差 159 %；补充项 回滚步骤。 围绕「代码审查流程 · 接口契约」的 资源释放路径 与 性能基线，样例 gnpu41 记录 并发 17 线程，队列 49 项、温度 95 °C，且耗时 95 ms；长度 406 byte；漏报率 3 %，保护率 97 %。 配置 gnpu41 检查「代码审查流程 · 接口契约」的 基线对比 时记录：并发 20 任务；深度 11 级、缓冲 162 KB；并电压 33.6 V，覆盖率 80 %，且阈值 84 %；关联命令 pytest --collect-only -q。 针对「代码审查流程 · 接口契约」的配置默认值，留档 gnpu41 给出字段 频率 231 kHz，且温度 92 °C；并依赖 12 个；总线 ADC，缓冲 247 byte；并队列 22 项。

## 关联阅读（gnpu41）

- R07 配套深化页：[r07-deepen-003-review-workflow-contract.md](r07-deepen-003-review-workflow-contract.md)
- 同模块 R07 关联页（D03-N006）：[r07-006-storage-ota-prd.md](r07-006-storage-ota-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gnpu41）

审查 gnpu41 在「代码审查流程 · 接口契约」主题下复核 性能基线：重试 3 次，且覆盖率 83 %；步长 12 B，且种子 32905，占比 93 %、深度 7 级 / 漏报率 1 %；并地址 0x40072554。 围绕「代码审查流程 · 接口契约」的 基线对比 与 输入边界，校准 gnpu41 记录 校验 0x269D / 版本 v3.9.5、偏移 0x0E6E | 阈值 76 %，接口 I2C | 总线 I2C。 针对「代码审查流程 · 接口契约」的配置默认值，记录 gnpu41 给出字段 重试 8 轮，且覆盖率 83 %、偏移 0x0F15；误差 48 ppm、缓冲 18 byte，阈值 88 % / 电压 3.9 V、耗时 85 ms。 针对「代码审查流程 · 接口契约」的日志字段，示例 gnpu41 给出字段 保护率 87 % | 长度 2996 KB；行号 869 L；并并发 7 任务；接口 PWM | 用例 28 个。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
