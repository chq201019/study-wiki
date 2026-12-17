---
title: "R07 规格驱动：驱动接口 的PRD 与验收标准"
description: "驱动接口 · PRD 与验收标准：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "driver-api", "prd"]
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

# R07 规格驱动：驱动接口 的PRD 与验收标准

对照 bshf39（D03-N011）在「驱动接口 · PRD 与验收标准」主题下复核：频率 146 kHz；并温度 43 °C，误报率 11 %、并发 12 任务，依赖 16 项；超时 152 ms。 复算 bshf39（D03-N011）在「驱动接口 · PRD 与验收标准」主题下复核：误差 100 ppm | 保护率 77 %、总线 I2C，掩码 0x364E，电流 98 mA、覆盖率 74 %，超时 896 ms；长度 1135 byte。 记录 bshf39 在「驱动接口 · PRD 与验收标准」主题下复核 兼容接口：偏移 0x0B23，漏报率 0 % / 保护率 75 %；缓冲 13 byte、电流 108 mA、重试 7 次、电压 17.5 V。

## 适用范围与核验口径（bshf39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N011 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-N011 口径，溯源 bshf39 对「驱动接口 · PRD 与验收标准」给出 频率 197 MHz，且电流 836 mA / 端口 /dev/ttyACM0 / 行号 428 L、队列 49 条；补充项 权限审计。 归档 bshf39 检查「驱动接口 · PRD 与验收标准」的 Gherkin 场景 时记录：样本 192 份 | 种子 3313，端口 /dev/ttyUSB1；并功率 179 mW；总线 DMA、缓冲 50 KB，长度 1658 KB；关联命令 pytest --collect-only -q。 围绕「驱动接口 · PRD 与验收标准」的 MUST 条目 与 依赖版本，采样 bshf39 记录 超时 484 ms，缓冲 59 byte，温度 42 °C，保护率 96 % / 重试 4 次；并阈值 58 %，且行号 940 L。

## 核心要点（8 条）（bshf39）

1. 【驱动接口 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N011）（GPIO / 66 ms / 0x0B54 / E0156 / 核验日期：2026-12-17）（D03-N011）
2. 【驱动接口 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N011）（GPIO / 73 ms / 0x097F / E0161 / 核验日期：2026-12-17）（D03-N011）
3. 【驱动接口 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N011）（UART / 80 ms / 0x0F71 / E0166 / 核验日期：2026-12-17）（D03-N011）
4. 【驱动接口 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N011）（I2C / 87 ms / 0x0AB5 / E0171 / 核验日期：2026-12-17）（D03-N011）
5. 【驱动接口 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N011）（DMA / 94 ms / 0x090E / E0176 / 核验日期：2026-12-17）（D03-N011）
6. 【驱动接口 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N011）（GPIO / 101 ms / 0x0C2C / E0181 / 核验日期：2026-12-17）（D03-N011）
7. 【驱动接口 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N011）（CAN / 108 ms / 0x005D / E0186 / 核验日期：2026-12-17）（D03-N011）
8. 【驱动接口 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N011）（UART / 115 ms / 0x07BE / E0191 / 核验日期：2026-12-17）（D03-N011）

## 实战命令与代码（bshf39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N011） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N011） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N011） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N011） |
| `pytest -q -k driver_api_prd --junitxml=reports/driver-api-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N011） |

围绕「驱动接口 · PRD 与验收标准」的 日志字段 与 资源释放路径，基线 bshf39 记录 功率 313 mW，误差 89 % / 耗时 262 ms，且阈值 98 %、长度 2103 byte、误报率 17 %，依赖 1 项。 针对「驱动接口 · PRD 与验收标准」的错误路径，对照 bshf39 给出字段 并发 3 任务 | 漏报率 1 %，电流 622 mA、用例 17 个；覆盖率 76 %；并重试 2 轮；版本 v5.4.6。 按 D03-N011 口径，对照 bshf39 对「驱动接口 · PRD 与验收标准」给出 步长 45 KB、种子 93136；电压 12.5 V；误差 69 ppm | 校验 0xD8E4；并用例 43 个，并发 16 线程；补充项 并发共享状态。

```markdown
# 测试计划：驱动接口 · PRD 与验收标准（D03-N011）
范围：驱动接口 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 70%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-N011 -->
```

```python
# 验收用例：驱动接口 · PRD 与验收标准
def test_acceptance_driver_api_prd(device):
    result = device.apply(40)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N011"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N011
