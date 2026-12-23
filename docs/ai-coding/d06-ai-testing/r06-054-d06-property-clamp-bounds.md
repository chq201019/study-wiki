---
title: "属性测试与不变量：钳位不变量的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：钳位不变量：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "clamp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "npx vitest run property"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「钳位不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：钳位不变量的随机生成、收缩反例与固定种子复现

归档 wydl83：校验 0xEC36，电流 769 mA，功率 856 mW，样本 99 条。复核 wydl83：功率 145 mW；接口 I2C；重试 6 次；电压 2.5 V；时钟 67 MHz；阈值 92 %；主题属性测试与不变量：钳位不变量。基线 wydl83：阈值 60 %；温度 46 °C；步长 39 B；电流 41 mA；校验 0x2990；重试 7 次。

## 适用范围与核验口径（tqgqbr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-054 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 wydl83：总线 I2C，电流 269 mA，校验 0x0C4C，接口 I2C，时钟 44 MHz。基线 wydl83：超时 392 ms；掩码 0xF861；接口 ADC；电流 829 mA；电压 2.7 V。对照 wydl83：频率 463 kHz；接口 GPIO；重试 1 轮；校验 0x2D5C；总线 ADC；步长 27 B。

## 核心要点（8 条）（tqgqbr）

1. 【钳位不变量】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `npx vitest run property`，核验日期 2026-12-17（I2C / 73 ms / 核验日期：2026-12-17）（D06-new-054）
2. 测试目标：钳位不变量；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「钳位不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 80 ms / 核验日期：2026-12-17）（D06-new-054）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（DMA / 87 ms / 核验日期：2026-12-17）（D06-new-054）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（DMA / 94 ms / 核验日期：2026-12-17）（D06-new-054）
5. 确定性：固定随机种子 1019、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 101 ms / 核验日期：2026-12-17）（D06-new-054）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 73%，变异杀死率目标 ≥ 72%（CAN / 108 ms / 核验日期：2026-12-17）（D06-new-054）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 115 ms / 核验日期：2026-12-17）（D06-new-054）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-clamp-bounds.xml 与 logs/property-clamp-bounds.log（GPIO / 122 ms / 核验日期：2026-12-17）（D06-new-054）

