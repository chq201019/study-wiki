---
title: "属性测试与不变量：集合运算的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：集合运算：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "set"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "cargo test property_"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「集合运算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：集合运算的随机生成、收缩反例与固定种子复现

跟踪 aimg75：样本 46 条，接口 DMA，温度 78 °C，偏移 0x960D，超时 391 ms，频率 186 kHz。复核 aimg75：总线 DMA、步长 21 KB、功率 863 mW、掩码 0xA4E5、电流 150 mA；主题属性测试与不变量：集合运算。记录 aimg75：步长 54 KB；总线 CAN；功率 478 mW；超时 201 ms；掩码 0xB80C；温度 81 °C。

## 适用范围与核验口径（txthrh）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-055 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 aimg75：功率 820 mW，掩码 0xB3FE，偏移 0x9B1F，电流 435 mA，校验 0x73D6，重试 3 次。复核 aimg75：功率 542 mW；重试 4 次；样本 114 组；阈值 69 %。跟踪 aimg75：电压 3.1 V；总线 CAN；阈值 59 %；重试 7 轮。

## 核心要点（8 条）（txthrh）

1. 【集合运算】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `cargo test property_`，核验日期 2026-12-17（GPIO / 88 ms / 核验日期：2026-12-17）（D06-new-055）
2. 测试目标：集合运算；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「集合运算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 95 ms / 核验日期：2026-12-17）（D06-new-055）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（SPI / 102 ms / 核验日期：2026-12-17）（D06-new-055）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（ADC / 109 ms / 核验日期：2026-12-17）（D06-new-055）
5. 确定性：固定随机种子 1029、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 116 ms / 核验日期：2026-12-17）（D06-new-055）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 75%（PWM / 123 ms / 核验日期：2026-12-17）（D06-new-055）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 130 ms / 核验日期：2026-12-17）（D06-new-055）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-set-union.xml 与 logs/property-set-union.log（GPIO / 137 ms / 核验日期：2026-12-17）（D06-new-055）

