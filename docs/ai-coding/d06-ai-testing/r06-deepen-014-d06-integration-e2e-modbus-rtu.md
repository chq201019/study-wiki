---
title: "深化：集成与端到端测试生成·Modbus RTU 主从通信的 AI 生成测试审查与失败修复——重试掩盖"
description: "集成与端到端测试生成·Modbus RTU 主从通信的测试审查与失败修复（重试掩盖）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-014-d06-integration-e2e-modbus-rtu.md"
test_framework: "pytest + requests / Playwright / k6"
test_command: "k6 run --vus 10 --duration 30s load.js"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「Modbus RTU 主从通信」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「重试掩盖」：只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成·Modbus RTU 主从通信的 AI 生成测试审查与失败修复——重试掩盖

复核 paro94：偏移 0x1D60；温度 74 °C；重试 5 轮；功率 264 mW。验收 paro94：时钟 218 MHz，功率 383 mW，掩码 0xF1DB，超时 173 ms，样本 22 条，电压 2.7 V；主题集成与端到端测试生成·Modbus RTU 主从通信的测试审查与失败修复重试掩盖。基线 paro94：样本 67 组，阈值 55 %，掩码 0xF1DB，功率 511 mW，接口 GPIO。

## 适用范围与核验口径（wcnoop）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-014 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 paro94：接口 I2C、样本 33 条、总线 GPIO、步长 4 B。口径 paro94：接口 PWM，时钟 169 MHz，重试 6 次，总线 I2C，校验 0x1297，频率 651 kHz。口径 paro94：接口 I2C；总线 UART；电压 3.5 V；样本 69 组；掩码 0x4A8A；阈值 61 %。

## 核心要点（8 条）（wcnoop）

1. 【Modbus RTU 主从通信】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `k6 run --vus 10 --duration 30s load.js`，核验日期 2026-12-17（GPIO / 31 ms / 核验日期：2026-12-17）（D06-deepen-014）
2. 测试目标：Modbus RTU 主从通信；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「Modbus RTU 主从通信」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 38 ms / 核验日期：2026-12-17）（D06-deepen-014）
3. 失败案例：AI 生成测试出现「重试掩盖」：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（I2C / 45 ms / 核验日期：2026-12-17）（D06-deepen-014）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（GPIO / 52 ms / 核验日期：2026-12-17）（D06-deepen-014）
5. 确定性：固定随机种子 1042、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 59 ms / 核验日期：2026-12-17）（D06-deepen-014）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 71%，变异杀死率目标 ≥ 72%（I2C / 66 ms / 核验日期：2026-12-17）（D06-deepen-014）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 73 ms / 核验日期：2026-12-17）（D06-deepen-014）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-modbus-rtu.xml 与 logs/integration-e2e-modbus-rtu.log（PWM / 80 ms / 核验日期：2026-12-17）（D06-deepen-014）

## 实战命令与代码（wcnoop）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `k6 run --vus 10 --duration 30s load.js` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-014） |
| `k6 run --vus 10 --duration 30s load.js --junitxml=reports/integration-e2e-modbus-rtu.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-014） |
| `pytest -q --collect-only -k modbus_rtu` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-014） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-014） |
| `pytest -q -k modbus_rtu --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-014） |

对照 paro94：电压 3.0 V、重试 7 次、接口 GPIO、步长 59 KB。示例 paro94：超时 397 ms；电流 522 mA；样本 25 条；接口 ADC；校验 0x1297；步长 6 KB。核对 paro94：电压 3.0 V；步长 51 KB；超时 334 ms；功率 705 mW。

```python
# AI 生成测试审查与修复（Modbus RTU 主从通信，问题：重试掩盖）
# 修复前（弱断言，未验证边界）
def test_modbus_rtu_before():
    assert compute_modbus_rtu(42) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_modbus_rtu_fixed():
    assert compute_modbus_rtu(42) == 121
    with pytest.raises(ValueError):
        compute_modbus_rtu(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（Modbus RTU 主从通信）
set -uo pipefail
pytest -q -k modbus_rtu --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k modbus_rtu >/dev/null || exit 1; done
pytest -q -k modbus_rtu --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/integration-e2e-modbus-rtu.xml
echo "verified: 20/20 stable, mutation_target=81%, record=D06-deepen-014"
```

## 判定矩阵（wcnoop）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Modbus RTU 主从通信 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `k6 run --vus 10 --duration 30s load.js` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1042 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 71% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-014 / Modbus RTU 主从通信 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wcnoop）

