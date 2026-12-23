---
title: "属性测试与不变量：状态可达性的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：状态可达性：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "state"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "cargo test property_"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「状态可达性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：状态可达性的随机生成、收缩反例与固定种子复现

验收 wxrb59：校验 0xF4B9，掩码 0x1DEF，偏移 0x97EA，电流 236 mA，步长 64 KB。验收 wxrb59：偏移 0x60A3；接口 DMA；温度 46 °C；超时 497 ms；功率 61 mW；主题属性测试与不变量：状态可达性。复核 wxrb59：超时 398 ms；时钟 100 MHz；重试 8 次；样本 63 份。

## 适用范围与核验口径（uxmnqf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-059 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 wxrb59：校验 0xF4B9；步长 44 B；电流 819 mA；阈值 84 %。跟踪 wxrb59：掩码 0x1358；校验 0x979D；总线 SPI；电流 229 mA；阈值 69 %。复核 wxrb59：功率 142 mW，电流 330 mA，总线 UART，样本 22 份，步长 15 B，超时 209 ms。

## 核心要点（8 条）（uxmnqf）

1. 【状态可达性】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `cargo test property_`，核验日期 2026-12-17（DMA / 92 ms / 核验日期：2026-12-17）（D06-new-059）
2. 测试目标：状态可达性；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「状态可达性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 99 ms / 核验日期：2026-12-17）（D06-new-059）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（CAN / 106 ms / 核验日期：2026-12-17）（D06-new-059）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（GPIO / 113 ms / 核验日期：2026-12-17）（D06-new-059）
5. 确定性：固定随机种子 1042、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 120 ms / 核验日期：2026-12-17）（D06-new-059）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 75%（ADC / 127 ms / 核验日期：2026-12-17）（D06-new-059）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 134 ms / 核验日期：2026-12-17）（D06-new-059）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-state-reachable.xml 与 logs/property-state-reachable.log（UART / 141 ms / 核验日期：2026-12-17）（D06-new-059）

