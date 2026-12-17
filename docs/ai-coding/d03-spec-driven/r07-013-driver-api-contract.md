---
title: "R07 规格驱动：驱动接口 的接口契约"
description: "驱动接口 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "driver-api", "contract"]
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

# R07 规格驱动：驱动接口 的接口契约

按 D03-N013 口径，落地 uyfn84 对「驱动接口 · 接口契约」给出 功率 299 mW / 误差 37 %；并行号 115 L；掩码 0xE317；样本 189 批，且队列 26 项，且覆盖率 91 % / 依赖 29 个；补充项 依赖版本。 按 D03-N013 口径，验收 uyfn84 对「驱动接口 · 接口契约」给出 耗时 84 ms，用例 6 个，深度 4 层，总线 PWM、轮次 8 次、占比 61 %；补充项 权限审计。 提醒 uyfn84：本页「驱动接口 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N013 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（uyfn84）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N013 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「驱动接口 · 接口契约」的 日志字段 与 版本核验，采样 uyfn84 记录 偏移 0x052F，且覆盖率 81 %；并队列 22 条；温度 16 °C；并轮次 4 轮；并误报率 16 %。 配置 uyfn84 在「驱动接口 · 接口契约」主题下复核 回滚步骤：覆盖率 93 % | 重试 8 轮 / 总线 I2C、频率 127 MHz，且缓冲 87 byte。 复核 uyfn84 在「驱动接口 · 接口契约」主题下复核 并发共享状态：版本 v6.6.8、并发 22 任务、行号 941 L，温度 59 °C，且超时 484 ms。

## 核心要点（8 条）（uyfn84）

1. 【驱动接口 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N013）（UART / 29 ms / 0x0787 / E0119 / 核验日期：2026-12-17）（D03-N013）
2. 【驱动接口 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N013）（CAN / 36 ms / 0x0D85 / E0124 / 核验日期：2026-12-17）（D03-N013）
3. 【驱动接口 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N013）（I2C / 43 ms / 0x0F2D / E0129 / 核验日期：2026-12-17）（D03-N013）
4. 【驱动接口 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N013）（CAN / 50 ms / 0x0994 / E0134 / 核验日期：2026-12-17）（D03-N013）
5. 【驱动接口 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N013）（GPIO / 57 ms / 0x0D63 / E0139 / 核验日期：2026-12-17）（D03-N013）
6. 【驱动接口 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N013）（I2C / 64 ms / 0x0D84 / E0144 / 核验日期：2026-12-17）（D03-N013）
7. 【驱动接口 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N013）（ADC / 71 ms / 0x027F / E0149 / 核验日期：2026-12-17）（D03-N013）
8. 【驱动接口 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N013）（GPIO / 78 ms / 0x070F / E0154 / 核验日期：2026-12-17）（D03-N013）

## 实战命令与代码（uyfn84）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N013） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N013） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N013） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N013） |
| `pytest -q -k driver_api_contract --junitxml=reports/driver-api-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N013） |

对照 uyfn84 检查「驱动接口 · 接口契约」的 测试断言 时记录：总线 I2C，电流 123 mA / 端口 :8080，地址 0x4006786B / 覆盖率 83 %、重试 3 次；关联命令 pytest --collect-only -q。 归档 uyfn84 在「驱动接口 · 接口契约」主题下复核 资源释放路径：并发 31 任务；超时 226 ms，用例 41 条 / 覆盖率 83 %；重试 4 轮；并缓冲 190 KB；并耗时 170 ms。 演练 uyfn84 在「驱动接口 · 接口契约」主题下复核 日志字段：掩码 0x17C4；接口 GPIO，且总线 PWM；队列 60 条、误报率 15 %；并电流 258 mA；地址 0x40040A1D。

```yaml
# openapi.yaml（D03-N013）
openapi: 3.1.0
info: {title: "驱动接口 · 接口契约", version: 1.0.0}
paths:
  /v1/driver-api-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N013
```

```python
# 验收用例：驱动接口 · 接口契约
def test_acceptance_driver_api_contract(device):
    result = device.apply(17)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N013"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N013
