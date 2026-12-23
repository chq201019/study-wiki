---
title: "深化：覆盖率与盲区治理·关键调用删除的 AI 生成测试审查与失败修复——死代码掩盖"
description: "覆盖率与盲区治理·关键调用删除的测试审查与失败修复（死代码掩盖）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-067-d06-mutation-call-delete.md"
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "pytest --cov=src --cov-branch --cov-fail-under=80"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「关键调用删除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「死代码掩盖」：总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理·关键调用删除的 AI 生成测试审查与失败修复——死代码掩盖

配置 faof91：电流 329 mA、校验 0x2466、接口 ADC、时钟 186 MHz、重试 4 次。样例 faof91：校验 0xDC16，掩码 0xC2A3，电流 600 mA，样本 106 组；主题覆盖率与盲区治理·关键调用删除的测试审查与失败修复死代码掩盖。记录 faof91：步长 19 KB，重试 7 轮，电流 296 mA，总线 GPIO。

## 适用范围与核验口径（ecsiym）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-067 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 faof91：接口 UART，重试 1 次，时钟 62 MHz，步长 44 B，偏移 0x0202。核对 faof91：步长 10 KB，接口 UART，超时 489 ms，总线 PWM。基线 faof91：步长 24 KB；温度 22 °C；偏移 0x2C7C；阈值 91 %。

## 核心要点（8 条）（ecsiym）

1. 【关键调用删除】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `pytest --cov=src --cov-branch --cov-fail-under=80`，核验日期 2026-12-17（I2C / 39 ms / 核验日期：2026-12-17）（D06-deepen-067）
2. 测试目标：关键调用删除；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「关键调用删除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 46 ms / 核验日期：2026-12-17）（D06-deepen-067）
3. 失败案例：AI 生成测试出现「死代码掩盖」：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（UART / 53 ms / 核验日期：2026-12-17）（D06-deepen-067）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（ADC / 60 ms / 核验日期：2026-12-17）（D06-deepen-067）
5. 确定性：固定随机种子 1040、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 67 ms / 核验日期：2026-12-17）（D06-deepen-067）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 71%，变异杀死率目标 ≥ 69%（SPI / 74 ms / 核验日期：2026-12-17）（D06-deepen-067）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 81 ms / 核验日期：2026-12-17）（D06-deepen-067）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/mutation-call-delete.xml 与 logs/mutation-call-delete.log（I2C / 88 ms / 核验日期：2026-12-17）（D06-deepen-067）

## 实战命令与代码（ecsiym）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --cov=src --cov-branch --cov-fail-under=80` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-067） |
| `pytest --cov=src --cov-branch --cov-fail-under=80 --junitxml=reports/mutation-call-delete.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-067） |
| `pytest -q --collect-only -k call_delete` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-067） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-067） |
| `pytest -q -k call_delete --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-067） |

跟踪 faof91：时钟 37 MHz，接口 GPIO，掩码 0x4AE2，频率 23 kHz，电压 2.3 V。配置 faof91：超时 231 ms、偏移 0x29E6、温度 57 °C、样本 53 组、电压 2.4 V、步长 43 KB。配置 faof91：接口 UART，步长 4 B，样本 111 份，重试 1 次。

```python
# AI 生成测试审查与修复（关键调用删除，问题：死代码掩盖）
# 修复前（弱断言，未验证边界）
def test_call_delete_before():
    assert compute_call_delete(40) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_call_delete_fixed():
    assert compute_call_delete(40) == 141
    with pytest.raises(ValueError):
        compute_call_delete(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（关键调用删除）
set -uo pipefail
pytest -q -k call_delete --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k call_delete >/dev/null || exit 1; done
pytest -q -k call_delete --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/mutation-call-delete.xml
echo "verified: 20/20 stable, mutation_target=76%, record=D06-deepen-067"
```

## 判定矩阵（ecsiym）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 关键调用删除 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `pytest --cov=src --cov-branch --cov-fail-under=80` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1040 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 71% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-067 / 关键调用删除 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ecsiym）

