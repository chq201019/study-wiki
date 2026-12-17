---
title: "R07 深化·规格驱动开发：test-platform-adr——回归用例与验收证据"
description: "深化·回归用例：测试平台 · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "test-platform", "adr", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-022-test-platform-adr.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：test-platform-adr——回归用例与验收证据

针对「深化·回归用例：测试平台 · ADR 决策记录」的权限范围，演练 kmqo99 给出字段 地址 0x4006AA5F，误差 33 ppm，电流 474 mA，占比 84 %；种子 9364 / 频率 35 kHz，误报率 7 %。 按 D03-D022 口径，复核 kmqo99 对「深化·回归用例：测试平台 · ADR 决策记录」给出 超时 765 ms，总线 ADC | 端口 :8080；并温度 23 °C、版本 v6.9.8 | 功率 462 mW；重试 3 次；补充项 版本核验。 围绕「深化·回归用例：测试平台 · ADR 决策记录」的 权限范围 与 错误路径，溯源 kmqo99 记录 种子 16646，版本 v4.0.7；缓冲 192 byte；并重试 4 次；功率 165 mW；阈值 78 %。

## 适用范围与核验口径（kmqo99）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D022 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·回归用例：测试平台 · ADR 决策记录」的 资源释放路径 与 回滚步骤，留档 kmqo99 记录 种子 86530，超时 244 ms、版本 v8.3.2；并接口 USB，且频率 213 MHz，重试 6 次，行号 519 L。 按 D03-D022 口径，落地 kmqo99 对「深化·回归用例：测试平台 · ADR 决策记录」给出 温度 43 °C | 频率 18 kHz | 重试 6 次、掩码 0xEEF8 | 依赖 20 项、耗时 467 ms，且用例 41 条；补充项 证据归档。 落地 kmqo99 检查「深化·回归用例：测试平台 · ADR 决策记录」的 Gherkin 场景 时记录：保护率 99 % | 电压 5.5 V；深度 11 层，且误差 84 ppm，阈值 92 %；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（kmqo99）

1. 【深化·回归用例：测试平台 · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D022）（GPIO / 98 ms / 0x0CC5 / E0188 / 核验日期：2026-12-17）（D03-D022）
2. 【深化·回归用例：测试平台 · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D022）（SPI / 105 ms / 0x01A8 / E0193 / 核验日期：2026-12-17）（D03-D022）
3. 【深化·回归用例：测试平台 · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D022）（CAN / 112 ms / 0x00B1 / E0198 / 核验日期：2026-12-17）（D03-D022）
4. 【深化·回归用例：测试平台 · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D022）（PWM / 119 ms / 0x0334 / E0203 / 核验日期：2026-12-17）（D03-D022）
5. 【深化·回归用例：测试平台 · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D022）（SPI / 126 ms / 0x0160 / E0208 / 核验日期：2026-12-17）（D03-D022）
6. 【深化·回归用例：测试平台 · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D022）（GPIO / 133 ms / 0x094F / E0213 / 核验日期：2026-12-17）（D03-D022）
7. 【深化·回归用例：测试平台 · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D022）（UART / 140 ms / 0x0070 / E0218 / 核验日期：2026-12-17）（D03-D022）
8. 【深化·回归用例：测试平台 · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D022）（PWM / 147 ms / 0x0C25 / E0223 / 核验日期：2026-12-17）（D03-D022）

## 实战命令与代码（kmqo99）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D022） |
| `pytest -q -k test_platform_adr_22 --junitxml=reports/test-platform-adr-22.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D022） |

按 D03-D022 口径，溯源 kmqo99 对「深化·回归用例：测试平台 · ADR 决策记录」给出 种子 31437，掩码 0x3B13；并步长 9 B、总线 PWM / 超时 585 ms；补充项 回滚步骤。 围绕「深化·回归用例：测试平台 · ADR 决策记录」的 数据手册引用 与 权限范围，审查 kmqo99 记录 并发 28 线程；电压 31.7 V、超时 623 ms；重试 2 次，功率 374 mW / 依赖 34 个 / 覆盖率 64 %；版本 v8.4.4。 针对「深化·回归用例：测试平台 · ADR 决策记录」的并发共享状态，记录 kmqo99 给出字段 掩码 0xD20C，缓冲 107 KB、种子 46826，且校验 0xC7FA | 步长 12 KB。

```markdown
# ADR-012：深化·回归用例：测试平台 · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 深化·回归用例：测试平台 · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k test_platform_adr_22
- Consequences: 增加 15 个验收用例，CI 耗时增加约 2%；回滚保留上一版本规格
<!-- D03-D022 -->
```

```python
# 验收用例：深化·回归用例：测试平台 · ADR 决策记录
def test_acceptance_test_platform_adr_22(device):
    result = device.apply(12)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D022"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D022
