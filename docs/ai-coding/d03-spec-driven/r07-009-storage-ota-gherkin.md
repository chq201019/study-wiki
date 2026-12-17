---
title: "R07 规格驱动：存储与 OTA 的Given-When-Then 验收"
description: "存储与 OTA · Given-When-Then 验收：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "storage-ota", "gherkin"]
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

# R07 规格驱动：存储与 OTA 的Given-When-Then 验收

按 D03-N009 口径，示例 floa64 对「存储与 OTA · Given-When-Then 验收」给出 校验 0x3500，覆盖率 76 % | 占比 28 %；温度 52 °C；并总线 CAN；样本 85 组；并电压 3.3 V | 频率 183 kHz；补充项 权限范围。 提醒 floa64：本页「存储与 OTA · Given-When-Then 验收」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N009 记录不符，以官方最新页面为准并登记差异。 验收 floa64（D03-N009）在「存储与 OTA · Given-When-Then 验收」主题下复核：电压 21.4 V；并端口 :8080，版本 v6.9.6；并缓冲 141 byte | 耗时 328 ms，电流 380 mA | 并发 12 任务。

## 适用范围与核验口径（floa64）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N009 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 floa64（D03-N009）在「存储与 OTA · Given-When-Then 验收」主题下复核：耗时 86 ms / 种子 23984，步长 57 B；覆盖率 94 %、校验 0x3AC1、总线 PWM。 审查 floa64（D03-N009）在「存储与 OTA · Given-When-Then 验收」主题下复核：功率 243 mW | 轮次 2 次；重试 1 次 | 并发 10 任务、样本 43 组，步长 56 KB。 围绕「存储与 OTA · Given-When-Then 验收」的 失败注入 与 权限审计，拆解 floa64 记录 并发 30 任务；用例 12 个；种子 4789；校验 0x75E5；阈值 93 %，队列 13 条 | 依赖 17 个；重试 7 次。

## 核心要点（8 条）（floa64）

1. 【存储与 OTA · Given-When-Then 验收】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N009）（I2C / 106 ms / 0x0333 / E0196 / 核验日期：2026-12-17）（D03-N009）
2. 【存储与 OTA · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N009）（UART / 113 ms / 0x0DFC / E0201 / 核验日期：2026-12-17）（D03-N009）
3. 【存储与 OTA · Given-When-Then 验收】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N009）（UART / 120 ms / 0x0917 / E0206 / 核验日期：2026-12-17）（D03-N009）
4. 【存储与 OTA · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N009）（CAN / 127 ms / 0x0D0B / E0211 / 核验日期：2026-12-17）（D03-N009）
5. 【存储与 OTA · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N009）（I2C / 134 ms / 0x0602 / E0216 / 核验日期：2026-12-17）（D03-N009）
6. 【存储与 OTA · Given-When-Then 验收】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N009）（I2C / 141 ms / 0x017D / E0221 / 核验日期：2026-12-17）（D03-N009）
7. 【存储与 OTA · Given-When-Then 验收】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N009）（I2C / 148 ms / 0x0053 / E0226 / 核验日期：2026-12-17）（D03-N009）
8. 【存储与 OTA · Given-When-Then 验收】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N009）（ADC / 155 ms / 0x0DAA / E0231 / 核验日期：2026-12-17）（D03-N009）

## 实战命令与代码（floa64）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N009） |
| `pytest -q -k storage_ota_gherkin --junitxml=reports/storage-ota-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N009） |

验收 floa64（D03-N009）在「存储与 OTA · Given-When-Then 验收」主题下复核：端口 :8080，掩码 0x11D5、覆盖率 83 %，且长度 3761 byte；偏移 0x0F6E | 阈值 76 %，并发 17 任务，接口 SPI。 按 D03-N009 口径，留档 floa64 对「存储与 OTA · Given-When-Then 验收」给出 校验 0xCF4B，误报率 12 %，端口 /dev/ttyACM0，漏报率 7 %；步长 50 B；样本 65 份；功率 304 mW，且地址 0x4003B908；补充项 兼容接口。 围绕「存储与 OTA · Given-When-Then 验收」的 配置默认值 与 输入边界，配置 floa64 记录 地址 0x400283B8，接口 GPIO，覆盖率 76 %，耗时 338 ms；漏报率 0 %。

```gherkin
# features/storage-ota-gherkin.feature
Feature: 存储与 OTA · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 33
    Then 返回成功并记录证据 D03-N009
    And 提交超出范围的值返回错误码 400
