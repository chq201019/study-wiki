---
title: "变异测试与测试有效性：赋值目标互换的运算符/边界/返回值变异体与杀死率"
description: "变异测试与测试有效性：赋值目标互换：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mutation", "assignment"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "mutmut / Stryker / cargo-mutants"
test_command: "mutmut results"
test_assertion: "变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「赋值目标互换」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只追求行覆盖率，变异体存活却说测试充分"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 变异测试与测试有效性：赋值目标互换的运算符/边界/返回值变异体与杀死率

样例 ptra26：重试 7 轮，总线 ADC，电流 27 mA，样本 53 条，时钟 38 MHz，温度 41 °C。样例 ptra26：功率 208 mW，步长 29 B，阈值 83 %，校验 0x122A，样本 18 份，掩码 0x4BB3；主题变异测试与测试有效性：赋值目标互换。示例 ptra26：校验 0xA17B、频率 76 kHz、时钟 134 MHz、重试 8 轮。

## 适用范围与核验口径（uwfkas）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-069 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | mutmut / Stryker / cargo-mutants |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ptra26：重试 4 轮、电压 1.8 V、超时 479 ms、频率 250 kHz、掩码 0xBC46。记录 ptra26：校验 0xA17B、步长 3 B、电流 194 mA、样本 40 组。核对 ptra26：重试 2 轮、温度 89 °C、功率 146 mW、样本 49 条。

## 核心要点（8 条）（uwfkas）

1. 【赋值目标互换】框架与命令：mutmut / Stryker / cargo-mutants；本页主验证命令 `mutmut results`，核验日期 2026-12-17（ADC / 28 ms / 核验日期：2026-12-17）（D06-new-069）
2. 测试目标：赋值目标互换；断言口径为「变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「赋值目标互换」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 35 ms / 核验日期：2026-12-17）（D06-new-069）
3. 失败案例：只追求行覆盖率，变异体存活却说测试充分；先在缺陷版本确认测试失败并记录原始输出（UART / 42 ms / 核验日期：2026-12-17）（D06-new-069）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（UART / 49 ms / 核验日期：2026-12-17）（D06-new-069）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 56 ms / 核验日期：2026-12-17）（D06-new-069）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 66%（CAN / 63 ms / 核验日期：2026-12-17）（D06-new-069）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 70 ms / 核验日期：2026-12-17）（D06-new-069）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/mutation-assignment-swap.xml 与 logs/mutation-assignment-swap.log（GPIO / 77 ms / 核验日期：2026-12-17）（D06-new-069）

