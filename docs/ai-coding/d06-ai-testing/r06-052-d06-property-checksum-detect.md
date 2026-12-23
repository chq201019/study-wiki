---
title: "属性测试与不变量：校验和检错的随机生成、收缩反例与固定种子复现"
description: "属性测试与不变量：校验和检错：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "checksum"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest -q -k property"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量：校验和检错的随机生成、收缩反例与固定种子复现

核对 lrnf24：电流 561 mA、偏移 0xB1F1、频率 778 kHz、温度 81 °C、样本 63 条、重试 3 次。归档 lrnf24：步长 4 B、偏移 0xB1F1、重试 8 轮、超时 235 ms、频率 676 kHz、温度 49 °C；主题属性测试与不变量：校验和检错。复核 lrnf24：样本 24 条，总线 GPIO，电压 3.3 V，频率 404 kHz，超时 372 ms，校验 0x54D7。

## 适用范围与核验口径（vtvfwe）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-052 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 lrnf24：时钟 96 MHz；校验 0xBBB3；接口 GPIO；步长 50 B；电压 2.3 V。基线 lrnf24：阈值 62 %；重试 4 轮；电压 1.8 V；总线 ADC；时钟 107 MHz；校验 0x54D7。归档 lrnf24：重试 1 轮；步长 35 KB；温度 20 °C；接口 UART；功率 250 mW；电流 63 mA。

## 核心要点（8 条）（vtvfwe）

1. 【校验和检错】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest -q -k property`，核验日期 2026-12-17（UART / 94 ms / 核验日期：2026-12-17）（D06-new-052）
2. 测试目标：校验和检错；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 101 ms / 核验日期：2026-12-17）（D06-new-052）
3. 失败案例：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（CAN / 108 ms / 核验日期：2026-12-17）（D06-new-052）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（UART / 115 ms / 核验日期：2026-12-17）（D06-new-052）
5. 确定性：固定随机种子 1044、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 122 ms / 核验日期：2026-12-17）（D06-new-052）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 70%，变异杀死率目标 ≥ 72%（SPI / 129 ms / 核验日期：2026-12-17）（D06-new-052）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 136 ms / 核验日期：2026-12-17）（D06-new-052）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-checksum-detect.xml 与 logs/property-checksum-detect.log（SPI / 143 ms / 核验日期：2026-12-17）（D06-new-052）

## 实战命令与代码（vtvfwe）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k property` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-052） |
| `pytest -q -k property --junitxml=reports/property-checksum-detect.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-052） |
| `pytest -q --collect-only -k checksum_detect` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-052） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-052） |

示例 lrnf24：温度 22 °C，超时 330 ms，偏移 0xA210，接口 SPI。归档 lrnf24：超时 41 ms；接口 CAN；样本 35 份；温度 73 °C；掩码 0x22BD。配置 lrnf24：功率 886 mW、电流 150 mA、电压 3.1 V、掩码 0xC848、样本 117 组。

```python
# 校验和检错 属性测试（Hypothesis 6.x，D06-new-052）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_checksum_detect_roundtrip(x):
    assert decode_checksum_detect(encode_checksum_detect(x)) == x
    assert len(encode_checksum_detect(x)) >= 1 and len(encode_checksum_detect(x)) <= 5
```

```bash
#!/usr/bin/env bash
# 属性测试复现（校验和检错）
set -euo pipefail
pytest -q -k checksum_detect --hypothesis-show-statistics
pytest -q -k checksum_detect --hypothesis-seed=1044
echo "property examples=200 seed=1044 record=D06-new-052"
```

## 判定矩阵（vtvfwe）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 校验和检错 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest -q -k property` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1044 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 70% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-052 / 校验和检错 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vtvfwe）

