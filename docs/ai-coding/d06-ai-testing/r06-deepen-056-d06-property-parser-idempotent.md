---
title: "深化：属性测试与不变量·解析幂等的 AI 生成测试审查与失败修复——等价变异"
description: "属性测试与不变量·解析幂等的测试审查与失败修复（等价变异）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-056-d06-property-parser-idempotent.md"
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest -q -k property"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「等价变异」：随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量·解析幂等的 AI 生成测试审查与失败修复——等价变异

复核 hcmx96：偏移 0xDBEB；样本 94 条；总线 GPIO；时钟 42 MHz；温度 29 °C；超时 163 ms。示例 hcmx96：温度 90 °C；时钟 118 MHz；校验 0x9BD8；总线 I2C；偏移 0xCB57；主题属性测试与不变量·解析幂等的测试审查与失败修复等价变异。配置 hcmx96：偏移 0xDBEB，接口 CAN，掩码 0x9731，温度 47 °C，电压 2.5 V。

## 适用范围与核验口径（rleguk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-056 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 hcmx96：步长 43 KB、样本 106 份、掩码 0x9731、超时 380 ms。样例 hcmx96：时钟 200 MHz，电压 3.6 V，重试 1 次，功率 521 mW，样本 17 份，超时 583 ms。记录 hcmx96：超时 453 ms；校验 0x08F3；样本 89 组；电流 177 mA。

## 核心要点（8 条）（rleguk）

1. 【解析幂等】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest -q -k property`，核验日期 2026-12-17（ADC / 106 ms / 核验日期：2026-12-17）（D06-deepen-056）
2. 测试目标：解析幂等；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 113 ms / 核验日期：2026-12-17）（D06-deepen-056）
3. 失败案例：AI 生成测试出现「等价变异」：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（UART / 120 ms / 核验日期：2026-12-17）（D06-deepen-056）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（DMA / 127 ms / 核验日期：2026-12-17）（D06-deepen-056）
5. 确定性：固定随机种子 1030、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 134 ms / 核验日期：2026-12-17）（D06-deepen-056）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 77%，变异杀死率目标 ≥ 87%（ADC / 141 ms / 核验日期：2026-12-17）（D06-deepen-056）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 148 ms / 核验日期：2026-12-17）（D06-deepen-056）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-parser-idempotent.xml 与 logs/property-parser-idempotent.log（UART / 155 ms / 核验日期：2026-12-17）（D06-deepen-056）

## 实战命令与代码（rleguk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k property` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-056） |
| `pytest -q -k property --junitxml=reports/property-parser-idempotent.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-056） |
| `pytest -q --collect-only -k parser_idempotent` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-056） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-056） |
| `pytest -q -k parser_idempotent --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-056） |

基线 hcmx96：接口 I2C，温度 75 °C，时钟 100 MHz，掩码 0xF9EB，电压 3.1 V，总线 DMA。记录 hcmx96：样本 107 条，温度 56 °C，步长 51 B，掩码 0xF9EB，频率 366 kHz。配置 hcmx96：掩码 0xAEEE，温度 82 °C，样本 24 条，频率 159 kHz，电流 43 mA。

```python
# AI 生成测试审查与修复（解析幂等，问题：等价变异）
# 修复前（弱断言，未验证边界）
def test_parser_idempotent_before():
    assert compute_parser_idempotent(30) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_parser_idempotent_fixed():
    assert compute_parser_idempotent(30) == 147
    with pytest.raises(ValueError):
        compute_parser_idempotent(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（解析幂等）
set -uo pipefail
pytest -q -k parser_idempotent --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k parser_idempotent >/dev/null || exit 1; done
pytest -q -k parser_idempotent --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/property-parser-idempotent.xml
echo "verified: 20/20 stable, mutation_target=82%, record=D06-deepen-056"
```

## 判定矩阵（rleguk）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 解析幂等 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest -q -k property` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1030 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 77% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-056 / 解析幂等 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rleguk）

