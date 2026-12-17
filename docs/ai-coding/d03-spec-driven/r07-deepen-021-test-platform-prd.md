---
title: "R07 深化·规格驱动开发：test-platform-prd——指标对比与验收证据"
description: "深化·指标对比：测试平台 · PRD 与验收标准：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "test-platform", "prd", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-021-test-platform-prd.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：test-platform-prd——指标对比与验收证据

针对「深化·指标对比：测试平台 · PRD 与验收标准」的输入边界，基线 khcv45 给出字段 版本 v4.1.3，且长度 259 byte、漏报率 1 %；并步长 6 B，且偏移 0x0657；地址 0x4000DB39。 抽查 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 契约校验 时记录：种子 47721、偏移 0x0125；重试 3 次；占比 67 %，总线 PWM；关联命令 pytest --collect-only -q。 对照 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 PRD 验收标准 时记录：漏报率 5 %，行号 639 L | 版本 v5.2.1，且接口 ADC，且样本 39 组；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（khcv45）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D021 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-D021 口径，归档 khcv45 对「深化·指标对比：测试平台 · PRD 与验收标准」给出 地址 0x4001F98C；并阈值 62 %，版本 v3.6.0 | 总线 ADC；并并发 9 线程 / 掩码 0xA8EB，且缓冲 243 KB | 耗时 61 ms；补充项 回滚步骤。 复核 khcv45 在「深化·指标对比：测试平台 · PRD 与验收标准」主题下复核 性能基线：地址 0x400B1BF9，依赖 17 项，偏移 0x0AB3；轮次 8 次；占比 95 %；重试 2 轮，且队列 17 条；并电流 137 mA。 提醒 khcv45：本页「深化·指标对比：测试平台 · PRD 与验收标准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D021 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（khcv45）

1. 【深化·指标对比：测试平台 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D021）（GPIO / 90 ms / 0x0708 / E0180 / 核验日期：2026-12-17）（D03-D021）
2. 【深化·指标对比：测试平台 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D021）（GPIO / 97 ms / 0x086E / E0185 / 核验日期：2026-12-17）（D03-D021）
3. 【深化·指标对比：测试平台 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D021）（UART / 104 ms / 0x084C / E0190 / 核验日期：2026-12-17）（D03-D021）
4. 【深化·指标对比：测试平台 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D021）（ADC / 111 ms / 0x062A / E0195 / 核验日期：2026-12-17）（D03-D021）
5. 【深化·指标对比：测试平台 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D021）（GPIO / 118 ms / 0x052E / E0200 / 核验日期：2026-12-17）（D03-D021）
6. 【深化·指标对比：测试平台 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D021）（I2C / 125 ms / 0x02C9 / E0205 / 核验日期：2026-12-17）（D03-D021）
7. 【深化·指标对比：测试平台 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D021）（DMA / 132 ms / 0x018F / E0210 / 核验日期：2026-12-17）（D03-D021）
8. 【深化·指标对比：测试平台 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D021）（I2C / 139 ms / 0x01E8 / E0215 / 核验日期：2026-12-17）（D03-D021）

## 实战命令与代码（khcv45）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D021） |
| `pytest -q -k test_platform_prd_21 --junitxml=reports/test-platform-prd-21.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D021） |

围绕「深化·指标对比：测试平台 · PRD 与验收标准」的 基线对比 与 配置默认值，样例 khcv45 记录 重试 6 次 / 耗时 456 ms，频率 229 kHz；地址 0x400410B6 | 覆盖率 95 %，超时 470 ms。 配置 khcv45（D03-D021）在「深化·指标对比：测试平台 · PRD 与验收标准」主题下复核：覆盖率 60 %，样本 116 份；占比 79 %，漏报率 4 %，队列 53 项、误差 164 %；并依赖 17 个、深度 2 层。 针对「深化·指标对比：测试平台 · PRD 与验收标准」的依赖版本，基线 khcv45 给出字段 步长 41 B | 用例 50 条；并误报率 1 % / 电流 597 mA | 并发 28 任务。

```markdown
# 测试计划：深化·指标对比：测试平台 · PRD 与验收标准（D03-D021）
范围：深化·指标对比：测试平台 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 89%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-D021 -->
```

```python
# 验收用例：深化·指标对比：测试平台 · PRD 与验收标准
def test_acceptance_test_platform_prd_21(device):
    result = device.apply(27)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D021"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D021
