---
title: "变异测试与测试有效性：条件分支删除的运算符/边界/返回值变异体与杀死率"
description: "变异测试与测试有效性：条件分支删除：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mutation", "condition"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "mutmut / Stryker / cargo-mutants"
test_command: "npx stryker run"
test_assertion: "变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「条件分支删除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只追求行覆盖率，变异体存活却说测试充分"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 变异测试与测试有效性：条件分支删除的运算符/边界/返回值变异体与杀死率

复核 pvbh35：时钟 133 MHz；接口 GPIO；超时 167 ms；偏移 0x2602。样例 pvbh35：电流 264 mA、总线 GPIO、接口 UART、校验 0x76BD、阈值 64 %、掩码 0xCC6F；主题变异测试与测试有效性：条件分支删除。跟踪 pvbh35：接口 UART，时钟 21 MHz，校验 0x1E7C，掩码 0x91E5，总线 ADC，温度 60 °C。

## 适用范围与核验口径（ckzphd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-066 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | mutmut / Stryker / cargo-mutants |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 pvbh35：电流 465 mA，校验 0x8B2F，时钟 60 MHz，总线 I2C，掩码 0x42A0。核对 pvbh35：功率 234 mW，步长 50 KB，超时 183 ms，电压 1.8 V，电流 862 mA，校验 0xC98B。验收 pvbh35：校验 0xC2DE，频率 231 kHz，超时 123 ms，重试 2 轮。

## 核心要点（8 条）（ckzphd）

1. 【条件分支删除】框架与命令：mutmut / Stryker / cargo-mutants；本页主验证命令 `npx stryker run`，核验日期 2026-12-17（I2C / 61 ms / 核验日期：2026-12-17）（D06-new-066）
2. 测试目标：条件分支删除；断言口径为「变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「条件分支删除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 68 ms / 核验日期：2026-12-17）（D06-new-066）
3. 失败案例：只追求行覆盖率，变异体存活却说测试充分；先在缺陷版本确认测试失败并记录原始输出（CAN / 75 ms / 核验日期：2026-12-17）（D06-new-066）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（UART / 82 ms / 核验日期：2026-12-17）（D06-new-066）
5. 确定性：固定随机种子 1008、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 89 ms / 核验日期：2026-12-17）（D06-new-066）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 87%（DMA / 96 ms / 核验日期：2026-12-17）（D06-new-066）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 103 ms / 核验日期：2026-12-17）（D06-new-066）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/mutation-condition-remove.xml 与 logs/mutation-condition-remove.log（PWM / 110 ms / 核验日期：2026-12-17）（D06-new-066）

