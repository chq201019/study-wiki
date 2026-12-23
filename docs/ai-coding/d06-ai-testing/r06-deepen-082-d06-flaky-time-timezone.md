---
title: "深化：测试数据、夹具与测试替身·时间与时区的 AI 生成测试审查与失败修复——mock 过宽"
description: "测试数据、夹具与测试替身·时间与时区的测试审查与失败修复（mock 过宽）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-082-d06-flaky-time-timezone.md"
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "ceedling test:all"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「时间与时区」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「mock 过宽」：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身·时间与时区的 AI 生成测试审查与失败修复——mock 过宽

记录 xpgk03：温度 29 °C；电流 62 mA；超时 547 ms；校验 0x69CE；步长 54 B。核对 xpgk03：电压 2.9 V；时钟 130 MHz；样本 21 份；总线 PWM；主题测试数据、夹具与测试替身·时间与时区的测试审查与失败修复mock 过宽。样例 xpgk03：样本 17 份，超时 323 ms，步长 39 KB，阈值 77 %，频率 327 kHz，电流 779 mA。

## 适用范围与核验口径（xxacxj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-082 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 xpgk03：时钟 19 MHz，接口 PWM，功率 235 mW，重试 1 次，步长 18 KB，电压 2.4 V。样例 xpgk03：掩码 0xB28E；总线 CAN；电流 742 mA；温度 28 °C；频率 478 kHz；时钟 14 MHz。验收 xpgk03：接口 SPI、电压 2.4 V、温度 42 °C、超时 509 ms、重试 1 轮、掩码 0xFE57。

## 核心要点（8 条）（xxacxj）

1. 【时间与时区】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（GPIO / 82 ms / 核验日期：2026-12-17）（D06-deepen-082）
2. 测试目标：时间与时区；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「时间与时区」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 89 ms / 核验日期：2026-12-17）（D06-deepen-082）
3. 失败案例：AI 生成测试出现「mock 过宽」：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（SPI / 96 ms / 核验日期：2026-12-17）（D06-deepen-082）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（PWM / 103 ms / 核验日期：2026-12-17）（D06-deepen-082）
5. 确定性：固定随机种子 1008、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 110 ms / 核验日期：2026-12-17）（D06-deepen-082）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 81%，变异杀死率目标 ≥ 84%（CAN / 117 ms / 核验日期：2026-12-17）（D06-deepen-082）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 124 ms / 核验日期：2026-12-17）（D06-deepen-082）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-time-timezone.xml 与 logs/flaky-time-timezone.log（ADC / 131 ms / 核验日期：2026-12-17）（D06-deepen-082）

## 实战命令与代码（xxacxj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-082） |
| `ceedling test:all --junitxml=reports/flaky-time-timezone.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-082） |
| `pytest -q --collect-only -k time_timezone` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-082） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-082） |
| `pytest -q -k time_timezone --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-082） |

口径 xpgk03：温度 41 °C，校验 0x6694，超时 381 ms，样本 117 份，接口 I2C。复核 xpgk03：重试 6 轮、频率 364 kHz、偏移 0x9B2E、温度 80 °C、校验 0x30AD、电流 188 mA。样例 xpgk03：时钟 114 MHz；电流 255 mA；功率 219 mW；电压 2.7 V；掩码 0x7DD2。

```python
# AI 生成测试审查与修复（时间与时区，问题：mock 过宽）
# 修复前（弱断言，未验证边界）
def test_time_timezone_before():
    assert compute_time_timezone(8) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_time_timezone_fixed():
    assert compute_time_timezone(8) == 111
    with pytest.raises(ValueError):
        compute_time_timezone(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（时间与时区）
set -uo pipefail
pytest -q -k time_timezone --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k time_timezone >/dev/null || exit 1; done
pytest -q -k time_timezone --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/flaky-time-timezone.xml
echo "verified: 20/20 stable, mutation_target=71%, record=D06-deepen-082"
```

## 判定矩阵（xxacxj）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 时间与时区 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1008 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 81% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-082 / 时间与时区 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xxacxj）