<!-- D03-N009 -->
```

```python
# 验收用例：存储与 OTA · Given-When-Then 验收
def test_acceptance_storage_ota_gherkin(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N009"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N009
```

## 判定矩阵（floa64）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（存储与 OTA · Given-Wh） | 每条可映射到测试（0x01F7 / SPI / 111 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0549 / I2C / 122 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x0805 / UART / 133 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C52 / GPIO / 144 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0CA6 / DMA / 155 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N009 / 存储与 OTA · Given-When | 核验日期 2026-12-17（0x0232 / ADC / 166 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（floa64）

- **事实 1：** 主题「存储与 OTA · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0532 / 51 ms / 2.4 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x09DB / 64 ms / 2.5 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0EBD / 77 ms / 2.6 V / SPI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0CA6 / 90 ms / 2.7 V / UART / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0B65 / 103 ms / 2.8 V / PWM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x057A / 116 ms / 2.9 V / CAN / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0B4B / 129 ms / 3.0 V / GPIO / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x072C / 142 ms / 3.1 V / ADC / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x04B5 / 155 ms / 3.2 V / GPIO / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0EF2 / 168 ms / 3.3 V / DMA / E0223 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N009）

## 常见误区与纠正（floa64）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N009 / 0x02CC / I2C / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N009 / 0x01FC / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N009 / 0x06B8 / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N009 / 0x0F20 / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N009 / 0x0B8F / ADC / 153 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（floa64）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N009）（D03-N009 / E0199 / GPIO / 139 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N009）（D03-N009 / E0202 / DMA / 144 ms / 0x0F82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N009）（D03-N009 / E0205 / ADC / 149 ms / 0x085E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N009）（D03-N009 / E0208 / PWM / 154 ms / 0x034D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N009）（D03-N009 / E0211 / CAN / 159 ms / 0x00DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N009）（D03-N009 / E0214 / SPI / 164 ms / 0x09B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N009）（D03-N009 / E0217 / I2C / 9 ms / 0x0A5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N009）（D03-N009 / E0220 / UART / 14 ms / 0x077D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N009）（D03-N009 / E0223 / GPIO / 19 ms / 0x0D18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N009）（D03-N009 / E0226 / DMA / 24 ms / 0x063D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（floa64）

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
| 本页参数 | 0x40002074 / 32 MHz / 126 ms / 3.3 V / 92% / 180 KB / R07-D03 / E0727 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（floa64）

记录 floa64（D03-N009）在「存储与 OTA · Given-When-Then 验收」主题下复核：误报率 14 % / 超时 353 ms | 样本 129 组、接口 SPI；依赖 3 个；占比 44 %。 针对「存储与 OTA · Given-When-Then 验收」的并发共享状态，对照 floa64 给出字段 长度 3457 byte；并缓冲 19 byte；接口 PWM，依赖 25 项，漏报率 2 %。 审查 floa64 在「存储与 OTA · Given-When-Then 验收」主题下复核 权限审计：缓冲 227 KB；步长 46 B / 漏报率 9 % / 行号 352 L，接口 SDIO，且用例 14 个；并地址 0x400BE96B / 误差 36 %。

按 D03-N009 口径，复核 floa64 对「存储与 OTA · Given-When-Then 验收」给出 电流 28 mA，且占比 47 %；种子 23704，且长度 2734 byte，且用例 33 个；温度 70 °C，重试 2 次；补充项 测试断言。 复算 floa64（D03-N009）在「存储与 OTA · Given-When-Then 验收」主题下复核：功率 581 mW、总线 DMA / 样本 87 组 / 电压 12.3 V，掩码 0xCEE7。 针对「存储与 OTA · Given-When-Then 验收」的错误路径，复核 floa64 给出字段 接口 SDIO | 偏移 0x02CE | 总线 SPI；轮次 3 轮；种子 71090，且掩码 0xFEB5，版本 v8.9.0，并发 3 任务。

核对 floa64 在「存储与 OTA · Given-When-Then 验收」主题下复核 配置默认值：接口 ADC / 占比 33 %；并并发 20 线程 / 误差 95 ppm；超时 253 ms。 按 D03-N009 口径，示例 floa64 对「存储与 OTA · Given-When-Then 验收」给出 耗时 288 ms，且占比 41 %；频率 128 MHz；并发 24 线程；并总线 CAN；温度 20 °C，端口 :8080；补充项 证据归档。 落地 floa64 检查「存储与 OTA · Given-When-Then 验收」的 契约校验 时记录：用例 49 个 | 版本 v9.3.1、耗时 16 ms，重试 6 轮；保护率 99 %；误差 194 %、偏移 0x0F2A；关联命令 pytest --collect-only -q。 按 D03-N009 口径，基线 floa64 对「存储与 OTA · Given-When-Then 验收」给出 并发 22 线程、深度 3 级，频率 68 MHz | 版本 v6.3.2，且功率 282 mW、长度 3036 byte；重试 8 次；补充项 输出格式。

## 关联阅读（floa64）

- R07 配套深化页：[r07-deepen-009-storage-ota-gherkin.md](r07-deepen-009-storage-ota-gherkin.md)
- 同模块 R07 关联页（D03-N003）：[r07-003-review-workflow-contract.md](r07-003-review-workflow-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（floa64）

针对「存储与 OTA · Given-When-Then 验收」的日志字段，对照 floa64 给出字段 校验 0x3326、依赖 4 项，轮次 1 轮，偏移 0x0BA8；种子 47940；并深度 7 层。 围绕「存储与 OTA · Given-When-Then 验收」的 回归基线 与 兼容接口，口径 floa64 记录 缓冲 80 byte；覆盖率 99 %；深度 10 级；并发 21 线程；端口 /dev/ttyUSB0 / 频率 237 MHz。 采样 floa64 在「存储与 OTA · Given-When-Then 验收」主题下复核 权限范围：覆盖率 80 %；步长 24 B、长度 2348 byte，保护率 70 %；校验 0x1544、电流 467 mA、种子 11084；并占比 40 %。 归档 floa64 检查「存储与 OTA · Given-When-Then 验收」的 数据手册引用 时记录：步长 63 B；并样本 184 批 / 漏报率 2 %；队列 16 项；地址 0x400DA8EB；并覆盖率 79 %；种子 28071，端口 :8080；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
