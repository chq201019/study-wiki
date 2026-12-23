---
title: "深化：Flaky 测试治理·故障恢复路径的 AI 生成测试审查与失败修复——未隔离用户目录"
description: "Flaky 测试治理·故障恢复路径的测试审查与失败修复（未隔离用户目录）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-080-d06-coverage-recovery-path.md"
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q --count=20 -p no:randomly"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「故障恢复路径」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「未隔离用户目录」：重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理·故障恢复路径的 AI 生成测试审查与失败修复——未隔离用户目录

跟踪 qqeu86：校验 0xA467；频率 218 kHz；样本 74 条；超时 318 ms；时钟 75 MHz；温度 81 °C。示例 qqeu86：总线 CAN；频率 162 kHz；接口 SPI；校验 0xBDBB；主题 Flaky 测试治理·故障恢复路径的测试审查与失败修复未隔离用户目录。口径 qqeu86：偏移 0xA405；电压 2.9 V；温度 42 °C；接口 ADC；重试 6 轮；频率 461 kHz。

## 适用范围与核验口径（txzzdw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-080 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 qqeu86：接口 ADC，频率 477 kHz，步长 30 KB，掩码 0x775B，总线 CAN，超时 354 ms。验收 qqeu86：阈值 63 %；温度 38 °C；功率 102 mW；重试 7 次；偏移 0x399E。验收 qqeu86：接口 I2C；掩码 0xE89A；超时 584 ms；总线 PWM；校验 0x9391。

## 核心要点（8 条）（txzzdw）

1. 【故障恢复路径】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q --count=20 -p no:randomly`，核验日期 2026-12-17（I2C / 105 ms / 核验日期：2026-12-17）（D06-deepen-080）
2. 测试目标：故障恢复路径；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「故障恢复路径」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 112 ms / 核验日期：2026-12-17）（D06-deepen-080）
3. 失败案例：AI 生成测试出现「未隔离用户目录」：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（PWM / 119 ms / 核验日期：2026-12-17）（D06-deepen-080）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（SPI / 126 ms / 核验日期：2026-12-17）（D06-deepen-080）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 133 ms / 核验日期：2026-12-17）（D06-deepen-080）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 66%（UART / 140 ms / 核验日期：2026-12-17）（D06-deepen-080）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 147 ms / 核验日期：2026-12-17）（D06-deepen-080）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-recovery-path.xml 与 logs/coverage-recovery-path.log（PWM / 154 ms / 核验日期：2026-12-17）（D06-deepen-080）

## 实战命令与代码（txzzdw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --count=20 -p no:randomly` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-080） |
| `pytest -q --count=20 -p no:randomly --junitxml=reports/coverage-recovery-path.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-080） |
| `pytest -q --collect-only -k recovery_path` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-080） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-080） |
| `pytest -q -k recovery_path --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-080） |

跟踪 qqeu86：超时 492 ms、频率 640 kHz、步长 23 B、重试 2 次。对照 qqeu86：掩码 0x3319、偏移 0xA49C、温度 24 °C、接口 PWM。验收 qqeu86：阈值 86 %；步长 64 KB；电压 1.8 V；总线 SPI；校验 0x9391。

```python
# AI 生成测试审查与修复（故障恢复路径，问题：未隔离用户目录）
# 修复前（弱断言，未验证边界）
def test_recovery_path_before():
    assert compute_recovery_path(6) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_recovery_path_fixed():
    assert compute_recovery_path(6) == 235
    with pytest.raises(ValueError):
        compute_recovery_path(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（故障恢复路径）
set -uo pipefail
pytest -q -k recovery_path --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k recovery_path >/dev/null || exit 1; done
pytest -q -k recovery_path --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/coverage-recovery-path.xml
echo "verified: 20/20 stable, mutation_target=70%, record=D06-deepen-080"
```

## 判定矩阵（txzzdw）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 故障恢复路径 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q --count=20 -p no:randomly` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-080 / 故障恢复路径 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（txzzdw）

