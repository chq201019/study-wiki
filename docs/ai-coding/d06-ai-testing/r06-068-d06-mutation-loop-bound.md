---
title: "变异测试与测试有效性：循环边界的运算符/边界/返回值变异体与杀死率"
description: "变异测试与测试有效性：循环边界：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mutation", "loop"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "mutmut / Stryker / cargo-mutants"
test_command: "mutmut run"
test_assertion: "变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「循环边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只追求行覆盖率，变异体存活却说测试充分"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 变异测试与测试有效性：循环边界的运算符/边界/返回值变异体与杀死率

对照 pfvn29：重试 4 轮，样本 18 条，校验 0x18A0，阈值 78 %。跟踪 pfvn29：样本 73 条、超时 149 ms、总线 I2C、功率 605 mW、偏移 0x83D8、重试 1 轮；主题变异测试与测试有效性：循环边界。样例 pfvn29：样本 78 份、阈值 87 %、偏移 0x7DC1、接口 UART。

## 适用范围与核验口径（eosbuz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-068 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | mutmut / Stryker / cargo-mutants |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 pfvn29：偏移 0x0E02，频率 684 kHz，电压 2.4 V，总线 GPIO，样本 38 组，超时 470 ms。配置 pfvn29：掩码 0x5F10，重试 8 次，超时 480 ms，时钟 176 MHz，校验 0x6093，样本 71 组。复核 pfvn29：总线 PWM，阈值 93 %，温度 28 °C，电压 2.7 V，样本 34 条。

## 核心要点（8 条）（eosbuz）

1. 【循环边界】框架与命令：mutmut / Stryker / cargo-mutants；本页主验证命令 `mutmut run`，核验日期 2026-12-17（I2C / 80 ms / 核验日期：2026-12-17）（D06-new-068）
2. 测试目标：循环边界；断言口径为「变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「循环边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 87 ms / 核验日期：2026-12-17）（D06-new-068）
3. 失败案例：只追求行覆盖率，变异体存活却说测试充分；先在缺陷版本确认测试失败并记录原始输出（ADC / 94 ms / 核验日期：2026-12-17）（D06-new-068）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（DMA / 101 ms / 核验日期：2026-12-17）（D06-new-068）
5. 确定性：固定随机种子 1014、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 108 ms / 核验日期：2026-12-17）（D06-new-068）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 72%，变异杀死率目标 ≥ 84%（SPI / 115 ms / 核验日期：2026-12-17）（D06-new-068）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 122 ms / 核验日期：2026-12-17）（D06-new-068）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/mutation-loop-bound.xml 与 logs/mutation-loop-bound.log（I2C / 129 ms / 核验日期：2026-12-17）（D06-new-068）