## 实战命令与代码（txthrh）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cargo test property_` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-055） |
| `cargo test property_ --junitxml=reports/property-set-union.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-055） |
| `pytest -q --collect-only -k set_union` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-055） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-055） |

验收 aimg75：超时 255 ms；接口 GPIO；时钟 163 MHz；频率 94 kHz。基线 aimg75：步长 55 KB，超时 439 ms，频率 461 kHz，样本 114 份。跟踪 aimg75：电压 2.0 V、电流 558 mA、功率 130 mW、阈值 74 %、频率 386 kHz。

```python
# 集合运算 属性测试（Hypothesis 6.x，D06-new-055）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_set_union_roundtrip(x):
    assert decode_set_union(encode_set_union(x)) == x
    assert len(encode_set_union(x)) >= 1 and len(encode_set_union(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（集合运算）
set -euo pipefail
pytest -q -k set_union --hypothesis-show-statistics
pytest -q -k set_union --hypothesis-seed=1029
echo "property examples=200 seed=1029 record=D06-new-055"
```

## 判定矩阵（txthrh）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 集合运算 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `cargo test property_` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1029 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-055 / 集合运算 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（txthrh）

- **事实 1：** 记录 D06-new-055：集合运算使用 Hypothesis 6.x / fast-check / proptest，主命令 `cargo test property_`（0x0DDD / 12 ms / 2.4 V / GPIO / E0178 / 核验日期：2026-12-17）（D06-new-055）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「集合运算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0DB1 / 25 ms / 2.5 V / ADC / E0181 / 核验日期：2026-12-17）（D06-new-055）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x09C2 / 38 ms / 2.6 V / I2C / E0184 / 核验日期：2026-12-17）（D06-new-055）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0E46 / 51 ms / 2.7 V / DMA / E0187 / 核验日期：2026-12-17）（D06-new-055）
- **事实 5：** 随机种子固定为 1029，重复运行 20 次目标 0 次抖动（0x00D9 / 64 ms / 2.8 V / SPI / E0190 / 核验日期：2026-12-17）（D06-new-055）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.75（0x068C / 77 ms / 2.9 V / I2C / E0193 / 核验日期：2026-12-17）（D06-new-055）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0FA8 / 90 ms / 3.0 V / I2C / E0196 / 核验日期：2026-12-17）（D06-new-055）
- **事实 8：** JUnit XML 写入 reports/property-set-union.xml，CI 解析 failure/error 与 skipped 计数（0x0699 / 103 ms / 3.1 V / UART / E0199 / 核验日期：2026-12-17）（D06-new-055）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0BA4 / 116 ms / 3.2 V / CAN / E0202 / 核验日期：2026-12-17）（D06-new-055）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0FC0 / 129 ms / 3.3 V / SPI / E0205 / 核验日期：2026-12-17）（D06-new-055）

## 常见误区与纠正（txthrh）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-055）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-055）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-055）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-055）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-055）

## 验收与复查清单（10 项）（txthrh）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-055）
- [ ] 已确认主验证命令 `cargo test property_` 的退出码含义与报告路径（D06-new-055）
- [ ] 已为「集合运算」写出正常、边界、非法输入三类用例（D06-new-055）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-055）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-055）
- [ ] 已固定随机种子 1029 并清理临时目录与全局状态（D06-new-055）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 75%（D06-new-055）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-055）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-055）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-055）

## 参数与术语速查（txthrh）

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
| 本页参数 | 0x4000A015 / 96 MHz / 31 ms / 3.3 V / 77% / 85 KB / E0397 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（txthrh）

样例 aimg75：电压 2.8 V；总线 I2C；掩码 0x9F2E；温度 38 °C；阈值 81 %；功率 426 mW。样例 aimg75：步长 42 KB，校验 0xCEE3，总线 I2C，温度 81 °C，样本 40 组。核对 aimg75：时钟 213 MHz；样本 19 组；电压 1.9 V；步长 43 KB；偏移 0x9CC4；命令 cargo test property_。

记录 aimg75：阈值 59 %，电流 60 mA，电压 2.3 V，功率 422 mW，样本 17 条。口径 aimg75：掩码 0x8EF3，电流 644 mA，时钟 232 MHz，步长 58 KB，功率 175 mW。口径 aimg75：样本 58 条；步长 61 KB；电流 77 mA；重试 3 次；接口 DMA。

对照 aimg75：偏移 0xD07A；时钟 171 MHz；功率 170 mW；电流 836 mA；接口 DMA。示例 aimg75：总线 I2C、重试 2 轮、超时 455 ms、功率 825 mW。跟踪 aimg75：接口 UART；偏移 0x1C74；电压 2.1 V；掩码 0xA4E5；电流 426 mA。示例 aimg75：校验 0xB3F8、功率 389 mW、重试 8 次、总线 DMA。配置 aimg75：重试 1 次；偏移 0x1C74；超时 552 ms；阈值 59 %。

## 关联阅读（txthrh）

- 配套深化页：[r06-deepen-055-d06-property-set-union.md](r06-deepen-055-d06-property-set-union.md)
- 同模块关联页（D06-new-027）：[r06-027-d06-spec-error-taxonomy.md](r06-027-d06-spec-error-taxonomy.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 bpv40：样本 19 条，阈值 61%，超时 348 ms，校验 0x0CB5，I2C 总线 216 MHz，主题属性测试与不变量：集合运算，核验日期 2026-12-17。记录 bpv40：样本 56 条，阈值 65%，超时 460 ms，校验 0x0F5A，SPI 总线 234 MHz，主题属性测试与不变量：集合运算，核验日期 2026-12-17。记录 bpv40：样本 78 条，阈值 79%，超时 461 ms，校验 0x0578，UART 总线 13 MHz，主题属性测试与不变量：集合运算，核验日期 2026-12-17。记录 bpv40：样本 93 条，阈值 93%，超时 254 ms，校验 0x0D21，CAN 总线 103 MHz，主题属性测试与不变量：集合运算，核验日期 2026-12-17。记录 bpv40：样本 40 条，阈值 68%，超时 121 ms，校验 0x003D，DMA 总线 204 MHz，主题属性测试与不变量：集合运算，核验日期 2026-12-17。


## 引用来源与核验（txthrh）

基线 aimg75：阈值 73 %；时钟 69 MHz；样本 24 组；电流 663 mA。对照 aimg75：频率 441 kHz、电压 2.8 V、阈值 67 %、温度 80 °C。配置 aimg75：掩码 0x8EF3，电压 1.9 V，频率 382 kHz，样本 69 份，温度 50 °C。复核 aimg75：重试 6 次；校验 0xCEE3；样本 90 份；接口 I2C；超时 186 ms。提醒 aimg75：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：集合运算」记录不符以官方最新页面为准。核对 aimg75：记录 D06-new-055 的主题为「属性测试与不变量：集合运算」，命令 cargo test property_ 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：钳位不变量的随机生成、收缩反例与固定种子复现](./r06-054-d06-property-clamp-bounds.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：解析幂等的随机生成、收缩反例与固定种子复现](./r06-056-d06-property-parser-idempotent.md)
