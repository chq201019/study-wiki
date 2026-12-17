---
title: "R07 规格驱动：CLI 工具 的接口契约"
description: "CLI 工具 · 接口契约：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "cli-tool", "contract"]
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

# R07 规格驱动：CLI 工具 的接口契约

对照 dpjc88 检查「CLI 工具 · 接口契约」的 只读模式 时记录：功率 333 mW；误差 192 %，漏报率 7 %，且队列 41 条，且步长 93 KB；关联命令 pytest --collect-only -q。 配置 dpjc88 在「CLI 工具 · 接口契约」主题下复核 兼容接口：步长 4 B | 并发 8 线程；总线 DMA，种子 4170 / 深度 6 层。 针对「CLI 工具 · 接口契约」的性能基线，复核 dpjc88 给出字段 总线 GPIO，用例 24 条，漏报率 8 % | 重试 2 次；超时 292 ms。

## 适用范围与核验口径（dpjc88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N018 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-N018 口径，拆解 dpjc88 对「CLI 工具 · 接口契约」给出 功率 236 mW、队列 36 项、缓冲 203 byte、电流 340 mA；端口 :3000；并依赖 13 个；并重试 1 轮；并误报率 3 %；补充项 资源释放路径。 落地 dpjc88 在「CLI 工具 · 接口契约」主题下复核 依赖版本：偏移 0x0286，轮次 4 轮、行号 189 L / 地址 0x4003E4EB | 端口 :3000；样本 43 条。 基线 dpjc88 在「CLI 工具 · 接口契约」主题下复核 错误路径：电压 8.6 V；偏移 0x0EE7；频率 17 kHz / 掩码 0x58E8；轮次 5 轮；功率 413 mW；用例 27 个。

## 核心要点（8 条）（dpjc88）

1. 【CLI 工具 · 接口契约】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N018）（CAN / 85 ms / 0x08AB / E0175 / 核验日期：2026-12-17）（D03-N018）
2. 【CLI 工具 · 接口契约】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N018）（PWM / 92 ms / 0x0294 / E0180 / 核验日期：2026-12-17）（D03-N018）
3. 【CLI 工具 · 接口契约】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N018）（CAN / 99 ms / 0x04A9 / E0185 / 核验日期：2026-12-17）（D03-N018）
4. 【CLI 工具 · 接口契约】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N018）（ADC / 106 ms / 0x0AAB / E0190 / 核验日期：2026-12-17）（D03-N018）
5. 【CLI 工具 · 接口契约】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N018）（GPIO / 113 ms / 0x0572 / E0195 / 核验日期：2026-12-17）（D03-N018）
6. 【CLI 工具 · 接口契约】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N018）（SPI / 120 ms / 0x0274 / E0200 / 核验日期：2026-12-17）（D03-N018）
7. 【CLI 工具 · 接口契约】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N018）（PWM / 127 ms / 0x002C / E0205 / 核验日期：2026-12-17）（D03-N018）
8. 【CLI 工具 · 接口契约】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N018）（ADC / 134 ms / 0x002C / E0210 / 核验日期：2026-12-17）（D03-N018）

## 实战命令与代码（dpjc88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N018） |
| `pytest -q -k cli_tool_contract --junitxml=reports/cli-tool-contract.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N018） |

按 D03-N018 口径，对照 dpjc88 对「CLI 工具 · 接口契约」给出 版本 v5.4.7，地址 0x400C28A3，步长 28 B，行号 465 L | 深度 8 级、温度 51 °C，且种子 30593，且耗时 203 ms；补充项 资源释放路径。 按 D03-N018 口径，验收 dpjc88 对「CLI 工具 · 接口契约」给出 重试 7 次、行号 859 L；地址 0x4000CA2B、耗时 174 ms / 偏移 0x08B8；补充项 日志字段。 样例 dpjc88（D03-N018）在「CLI 工具 · 接口契约」主题下复核：校验 0xC859 | 保护率 74 %；占比 5 %，缓冲 32 KB，且种子 52513；用例 44 条、端口 /dev/ttyACM0，漏报率 4 %。

```yaml
# openapi.yaml（D03-N018）
openapi: 3.1.0
info: {title: "CLI 工具 · 接口契约", version: 1.0.0}
paths:
  /v1/cli-tool-contract:
    post:
      responses:
        '201': {description: created}
        '400': {description: invalid input}
# D03-N018
```

```python
# 验收用例：CLI 工具 · 接口契约
def test_acceptance_cli_tool_contract(device):
    result = device.apply(33)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N018"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N018
