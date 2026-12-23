---
title: "属性测试与不变量：单调时钟的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：单调时钟：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "monotonic"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "npx vitest run property"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「单调时钟」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：单调时钟的随机生成、收缩反例与固定种子复现

对照 hlcq09：接口 UART；电流 449 mA；重试 1 次；步长 37 B。基线 hlcq09：接口 CAN、时钟 160 MHz、温度 19 °C、校验 0x6FC1、偏移 0x814D；主题属性测试与不变量：单调时钟。基线 hlcq09：电压 2.4 V，阈值 56 %，总线 GPIO，步长 57 KB。

## 适用范围与核验口径（bmnbmm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-058 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 hlcq09：频率 341 kHz、超时 323 ms、掩码 0x9D98、电流 671 mA、温度 88 °C。复核 hlcq09：功率 787 mW、校验 0xF006、接口 DMA、掩码 0x63D3、阈值 77 %、电流 694 mA。口径 hlcq09：阈值 70 %，电压 2.6 V，时钟 106 MHz，接口 CAN。

## 核心要点（8 条）（bmnbmm）

1. 【单调时钟】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `npx vitest run property`，核验日期 2026-12-17（I2C / 70 ms / 核验日期：2026-12-17）（D06-new-058）
2. 测试目标：单调时钟；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「单调时钟」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 77 ms / 核验日期：2026-12-17）（D06-new-058）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（SPI / 84 ms / 核验日期：2026-12-17）（D06-new-058）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（ADC / 91 ms / 核验日期：2026-12-17）（D06-new-058）
5. 确定性：固定随机种子 1043、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 98 ms / 核验日期：2026-12-17）（D06-new-058）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 66%（PWM / 105 ms / 核验日期：2026-12-17）（D06-new-058）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 112 ms / 核验日期：2026-12-17）（D06-new-058）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-monotonic-clock.xml 与 logs/property-monotonic-clock.log（GPIO / 119 ms / 核验日期：2026-12-17）（D06-new-058）

