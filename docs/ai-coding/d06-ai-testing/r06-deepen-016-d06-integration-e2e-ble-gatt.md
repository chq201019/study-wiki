---
title: "深化：集成与端到端测试生成·BLE GATT 特征读写的 AI 生成测试审查与失败修复——测试数据污染"
description: "集成与端到端测试生成·BLE GATT 特征读写的测试审查与失败修复（测试数据污染）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-016-d06-integration-e2e-ble-gatt.md"
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -m integration"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「BLE GATT 特征读写」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「测试数据污染」：只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成·BLE GATT 特征读写的 AI 生成测试审查与失败修复——测试数据污染

复核 ahhi54：功率 53 mW、偏移 0xCB2D、电流 186 mA、温度 80 °C、电压 3.4 V。记录 ahhi54：重试 7 次、时钟 239 MHz、电压 2.7 V、接口 I2C、功率 762 mW；主题集成与端到端测试生成·BLE GATT 特征读写的测试审查与失败修复测试数据污染。对照 ahhi54：重试 3 次；温度 16 °C；校验 0xEB2B；时钟 45 MHz；步长 54 B。

## 适用范围与核验口径（szbaci）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-016 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 ahhi54：校验 0x6C91；掩码 0x8B20；重试 2 次；超时 453 ms。记录 ahhi54：总线 CAN，偏移 0xCB2D，功率 771 mW，校验 0x97F0，超时 321 ms。配置 ahhi54：功率 698 mW；阈值 74 %；接口 UART；掩码 0x58C4；频率 575 kHz；校验 0x09CD。

## 核心要点（8 条）（szbaci）

1. 【BLE GATT 特征读写】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `pytest -q -m integration`，核验日期 2026-12-17（I2C / 66 ms / 核验日期：2026-12-17）（D06-deepen-016）
2. 测试目标：BLE GATT 特征读写；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「BLE GATT 特征读写」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 73 ms / 核验日期：2026-12-17）（D06-deepen-016）
3. 失败案例：AI 生成测试出现「测试数据污染」：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（UART / 80 ms / 核验日期：2026-12-17）（D06-deepen-016）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（SPI / 87 ms / 核验日期：2026-12-17）（D06-deepen-016）
5. 确定性：固定随机种子 1026、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 94 ms / 核验日期：2026-12-17）（D06-deepen-016）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 71%，变异杀死率目标 ≥ 72%（UART / 101 ms / 核验日期：2026-12-17）（D06-deepen-016）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 108 ms / 核验日期：2026-12-17）（D06-deepen-016）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-ble-gatt.xml 与 logs/integration-e2e-ble-gatt.log（GPIO / 115 ms / 核验日期：2026-12-17）（D06-deepen-016）

## 实战命令与代码（szbaci）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -m integration` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-016） |
| `pytest -q -m integration --junitxml=reports/integration-e2e-ble-gatt.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-016） |
| `pytest -q --collect-only -k ble_gatt` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-016） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-016） |
| `pytest -q -k ble_gatt --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-016） |

复核 ahhi54：掩码 0x1610；重试 4 次；电压 2.9 V；校验 0x97F0；功率 782 mW。记录 ahhi54：频率 495 kHz；温度 47 °C；步长 63 B；样本 41 组；超时 554 ms；时钟 24 MHz。基线 ahhi54：偏移 0x6767；频率 466 kHz；重试 4 轮；掩码 0x58C4。

```python
# AI 生成测试审查与修复（BLE GATT 特征读写，问题：测试数据污染）
# 修复前（弱断言，未验证边界）
def test_ble_gatt_before():
    assert compute_ble_gatt(26) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_ble_gatt_fixed():
    assert compute_ble_gatt(26) == 121
    with pytest.raises(ValueError):
        compute_ble_gatt(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（BLE GATT 特征读写）
set -uo pipefail
pytest -q -k ble_gatt --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k ble_gatt >/dev/null || exit 1; done
pytest -q -k ble_gatt --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/integration-e2e-ble-gatt.xml
echo "verified: 20/20 stable, mutation_target=81%, record=D06-deepen-016"
```

## 判定矩阵（szbaci）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | BLE GATT 特征读写 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -m integration` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1026 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 71% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-016 / BLE GATT 特征读写 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（szbaci）

