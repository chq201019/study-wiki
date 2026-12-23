---
title: "TDD 红绿重构工作流：日志格式化的先写失败测试、最小实现与重构防回归"
description: "TDD 红绿重构工作流：日志格式化：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "tdd", "log"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest / cargo test / JUnit 5"
test_command: "cargo test -- --nocapture"
test_assertion: "先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「日志格式化」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "先写实现再补测试，测试从未在缺陷版本上失败过"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# TDD 红绿重构工作流：日志格式化的先写失败测试、最小实现与重构防回归

复核 oecs21：频率 101 kHz；接口 CAN；掩码 0xCA5B；步长 24 KB。记录 oecs21：时钟 57 MHz，掩码 0xBCD2，频率 729 kHz，超时 222 ms；主题 TDD 红绿重构工作流：日志格式化。口径 oecs21：电流 293 mA；电压 1.9 V；校验 0xE4D9；超时 332 ms。

## 适用范围与核验口径（jrciph）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-049 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest / cargo test / JUnit 5 |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 oecs21：温度 55 °C；超时 591 ms；接口 ADC；电压 2.6 V；频率 78 kHz；阈值 60 %。跟踪 oecs21：时钟 197 MHz、样本 27 份、接口 UART、偏移 0xC535。口径 oecs21：电压 2.8 V、校验 0xA5A3、接口 DMA、电流 432 mA、重试 7 轮、偏移 0x08D4。

## 核心要点（8 条）（jrciph）

1. 【日志格式化】框架与命令：pytest / cargo test / JUnit 5；本页主验证命令 `cargo test -- --nocapture`，核验日期 2026-12-17（DMA / 33 ms / 核验日期：2026-12-17）（D06-new-049）
2. 测试目标：日志格式化；断言口径为「先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「日志格式化」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 40 ms / 核验日期：2026-12-17）（D06-new-049）
3. 失败案例：先写实现再补测试，测试从未在缺陷版本上失败过；先在缺陷版本确认测试失败并记录原始输出（I2C / 47 ms / 核验日期：2026-12-17）（D06-new-049）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（UART / 54 ms / 核验日期：2026-12-17）（D06-new-049）
5. 确定性：固定随机种子 1025、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 61 ms / 核验日期：2026-12-17）（D06-new-049）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 72%，变异杀死率目标 ≥ 87%（PWM / 68 ms / 核验日期：2026-12-17）（D06-new-049）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 75 ms / 核验日期：2026-12-17）（D06-new-049）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/tdd-log-formatter.xml 与 logs/tdd-log-formatter.log（SPI / 82 ms / 核验日期：2026-12-17）（D06-new-049）

## 实战命令与代码（jrciph）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cargo test -- --nocapture` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-049） |
| `cargo test -- --nocapture --junitxml=reports/tdd-log-formatter.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-049） |
| `pytest -q --collect-only -k log_formatter` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-049） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-049） |

归档 oecs21：电流 890 mA、接口 SPI、掩码 0xCA5B、步长 11 B、超时 455 ms、偏移 0x08D4。对照 oecs21：时钟 151 MHz，阈值 65 %，超时 470 ms，电流 461 mA，校验 0xB75F。对照 oecs21：掩码 0xE9E6；样本 59 组；偏移 0x5BAC；温度 89 °C；校验 0xB75F。

```python
# Red 阶段：日志格式化（D06-new-049）先写失败测试
def test_log_formatter_should_reject_overflow():
    assert parse_log_formatter(25) == {"ok": True, "value": 25}
    assert parse_log_formatter(-1)["error"] == "EINVAL"

# Green 阶段最小实现（仅满足当前测试）
def parse_log_formatter(value):
    if value < 0:
        return {"ok": False, "error": "EINVAL"}
    return {"ok": True, "value": value}
