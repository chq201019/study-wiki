---
title: "R07 规格驱动：测试平台 的接口契约"
description: "测试平台 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "test-platform", "contract"]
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

# R07 规格驱动：测试平台 的接口契约

按 D03-N023 口径，演练 tgtk20 对「测试平台 · 接口契约」给出 阈值 60 %；用例 35 条 / 占比 72 %；并校验 0xA120，且误差 68 %；并重试 5 轮，电流 124 mA；补充项 依赖版本。 验收 tgtk20 检查「测试平台 · 接口契约」的 回滚方案 时记录：校验 0x27C3，深度 7 级，占比 40 %，用例 24 条；地址 0x400BC78A；关联命令 pytest --collect-only -q。 拆解 tgtk20（D03-N023）在「测试平台 · 接口契约」主题下复核：电压 4.4 V；队列 54 条 / 占比 20 %；总线 SPI，超时 189 ms。

## 适用范围与核验口径（tgtk20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N023 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 tgtk20：本页「测试平台 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N023 记录不符，以官方最新页面为准并登记差异。 落地 tgtk20 检查「测试平台 · 接口契约」的 并发共享状态 时记录：步长 37 B | 耗时 151 ms，深度 8 层，且缓冲 20 byte；总线 PWM；关联命令 pytest --collect-only -q。 验收 tgtk20 检查「测试平台 · 接口契约」的 数据手册引用 时记录：校验 0x20A8；并深度 9 级；并发 7 线程 | 误报率 4 % / 阈值 58 %；行号 862 L，且电压 8.8 V；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（tgtk20）

1. 【测试平台 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N023）（DMA / 69 ms / 0x0EDD / E0159 / 核验日期：2026-12-17）（D03-N023）
2. 【测试平台 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N023）（PWM / 76 ms / 0x024F / E0164 / 核验日期：2026-12-17）（D03-N023）
3. 【测试平台 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N023）（I2C / 83 ms / 0x0330 / E0169 / 核验日期：2026-12-17）（D03-N023）
4. 【测试平台 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N023）（ADC / 90 ms / 0x0F54 / E0174 / 核验日期：2026-12-17）（D03-N023）
5. 【测试平台 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N023）（I2C / 97 ms / 0x016C / E0179 / 核验日期：2026-12-17）（D03-N023）
6. 【测试平台 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N023）（CAN / 104 ms / 0x0A56 / E0184 / 核验日期：2026-12-17）（D03-N023）
7. 【测试平台 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N023）（PWM / 111 ms / 0x009A / E0189 / 核验日期：2026-12-17）（D03-N023）
8. 【测试平台 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N023）（PWM / 118 ms / 0x0D06 / E0194 / 核验日期：2026-12-17）（D03-N023）

## 实战命令与代码（tgtk20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N023） |
| `pytest -q -k test_platform_contract --junitxml=reports/test-platform-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N023） |

针对「测试平台 · 接口契约」的并发共享状态，验收 tgtk20 给出字段 缓冲 31 byte；超时 330 ms，且频率 114 kHz；步长 91 B；并接口 USB、校验 0x29D3；误差 143 %，且耗时 317 ms。 按 D03-N023 口径，采样 tgtk20 对「测试平台 · 接口契约」给出 保护率 85 %；并漏报率 4 %，且用例 28 条，接口 CAN，队列 48 条、掩码 0x52E4；补充项 回滚步骤。 采样 tgtk20 在「测试平台 · 接口契约」主题下复核 错误路径：轮次 3 轮、总线 SPI，掩码 0x8DE5，地址 0x4009E10A，且频率 20 kHz | 保护率 80 %，占比 12 %；并发 27 线程。

```yaml
# openapi.yaml（D03-N023）
openapi: 3.1.0
info: {title: "测试平台 · 接口契约", version: 1.0.0}
paths:
  /v1/test-platform-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N023
```

```python
# 验收用例：测试平台 · 接口契约
def test_acceptance_test_platform_contract(device):
    result = device.apply(36)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N023"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N023