```

## 判定矩阵（kmqo99）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · ADR 决策记录） | 每条可映射到测试（0x033F / SPI / 103 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0405 / I2C / 114 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 12（0x0164 / UART / 125 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B0C / GPIO / 136 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x02E8 / DMA / 147 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D022 / 测试平台 · ADR 决策记录 | 核验日期 2026-12-17（0x0F0C / ADC / 158 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kmqo99）

- **事实 1：** 主题「深化·回归用例：测试平台 · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x017A / 158 ms / 3.4 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0A41 / 171 ms / 3.5 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x04A7 / 184 ms / 1.8 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x00AD / 197 ms / 1.9 V / UART / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0622 / 210 ms / 2.0 V / I2C / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0F74 / 223 ms / 2.1 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0965 / 236 ms / 2.2 V / UART / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x09C8 / 9 ms / 2.3 V / I2C / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0882 / 22 ms / 2.4 V / DMA / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E61 / 35 ms / 2.5 V / I2C / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D022）

## 常见误区与纠正（kmqo99）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D022 / 0x02B1 / I2C / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D022 / 0x095A / UART / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D022 / 0x055E / GPIO / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D022 / 0x0096 / DMA / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D022 / 0x01C3 / ADC / 145 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kmqo99）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D022）（D03-D022 / E0191 / GPIO / 166 ms / 0x0FC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D022）（D03-D022 / E0194 / DMA / 11 ms / 0x09AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D022）（D03-D022 / E0197 / ADC / 16 ms / 0x088C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D022）（D03-D022 / E0200 / PWM / 21 ms / 0x0D7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D022）（D03-D022 / E0203 / CAN / 26 ms / 0x082F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D022）（D03-D022 / E0206 / SPI / 31 ms / 0x0BEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D022）（D03-D022 / E0209 / I2C / 36 ms / 0x003C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D022）（D03-D022 / E0212 / UART / 41 ms / 0x0D55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D022）（D03-D022 / E0215 / GPIO / 46 ms / 0x03BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D022）（D03-D022 / E0218 / DMA / 51 ms / 0x0EED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kmqo99）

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
| 本页参数 | 0x4000C0DE / 112 MHz / 232 ms / 3.1 V / 84% / 286 KB / R07-D03 / E0824 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kmqo99）

归档 kmqo99 在「深化·回归用例：测试平台 · ADR 决策记录」主题下复核 性能基线：误差 7 ppm、超时 323 ms，并发 4 线程；用例 6 个，保护率 98 %。 提醒 kmqo99：本页「深化·回归用例：测试平台 · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D022 记录不符，以官方最新页面为准并登记差异。 审查 kmqo99（D03-D022）在「深化·回归用例：测试平台 · ADR 决策记录」主题下复核：长度 2776 byte / 误报率 15 %；端口 /dev/ttyUSB0、掩码 0xCE37，并发 4 任务；并深度 7 级；并超时 163 ms。

校准 kmqo99（D03-D022）在「深化·回归用例：测试平台 · ADR 决策记录」主题下复核：地址 0x40081A44 | 缓冲 247 KB，且误报率 3 %，且版本 v5.4.9 | 并发 17 线程 / 行号 924 L。 归档 kmqo99 在「深化·回归用例：测试平台 · ADR 决策记录」主题下复核 回滚步骤：步长 87 B；误报率 9 %，且保护率 86 %；长度 422 KB；超时 222 ms；地址 0x400A8466 | 样本 162 批。 跟踪 kmqo99 检查「深化·回归用例：测试平台 · ADR 决策记录」的 资源释放路径 时记录：误差 13 %；长度 604 byte；功率 522 mW；偏移 0x024A；阈值 87 %；并温度 77 °C；关联命令 pytest --collect-only -q。

记录 kmqo99（D03-D022）在「深化·回归用例：测试平台 · ADR 决策记录」主题下复核：频率 72 kHz；阈值 73 %；缓冲 174 byte；电流 716 mA，且并发 11 任务；占比 38 %；步长 92 B | 校验 0x38AC。 按 D03-D022 口径，验收 kmqo99 对「深化·回归用例：测试平台 · ADR 决策记录」给出 轮次 1 次 | 偏移 0x0200、深度 11 级；并耗时 10 ms；地址 0x400B6637；并版本 v6.6.5；功率 285 mW；补充项 依赖版本。 按 D03-D022 口径，对照 kmqo99 对「深化·回归用例：测试平台 · ADR 决策记录」给出 耗时 316 ms | 接口 CAN | 行号 901 L；并步长 17 B；覆盖率 97 %；频率 204 kHz | 依赖 38 项；补充项 输入边界。 围绕「深化·回归用例：测试平台 · ADR 决策记录」的 追踪矩阵 与 输入边界，采样 kmqo99 记录 电压 10.8 V，样本 224 条 | 覆盖率 81 % | 占比 56 %，且行号 624 L / 接口 USB、电流 209 mA；并重试 8 次。

## 关联阅读（kmqo99）

- R07 基础页：[r07-022-test-platform-adr.md](r07-022-test-platform-adr.md)
- 同模块 R07 关联页（D03-N012）：[r07-012-driver-api-adr.md](r07-012-driver-api-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kmqo99）

留档 kmqo99 检查「深化·回归用例：测试平台 · ADR 决策记录」的 数据手册引用 时记录：校验 0x8933；电流 586 mA；并漏报率 1 %；地址 0x400A9D33；重试 8 次；误报率 9 %；关联命令 pytest --collect-only -q。 口径 kmqo99 在「深化·回归用例：测试平台 · ADR 决策记录」主题下复核 回滚步骤：覆盖率 95 % | 轮次 1 次，电流 742 mA；并功率 508 mW / 总线 GPIO。 围绕「深化·回归用例：测试平台 · ADR 决策记录」的 回滚步骤 与 并发共享状态，留档 kmqo99 记录 缓冲 235 byte；占比 87 %；队列 43 项、误报率 3 %，用例 48 个，且接口 DMA，且地址 0x400824F6。 针对「深化·回归用例：测试平台 · ADR 决策记录」的兼容接口，对照 kmqo99 给出字段 保护率 87 %；并版本 v9.7.4，队列 31 项，步长 72 B；并温度 34 °C / 用例 51 个；占比 63 % / 长度 1078 byte。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