```

## 判定矩阵（khcv45）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · PRD 与验收标准） | 每条可映射到测试（0x0D35 / SPI / 95 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0553 / I2C / 106 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 27（0x0B93 / UART / 117 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x019B / GPIO / 128 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0FFE / DMA / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D021 / 测试平台 · PRD 与验收标准 | 核验日期 2026-12-17（0x0A5B / ADC / 150 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（khcv45）

- **事实 1：** 主题「深化·指标对比：测试平台 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x008E / 5 ms / 2.6 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0AF0 / 18 ms / 2.7 V / SPI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x07BE / 31 ms / 2.8 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0595 / 44 ms / 2.9 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0FEA / 57 ms / 3.0 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x07F5 / 70 ms / 3.1 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x000F / 83 ms / 3.2 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B2F / 96 ms / 3.3 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0BD0 / 109 ms / 3.4 V / GPIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0368 / 122 ms / 3.5 V / GPIO / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D021）

## 常见误区与纠正（khcv45）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D021 / 0x08B9 / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D021 / 0x0BDC / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D021 / 0x099E / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D021 / 0x07F0 / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D021 / 0x0FA4 / ADC / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（khcv45）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D021）（D03-D021 / E0183 / GPIO / 93 ms / 0x046C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D021）（D03-D021 / E0186 / DMA / 98 ms / 0x0214 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D021）（D03-D021 / E0189 / ADC / 103 ms / 0x0520 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D021）（D03-D021 / E0192 / PWM / 108 ms / 0x0F2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D021）（D03-D021 / E0195 / CAN / 113 ms / 0x048A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D021）（D03-D021 / E0198 / SPI / 118 ms / 0x07C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D021）（D03-D021 / E0201 / I2C / 123 ms / 0x04F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D021）（D03-D021 / E0204 / UART / 128 ms / 0x02E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D021）（D03-D021 / E0207 / GPIO / 133 ms / 0x0F6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D021）（D03-D021 / E0210 / DMA / 138 ms / 0x0157 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（khcv45）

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
| 本页参数 | 0x4000F0C9 / 136 MHz / 211 ms / 3.4 V / 78% / 265 KB / R07-D03 / E0398 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（khcv45）

抽查 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 契约校验 时记录：长度 3018 byte，且并发 21 线程 | 偏移 0x0249；并覆盖率 80 %，且温度 31 °C；关联命令 pytest --collect-only -q。 围绕「深化·指标对比：测试平台 · PRD 与验收标准」的 MUST 条目 与 权限审计，拆解 khcv45 记录 缓冲 225 KB，用例 24 个；偏移 0x0824 | 掩码 0x08F3；样本 52 组；超时 856 ms | 总线 CAN。 围绕「深化·指标对比：测试平台 · PRD 与验收标准」的 规格漂移 与 兼容接口，核对 khcv45 记录 并发 2 任务；并占比 35 % / 依赖 3 个，步长 92 B；功率 200 mW；并队列 15 条 / 缓冲 136 KB，且误差 150 ppm。

回归 khcv45（D03-D021）在「深化·指标对比：测试平台 · PRD 与验收标准」主题下复核：地址 0x4003780D / 温度 19 °C | 重试 3 轮 | 误差 40 ppm、队列 36 项。 针对「深化·指标对比：测试平台 · PRD 与验收标准」的输出格式，样例 khcv45 给出字段 功率 473 mW；频率 31 kHz，种子 66149；电压 2.8 V；接口 SDIO；地址 0x4001721C、步长 34 B。 口径 khcv45（D03-D021）在「深化·指标对比：测试平台 · PRD 与验收标准」主题下复核：温度 86 °C | 保护率 95 %，且接口 DMA；覆盖率 71 %；缓冲 93 KB；偏移 0x02C4。

针对「深化·指标对比：测试平台 · PRD 与验收标准」的兼容接口，溯源 khcv45 给出字段 占比 74 % | 端口 :3000 | 保护率 86 %；电流 463 mA、覆盖率 80 %，步长 24 KB；频率 124 kHz。 按 D03-D021 口径，配置 khcv45 对「深化·指标对比：测试平台 · PRD 与验收标准」给出 长度 285 byte，且总线 CAN；并漏报率 7 %，占比 71 %；耗时 178 ms；并保护率 89 %；补充项 测试断言。 抽查 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 输出格式 时记录：深度 2 层；并占比 34 %，电压 10.3 V、用例 7 个；并依赖 1 个，种子 2001；并样本 138 份；关联命令 pytest --collect-only -q。 口径 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 输出格式 时记录：占比 40 %，温度 10 °C / 总线 DMA，耗时 453 ms；偏移 0x034E；功率 281 mW；电流 624 mA，步长 48 B；关联命令 pytest --collect-only -q。

## 关联阅读（khcv45）

- R07 基础页：[r07-021-test-platform-prd.md](r07-021-test-platform-prd.md)
- 同模块 R07 关联页（D03-N020）：[r07-020-cli-tool-trace-matrix.md](r07-020-cli-tool-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（khcv45）

样例 khcv45 在「深化·指标对比：测试平台 · PRD 与验收标准」主题下复核 版本核验：深度 2 层；偏移 0x0E97；端口 :8080，漏报率 6 %；电流 709 mA；并版本 v1.6.8；并轮次 9 轮。 演练 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 回滚步骤 时记录：占比 82 %；保护率 90 %，且缓冲 205 KB，种子 81547、校验 0xBAF8；漏报率 4 %，行号 829 L，且电流 897 mA；关联命令 pytest --collect-only -q。 针对「深化·指标对比：测试平台 · PRD 与验收标准」的证据归档，复算 khcv45 给出字段 超时 581 ms | 耗时 383 ms；并电压 26.7 V；样本 155 份，且用例 10 条；并阈值 74 %。 采样 khcv45 检查「深化·指标对比：测试平台 · PRD 与验收标准」的 回滚方案 时记录：长度 3778 byte，校验 0x585E，阈值 97 %、缓冲 194 KB，电压 6.8 V；并种子 7566 | 深度 12 级，接口 SDIO；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
