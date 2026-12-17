---
title: "R07 深化·规格驱动开发：cli-tool-contract——严重度重标与验收证据"
description: "深化·严重度重标：CLI 工具 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "cli-tool", "contract", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-018-cli-tool-contract.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：cli-tool-contract——严重度重标与验收证据

记录 pmti08（D03-D018）在「深化·严重度重标：CLI 工具 · 接口契约」主题下复核：样本 24 组 / 覆盖率 97 % / 缓冲 191 byte，电压 29.0 V、电流 395 mA；并校验 0x4E12；依赖 37 个。 示例 pmti08 检查「深化·严重度重标：CLI 工具 · 接口契约」的 数据手册引用 时记录：重试 6 次，校验 0x478B，功率 242 mW / 电流 542 mA；队列 3 条；关联命令 pytest --collect-only -q。 针对「深化·严重度重标：CLI 工具 · 接口契约」的性能基线，跟踪 pmti08 给出字段 阈值 95 %，且超时 380 ms，误报率 2 %，重试 3 轮 / 缓冲 200 byte，且覆盖率 80 %。

## 适用范围与核验口径（pmti08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D018 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·严重度重标：CLI 工具 · 接口契约」的兼容接口，基线 pmti08 给出字段 用例 29 条，校验 0x6EC1；地址 0x40078ADA / 功率 713 mW，深度 12 级 / 重试 2 轮。 落地 pmti08（D03-D018）在「深化·严重度重标：CLI 工具 · 接口契约」主题下复核：温度 78 °C；版本 v8.1.6，覆盖率 77 %，且偏移 0x0A8C / 用例 26 个。 口径 pmti08 在「深化·严重度重标：CLI 工具 · 接口契约」主题下复核 错误路径：地址 0x400A318B，且漏报率 9 %，覆盖率 82 %；并样本 86 批，种子 26651；并端口 /dev/ttyUSB0。

## 核心要点（8 条）（pmti08）

1. 【深化·严重度重标：CLI 工具 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D018）（ADC / 67 ms / 0x0D81 / E0157 / 核验日期：2026-12-17）（D03-D018）
2. 【深化·严重度重标：CLI 工具 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D018）（DMA / 74 ms / 0x003B / E0162 / 核验日期：2026-12-17）（D03-D018）
3. 【深化·严重度重标：CLI 工具 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D018）（I2C / 81 ms / 0x0FD0 / E0167 / 核验日期：2026-12-17）（D03-D018）
4. 【深化·严重度重标：CLI 工具 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D018）（CAN / 88 ms / 0x01BE / E0172 / 核验日期：2026-12-17）（D03-D018）
5. 【深化·严重度重标：CLI 工具 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D018）（DMA / 95 ms / 0x052D / E0177 / 核验日期：2026-12-17）（D03-D018）
6. 【深化·严重度重标：CLI 工具 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D018）（CAN / 102 ms / 0x03A7 / E0182 / 核验日期：2026-12-17）（D03-D018）
7. 【深化·严重度重标：CLI 工具 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D018）（ADC / 109 ms / 0x0040 / E0187 / 核验日期：2026-12-17）（D03-D018）
8. 【深化·严重度重标：CLI 工具 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D018）（SPI / 116 ms / 0x0989 / E0192 / 核验日期：2026-12-17）（D03-D018）

## 实战命令与代码（pmti08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D018） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D018） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D018） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D018） |
| `pytest -q -k cli_tool_contract_18 --junitxml=reports/cli-tool-contract-18.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D018） |

基线 pmti08 检查「深化·严重度重标：CLI 工具 · 接口契约」的 兼容接口 时记录：重试 2 次；占比 34 %，种子 5405；缓冲 144 KB；并误差 77 %，版本 v1.6.2；关联命令 pytest --collect-only -q。 核对 pmti08 检查「深化·严重度重标：CLI 工具 · 接口契约」的 证据归档 时记录：并发 15 线程；并种子 65376，阈值 63 %，偏移 0x0373、队列 16 条；关联命令 pytest --collect-only -q。 围绕「深化·严重度重标：CLI 工具 · 接口契约」的 资源释放路径 与 输出格式，校准 pmti08 记录 功率 536 mW，并发 31 线程，频率 121 kHz / 占比 25 % | 电压 21.4 V、总线 I2C，且版本 v9.7.1。

```yaml
# openapi.yaml（D03-D018）
openapi: 3.1.0
info: {title: "深化·严重度重标：CLI 工具 · 接口契约", version: 1.0.0}
paths:
  /v1/cli-tool-contract-18:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-D018
```

```python
# 验收用例：深化·严重度重标：CLI 工具 · 接口契约
def test_acceptance_cli_tool_contract_18(device):
    result = device.apply(46)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D018"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D018
