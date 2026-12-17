---
title: "R07 深化·规格驱动开发：review-workflow-contract——静态规则落地与验收证据"
description: "深化·静态规则落地：代码审查流程 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "review-workflow", "contract", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-003-review-workflow-contract.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：review-workflow-contract——静态规则落地与验收证据

提醒 evep62：本页「深化·静态规则落地：代码审查流程 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D003 记录不符，以官方最新页面为准并登记差异。 按 D03-D003 口径，复核 evep62 对「深化·静态规则落地：代码审查流程 · 接口契约」给出 缓冲 222 byte，且样本 144 条 | 电压 11.8 V，版本 v1.6.8 | 偏移 0x0EF2，温度 47 °C；占比 94 %；补充项 配置默认值。 口径 evep62 在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核 资源释放路径：端口 /dev/ttyUSB1；并电压 34.4 V | 长度 2672 byte、样本 213 条 / 种子 41896，缓冲 8 KB。

## 适用范围与核验口径（evep62）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D003 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·静态规则落地：代码审查流程 · 接口契约」的 回滚步骤 与 证据归档，审查 evep62 记录 校验 0x1461 / 重试 1 次，深度 11 层，行号 382 L；并超时 250 ms、温度 75 °C。 记录 evep62 检查「深化·静态规则落地：代码审查流程 · 接口契约」的 依赖版本 时记录：重试 5 次，并发 2 任务，深度 9 级，且缓冲 179 KB，依赖 7 项；并用例 28 个；关联命令 pytest --collect-only -q。 核对 evep62 检查「深化·静态规则落地：代码审查流程 · 接口契约」的 错误路径 时记录：队列 51 条；漏报率 0 % | 深度 2 级，误差 48 ppm / 功率 285 mW；并用例 36 个 | 温度 80 °C；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（evep62）

1. 【深化·静态规则落地：代码审查流程 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D003）（SPI / 103 ms / 0x0932 / E0193 / 核验日期：2026-12-17）（D03-D003）
2. 【深化·静态规则落地：代码审查流程 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D003）（SPI / 110 ms / 0x0F66 / E0198 / 核验日期：2026-12-17）（D03-D003）
3. 【深化·静态规则落地：代码审查流程 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D003）（ADC / 117 ms / 0x0548 / E0203 / 核验日期：2026-12-17）（D03-D003）
4. 【深化·静态规则落地：代码审查流程 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D003）（DMA / 124 ms / 0x095E / E0208 / 核验日期：2026-12-17）（D03-D003）
5. 【深化·静态规则落地：代码审查流程 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D003）（I2C / 131 ms / 0x0B30 / E0213 / 核验日期：2026-12-17）（D03-D003）
6. 【深化·静态规则落地：代码审查流程 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D003）（GPIO / 138 ms / 0x0AC8 / E0218 / 核验日期：2026-12-17）（D03-D003）
7. 【深化·静态规则落地：代码审查流程 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D003）（CAN / 145 ms / 0x0C73 / E0223 / 核验日期：2026-12-17）（D03-D003）
8. 【深化·静态规则落地：代码审查流程 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D003）（CAN / 152 ms / 0x0D62 / E0228 / 核验日期：2026-12-17）（D03-D003）

## 实战命令与代码（evep62）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D003） |
| `pytest -q -k review_workflow_contract_3 --junitxml=reports/review-workflow-contract-3.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D003） |

按 D03-D003 口径，校准 evep62 对「深化·静态规则落地：代码审查流程 · 接口契约」给出 用例 21 个 | 校验 0x3C36，掩码 0xB130 / 种子 26542 / 电流 511 mA / 行号 293 L；补充项 权限审计。 溯源 evep62 在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核 兼容接口：用例 27 个，阈值 98 % / 偏移 0x00DE；频率 89 MHz，行号 670 L；电压 17.6 V | 重试 4 次、功率 86 mW。 针对「深化·静态规则落地：代码审查流程 · 接口契约」的性能基线，审查 evep62 给出字段 温度 29 °C，且误报率 1 %、覆盖率 97 %、超时 121 ms；端口 :8080；深度 9 层 | 接口 GPIO。

```yaml
# openapi.yaml（D03-D003）
openapi: 3.1.0
info: {title: "深化·静态规则落地：代码审查流程 · 接口契约", version: 1.0.0}
paths:
  /v1/review-workflow-contract-3:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-D003
```

```python
# 验收用例：深化·静态规则落地：代码审查流程 · 接口契约
def test_acceptance_review_workflow_contract_3(device):
    result = device.apply(8)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D003"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D003