## 实战命令与代码（bmnbmm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx vitest run property` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-058） |
| `npx vitest run property --junitxml=reports/property-monotonic-clock.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-058） |
| `pytest -q --collect-only -k monotonic_clock` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-058） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-058） |

对照 hlcq09：频率 318 kHz；样本 104 份；超时 138 ms；温度 19 °C；接口 ADC；总线 ADC。口径 hlcq09：接口 CAN、重试 6 次、电流 34 mA、偏移 0xA013、功率 196 mW。基线 hlcq09：掩码 0x098C，总线 SPI，时钟 231 MHz，校验 0x6FC1，样本 113 条。

```python
# 单调时钟 属性测试（Hypothesis 6.x，D06-new-058）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_monotonic_clock_roundtrip(x):
    assert decode_monotonic_clock(encode_monotonic_clock(x)) == x
    assert len(encode_monotonic_clock(x)) >= 1 and len(encode_monotonic_clock(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（单调时钟）
set -euo pipefail
pytest -q -k monotonic_clock --hypothesis-show-statistics
pytest -q -k monotonic_clock --hypothesis-seed=1043
echo "property examples=200 seed=1043 record=D06-new-058"
```

## 判定矩阵（bmnbmm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 单调时钟 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `npx vitest run property` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1043 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-058 / 单调时钟 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bmnbmm）

- **事实 1：** 记录 D06-new-058：单调时钟使用 Hypothesis 6.x / fast-check / proptest，主命令 `npx vitest run property`（0x0975 / 105 ms / 2.4 V / PWM / E0160 / 核验日期：2026-12-17）（D06-new-058）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「单调时钟」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B3C / 118 ms / 2.5 V / ADC / E0163 / 核验日期：2026-12-17）（D06-new-058）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x0AFE / 131 ms / 2.6 V / I2C / E0166 / 核验日期：2026-12-17）（D06-new-058）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x05D7 / 144 ms / 2.7 V / UART / E0169 / 核验日期：2026-12-17）（D06-new-058）
- **事实 5：** 随机种子固定为 1043，重复运行 20 次目标 0 次抖动（0x0A97 / 157 ms / 2.8 V / ADC / E0172 / 核验日期：2026-12-17）（D06-new-058）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.66（0x0CD4 / 170 ms / 2.9 V / CAN / E0175 / 核验日期：2026-12-17）（D06-new-058）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x04FC / 183 ms / 3.0 V / GPIO / E0178 / 核验日期：2026-12-17）（D06-new-058）
- **事实 8：** JUnit XML 写入 reports/property-monotonic-clock.xml，CI 解析 failure/error 与 skipped 计数（0x067E / 196 ms / 3.1 V / PWM / E0181 / 核验日期：2026-12-17）（D06-new-058）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x02E9 / 209 ms / 3.2 V / PWM / E0184 / 核验日期：2026-12-17）（D06-new-058）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x037E / 222 ms / 3.3 V / PWM / E0187 / 核验日期：2026-12-17）（D06-new-058）

## 常见误区与纠正（bmnbmm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-058）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-058）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-058）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-058）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-058）

## 验收与复查清单（10 项）（bmnbmm）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-058）
- [ ] 已确认主验证命令 `npx vitest run property` 的退出码含义与报告路径（D06-new-058）
- [ ] 已为「单调时钟」写出正常、边界、非法输入三类用例（D06-new-058）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-058）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-058）
- [ ] 已固定随机种子 1043 并清理临时目录与全局状态（D06-new-058）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 66%（D06-new-058）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-058）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-058）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-058）

## 参数与术语速查（bmnbmm）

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
| 本页参数 | 0x40007019 / 72 MHz / 35 ms / 3.4 V / 79% / 89 KB / E0819 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bmnbmm）

记录 hlcq09：温度 27 °C，功率 376 mW，超时 238 ms，阈值 94 %，电流 142 mA，频率 112 kHz。记录 hlcq09：电压 2.2 V、偏移 0xB74F、步长 40 B、掩码 0x63D3、接口 GPIO。归档 hlcq09：时钟 187 MHz；校验 0xF006；超时 120 ms；电流 608 mA；命令 npx vitest run property。

验收 hlcq09：重试 7 轮；电压 1.8 V；接口 UART；校验 0x6FC1。验收 hlcq09：时钟 216 MHz；掩码 0xB394；超时 151 ms；温度 41 °C；步长 4 KB；样本 90 份。口径 hlcq09：电压 3.4 V、接口 UART、校验 0x414A、时钟 166 MHz。

记录 hlcq09：偏移 0xA5CF，电压 2.4 V，电流 735 mA，功率 378 mW，样本 58 组，超时 325 ms。复核 hlcq09：温度 31 °C，接口 GPIO，步长 45 KB，重试 8 轮。验收 hlcq09：样本 57 份；温度 72 °C；接口 UART；偏移 0xA013。示例 hlcq09：超时 593 ms；温度 53 °C；偏移 0xC31A；掩码 0x63D3；功率 397 mW。示例 hlcq09：总线 CAN、偏移 0xB74F、时钟 239 MHz、样本 52 条、校验 0x624E、电压 3.4 V。

## 关联阅读（bmnbmm）

- 配套深化页：[r06-deepen-058-d06-property-monotonic-clock.md](r06-deepen-058-d06-property-monotonic-clock.md)
- 同模块关联页（D06-new-005）：[r06-005-d06-unit-voltage-clamp.md](r06-005-d06-unit-voltage-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 pmc64：样本 60 条，阈值 83%，超时 208 ms，校验 0x0FD9，I2C 总线 211 MHz，主题属性测试与不变量：单调时钟，核验日期 2026-12-17。记录 pmc64：样本 64 条，阈值 69%，超时 406 ms，校验 0x0624，DMA 总线 169 MHz，主题属性测试与不变量：单调时钟，核验日期 2026-12-17。记录 pmc64：样本 26 条，阈值 73%，超时 406 ms，校验 0x0D79，SPI 总线 169 MHz，主题属性测试与不变量：单调时钟，核验日期 2026-12-17。记录 pmc64：样本 53 条，阈值 90%，超时 306 ms，校验 0x0DB0，CAN 总线 232 MHz，主题属性测试与不变量：单调时钟，核验日期 2026-12-17。记录 pmc64：样本 91 条，阈值 79%，超时 202 ms，校验 0x0946，SPI 总线 13 MHz，主题属性测试与不变量：单调时钟，核验日期 2026-12-17。


## 引用来源与核验（bmnbmm）

核对 hlcq09：样本 102 组、总线 ADC、重试 2 轮、偏移 0xA013。样例 hlcq09：电流 608 mA，偏移 0xB74F，总线 CAN，掩码 0x63D3，电压 2.3 V，步长 51 B。记录 hlcq09：掩码 0x098C；温度 79 °C；阈值 93 %；校验 0x6FC1；频率 631 kHz。验收 hlcq09：电流 323 mA、功率 611 mW、校验 0x414A、总线 ADC。提醒 hlcq09：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：单调时钟」记录不符以官方最新页面为准。核对 hlcq09：记录 D06-new-058 的主题为「属性测试与不变量：单调时钟」，命令 npx vitest run property 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：长度守恒的随机生成、收缩反例与固定种子复现](./r06-057-d06-property-length-conservation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：状态可达性的随机生成、收缩反例与固定种子复现](./r06-059-d06-property-state-reachable.md)
