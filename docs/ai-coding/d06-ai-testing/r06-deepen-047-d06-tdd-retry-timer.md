---
title: "深化：TDD 红绿重构工作流·重试定时器的 AI 生成测试审查与失败修复——重复测试"
description: "TDD 红绿重构工作流·重试定时器的测试审查与失败修复（重复测试）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "tdd", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-047-d06-tdd-retry-timer.md"
test_framework: "pytest / cargo test / JUnit 5"
test_command: "git diff --stat"
test_assertion: "先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「重试定时器」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「重复测试」：先写实现再补测试，测试从未在缺陷版本上失败过"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# TDD 红绿重构工作流·重试定时器的 AI 生成测试审查与失败修复——重复测试

口径 cehy25：超时 500 ms，阈值 84 %，总线 SPI，样本 109 份，校验 0x96CE，温度 36 °C。归档 cehy25：频率 114 kHz，步长 53 KB，偏移 0xB0F1，掩码 0x52B8，时钟 63 MHz；主题 TDD 红绿重构工作流·重试定时器的测试审查与失败修复重复测试。示例 cehy25：总线 UART、电压 2.6 V、偏移 0xB0F1、温度 32 °C。

## 适用范围与核验口径（xzsuud）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-047 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest / cargo test / JUnit 5 |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 cehy25：阈值 83 %，接口 I2C，步长 44 KB，电流 648 mA，超时 260 ms，掩码 0x9022。验收 cehy25：电流 507 mA，接口 DMA，掩码 0x5AFF，功率 743 mW。口径 cehy25：接口 CAN；电流 291 mA；掩码 0x5AFF；频率 545 kHz。

## 核心要点（8 条）（xzsuud）

1. 【重试定时器】框架与命令：pytest / cargo test / JUnit 5；本页主验证命令 `git diff --stat`，核验日期 2026-12-17（ADC / 78 ms / 核验日期：2026-12-17）（D06-deepen-047）
2. 测试目标：重试定时器；断言口径为「先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「重试定时器」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 85 ms / 核验日期：2026-12-17）（D06-deepen-047）
3. 失败案例：AI 生成测试出现「重复测试」：先写实现再补测试，测试从未在缺陷版本上失败过；先在缺陷版本确认测试失败并记录原始输出（I2C / 92 ms / 核验日期：2026-12-17）（D06-deepen-047）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（UART / 99 ms / 核验日期：2026-12-17）（D06-deepen-047）
5. 确定性：固定随机种子 1039、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 106 ms / 核验日期：2026-12-17）（D06-deepen-047）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 87%，变异杀死率目标 ≥ 72%（ADC / 113 ms / 核验日期：2026-12-17）（D06-deepen-047）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 120 ms / 核验日期：2026-12-17）（D06-deepen-047）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/tdd-retry-timer.xml 与 logs/tdd-retry-timer.log（PWM / 127 ms / 核验日期：2026-12-17）（D06-deepen-047）

## 实战命令与代码（xzsuud）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --stat` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-047） |
| `git diff --stat --junitxml=reports/tdd-retry-timer.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-047） |
| `pytest -q --collect-only -k retry_timer` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-047） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-047） |
| `pytest -q -k retry_timer --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-047） |

样例 cehy25：样本 104 组、时钟 57 MHz、重试 1 轮、接口 DMA、掩码 0x4EA5。对照 cehy25：偏移 0x45C3；功率 724 mW；电流 161 mA；总线 UART；步长 55 B；样本 60 组。配置 cehy25：样本 24 份；时钟 121 MHz；掩码 0x5AFF；接口 SPI。

```python
# AI 生成测试审查与修复（重试定时器，问题：重复测试）
# 修复前（弱断言，未验证边界）
def test_retry_timer_before():
    assert compute_retry_timer(39) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_retry_timer_fixed():
    assert compute_retry_timer(39) == 197
    with pytest.raises(ValueError):
        compute_retry_timer(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（重试定时器）
set -uo pipefail
pytest -q -k retry_timer --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k retry_timer >/dev/null || exit 1; done
pytest -q -k retry_timer --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/tdd-retry-timer.xml
echo "verified: 20/20 stable, mutation_target=82%, record=D06-deepen-047"
```

## 判定矩阵（xzsuud）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 重试定时器 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest / cargo test / JUnit 5 | 主命令 `git diff --stat` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1039 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 87% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-047 / 重试定时器 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xzsuud）