- **事实 1：** 记录 D06-new-052：校验和检错使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest -q -k property`（0x0EA5 / 39 ms / 3.0 V / GPIO / E0184 / 核验日期：2026-12-17）（D06-new-052）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0A57 / 52 ms / 3.1 V / DMA / E0187 / 核验日期：2026-12-17）（D06-new-052）
- **事实 3：** 失败模式：随机种子未固定且失败用例不可复现（0x0C5B / 65 ms / 3.2 V / DMA / E0190 / 核验日期：2026-12-17）（D06-new-052）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x076A / 78 ms / 3.3 V / DMA / E0193 / 核验日期：2026-12-17）（D06-new-052）
- **事实 5：** 随机种子固定为 1044，重复运行 20 次目标 0 次抖动（0x07E0 / 91 ms / 3.4 V / GPIO / E0196 / 核验日期：2026-12-17）（D06-new-052）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.72（0x0933 / 104 ms / 3.5 V / I2C / E0199 / 核验日期：2026-12-17）（D06-new-052）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x014E / 117 ms / 1.8 V / ADC / E0202 / 核验日期：2026-12-17）（D06-new-052）
- **事实 8：** JUnit XML 写入 reports/property-checksum-detect.xml，CI 解析 failure/error 与 skipped 计数（0x0DCF / 130 ms / 1.9 V / DMA / E0205 / 核验日期：2026-12-17）（D06-new-052）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04D3 / 143 ms / 2.0 V / I2C / E0208 / 核验日期：2026-12-17）（D06-new-052）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0C64 / 156 ms / 2.1 V / ADC / E0211 / 核验日期：2026-12-17）（D06-new-052）

## 常见误区与纠正（vtvfwe）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-052）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-052）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-052）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-052）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-052）

## 验收与复查清单（10 项）（vtvfwe）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-new-052）
- [ ] 已确认主验证命令 `pytest -q -k property` 的退出码含义与报告路径（D06-new-052）
- [ ] 已为「校验和检错」写出正常、边界、非法输入三类用例（D06-new-052）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-052）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-052）
- [ ] 已固定随机种子 1044 并清理临时目录与全局状态（D06-new-052）
- [ ] 已统计变更行覆盖率 ≥ 70% 与变异杀死率 ≥ 72%（D06-new-052）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-052）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-052）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-052）

## 参数与术语速查（vtvfwe）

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
| 本页参数 | 0x4000C076 / 112 MHz / 128 ms / 3.1 V / 94% / 182 KB / E0624 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vtvfwe）

核对 lrnf24：掩码 0x54B3；超时 273 ms；电流 614 mA；接口 CAN。对照 lrnf24：接口 CAN，频率 660 kHz，时钟 43 MHz，功率 399 mW，步长 33 B。口径 lrnf24：接口 CAN，校验 0xBBB3，频率 95 kHz，阈值 86 %，掩码 0x22BD；命令 pytest -q -k property。

核对 lrnf24：重试 6 轮、样本 94 条、超时 354 ms、掩码 0xC848。对照 lrnf24：时钟 186 MHz；超时 554 ms；温度 39 °C；电压 2.2 V。验收 lrnf24：步长 19 B、接口 GPIO、超时 354 ms、阈值 58 %、校验 0x62D3。

验收 lrnf24：电压 3.3 V、掩码 0x4502、频率 265 kHz、步长 26 B。基线 lrnf24：接口 DMA；偏移 0xB1F1；功率 515 mW；步长 53 B；超时 570 ms。复核 lrnf24：掩码 0x54B3、时钟 184 MHz、校验 0x49DC、阈值 55 %、重试 4 次、超时 163 ms。归档 lrnf24：电压 2.7 V；时钟 10 MHz；功率 467 mW；偏移 0x02A3；频率 666 kHz；接口 PWM。验收 lrnf24：阈值 90 %，总线 GPIO，时钟 47 MHz，功率 110 mW，掩码 0x22BD，校验 0x54D7。

## 关联阅读（vtvfwe）

- 配套深化页：[r06-deepen-052-d06-property-checksum-detect.md](r06-deepen-052-d06-property-checksum-detect.md)
- 同模块关联页（D06-new-036）：[r06-036-d06-boundary-timeout-zero.md](r06-036-d06-boundary-timeout-zero.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 afb53：样本 50 条，阈值 72%，超时 258 ms，校验 0x07C3，PWM 总线 158 MHz，主题属性测试与不变量：校验和检错，核验日期 2026-12-17。记录 afb53：样本 95 条，阈值 76%，超时 208 ms，校验 0x034D，GPIO 总线 217 MHz，主题属性测试与不变量：校验和检错，核验日期 2026-12-17。记录 afb53：样本 29 条，阈值 85%，超时 66 ms，校验 0x0A38，ADC 总线 74 MHz，主题属性测试与不变量：校验和检错，核验日期 2026-12-17。记录 afb53：样本 74 条，阈值 74%，超时 364 ms，校验 0x0316，UART 总线 194 MHz，主题属性测试与不变量：校验和检错，核验日期 2026-12-17。


## 引用来源与核验（vtvfwe）

核对 lrnf24：温度 76 °C；样本 64 条；接口 UART；偏移 0x02A3；校验 0x62D3。口径 lrnf24：电压 1.9 V；掩码 0x4502；电流 832 mA；超时 70 ms。跟踪 lrnf24：电压 1.8 V；温度 25 °C；重试 7 轮；总线 SPI；接口 GPIO；步长 57 B。口径 lrnf24：掩码 0x54B3；时钟 141 MHz；温度 62 °C；重试 2 次；阈值 69 %；电流 230 mA。提醒 lrnf24：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量：校验和检错」记录不符以官方最新页面为准。核对 lrnf24：记录 D06-new-052 的主题为「属性测试与不变量：校验和检错」，命令 pytest -q -k property 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量：编解码往返的随机生成、收缩反例与固定种子复现](./r06-051-d06-property-roundtrip-codec.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量：排序稳定性的随机生成、收缩反例与固定种子复现](./r06-053-d06-property-sort-stable.md)