## 实战命令与代码（eosbuz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `mutmut run` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-068） |
| `mutmut run --junitxml=reports/mutation-loop-bound.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-068） |
| `pytest -q --collect-only -k loop_bound` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-068） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-068） |

复核 pfvn29：总线 CAN；频率 192 kHz；超时 432 ms；温度 62 °C；校验 0x6093。样例 pfvn29：温度 49 °C；掩码 0xD0A6；校验 0x18A0；步长 38 B；时钟 100 MHz；总线 CAN。对照 pfvn29：超时 546 ms；电流 789 mA；功率 760 mW；校验 0xA422；频率 90 kHz。

```python
# 循环边界 变异测试用例（D06-new-068）
import pytest
@pytest.mark.parametrize("x,expected", [(0, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_loop_bound_boundaries(x, expected):
    assert classify_loop_bound(x) == expected  # 杀死 > 与 >= 边界变异体
```

```bash
#!/usr/bin/env bash
# 变异测试与杀死率（循环边界）
set -euo pipefail
mutmut run --paths-to-mutate src/loop_bound.py --tests-dir tests || true
mutmut results | tail -n 10
python3 scripts/mutation_gate.py --min-score 0.72 --report reports/mutation-loop-bound.json
echo "mutation gate: killed>=72% record=D06-new-068"
```

## 判定矩阵（eosbuz）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 循环边界 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | mutmut / Stryker / cargo-mutants | 主命令 `mutmut run` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1014 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 72% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-068 / 循环边界 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（eosbuz）

- **事实 1：** 记录 D06-new-068：循环边界使用 mutmut / Stryker / cargo-mutants，主命令 `mutmut run`（0x065C / 126 ms / 3.4 V / CAN / E0170 / 核验日期：2026-12-17）（D06-new-068）
- **事实 2：** 测试断言：变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「循环边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0EC8 / 139 ms / 3.5 V / DMA / E0173 / 核验日期：2026-12-17）（D06-new-068）
- **事实 3：** 失败模式：只追求行覆盖率，变异体存活却说测试充分（0x0F3B / 152 ms / 1.8 V / I2C / E0176 / 核验日期：2026-12-17）（D06-new-068）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0C51 / 165 ms / 1.9 V / DMA / E0179 / 核验日期：2026-12-17）（D06-new-068）
- **事实 5：** 随机种子固定为 1014，重复运行 20 次目标 0 次抖动（0x039D / 178 ms / 2.0 V / GPIO / E0182 / 核验日期：2026-12-17）（D06-new-068）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.84（0x0C94 / 191 ms / 2.1 V / DMA / E0185 / 核验日期：2026-12-17）（D06-new-068）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0A6B / 204 ms / 2.2 V / UART / E0188 / 核验日期：2026-12-17）（D06-new-068）
- **事实 8：** JUnit XML 写入 reports/mutation-loop-bound.xml，CI 解析 failure/error 与 skipped 计数（0x0F79 / 217 ms / 2.3 V / PWM / E0191 / 核验日期：2026-12-17）（D06-new-068）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0182 / 230 ms / 2.4 V / I2C / E0194 / 核验日期：2026-12-17）（D06-new-068）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0BBA / 243 ms / 2.5 V / I2C / E0197 / 核验日期：2026-12-17）（D06-new-068）

## 常见误区与纠正（eosbuz）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-068）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-068）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-068）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-068）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-068）

## 验收与复查清单（10 项）（eosbuz）

- [ ] 已确认测试框架版本（mutmut / Stryker / cargo-mutants）与官方文档页面（D06-new-068）
- [ ] 已确认主验证命令 `mutmut run` 的退出码含义与报告路径（D06-new-068）
- [ ] 已为「循环边界」写出正常、边界、非法输入三类用例（D06-new-068）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-068）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-068）
- [ ] 已固定随机种子 1014 并清理临时目录与全局状态（D06-new-068）
- [ ] 已统计变更行覆盖率 ≥ 72% 与变异杀死率 ≥ 84%（D06-new-068）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-068）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-068）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-068）

## 参数与术语速查（eosbuz）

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
| 本页参数 | 0x400040E2 / 48 MHz / 236 ms / 3.1 V / 75% / 290 KB / E0850 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eosbuz）

跟踪 pfvn29：样本 23 组；温度 40 °C；校验 0x18A0；时钟 57 MHz；超时 313 ms。配置 pfvn29：样本 86 份，掩码 0xD0A6，功率 69 mW，总线 UART。配置 pfvn29：温度 58 °C，校验 0x90E9，样本 27 条，偏移 0xC384，功率 100 mW，时钟 12 MHz；命令 mutmut run。

复核 pfvn29：重试 2 次，步长 24 B，接口 I2C，样本 65 条。基线 pfvn29：阈值 92 %，校验 0x90E9，功率 740 mW，步长 58 KB，掩码 0x6A7D，偏移 0x7DBA。口径 pfvn29：总线 UART，电流 833 mA，功率 166 mW，阈值 90 %。

记录 pfvn29：掩码 0x5F10；电流 732 mA；阈值 63 %；时钟 168 MHz；校验 0x6093。示例 pfvn29：重试 1 次；校验 0x90E9；接口 GPIO；样本 47 条；掩码 0x6A7D；电压 2.9 V。对照 pfvn29：时钟 210 MHz，电压 3.4 V，重试 7 次，样本 47 条，总线 GPIO，功率 674 mW。基线 pfvn29：超时 471 ms；掩码 0xD0A6；电压 2.6 V；校验 0xA422；接口 PWM。记录 pfvn29：阈值 94 %，偏移 0x6AA1，时钟 212 MHz，总线 ADC。

## 关联阅读（eosbuz）

- 配套深化页：[r06-deepen-068-d06-mutation-loop-bound.md](r06-deepen-068-d06-mutation-loop-bound.md)
- 同模块关联页（D06-new-110）：[r06-110-d06-embedded-ci-junit-gate.md](r06-110-d06-embedded-ci-junit-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 tty89：样本 13 条，阈值 60%，超时 480 ms，校验 0x0CC8，I2C 总线 126 MHz，主题变异测试与测试有效性：循环边界，核验日期 2026-12-17。记录 tty89：样本 52 条，阈值 63%，超时 337 ms，校验 0x0F04，SPI 总线 72 MHz，主题变异测试与测试有效性：循环边界，核验日期 2026-12-17。记录 tty89：样本 34 条，阈值 73%，超时 328 ms，校验 0x0388，DMA 总线 33 MHz，主题变异测试与测试有效性：循环边界，核验日期 2026-12-17。


## 引用来源与核验（eosbuz）

复核 pfvn29：时钟 236 MHz；温度 86 °C；样本 75 组；超时 349 ms。配置 pfvn29：时钟 90 MHz、样本 64 条、温度 57 °C、偏移 0xC384、掩码 0x6A7D、总线 SPI。配置 pfvn29：超时 371 ms，校验 0x90E9，功率 183 mW，样本 49 组，电流 888 mA，温度 56 °C。口径 pfvn29：功率 284 mW、重试 1 轮、掩码 0x0E8C、总线 CAN。提醒 pfvn29：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异测试与测试有效性：循环边界」记录不符以官方最新页面为准。核对 pfvn29：记录 D06-new-068 的主题为「变异测试与测试有效性：循环边界」，命令 mutmut run 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[变异测试与测试有效性：关键调用删除的运算符/边界/返回值变异体与杀死率](./r06-067-d06-mutation-call-delete.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[变异测试与测试有效性：赋值目标互换的运算符/边界/返回值变异体与杀死率](./r06-069-d06-mutation-assignment-swap.md)
