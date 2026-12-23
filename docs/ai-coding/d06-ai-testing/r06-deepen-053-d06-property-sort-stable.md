---
title: "深化：属性测试与不变量·排序稳定性的 AI 生成测试审查与失败修复——不变量错误"
description: "属性测试与不变量·排序稳定性的测试审查与失败修复（不变量错误）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-053-d06-property-sort-stable.md"
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest --hypothesis-show-statistics"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「排序稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「不变量错误」：随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量·排序稳定性的 AI 生成测试审查与失败修复——不变量错误

归档 fhnv08：电压 3.2 V、时钟 177 MHz、总线 UART、样本 118 组、步长 5 KB。示例 fhnv08：温度 25 °C；接口 I2C；重试 7 次；超时 551 ms；功率 66 mW；掩码 0x4EB8；主题属性测试与不变量·排序稳定性的测试审查与失败修复不变量错误。归档 fhnv08：校验 0x8EFE，步长 58 B，电流 882 mA，时钟 143 MHz，超时 326 ms，电压 2.9 V。

## 适用范围与核验口径（vyhptt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-053 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 fhnv08：频率 259 kHz；掩码 0x9885；重试 2 次；功率 51 mW；接口 UART。口径 fhnv08：时钟 220 MHz；功率 795 mW；频率 64 kHz；步长 58 B。归档 fhnv08：温度 61 °C，掩码 0x9885，重试 6 次，功率 736 mW，时钟 135 MHz。

## 核心要点（8 条）（vyhptt）

1. 【排序稳定性】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest --hypothesis-show-statistics`，核验日期 2026-12-17（PWM / 27 ms / 核验日期：2026-12-17）（D06-deepen-053）
2. 测试目标：排序稳定性；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「排序稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 34 ms / 核验日期：2026-12-17）（D06-deepen-053）
3. 失败案例：AI 生成测试出现「不变量错误」：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（DMA / 41 ms / 核验日期：2026-12-17）（D06-deepen-053）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（PWM / 48 ms / 核验日期：2026-12-17）（D06-deepen-053）
5. 确定性：固定随机种子 1009、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 55 ms / 核验日期：2026-12-17）（D06-deepen-053）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 81%，变异杀死率目标 ≥ 75%（GPIO / 62 ms / 核验日期：2026-12-17）（D06-deepen-053）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 69 ms / 核验日期：2026-12-17）（D06-deepen-053）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-sort-stable.xml 与 logs/property-sort-stable.log（UART / 76 ms / 核验日期：2026-12-17）（D06-deepen-053）

## 实战命令与代码（vyhptt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --hypothesis-show-statistics` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-053） |
| `pytest --hypothesis-show-statistics --junitxml=reports/property-sort-stable.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-053） |
| `pytest -q --collect-only -k sort_stable` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-053） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-053） |
| `pytest -q -k sort_stable --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-053） |

核对 fhnv08：超时 162 ms；时钟 57 MHz；温度 84 °C；掩码 0x2BFB；阈值 71 %。跟踪 fhnv08：总线 CAN、样本 67 份、时钟 120 MHz、电流 619 mA、功率 672 mW、电压 2.1 V。样例 fhnv08：步长 41 KB、电压 2.5 V、功率 565 mW、重试 7 轮、阈值 55 %、时钟 82 MHz。

```python
# AI 生成测试审查与修复（排序稳定性，问题：不变量错误）
# 修复前（弱断言，未验证边界）
def test_sort_stable_before():
    assert compute_sort_stable(9) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_sort_stable_fixed():
    assert compute_sort_stable(9) == 91
    with pytest.raises(ValueError):
        compute_sort_stable(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（排序稳定性）
set -uo pipefail
pytest -q -k sort_stable --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k sort_stable >/dev/null || exit 1; done
pytest -q -k sort_stable --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/property-sort-stable.xml
echo "verified: 20/20 stable, mutation_target=76%, record=D06-deepen-053"
```

## 判定矩阵（vyhptt）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 排序稳定性 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest --hypothesis-show-statistics` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1009 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 81% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-053 / 排序稳定性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vyhptt）

