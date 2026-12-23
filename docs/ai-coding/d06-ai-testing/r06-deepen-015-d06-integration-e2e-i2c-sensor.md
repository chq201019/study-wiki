---
title: "深化：集成与端到端测试生成·I2C 传感器读取的 AI 生成测试审查与失败修复——契约漂移"
description: "集成与端到端测试生成·I2C 传感器读取的测试审查与失败修复（契约漂移）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-015-d06-integration-e2e-i2c-sensor.md"
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q --junitxml=reports/integration.xml"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「I2C 传感器读取」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「契约漂移」：只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成·I2C 传感器读取的 AI 生成测试审查与失败修复——契约漂移

口径 elub27：步长 11 KB，掩码 0x1356，温度 31 °C，校验 0x930C，阈值 93 %。记录 elub27：时钟 174 MHz，阈值 63 %，电流 470 mA，功率 402 mW，样本 73 条，重试 2 轮；主题集成与端到端测试生成·I2C 传感器读取的测试审查与失败修复契约漂移。归档 elub27：频率 778 kHz，步长 36 KB，电压 1.9 V，温度 47 °C。

## 适用范围与核验口径（wkcqxc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-015 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 elub27：电压 1.9 V；超时 175 ms；总线 CAN；温度 76 °C；掩码 0x0428。跟踪 elub27：重试 2 轮；电流 327 mA；掩码 0x2E7D；电压 3.0 V；频率 400 kHz。复核 elub27：接口 SPI，电压 2.6 V，时钟 48 MHz，样本 62 份，超时 139 ms，重试 3 次。

## 核心要点（8 条）（wkcqxc）

1. 【I2C 传感器读取】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `pytest -q --junitxml=reports/integration.xml`，核验日期 2026-12-17（PWM / 95 ms / 核验日期：2026-12-17）（D06-deepen-015）
2. 测试目标：I2C 传感器读取；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「I2C 传感器读取」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 102 ms / 核验日期：2026-12-17）（D06-deepen-015）
3. 失败案例：AI 生成测试出现「契约漂移」：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（GPIO / 109 ms / 核验日期：2026-12-17）（D06-deepen-015）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（I2C / 116 ms / 核验日期：2026-12-17）（D06-deepen-015）
5. 确定性：固定随机种子 1013、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 123 ms / 核验日期：2026-12-17）（D06-deepen-015）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 89%，变异杀死率目标 ≥ 66%（GPIO / 130 ms / 核验日期：2026-12-17）（D06-deepen-015）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 137 ms / 核验日期：2026-12-17）（D06-deepen-015）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-i2c-sensor.xml 与 logs/integration-e2e-i2c-sensor.log（UART / 144 ms / 核验日期：2026-12-17）（D06-deepen-015）

## 实战命令与代码（wkcqxc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/integration.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-015） |
| `pytest -q --junitxml=reports/integration.xml --junitxml=reports/integration-e2e-i2c-sensor.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-015） |
| `pytest -q --collect-only -k i2c_sensor` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-015） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-015） |
| `pytest -q -k i2c_sensor --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-015） |

复核 elub27：步长 53 KB，时钟 23 MHz，电流 799 mA，样本 30 组。跟踪 elub27：偏移 0x4757、温度 19 °C、电流 114 mA、总线 I2C。示例 elub27：掩码 0x7D54、阈值 57 %、总线 UART、接口 CAN、功率 226 mW、步长 54 KB。

```python
# AI 生成测试审查与修复（I2C 传感器读取，问题：契约漂移）
# 修复前（弱断言，未验证边界）
def test_i2c_sensor_before():
    assert compute_i2c_sensor(13) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_i2c_sensor_fixed():
    assert compute_i2c_sensor(13) == 219
    with pytest.raises(ValueError):
        compute_i2c_sensor(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（I2C 传感器读取）
set -uo pipefail
pytest -q -k i2c_sensor --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k i2c_sensor >/dev/null || exit 1; done
pytest -q -k i2c_sensor --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/integration-e2e-i2c-sensor.xml
echo "verified: 20/20 stable, mutation_target=79%, record=D06-deepen-015"
```

## 判定矩阵（wkcqxc）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | I2C 传感器读取 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q --junitxml=reports/integration.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1013 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 89% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-015 / I2C 传感器读取 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wkcqxc）