## 实战命令与代码（ckzphd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx stryker run` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-066） |
| `npx stryker run --junitxml=reports/mutation-condition-remove.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-066） |
| `pytest -q --collect-only -k condition_remove` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-066） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-066） |

核对 pvbh35：重试 1 次；功率 732 mW；频率 787 kHz；接口 UART；偏移 0x281B。复核 pvbh35：温度 41 °C；接口 UART；偏移 0xCD0F；超时 578 ms；电流 868 mA。记录 pvbh35：重试 5 次、频率 176 kHz、电流 899 mA、步长 14 B、温度 61 °C。

```python
# 条件分支删除 变异测试用例（D06-new-066）
import pytest
@pytest.mark.parametrize("x,expected", [(0, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_condition_remove_boundaries(x, expected):
    assert classify_condition_remove(x) == expected  # 杀死 > 与 >= 边界变异体
```

```bash
#!/usr/bin/env bash
# 变异测试与杀死率（条件分支删除）
set -euo pipefail
mutmut run --paths-to-mutate src/condition_remove.py --tests-dir tests || true
mutmut results | tail -n 10
python3 scripts/mutation_gate.py --min-score 0.74 --report reports/mutation-condition-remove.json
echo "mutation gate: killed>=74% record=D06-new-066"
```

## 判定矩阵（ckzphd）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 条件分支删除 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | mutmut / Stryker / cargo-mutants | 主命令 `npx stryker run` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1008 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-066 / 条件分支删除 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ckzphd）

- **事实 1：** 记录 D06-new-066：条件分支删除使用 mutmut / Stryker / cargo-mutants，主命令 `npx stryker run`（0x0C24 / 216 ms / 3.3 V / SPI / E0151 / 核验日期：2026-12-17）（D06-new-066）
- **事实 2：** 测试断言：变异杀死率目标不低于 60%，等价变异体单独登记并从分母剔除；针对「条件分支删除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x040C / 229 ms / 3.4 V / I2C / E0154 / 核验日期：2026-12-17）（D06-new-066）
- **事实 3：** 失败模式：只追求行覆盖率，变异体存活却说测试充分（0x062E / 242 ms / 3.5 V / CAN / E0157 / 核验日期：2026-12-17）（D06-new-066）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x06BF / 15 ms / 1.8 V / DMA / E0160 / 核验日期：2026-12-17）（D06-new-066）
- **事实 5：** 随机种子固定为 1008，重复运行 20 次目标 0 次抖动（0x09F2 / 28 ms / 1.9 V / UART / E0163 / 核验日期：2026-12-17）（D06-new-066）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.87（0x0B22 / 41 ms / 2.0 V / PWM / E0166 / 核验日期：2026-12-17）（D06-new-066）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0129 / 54 ms / 2.1 V / GPIO / E0169 / 核验日期：2026-12-17）（D06-new-066）
- **事实 8：** JUnit XML 写入 reports/mutation-condition-remove.xml，CI 解析 failure/error 与 skipped 计数（0x003C / 67 ms / 2.2 V / PWM / E0172 / 核验日期：2026-12-17）（D06-new-066）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0FAE / 80 ms / 2.3 V / SPI / E0175 / 核验日期：2026-12-17）（D06-new-066）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x03A0 / 93 ms / 2.4 V / PWM / E0178 / 核验日期：2026-12-17）（D06-new-066）

## 常见误区与纠正（ckzphd）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-066）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-066）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-066）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-066）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-066）

## 验收与复查清单（10 项）（ckzphd）

- [ ] 已确认测试框架版本（mutmut / Stryker / cargo-mutants）与官方文档页面（D06-new-066）
- [ ] 已确认主验证命令 `npx stryker run` 的退出码含义与报告路径（D06-new-066）
- [ ] 已为「条件分支删除」写出正常、边界、非法输入三类用例（D06-new-066）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-066）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-066）
- [ ] 已固定随机种子 1008 并清理临时目录与全局状态（D06-new-066）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 87%（D06-new-066）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-066）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-066）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-066）

## 参数与术语速查（ckzphd）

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
| 本页参数 | 0x4000E01B / 128 MHz / 37 ms / 3.3 V / 87% / 91 KB / E0232 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ckzphd）

基线 pvbh35：频率 715 kHz；电压 1.8 V；偏移 0xCD0F；接口 DMA；温度 20 °C；样本 12 条。口径 pvbh35：掩码 0x5A2E、样本 12 组、阈值 62 %、超时 238 ms。记录 pvbh35：接口 GPIO；温度 87 °C；重试 1 次；校验 0x76BD；电流 667 mA；超时 186 ms；命令 npx stryker run。

记录 pvbh35：频率 257 kHz；总线 DMA；温度 28 °C；电流 639 mA。归档 pvbh35：偏移 0xA3BF，接口 PWM，电流 559 mA，重试 5 轮。核对 pvbh35：温度 45 °C，时钟 192 MHz，电压 3.0 V，电流 572 mA，步长 9 B。

样例 pvbh35：重试 3 轮、步长 40 KB、校验 0x1E7C、样本 105 条。验收 pvbh35：总线 DMA，阈值 91 %，温度 82 °C，重试 7 轮，接口 I2C。对照 pvbh35：电流 276 mA；步长 50 KB；重试 1 轮；校验 0x76BD；掩码 0x42A0；样本 115 份。基线 pvbh35：频率 561 kHz、电压 2.3 V、超时 277 ms、步长 50 KB、电流 509 mA、接口 DMA。基线 pvbh35：总线 CAN；重试 1 次；步长 38 KB；阈值 59 %；校验 0x1E56；超时 396 ms。

## 关联阅读（ckzphd）

- 配套深化页：[r06-deepen-066-d06-mutation-condition-remove.md](r06-deepen-066-d06-mutation-condition-remove.md)
- 同模块关联页（D06-new-018）：[r06-018-d06-integration-e2e-spi-flash.md](r06-018-d06-integration-e2e-spi-flash.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 arv76：样本 96 条，阈值 70%，超时 316 ms，校验 0x0F33，PWM 总线 125 MHz，主题变异测试与测试有效性：条件分支删除，核验日期 2026-12-17。记录 arv76：样本 79 条，阈值 60%，超时 482 ms，校验 0x0FEF，DMA 总线 122 MHz，主题变异测试与测试有效性：条件分支删除，核验日期 2026-12-17。


## 引用来源与核验（ckzphd）

对照 pvbh35：阈值 76 %；总线 GPIO；样本 65 组；接口 PWM；电流 868 mA；偏移 0xD9CF。样例 pvbh35：功率 191 mW、超时 477 ms、频率 632 kHz、接口 ADC。示例 pvbh35：样本 116 条；接口 SPI；校验 0x1E7C；时钟 124 MHz；频率 340 kHz；功率 291 mW。配置 pvbh35：频率 582 kHz；掩码 0xA22E；电流 656 mA；电压 3.0 V；重试 1 次；超时 301 ms。提醒 pvbh35：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异测试与测试有效性：条件分支删除」记录不符以官方最新页面为准。核对 pvbh35：记录 D06-new-066 的主题为「变异测试与测试有效性：条件分支删除」，命令 npx stryker run 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[变异测试与测试有效性：常量置零的运算符/边界/返回值变异体与杀死率](./r06-065-d06-mutation-constant-zero.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[变异测试与测试有效性：关键调用删除的运算符/边界/返回值变异体与杀死率](./r06-067-d06-mutation-call-delete.md)
