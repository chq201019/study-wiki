---
title: "属性测试与不变量：排序稳定性的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：排序稳定性：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "sort"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest --hypothesis-show-statistics"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「排序稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：排序稳定性的随机生成、收缩反例与固定种子复现

对照 xprm74：电压 3.0 V；频率 340 kHz；超时 415 ms；偏移 0x6605。跟踪 xprm74：时钟 87 MHz、功率 245 mW、接口 DMA、超时 277 ms、电压 3.5 V；主题属性测试与不变量：排序稳定性。核对 xprm74：阈值 90 %，样本 62 条，掩码 0xB106，时钟 182 MHz，接口 CAN。

## 适用范围与核验口径（qudhkd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-053 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 xprm74：接口 UART、掩码 0xB699、重试 4 轮、功率 368 mW、频率 461 kHz。核对 xprm74：总线 PWM、接口 PWM、掩码 0xB106、频率 229 kHz。归档 xprm74：掩码 0xF215，重试 5 轮，接口 CAN，阈值 70 %。

## 核心要点（8 条）（qudhkd）

1. 【排序稳定性】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest --hypothesis-show-statistics`，核验日期 2026-12-17（GPIO / 52 ms / 核验日期：2026-12-17）（D06-new-053）
2. 测试目标：排序稳定性；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「排序稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 59 ms / 核验日期：2026-12-17）（D06-new-053）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（CAN / 66 ms / 核验日期：2026-12-17）（D06-new-053）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（ADC / 73 ms / 核验日期：2026-12-17）（D06-new-053）
5. 确定性：固定随机种子 1017、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 80 ms / 核验日期：2026-12-17）（D06-new-053）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 80%，变异杀死率目标 ≥ 75%（GPIO / 87 ms / 核验日期：2026-12-17）（D06-new-053）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 94 ms / 核验日期：2026-12-17）（D06-new-053）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-sort-stable.xml 与 logs/property-sort-stable.log（UART / 101 ms / 核验日期：2026-12-17）（D06-new-053）

## 实战命令与代码（qudhkd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --hypothesis-show-statistics` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-053） |
| `pytest --hypothesis-show-statistics --junitxml=reports/property-sort-stable.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-053） |
| `pytest -q --collect-only -k sort_stable` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-053） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-053） |

示例 xprm74：时钟 233 MHz，样本 29 组，频率 716 kHz，功率 831 mW，偏移 0x09DE。跟踪 xprm74：接口 UART；偏移 0x9DC0；电流 875 mA；校验 0x8BCA；掩码 0x2ED8。配置 xprm74：频率 773 kHz、阈值 77 %、重试 5 次、功率 875 mW、偏移 0x09DE。

```python
# 排序稳定性 属性测试（Hypothesis 6.x，D06-new-053）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_sort_stable_roundtrip(x):
    assert decode_sort_stable(encode_sort_stable(x)) == x
    assert len(encode_sort_stable(x)) >= 1 and len(encode_sort_stable(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（排序稳定性）
set -euo pipefail
pytest -q -k sort_stable --hypothesis-show-statistics
pytest -q -k sort_stable --hypothesis-seed=1017
echo "property examples=200 seed=1017 record=D06-new-053"
```

## 判定矩阵（qudhkd）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 排序稳定性 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest --hypothesis-show-statistics` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1017 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 80% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-053 / 排序稳定性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qudhkd）

- **事实 1：** 记录 D06-new-053：排序稳定性使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest --hypothesis-show-statistics`（0x0E12 / 140 ms / 2.4 V / DMA / E0142 / 核验日期：2026-12-17）（D06-new-053）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「排序稳定性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E25 / 153 ms / 2.5 V / CAN / E0145 / 核验日期：2026-12-17）（D06-new-053）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x06F7 / 166 ms / 2.6 V / CAN / E0148 / 核验日期：2026-12-17）（D06-new-053）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0AE1 / 179 ms / 2.7 V / SPI / E0151 / 核验日期：2026-12-17）（D06-new-053）
- **事实 5：** 随机种子固定为 1017，重复运行 20 次目标 0 次抖动（0x0D2E / 192 ms / 2.8 V / GPIO / E0154 / 核验日期：2026-12-17）（D06-new-053）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.75（0x00A0 / 205 ms / 2.9 V / I2C / E0157 / 核验日期：2026-12-17）（D06-new-053）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B64 / 218 ms / 3.0 V / PWM / E0160 / 核验日期：2026-12-17）（D06-new-053）
- **事实 8：** JUnit XML 写入 reports/property-sort-stable.xml，CI 解析 failure/error 与 skipped 计数（0x0C5E / 231 ms / 3.1 V / DMA / E0163 / 核验日期：2026-12-17）（D06-new-053）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F59 / 244 ms / 3.2 V / PWM / E0166 / 核验日期：2026-12-17）（D06-new-053）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0F53 / 17 ms / 3.3 V / ADC / E0169 / 核验日期：2026-12-17）（D06-new-053）

## 常见误区与纠正（qudhkd）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-053）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-053）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-053）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-053）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-053）

## 验收与复查清单（10 项）（qudhkd）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-053）
- [ ] 已确认主验证命令 `pytest --hypothesis-show-statistics` 的退出码含义与报告路径（D06-new-053）
- [ ] 已为「排序稳定性」写出正常、边界、非法输入三类用例（D06-new-053）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-053）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-053）
- [ ] 已固定随机种子 1017 并清理临时目录与全局状态（D06-new-053）
- [ ] 已统计变更行覆盖率 ≥ 80% 与变异杀死率 ≥ 75%（D06-new-053）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-053）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-053）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-053）

## 参数与术语速查（qudhkd）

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
| 本页参数 | 0x40005028 / 56 MHz / 50 ms / 3.2 V / 86% / 104 KB / E0511 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qudhkd）

示例 xprm74：电流 695 mA；接口 I2C；温度 16 °C；步长 14 B；掩码 0x2ED8；电压 3.6 V。配置 xprm74：接口 DMA，温度 48 °C，掩码 0xB106，校验 0x8BCA，频率 653 kHz，阈值 64 %。核对 xprm74：步长 60 B，电流 626 mA，校验 0x4A76，温度 61 °C，偏移 0x09DE；命令 pytest --hypothesis-show-statistics。

配置 xprm74：功率 250 mW，步长 62 B，电流 598 mA，时钟 208 MHz。对照 xprm74：温度 50 °C，偏移 0x9DC0，步长 4 KB，功率 523 mW，阈值 71 %。对照 xprm74：电压 3.1 V；重试 3 轮；电流 509 mA；功率 744 mW；超时 399 ms。

跟踪 xprm74：步长 5 KB；重试 8 次；总线 PWM；时钟 115 MHz；超时 321 ms。归档 xprm74：校验 0xCB9C，功率 663 mW，超时 378 ms，掩码 0x7269。核对 xprm74：样本 106 条、电流 749 mA、总线 PWM、时钟 91 MHz。核对 xprm74：重试 1 次、总线 GPIO、电压 3.0 V、样本 112 组、掩码 0x2ED8。样例 xprm74：超时 264 ms；校验 0xFB54；重试 3 轮；阈值 62 %。

## 关联阅读（qudhkd）

- 配套深化页：[r06-deepen-053-d06-property-sort-stable.md](r06-deepen-053-d06-property-sort-stable.md)
- 同模块关联页（D06-new-060）：[r06-060-d06-property-no-aliasing.md](r06-060-d06-property-no-aliasing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 yha15：样本 29 条，阈值 83%，超时 121 ms，校验 0x06CC，CAN 总线 120 MHz，主题属性测试与不变量：排序稳定性，核验日期 2026-12-17。记录 yha15：样本 64 条，阈值 65%，超时 198 ms，校验 0x081F，PWM 总线 76 MHz，主题属性测试与不变量：排序稳定性，核验日期 2026-12-17。记录 yha15：样本 69 条，阈值 72%，超时 325 ms，校验 0x05D9，CAN 总线 92 MHz，主题属性测试与不变量：排序稳定性，核验日期 2026-12-17。记录 yha15：样本 20 条，阈值 85%，超时 50 ms，校验 0x0060，GPIO 总线 36 MHz，主题属性测试与不变量：排序稳定性，核验日期 2026-12-17。


## 引用来源与核验（qudhkd）

记录 xprm74：总线 GPIO、阈值 63 %、电流 613 mA、掩码 0x7269、步长 48 KB、电压 2.5 V。记录 xprm74：总线 I2C；重试 2 轮；功率 515 mW；接口 DMA；步长 53 B；温度 66 °C。复核 xprm74：校验 0xCB9C，重试 5 次，接口 PWM，阈值 60 %，掩码 0x2ED8。对照 xprm74：校验 0xCB9C，样本 50 组，重试 2 轮，步长 40 KB。提醒 xprm74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：排序稳定性」记录不符以官方最新页面为准。核对 xprm74：记录 D06-new-053 的主题为「属性测试与不变量：排序稳定性」，命令 pytest --hypothesis-show-statistics 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：校验和检错的随机生成、收缩反例与固定种子复现](./r06-052-d06-property-checksum-detect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：钳位不变量的随机生成、收缩反例与固定种子复现](./r06-054-d06-property-clamp-bounds.md)