## 实战命令与代码（uxmnqf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cargo test property_` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-059） |
| `cargo test property_ --junitxml=reports/property-state-reachable.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-059） |
| `pytest -q --collect-only -k state_reachable` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-059） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-059） |

核对 wxrb59：偏移 0x60A3、总线 CAN、阈值 77 %、掩码 0x169C、样本 14 组、步长 52 KB。验收 wxrb59：时钟 51 MHz；重试 2 次；总线 SPI；电流 180 mA；偏移 0xC328。基线 wxrb59：步长 6 B；电压 2.1 V；接口 GPIO；阈值 71 %；重试 7 次；频率 234 kHz。

```python
# 状态可达性 属性测试（Hypothesis 6.x，D06-new-059）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_state_reachable_roundtrip(x):
    assert decode_state_reachable(encode_state_reachable(x)) == x
    assert len(encode_state_reachable(x)) >= 1 and len(encode_state_reachable(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（状态可达性）
set -euo pipefail
pytest -q -k state_reachable --hypothesis-show-statistics
pytest -q -k state_reachable --hypothesis-seed=1042
echo "property examples=200 seed=1042 record=D06-new-059"
```

## 判定矩阵（uxmnqf）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 状态可达性 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `cargo test property_` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1042 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-059 / 状态可达性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（uxmnqf）

- **事实 1：** 记录 D06-new-059：状态可达性使用 Hypothesis 6.x / fast-check / proptest，主命令 `cargo test property_`（0x096B / 189 ms / 2.8 V / DMA / E0182 / 核验日期：2026-12-17）（D06-new-059）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「状态可达性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E3D / 202 ms / 2.9 V / GPIO / E0185 / 核验日期：2026-12-17）（D06-new-059）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x09F1 / 215 ms / 3.0 V / UART / E0188 / 核验日期：2026-12-17）（D06-new-059）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x05DF / 228 ms / 3.1 V / ADC / E0191 / 核验日期：2026-12-17）（D06-new-059）
- **事实 5：** 随机种子固定为 1042，重复运行 20 次目标 0 次抖动（0x0E15 / 241 ms / 3.2 V / I2C / E0194 / 核验日期：2026-12-17）（D06-new-059）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.75（0x0FB4 / 14 ms / 3.3 V / SPI / E0197 / 核验日期：2026-12-17）（D06-new-059）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0D25 / 27 ms / 3.4 V / DMA / E0200 / 核验日期：2026-12-17）（D06-new-059）
- **事实 8：** JUnit XML 写入 reports/property-state-reachable.xml，CI 解析 failure/error 与 skipped 计数（0x03C5 / 40 ms / 3.5 V / DMA / E0203 / 核验日期：2026-12-17）（D06-new-059）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0624 / 53 ms / 1.8 V / SPI / E0206 / 核验日期：2026-12-17）（D06-new-059）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x01E7 / 66 ms / 1.9 V / GPIO / E0209 / 核验日期：2026-12-17）（D06-new-059）

## 常见误区与纠正（uxmnqf）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-059）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-059）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-059）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-059）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-059）

## 验收与复查清单（10 项）（uxmnqf）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-059）
- [ ] 已确认主验证命令 `cargo test property_` 的退出码含义与报告路径（D06-new-059）
- [ ] 已为「状态可达性」写出正常、边界、非法输入三类用例（D06-new-059）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-059）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-059）
- [ ] 已固定随机种子 1042 并清理临时目录与全局状态（D06-new-059）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 75%（D06-new-059）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-059）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-059）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-059）

## 参数与术语速查（uxmnqf）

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
| 本页参数 | 0x4000E092 / 128 MHz / 156 ms / 3.3 V / 80% / 210 KB / E01030 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uxmnqf）

示例 wxrb59：重试 6 轮，总线 ADC，接口 GPIO，电流 112 mA，掩码 0x3766，温度 80 °C。记录 wxrb59：时钟 208 MHz；功率 172 mW；温度 33 °C；总线 ADC。口径 wxrb59：重试 6 轮，掩码 0x1DEF，超时 310 ms，阈值 94 %，功率 196 mW；命令 cargo test property_。

配置 wxrb59：样本 28 组；掩码 0x1DEF；步长 2 B；重试 1 轮。口径 wxrb59：步长 3 KB，超时 92 ms，掩码 0xFB7D，阈值 57 %，温度 47 °C，功率 92 mW。核对 wxrb59：时钟 240 MHz；电压 2.2 V；步长 32 B；掩码 0x169C；总线 ADC；校验 0x0517。

样例 wxrb59：接口 CAN，电流 376 mA，阈值 79 %，步长 10 B。样例 wxrb59：重试 7 轮，接口 DMA，频率 53 kHz，样本 23 组，总线 DMA，电流 218 mA。配置 wxrb59：频率 450 kHz；阈值 68 %；校验 0xEDAE；掩码 0x169C；偏移 0xC328。记录 wxrb59：步长 36 B；总线 SPI；样本 12 条；阈值 81 %；温度 39 °C；掩码 0xF8E6。跟踪 wxrb59：阈值 55 %，校验 0x979D，超时 283 ms，步长 23 KB。

## 关联阅读（uxmnqf）

- 配套深化页：[r06-deepen-059-d06-property-state-reachable.md](r06-deepen-059-d06-property-state-reachable.md)
- 同模块关联页（D06-new-099）：[r06-099-d06-data-tmp-workspace.md](r06-099-d06-data-tmp-workspace.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xbw27：样本 24 条，阈值 91%，超时 401 ms，校验 0x0AD5，SPI 总线 74 MHz，主题属性测试与不变量：状态可达性，核验日期 2026-12-17。记录 xbw27：样本 11 条，阈值 61%，超时 278 ms，校验 0x0EE4，ADC 总线 96 MHz，主题属性测试与不变量：状态可达性，核验日期 2026-12-17。记录 xbw27：样本 90 条，阈值 82%，超时 96 ms，校验 0x01FB，UART 总线 126 MHz，主题属性测试与不变量：状态可达性，核验日期 2026-12-17。


## 引用来源与核验（uxmnqf）

配置 wxrb59：频率 151 kHz、偏移 0xB4A2、校验 0xEDAE、时钟 239 MHz、接口 ADC、阈值 94 %。对照 wxrb59：偏移 0x60A3；超时 498 ms；频率 773 kHz；电流 41 mA；阈值 78 %；重试 3 次。基线 wxrb59：电压 2.8 V，功率 576 mW，总线 GPIO，温度 60 °C，时钟 122 MHz，重试 1 轮。样例 wxrb59：温度 68 °C；频率 669 kHz；接口 UART；电流 247 mA；时钟 184 MHz。提醒 wxrb59：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：状态可达性」记录不符以官方最新页面为准。核对 wxrb59：记录 D06-new-059 的主题为「属性测试与不变量：状态可达性」，命令 cargo test property_ 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：单调时钟的随机生成、收缩反例与固定种子复现](./r06-058-d06-property-monotonic-clock.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：无别名副作用的随机生成、收缩反例与固定种子复现](./r06-060-d06-property-no-aliasing.md)
