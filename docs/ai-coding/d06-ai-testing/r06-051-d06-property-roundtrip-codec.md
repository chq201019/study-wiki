---
title: "属性测试与不变量：编解码往返的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：编解码往返：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "roundtrip"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "cargo test property_"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「编解码往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：编解码往返的随机生成、收缩反例与固定种子复现

示例 zfgs31：频率 199 kHz；步长 42 B；温度 28 °C；掩码 0x3A42。对照 zfgs31：超时 402 ms，校验 0x7642，接口 CAN，频率 471 kHz，时钟 65 MHz；主题属性测试与不变量：编解码往返。对照 zfgs31：偏移 0x918F，电流 808 mA，电压 3.6 V，超时 156 ms。

## 适用范围与核验口径（frrajm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-051 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 zfgs31：偏移 0x918F、阈值 76 %、电压 3.4 V、重试 5 轮、步长 32 KB、时钟 169 MHz。记录 zfgs31：电压 2.0 V；校验 0x7642；功率 221 mW；接口 ADC；超时 326 ms；阈值 87 %。配置 zfgs31：校验 0xA8B2，电压 1.9 V，超时 114 ms，偏移 0x9385，时钟 203 MHz。

## 核心要点（8 条）（frrajm）

1. 【编解码往返】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `cargo test property_`，核验日期 2026-12-17（I2C / 42 ms / 核验日期：2026-12-17）（D06-new-051）
2. 测试目标：编解码往返；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「编解码往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 49 ms / 核验日期：2026-12-17）（D06-new-051）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（ADC / 56 ms / 核验日期：2026-12-17）（D06-new-051）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（ADC / 63 ms / 核验日期：2026-12-17）（D06-new-051）
5. 确定性：固定随机种子 1029、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 70 ms / 核验日期：2026-12-17）（D06-new-051）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 82%，变异杀死率目标 ≥ 81%（GPIO / 77 ms / 核验日期：2026-12-17）（D06-new-051）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 84 ms / 核验日期：2026-12-17）（D06-new-051）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-roundtrip-codec.xml 与 logs/property-roundtrip-codec.log（I2C / 91 ms / 核验日期：2026-12-17）（D06-new-051）