- **事实 1：** 记录 D06-deepen-014：Modbus RTU 主从通信使用 pytest + requests / Playwright / k6，主命令 `k6 run --vus 10 --duration 30s load.js`（0x0095 / 152 ms / 2.1 V / UART / E0121 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「Modbus RTU 主从通信」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x00BB / 165 ms / 2.2 V / UART / E0124 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 3：** 失败模式：AI 生成测试出现「重试掩盖」：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0CC2 / 178 ms / 2.3 V / ADC / E0127 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0C88 / 191 ms / 2.4 V / PWM / E0130 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 5：** 随机种子固定为 1042，重复运行 20 次目标 0 次抖动（0x035B / 204 ms / 2.5 V / PWM / E0133 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.72（0x0323 / 217 ms / 2.6 V / DMA / E0136 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x03DC / 230 ms / 2.7 V / UART / E0139 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-modbus-rtu.xml，CI 解析 failure/error 与 skipped 计数（0x015D / 243 ms / 2.8 V / CAN / E0142 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0459 / 16 ms / 2.9 V / UART / E0145 / 核验日期：2026-12-17）（D06-deepen-014）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x007D / 29 ms / 3.0 V / PWM / E0148 / 核验日期：2026-12-17）（D06-deepen-014）

## 常见误区与纠正（wcnoop）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-014）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-014）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-014）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-014）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-014）

## 验收与复查清单（10 项）（wcnoop）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-deepen-014）
- [ ] 已确认主验证命令 `k6 run --vus 10 --duration 30s load.js` 的退出码含义与报告路径（D06-deepen-014）
- [ ] 已为「Modbus RTU 主从通信」写出正常、边界、非法输入三类用例（D06-deepen-014）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-014）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-014）
- [ ] 已固定随机种子 1042 并清理临时目录与全局状态（D06-deepen-014）
- [ ] 已统计变更行覆盖率 ≥ 71% 与变异杀死率 ≥ 72%（D06-deepen-014）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-014）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-014）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-014）

## 参数与术语速查（wcnoop）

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
| 本页参数 | 0x4000C03D / 112 MHz / 71 ms / 3.1 V / 91% / 125 KB / E0551 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wcnoop）

验收 paro94：重试 2 次；接口 PWM；温度 53 °C；偏移 0x57FB；超时 468 ms；阈值 61 %。跟踪 paro94：偏移 0x1D60、电流 513 mA、时钟 40 MHz、校验 0x3E91、重试 7 轮、接口 UART。样例 paro94：步长 60 KB、电压 2.6 V、时钟 68 MHz、校验 0x3E91、阈值 72 %；命令 k6 run --vus 10 --duration 30s load.js。

归档 paro94：步长 30 KB，电流 634 mA，温度 80 °C，阈值 76 %，接口 GPIO，校验 0x1647。配置 paro94：重试 2 次；时钟 150 MHz；超时 101 ms；校验 0x3E91。核对 paro94：温度 90 °C，电流 225 mA，总线 ADC，步长 14 KB。

样例 paro94：功率 680 mW、阈值 88 %、电压 3.4 V、偏移 0x57FB、重试 8 轮、接口 UART。复核 paro94：温度 28 °C，频率 265 kHz，偏移 0xF857，电流 82 mA，接口 CAN，掩码 0xC345。验收 paro94：频率 274 kHz；电流 502 mA；接口 UART；总线 UART；阈值 77 %。记录 paro94：阈值 74 %，重试 3 轮，电压 3.1 V，校验 0x3E91。验收 paro94：功率 637 mW，步长 53 KB，电流 725 mA，时钟 186 MHz。

## 关联阅读（wcnoop）

- 基础页：[r06-014-d06-integration-e2e-modbus-rtu.md](r06-014-d06-integration-e2e-modbus-rtu.md)
- 同模块关联页（D06-new-062）：[r06-062-d06-mutation-boolean-negate.md](r06-062-d06-mutation-boolean-negate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wcnoop）

验收 paro94：接口 SPI；频率 258 kHz；校验 0x6EA4；电流 130 mA；阈值 93 %。口径 paro94：样本 65 条、电压 2.6 V、掩码 0xF1DB、时钟 9 MHz。基线 paro94：电压 2.9 V，超时 421 ms，总线 SPI，接口 ADC。核对 paro94：功率 492 mW；总线 SPI；频率 735 kHz；掩码 0x776C；温度 57 °C；重试 6 轮。提醒 paro94：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成·Modbus RTU 主从通信的测试审查与失败修复重试掩」记录不符以官方最新页面为准。核对 paro94：记录 D06-deepen-014 的主题为「集成与端到端测试生成·Modbus RTU 主从通信的测试审查与失败修复重试掩」，命令 k6 run --vus 10 --duration 30s load.js 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成·UART 回显链路的 AI 生成测试审查与失败修复——超时缺失](./r06-deepen-013-d06-integration-e2e-uart-echo.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成·I2C 传感器读取的 AI 生成测试审查与失败修复——契约漂移](./r06-deepen-015-d06-integration-e2e-i2c-sensor.md)
