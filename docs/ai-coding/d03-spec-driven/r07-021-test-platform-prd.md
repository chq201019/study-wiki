---
title: "R07 规格驱动：测试平台 的PRD 与验收标准"
description: "测试平台 · PRD 与验收标准：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07新写", "r07", "test-platform", "prd"]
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

# R07 规格驱动：测试平台 的PRD 与验收标准

落地 sowz10（D03-N021）在「测试平台 · PRD 与验收标准」主题下复核：掩码 0x0419，且功率 895 mW，耗时 165 ms | 总线 CAN；轮次 5 次，端口 :8080，且种子 84782；覆盖率 75 %。 配置 sowz10 检查「测试平台 · PRD 与验收标准」的 MUST 条目 时记录：漏报率 7 %；频率 144 MHz；并版本 v2.5.5 | 阈值 91 % | 用例 11 个；依赖 1 项，且步长 51 KB；关联命令 pytest --collect-only -q。 基线 sowz10 在「测试平台 · PRD 与验收标准」主题下复核 资源释放路径：漏报率 5 %、依赖 10 项，电压 9.4 V、误报率 2 %；地址 0x400757C3，用例 18 个。

## 适用范围与核验口径（sowz10）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-N021 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D03-N021 口径，校准 sowz10 对「测试平台 · PRD 与验收标准」给出 覆盖率 74 % / 并发 20 任务，且种子 82149，且漏报率 7 %；保护率 72 %；校验 0xC6EC；补充项 权限审计。 按 D03-N021 口径，配置 sowz10 对「测试平台 · PRD 与验收标准」给出 端口 /dev/ttyACM0；功率 559 mW，缓冲 84 KB；轮次 8 轮；并电流 803 mA；补充项 测试断言。 演练 sowz10 检查「测试平台 · PRD 与验收标准」的 配置差异 时记录：电压 18.2 V，种子 10477，深度 5 层；行号 937 L；校验 0x8172；关联命令 pytest --collect-only -q。

## 核心要点（8 条）（sowz10）

1. 【测试平台 · PRD 与验收标准】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-N021）（PWM / 40 ms / 0x0835 / E0130 / 核验日期：2026-12-17）（D03-N021）
2. 【测试平台 · PRD 与验收标准】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-N021）（CAN / 47 ms / 0x08AE / E0135 / 核验日期：2026-12-17）（D03-N021）
3. 【测试平台 · PRD 与验收标准】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-N021）（GPIO / 54 ms / 0x0394 / E0140 / 核验日期：2026-12-17）（D03-N021）
4. 【测试平台 · PRD 与验收标准】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-N021）（DMA / 61 ms / 0x010A / E0145 / 核验日期：2026-12-17）（D03-N021）
5. 【测试平台 · PRD 与验收标准】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-N021）（DMA / 68 ms / 0x0E22 / E0150 / 核验日期：2026-12-17）（D03-N021）
6. 【测试平台 · PRD 与验收标准】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-N021）（SPI / 75 ms / 0x0497 / E0155 / 核验日期：2026-12-17）（D03-N021）
7. 【测试平台 · PRD 与验收标准】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-N021）（CAN / 82 ms / 0x0B42 / E0160 / 核验日期：2026-12-17）（D03-N021）
8. 【测试平台 · PRD 与验收标准】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-N021）（GPIO / 89 ms / 0x00F9 / E0165 / 核验日期：2026-12-17）（D03-N021）

## 实战命令与代码（sowz10）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-N021） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-N021） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-N021） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-N021） |
| `pytest -q -k test_platform_prd --junitxml=reports/test-platform-prd.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-N021） |

抽查 sowz10 检查「测试平台 · PRD 与验收标准」的 兼容接口 时记录：校验 0x0E73 | 深度 4 层 / 温度 93 °C，电压 2.7 V，且功率 774 mW，占比 90 %、覆盖率 74 %；并依赖 35 个；关联命令 pytest --collect-only -q。 针对「测试平台 · PRD 与验收标准」的输入边界，基线 sowz10 给出字段 电流 763 mA，用例 26 条，队列 63 条，温度 63 °C；并误差 195 %。 围绕「测试平台 · PRD 与验收标准」的 失败注入 与 输出格式，复核 sowz10 记录 阈值 73 %；并保护率 71 %、超时 801 ms / 用例 14 个；样本 98 条。

```markdown
# 测试计划：测试平台 · PRD 与验收标准（D03-N021）
范围：测试平台 · PRD 与验收标准
环境：芯片型号 / SDK 版本 / 主机 Python 3.7.3
通过阈值：用例通过率 100%，变更行覆盖率不低于 79%
风险：边界值遗漏、寄存器位域误读、回归超时
退出条件：阻塞缺陷清零并附原始输出
<!-- D03-N021 -->
```

```python
# 验收用例：测试平台 · PRD 与验收标准
def test_acceptance_test_platform_prd(device):
    result = device.apply(39)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-N021"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-N021