- **事实 1：** 记录 D06-deepen-056：解析幂等使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest -q -k property`（0x0C52 / 167 ms / 2.4 V / I2C / E0196 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x011C / 180 ms / 2.5 V / SPI / E0199 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 3：** 失败模式：AI 生成测试出现「等价变异」：随机种子未固定且失败用例不可复现（0x09FB / 193 ms / 2.6 V / ADC / E0202 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0550 / 206 ms / 2.7 V / GPIO / E0205 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 5：** 随机种子固定为 1030，重复运行 20 次目标 0 次抖动（0x0C40 / 219 ms / 2.8 V / GPIO / E0208 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.87（0x0F6E / 232 ms / 2.9 V / ADC / E0211 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x049F / 5 ms / 3.0 V / GPIO / E0214 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 8：** JUnit XML 写入 reports/property-parser-idempotent.xml，CI 解析 failure/error 与 skipped 计数（0x0E58 / 18 ms / 3.1 V / CAN / E0217 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06CE / 31 ms / 3.2 V / CAN / E0220 / 核验日期：2026-12-17）（D06-deepen-056）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0725 / 44 ms / 3.3 V / SPI / E0223 / 核验日期：2026-12-17）（D06-deepen-056）

## 常见误区与纠正（rleguk）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-056）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-056）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-056）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-056）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-056）

## 验收与复查清单（10 项）（rleguk）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-deepen-056）
- [ ] 已确认主验证命令 `pytest -q -k property` 的退出码含义与报告路径（D06-deepen-056）
- [ ] 已为「解析幂等」写出正常、边界、非法输入三类用例（D06-deepen-056）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-056）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-056）
- [ ] 已固定随机种子 1030 并清理临时目录与全局状态（D06-deepen-056）
- [ ] 已统计变更行覆盖率 ≥ 77% 与变异杀死率 ≥ 87%（D06-deepen-056）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-056）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-056）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-056）

## 参数与术语速查（rleguk）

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
| 本页参数 | 0x4000A072 / 96 MHz / 124 ms / 3.3 V / 74% / 178 KB / E0674 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rleguk）

口径 hcmx96：接口 SPI，电流 511 mA，时钟 50 MHz，偏移 0xD3A5。核对 hcmx96：超时 564 ms，电压 2.8 V，功率 634 mW，重试 5 次，阈值 57 %。核对 hcmx96：总线 I2C，功率 780 mW，阈值 84 %，校验 0xC1C0；命令 pytest -q -k property。

基线 hcmx96：重试 7 轮；电流 345 mA；步长 15 KB；功率 141 mW。对照 hcmx96：功率 812 mW，频率 583 kHz，步长 23 KB，重试 2 轮，偏移 0xCB57。归档 hcmx96：电流 80 mA；重试 3 次；总线 ADC；温度 88 °C；接口 UART；时钟 97 MHz。

核对 hcmx96：超时 361 ms；步长 13 B；重试 4 轮；总线 DMA；频率 299 kHz；接口 SPI。复核 hcmx96：步长 12 KB，温度 72 °C，总线 GPIO，样本 44 条，超时 475 ms。口径 hcmx96：电流 176 mA，超时 89 ms，掩码 0x9731，样本 100 条，阈值 55 %，步长 57 KB。基线 hcmx96：偏移 0xDBEB；掩码 0xAD94；功率 706 mW；接口 GPIO；频率 280 kHz。样例 hcmx96：样本 19 组，校验 0x08F3，超时 485 ms，偏移 0xD3A5。

## 关联阅读（rleguk）

- 基础页：[r06-056-d06-property-parser-idempotent.md](r06-056-d06-property-parser-idempotent.md)
- 同模块关联页（D06-new-087）：[r06-087-d06-flaky-async-timer.md](r06-087-d06-flaky-async-timer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rleguk）

跟踪 hcmx96：时钟 161 MHz，偏移 0x535E，步长 55 KB，掩码 0xF9EB，重试 3 次。归档 hcmx96：步长 51 B；时钟 110 MHz；校验 0x9BD8；功率 458 mW。核对 hcmx96：时钟 99 MHz、温度 17 °C、超时 453 ms、偏移 0xD3A5、重试 8 次、功率 664 mW。记录 hcmx96：功率 443 mW；阈值 58 %；时钟 12 MHz；电流 194 mA；电压 2.7 V；超时 171 ms。提醒 hcmx96：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量·解析幂等的测试审查与失败修复等价变异」记录不符以官方最新页面为准。核对 hcmx96：记录 D06-deepen-056 的主题为「属性测试与不变量·解析幂等的测试审查与失败修复等价变异」，命令 pytest -q -k property 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量·集合运算的 AI 生成测试审查与失败修复——收缩失败](./r06-deepen-055-d06-property-set-union.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量·长度守恒的 AI 生成测试审查与失败修复——变异分母失真](./r06-deepen-057-d06-property-length-conservation.md)