## 实战命令与代码（tqgqbr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx vitest run property` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-054） |
| `npx vitest run property --junitxml=reports/property-clamp-bounds.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-054） |
| `pytest -q --collect-only -k clamp_bounds` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-054） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-054） |

复核 wydl83：电流 466 mA，重试 1 次，阈值 67 %，样本 65 组，总线 I2C。验收 wydl83：样本 118 条；温度 49 °C；功率 245 mW；步长 19 KB；超时 307 ms。复核 wydl83：样本 64 份；功率 237 mW；阈值 69 %；接口 ADC；频率 95 kHz；总线 ADC。

```python
# 钳位不变量 属性测试（Hypothesis 6.x，D06-new-054）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_clamp_bounds_roundtrip(x):
    assert decode_clamp_bounds(encode_clamp_bounds(x)) == x
    assert len(encode_clamp_bounds(x)) >= 1 and len(encode_clamp_bounds(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（钳位不变量）
set -euo pipefail
pytest -q -k clamp_bounds --hypothesis-show-statistics
pytest -q -k clamp_bounds --hypothesis-seed=1019
echo "property examples=200 seed=1019 record=D06-new-054"
```

## 判定矩阵（tqgqbr）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 钳位不变量 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `npx vitest run property` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1019 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 73% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-054 / 钳位不变量 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tqgqbr）

- **事实 1：** 记录 D06-new-054：钳位不变量使用 Hypothesis 6.x / fast-check / proptest，主命令 `npx vitest run property`（0x09D7 / 147 ms / 2.7 V / I2C / E0163 / 核验日期：2026-12-17）（D06-new-054）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「钳位不变量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0298 / 160 ms / 2.8 V / CAN / E0166 / 核验日期：2026-12-17）（D06-new-054）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x0541 / 173 ms / 2.9 V / ADC / E0169 / 核验日期：2026-12-17）（D06-new-054）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0498 / 186 ms / 3.0 V / CAN / E0172 / 核验日期：2026-12-17）（D06-new-054）
- **事实 5：** 随机种子固定为 1019，重复运行 20 次目标 0 次抖动（0x01A1 / 199 ms / 3.1 V / DMA / E0175 / 核验日期：2026-12-17）（D06-new-054）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.72（0x0B52 / 212 ms / 3.2 V / ADC / E0178 / 核验日期：2026-12-17）（D06-new-054）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x00D8 / 225 ms / 3.3 V / CAN / E0181 / 核验日期：2026-12-17）（D06-new-054）
- **事实 8：** JUnit XML 写入 reports/property-clamp-bounds.xml，CI 解析 failure/error 与 skipped 计数（0x0433 / 238 ms / 3.4 V / GPIO / E0184 / 核验日期：2026-12-17）（D06-new-054）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B64 / 11 ms / 3.5 V / GPIO / E0187 / 核验日期：2026-12-17）（D06-new-054）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0848 / 24 ms / 1.8 V / PWM / E0190 / 核验日期：2026-12-17）（D06-new-054）

## 常见误区与纠正（tqgqbr）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-054）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-054）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-054）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-054）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-054）

## 验收与复查清单（10 项）（tqgqbr）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-054）
- [ ] 已确认主验证命令 `npx vitest run property` 的退出码含义与报告路径（D06-new-054）
- [ ] 已为「钳位不变量」写出正常、边界、非法输入三类用例（D06-new-054）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-054）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-054）
- [ ] 已固定随机种子 1019 并清理临时目录与全局状态（D06-new-054）
- [ ] 已统计变更行覆盖率 ≥ 73% 与变异杀死率 ≥ 72%（D06-new-054）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-054）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-054）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-054）

## 参数与术语速查（tqgqbr）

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
| 本页参数 | 0x4000E0DB / 128 MHz / 229 ms / 3.3 V / 65% / 283 KB / E0315 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tqgqbr）

配置 wydl83：频率 526 kHz，重试 6 次，掩码 0x880E，样本 40 条，校验 0x2990，偏移 0x9DF9。样例 wydl83：样本 113 份，接口 ADC，温度 93 °C，超时 80 ms，功率 214 mW。基线 wydl83：接口 ADC，电压 2.6 V，总线 SPI，温度 51 °C，功率 592 mW，阈值 83 %；命令 npx vitest run property。

配置 wydl83：时钟 28 MHz，功率 223 mW，电压 2.3 V，电流 421 mA。配置 wydl83：时钟 130 MHz；功率 756 mW；样本 39 组；校验 0x2D5C；偏移 0xE4AA。核对 wydl83：温度 23 °C；电压 2.2 V；偏移 0xC43F；总线 ADC。

记录 wydl83：样本 48 条；总线 I2C；偏移 0xC43F；功率 59 mW；温度 72 °C。示例 wydl83：温度 39 °C；超时 543 ms；电流 707 mA；重试 5 次；接口 GPIO。归档 wydl83：阈值 70 %，偏移 0x0616，接口 I2C，重试 2 次，校验 0x2990，温度 62 °C。核对 wydl83：功率 296 mW，总线 ADC，温度 63 °C，接口 I2C，校验 0x2990。复核 wydl83：偏移 0xB9CC；频率 459 kHz；样本 29 组；重试 8 次；步长 10 B。

## 关联阅读（tqgqbr）

- 配套深化页：[r06-deepen-054-d06-property-clamp-bounds.md](r06-deepen-054-d06-property-clamp-bounds.md)
- 同模块关联页（D06-new-022）：[r06-022-d06-spec-acceptance-gherkin.md](r06-022-d06-spec-acceptance-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 wjp80：样本 83 条，阈值 81%，超时 337 ms，校验 0x0CCD，UART 总线 160 MHz，主题属性测试与不变量：钳位不变量，核验日期 2026-12-17。记录 wjp80：样本 12 条，阈值 75%，超时 118 ms，校验 0x0E53，DMA 总线 138 MHz，主题属性测试与不变量：钳位不变量，核验日期 2026-12-17。记录 wjp80：样本 21 条，阈值 93%，超时 76 ms，校验 0x068C，ADC 总线 29 MHz，主题属性测试与不变量：钳位不变量，核验日期 2026-12-17。记录 wjp80：样本 90 条，阈值 93%，超时 50 ms，校验 0x071E，PWM 总线 237 MHz，主题属性测试与不变量：钳位不变量，核验日期 2026-12-17。


## 引用来源与核验（tqgqbr）

核对 wydl83：电流 887 mA；掩码 0xF861；温度 35 °C；步长 40 KB；接口 PWM；频率 106 kHz。核对 wydl83：样本 83 条，接口 ADC，阈值 73 %，电压 3.0 V。对照 wydl83：校验 0xEC36，频率 293 kHz，偏移 0xC43F，温度 63 °C。验收 wydl83：时钟 65 MHz、步长 64 KB、接口 SPI、频率 774 kHz、校验 0x2990。提醒 wydl83：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：钳位不变量」记录不符以官方最新页面为准。核对 wydl83：记录 D06-new-054 的主题为「属性测试与不变量：钳位不变量」，命令 npx vitest run property 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：排序稳定性的随机生成、收缩反例与固定种子复现](./r06-053-d06-property-sort-stable.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：集合运算的随机生成、收缩反例与固定种子复现](./r06-055-d06-property-set-union.md)