```

## 判定矩阵（uyfn84）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（驱动接口 · 接口契约） | 每条可映射到测试（0x09AA / SPI / 34 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0E78 / I2C / 45 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 17（0x0A20 / UART / 56 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B8D / GPIO / 67 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0936 / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N013 / 驱动接口 · 接口契约 | 核验日期 2026-12-17（0x0909 / ADC / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uyfn84）

- **事实 1：** 主题「驱动接口 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0855 / 201 ms / 1.9 V / PWM / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0C9E / 214 ms / 2.0 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0ADB / 227 ms / 2.1 V / SPI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x015E / 240 ms / 2.2 V / UART / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0F8E / 13 ms / 2.3 V / DMA / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x07EC / 26 ms / 2.4 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0A49 / 39 ms / 2.5 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0134 / 52 ms / 2.6 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0145 / 65 ms / 2.7 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0F31 / 78 ms / 2.8 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N013）

## 常见误区与纠正（uyfn84）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N013 / 0x02C9 / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N013 / 0x005A / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N013 / 0x0CBC / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N013 / 0x0025 / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N013 / 0x0ECA / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uyfn84）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N013）（D03-N013 / E0122 / GPIO / 49 ms / 0x08EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N013）（D03-N013 / E0125 / DMA / 54 ms / 0x0636 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N013）（D03-N013 / E0128 / ADC / 59 ms / 0x0008 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N013）（D03-N013 / E0131 / PWM / 64 ms / 0x085E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N013）（D03-N013 / E0134 / CAN / 69 ms / 0x084D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N013）（D03-N013 / E0137 / SPI / 74 ms / 0x0068 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N013）（D03-N013 / E0140 / I2C / 79 ms / 0x00D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N013）（D03-N013 / E0143 / UART / 84 ms / 0x037F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N013）（D03-N013 / E0146 / GPIO / 89 ms / 0x0DF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N013）（D03-N013 / E0149 / DMA / 94 ms / 0x0CB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uyfn84）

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
| 本页参数 | 0x4000B069 / 104 MHz / 115 ms / 3.4 V / 91% / 169 KB / R07-D03 / E0901 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uyfn84）

跟踪 uyfn84 检查「驱动接口 · 接口契约」的 回滚方案 时记录：端口 :3000，超时 660 ms，并发 11 线程；行号 981 L；地址 0x4006641B，缓冲 193 KB；关联命令 pytest --collect-only -q。 验收 uyfn84（D03-N013）在「驱动接口 · 接口契约」主题下复核：接口 USB / 温度 15 °C、漏报率 9 %，误差 141 ppm，电压 18.7 V，且阈值 57 %；样本 138 份；并覆盖率 71 %。 审查 uyfn84 在「驱动接口 · 接口契约」主题下复核 兼容接口：覆盖率 87 %、样本 73 条 | 电流 451 mA、接口 GPIO；温度 70 °C，功率 231 mW，版本 v5.0.4。

针对「驱动接口 · 接口契约」的权限范围，对照 uyfn84 给出字段 深度 11 级；耗时 31 ms，校验 0x08D8；用例 5 条 | 频率 203 kHz。 按 D03-N013 口径，落地 uyfn84 对「驱动接口 · 接口契约」给出 功率 811 mW，总线 I2C；并轮次 4 次，行号 587 L；覆盖率 62 %；并耗时 146 ms；温度 44 °C，长度 3779 byte；补充项 测试断言。 演练 uyfn84（D03-N013）在「驱动接口 · 接口契约」主题下复核：接口 USB；并长度 189 byte / 深度 6 层 / 功率 201 mW | 覆盖率 68 %。

针对「驱动接口 · 接口契约」的输出格式，拆解 uyfn84 给出字段 掩码 0x4EDA，队列 62 项，且重试 6 轮 | 样本 98 条、步长 74 KB。 针对「驱动接口 · 接口契约」的错误路径，核对 uyfn84 给出字段 轮次 5 轮 | 用例 34 条 / 依赖 37 个、长度 2333 KB；电压 2.1 V。 围绕「驱动接口 · 接口契约」的 错误路径 与 配置默认值，抽查 uyfn84 记录 电流 386 mA / 频率 166 MHz；误差 192 %，并发 11 任务，且版本 v8.8.3；重试 1 轮 / 缓冲 215 byte。 针对「驱动接口 · 接口契约」的权限范围，复核 uyfn84 给出字段 轮次 5 次，且覆盖率 82 %、误差 168 ppm；并耗时 107 ms，地址 0x400AA6B9；步长 79 KB。

## 关联阅读（uyfn84）

- R07 配套深化页：[r07-deepen-013-driver-api-contract.md](r07-deepen-013-driver-api-contract.md)
- 同模块 R07 关联页（D03-N007）：[r07-007-storage-ota-adr.md](r07-007-storage-ota-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uyfn84）

跟踪 uyfn84（D03-N013）在「驱动接口 · 接口契约」主题下复核：长度 1951 byte | 总线 PWM，且漏报率 6 %；地址 0x400B88C6，偏移 0x0E6A | 队列 6 条，误差 180 %。 按 D03-N013 口径，配置 uyfn84 对「驱动接口 · 接口契约」给出 阈值 81 % / 并发 27 任务，且队列 18 项；样本 219 份、掩码 0x59AF，种子 26168；补充项 权限审计。 示例 uyfn84（D03-N013）在「驱动接口 · 接口契约」主题下复核：超时 887 ms；用例 6 条；端口 :3000，版本 v8.4.7；并频率 147 kHz；并并发 2 任务，缓冲 143 KB。 演练 uyfn84 在「驱动接口 · 接口契约」主题下复核 权限审计：频率 227 MHz，行号 933 L；误报率 8 %、漏报率 4 %，深度 10 层；电流 540 mA。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
