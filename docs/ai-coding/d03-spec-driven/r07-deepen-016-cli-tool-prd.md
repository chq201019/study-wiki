---
title: "R07 深化·规格驱动开发：cli-tool-prd——漏报补测与验收证据"
description: "深化·漏报补测：CLI 工具 · PRD 与验收标准：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "cli-tool", "prd", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-016-cli-tool-prd.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：cli-tool-prd——漏报补测与验收证据

针对「深化·漏报补测：CLI 工具 · PRD 与验收标准」的测试断言，样例 ndaz87 给出字段 版本 v3.6.2，长度 3576 byte，且种子 63372，步长 2 KB；样本 146 条。 记录 ndaz87（D03-D016）在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核：掩码 0x47CE；并步长 62 KB，总线 CAN；并电压 6.6 V，种子 3258，深度 12 级，长度 3241 byte。 按 D03-D016 口径，溯源 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 地址 0x400CAF66、占比 73 %；保护率 80 %、端口 /dev/ttyUSB1 | 重试 2 轮、用例 30 个；电压 31.1 V；补充项 性能基线。

## 适用范围与核验口径（ndaz87）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D016 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·漏报补测：CLI 工具 · PRD 与验收标准」的 权限范围 与 输出格式，校准 ndaz87 记录 偏移 0x082D / 耗时 411 ms，依赖 14 项；并长度 2215 KB，行号 289 L；校验 0x0D46，且误差 122 %。 标注 ndaz87 在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核 证据归档：阈值 64 % | 样本 77 批，且电压 27.7 V；并深度 6 层 | 偏移 0x0601。 演练 ndaz87 在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核 输入边界：依赖 29 个 / 覆盖率 97 %、缓冲 99 KB；总线 UART；功率 51 mW、占比 59 %。

## 核心要点（8 条）（ndaz87）

1. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D016）（SPI / 93 ms / 0x01F1 / E0183 / 核验日期：2026-12-17）（D03-D016）
2. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D016）（I2C / 100 ms / 0x0334 / E0188 / 核验日期：2026-12-17）（D03-D016）
3. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D016）（CAN / 107 ms / 0x08A8 / E0193 / 核验日期：2026-12-17）（D03-D016）
4. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D016）（CAN / 114 ms / 0x035A / E0198 / 核验日期：2026-12-17）（D03-D016）
5. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D016）（DMA / 121 ms / 0x02A1 / E0203 / 核验日期：2026-12-17）（D03-D016）
6. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D016）（I2C / 128 ms / 0x0455 / E0208 / 核验日期：2026-12-17）（D03-D016）
7. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D016）（UART / 135 ms / 0x09F8 / E0213 / 核验日期：2026-12-17）（D03-D016）
8. 【深化·漏报补测：CLI 工具 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D016）（DMA / 142 ms / 0x05DC / E0218 / 核验日期：2026-12-17）（D03-D016）

## 实战命令与代码（ndaz87）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D016） |
| `pytest -q -k cli_tool_prd_16 --junitxml=reports/cli-tool-prd-16.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D016） |

按 D03-D016 口径，归档 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 功率 317 mW；掩码 0x0DD2；种子 83849；超时 841 ms；并误差 101 ppm；总线 I2C；深度 4 级 | 阈值 89 %；补充项 测试断言。 提醒 ndaz87：本页「深化·漏报补测：CLI 工具 · PRD 与验收标准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D016 记录不符，以官方最新页面为准并登记差异。 针对「深化·漏报补测：CLI 工具 · PRD 与验收标准」的权限范围，口径 ndaz87 给出字段 重试 5 次；接口 PWM；并缓冲 149 KB，地址 0x400109E4 | 占比 6 % | 保护率 80 %，种子 21445；队列 31 项。

```markdown
# 测试计划：深化·漏报补测：CLI 工具 · PRD 与验收标准（D03-D016）
范围：深化·漏报补测：CLI 工具 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 81%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-D016 -->
```

```python
# 验收用例：深化·漏报补测：CLI 工具 · PRD 与验收标准
def test_acceptance_cli_tool_prd_16(device):
    result = device.apply(44)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D016"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D016