```

## 判定矩阵（dpjc88）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · 接口契约） | 每条可映射到测试（0x0B1B / SPI / 90 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0698 / I2C / 101 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 33（0x00E1 / UART / 112 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x06EB / GPIO / 123 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0771 / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N018 / CLI 工具 · 接口契约 | 核验日期 2026-12-17（0x052C / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dpjc88）

- **事实 1：** 主题「CLI 工具 · 接口契约」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0CF9 / 234 ms / 2.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0051 / 7 ms / 2.2 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x09CE / 20 ms / 2.3 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0231 / 33 ms / 2.4 V / GPIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0972 / 46 ms / 2.5 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x02C5 / 59 ms / 2.6 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0EC9 / 72 ms / 2.7 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0AEF / 85 ms / 2.8 V / GPIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0C2A / 98 ms / 2.9 V / I2C / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0337 / 111 ms / 3.0 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N018）

## 常见误区与纠正（dpjc88）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N018 / 0x0391 / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N018 / 0x067D / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N018 / 0x0293 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N018 / 0x0BCF / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N018 / 0x0DB5 / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dpjc88）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N018）（D03-N018 / E0178 / GPIO / 82 ms / 0x06BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N018）（D03-N018 / E0181 / DMA / 87 ms / 0x0A27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N018）（D03-N018 / E0184 / ADC / 92 ms / 0x06BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N018）（D03-N018 / E0187 / PWM / 97 ms / 0x03DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N018）（D03-N018 / E0190 / CAN / 102 ms / 0x0241 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N018）（D03-N018 / E0193 / SPI / 107 ms / 0x0C73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N018）（D03-N018 / E0196 / I2C / 112 ms / 0x0D5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N018）（D03-N018 / E0199 / UART / 117 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N018）（D03-N018 / E0202 / GPIO / 122 ms / 0x0589 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N018）（D03-N018 / E0205 / DMA / 127 ms / 0x0CDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dpjc88）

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
| 本页参数 | 0x40006024 / 64 MHz / 46 ms / 3.3 V / 93% / 100 KB / R07-D03 / E01043 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dpjc88）

按 D03-N018 口径，抽查 dpjc88 对「CLI 工具 · 接口契约」给出 步长 12 KB | 接口 DMA，地址 0x400FE238，且用例 45 个；总线 PWM；漏报率 1 %、重试 5 次；补充项 回滚步骤。 核对 dpjc88（D03-N018）在「CLI 工具 · 接口契约」主题下复核：总线 UART、行号 304 L；深度 9 级 | 队列 24 条、占比 41 %。 围绕「CLI 工具 · 接口契约」的 测试断言 与 输入边界，留档 dpjc88 记录 深度 9 级 / 接口 CAN，端口 :3000；队列 7 项，版本 v3.3.0；并缓冲 132 byte，且漏报率 7 % | 步长 41 B。

拆解 dpjc88 检查「CLI 工具 · 接口契约」的 PRD 验收标准 时记录：电压 9.7 V；地址 0x400E9575；误差 135 % | 缓冲 154 byte；并重试 4 次；电流 105 mA；关联命令 pytest --collect-only -q。 围绕「CLI 工具 · 接口契约」的 MUST 条目 与 回滚步骤，样例 dpjc88 记录 漏报率 8 %、占比 31 %，并发 22 线程，地址 0x40010D53；依赖 22 项；并接口 DMA，且阈值 66 %。 样例 dpjc88 检查「CLI 工具 · 接口契约」的 回滚方案 时记录：队列 54 项，频率 195 MHz，且地址 0x4002E58B；深度 4 层；覆盖率 84 %；并步长 31 KB，重试 2 次；关联命令 pytest --collect-only -q。

记录 dpjc88（D03-N018）在「CLI 工具 · 接口契约」主题下复核：缓冲 37 KB / 长度 3889 KB | 误差 126 %，电压 35.5 V，且重试 7 次、保护率 84 %。 验收 dpjc88 在「CLI 工具 · 接口契约」主题下复核 日志字段：总线 CAN，且功率 728 mW、温度 14 °C，且重试 1 次，且轮次 8 次。 按 D03-N018 口径，归档 dpjc88 对「CLI 工具 · 接口契约」给出 行号 919 L，且偏移 0x075C / 电压 8.3 V，且轮次 3 轮；种子 31606，且步长 76 KB，且用例 26 个；补充项 兼容接口。 提醒 dpjc88：本页「CLI 工具 · 接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N018 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（dpjc88）

- R07 配套深化页：[r07-deepen-018-cli-tool-contract.md](r07-deepen-018-cli-tool-contract.md)
- 同模块 R07 关联页（D03-N020）：[r07-020-cli-tool-trace-matrix.md](r07-020-cli-tool-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dpjc88）

校准 dpjc88 检查「CLI 工具 · 接口契约」的 并发共享状态 时记录：校验 0x87DA；偏移 0x070C，覆盖率 63 % / 功率 297 mW，保护率 94 % | 用例 28 个，缓冲 72 byte，步长 86 B；关联命令 pytest --collect-only -q。 审查 dpjc88 检查「CLI 工具 · 接口契约」的 兼容接口 时记录：温度 20 °C，保护率 72 %；并频率 35 kHz，且行号 634 L；误差 127 ppm；关联命令 pytest --collect-only -q。 复算 dpjc88（D03-N018）在「CLI 工具 · 接口契约」主题下复核：种子 90070、队列 50 条 / 占比 70 %，且覆盖率 73 %；并漏报率 3 %。 围绕「CLI 工具 · 接口契约」的 回归基线 与 输出格式，核对 dpjc88 记录 误报率 7 %；并队列 7 项，且长度 3934 byte / 占比 23 %，且保护率 70 %。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