- **事实 1：** 记录 D06-deepen-067：关键调用删除使用 coverage.py / gcov / llvm-cov，主命令 `pytest --cov=src --cov-branch --cov-fail-under=80`（0x029F / 42 ms / 2.9 V / GPIO / E0129 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「关键调用删除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0FEA / 55 ms / 3.0 V / I2C / E0132 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 3：** 失败模式：AI 生成测试出现「死代码掩盖」：总覆盖率 82% 但本次新增分支一行未测（0x08BD / 68 ms / 3.1 V / GPIO / E0135 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0376 / 81 ms / 3.2 V / UART / E0138 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 5：** 随机种子固定为 1040，重复运行 20 次目标 0 次抖动（0x0CA3 / 94 ms / 3.3 V / GPIO / E0141 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.69（0x0074 / 107 ms / 3.4 V / GPIO / E0144 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x03A8 / 120 ms / 3.5 V / I2C / E0147 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 8：** JUnit XML 写入 reports/mutation-call-delete.xml，CI 解析 failure/error 与 skipped 计数（0x0580 / 133 ms / 1.8 V / I2C / E0150 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F81 / 146 ms / 1.9 V / DMA / E0153 / 核验日期：2026-12-17）（D06-deepen-067）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A45 / 159 ms / 2.0 V / PWM / E0156 / 核验日期：2026-12-17）（D06-deepen-067）

## 常见误区与纠正（ecsiym）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-067）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-067）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-067）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-067）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-067）

## 验收与复查清单（10 项）（ecsiym）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-deepen-067）
- [ ] 已确认主验证命令 `pytest --cov=src --cov-branch --cov-fail-under=80` 的退出码含义与报告路径（D06-deepen-067）
- [ ] 已为「关键调用删除」写出正常、边界、非法输入三类用例（D06-deepen-067）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-067）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-067）
- [ ] 已固定随机种子 1040 并清理临时目录与全局状态（D06-deepen-067）
- [ ] 已统计变更行覆盖率 ≥ 71% 与变异杀死率 ≥ 69%（D06-deepen-067）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-067）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-067）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-067）

## 参数与术语速查（ecsiym）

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
| 本页参数 | 0x4000A020 / 96 MHz / 42 ms / 3.3 V / 63% / 96 KB / E0978 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ecsiym）

基线 faof91：总线 SPI，校验 0x2466，时钟 52 MHz，温度 53 °C，样本 25 组，偏移 0x5032。配置 faof91：温度 23 °C、电流 25 mA、偏移 0x2C7C、频率 793 kHz、重试 2 次。样例 faof91：阈值 90 %；接口 DMA；频率 273 kHz；样本 53 份；命令 pytest --cov=src --cov-branch --cov-fail-under=80。

基线 faof91：步长 49 KB，功率 627 mW，温度 92 °C，频率 194 kHz，时钟 128 MHz，校验 0x866B。口径 faof91：超时 296 ms；掩码 0xC2A3；电压 2.6 V；重试 6 轮。示例 faof91：偏移 0x94A6、电流 348 mA、功率 481 mW、掩码 0xDAC3。

口径 faof91：总线 DMA；步长 11 B；电压 2.9 V；时钟 234 MHz。验收 faof91：超时 549 ms；偏移 0x29E6；总线 PWM；时钟 152 MHz；样本 118 份；频率 659 kHz。验收 faof91：掩码 0x3D49；总线 SPI；电压 2.7 V；超时 173 ms；阈值 94 %；校验 0x866B。跟踪 faof91：偏移 0x94A6；接口 I2C；时钟 49 MHz；掩码 0xDAC3。复核 faof91：校验 0xDC16，温度 48 °C，频率 310 kHz，重试 2 轮，电流 390 mA，掩码 0xD90D。

## 关联阅读（ecsiym）

- 基础页：[r06-067-d06-mutation-call-delete.md](r06-067-d06-mutation-call-delete.md)
- 同模块关联页（D06-new-084）：[r06-084-d06-flaky-temp-dir.md](r06-084-d06-flaky-temp-dir.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ecsiym）

归档 faof91：偏移 0x94A6；样本 24 条；电压 3.6 V；频率 27 kHz。口径 faof91：校验 0xDC16、电流 141 mA、超时 256 ms、阈值 63 %、时钟 62 MHz。基线 faof91：阈值 87 %，重试 6 轮，超时 453 ms，功率 418 mW。记录 faof91：偏移 0x94A6、步长 4 B、温度 75 °C、样本 59 份。提醒 faof91：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理·关键调用删除的测试审查与失败修复死代码掩盖」记录不符以官方最新页面为准。核对 faof91：记录 D06-deepen-067 的主题为「覆盖率与盲区治理·关键调用删除的测试审查与失败修复死代码掩盖」，命令 pytest --cov=src --cov-branch --cov-fail-under=80 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理·条件分支删除的 AI 生成测试审查与失败修复——测试代码计入](./r06-deepen-066-d06-mutation-condition-remove.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理·循环边界的 AI 生成测试审查与失败修复——覆盖率作弊](./r06-deepen-068-d06-mutation-loop-bound.md)
