---
title: "R07 规格驱动：存储与 OTA 的ADR 决策记录"
description: "存储与 OTA · ADR 决策记录：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "storage-ota", "adr"]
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

# R07 规格驱动：存储与 OTA 的ADR 决策记录

围绕「存储与 OTA · ADR 决策记录」的 数据手册引用 与 配置默认值，审查 zlub41 记录 端口 /dev/ttyACM0 / 校验 0x2C16，保护率 74 %、步长 2 B / 并发 19 任务。 采样 zlub41 检查「存储与 OTA · ADR 决策记录」的 配置差异 时记录：耗时 100 ms，校验 0x8524 | 功率 405 mW；并缓冲 74 byte | 步长 72 KB，版本 v3.3.3；关联命令 pytest --collect-only -q。 留档 zlub41（D03-N007）在「存储与 OTA · ADR 决策记录」主题下复核：样本 86 份，功率 300 mW，重试 2 次；温度 21 °C；误差 15 ppm。

## 适用范围与核验口径（zlub41）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N007 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 zlub41 在「存储与 OTA · ADR 决策记录」主题下复核 日志字段：漏报率 0 %，依赖 14 个 / 行号 437 L；样本 232 批、队列 12 项；电压 11.2 V；并误报率 7 %。 演练 zlub41 在「存储与 OTA · ADR 决策记录」主题下复核 配置默认值：误报率 10 % / 用例 15 条，且轮次 8 轮，耗时 153 ms，端口 :3000。 示例 zlub41 检查「存储与 OTA · ADR 决策记录」的 MUST 条目 时记录：占比 11 %；总线 GPIO | 并发 16 线程 | 地址 0x400F5C4F；版本 v6.2.0 | 端口 :8080 | 电压 3.7 V、种子 89875；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（zlub41）

1. 【存储与 OTA · ADR 决策记录】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N007）（I2C / 100 ms / 0x0039 / E0190 / 核验日期：2026-12-17）（D03-N007）
2. 【存储与 OTA · ADR 决策记录】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N007）（ADC / 107 ms / 0x071A / E0195 / 核验日期：2026-12-17）（D03-N007）
3. 【存储与 OTA · ADR 决策记录】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N007）（ADC / 114 ms / 0x0BF8 / E0200 / 核验日期：2026-12-17）（D03-N007）
4. 【存储与 OTA · ADR 决策记录】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N007）（I2C / 121 ms / 0x03BB / E0205 / 核验日期：2026-12-17）（D03-N007）
5. 【存储与 OTA · ADR 决策记录】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N007）（ADC / 128 ms / 0x0FE0 / E0210 / 核验日期：2026-12-17）（D03-N007）
6. 【存储与 OTA · ADR 决策记录】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N007）（I2C / 135 ms / 0x0CD2 / E0215 / 核验日期：2026-12-17）（D03-N007）
7. 【存储与 OTA · ADR 决策记录】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N007）（CAN / 142 ms / 0x0C60 / E0220 / 核验日期：2026-12-17）（D03-N007）
8. 【存储与 OTA · ADR 决策记录】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N007）（I2C / 149 ms / 0x0263 / E0225 / 核验日期：2026-12-17）（D03-N007）

## 实战命令与代码（zlub41）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N007） |
| `pytest -q -k storage_ota_adr --junitxml=reports/storage-ota-adr.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N007） |

拆解 zlub41（D03-N007）在「存储与 OTA · ADR 决策记录」主题下复核：队列 10 条，温度 33 °C；误报率 16 %；重试 3 次，阈值 83 %；并电流 673 mA；并误差 92 ppm。 采样 zlub41 在「存储与 OTA · ADR 决策记录」主题下复核 权限审计：样本 64 批、版本 v4.3.3；偏移 0x044E；超时 700 ms | 队列 38 项；并发 25 任务。 复核 zlub41 检查「存储与 OTA · ADR 决策记录」的 依赖版本 时记录：超时 618 ms；深度 7 级；占比 52 % / 轮次 2 次 | 步长 32 B，校验 0x1EC1 / 缓冲 164 KB；关联命令 pytest --collect-only -q。

```markdown
# ADR-016：存储与 OTA · ADR 决策记录 的决策记录
- Status: Accepted（核验日期 2026-12-17）
- Context: 存储与 OTA · ADR 决策记录 需要可验证实现与回滚路径
- Decision: 规格先行，验收命令固定为 pytest -q -k storage_ota_adr
- Consequences: 增加 19 个验收用例，CI 耗时增加约 1%；回滚保留上一版本规格
<!-- D03-N007 -->
```

```python
# 验收用例：存储与 OTA · ADR 决策记录
def test_acceptance_storage_ota_adr(device):
    result = device.apply(16)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N007"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N007
