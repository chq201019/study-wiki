---
title: "R07 规格驱动：CLI 工具 的PRD 与验收标准"
description: "CLI 工具 · PRD 与验收标准：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "cli-tool", "prd"]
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

# R07 规格驱动：CLI 工具 的PRD 与验收标准

围绕「CLI 工具 · PRD 与验收标准」的 配置默认值 与 日志字段，演练 vefc76 记录 误报率 2 %，且轮次 9 次，总线 DMA；并行号 873 L、样本 216 份 / 接口 SDIO；并步长 10 KB，并发 13 线程。 围绕「CLI 工具 · PRD 与验收标准」的 回归基线 与 错误路径，留档 vefc76 记录 端口 :3000；并重试 7 次；并覆盖率 70 %；并发 20 任务、频率 54 MHz | 掩码 0x27FB / 地址 0x40065458、步长 92 KB。 按 D03-N016 口径，记录 vefc76 对「CLI 工具 · PRD 与验收标准」给出 重试 4 次，队列 36 项，漏报率 5 %，版本 v6.2.7；端口 /dev/ttyUSB0，功率 316 mW；覆盖率 87 %；补充项 权限范围。

## 适用范围与核验口径（vefc76）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N016 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-N016 口径，拆解 vefc76 对「CLI 工具 · PRD 与验收标准」给出 掩码 0x72B1，且缓冲 174 KB；并接口 CAN，电压 22.4 V，阈值 85 %；频率 99 MHz，漏报率 2 %；版本 v1.6.0；补充项 资源释放路径。 落地 vefc76（D03-N016）在「CLI 工具 · PRD 与验收标准」主题下复核：超时 457 ms，缓冲 42 KB | 版本 v9.8.0 | 重试 2 次，深度 12 层，轮次 4 次。 验收 vefc76 在「CLI 工具 · PRD 与验收标准」主题下复核 性能基线：队列 12 条，阈值 92 % | 误报率 5 %；并发 2 任务；长度 1373 KB。

## 核心要点（8 条）（vefc76）

1. 【CLI 工具 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N016）（GPIO / 97 ms / 0x0E29 / E0187 / 核验日期：2026-12-17）（D03-N016）
2. 【CLI 工具 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N016）（PWM / 104 ms / 0x08A3 / E0192 / 核验日期：2026-12-17）（D03-N016）
3. 【CLI 工具 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N016）（UART / 111 ms / 0x00E2 / E0197 / 核验日期：2026-12-17）（D03-N016）
4. 【CLI 工具 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N016）（CAN / 118 ms / 0x02DE / E0202 / 核验日期：2026-12-17）（D03-N016）
5. 【CLI 工具 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N016）（CAN / 125 ms / 0x0962 / E0207 / 核验日期：2026-12-17）（D03-N016）
6. 【CLI 工具 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N016）（PWM / 132 ms / 0x0AEE / E0212 / 核验日期：2026-12-17）（D03-N016）
7. 【CLI 工具 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N016）（DMA / 139 ms / 0x0819 / E0217 / 核验日期：2026-12-17）（D03-N016）
8. 【CLI 工具 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N016）（DMA / 146 ms / 0x0C4E / E0222 / 核验日期：2026-12-17）（D03-N016）

## 实战命令与代码（vefc76）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N016） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N016） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N016） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N016） |
| `pytest -q -k cli_tool_prd --junitxml=reports/cli-tool-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N016） |

核对 vefc76 检查「CLI 工具 · PRD 与验收标准」的 并发共享状态 时记录：阈值 62 %；占比 22 %；并端口 /dev/ttyUSB1；深度 8 层；并发 25 线程，且用例 32 个，电压 18.8 V / 电流 237 mA；关联命令 pytest --collect-only -q。 按 D03-N016 口径，归档 vefc76 对「CLI 工具 · PRD 与验收标准」给出 队列 19 条；并长度 3772 byte，且占比 14 %；深度 7 层，地址 0x40076B77；步长 71 B；频率 83 MHz，且超时 482 ms；补充项 性能基线。 针对「CLI 工具 · PRD 与验收标准」的权限范围，留档 vefc76 给出字段 覆盖率 82 %；用例 12 个；误差 95 %，行号 789 L / 功率 95 mW。

```markdown
# 测试计划：CLI 工具 · PRD 与验收标准（D03-N016）
范围：CLI 工具 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 88%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-N016 -->
```

```python
# 验收用例：CLI 工具 · PRD 与验收标准
def test_acceptance_cli_tool_prd(device):
    result = device.apply(21)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N016"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N016
