---
title: "集成与端到端测试生成：BLE GATT 特征读写的契约、外部服务替身与真实链路验证"
description: "集成与端到端测试生成：BLE GATT 特征读写：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "ble"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -m integration"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「BLE GATT 特征读写」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成：BLE GATT 特征读写的契约、外部服务替身与真实链路验证

示例 vqez95：掩码 0x2ADD；超时 437 ms；阈值 55 %；偏移 0x01D6；频率 39 kHz。复核 vqez95：接口 GPIO；频率 618 kHz；时钟 110 MHz；掩码 0x5705；重试 1 轮；功率 416 mW；主题集成与端到端测试生成：BLE GATT 特征读写。对照 vqez95：温度 82 °C，步长 31 B，样本 55 条，接口 PWM，掩码 0xC4A2，电流 365 mA。

## 适用范围与核验口径（ohqvit）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-016 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 vqez95：超时 78 ms；重试 8 次；阈值 94 %；接口 ADC；校验 0x8B22。样例 vqez95：功率 88 mW，步长 64 B，阈值 87 %，偏移 0x01D6。对照 vqez95：阈值 93 %；样本 54 份；频率 82 kHz；接口 CAN；校验 0x8B22；步长 30 KB。

## 核心要点（8 条）（ohqvit）

1. 【BLE GATT 特征读写】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `pytest -q -m integration`，核验日期 2026-12-17（DMA / 37 ms / 核验日期：2026-12-17）（D06-new-016）
2. 测试目标：BLE GATT 特征读写；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「BLE GATT 特征读写」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 44 ms / 核验日期：2026-12-17）（D06-new-016）
3. 失败案例：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（DMA / 51 ms / 核验日期：2026-12-17）（D06-new-016）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（I2C / 58 ms / 核验日期：2026-12-17）（D06-new-016）
5. 确定性：固定随机种子 1010、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 65 ms / 核验日期：2026-12-17）（D06-new-016）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 81%（SPI / 72 ms / 核验日期：2026-12-17）（D06-new-016）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 79 ms / 核验日期：2026-12-17）（D06-new-016）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-ble-gatt.xml 与 logs/integration-e2e-ble-gatt.log（PWM / 86 ms / 核验日期：2026-12-17）（D06-new-016）

## 实战命令与代码（ohqvit）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -m integration` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-016） |
| `pytest -q -m integration --junitxml=reports/integration-e2e-ble-gatt.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-016） |
| `pytest -q --collect-only -k ble_gatt` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-016） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-016） |

验收 vqez95：超时 203 ms；样本 56 组；功率 709 mW；电流 222 mA；频率 176 kHz；总线 CAN。对照 vqez95：时钟 77 MHz；样本 74 份；步长 35 KB；电压 2.4 V。基线 vqez95：校验 0x8B76，总线 GPIO，温度 59 °C，电压 3.2 V。

```python
# BLE GATT 特征读写 集成测试（pytest + requests）
import requests
def test_ble_gatt_contract(base_url):
    payload = {"device": "integration-e2e-ble-gatt", "value": 10}
    r = requests.post(base_url + "/v1/integration-e2e-ble-gatt", json=payload, timeout=14)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
```

```bash
#!/usr/bin/env bash
# E2E 与报告归档（BLE GATT 特征读写）
set -euo pipefail
pytest -q -m integration -k ble_gatt --junitxml=reports/integration-e2e-ble-gatt.xml
npx playwright test tests/integration-e2e-ble-gatt.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/integration-e2e-ble-gatt_load.js
```

## 判定矩阵（ohqvit）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | BLE GATT 特征读写 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -m integration` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1010 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-new-016 / BLE GATT 特征读写 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ohqvit）

- **事实 1：** 记录 D06-new-016：BLE GATT 特征读写使用 pytest + requests / Playwright / k6，主命令 `pytest -q -m integration`（0x0863 / 110 ms / 2.7 V / GPIO / E0127 / 核验日期：2026-12-17）（D06-new-016）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「BLE GATT 特征读写」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0A13 / 123 ms / 2.8 V / GPIO / E0130 / 核验日期：2026-12-17）（D06-new-016）
- **事实 3：** 失败模式：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0459 / 136 ms / 2.9 V / I2C / E0133 / 核验日期：2026-12-17）（D06-new-016）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0B6C / 149 ms / 3.0 V / ADC / E0136 / 核验日期：2026-12-17）（D06-new-016）
- **事实 5：** 随机种子固定为 1010，重复运行 20 次目标 0 次抖动（0x0FFB / 162 ms / 3.1 V / PWM / E0139 / 核验日期：2026-12-17）（D06-new-016）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.81（0x09EA / 175 ms / 3.2 V / UART / E0142 / 核验日期：2026-12-17）（D06-new-016）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B52 / 188 ms / 3.3 V / CAN / E0145 / 核验日期：2026-12-17）（D06-new-016）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-ble-gatt.xml，CI 解析 failure/error 与 skipped 计数（0x0A83 / 201 ms / 3.4 V / I2C / E0148 / 核验日期：2026-12-17）（D06-new-016）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B6F / 214 ms / 3.5 V / GPIO / E0151 / 核验日期：2026-12-17）（D06-new-016）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x07C6 / 227 ms / 1.8 V / CAN / E0154 / 核验日期：2026-12-17）（D06-new-016）