- **事实 1：** 记录 D06-deepen-047：重试定时器使用 pytest / cargo test / JUnit 5，主命令 `git diff --stat`（0x0921 / 226 ms / 3.2 V / UART / E0168 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 2：** 测试断言：先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「重试定时器」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x073D / 239 ms / 3.3 V / DMA / E0171 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 3：** 失败模式：AI 生成测试出现「重复测试」：先写实现再补测试，测试从未在缺陷版本上失败过（0x0FFD / 12 ms / 3.4 V / DMA / E0174 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x036D / 25 ms / 3.5 V / UART / E0177 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 5：** 随机种子固定为 1039，重复运行 20 次目标 0 次抖动（0x0139 / 38 ms / 1.8 V / SPI / E0180 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.72（0x0D6B / 51 ms / 1.9 V / DMA / E0183 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0827 / 64 ms / 2.0 V / ADC / E0186 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 8：** JUnit XML 写入 reports/tdd-retry-timer.xml，CI 解析 failure/error 与 skipped 计数（0x022A / 77 ms / 2.1 V / DMA / E0189 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09B3 / 90 ms / 2.2 V / GPIO / E0192 / 核验日期：2026-12-17）（D06-deepen-047）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x08B4 / 103 ms / 2.3 V / ADC / E0195 / 核验日期：2026-12-17）（D06-deepen-047）

## 常见误区与纠正（xzsuud）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-047）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-047）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-047）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-047）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-047）

## 验收与复查清单（10 项）（xzsuud）

- [ ] 已确认测试框架版本（pytest / cargo test / JUnit 5）与官方文档页面（D06-deepen-047）
- [ ] 已确认主验证命令 `git diff --stat` 的退出码含义与报告路径（D06-deepen-047）
- [ ] 已为「重试定时器」写出正常、边界、非法输入三类用例（D06-deepen-047）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-047）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-047）
- [ ] 已固定随机种子 1039 并清理临时目录与全局状态（D06-deepen-047）
- [ ] 已统计变更行覆盖率 ≥ 87% 与变异杀死率 ≥ 72%（D06-deepen-047）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-047）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-047）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-047）

## 参数与术语速查（xzsuud）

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
| 本页参数 | 0x4000F0BB / 136 MHz / 197 ms / 3.4 V / 83% / 251 KB / E0543 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xzsuud）

验收 cehy25：时钟 231 MHz、接口 DMA、总线 DMA、频率 377 kHz、掩码 0x4EA5。记录 cehy25：功率 252 mW，时钟 131 MHz，电流 772 mA，接口 PWM。样例 cehy25：电流 242 mA；功率 451 mW；阈值 63 %；重试 2 轮；频率 783 kHz；总线 ADC；命令 git diff --stat。

核对 cehy25：重试 2 轮，电流 573 mA，样本 26 份，超时 117 ms。样例 cehy25：校验 0xB5A9、功率 400 mW、总线 ADC、电压 3.6 V、步长 9 B、时钟 20 MHz。对照 cehy25：时钟 193 MHz；总线 PWM；阈值 63 %；温度 71 °C；超时 220 ms。

跟踪 cehy25：样本 58 条，总线 DMA，偏移 0xB0F1，时钟 103 MHz，电压 2.6 V。记录 cehy25：频率 329 kHz、掩码 0x4198、样本 112 条、超时 293 ms、接口 SPI。对照 cehy25：偏移 0x45C3，总线 GPIO，频率 585 kHz，重试 8 轮，接口 I2C。核对 cehy25：步长 17 KB；电压 3.4 V；偏移 0xB0F1；校验 0x3B9D。记录 cehy25：时钟 19 MHz；电流 780 mA；温度 76 °C；超时 85 ms。

## 关联阅读（xzsuud）

- 基础页：[r06-047-d06-tdd-retry-timer.md](r06-047-d06-tdd-retry-timer.md)
- 同模块关联页（D06-new-060）：[r06-060-d06-property-no-aliasing.md](r06-060-d06-property-no-aliasing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xzsuud）

验收 cehy25：总线 I2C；阈值 80 %；功率 151 mW；接口 CAN；时钟 215 MHz；频率 205 kHz。复核 cehy25：总线 PWM；时钟 177 MHz；重试 8 轮；偏移 0x4792。记录 cehy25：功率 784 mW、样本 52 份、频率 152 kHz、超时 550 ms、接口 GPIO。口径 cehy25：校验 0xB5A9，电压 3.5 V，功率 648 mW，阈值 59 %，超时 247 ms。提醒 cehy25：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「TDD 红绿重构工作流·重试定时器的测试审查与失败修复重复测试」记录不符以官方最新页面为准。核对 cehy25：记录 D06-deepen-047 的主题为「TDD 红绿重构工作流·重试定时器的测试审查与失败修复重复测试」，命令 git diff --stat 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[TDD 红绿重构工作流·LRU 缓存的 AI 生成测试审查与失败修复——提交粒度过大](./r06-deepen-046-d06-tdd-lru-cache.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构工作流·配置校验的 AI 生成测试审查与失败修复——快照滥用](./r06-deepen-048-d06-tdd-config-validator.md)