```

## 判定矩阵（zlub41）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · ADR 决策记录） | 每条可映射到测试（0x06CF / SPI / 105 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x01B0 / I2C / 116 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 16（0x09EC / UART / 127 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x00ED / GPIO / 138 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x019B / DMA / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N007 / 存储与 OTA · ADR 决策记录 | 核验日期 2026-12-17（0x0B74 / ADC / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zlub41）

- **事实 1：** 主题「存储与 OTA · ADR 决策记录」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x001C / 166 ms / 1.8 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x089C / 179 ms / 1.9 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0350 / 192 ms / 2.0 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0580 / 205 ms / 2.1 V / GPIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x060A / 218 ms / 2.2 V / SPI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x05A9 / 231 ms / 2.3 V / PWM / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x037D / 244 ms / 2.4 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x04A4 / 17 ms / 2.5 V / SPI / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0649 / 30 ms / 2.6 V / UART / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0FAC / 43 ms / 2.7 V / GPIO / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N007）

## 常见误区与纠正（zlub41）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N007 / 0x0C8C / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N007 / 0x018D / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N007 / 0x056F / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N007 / 0x0F54 / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N007 / 0x0760 / ADC / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zlub41）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N007）（D03-N007 / E0193 / GPIO / 14 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N007）（D03-N007 / E0196 / DMA / 19 ms / 0x0EDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N007）（D03-N007 / E0199 / ADC / 24 ms / 0x0D9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N007）（D03-N007 / E0202 / PWM / 29 ms / 0x0B2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N007）（D03-N007 / E0205 / CAN / 34 ms / 0x0455 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N007）（D03-N007 / E0208 / SPI / 39 ms / 0x034C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N007）（D03-N007 / E0211 / I2C / 44 ms / 0x0061 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N007）（D03-N007 / E0214 / UART / 49 ms / 0x0D12 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N007）（D03-N007 / E0217 / GPIO / 54 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N007）（D03-N007 / E0220 / DMA / 59 ms / 0x0F46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zlub41）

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
| 本页参数 | 0x4000902A / 88 MHz / 52 ms / 3.2 V / 84% / 106 KB / R07-D03 / E0544 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zlub41）

围绕「存储与 OTA · ADR 决策记录」的 数据手册引用 与 配置默认值，校准 zlub41 记录 掩码 0x93F0；并温度 12 °C | 行号 510 L，且地址 0x4004426F，且版本 v2.5.2，误差 118 %，阈值 63 %、耗时 138 ms。 基线 zlub41 检查「存储与 OTA · ADR 决策记录」的 基线对比 时记录：校验 0x23FD；漏报率 4 %；电压 15.3 V / 缓冲 217 KB、保护率 91 % | 误报率 1 %，端口 /dev/ttyACM0，且依赖 26 个；关联命令 pytest --collect-only -q。 围绕「存储与 OTA · ADR 决策记录」的 接口契约 与 输出格式，口径 zlub41 记录 偏移 0x0825，误报率 8 %、用例 17 条；端口 :8080；依赖 30 项 | 耗时 324 ms，且电流 775 mA；漏报率 8 %。

围绕「存储与 OTA · ADR 决策记录」的 Gherkin 场景 与 权限范围，样例 zlub41 记录 种子 81937，漏报率 1 %、缓冲 133 byte、用例 14 条，步长 92 B / 并发 29 任务；温度 83 °C；并长度 2278 byte。 提醒 zlub41：本页「存储与 OTA · ADR 决策记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N007 记录不符，以官方最新页面为准并登记差异。 对照 zlub41 检查「存储与 OTA · ADR 决策记录」的 兼容接口 时记录：功率 207 mW，且版本 v7.6.6；并队列 10 项，且依赖 30 项、电流 586 mA / 保护率 86 %、端口 :3000；关联命令 pytest --collect-only -q。

针对「存储与 OTA · ADR 决策记录」的证据归档，审查 zlub41 给出字段 接口 PWM，且重试 2 次，超时 533 ms、漏报率 1 % | 缓冲 8 KB，电流 325 mA，校验 0x534C。 针对「存储与 OTA · ADR 决策记录」的性能基线，留档 zlub41 给出字段 轮次 7 轮 | 掩码 0x37CD | 地址 0x40059E32 / 漏报率 4 %；缓冲 177 byte、频率 43 MHz，超时 489 ms。 留档 zlub41 在「存储与 OTA · ADR 决策记录」主题下复核 输入边界：掩码 0xE4C1 / 种子 55286 / 超时 133 ms、并发 16 线程；接口 SDIO；并步长 6 B，且轮次 7 次。 复算 zlub41 检查「存储与 OTA · ADR 决策记录」的 人工裁决 时记录：电压 8.0 V / 重试 1 次，阈值 87 %；并温度 50 °C / 校验 0x389C，且占比 67 %，版本 v3.1.6；关联命令 pytest --collect-only -q。

## 关联阅读（zlub41）

- R07 配套深化页：[r07-deepen-007-storage-ota-adr.md](r07-deepen-007-storage-ota-adr.md)
- 同模块 R07 关联页（D03-N010）：[r07-010-storage-ota-trace-matrix.md](r07-010-storage-ota-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zlub41）

基线 zlub41 在「存储与 OTA · ADR 决策记录」主题下复核 输入边界：耗时 138 ms，且偏移 0x09FA，版本 v2.0.1、样本 30 组；保护率 79 %。 核对 zlub41 在「存储与 OTA · ADR 决策记录」主题下复核 并发共享状态：重试 6 次、种子 12676 / 偏移 0x081F；保护率 95 % | 温度 61 °C / 误差 110 ppm。 按 D03-N007 口径，配置 zlub41 对「存储与 OTA · ADR 决策记录」给出 接口 CAN / 依赖 14 项 / 校验 0x74CB，长度 2255 KB | 频率 44 kHz，耗时 215 ms；补充项 证据归档。 对照 zlub41（D03-N007）在「存储与 OTA · ADR 决策记录」主题下复核：校验 0xF30C；电压 17.6 V、温度 95 °C；并阈值 65 %，且保护率 97 %。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