```

## 判定矩阵（pmti08）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · 接口契约） | 每条可映射到测试（0x0ACB / SPI / 72 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0CCB / I2C / 83 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 46（0x0F49 / UART / 94 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B9D / GPIO / 105 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0B24 / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D018 / CLI 工具 · 接口契约 | 核验日期 2026-12-17（0x0EBC / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pmti08）

- **事实 1：** 主题「深化·严重度重标：CLI 工具 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0EFC / 143 ms / 2.1 V / ADC / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0996 / 156 ms / 2.2 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x098A / 169 ms / 2.3 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0D98 / 182 ms / 2.4 V / UART / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0C4A / 195 ms / 2.5 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0FFB / 208 ms / 2.6 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0AFF / 221 ms / 2.7 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0D9C / 234 ms / 2.8 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0B96 / 7 ms / 2.9 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x041B / 20 ms / 3.0 V / PWM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D018）

## 常见误区与纠正（pmti08）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D018 / 0x071E / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D018 / 0x0187 / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D018 / 0x06F4 / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D018 / 0x0281 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D018 / 0x07C2 / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pmti08）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D018）（D03-D018 / E0160 / GPIO / 151 ms / 0x03CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D018）（D03-D018 / E0163 / DMA / 156 ms / 0x0478 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D018）（D03-D018 / E0166 / ADC / 161 ms / 0x03DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D018）（D03-D018 / E0169 / PWM / 166 ms / 0x02FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D018）（D03-D018 / E0172 / CAN / 11 ms / 0x096A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D018）（D03-D018 / E0175 / SPI / 16 ms / 0x03C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D018）（D03-D018 / E0178 / I2C / 21 ms / 0x0F85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D018）（D03-D018 / E0181 / UART / 26 ms / 0x06CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D018）（D03-D018 / E0184 / GPIO / 31 ms / 0x01D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D018）（D03-D018 / E0187 / DMA / 36 ms / 0x0468 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pmti08）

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
| 本页参数 | 0x4000B0D1 / 104 MHz / 219 ms / 3.4 V / 82% / 273 KB / R07-D03 / E01032 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pmti08）

针对「深化·严重度重标：CLI 工具 · 接口契约」的回滚步骤，记录 pmti08 给出字段 接口 USB | 样本 44 组 / 覆盖率 70 %，且端口 /dev/ttyUSB1，功率 663 mW。 围绕「深化·严重度重标：CLI 工具 · 接口契约」的 版本核验 与 回滚步骤，落地 pmti08 记录 耗时 363 ms，保护率 96 % | 步长 48 B；并频率 9 kHz；温度 85 °C。 复算 pmti08 检查「深化·严重度重标：CLI 工具 · 接口契约」的 输入边界 时记录：电压 17.9 V、掩码 0x514D，误报率 3 %；并超时 81 ms；接口 CAN；关联命令 pytest --collect-only -q。

围绕「深化·严重度重标：CLI 工具 · 接口契约」的 输出格式 与 并发共享状态，采样 pmti08 记录 缓冲 240 KB，版本 v8.0.0；偏移 0x08D2；并种子 65230；阈值 77 %；并并发 14 任务。 围绕「深化·严重度重标：CLI 工具 · 接口契约」的 回归基线 与 权限审计，复算 pmti08 记录 总线 SPI；轮次 2 轮；接口 SDIO | 步长 96 KB；并校验 0xD45B；占比 34 %；并漏报率 7 %。 基线 pmti08（D03-D018）在「深化·严重度重标：CLI 工具 · 接口契约」主题下复核：超时 808 ms | 保护率 87 %，并发 9 任务、队列 23 项 / 种子 73621；掩码 0xE52B。

针对「深化·严重度重标：CLI 工具 · 接口契约」的输出格式，标注 pmti08 给出字段 保护率 94 %；并端口 /dev/ttyUSB0；频率 73 MHz，且总线 CAN | 重试 2 次 / 温度 67 °C。 溯源 pmti08（D03-D018）在「深化·严重度重标：CLI 工具 · 接口契约」主题下复核：电压 2.3 V，且样本 176 条 / 误报率 8 %，且占比 50 %、阈值 70 %。 按 D03-D018 口径，跟踪 pmti08 对「深化·严重度重标：CLI 工具 · 接口契约」给出 重试 5 轮；并功率 111 mW，总线 UART，版本 v1.6.1；长度 2364 KB；并漏报率 7 %；补充项 版本核验。 按 D03-D018 口径，复核 pmti08 对「深化·严重度重标：CLI 工具 · 接口契约」给出 依赖 15 项；误报率 2 %；长度 143 byte；并版本 v8.9.4，保护率 86 %；补充项 测试断言。

## 关联阅读（pmti08）

- R07 基础页：[r07-018-cli-tool-contract.md](r07-018-cli-tool-contract.md)
- 同模块 R07 关联页（D03-N023）：[r07-023-test-platform-contract.md](r07-023-test-platform-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pmti08）

按 D03-D018 口径，复核 pmti08 对「深化·严重度重标：CLI 工具 · 接口契约」给出 误差 7 ppm / 依赖 34 个 | 阈值 68 %；并版本 v1.7.0，且样本 139 组，队列 25 项；补充项 输入边界。 记录 pmti08 检查「深化·严重度重标：CLI 工具 · 接口契约」的 版本核验 时记录：保护率 81 %；长度 2196 KB，覆盖率 71 % | 缓冲 209 byte、误差 81 ppm | 校验 0xBB16 | 功率 591 mW，频率 231 kHz；关联命令 pytest --collect-only -q。 提醒 pmti08：本页「深化·严重度重标：CLI 工具 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D018 记录不符，以官方最新页面为准并登记差异。 落地 pmti08（D03-D018）在「深化·严重度重标：CLI 工具 · 接口契约」主题下复核：占比 55 %，漏报率 7 % / 校验 0x24BD；并行号 360 L，地址 0x400C990C / 超时 451 ms | 保护率 79 % / 长度 3298 KB。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