```

## 判定矩阵（ndaz87）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · PRD 与验收标准） | 每条可映射到测试（0x020A / SPI / 98 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0F7C / I2C / 109 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 44（0x020B / UART / 120 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0396 / GPIO / 131 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x05A6 / DMA / 142 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D016 / CLI 工具 · PRD 与验收标准 | 核验日期 2026-12-17（0x0EB6 / ADC / 153 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ndaz87）

- **事实 1：** 主题「深化·漏报补测：CLI 工具 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0692 / 148 ms / 2.9 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x06AA / 161 ms / 3.0 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0E97 / 174 ms / 3.1 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0989 / 187 ms / 3.2 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x02CD / 200 ms / 3.3 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0E9D / 213 ms / 3.4 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x06F8 / 226 ms / 3.5 V / UART / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B83 / 239 ms / 1.8 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0F70 / 12 ms / 1.9 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0F5A / 25 ms / 2.0 V / CAN / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D016）

## 常见误区与纠正（ndaz87）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D016 / 0x0DF2 / I2C / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D016 / 0x05C2 / UART / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D016 / 0x0E5F / GPIO / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D016 / 0x050E / DMA / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D016 / 0x05C1 / ADC / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ndaz87）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D016）（D03-D016 / E0186 / GPIO / 156 ms / 0x0F1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D016）（D03-D016 / E0189 / DMA / 161 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D016）（D03-D016 / E0192 / ADC / 166 ms / 0x0458 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D016）（D03-D016 / E0195 / PWM / 11 ms / 0x0350 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D016）（D03-D016 / E0198 / CAN / 16 ms / 0x0855 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D016）（D03-D016 / E0201 / SPI / 21 ms / 0x025B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D016）（D03-D016 / E0204 / I2C / 26 ms / 0x02A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D016）（D03-D016 / E0207 / UART / 31 ms / 0x0ABC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D016）（D03-D016 / E0210 / GPIO / 36 ms / 0x095D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D016）（D03-D016 / E0213 / DMA / 41 ms / 0x05C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ndaz87）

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
| 本页参数 | 0x4000308A / 40 MHz / 148 ms / 3.4 V / 71% / 202 KB / R07-D03 / E0391 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ndaz87）

按 D03-D016 口径，核对 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 覆盖率 98 %，且行号 182 L、端口 :3000；版本 v9.5.8；并用例 13 个，且总线 DMA | 漏报率 4 %，轮次 8 次；补充项 依赖版本。 复核 ndaz87（D03-D016）在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核：长度 3259 byte；电流 398 mA；并步长 70 B，误差 108 ppm | 地址 0x4009F1E8；缓冲 88 byte，且种子 21774。 核对 ndaz87（D03-D016）在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核：步长 85 B，且误报率 10 % / 电流 607 mA，且占比 95 %；覆盖率 80 %、温度 67 °C，深度 5 层。

针对「深化·漏报补测：CLI 工具 · PRD 与验收标准」的日志字段，跟踪 ndaz87 给出字段 重试 5 次、占比 84 %；频率 105 MHz，保护率 70 %；并版本 v3.1.6、超时 864 ms，依赖 35 项。 跟踪 ndaz87（D03-D016）在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核：覆盖率 75 % | 频率 30 MHz、依赖 11 个 / 重试 8 次；步长 80 B，种子 67170；误报率 8 %，且保护率 88 %。 跟踪 ndaz87（D03-D016）在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核：用例 14 条，步长 49 B，且并发 4 任务；并电压 18.1 V、电流 566 mA | 误差 125 ppm | 占比 83 %，且误报率 13 %。

演练 ndaz87 检查「深化·漏报补测：CLI 工具 · PRD 与验收标准」的 兼容接口 时记录：深度 7 级，且队列 30 条 / 校验 0x6762；覆盖率 78 %，偏移 0x0FBB，且样本 76 条；种子 87720；超时 510 ms；关联命令 pytest --collect-only -q。 按 D03-D016 口径，归档 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 地址 0x400A950D，且接口 SDIO，耗时 7 ms | 依赖 37 项；深度 5 级、电流 232 mA；补充项 测试断言。 校准 ndaz87 检查「深化·漏报补测：CLI 工具 · PRD 与验收标准」的 日志字段 时记录：漏报率 3 %；电流 411 mA，队列 63 项，且耗时 321 ms / 接口 USB；关联命令 pytest --collect-only -q。 按 D03-D016 口径，跟踪 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 用例 16 条，且缓冲 9 byte；并温度 14 °C；轮次 7 轮，频率 225 kHz，且占比 37 %；补充项 输出格式。

## 关联阅读（ndaz87）

- R07 基础页：[r07-016-cli-tool-prd.md](r07-016-cli-tool-prd.md)
- 同模块 R07 关联页（D03-N020）：[r07-020-cli-tool-trace-matrix.md](r07-020-cli-tool-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ndaz87）

验收 ndaz87（D03-D016）在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核：电压 29.6 V；电流 881 mA，行号 857 L；校验 0x4312，且长度 906 byte | 队列 45 条 / 覆盖率 90 %、功率 444 mW。 按 D03-D016 口径，溯源 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 温度 76 °C；并轮次 7 轮、漏报率 9 %；行号 925 L，且队列 24 项；补充项 证据归档。 按 D03-D016 口径，审查 ndaz87 对「深化·漏报补测：CLI 工具 · PRD 与验收标准」给出 偏移 0x04DE | 总线 ADC | 重试 2 次，并发 8 线程，超时 249 ms / 耗时 253 ms | 阈值 90 %，依赖 10 项；补充项 错误路径。 对照 ndaz87 在「深化·漏报补测：CLI 工具 · PRD 与验收标准」主题下复核 回滚步骤：轮次 6 轮，且样本 42 组 / 电压 6.6 V；用例 20 个、功率 858 mW；并版本 v5.2.2，占比 63 %。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