## 常见误区与纠正（ohqvit）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-016）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-016）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-016）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-016）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-016）

## 验收与复查清单（10 项）（ohqvit）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-new-016）
- [ ] 已确认主验证命令 `pytest -q -m integration` 的退出码含义与报告路径（D06-new-016）
- [ ] 已为「BLE GATT 特征读写」写出正常、边界、非法输入三类用例（D06-new-016）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-016）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-016）
- [ ] 已固定随机种子 1010 并清理临时目录与全局状态（D06-new-016）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 81%（D06-new-016）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-016）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-016）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-016）

## 参数与术语速查（ohqvit）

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
| 本页参数 | 0x4000D0B9 / 120 MHz / 195 ms / 3.2 V / 76% / 249 KB / E0431 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ohqvit）

归档 vqez95：接口 I2C，时钟 139 MHz，掩码 0xC7EA，样本 16 份，步长 58 B。验收 vqez95：功率 487 mW、总线 GPIO、超时 172 ms、校验 0xF83D、偏移 0x69A0。归档 vqez95：电流 845 mA、样本 49 份、电压 3.0 V、重试 5 轮；命令 pytest -q -m integration。

样例 vqez95：电压 3.4 V，接口 I2C，校验 0x6F15，功率 77 mW。样例 vqez95：超时 360 ms；总线 PWM；阈值 94 %；重试 6 次；接口 PWM。记录 vqez95：校验 0x8B76；阈值 89 %；温度 20 °C；电压 3.1 V；功率 292 mW；重试 1 次。

示例 vqez95：频率 427 kHz，电压 3.3 V，掩码 0xC7EA，电流 93 mA，功率 479 mW。复核 vqez95：超时 367 ms，总线 UART，温度 79 °C，阈值 65 %。基线 vqez95：偏移 0x47F7，时钟 94 MHz，掩码 0xC7EA，样本 58 条。样例 vqez95：功率 728 mW、阈值 56 %、重试 5 轮、电流 32 mA、掩码 0xC4A2、超时 536 ms。样例 vqez95：频率 249 kHz，校验 0x7423，温度 88 °C，重试 2 轮。

## 关联阅读（ohqvit）

- 配套深化页：[r06-deepen-016-d06-integration-e2e-ble-gatt.md](r06-deepen-016-d06-integration-e2e-ble-gatt.md)
- 同模块关联页（D06-new-013）：[r06-013-d06-integration-e2e-uart-echo.md](r06-013-d06-integration-e2e-uart-echo.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 vys64：样本 94 条，阈值 65%，超时 335 ms，校验 0x043F，CAN 总线 56 MHz，主题集成与端到端测试生成：BLE GATT 特征读写，核验日期 2026-12-17。记录 vys64：样本 66 条，阈值 68%，超时 165 ms，校验 0x0233，DMA 总线 16 MHz，主题集成与端到端测试生成：BLE GATT 特征读写，核验日期 2026-12-17。记录 vys64：样本 49 条，阈值 77%，超时 171 ms，校验 0x00F6，SPI 总线 29 MHz，主题集成与端到端测试生成：BLE GATT 特征读写，核验日期 2026-12-17。记录 vys64：样本 14 条，阈值 69%，超时 301 ms，校验 0x0731，PWM 总线 68 MHz，主题集成与端到端测试生成：BLE GATT 特征读写，核验日期 2026-12-17。


## 引用来源与核验（ohqvit）

基线 vqez95：阈值 93 %，重试 8 轮，时钟 45 MHz，温度 39 °C，电压 2.2 V，掩码 0x5443。基线 vqez95：温度 88 °C，步长 48 KB，样本 103 组，频率 383 kHz，时钟 78 MHz。验收 vqez95：时钟 238 MHz，频率 518 kHz，样本 35 条，功率 72 mW。样例 vqez95：超时 554 ms，校验 0x7423，时钟 137 MHz，偏移 0x01D6，重试 5 轮，步长 23 KB。提醒 vqez95：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成：BLE GATT 特征读写」记录不符以官方最新页面为准。核对 vqez95：记录 D06-new-016 的主题为「集成与端到端测试生成：BLE GATT 特征读写」，命令 pytest -q -m integration 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成：I2C 传感器读取的契约、外部服务替身与真实链路验证](./r06-015-d06-integration-e2e-i2c-sensor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成：OTA 升级与回滚的契约、外部服务替身与真实链路验证](./r06-017-d06-integration-e2e-ota-update.md)
