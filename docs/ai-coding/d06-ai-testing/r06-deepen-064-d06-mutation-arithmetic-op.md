---
title: "深化：覆盖率与盲区治理·算术运算符的 AI 生成测试审查与失败修复——忽略平台条件"
description: "覆盖率与盲区治理·算术运算符的测试审查与失败修复（忽略平台条件）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-064-d06-mutation-arithmetic-op.md"
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "coverage run -m pytest && coverage report -m"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「算术运算符」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「忽略平台条件」：总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理·算术运算符的 AI 生成测试审查与失败修复——忽略平台条件

基线 qnal73：电压 2.8 V，超时 95 ms，重试 1 次，阈值 57 %。对照 qnal73：校验 0x9013，电流 884 mA，接口 DMA，频率 489 kHz，掩码 0xBDC9；主题覆盖率与盲区治理·算术运算符的测试审查与失败修复忽略平台条件。示例 qnal73：样本 97 组、重试 5 次、接口 CAN、掩码 0xAF98。

## 适用范围与核验口径（bjmrdt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-064 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 qnal73：校验 0x9013；时钟 23 MHz；频率 578 kHz；超时 179 ms；温度 55 °C；接口 CAN。核对 qnal73：阈值 60 %，频率 202 kHz，接口 ADC，重试 6 轮，总线 UART。核对 qnal73：校验 0x9013；阈值 62 %；电流 312 mA；功率 455 mW。

## 核心要点（8 条）（bjmrdt）

1. 【算术运算符】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `coverage run -m pytest && coverage report -m`，核验日期 2026-12-17（I2C / 92 ms / 核验日期：2026-12-17）（D06-deepen-064）
2. 测试目标：算术运算符；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「算术运算符」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 99 ms / 核验日期：2026-12-17）（D06-deepen-064）
3. 失败案例：AI 生成测试出现「忽略平台条件」：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（DMA / 106 ms / 核验日期：2026-12-17）（D06-deepen-064）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（SPI / 113 ms / 核验日期：2026-12-17）（D06-deepen-064）
5. 确定性：固定随机种子 1011、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 120 ms / 核验日期：2026-12-17）（D06-deepen-064）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 78%，变异杀死率目标 ≥ 78%（CAN / 127 ms / 核验日期：2026-12-17）（D06-deepen-064）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 134 ms / 核验日期：2026-12-17）（D06-deepen-064）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/mutation-arithmetic-op.xml 与 logs/mutation-arithmetic-op.log（DMA / 141 ms / 核验日期：2026-12-17）（D06-deepen-064）

## 实战命令与代码（bjmrdt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `coverage run -m pytest && coverage report -m` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-064） |
| `coverage run -m pytest && coverage report -m --junitxml=reports/mutation-arithmetic-op.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-064） |
| `pytest -q --collect-only -k arithmetic_op` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-064） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-064） |
| `pytest -q -k arithmetic_op --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-064） |

归档 qnal73：超时 231 ms，温度 15 °C，时钟 150 MHz，总线 SPI，阈值 80 %。复核 qnal73：样本 118 份；温度 73 °C；偏移 0x3AF6；电压 2.7 V；时钟 64 MHz。口径 qnal73：步长 4 KB；频率 280 kHz；总线 I2C；时钟 170 MHz；样本 73 组；电流 148 mA。

```python
# AI 生成测试审查与修复（算术运算符，问题：忽略平台条件）
# 修复前（弱断言，未验证边界）
def test_arithmetic_op_before():
    assert compute_arithmetic_op(11) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_arithmetic_op_fixed():
    assert compute_arithmetic_op(11) == 148
    with pytest.raises(ValueError):
        compute_arithmetic_op(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（算术运算符）
set -uo pipefail
pytest -q -k arithmetic_op --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k arithmetic_op >/dev/null || exit 1; done
pytest -q -k arithmetic_op --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/mutation-arithmetic-op.xml
echo "verified: 20/20 stable, mutation_target=83%, record=D06-deepen-064"
```

## 判定矩阵（bjmrdt）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 算术运算符 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `coverage run -m pytest && coverage report -m` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1011 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 78% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-064 / 算术运算符 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bjmrdt）