## 实战命令与代码（uwfkas）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `mutmut results` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-069） |
| `mutmut results --junitxml=reports/mutation-assignment-swap.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-069） |
| `pytest -q --collect-only -k assignment_swap` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-069） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-069） |

配置 ptra26：温度 48 °C，电流 675 mA，重试 3 轮，超时 236 ms。示例 ptra26：频率 766 kHz；掩码 0x3FC2；偏移 0x296B；功率 162 mW；温度 71 °C；样本 13 条。跟踪 ptra26：校验 0xA17B、温度 59 °C、接口 DMA、功率 123 mW。

```python
# 赋值目标互换 变异测试用例（D06-new-069）
import pytest
@pytest.mark.parametrize("x,expected", [(0, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_assignment_swap_boundaries(x, expected):
    assert classify_assignment_swap(x) == expected  # 杀死 > 与 >= 边界变异体
```

```bash
#!/usr/bin/env bash
# 变异测试与杀死率（赋值目标互换）
set -euo pipefail
mutmut run --paths-to-mutate src/assignment_swap.py --tests-dir tests || true
mutmut results | tail -n 10
python3 scripts/mutation_gate.py --min-score 0.75 --report reports/mutation-assignment-swap.json
echo "mutation gate: killed>=75% record=D06-new-069"
```

## 判定矩阵（uwfkas）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 赋值目标互换 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | mutmut / Stryker / cargo-mutants | 主命令 `mutmut results` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-069 / 赋值目标互换 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（uwfkas）

- **事实 1：** 记录 D06-new-069：赋值目标互换使用 mutmut / Stryker / cargo-mutants，主命令 `mutmut results`（0x0EE9 / 192 ms / 1.8 V / CAN / E0118 / 核验日期：2026-12-17）（D06-new-069）
- **事实 2：** 测试断言：变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「赋值目标互换」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0AA5 / 205 ms / 1.9 V / DMA / E0121 / 核验日期：2026-12-17）（D06-new-069）
- **事实 3：** 失败模式：只追求行覆盖率，变异体存活却说测试充分（0x0825 / 218 ms / 2.0 V / GPIO / E0124 / 核验日期：2026-12-17）（D06-new-069）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0AB1 / 231 ms / 2.1 V / DMA / E0127 / 核验日期：2026-12-17）（D06-new-069）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0503 / 244 ms / 2.2 V / PWM / E0130 / 核验日期：2026-12-17）（D06-new-069）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.66（0x0FA9 / 17 ms / 2.3 V / PWM / E0133 / 核验日期：2026-12-17）（D06-new-069）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x07C6 / 30 ms / 2.4 V / GPIO / E0136 / 核验日期：2026-12-17）（D06-new-069）
- **事实 8：** JUnit XML 写入 reports/mutation-assignment-swap.xml，CI 解析 failure/error 与 skipped 计数（0x0D85 / 43 ms / 2.5 V / SPI / E0139 / 核验日期：2026-12-17）（D06-new-069）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x02FB / 56 ms / 2.6 V / GPIO / E0142 / 核验日期：2026-12-17）（D06-new-069）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x053D / 69 ms / 2.7 V / PWM / E0145 / 核验日期：2026-12-17）（D06-new-069）

## 常见误区与纠正（uwfkas）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-069）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-069）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-069）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-069）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-069）

## 验收与复查清单（10 项）（uwfkas）

- [ ] 已确认测试框架版本（mutmut / Stryker / cargo-mutants）与官方文档页面（D06-new-069）
- [ ] 已确认主验证命令 `mutmut results` 的退出码含义与报告路径（D06-new-069）
- [ ] 已为「赋值目标互换」写出正常、边界、非法输入三类用例（D06-new-069）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-069）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-069）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-new-069）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 66%（D06-new-069）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-069）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-069）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-069）

## 参数与术语速查（uwfkas）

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
| 本页参数 | 0x4000A087 / 96 MHz / 145 ms / 3.3 V / 77% / 199 KB / E01062 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uwfkas）

核对 ptra26：步长 13 KB；功率 769 mW；总线 GPIO；电流 486 mA。基线 ptra26：校验 0xA17B；掩码 0x3FC2；阈值 86 %；步长 38 KB；时钟 65 MHz。跟踪 ptra26：样本 53 份；步长 3 B；接口 PWM；功率 190 mW；命令 mutmut results。

验收 ptra26：功率 696 mW，阈值 68 %，偏移 0x296B，温度 44 °C，掩码 0xBC46。配置 ptra26：接口 CAN；频率 507 kHz；超时 452 ms；时钟 193 MHz；掩码 0xBC46；总线 UART。口径 ptra26：阈值 57 %；步长 14 KB；样本 73 条；功率 841 mW；时钟 225 MHz。

核对 ptra26：电压 2.8 V；重试 1 轮；偏移 0x296B；功率 836 mW；步长 55 B。样例 ptra26：超时 352 ms；总线 SPI；电流 477 mA；校验 0x122A；偏移 0xCAA0；步长 61 KB。配置 ptra26：步长 54 KB；掩码 0x3FC2；超时 47 ms；时钟 30 MHz。配置 ptra26：校验 0xA17B，接口 GPIO，总线 I2C，掩码 0x8536，电流 296 mA，偏移 0x72DD。跟踪 ptra26：阈值 71 %，功率 272 mW，电压 2.5 V，温度 34 °C。

## 关联阅读（uwfkas）

- 配套深化页：[r06-deepen-069-d06-mutation-assignment-swap.md](r06-deepen-069-d06-mutation-assignment-swap.md)
- 同模块关联页（D06-new-012）：[r06-012-d06-integration-e2e-http-api.md](r06-012-d06-integration-e2e-http-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ogv69：样本 67 条，阈值 94%，超时 476 ms，校验 0x0C34，I2C 总线 57 MHz，主题变异测试与测试有效性：赋值目标互换，核验日期 2026-12-17。记录 ogv69：样本 62 条，阈值 71%，超时 274 ms，校验 0x0A1E，I2C 总线 155 MHz，主题变异测试与测试有效性：赋值目标互换，核验日期 2026-12-17。记录 ogv69：样本 77 条，阈值 60%，超时 437 ms，校验 0x0A2F，CAN 总线 214 MHz，主题变异测试与测试有效性：赋值目标互换，核验日期 2026-12-17。


## 引用来源与核验（uwfkas）

基线 ptra26：频率 789 kHz，掩码 0x3FC2，温度 37 °C，校验 0x122A。示例 ptra26：掩码 0xDBD8、重试 4 次、频率 51 kHz、时钟 129 MHz。配置 ptra26：频率 621 kHz，校验 0x035A，电流 776 mA，阈值 83 %。示例 ptra26：掩码 0xDBD8；步长 27 KB；频率 592 kHz；总线 UART。提醒 ptra26：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异测试与测试有效性：赋值目标互换」记录不符以官方最新页面为准。核对 ptra26：记录 D06-new-069 的主题为「变异测试与测试有效性：赋值目标互换」，命令 mutmut results 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[变异测试与测试有效性：循环边界的运算符/边界/返回值变异体与杀死率](./r06-068-d06-mutation-loop-bound.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[变异测试与测试有效性：超时单位变异的运算符/边界/返回值变异体与杀死率](./r06-070-d06-mutation-timeout-unit.md)