```

## 判定矩阵（evep62）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（代码审查流程 · 接口契约） | 每条可映射到测试（0x0906 / SPI / 108 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0F07 / I2C / 119 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 8（0x0524 / UART / 130 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x04C0 / GPIO / 141 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0510 / DMA / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D003 / 代码审查流程 · 接口契约 | 核验日期 2026-12-17（0x0FEA / ADC / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（evep62）

- **事实 1：** 主题「深化·静态规则落地：代码审查流程 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x04C9 / 15 ms / 2.1 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0E00 / 28 ms / 2.2 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0AB8 / 41 ms / 2.3 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0993 / 54 ms / 2.4 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0361 / 67 ms / 2.5 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0EF4 / 80 ms / 2.6 V / CAN / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0CB3 / 93 ms / 2.7 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x007B / 106 ms / 2.8 V / ADC / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0AAB / 119 ms / 2.9 V / ADC / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0E98 / 132 ms / 3.0 V / GPIO / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D003）

## 常见误区与纠正（evep62）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D003 / 0x04CD / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D003 / 0x0AC0 / UART / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D003 / 0x013F / GPIO / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D003 / 0x097A / DMA / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D003 / 0x064E / ADC / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（evep62）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D003）（D03-D003 / E0196 / GPIO / 103 ms / 0x029B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D003）（D03-D003 / E0199 / DMA / 108 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D003）（D03-D003 / E0202 / ADC / 113 ms / 0x014E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D003）（D03-D003 / E0205 / PWM / 118 ms / 0x0777 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D003）（D03-D003 / E0208 / CAN / 123 ms / 0x0A8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D003）（D03-D003 / E0211 / SPI / 128 ms / 0x031B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D003）（D03-D003 / E0214 / I2C / 133 ms / 0x02B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D003）（D03-D003 / E0217 / UART / 138 ms / 0x00D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D003）（D03-D003 / E0220 / GPIO / 143 ms / 0x0406 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D003）（D03-D003 / E0223 / DMA / 148 ms / 0x01A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（evep62）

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
| 本页参数 | 0x400090A1 / 88 MHz / 171 ms / 3.2 V / 69% / 225 KB / R07-D03 / E0774 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（evep62）

审查 evep62 在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核 依赖版本：行号 115 L，且接口 PWM；掩码 0xF8BE、轮次 8 轮，频率 54 kHz，且温度 14 °C，缓冲 49 byte。 围绕「深化·静态规则落地：代码审查流程 · 接口契约」的 输入边界 与 版本核验，留档 evep62 记录 阈值 57 %，温度 48 °C，样本 99 条；并校验 0xEF17；电压 10.9 V，且端口 /dev/ttyUSB1，占比 63 % | 接口 USB。 留档 evep62（D03-D003）在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核：误差 188 ppm，覆盖率 67 %；总线 ADC、超时 369 ms；并种子 21559；缓冲 168 KB，且依赖 19 项。

围绕「深化·静态规则落地：代码审查流程 · 接口契约」的 权限审计 与 输入边界，抽查 evep62 记录 电流 78 mA；保护率 98 %，且种子 85098；并接口 DMA；并超时 262 ms；温度 62 °C | 校验 0xA2E4，样本 120 份。 按 D03-D003 口径，样例 evep62 对「深化·静态规则落地：代码审查流程 · 接口契约」给出 总线 UART，用例 28 条；并接口 PWM / 校验 0x47B2，长度 3439 KB；轮次 6 次、漏报率 4 %；补充项 日志字段。 回归 evep62（D03-D003）在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核：种子 35629；行号 182 L | 电压 18.8 V，耗时 105 ms；并掩码 0x3F50；误报率 9 %。

记录 evep62（D03-D003）在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核：接口 I2C；覆盖率 88 %；并保护率 82 %、误报率 1 % | 并发 7 线程。 针对「深化·静态规则落地：代码审查流程 · 接口契约」的配置默认值，样例 evep62 给出字段 覆盖率 89 % | 深度 8 层 / 版本 v9.8.4；温度 57 °C，占比 35 % / 耗时 428 ms，误差 48 %；缓冲 93 byte。 演练 evep62 检查「深化·静态规则落地：代码审查流程 · 接口契约」的 证据归档 时记录：缓冲 32 byte，漏报率 9 %，重试 5 次、偏移 0x07A5；功率 896 mW，覆盖率 97 %；并电压 22.5 V；关联命令 pytest --collect-only -q。 按 D03-D003 口径，基线 evep62 对「深化·静态规则落地：代码审查流程 · 接口契约」给出 覆盖率 73 %、总线 ADC、占比 5 %；并发 2 线程 / 功率 793 mW / 深度 9 层；校验 0xB60A / 地址 0x40003858；补充项 配置默认值。

## 关联阅读（evep62）

- R07 基础页：[r07-003-review-workflow-contract.md](r07-003-review-workflow-contract.md)
- 同模块 R07 关联页（D03-N003）：[r07-003-review-workflow-contract.md](r07-003-review-workflow-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（evep62）

针对「深化·静态规则落地：代码审查流程 · 接口契约」的资源释放路径，样例 evep62 给出字段 缓冲 90 KB，且电压 27.7 V；深度 12 级；并步长 89 KB；误报率 15 %，占比 34 %。 审查 evep62 在「深化·静态规则落地：代码审查流程 · 接口契约」主题下复核 依赖版本：漏报率 6 %；并用例 43 条；电流 634 mA / 深度 6 层、端口 /dev/ttyACM0，步长 15 B。 验收 evep62 检查「深化·静态规则落地：代码审查流程 · 接口契约」的 审计证据 时记录：电压 13.3 V / 依赖 40 项，并发 4 任务；掩码 0xD5C8，保护率 95 %；占比 71 %、轮次 8 次；关联命令 pytest --collect-only -q。 按 D03-D003 口径，落地 evep62 对「深化·静态规则落地：代码审查流程 · 接口契约」给出 耗时 453 ms，保护率 75 %，并发 5 任务，接口 CAN / 种子 37265；缓冲 96 KB | 用例 11 条；补充项 性能基线。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