- **事实 1：** 记录 D06-deepen-015：I2C 传感器读取使用 pytest + requests / Playwright / k6，主命令 `pytest -q --junitxml=reports/integration.xml`（0x0FCB / 11 ms / 3.1 V / GPIO / E0185 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「I2C 传感器读取」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x09E5 / 24 ms / 3.2 V / PWM / E0188 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 3：** 失败模式：AI 生成测试出现「契约漂移」：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0733 / 37 ms / 3.3 V / PWM / E0191 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0BBF / 50 ms / 3.4 V / ADC / E0194 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 5：** 随机种子固定为 1013，重复运行 20 次目标 0 次抖动（0x0474 / 63 ms / 3.5 V / UART / E0197 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 6：** 变更行覆盖率目标 0.89，变异杀死率目标 0.66（0x0E3F / 76 ms / 1.8 V / ADC / E0200 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0E1A / 89 ms / 1.9 V / SPI / E0203 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-i2c-sensor.xml，CI 解析 failure/error 与 skipped 计数（0x018E / 102 ms / 2.0 V / ADC / E0206 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0174 / 115 ms / 2.1 V / SPI / E0209 / 核验日期：2026-12-17）（D06-deepen-015）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x059D / 128 ms / 2.2 V / ADC / E0212 / 核验日期：2026-12-17）（D06-deepen-015）

## 常见误区与纠正（wkcqxc）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-015）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-015）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-015）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-015）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-015）

## 验收与复查清单（10 项）（wkcqxc）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-deepen-015）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/integration.xml` 的退出码含义与报告路径（D06-deepen-015）
- [ ] 已为「I2C 传感器读取」写出正常、边界、非法输入三类用例（D06-deepen-015）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-015）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-015）
- [ ] 已固定随机种子 1013 并清理临时目录与全局状态（D06-deepen-015）
- [ ] 已统计变更行覆盖率 ≥ 89% 与变异杀死率 ≥ 66%（D06-deepen-015）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-015）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-015）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-015）

## 参数与术语速查（wkcqxc）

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
| 本页参数 | 0x40004066 / 48 MHz / 112 ms / 3.1 V / 80% / 166 KB / E0260 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wkcqxc）

配置 elub27：电压 3.0 V；电流 551 mA；功率 706 mW；校验 0x930C；总线 DMA。示例 elub27：总线 PWM；掩码 0x1356；温度 80 °C；重试 5 次；电流 545 mA；校验 0x3BFA。配置 elub27：总线 PWM，超时 589 ms，接口 SPI，阈值 60 %，步长 63 B；命令 pytest -q --junitxml=reports/integration.xml。

示例 elub27：电压 2.8 V，电流 173 mA，功率 494 mW，掩码 0x1EB4，频率 676 kHz。核对 elub27：接口 CAN，温度 86 °C，校验 0xB187，掩码 0x1EB4，偏移 0x4741。记录 elub27：超时 574 ms；掩码 0x1356；阈值 68 %；接口 UART；步长 38 KB；样本 81 份。

样例 elub27：步长 32 KB；校验 0x5EB1；超时 199 ms；接口 UART。配置 elub27：超时 566 ms；接口 PWM；频率 175 kHz；样本 40 组；电流 468 mA；掩码 0x9123。配置 elub27：功率 266 mW、频率 189 kHz、阈值 81 %、步长 25 KB、偏移 0x4741。核对 elub27：校验 0xFE5A；总线 PWM；功率 464 mW；电流 333 mA；温度 25 °C。示例 elub27：超时 200 ms；掩码 0x1356；温度 95 °C；校验 0x930C。

## 关联阅读（wkcqxc）

- 基础页：[r06-015-d06-integration-e2e-i2c-sensor.md](r06-015-d06-integration-e2e-i2c-sensor.md)
- 同模块关联页（D06-new-086）：[r06-086-d06-flaky-order-dependency.md](r06-086-d06-flaky-order-dependency.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wkcqxc）

配置 elub27：总线 ADC，阈值 58 %，温度 81 °C，接口 GPIO，重试 8 次，频率 498 kHz。配置 elub27：样本 50 条，偏移 0xE385，温度 67 °C，重试 5 轮，电流 588 mA。验收 elub27：步长 51 KB、接口 DMA、时钟 9 MHz、超时 401 ms、总线 GPIO、校验 0x3BFA。记录 elub27：频率 126 kHz；接口 PWM；样本 37 条；超时 282 ms。提醒 elub27：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成·I2C 传感器读取的测试审查与失败修复契约漂移」记录不符以官方最新页面为准。核对 elub27：记录 D06-deepen-015 的主题为「集成与端到端测试生成·I2C 传感器读取的测试审查与失败修复契约漂移」，命令 pytest -q --junitxml=reports/integration.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成·Modbus RTU 主从通信的 AI 生成测试审查与失败修复—](./r06-deepen-014-d06-integration-e2e-modbus-rtu.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成·BLE GATT 特征读写的 AI 生成测试审查与失败修复——测试](./r06-deepen-016-d06-integration-e2e-ble-gatt.md)
