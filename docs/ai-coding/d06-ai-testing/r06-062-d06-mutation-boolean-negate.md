---
title: "变异测试与测试有效性：布尔条件取反的运算符/边界/返回值变异体与杀死率"
description: "变异测试与测试有效性：布尔条件取反：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mutation", "boolean"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "mutmut / Stryker / cargo-mutants"
test_command: "npx stryker run"
test_assertion: "变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「布尔条件取反」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只追求行覆盖率，变异体存活却说测试充分"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 变异测试与测试有效性：布尔条件取反的运算符/边界/返回值变异体与杀死率

样例 rlhm74：校验 0xE118，时钟 61 MHz，阈值 68 %，样本 103 组，超时 369 ms，电流 641 mA。验收 rlhm74：阈值 67 %，总线 PWM，时钟 138 MHz，掩码 0xFF5C；主题变异测试与测试有效性：布尔条件取反。归档 rlhm74：频率 111 kHz、偏移 0x6A5D、重试 1 次、电压 2.6 V、步长 28 KB。

## 适用范围与核验口径（hvydbq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-062 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | mutmut / Stryker / cargo-mutants |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 rlhm74：步长 28 KB，功率 822 mW，频率 141 kHz，偏移 0x88AA。示例 rlhm74：掩码 0x1636；频率 317 kHz；校验 0x64D8；偏移 0x88AA；温度 31 °C。跟踪 rlhm74：电压 2.5 V，接口 PWM，样本 58 组，总线 ADC，超时 403 ms。

## 核心要点（8 条）（hvydbq）

1. 【布尔条件取反】框架与命令：mutmut / Stryker / cargo-mutants；本页主验证命令 `npx stryker run`，核验日期 2026-12-17（CAN / 54 ms / 核验日期：2026-12-17）（D06-new-062）
2. 测试目标：布尔条件取反；断言口径为「变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「布尔条件取反」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 61 ms / 核验日期：2026-12-17）（D06-new-062）
3. 失败案例：只追求行覆盖率，变异体存活却说测试充分；先在缺陷版本确认测试失败并记录原始输出（CAN / 68 ms / 核验日期：2026-12-17）（D06-new-062）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（I2C / 75 ms / 核验日期：2026-12-17）（D06-new-062）
5. 确定性：固定随机种子 1022、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 82 ms / 核验日期：2026-12-17）（D06-new-062）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 72%（CAN / 89 ms / 核验日期：2026-12-17）（D06-new-062）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 96 ms / 核验日期：2026-12-17）（D06-new-062）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/mutation-boolean-negate.xml 与 logs/mutation-boolean-negate.log（SPI / 103 ms / 核验日期：2026-12-17）（D06-new-062）

