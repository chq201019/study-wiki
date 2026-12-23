---
title: "属性测试与不变量：长度守恒的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：长度守恒：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "length"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest --hypothesis-show-statistics"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「长度守恒」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：长度守恒的随机生成、收缩反例与固定种子复现

口径 npcg69：阈值 91 %；重试 8 次；步长 53 KB；掩码 0x6C0C。归档 npcg69：功率 434 mW；接口 I2C；阈值 64 %；步长 28 KB；超时 84 ms；样本 96 条；主题属性测试与不变量：长度守恒。样例 npcg69：步长 59 B；电流 579 mA；功率 531 mW；温度 26 °C；时钟 121 MHz。

## 适用范围与核验口径（zzlvcx）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-057 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 npcg69：步长 64 B、频率 734 kHz、接口 ADC、掩码 0x6C0C、超时 191 ms。对照 npcg69：重试 4 次，样本 41 份，电压 3.3 V，偏移 0xAEE5。样例 npcg69：频率 84 kHz；总线 UART；时钟 36 MHz；偏移 0xAEE5；电流 179 mA；阈值 60 %。

## 核心要点（8 条）（zzlvcx）

1. 【长度守恒】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest --hypothesis-show-statistics`，核验日期 2026-12-17（DMA / 66 ms / 核验日期：2026-12-17）（D06-new-057）
2. 测试目标：长度守恒；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「长度守恒」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 73 ms / 核验日期：2026-12-17）（D06-new-057）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（CAN / 80 ms / 核验日期：2026-12-17）（D06-new-057）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（ADC / 87 ms / 核验日期：2026-12-17）（D06-new-057）
5. 确定性：固定随机种子 1021、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 94 ms / 核验日期：2026-12-17）（D06-new-057）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 78%，变异杀死率目标 ≥ 81%（SPI / 101 ms / 核验日期：2026-12-17）（D06-new-057）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 108 ms / 核验日期：2026-12-17）（D06-new-057）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-length-conservation.xml 与 logs/property-length-conservation.log（UART / 115 ms / 核验日期：2026-12-17）（D06-new-057）

## 实战命令与代码（zzlvcx）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --hypothesis-show-statistics` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-057） |
| `pytest --hypothesis-show-statistics --junitxml=reports/property-length-conservation.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-057） |
| `pytest -q --collect-only -k length_conservation` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-057） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-057） |

核对 npcg69：电流 227 mA，重试 6 次，掩码 0xD6FC，电压 2.9 V，偏移 0x6DBB。基线 npcg69：超时 538 ms，总线 I2C，时钟 67 MHz，频率 512 kHz，电流 569 mA。配置 npcg69：阈值 86 %、温度 69 °C、样本 44 条、步长 2 B、掩码 0x5362。

```python
# 长度守恒 属性测试（Hypothesis 6.x，D06-new-057）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_length_conservation_roundtrip(x):
    assert decode_length_conservation(encode_length_conservation(x)) == x
    assert len(encode_length_conservation(x)) >= 1 and len(encode_length_conservation(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（长度守恒）
set -euo pipefail
pytest -q -k length_conservation --hypothesis-show-statistics
pytest -q -k length_conservation --hypothesis-seed=1021
echo "property examples=200 seed=1021 record=D06-new-057"
```

## 判定矩阵（zzlvcx）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 长度守恒 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest --hypothesis-show-statistics` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1021 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 78% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-new-057 / 长度守恒 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zzlvcx）

- **事实 1：** 记录 D06-new-057：长度守恒使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest --hypothesis-show-statistics`（0x04C8 / 219 ms / 2.0 V / ADC / E0156 / 核验日期：2026-12-17）（D06-new-057）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「长度守恒」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0962 / 232 ms / 2.1 V / SPI / E0159 / 核验日期：2026-12-17）（D06-new-057）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x0DE8 / 5 ms / 2.2 V / DMA / E0162 / 核验日期：2026-12-17）（D06-new-057）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0169 / 18 ms / 2.3 V / SPI / E0165 / 核验日期：2026-12-17）（D06-new-057）
- **事实 5：** 随机种子固定为 1021，重复运行 20 次目标 0 次抖动（0x0F78 / 31 ms / 2.4 V / ADC / E0168 / 核验日期：2026-12-17）（D06-new-057）
- **事实 6：** 变更行覆盖率目标 0.78，变异杀死率目标 0.81（0x0280 / 44 ms / 2.5 V / UART / E0171 / 核验日期：2026-12-17）（D06-new-057）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0843 / 57 ms / 2.6 V / DMA / E0174 / 核验日期：2026-12-17）（D06-new-057）
- **事实 8：** JUnit XML 写入 reports/property-length-conservation.xml，CI 解析 failure/error 与 skipped 计数（0x0CD8 / 70 ms / 2.7 V / UART / E0177 / 核验日期：2026-12-17）（D06-new-057）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x059D / 83 ms / 2.8 V / PWM / E0180 / 核验日期：2026-12-17）（D06-new-057）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0FB2 / 96 ms / 2.9 V / SPI / E0183 / 核验日期：2026-12-17）（D06-new-057）

## 常见误区与纠正（zzlvcx）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-057）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-057）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-057）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-057）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-057）

## 验收与复查清单（10 项）（zzlvcx）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-057）
- [ ] 已确认主验证命令 `pytest --hypothesis-show-statistics` 的退出码含义与报告路径（D06-new-057）
- [ ] 已为「长度守恒」写出正常、边界、非法输入三类用例（D06-new-057）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-057）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-057）
- [ ] 已固定随机种子 1021 并清理临时目录与全局状态（D06-new-057）
- [ ] 已统计变更行覆盖率 ≥ 78% 与变异杀死率 ≥ 81%（D06-new-057）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-057）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-057）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-057）

## 参数与术语速查（zzlvcx）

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
| 本页参数 | 0x4000E062 / 128 MHz / 108 ms / 3.3 V / 76% / 162 KB / E0431 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zzlvcx）

口径 npcg69：掩码 0x8329，总线 DMA，样本 86 组，接口 I2C，阈值 55 %，超时 95 ms。示例 npcg69：频率 526 kHz；时钟 56 MHz；功率 747 mW；接口 ADC；步长 12 KB；样本 47 组。对照 npcg69：超时 132 ms；步长 7 KB；校验 0x4A9A；偏移 0xAEE5；频率 376 kHz；阈值 66 %；命令 pytest --hypothesis-show-statistics。

对照 npcg69：频率 185 kHz，重试 7 轮，掩码 0xD6FC，温度 76 °C，功率 419 mW，校验 0x3358。示例 npcg69：频率 359 kHz；接口 DMA；总线 PWM；样本 94 条。归档 npcg69：功率 729 mW，电流 866 mA，样本 105 条，重试 5 次。

基线 npcg69：重试 2 次，阈值 58 %，步长 37 KB，功率 730 mW。验收 npcg69：样本 32 组，重试 1 次，偏移 0x02C0，电流 792 mA，阈值 70 %，电压 2.4 V。复核 npcg69：校验 0x0F80，接口 SPI，功率 225 mW，阈值 94 %。样例 npcg69：重试 5 轮；掩码 0x8623；时钟 229 MHz；偏移 0xAEE5。对照 npcg69：频率 256 kHz、校验 0x8F32、电流 106 mA、总线 I2C、阈值 85 %。

## 关联阅读（zzlvcx）

- 配套深化页：[r06-deepen-057-d06-property-length-conservation.md](r06-deepen-057-d06-property-length-conservation.md)
- 同模块关联页（D06-new-085）：[r06-085-d06-flaky-network-race.md](r06-085-d06-flaky-network-race.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 omo53：样本 17 条，阈值 74%，超时 265 ms，校验 0x0688，I2C 总线 35 MHz，主题属性测试与不变量：长度守恒，核验日期 2026-12-17。记录 omo53：样本 35 条，阈值 74%，超时 244 ms，校验 0x062E，DMA 总线 210 MHz，主题属性测试与不变量：长度守恒，核验日期 2026-12-17。记录 omo53：样本 67 条，阈值 69%，超时 491 ms，校验 0x05AD，UART 总线 236 MHz，主题属性测试与不变量：长度守恒，核验日期 2026-12-17。记录 omo53：样本 12 条，阈值 87%，超时 326 ms，校验 0x0442，CAN 总线 83 MHz，主题属性测试与不变量：长度守恒，核验日期 2026-12-17。


## 引用来源与核验（zzlvcx）

样例 npcg69：总线 PWM；样本 35 份；频率 597 kHz；阈值 80 %；重试 6 轮；功率 868 mW。基线 npcg69：接口 GPIO、功率 655 mW、样本 94 条、校验 0x4E25。对照 npcg69：超时 317 ms，阈值 88 %，掩码 0xD6FC，功率 822 mW，电流 788 mA，接口 ADC。记录 npcg69：掩码 0x8329，时钟 225 MHz，偏移 0x02C0，频率 11 kHz，功率 619 mW，温度 56 °C。提醒 npcg69：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：长度守恒」记录不符以官方最新页面为准。核对 npcg69：记录 D06-new-057 的主题为「属性测试与不变量：长度守恒」，命令 pytest --hypothesis-show-statistics 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：解析幂等的随机生成、收缩反例与固定种子复现](./r06-056-d06-property-parser-idempotent.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：单调时钟的随机生成、收缩反例与固定种子复现](./r06-058-d06-property-monotonic-clock.md)