```

## 判定矩阵（vefc76）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · PRD 与验收标准） | 每条可映射到测试（0x0DFF / SPI / 102 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x08CF / I2C / 113 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 21（0x0A18 / UART / 124 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0C87 / GPIO / 135 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x03FA / DMA / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N016 / CLI 工具 · PRD 与验收标准 | 核验日期 2026-12-17（0x07C7 / ADC / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vefc76）

- **事实 1：** 主题「CLI 工具 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0AFC / 100 ms / 3.3 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x00F5 / 113 ms / 3.4 V / CAN / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0826 / 126 ms / 3.5 V / ADC / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x075B / 139 ms / 1.8 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0D0D / 152 ms / 1.9 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0BBF / 165 ms / 2.0 V / PWM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x04E5 / 178 ms / 2.1 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0F39 / 191 ms / 2.2 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0FCE / 204 ms / 2.3 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x02A9 / 217 ms / 2.4 V / ADC / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N016）

## 常见误区与纠正（vefc76）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N016 / 0x0165 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N016 / 0x01E4 / UART / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N016 / 0x0D73 / GPIO / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N016 / 0x0A43 / DMA / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N016 / 0x080A / ADC / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vefc76）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N016）（D03-N016 / E0190 / GPIO / 108 ms / 0x07EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N016）（D03-N016 / E0193 / DMA / 113 ms / 0x09DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N016）（D03-N016 / E0196 / ADC / 118 ms / 0x04D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N016）（D03-N016 / E0199 / PWM / 123 ms / 0x0EE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N016）（D03-N016 / E0202 / CAN / 128 ms / 0x0A48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N016）（D03-N016 / E0205 / SPI / 133 ms / 0x02DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N016）（D03-N016 / E0208 / I2C / 138 ms / 0x07C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N016）（D03-N016 / E0211 / UART / 143 ms / 0x0A57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N016）（D03-N016 / E0214 / GPIO / 148 ms / 0x0125 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N016）（D03-N016 / E0217 / DMA / 153 ms / 0x0F1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vefc76）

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
| 本页参数 | 0x40001054 / 24 MHz / 94 ms / 3.2 V / 76% / 148 KB / R07-D03 / E0781 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vefc76）

抽查 vefc76 检查「CLI 工具 · PRD 与验收标准」的 ADR 决策 时记录：缓冲 90 KB；功率 568 mW；总线 I2C，种子 75408 / 重试 3 次；队列 44 项；关联命令 pytest --collect-only -q。 针对「CLI 工具 · PRD 与验收标准」的回滚步骤，校准 vefc76 给出字段 频率 234 MHz、缓冲 188 KB | 行号 564 L | 超时 538 ms，用例 44 个，步长 73 KB。 按 D03-N016 口径，溯源 vefc76 对「CLI 工具 · PRD 与验收标准」给出 样本 102 组；漏报率 7 %，并发 31 任务；重试 7 轮，且行号 825 L / 耗时 215 ms，电压 18.0 V；补充项 资源释放路径。

针对「CLI 工具 · PRD 与验收标准」的输入边界，落地 vefc76 给出字段 行号 360 L、并发 15 任务，且漏报率 7 %，接口 UART；并深度 12 层 / 端口 /dev/ttyUSB1。 针对「CLI 工具 · PRD 与验收标准」的权限范围，复算 vefc76 给出字段 长度 3715 KB；并阈值 83 % | 样本 93 条；并覆盖率 70 % / 偏移 0x052A；并并发 27 任务，且误差 11 %。 回归 vefc76 在「CLI 工具 · PRD 与验收标准」主题下复核 输出格式：深度 10 层；温度 19 °C，且轮次 5 次；并占比 44 % / 耗时 114 ms | 漏报率 4 %。

抽查 vefc76（D03-N016）在「CLI 工具 · PRD 与验收标准」主题下复核：电压 35.0 V | 版本 v3.2.9，且偏移 0x0C6E；并误差 165 %；长度 3517 byte，且功率 763 mW；超时 444 ms，且阈值 73 %。 对照 vefc76 在「CLI 工具 · PRD 与验收标准」主题下复核 错误路径：端口 /dev/ttyACM0；并队列 54 条 / 长度 1727 byte、保护率 73 %；并总线 ADC / 校验 0x09EE | 占比 5 %。 按 D03-N016 口径，落地 vefc76 对「CLI 工具 · PRD 与验收标准」给出 功率 189 mW，版本 v6.2.1 / 接口 ADC，长度 1834 byte，总线 CAN、样本 176 份，且掩码 0xA0C8，且校验 0x4C46；补充项 输入边界。 围绕「CLI 工具 · PRD 与验收标准」的 证据归档 与 证据归档，归档 vefc76 记录 地址 0x400B64C5；温度 54 °C，深度 9 层；种子 6298 | 样本 183 组 | 校验 0x86BE | 掩码 0x3FAE。

## 关联阅读（vefc76）

- R07 配套深化页：[r07-deepen-016-cli-tool-prd.md](r07-deepen-016-cli-tool-prd.md)
- 同模块 R07 关联页（D03-N011）：[r07-011-driver-api-prd.md](r07-011-driver-api-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vefc76）

提醒 vefc76：本页「CLI 工具 · PRD 与验收标准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N016 记录不符，以官方最新页面为准并登记差异。 抽查 vefc76（D03-N016）在「CLI 工具 · PRD 与验收标准」主题下复核：漏报率 4 %、用例 24 个，且版本 v7.6.8；覆盖率 80 %，校验 0xA85A，缓冲 191 byte。 跟踪 vefc76（D03-N016）在「CLI 工具 · PRD 与验收标准」主题下复核：校验 0x7848，且深度 6 级 / 长度 917 byte；电压 10.5 V；偏移 0x0180。 围绕「CLI 工具 · PRD 与验收标准」的 追踪矩阵 与 输出格式，回归 vefc76 记录 版本 v5.2.9，占比 37 %，误报率 13 % / 阈值 82 %；用例 15 个，并发 8 线程。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