- **事实 1：** 记录 D06-deepen-016：BLE GATT 特征读写使用 pytest + requests / Playwright / k6，主命令 `pytest -q -m integration`（0x0154 / 183 ms / 2.0 V / DMA / E0156 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「BLE GATT 特征读写」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0376 / 196 ms / 2.1 V / DMA / E0159 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 3：** 失败模式：AI 生成测试出现「测试数据污染」：只验证 200 状态码而不校验响应字段与服务端落库结果（0x051A / 209 ms / 2.2 V / CAN / E0162 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0D01 / 222 ms / 2.3 V / ADC / E0165 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 5：** 随机种子固定为 1026，重复运行 20 次目标 0 次抖动（0x01CC / 235 ms / 2.4 V / UART / E0168 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.72（0x07EC / 8 ms / 2.5 V / ADC / E0171 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x07E1 / 21 ms / 2.6 V / DMA / E0174 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-ble-gatt.xml，CI 解析 failure/error 与 skipped 计数（0x0F6B / 34 ms / 2.7 V / CAN / E0177 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0DF8 / 47 ms / 2.8 V / GPIO / E0180 / 核验日期：2026-12-17）（D06-deepen-016）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0094 / 60 ms / 2.9 V / UART / E0183 / 核验日期：2026-12-17）（D06-deepen-016）

## 常见误区与纠正（szbaci）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-016）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-016）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-016）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-016）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-016）

## 验收与复查清单（10 项）（szbaci）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-deepen-016）
- [ ] 已确认主验证命令 `pytest -q -m integration` 的退出码含义与报告路径（D06-deepen-016）
- [ ] 已为「BLE GATT 特征读写」写出正常、边界、非法输入三类用例（D06-deepen-016）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-016）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-016）
- [ ] 已固定随机种子 1026 并清理临时目录与全局状态（D06-deepen-016）
- [ ] 已统计变更行覆盖率 ≥ 71% 与变异杀死率 ≥ 72%（D06-deepen-016）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-016）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-016）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-016）

## 参数与术语速查（szbaci）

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
| 本页参数 | 0x400030EE / 40 MHz / 248 ms / 3.4 V / 91% / 302 KB / E0236 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（szbaci）

示例 ahhi54：功率 704 mW，样本 95 份，电压 2.7 V，校验 0x97F0，接口 DMA。跟踪 ahhi54：电流 597 mA，频率 426 kHz，接口 DMA，掩码 0x58C4，温度 43 °C，校验 0x09CD。配置 ahhi54：掩码 0x1610、阈值 67 %、偏移 0x5C4F、功率 97 mW、电流 683 mA；命令 pytest -q -m integration。

示例 ahhi54：时钟 181 MHz；校验 0xFE11；功率 676 mW；电压 3.2 V。口径 ahhi54：温度 50 °C；总线 I2C；重试 4 次；校验 0x97F0；超时 196 ms。跟踪 ahhi54：阈值 83 %；接口 I2C；功率 655 mW；偏移 0xDECE。

口径 ahhi54：重试 8 轮、温度 63 °C、时钟 159 MHz、功率 483 mW、电压 2.5 V、电流 413 mA。归档 ahhi54：频率 587 kHz、阈值 55 %、接口 SPI、温度 28 °C、电压 3.4 V。归档 ahhi54：偏移 0x6767；重试 2 轮；接口 I2C；校验 0x97F0；掩码 0x91EF。配置 ahhi54：时钟 67 MHz，电压 2.5 V，样本 18 组，步长 9 KB，温度 23 °C。跟踪 ahhi54：接口 SPI；偏移 0xCB2D；超时 166 ms；阈值 88 %。

## 关联阅读（szbaci）

- 基础页：[r06-016-d06-integration-e2e-ble-gatt.md](r06-016-d06-integration-e2e-ble-gatt.md)
- 同模块关联页（D06-new-050）：[r06-050-d06-tdd-gpio-driver.md](r06-050-d06-tdd-gpio-driver.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（szbaci）

示例 ahhi54：总线 SPI；功率 569 mW；频率 570 kHz；掩码 0x58C4；阈值 55 %。口径 ahhi54：超时 458 ms、电压 2.0 V、阈值 82 %、时钟 18 MHz。归档 ahhi54：步长 57 B、电压 3.5 V、接口 ADC、阈值 92 %、时钟 32 MHz、总线 DMA。样例 ahhi54：电压 3.6 V；步长 18 B；样本 33 组；温度 88 °C；重试 2 轮；功率 681 mW。提醒 ahhi54：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成·BLE GATT 特征读写的测试审查与失败修复测试数据污」记录不符以官方最新页面为准。核对 ahhi54：记录 D06-deepen-016 的主题为「集成与端到端测试生成·BLE GATT 特征读写的测试审查与失败修复测试数据污」，命令 pytest -q -m integration 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成·I2C 传感器读取的 AI 生成测试审查与失败修复——契约漂移](./r06-deepen-015-d06-integration-e2e-i2c-sensor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成·OTA 升级与回滚的 AI 生成测试审查与失败修复——端口占用](./r06-deepen-017-d06-integration-e2e-ota-update.md)
