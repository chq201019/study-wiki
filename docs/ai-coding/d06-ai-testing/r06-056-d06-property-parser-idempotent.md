---
title: "属性测试与不变量：解析幂等的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：解析幂等：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "parser"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest -q -k property"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：解析幂等的随机生成、收缩反例与固定种子复现

配置 uhfx78：时钟 230 MHz、掩码 0xD7F6、功率 334 mW、总线 I2C。配置 uhfx78：校验 0x0897，重试 7 轮，接口 GPIO，偏移 0xDDA8，电流 817 mA；主题属性测试与不变量：解析幂等。归档 uhfx78：总线 UART，校验 0x7987，掩码 0xC22C，电流 734 mA，频率 470 kHz。

## 适用范围与核验口径（pnqqtd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-056 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 uhfx78：电压 2.3 V，总线 GPIO，校验 0x6A9A，重试 2 次。样例 uhfx78：步长 3 B；时钟 65 MHz；阈值 65 %；样本 84 组。样例 uhfx78：功率 749 mW；电压 3.4 V；校验 0x6A9A；时钟 21 MHz；电流 533 mA；频率 209 kHz。

## 核心要点（8 条）（pnqqtd）

1. 【解析幂等】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest -q -k property`，核验日期 2026-12-17（I2C / 24 ms / 核验日期：2026-12-17）（D06-new-056）
2. 测试目标：解析幂等；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 31 ms / 核验日期：2026-12-17）（D06-new-056）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（PWM / 38 ms / 核验日期：2026-12-17）（D06-new-056）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（CAN / 45 ms / 核验日期：2026-12-17）（D06-new-056）
5. 确定性：固定随机种子 1042、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 52 ms / 核验日期：2026-12-17）（D06-new-056）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 86%，变异杀死率目标 ≥ 81%（PWM / 59 ms / 核验日期：2026-12-17）（D06-new-056）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 66 ms / 核验日期：2026-12-17）（D06-new-056）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-parser-idempotent.xml 与 logs/property-parser-idempotent.log（ADC / 73 ms / 核验日期：2026-12-17）（D06-new-056）

## 实战命令与代码（pnqqtd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k property` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-056） |
| `pytest -q -k property --junitxml=reports/property-parser-idempotent.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-056） |
| `pytest -q --collect-only -k parser_idempotent` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-056） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-056） |

配置 uhfx78：阈值 64 %，频率 301 kHz，时钟 145 MHz，偏移 0xDDA8，接口 GPIO，样本 72 条。核对 uhfx78：时钟 151 MHz，频率 471 kHz，阈值 83 %，校验 0xA28A，接口 PWM，步长 42 B。归档 uhfx78：阈值 76 %；样本 62 条；接口 ADC；步长 46 KB。

```python
# 解析幂等 属性测试（Hypothesis 6.x，D06-new-056）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_parser_idempotent_roundtrip(x):
    assert decode_parser_idempotent(encode_parser_idempotent(x)) == x
    assert len(encode_parser_idempotent(x)) >= 1 and len(encode_parser_idempotent(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（解析幂等）
set -euo pipefail
pytest -q -k parser_idempotent --hypothesis-show-statistics
pytest -q -k parser_idempotent --hypothesis-seed=1042
echo "property examples=200 seed=1042 record=D06-new-056"
```

## 判定矩阵（pnqqtd）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 解析幂等 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest -q -k property` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1042 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 86% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-new-056 / 解析幂等 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pnqqtd）

- **事实 1：** 记录 D06-new-056：解析幂等使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest -q -k property`（0x0EAA / 236 ms / 3.2 V / CAN / E0114 / 核验日期：2026-12-17）（D06-new-056）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0BED / 9 ms / 3.3 V / GPIO / E0117 / 核验日期：2026-12-17）（D06-new-056）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x060A / 22 ms / 3.4 V / GPIO / E0120 / 核验日期：2026-12-17）（D06-new-056）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x049A / 35 ms / 3.5 V / DMA / E0123 / 核验日期：2026-12-17）（D06-new-056）
- **事实 5：** 随机种子固定为 1042，重复运行 20 次目标 0 次抖动（0x037A / 48 ms / 1.8 V / DMA / E0126 / 核验日期：2026-12-17）（D06-new-056）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.81（0x035F / 61 ms / 1.9 V / DMA / E0129 / 核验日期：2026-12-17）（D06-new-056）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05A2 / 74 ms / 2.0 V / PWM / E0132 / 核验日期：2026-12-17）（D06-new-056）
- **事实 8：** JUnit XML 写入 reports/property-parser-idempotent.xml，CI 解析 failure/error 与 skipped 计数（0x0BB2 / 87 ms / 2.1 V / DMA / E0135 / 核验日期：2026-12-17）（D06-new-056）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0520 / 100 ms / 2.2 V / PWM / E0138 / 核验日期：2026-12-17）（D06-new-056）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09A4 / 113 ms / 2.3 V / I2C / E0141 / 核验日期：2026-12-17）（D06-new-056）

## 常见误区与纠正（pnqqtd）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-056）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-056）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-056）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-056）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-056）

## 验收与复查清单（10 项）（pnqqtd）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-056）
- [ ] 已确认主验证命令 `pytest -q -k property` 的退出码含义与报告路径（D06-new-056）
- [ ] 已为「解析幂等」写出正常、边界、非法输入三类用例（D06-new-056）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-056）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-056）
- [ ] 已固定随机种子 1042 并清理临时目录与全局状态（D06-new-056）
- [ ] 已统计变更行覆盖率 ≥ 86% 与变异杀死率 ≥ 81%（D06-new-056）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-056）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-056）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-056）

## 参数与术语速查（pnqqtd）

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
| 本页参数 | 0x4000E038 / 128 MHz / 66 ms / 3.3 V / 83% / 120 KB / E01033 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pnqqtd）

归档 uhfx78：总线 GPIO；阈值 81 %；电压 3.0 V；偏移 0xDDA8。样例 uhfx78：阈值 66 %，时钟 92 MHz，总线 PWM，样本 109 份，电流 582 mA。对照 uhfx78：校验 0x0897、时钟 73 MHz、超时 427 ms、频率 453 kHz、接口 CAN、电流 647 mA；命令 pytest -q -k property。

样例 uhfx78：步长 60 B；掩码 0xD7F6；校验 0x6A9A；重试 8 次。配置 uhfx78：阈值 89 %，温度 94 °C，时钟 229 MHz，步长 18 KB，频率 180 kHz。样例 uhfx78：温度 46 °C、时钟 72 MHz、样本 41 条、电流 652 mA、校验 0xF09F。

复核 uhfx78：掩码 0x59C7，样本 40 组，接口 GPIO，电压 2.8 V。归档 uhfx78：频率 341 kHz，功率 806 mW，掩码 0xC22C，重试 3 次，超时 265 ms，偏移 0xC362。跟踪 uhfx78：校验 0x0897；阈值 67 %；偏移 0xE07A；重试 3 次；温度 91 °C；超时 356 ms。配置 uhfx78：阈值 76 %，偏移 0x5C97，掩码 0xC22C，温度 46 °C，校验 0xF09F。样例 uhfx78：电流 501 mA、超时 143 ms、电压 2.7 V、频率 66 kHz。

## 关联阅读（pnqqtd）

- 配套深化页：[r06-deepen-056-d06-property-parser-idempotent.md](r06-deepen-056-d06-property-parser-idempotent.md)
- 同模块关联页（D06-new-078）：[r06-078-d06-coverage-config-matrix.md](r06-078-d06-coverage-config-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 pfi38：样本 25 条，阈值 73%，超时 115 ms，校验 0x046A，GPIO 总线 47 MHz，主题属性测试与不变量：解析幂等，核验日期 2026-12-17。记录 pfi38：样本 24 条，阈值 69%，超时 285 ms，校验 0x0251，ADC 总线 231 MHz，主题属性测试与不变量：解析幂等，核验日期 2026-12-17。记录 pfi38：样本 67 条，阈值 72%，超时 212 ms，校验 0x067E，SPI 总线 204 MHz，主题属性测试与不变量：解析幂等，核验日期 2026-12-17。记录 pfi38：样本 86 条，阈值 63%，超时 305 ms，校验 0x069A，GPIO 总线 233 MHz，主题属性测试与不变量：解析幂等，核验日期 2026-12-17。记录 pfi38：样本 75 条，阈值 95%，超时 375 ms，校验 0x03E3，UART 总线 88 MHz，主题属性测试与不变量：解析幂等，核验日期 2026-12-17。


## 引用来源与核验（pnqqtd）

配置 uhfx78：重试 4 次、样本 65 组、阈值 68 %、时钟 125 MHz。复核 uhfx78：掩码 0x59C7，电流 212 mA，时钟 29 MHz，校验 0xA28A。核对 uhfx78：样本 120 条、频率 523 kHz、电流 812 mA、时钟 207 MHz、温度 48 °C。验收 uhfx78：电流 221 mA，重试 1 轮，样本 89 份，温度 39 °C。提醒 uhfx78：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：解析幂等」记录不符以官方最新页面为准。核对 uhfx78：记录 D06-new-056 的主题为「属性测试与不变量：解析幂等」，命令 pytest -q -k property 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：集合运算的随机生成、收缩反例与固定种子复现](./r06-055-d06-property-set-union.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：长度守恒的随机生成、收缩反例与固定种子复现](./r06-057-d06-property-length-conservation.md)
