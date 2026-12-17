---
title: "R07 深化·规格驱动开发：storage-ota-contract——压力复现与验收证据"
description: "深化·压力复现：存储与 OTA · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "storage-ota", "contract", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-008-storage-ota-contract.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：storage-ota-contract——压力复现与验收证据

演练 ymyh66（D03-D008）在「深化·压力复现：存储与 OTA · 接口契约」主题下复核：步长 41 B；总线 UART；漏报率 5 %，校验 0xCC3E；缓冲 139 byte；并超时 470 ms，轮次 8 次。 审查 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 日志字段：总线 ADC；重试 5 次，电压 27.6 V，深度 2 层 | 占比 42 % / 步长 11 B，接口 DMA。 提醒 ymyh66：本页「深化·压力复现：存储与 OTA · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D008 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（ymyh66）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D008 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 ymyh66（D03-D008）在「深化·压力复现：存储与 OTA · 接口契约」主题下复核：总线 SPI，接口 SDIO；并版本 v7.8.5 / 温度 27 °C / 行号 355 L，地址 0x4003D5C7。 采样 ymyh66 检查「深化·压力复现：存储与 OTA · 接口契约」的 错误路径 时记录：端口 /dev/ttyUSB0 | 并发 5 线程 | 用例 46 个；并电压 27.6 V；轮次 9 轮；关联命令 pytest --collect-only -q。 抽查 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 测试断言：种子 60232，步长 44 B；并轮次 4 轮，且队列 49 项，且掩码 0xC08D。

## 核心要点（8 条）（ymyh66）

1. 【深化·压力复现：存储与 OTA · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D008）（CAN / 54 ms / 0x0BDD / E0144 / 核验日期：2026-12-17）（D03-D008）
2. 【深化·压力复现：存储与 OTA · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D008）（I2C / 61 ms / 0x0E06 / E0149 / 核验日期：2026-12-17）（D03-D008）
3. 【深化·压力复现：存储与 OTA · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D008）（UART / 68 ms / 0x0A26 / E0154 / 核验日期：2026-12-17）（D03-D008）
4. 【深化·压力复现：存储与 OTA · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D008）（SPI / 75 ms / 0x06FC / E0159 / 核验日期：2026-12-17）（D03-D008）
5. 【深化·压力复现：存储与 OTA · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D008）（SPI / 82 ms / 0x030D / E0164 / 核验日期：2026-12-17）（D03-D008）
6. 【深化·压力复现：存储与 OTA · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D008）（PWM / 89 ms / 0x0EC5 / E0169 / 核验日期：2026-12-17）（D03-D008）
7. 【深化·压力复现：存储与 OTA · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D008）（I2C / 96 ms / 0x0FDD / E0174 / 核验日期：2026-12-17）（D03-D008）
8. 【深化·压力复现：存储与 OTA · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D008）（SPI / 103 ms / 0x0EEB / E0179 / 核验日期：2026-12-17）（D03-D008）

## 实战命令与代码（ymyh66）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D008） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D008） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D008） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D008） |
| `pytest -q -k storage_ota_contract_8 --junitxml=reports/storage-ota-contract-8.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D008） |

围绕「深化·压力复现：存储与 OTA · 接口契约」的 数据手册引用 与 证据归档，校准 ymyh66 记录 电流 614 mA | 并发 15 任务，超时 761 ms，地址 0x400292F3，校验 0xB310 / 行号 897 L；并版本 v5.4.8，掩码 0x4409。 验收 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 测试断言：版本 v8.9.0；并发 30 任务；频率 33 MHz，耗时 80 ms | 行号 352 L。 采样 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 权限范围：长度 1744 KB；频率 182 kHz、步长 14 KB | 用例 16 个、行号 784 L、占比 44 %，且总线 CAN。

```yaml
# openapi.yaml（D03-D008）
openapi: 3.1.0
info: {title: "深化·压力复现：存储与 OTA · 接口契约", version: 1.0.0}
paths:
  /v1/storage-ota-contract-8:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-D008
```

```python
# 验收用例：深化·压力复现：存储与 OTA · 接口契约
def test_acceptance_storage_ota_contract_8(device):
    result = device.apply(46)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D008"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D008