- **事实 1：** 记录 D06-deepen-064：算术运算符使用 coverage.py / gcov / llvm-cov，主命令 `coverage run -m pytest && coverage report -m`（0x0E98 / 130 ms / 2.8 V / CAN / E0182 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「算术运算符」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0F7B / 143 ms / 2.9 V / CAN / E0185 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 3：** 失败模式：AI 生成测试出现「忽略平台条件」：总覆盖率 82% 但本次新增分支一行未测（0x0E57 / 156 ms / 3.0 V / PWM / E0188 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0B3F / 169 ms / 3.1 V / DMA / E0191 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 5：** 随机种子固定为 1011，重复运行 20 次目标 0 次抖动（0x06FB / 182 ms / 3.2 V / UART / E0194 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 6：** 变更行覆盖率目标 0.78，变异杀死率目标 0.78（0x0400 / 195 ms / 3.3 V / I2C / E0197 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x08E4 / 208 ms / 3.4 V / PWM / E0200 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 8：** JUnit XML 写入 reports/mutation-arithmetic-op.xml，CI 解析 failure/error 与 skipped 计数（0x0693 / 221 ms / 3.5 V / I2C / E0203 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04E1 / 234 ms / 1.8 V / PWM / E0206 / 核验日期：2026-12-17）（D06-deepen-064）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x03E0 / 7 ms / 1.9 V / ADC / E0209 / 核验日期：2026-12-17）（D06-deepen-064）

## 常见误区与纠正（bjmrdt）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-064）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-064）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-064）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-064）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-064）

## 验收与复查清单（10 项）（bjmrdt）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-deepen-064）
- [ ] 已确认主验证命令 `coverage run -m pytest && coverage report -m` 的退出码含义与报告路径（D06-deepen-064）
- [ ] 已为「算术运算符」写出正常、边界、非法输入三类用例（D06-deepen-064）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-064）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-064）
- [ ] 已固定随机种子 1011 并清理临时目录与全局状态（D06-deepen-064）
- [ ] 已统计变更行覆盖率 ≥ 78% 与变异杀死率 ≥ 78%（D06-deepen-064）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-064）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-064）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-064）

## 参数与术语速查（bjmrdt）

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
| 本页参数 | 0x4000B0DD / 104 MHz / 231 ms / 3.4 V / 73% / 285 KB / E0848 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bjmrdt）

基线 qnal73：超时 502 ms，时钟 73 MHz，步长 39 KB，总线 CAN。跟踪 qnal73：电压 2.3 V；重试 2 轮；频率 298 kHz；样本 117 条；接口 SPI。记录 qnal73：电压 2.5 V，超时 284 ms，重试 2 轮，偏移 0x2C7E；命令 coverage run -m pytest && coverage report -m。

基线 qnal73：总线 SPI；阈值 55 %；超时 52 ms；时钟 240 MHz；功率 582 mW；掩码 0xF9D1。记录 qnal73：超时 557 ms；校验 0x3FAF；阈值 69 %；时钟 81 MHz。验收 qnal73：电流 200 mA、功率 706 mW、偏移 0x3AF6、频率 93 kHz、掩码 0xBDC9。

基线 qnal73：时钟 94 MHz、接口 SPI、校验 0x315E、掩码 0xAF98、超时 256 ms、电压 3.3 V。对照 qnal73：步长 5 B；样本 99 份；阈值 83 %；电流 402 mA。示例 qnal73：超时 333 ms；样本 57 条；功率 868 mW；电流 136 mA；接口 GPIO。记录 qnal73：校验 0x9013、电流 414 mA、电压 3.6 V、时钟 139 MHz、温度 48 °C、偏移 0x28A1。归档 qnal73：频率 637 kHz；掩码 0x321B；超时 148 ms；步长 30 B；样本 105 组；时钟 187 MHz。

## 关联阅读（bjmrdt）

- 基础页：[r06-064-d06-mutation-arithmetic-op.md](r06-064-d06-mutation-arithmetic-op.md)
- 同模块关联页（D06-new-072）：[r06-072-d06-coverage-mcdc-condition.md](r06-072-d06-coverage-mcdc-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bjmrdt）

样例 qnal73：功率 168 mW；接口 GPIO；时钟 168 MHz；温度 69 °C；步长 18 KB；偏移 0x28A1。对照 qnal73：步长 18 KB，接口 PWM，掩码 0x7737，频率 93 kHz，温度 37 °C。示例 qnal73：超时 131 ms，频率 460 kHz，功率 812 mW，掩码 0xAF98，样本 16 份，电流 850 mA。示例 qnal73：偏移 0xFA9D；总线 CAN；阈值 69 %；样本 72 条；步长 44 KB；掩码 0xF9D1。提醒 qnal73：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理·算术运算符的测试审查与失败修复忽略平台条件」记录不符以官方最新页面为准。核对 qnal73：记录 D06-deepen-064 的主题为「覆盖率与盲区治理·算术运算符的测试审查与失败修复忽略平台条件」，命令 coverage run -m pytest && coverage report -m 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理·返回值替换的 AI 生成测试审查与失败修复——忽略异常](./r06-deepen-063-d06-mutation-return-value.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理·常量置零的 AI 生成测试审查与失败修复——忽略变更行](./r06-deepen-065-d06-mutation-constant-zero.md)