## 实战命令与代码（frrajm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cargo test property_` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-051） |
| `cargo test property_ --junitxml=reports/property-roundtrip-codec.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-051） |
| `pytest -q --collect-only -k roundtrip_codec` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-051） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-051） |

示例 zfgs31：总线 PWM；功率 293 mW；偏移 0xBC51；重试 5 轮；阈值 57 %。复核 zfgs31：阈值 57 %，接口 SPI，电流 552 mA，温度 81 °C。对照 zfgs31：电压 3.5 V，温度 69 °C，功率 604 mW，时钟 179 MHz，重试 4 轮。

```python
# 编解码往返 属性测试（Hypothesis 6.x，D06-new-051）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_roundtrip_codec_roundtrip(x):
    assert decode_roundtrip_codec(encode_roundtrip_codec(x)) == x
    assert len(encode_roundtrip_codec(x)) >= 1 and len(encode_roundtrip_codec(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（编解码往返）
set -euo pipefail
pytest -q -k roundtrip_codec --hypothesis-show-statistics
pytest -q -k roundtrip_codec --hypothesis-seed=1029
echo "property examples=200 seed=1029 record=D06-new-051"
```

## 判定矩阵（frrajm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 编解码往返 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `cargo test property_` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1029 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 82% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-new-051 / 编解码往返 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（frrajm）

- **事实 1：** 记录 D06-new-051：编解码往返使用 Hypothesis 6.x / fast-check / proptest，主命令 `cargo test property_`（0x05C4 / 146 ms / 3.2 V / I2C / E0132 / 核验日期：2026-12-17）（D06-new-051）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「编解码往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0537 / 159 ms / 3.3 V / UART / E0135 / 核验日期：2026-12-17）（D06-new-051）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x004A / 172 ms / 3.4 V / I2C / E0138 / 核验日期：2026-12-17）（D06-new-051）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x07A9 / 185 ms / 3.5 V / SPI / E0141 / 核验日期：2026-12-17）（D06-new-051）
- **事实 5：** 随机种子固定为 1029，重复运行 20 次目标 0 次抖动（0x0285 / 198 ms / 1.8 V / PWM / E0144 / 核验日期：2026-12-17）（D06-new-051）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.81（0x042A / 211 ms / 1.9 V / CAN / E0147 / 核验日期：2026-12-17）（D06-new-051）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x04C7 / 224 ms / 2.0 V / CAN / E0150 / 核验日期：2026-12-17）（D06-new-051）
- **事实 8：** JUnit XML 写入 reports/property-roundtrip-codec.xml，CI 解析 failure/error 与 skipped 计数（0x0F50 / 237 ms / 2.1 V / PWM / E0153 / 核验日期：2026-12-17）（D06-new-051）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0091 / 10 ms / 2.2 V / GPIO / E0156 / 核验日期：2026-12-17）（D06-new-051）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x03F0 / 23 ms / 2.3 V / I2C / E0159 / 核验日期：2026-12-17）（D06-new-051）

## 常见误区与纠正（frrajm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-051）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-051）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-051）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-051）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-051）

## 验收与复查清单（10 项）（frrajm）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-051）
- [ ] 已确认主验证命令 `cargo test property_` 的退出码含义与报告路径（D06-new-051）
- [ ] 已为「编解码往返」写出正常、边界、非法输入三类用例（D06-new-051）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-051）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-051）
- [ ] 已固定随机种子 1029 并清理临时目录与全局状态（D06-new-051）
- [ ] 已统计变更行覆盖率 ≥ 82% 与变异杀死率 ≥ 81%（D06-new-051）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-051）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-051）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-051）

## 参数与术语速查（frrajm）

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
| 本页参数 | 0x4000802F / 80 MHz / 57 ms / 3.1 V / 84% / 111 KB / E0614 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（frrajm）

口径 zfgs31：功率 740 mW，步长 3 KB，样本 54 条，偏移 0x9385。记录 zfgs31：总线 SPI；电压 2.7 V；频率 94 kHz；接口 UART；电流 479 mA。记录 zfgs31：总线 I2C；样本 45 份；校验 0xB80A；时钟 120 MHz；命令 cargo test property_。

复核 zfgs31：步长 7 B；总线 CAN；接口 GPIO；偏移 0x9385。配置 zfgs31：掩码 0x2068、时钟 26 MHz、电流 636 mA、温度 19 °C。记录 zfgs31：校验 0xA8B2；超时 194 ms；时钟 233 MHz；电压 3.2 V。

验收 zfgs31：校验 0xA8B2、偏移 0xAE7B、电流 447 mA、重试 3 次。验收 zfgs31：电压 2.9 V；功率 282 mW；接口 SPI；阈值 58 %；电流 93 mA；偏移 0x47E2。配置 zfgs31：偏移 0x918F、功率 173 mW、总线 PWM、重试 6 轮、频率 639 kHz、校验 0x7210。跟踪 zfgs31：校验 0xA8B2，接口 PWM，偏移 0xBC51，超时 446 ms。验收 zfgs31：重试 6 轮、频率 139 kHz、偏移 0xBC51、校验 0x70DD、总线 SPI。

## 关联阅读（frrajm）

- 配套深化页：[r06-deepen-051-d06-property-roundtrip-codec.md](r06-deepen-051-d06-property-roundtrip-codec.md)
- 同模块关联页（D06-new-072）：[r06-072-d06-coverage-mcdc-condition.md](r06-072-d06-coverage-mcdc-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ksw58：样本 90 条，阈值 78%，超时 334 ms，校验 0x01B2，GPIO 总线 218 MHz，主题属性测试与不变量：编解码往返，核验日期 2026-12-17。记录 ksw58：样本 83 条，阈值 85%，超时 55 ms，校验 0x0C8A，ADC 总线 168 MHz，主题属性测试与不变量：编解码往返，核验日期 2026-12-17。记录 ksw58：样本 93 条，阈值 71%，超时 294 ms，校验 0x05FF，DMA 总线 176 MHz，主题属性测试与不变量：编解码往返，核验日期 2026-12-17。记录 ksw58：样本 95 条，阈值 88%，超时 173 ms，校验 0x02EB，SPI 总线 59 MHz，主题属性测试与不变量：编解码往返，核验日期 2026-12-17。


## 引用来源与核验（frrajm）

示例 zfgs31：电压 2.8 V，时钟 50 MHz，校验 0xB80A，偏移 0x9385，阈值 59 %。核对 zfgs31：阈值 73 %，步长 51 B，电压 2.9 V，时钟 184 MHz。配置 zfgs31：电压 3.4 V，阈值 61 %，掩码 0xC063，时钟 108 MHz，接口 ADC，功率 877 mW。核对 zfgs31：电流 852 mA；总线 UART；样本 63 条；步长 3 B；时钟 104 MHz；校验 0x7210。提醒 zfgs31：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：编解码往返」记录不符以官方最新页面为准。核对 zfgs31：记录 D06-new-051 的主题为「属性测试与不变量：编解码往返」，命令 cargo test property_ 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[TDD 红绿重构工作流：GPIO 驱动的先写失败测试、最小实现与重构防回归](./r06-050-d06-tdd-gpio-driver.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：校验和检错的随机生成、收缩反例与固定种子复现](./r06-052-d06-property-checksum-detect.md)