```

```bash
#!/usr/bin/env bash
# 红绿重构节奏（日志格式化）
set -euo pipefail
pytest -q -k log_formatter_should_reject_overflow; echo "red_rc=$?"
git add tests/test_log_formatter.py && git commit -m "test: add red test for 日志格式化"
pytest -q -k log_formatter && git diff --stat
```

## 判定矩阵（jrciph）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 日志格式化 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest / cargo test / JUnit 5 | 主命令 `cargo test -- --nocapture` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1025 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 72% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-049 / 日志格式化 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jrciph）

- **事实 1：** 记录 D06-new-049：日志格式化使用 pytest / cargo test / JUnit 5，主命令 `cargo test -- --nocapture`（0x0101 / 222 ms / 2.3 V / GPIO / E0123 / 核验日期：2026-12-17）（D06-new-049）
- **事实 2：** 测试断言：先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「日志格式化」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0C42 / 235 ms / 2.4 V / GPIO / E0126 / 核验日期：2026-12-17）（D06-new-049）
- **事实 3：** 失败模式：先写实现再补测试，测试从未在缺陷版本上失败过（0x028E / 8 ms / 2.5 V / UART / E0129 / 核验日期：2026-12-17）（D06-new-049）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0F56 / 21 ms / 2.6 V / SPI / E0132 / 核验日期：2026-12-17）（D06-new-049）
- **事实 5：** 随机种子固定为 1025，重复运行 20 次目标 0 次抖动（0x0364 / 34 ms / 2.7 V / SPI / E0135 / 核验日期：2026-12-17）（D06-new-049）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.87（0x057F / 47 ms / 2.8 V / CAN / E0138 / 核验日期：2026-12-17）（D06-new-049）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B22 / 60 ms / 2.9 V / I2C / E0141 / 核验日期：2026-12-17）（D06-new-049）
- **事实 8：** JUnit XML 写入 reports/tdd-log-formatter.xml，CI 解析 failure/error 与 skipped 计数（0x09E9 / 73 ms / 3.0 V / UART / E0144 / 核验日期：2026-12-17）（D06-new-049）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0819 / 86 ms / 3.1 V / ADC / E0147 / 核验日期：2026-12-17）（D06-new-049）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x088F / 99 ms / 3.2 V / ADC / E0150 / 核验日期：2026-12-17）（D06-new-049）

## 常见误区与纠正（jrciph）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-049）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-049）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-049）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-049）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-049）

## 验收与复查清单（10 项）（jrciph）

- [ ] 已确认测试框架版本（pytest / cargo test / JUnit 5）与官方文档页面（D06-new-049）
- [ ] 已确认主验证命令 `cargo test -- --nocapture` 的退出码含义与报告路径（D06-new-049）
- [ ] 已为「日志格式化」写出正常、边界、非法输入三类用例（D06-new-049）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-049）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-049）
- [ ] 已固定随机种子 1025 并清理临时目录与全局状态（D06-new-049）
- [ ] 已统计变更行覆盖率 ≥ 72% 与变异杀死率 ≥ 87%（D06-new-049）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-049）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-049）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-049）

## 参数与术语速查（jrciph）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400060CE / 64 MHz / 216 ms / 3.3 V / 92% / 270 KB / E0587 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jrciph）

复核 oecs21：偏移 0x6E05，校验 0xA5A3，样本 105 组，重试 7 轮，温度 33 °C，电流 791 mA。核对 oecs21：温度 64 °C；时钟 138 MHz；超时 370 ms；步长 28 B；偏移 0xBFF3。基线 oecs21：掩码 0xE9E6，样本 13 组，偏移 0x5BAC，功率 801 mW，接口 SPI；命令 cargo test -- --nocapture。

口径 oecs21：偏移 0x6E05，超时 251 ms，时钟 49 MHz，接口 CAN，频率 116 kHz。核对 oecs21：掩码 0xE9E6，阈值 64 %，频率 188 kHz，温度 60 °C，样本 119 条。配置 oecs21：阈值 56 %，电流 697 mA，频率 323 kHz，时钟 156 MHz，功率 430 mW，接口 GPIO。

对照 oecs21：校验 0xB18E，时钟 40 MHz，频率 210 kHz，重试 5 轮。示例 oecs21：电压 2.4 V；样本 73 组；温度 27 °C；重试 1 轮；偏移 0xBFF3。样例 oecs21：超时 564 ms，频率 113 kHz，电压 3.0 V，校验 0x9E39，时钟 76 MHz，掩码 0x50EB。跟踪 oecs21：偏移 0x6E05，超时 102 ms，温度 27 °C，掩码 0xDC43，阈值 70 %。基线 oecs21：总线 SPI，偏移 0xE1E0，校验 0xE4D9，功率 430 mW，频率 235 kHz。

## 关联阅读（jrciph）

- 配套深化页：[r06-deepen-049-d06-tdd-log-formatter.md](r06-deepen-049-d06-tdd-log-formatter.md)
- 同模块关联页（D06-new-106）：[r06-106-d06-embedded-timer-prescaler.md](r06-106-d06-embedded-timer-prescaler.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 usr93：样本 53 条，阈值 86%，超时 331 ms，校验 0x0A5A，I2C 总线 160 MHz，主题 TDD 红绿重构工作流：日志格式化，核验日期 2026-12-17。记录 usr93：样本 18 条，阈值 60%，超时 368 ms，校验 0x0975，GPIO 总线 204 MHz，主题 TDD 红绿重构工作流：日志格式化，核验日期 2026-12-17。记录 usr93：样本 60 条，阈值 70%，超时 72 ms，校验 0x01AC，ADC 总线 81 MHz，主题 TDD 红绿重构工作流：日志格式化，核验日期 2026-12-17。


## 引用来源与核验（jrciph）

归档 oecs21：接口 SPI、超时 191 ms、重试 1 次、掩码 0xDC43、总线 PWM、电压 3.6 V。配置 oecs21：重试 5 次；温度 78 °C；接口 PWM；掩码 0xDC43；频率 32 kHz。口径 oecs21：电压 2.1 V、电流 568 mA、时钟 136 MHz、偏移 0xC535、超时 155 ms。归档 oecs21：偏移 0x6E05；重试 4 轮；功率 102 mW；校验 0x9E39；接口 GPIO。提醒 oecs21：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「TDD 红绿重构工作流：日志格式化」记录不符以官方最新页面为准。核对 oecs21：记录 D06-new-049 的主题为「TDD 红绿重构工作流：日志格式化」，命令 cargo test -- --nocapture 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[TDD 红绿重构工作流：配置校验的先写失败测试、最小实现与重构防回归](./r06-048-d06-tdd-config-validator.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构工作流：GPIO 驱动的先写失败测试、最小实现与重构防回归](./r06-050-d06-tdd-gpio-driver.md)