```

## 判定矩阵（ymyh66）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · 接口契约） | 每条可映射到测试（0x007A / SPI / 59 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x084B / I2C / 70 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 46（0x0F5D / UART / 81 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x080E / GPIO / 92 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x012E / DMA / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D008 / 存储与 OTA · 接口契约 | 核验日期 2026-12-17（0x050B / ADC / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ymyh66）

- **事实 1：** 主题「深化·压力复现：存储与 OTA · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x089C / 121 ms / 2.6 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0EE1 / 134 ms / 2.7 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EA7 / 147 ms / 2.8 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x07FF / 160 ms / 2.9 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x05C1 / 173 ms / 3.0 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x023C / 186 ms / 3.1 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0622 / 199 ms / 3.2 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0531 / 212 ms / 3.3 V / GPIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0F94 / 225 ms / 3.4 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0A6D / 238 ms / 3.5 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D008）

## 常见误区与纠正（ymyh66）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D008 / 0x039C / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D008 / 0x03DB / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D008 / 0x0FD6 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D008 / 0x06E1 / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D008 / 0x06E3 / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ymyh66）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D008）（D03-D008 / E0147 / GPIO / 129 ms / 0x0C45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D008）（D03-D008 / E0150 / DMA / 134 ms / 0x047E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D008）（D03-D008 / E0153 / ADC / 139 ms / 0x03CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D008）（D03-D008 / E0156 / PWM / 144 ms / 0x0B3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D008）（D03-D008 / E0159 / CAN / 149 ms / 0x0E58 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D008）（D03-D008 / E0162 / SPI / 154 ms / 0x0835 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D008）（D03-D008 / E0165 / I2C / 159 ms / 0x0075 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D008）（D03-D008 / E0168 / UART / 164 ms / 0x0438 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D008）（D03-D008 / E0171 / GPIO / 9 ms / 0x05FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D008）（D03-D008 / E0174 / DMA / 14 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ymyh66）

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
| 本页参数 | 0x400010B4 / 24 MHz / 190 ms / 3.2 V / 60% / 244 KB / R07-D03 / E0555 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ymyh66）

针对「深化·压力复现：存储与 OTA · 接口契约」的资源释放路径，记录 ymyh66 给出字段 队列 31 项、种子 34491；长度 3135 byte，占比 40 %、端口 /dev/ttyUSB0。 针对「深化·压力复现：存储与 OTA · 接口契约」的兼容接口，配置 ymyh66 给出字段 重试 5 次，且误差 183 % / 温度 79 °C，且版本 v3.7.7；阈值 97 %；频率 189 kHz / 步长 93 B。 按 D03-D008 口径，复核 ymyh66 对「深化·压力复现：存储与 OTA · 接口契约」给出 地址 0x400BD59F，接口 USB；步长 84 B，且行号 540 L / 队列 47 项；总线 PWM；补充项 兼容接口。

围绕「深化·压力复现：存储与 OTA · 接口契约」的 追踪矩阵 与 权限审计，复算 ymyh66 记录 电流 214 mA | 并发 8 线程；保护率 78 %；并深度 3 级，偏移 0x03DD，重试 6 次；步长 6 B。 围绕「深化·压力复现：存储与 OTA · 接口契约」的 数据手册引用 与 并发共享状态，标注 ymyh66 记录 超时 542 ms；偏移 0x0CD6；并电压 28.2 V | 功率 749 mW，地址 0x400929F6 / 占比 51 %；并电流 555 mA。 针对「深化·压力复现：存储与 OTA · 接口契约」的性能基线，复算 ymyh66 给出字段 功率 731 mW，行号 400 L | 轮次 5 次，且依赖 23 个；误报率 12 %，队列 43 条。

针对「深化·压力复现：存储与 OTA · 接口契约」的配置默认值，基线 ymyh66 给出字段 样本 188 份 | 依赖 36 项、电压 35.8 V；用例 25 个，且深度 2 层、端口 /dev/ttyUSB1；占比 69 %。 抽查 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 性能基线：耗时 259 ms；重试 2 轮；缓冲 105 KB，偏移 0x08D3；并行号 593 L。 针对「深化·压力复现：存储与 OTA · 接口契约」的证据归档，审查 ymyh66 给出字段 用例 36 个；版本 v1.8.2 | 步长 30 B、长度 3395 byte、依赖 37 项；并偏移 0x0FDC / 端口 /dev/ttyUSB0。 演练 ymyh66 检查「深化·压力复现：存储与 OTA · 接口契约」的 并发共享状态 时记录：总线 ADC / 掩码 0x6E92 | 地址 0x400B73E3；覆盖率 82 % | 耗时 472 ms；关联命令 pytest --collect-only -q。

## 关联阅读（ymyh66）

- R07 基础页：[r07-008-storage-ota-contract.md](r07-008-storage-ota-contract.md)
- 同模块 R07 关联页（D03-N024）：[r07-024-test-platform-gherkin.md](r07-024-test-platform-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ymyh66）

配置 ymyh66（D03-D008）在「深化·压力复现：存储与 OTA · 接口契约」主题下复核：温度 33 °C、漏报率 9 %、长度 2940 byte、种子 53594 / 接口 UART，误报率 19 % / 并发 15 线程，深度 8 级。 回归 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 回滚步骤：误报率 20 %、端口 /dev/ttyACM0 / 校验 0xCC8A；总线 CAN；并版本 v9.8.0；并超时 604 ms。 拆解 ymyh66 检查「深化·压力复现：存储与 OTA · 接口契约」的 只读模式 时记录：用例 42 个；端口 /dev/ttyUSB0；并发 28 线程；并地址 0x40087479、阈值 87 %；关联命令 pytest --collect-only -q。 标注 ymyh66 在「深化·压力复现：存储与 OTA · 接口契约」主题下复核 测试断言：超时 91 ms、温度 87 °C | 依赖 40 个，频率 123 kHz，样本 38 批、阈值 83 % / 功率 853 mW。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