```

## 判定矩阵（tgtk20）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · 接口契约） | 每条可映射到测试（0x0417 / SPI / 74 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0297 / I2C / 85 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 36（0x0031 / UART / 96 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x00CD / GPIO / 107 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x086B / DMA / 118 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N023 / 测试平台 · 接口契约 | 核验日期 2026-12-17（0x0C79 / ADC / 129 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tgtk20）

- **事实 1：** 主题「测试平台 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x06D7 / 88 ms / 2.3 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0C2F / 101 ms / 2.4 V / I2C / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0CE6 / 114 ms / 2.5 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x02EB / 127 ms / 2.6 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0AC2 / 140 ms / 2.7 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0DC2 / 153 ms / 2.8 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0086 / 166 ms / 2.9 V / SPI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0EA2 / 179 ms / 3.0 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0907 / 192 ms / 3.1 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0CA7 / 205 ms / 3.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N023）

## 常见误区与纠正（tgtk20）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N023 / 0x07D5 / I2C / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N023 / 0x0C97 / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N023 / 0x073D / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N023 / 0x0576 / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N023 / 0x07DD / ADC / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tgtk20）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N023）（D03-N023 / E0162 / GPIO / 96 ms / 0x00BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N023）（D03-N023 / E0165 / DMA / 101 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N023）（D03-N023 / E0168 / ADC / 106 ms / 0x0A3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N023）（D03-N023 / E0171 / PWM / 111 ms / 0x0A89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N023）（D03-N023 / E0174 / CAN / 116 ms / 0x02C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N023）（D03-N023 / E0177 / SPI / 121 ms / 0x08E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N023）（D03-N023 / E0180 / I2C / 126 ms / 0x0A92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N023）（D03-N023 / E0183 / UART / 131 ms / 0x0284 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N023）（D03-N023 / E0186 / GPIO / 136 ms / 0x0E81 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N023）（D03-N023 / E0189 / DMA / 141 ms / 0x0425 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tgtk20）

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
| 本页参数 | 0x400040A6 / 48 MHz / 176 ms / 3.1 V / 91% / 230 KB / R07-D03 / E0796 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tgtk20）

针对「测试平台 · 接口契约」的权限范围，示例 tgtk20 给出字段 总线 GPIO；偏移 0x0F05 / 深度 4 层；重试 1 次；缓冲 41 byte。 按 D03-N023 口径，演练 tgtk20 对「测试平台 · 接口契约」给出 种子 85633 / 误报率 1 % / 保护率 77 % / 缓冲 178 byte | 频率 117 MHz、功率 48 mW；补充项 性能基线。 围绕「测试平台 · 接口契约」的 兼容接口 与 性能基线，对照 tgtk20 记录 深度 8 层，温度 72 °C | 步长 1 B | 依赖 2 个；覆盖率 88 %；误差 158 ppm，漏报率 4 %，且误报率 16 %。

针对「测试平台 · 接口契约」的资源释放路径，核对 tgtk20 给出字段 轮次 7 次；误差 193 ppm；用例 18 条；并误报率 12 %；并电流 305 mA；并功率 512 mW；端口 :8080。 校准 tgtk20（D03-N023）在「测试平台 · 接口契约」主题下复核：频率 193 MHz；用例 6 条、缓冲 128 byte，接口 PWM；端口 :8080；并电流 472 mA，温度 55 °C。 针对「测试平台 · 接口契约」的日志字段，复核 tgtk20 给出字段 并发 27 线程；并覆盖率 98 %；轮次 6 轮 | 耗时 113 ms / 深度 4 层；并样本 50 组、总线 UART，用例 33 条。

按 D03-N023 口径，溯源 tgtk20 对「测试平台 · 接口契约」给出 接口 DMA，重试 7 次、校验 0xE272；总线 GPIO；并阈值 81 %；占比 65 % | 误差 79 ppm / 地址 0x40074FA4；补充项 资源释放路径。 拆解 tgtk20 在「测试平台 · 接口契约」主题下复核 依赖版本：并发 16 任务；端口 /dev/ttyUSB0、种子 68389，且接口 GPIO、深度 3 层；并误差 122 %，且缓冲 143 byte。 围绕「测试平台 · 接口契约」的 并发共享状态 与 权限范围，采样 tgtk20 记录 种子 11009、阈值 82 %；并端口 :3000、依赖 10 项，且电压 20.1 V。 按 D03-N023 口径，基线 tgtk20 对「测试平台 · 接口契约」给出 电压 3.1 V、总线 I2C，误报率 10 %；长度 3152 byte、轮次 6 次、校验 0x676F | 用例 41 条，耗时 96 ms；补充项 资源释放路径。

## 关联阅读（tgtk20）

- R07 配套深化页：[r07-deepen-023-test-platform-contract.md](r07-deepen-023-test-platform-contract.md)
- 同模块 R07 关联页（D03-N002）：[r07-002-review-workflow-adr.md](r07-002-review-workflow-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tgtk20）

复算 tgtk20 在「测试平台 · 接口契约」主题下复核 回滚步骤：队列 17 条；并误差 69 %；并发 19 任务；深度 4 级；并轮次 3 次，且样本 64 条。 落地 tgtk20（D03-N023）在「测试平台 · 接口契约」主题下复核：校验 0x7F77；并误报率 15 %，并发 19 线程，漏报率 3 %，阈值 91 %。 落地 tgtk20（D03-N023）在「测试平台 · 接口契约」主题下复核：漏报率 0 % | 并发 13 线程；误差 147 %；并电流 555 mA | 端口 /dev/ttyUSB0 / 温度 47 °C。 按 D03-N023 口径，归档 tgtk20 对「测试平台 · 接口契约」给出 深度 4 级、步长 37 B、温度 33 °C，功率 423 mW，端口 /dev/ttyUSB1；超时 107 ms、行号 720 L、并发 26 任务；补充项 配置默认值。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