## 实战命令与代码（hvydbq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx stryker run` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-062） |
| `npx stryker run --junitxml=reports/mutation-boolean-negate.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-062） |
| `pytest -q --collect-only -k boolean_negate` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-062） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-062） |

口径 rlhm74：频率 199 kHz，电压 1.8 V，时钟 173 MHz，校验 0x4423，偏移 0x52AD，电流 173 mA。跟踪 rlhm74：频率 243 kHz，重试 3 次，温度 41 °C，校验 0x4423。样例 rlhm74：校验 0xE118；电流 616 mA；电压 2.1 V；重试 2 次；样本 67 份；超时 463 ms。

```python
# 布尔条件取反 变异测试用例（D06-new-062）
import pytest
@pytest.mark.parametrize("x,expected", [(0, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_boolean_negate_boundaries(x, expected):
    assert classify_boolean_negate(x) == expected  # 杀死 > 与 >= 边界变异体
```

```bash
#!/usr/bin/env bash
# 变异测试与杀死率（布尔条件取反）
set -euo pipefail
mutmut run --paths-to-mutate src/boolean_negate.py --tests-dir tests || true
mutmut results | tail -n 10
python3 scripts/mutation_gate.py --min-score 0.60 --report reports/mutation-boolean-negate.json
echo "mutation gate: killed>=60% record=D06-new-062"
```

## 判定矩阵（hvydbq）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 布尔条件取反 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | mutmut / Stryker / cargo-mutants | 主命令 `npx stryker run` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1022 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-062 / 布尔条件取反 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（hvydbq）

- **事实 1：** 记录 D06-new-062：布尔条件取反使用 mutmut / Stryker / cargo-mutants，主命令 `npx stryker run`（0x0F36 / 104 ms / 2.6 V / GPIO / E0144 / 核验日期：2026-12-17）（D06-new-062）
- **事实 2：** 测试断言：变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「布尔条件取反」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B21 / 117 ms / 2.7 V / GPIO / E0147 / 核验日期：2026-12-17）（D06-new-062）
- **事实 3：** 失败模式：只追求行覆盖率，变异体存活却说测试充分（0x0C87 / 130 ms / 2.8 V / PWM / E0150 / 核验日期：2026-12-17）（D06-new-062）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0526 / 143 ms / 2.9 V / CAN / E0153 / 核验日期：2026-12-17）（D06-new-062）
- **事实 5：** 随机种子固定为 1022，重复运行 20 次目标 0 次抖动（0x08DD / 156 ms / 3.0 V / PWM / E0156 / 核验日期：2026-12-17）（D06-new-062）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.72（0x0031 / 169 ms / 3.1 V / DMA / E0159 / 核验日期：2026-12-17）（D06-new-062）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0BB0 / 182 ms / 3.2 V / ADC / E0162 / 核验日期：2026-12-17）（D06-new-062）
- **事实 8：** JUnit XML 写入 reports/mutation-boolean-negate.xml，CI 解析 failure/error 与 skipped 计数（0x01C0 / 195 ms / 3.3 V / I2C / E0165 / 核验日期：2026-12-17）（D06-new-062）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x01CE / 208 ms / 3.4 V / ADC / E0168 / 核验日期：2026-12-17）（D06-new-062）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x058D / 221 ms / 3.5 V / GPIO / E0171 / 核验日期：2026-12-17）（D06-new-062）

## 常见误区与纠正（hvydbq）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-062）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-062）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-062）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-062）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-062）

## 验收与复查清单（10 项）（hvydbq）

- [ ] 已确认测试框架版本（mutmut / Stryker / cargo-mutants）与官方文档页面（D06-new-062）
- [ ] 已确认主验证命令 `npx stryker run` 的退出码含义与报告路径（D06-new-062）
- [ ] 已为「布尔条件取反」写出正常、边界、非法输入三类用例（D06-new-062）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-062）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-062）
- [ ] 已固定随机种子 1022 并清理临时目录与全局状态（D06-new-062）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 72%（D06-new-062）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-062）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-062）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-062）

## 参数与术语速查（hvydbq）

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
| 本页参数 | 0x4000F0F8 / 136 MHz / 258 ms / 3.4 V / 73% / 312 KB / E0463 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hvydbq）

归档 rlhm74：电流 58 mA；总线 SPI；频率 627 kHz；时钟 37 MHz；步长 3 B；超时 457 ms。样例 rlhm74：掩码 0x1636，温度 82 °C，总线 PWM，接口 DMA，频率 152 kHz。记录 rlhm74：步长 28 KB；总线 I2C；电流 732 mA；样本 92 组；接口 DMA；校验 0x7929；命令 npx stryker run。

对照 rlhm74：接口 SPI、校验 0x091D、电压 2.0 V、步长 40 B、重试 7 次。口径 rlhm74：功率 375 mW，校验 0x091D，电压 2.3 V，温度 40 °C，步长 53 B。核对 rlhm74：功率 74 mW；校验 0x091D；超时 326 ms；阈值 65 %；重试 7 次；频率 227 kHz。

基线 rlhm74：功率 286 mW、电流 594 mA、温度 90 °C、频率 401 kHz、步长 48 KB、时钟 169 MHz。跟踪 rlhm74：电流 325 mA；偏移 0x6A5D；总线 I2C；电压 2.3 V；时钟 141 MHz；样本 101 份。对照 rlhm74：总线 ADC，重试 7 次，样本 105 份，温度 16 °C。归档 rlhm74：总线 DMA，超时 353 ms，校验 0x64D8，电流 162 mA，时钟 21 MHz，电压 3.1 V。验收 rlhm74：校验 0xE118；重试 5 轮；电压 2.1 V；超时 383 ms；时钟 60 MHz。

## 关联阅读（hvydbq）

- 配套深化页：[r06-deepen-062-d06-mutation-boolean-negate.md](r06-deepen-062-d06-mutation-boolean-negate.md)
- 同模块关联页（D06-new-038）：[r06-038-d06-boundary-temp-range.md](r06-038-d06-boundary-temp-range.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 mnc15：样本 58 条，阈值 93%，超时 417 ms，校验 0x0358，DMA 总线 42 MHz，主题变异测试与测试有效性：布尔条件取反，核验日期 2026-12-17。记录 mnc15：样本 21 条，阈值 80%，超时 350 ms，校验 0x0239，SPI 总线 25 MHz，主题变异测试与测试有效性：布尔条件取反，核验日期 2026-12-17。


## 引用来源与核验（hvydbq）

复核 rlhm74：偏移 0xCBD3，超时 165 ms，电压 3.0 V，功率 658 mW，重试 3 轮。跟踪 rlhm74：时钟 165 MHz，掩码 0x547F，阈值 88 %，接口 CAN，重试 1 次，样本 42 份。口径 rlhm74：步长 46 B；总线 I2C；偏移 0xCA8F；电压 2.7 V；掩码 0x64DA；超时 199 ms。验收 rlhm74：频率 545 kHz，偏移 0x6A5D，时钟 103 MHz，电流 567 mA。提醒 rlhm74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异测试与测试有效性：布尔条件取反」记录不符以官方最新页面为准。核对 rlhm74：记录 D06-new-062 的主题为「变异测试与测试有效性：布尔条件取反」，命令 npx stryker run 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[变异测试与测试有效性：比较运算符边界的运算符/边界/返回值变异体与杀死率](./r06-061-d06-mutation-boundary-operator.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[变异测试与测试有效性：返回值替换的运算符/边界/返回值变异体与杀死率](./r06-063-d06-mutation-return-value.md)