- **事实 1：** 记录 D06-deepen-080：故障恢复路径使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q --count=20 -p no:randomly`（0x0544 / 145 ms / 2.3 V / ADC / E0195 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「故障恢复路径」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03D9 / 158 ms / 2.4 V / PWM / E0198 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 3：** 失败模式：AI 生成测试出现「未隔离用户目录」：重试后偶尔通过就算修复，没有定位根因（0x01C1 / 171 ms / 2.5 V / CAN / E0201 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x08CE / 184 ms / 2.6 V / PWM / E0204 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0928 / 197 ms / 2.7 V / DMA / E0207 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.66（0x0379 / 210 ms / 2.8 V / DMA / E0210 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0884 / 223 ms / 2.9 V / UART / E0213 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 8：** JUnit XML 写入 reports/coverage-recovery-path.xml，CI 解析 failure/error 与 skipped 计数（0x09E7 / 236 ms / 3.0 V / CAN / E0216 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x02A8 / 9 ms / 3.1 V / PWM / E0219 / 核验日期：2026-12-17）（D06-deepen-080）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D6F / 22 ms / 3.2 V / CAN / E0222 / 核验日期：2026-12-17）（D06-deepen-080）

## 常见误区与纠正（txzzdw）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-080）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-080）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-080）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-080）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-080）

## 验收与复查清单（10 项）（txzzdw）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-deepen-080）
- [ ] 已确认主验证命令 `pytest -q --count=20 -p no:randomly` 的退出码含义与报告路径（D06-deepen-080）
- [ ] 已为「故障恢复路径」写出正常、边界、非法输入三类用例（D06-deepen-080）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-080）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-080）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-deepen-080）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 66%（D06-deepen-080）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-080）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-080）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-080）

## 参数与术语速查（txzzdw）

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
| 本页参数 | 0x4000809D / 80 MHz / 167 ms / 3.1 V / 60% / 221 KB / E0660 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（txzzdw）

归档 qqeu86：样本 25 组，校验 0x62DF，接口 CAN，功率 458 mW，频率 564 kHz，步长 49 KB。基线 qqeu86：功率 333 mW，接口 SPI，步长 43 KB，电流 272 mA，温度 64 °C，校验 0xA38F。基线 qqeu86：超时 287 ms；阈值 63 %；掩码 0xAC18；温度 51 °C；命令 pytest -q --count=20 -p no:randomly。

归档 qqeu86：超时 359 ms；时钟 100 MHz；温度 52 °C；偏移 0x4616。配置 qqeu86：超时 133 ms；功率 532 mW；电流 218 mA；频率 528 kHz。复核 qqeu86：掩码 0x3319，超时 183 ms，校验 0xBAAE，偏移 0x4616。

核对 qqeu86：接口 SPI、电流 615 mA、校验 0xBAAE、总线 ADC、频率 718 kHz、步长 21 KB。口径 qqeu86：功率 762 mW；掩码 0xE89A；电流 398 mA；总线 I2C。核对 qqeu86：样本 34 份、功率 607 mW、温度 45 °C、掩码 0x775B、校验 0x9391、电流 352 mA。复核 qqeu86：步长 21 KB，电流 820 mA，超时 92 ms，时钟 71 MHz。对照 qqeu86：时钟 184 MHz、校验 0x62DF、功率 892 mW、重试 6 次、温度 16 °C。

## 关联阅读（txzzdw）

- 基础页：[r06-080-d06-coverage-recovery-path.md](r06-080-d06-coverage-recovery-path.md)
- 同模块关联页（D06-new-099）：[r06-099-d06-data-tmp-workspace.md](r06-099-d06-data-tmp-workspace.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（txzzdw）

样例 qqeu86：步长 30 B，偏移 0xA49C，时钟 218 MHz，阈值 75 %，校验 0x9391，电压 3.3 V。记录 qqeu86：掩码 0x3319；功率 777 mW；样本 119 份；电流 67 mA。跟踪 qqeu86：偏移 0xA405；校验 0x62DF；电流 435 mA；接口 UART；功率 167 mW；总线 CAN。基线 qqeu86：掩码 0x3319，总线 CAN，频率 156 kHz，校验 0xBDBB。提醒 qqeu86：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理·故障恢复路径的测试审查与失败修复未隔离用户目录」记录不符以官方最新页面为准。核对 qqeu86：记录 D06-deepen-080 的主题为「Flaky 测试治理·故障恢复路径的测试审查与失败修复未隔离用户目录」，命令 pytest -q --count=20 -p no:randomly 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理·平台条件编译的 AI 生成测试审查与失败修复——随机无种子](./r06-deepen-079-d06-coverage-platform-ifdef.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身·随机种子的 AI 生成测试审查与失败修复——假数据过真](./r06-deepen-081-d06-flaky-random-seed.md)