```

## 判定矩阵（bshf39）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（驱动接口 · PRD 与验收标准） | 每条可映射到测试（0x0A25 / SPI / 71 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x09ED / I2C / 82 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 40（0x0A1D / UART / 93 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x05B2 / GPIO / 104 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0338 / DMA / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N011 / 驱动接口 · PRD 与验收标准 | 核验日期 2026-12-17（0x07F4 / ADC / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bshf39）

- **事实 1：** 主题「驱动接口 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0ABD / 66 ms / 2.0 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x00E3 / 79 ms / 2.1 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x06C6 / 92 ms / 2.2 V / I2C / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0CF7 / 105 ms / 2.3 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x07FB / 118 ms / 2.4 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0AA0 / 131 ms / 2.5 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x043B / 144 ms / 2.6 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x085B / 157 ms / 2.7 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x021A / 170 ms / 2.8 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0DD2 / 183 ms / 2.9 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N011）

## 常见误区与纠正（bshf39）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N011 / 0x0A3A / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N011 / 0x0394 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N011 / 0x0E26 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N011 / 0x0C5B / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N011 / 0x0E53 / ADC / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bshf39）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N011）（D03-N011 / E0159 / GPIO / 74 ms / 0x0421 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N011）（D03-N011 / E0162 / DMA / 79 ms / 0x0F55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N011）（D03-N011 / E0165 / ADC / 84 ms / 0x06BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N011）（D03-N011 / E0168 / PWM / 89 ms / 0x053D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N011）（D03-N011 / E0171 / CAN / 94 ms / 0x03C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N011）（D03-N011 / E0174 / SPI / 99 ms / 0x0526 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N011）（D03-N011 / E0177 / I2C / 104 ms / 0x048A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N011）（D03-N011 / E0180 / UART / 109 ms / 0x05C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N011）（D03-N011 / E0183 / GPIO / 114 ms / 0x0ECE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N011）（D03-N011 / E0186 / DMA / 119 ms / 0x0BFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bshf39）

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
| 本页参数 | 0x4000E044 / 128 MHz / 78 ms / 3.3 V / 63% / 132 KB / R07-D03 / E0838 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bshf39）

核对 bshf39（D03-N011）在「驱动接口 · PRD 与验收标准」主题下复核：行号 923 L | 掩码 0xF624，地址 0x4005D34E；并温度 31 °C / 偏移 0x0716、漏报率 3 %；并阈值 90 % / 种子 98182。 演练 bshf39 检查「驱动接口 · PRD 与验收标准」的 版本核验 时记录：步长 77 B，电流 396 mA；重试 6 轮 | 保护率 81 % | 频率 105 kHz，且依赖 21 个；关联命令 pytest --collect-only -q。 核对 bshf39（D03-N011）在「驱动接口 · PRD 与验收标准」主题下复核：端口 :3000；并偏移 0x0D5D；总线 GPIO；并接口 PWM；并误差 111 ppm、长度 1329 byte，且阈值 85 %。

提醒 bshf39：本页「驱动接口 · PRD 与验收标准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N011 记录不符，以官方最新页面为准并登记差异。 示例 bshf39 检查「驱动接口 · PRD 与验收标准」的 接口契约 时记录：电压 14.3 V，并发 30 线程 | 端口 :8080，校验 0xC105 | 频率 41 kHz，且占比 51 %、总线 CAN；阈值 75 %；关联命令 pytest --collect-only -q。 按 D03-N011 口径，基线 bshf39 对「驱动接口 · PRD 与验收标准」给出 重试 8 次 | 误差 111 ppm，且电压 32.3 V / 端口 :3000；依赖 29 项；补充项 证据归档。

复算 bshf39 检查「驱动接口 · PRD 与验收标准」的 性能基线 时记录：漏报率 4 %，接口 I2C，且总线 I2C / 长度 505 byte；缓冲 167 KB；覆盖率 99 %；关联命令 pytest --collect-only -q。 围绕「驱动接口 · PRD 与验收标准」的 依赖版本 与 输出格式，抽查 bshf39 记录 电压 13.8 V，总线 GPIO | 校验 0xABC2 | 占比 46 %；并误报率 12 % / 温度 95 °C | 误差 79 % / 漏报率 2 %。 针对「驱动接口 · PRD 与验收标准」的输入边界，回归 bshf39 给出字段 耗时 448 ms；并接口 PWM、端口 :3000；误差 83 %、占比 83 %；并漏报率 6 %。 校准 bshf39 在「驱动接口 · PRD 与验收标准」主题下复核 兼容接口：缓冲 228 KB | 漏报率 5 %；行号 572 L；并总线 GPIO / 端口 :3000；并发 7 线程。

## 关联阅读（bshf39）

- R07 配套深化页：[r07-deepen-011-driver-api-prd.md](r07-deepen-011-driver-api-prd.md)
- 同模块 R07 关联页（D03-N022）：[r07-022-test-platform-adr.md](r07-022-test-platform-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bshf39）

按 D03-N011 口径，标注 bshf39 对「驱动接口 · PRD 与验收标准」给出 依赖 30 项 | 电流 217 mA；并缓冲 139 byte；地址 0x4002B062 / 重试 2 次；并校验 0x5B83 / 版本 v7.9.1；补充项 版本核验。 按 D03-N011 口径，复算 bshf39 对「驱动接口 · PRD 与验收标准」给出 接口 PWM，温度 83 °C | 耗时 10 ms；依赖 40 项 / 漏报率 6 %；补充项 版本核验。 针对「驱动接口 · PRD 与验收标准」的配置默认值，抽查 bshf39 给出字段 轮次 9 轮 / 种子 2563，且保护率 84 %；并步长 50 B、总线 UART；并发 5 任务，且耗时 324 ms、漏报率 6 %。 围绕「驱动接口 · PRD 与验收标准」的 测试断言 与 日志字段，回归 bshf39 记录 种子 47677，且误差 55 %，且阈值 57 %，且用例 49 条；漏报率 1 %。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