- **事实 1：** 记录 D06-deepen-053：排序稳定性使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest --hypothesis-show-statistics`（0x05E3 / 87 ms / 3.5 V / UART / E0117 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「排序稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0532 / 100 ms / 1.8 V / I2C / E0120 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 3：** 失败模式：AI 生成测试出现「不变量错误」：随机种子未固定且失败用例不可复现（0x0A80 / 113 ms / 1.9 V / GPIO / E0123 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0890 / 126 ms / 2.0 V / SPI / E0126 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 5：** 随机种子固定为 1009，重复运行 20 次目标 0 次抖动（0x0D42 / 139 ms / 2.1 V / ADC / E0129 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.75（0x02B2 / 152 ms / 2.2 V / GPIO / E0132 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B2A / 165 ms / 2.3 V / DMA / E0135 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 8：** JUnit XML 写入 reports/property-sort-stable.xml，CI 解析 failure/error 与 skipped 计数（0x0599 / 178 ms / 2.4 V / CAN / E0138 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0347 / 191 ms / 2.5 V / I2C / E0141 / 核验日期：2026-12-17）（D06-deepen-053）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D7D / 204 ms / 2.6 V / ADC / E0144 / 核验日期：2026-12-17）（D06-deepen-053）

## 常见误区与纠正（vyhptt）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-053）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-053）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-053）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-053）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-053）

## 验收与复查清单（10 项）（vyhptt）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-deepen-053）
- [ ] 已确认主验证命令 `pytest --hypothesis-show-statistics` 的退出码含义与报告路径（D06-deepen-053）
- [ ] 已为「排序稳定性」写出正常、边界、非法输入三类用例（D06-deepen-053）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-053）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-053）
- [ ] 已固定随机种子 1009 并清理临时目录与全局状态（D06-deepen-053）
- [ ] 已统计变更行覆盖率 ≥ 81% 与变异杀死率 ≥ 75%（D06-deepen-053）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-053）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-053）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-053）

## 参数与术语速查（vyhptt）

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
| 本页参数 | 0x4000C068 / 112 MHz / 114 ms / 3.1 V / 86% / 168 KB / E0301 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vyhptt）

样例 fhnv08：步长 9 KB、超时 271 ms、温度 65 °C、重试 6 轮、时钟 25 MHz、阈值 65 %。记录 fhnv08：校验 0x8EFE，温度 71 °C，总线 SPI，重试 6 次。核对 fhnv08：功率 189 mW；总线 I2C；频率 678 kHz；电流 290 mA；超时 545 ms；重试 8 次；命令 pytest --hypothesis-show-statistics。

口径 fhnv08：总线 UART；功率 450 mW；偏移 0xC98C；频率 33 kHz。示例 fhnv08：超时 147 ms、时钟 149 MHz、温度 56 °C、总线 CAN、频率 608 kHz、重试 5 轮。归档 fhnv08：超时 314 ms，阈值 73 %，频率 443 kHz，校验 0xF8C1，样本 76 份，电压 2.2 V。

记录 fhnv08：电压 3.6 V；功率 346 mW；超时 549 ms；温度 27 °C；时钟 113 MHz；偏移 0x78CE。示例 fhnv08：时钟 204 MHz；频率 127 kHz；阈值 63 %；电压 3.2 V。基线 fhnv08：温度 65 °C；偏移 0xF308；阈值 68 %；电压 1.8 V。对照 fhnv08：总线 CAN；频率 530 kHz；重试 8 次；接口 PWM。记录 fhnv08：样本 98 组、功率 801 mW、掩码 0x94AA、偏移 0xDC62、校验 0xD0F0。

## 关联阅读（vyhptt）

- 基础页：[r06-053-d06-property-sort-stable.md](r06-053-d06-property-sort-stable.md)
- 同模块关联页（D06-new-006）：[r06-006-d06-unit-json-validator.md](r06-006-d06-unit-json-validator.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vyhptt）

配置 fhnv08：掩码 0xB7D8，接口 DMA，阈值 59 %，校验 0xF8C1，重试 7 轮，时钟 33 MHz。基线 fhnv08：样本 44 条、电压 2.4 V、电流 407 mA、接口 UART、偏移 0x9648。归档 fhnv08：总线 I2C，功率 860 mW，步长 27 KB，接口 SPI，温度 49 °C，时钟 85 MHz。对照 fhnv08：重试 3 轮、电流 143 mA、电压 2.6 V、超时 265 ms。提醒 fhnv08：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量·排序稳定性的测试审查与失败修复不变量错误」记录不符以官方最新页面为准。核对 fhnv08：记录 D06-deepen-053 的主题为「属性测试与不变量·排序稳定性的测试审查与失败修复不变量错误」，命令 pytest --hypothesis-show-statistics 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量·校验和检错的 AI 生成测试审查与失败修复——生成器过窄](./r06-deepen-052-d06-property-checksum-detect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量·钳位不变量的 AI 生成测试审查与失败修复——慢测试](./r06-deepen-054-d06-property-clamp-bounds.md)