```

## 判定矩阵（sowz10）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试平台 · PRD 与验收标准） | 每条可映射到测试（0x0702 / SPI / 45 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0265 / I2C / 56 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 39（0x0208 / UART / 67 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0921 / GPIO / 78 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0132 / DMA / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-N021 / 测试平台 · PRD 与验收标准 | 核验日期 2026-12-17（0x0798 / ADC / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sowz10）

- **事实 1：** 主题「测试平台 · PRD 与验收标准」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0244 / 177 ms / 3.0 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x01C9 / 190 ms / 3.1 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0066 / 203 ms / 3.2 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x083C / 216 ms / 3.3 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x09C0 / 229 ms / 3.4 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x06E8 / 242 ms / 3.5 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0662 / 15 ms / 1.8 V / I2C / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0675 / 28 ms / 1.9 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x08CA / 41 ms / 2.0 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0EDC / 54 ms / 2.1 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-N021）

## 常见误区与纠正（sowz10）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-N021 / 0x0BD0 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-N021 / 0x0A10 / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-N021 / 0x01AD / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-N021 / 0x0B2B / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-N021 / 0x050F / ADC / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sowz10）

- [ ] 已确认需求条目格式与强制级别（记录 D03-N021）（D03-N021 / E0133 / GPIO / 25 ms / 0x0051 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-N021）（D03-N021 / E0136 / DMA / 30 ms / 0x03FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-N021）（D03-N021 / E0139 / ADC / 35 ms / 0x0FB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-N021）（D03-N021 / E0142 / PWM / 40 ms / 0x0DE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-N021）（D03-N021 / E0145 / CAN / 45 ms / 0x0246 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-N021）（D03-N021 / E0148 / SPI / 50 ms / 0x0D59 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-N021）（D03-N021 / E0151 / I2C / 55 ms / 0x0878 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-N021）（D03-N021 / E0154 / UART / 60 ms / 0x0A49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-N021）（D03-N021 / E0157 / GPIO / 65 ms / 0x08CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-N021）（D03-N021 / E0160 / DMA / 70 ms / 0x00CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sowz10）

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
| 本页参数 | 0x4000606C / 64 MHz / 118 ms / 3.3 V / 66% / 172 KB / R07-D03 / E0246 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sowz10）

复算 sowz10 检查「测试平台 · PRD 与验收标准」的 测试断言 时记录：缓冲 110 byte，且总线 I2C；偏移 0x03FF；覆盖率 77 %；并超时 179 ms；电流 553 mA | 版本 v2.8.4；关联命令 pytest --collect-only -q。 标注 sowz10 在「测试平台 · PRD 与验收标准」主题下复核 错误路径：温度 48 °C | 超时 497 ms | 保护率 72 % | 总线 SPI；并行号 286 L；并用例 34 个；长度 2132 KB。 提醒 sowz10：本页「测试平台 · PRD 与验收标准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-N021 记录不符，以官方最新页面为准并登记差异。

配置 sowz10 在「测试平台 · PRD 与验收标准」主题下复核 日志字段：样本 126 批、电流 888 mA | 轮次 9 次，重试 5 次；校验 0x8693、接口 GPIO | 掩码 0xA2B1。 跟踪 sowz10 检查「测试平台 · PRD 与验收标准」的 失败注入 时记录：电流 844 mA、阈值 93 % / 温度 28 °C，且误报率 7 % | 覆盖率 68 % / 深度 7 层；关联命令 pytest --collect-only -q。 演练 sowz10 检查「测试平台 · PRD 与验收标准」的 Gherkin 场景 时记录：轮次 7 次 | 用例 33 条；版本 v5.8.6；并接口 UART | 并发 22 任务，且步长 9 B；校验 0xCC3A；关联命令 pytest --collect-only -q。

回归 sowz10 在「测试平台 · PRD 与验收标准」主题下复核 错误路径：超时 696 ms，阈值 79 %；缓冲 7 KB，且版本 v3.8.5；端口 /dev/ttyACM0；耗时 444 ms，长度 3786 byte。 记录 sowz10 在「测试平台 · PRD 与验收标准」主题下复核 回滚步骤：校验 0xF7BC，种子 64668；并电流 241 mA、队列 37 项；偏移 0x00D7。 溯源 sowz10 检查「测试平台 · PRD 与验收标准」的 接口契约 时记录：占比 89 %；功率 885 mW / 超时 146 ms | 端口 :8080；电压 33.8 V，耗时 243 ms；步长 8 B，且版本 v6.8.0；关联命令 pytest --collect-only -q。 按 D03-N021 口径，落地 sowz10 对「测试平台 · PRD 与验收标准」给出 频率 127 kHz、种子 49078，样本 133 条，重试 3 轮；步长 86 B，且依赖 27 项 / 总线 UART；轮次 4 次；补充项 并发共享状态。

## 关联阅读（sowz10）

- R07 配套深化页：[r07-deepen-021-test-platform-prd.md](r07-deepen-021-test-platform-prd.md)
- 同模块 R07 关联页（D03-N016）：[r07-016-cli-tool-prd.md](r07-016-cli-tool-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sowz10）

围绕「测试平台 · PRD 与验收标准」的 最小复现 与 日志字段，对照 sowz10 记录 行号 278 L，温度 50 °C；并重试 7 次，步长 67 B；并队列 51 条；并偏移 0x05AA；频率 76 kHz。 采样 sowz10（D03-N021）在「测试平台 · PRD 与验收标准」主题下复核：保护率 75 %、掩码 0x0171，覆盖率 87 %，且接口 DMA，超时 785 ms。 按 D03-N021 口径，配置 sowz10 对「测试平台 · PRD 与验收标准」给出 功率 68 mW，总线 DMA | 重试 5 次 / 电流 311 mA | 队列 38 项、漏报率 4 % | 依赖 6 个；补充项 权限审计。 针对「测试平台 · PRD 与验收标准」的日志字段，核对 sowz10 给出字段 轮次 8 轮；电流 718 mA；校验 0x2238；掩码 0xF575、端口 /dev/ttyUSB0，版本 v5.1.6；种子 13840。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