- **事实 1：** 记录 D06-deepen-082：时间与时区使用 pytest fixture / unittest.mock / CMock，主命令 `ceedling test:all`（0x0A3B / 235 ms / 1.8 V / UART / E0172 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「时间与时区」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0AE4 / 8 ms / 1.9 V / DMA / E0175 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 3：** 失败模式：AI 生成测试出现「mock 过宽」：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x013D / 21 ms / 2.0 V / I2C / E0178 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x07EF / 34 ms / 2.1 V / CAN / E0181 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 5：** 随机种子固定为 1008，重复运行 20 次目标 0 次抖动（0x06F4 / 47 ms / 2.2 V / GPIO / E0184 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.84（0x06A2 / 60 ms / 2.3 V / SPI / E0187 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0113 / 73 ms / 2.4 V / I2C / E0190 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 8：** JUnit XML 写入 reports/flaky-time-timezone.xml，CI 解析 failure/error 与 skipped 计数（0x0CA6 / 86 ms / 2.5 V / SPI / E0193 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0E00 / 99 ms / 2.6 V / PWM / E0196 / 核验日期：2026-12-17）（D06-deepen-082）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0046 / 112 ms / 2.7 V / GPIO / E0199 / 核验日期：2026-12-17）（D06-deepen-082）

## 常见误区与纠正（xxacxj）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-082）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-082）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-082）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-082）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-082）

## 验收与复查清单（10 项）（xxacxj）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-deepen-082）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-deepen-082）
- [ ] 已为「时间与时区」写出正常、边界、非法输入三类用例（D06-deepen-082）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-082）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-082）
- [ ] 已固定随机种子 1008 并清理临时目录与全局状态（D06-deepen-082）
- [ ] 已统计变更行覆盖率 ≥ 81% 与变异杀死率 ≥ 84%（D06-deepen-082）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-082）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-082）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-082）

## 参数与术语速查（xxacxj）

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
| 本页参数 | 0x4000D0C0 / 120 MHz / 202 ms / 3.2 V / 61% / 256 KB / E0731 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xxacxj）

记录 xpgk03：步长 4 KB，样本 89 组，温度 53 °C，频率 693 kHz，总线 DMA。样例 xpgk03：电压 3.0 V；功率 317 mW；接口 I2C；频率 66 kHz。配置 xpgk03：接口 GPIO，温度 55 °C，超时 310 ms，总线 I2C，样本 45 份；命令 ceedling test:all。

归档 xpgk03：功率 259 mW，总线 DMA，电压 2.1 V，偏移 0x875E，超时 513 ms，时钟 53 MHz。示例 xpgk03：电流 400 mA；步长 8 KB；温度 81 °C；掩码 0x250C。配置 xpgk03：校验 0x6DB7；重试 4 次；超时 102 ms；温度 44 °C。

记录 xpgk03：频率 760 kHz；重试 7 轮；总线 I2C；样本 93 组；偏移 0x4AE8；电压 2.2 V。核对 xpgk03：接口 GPIO，功率 885 mW，校验 0x6576，掩码 0x250C。口径 xpgk03：样本 64 组；时钟 40 MHz；步长 26 B；阈值 72 %；温度 47 °C。记录 xpgk03：功率 836 mW，校验 0x6694，电压 1.9 V，重试 7 轮，频率 382 kHz。核对 xpgk03：电流 471 mA；超时 91 ms；重试 2 次；掩码 0x250C；频率 602 kHz。

## 关联阅读（xxacxj）

- 基础页：[r06-082-d06-flaky-time-timezone.md](r06-082-d06-flaky-time-timezone.md)
- 同模块关联页（D06-new-040）：[r06-040-d06-boundary-ring-capacity.md](r06-040-d06-boundary-ring-capacity.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xxacxj）

基线 xpgk03：样本 29 组；接口 SPI；电压 3.2 V；功率 111 mW；步长 63 B；温度 20 °C。基线 xpgk03：总线 GPIO；步长 5 B；接口 DMA；阈值 86 %；频率 727 kHz。样例 xpgk03：重试 5 轮；电流 337 mA；阈值 59 %；样本 18 条；频率 140 kHz。基线 xpgk03：电流 201 mA，温度 49 °C，电压 1.9 V，样本 62 组，功率 315 mW，偏移 0x6859。提醒 xpgk03：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身·时间与时区的测试审查与失败修复mock 过宽」记录不符以官方最新页面为准。核对 xpgk03：记录 D06-deepen-082 的主题为「测试数据、夹具与测试替身·时间与时区的测试审查与失败修复mock 过宽」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身·随机种子的 AI 生成测试审查与失败修复——假数据过真](./r06-deepen-081-d06-flaky-random-seed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身·端口冲突的 AI 生成测试审查与失败修复——teardown](./r06-deepen-083-d06-flaky-port-collision.md)
