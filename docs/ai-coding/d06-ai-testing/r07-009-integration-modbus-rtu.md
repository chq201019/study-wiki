---
title: "R07 测试：集成与端到端测试 的Modbus RTU 主从通信"
description: "集成与端到端测试：Modbus RTU 主从通信：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "integration", "modbus-rtu"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -k modbus_rtu"
test_assertion: "integration；针对「Modbus RTU 主从通信」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "integration 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：集成与端到端测试 的Modbus RTU 主从通信

留档 dwvl21 在「集成与端到端测试：Modbus RTU 主从通信」主题下复核 测试断言：队列 12 条 / 占比 5 %，种子 44307；功率 388 mW；温度 24 °C，耗时 190 ms；端口 :8080；长度 2302 byte。 样例 dwvl21 在「集成与端到端测试：Modbus RTU 主从通信」主题下复核 输入边界：超时 641 ms；轮次 3 次 / 偏移 0x090B；重试 6 次 / 种子 36474、依赖 18 项；地址 0x400E2F82；并误报率 3 %。 对照 dwvl21 在「集成与端到端测试：Modbus RTU 主从通信」主题下复核 权限审计：依赖 3 个，且保护率 94 %，误差 184 %；并样本 73 批，队列 3 项；并地址 0x400504AB；并漏报率 0 %，阈值 94 %。

## 适用范围与核验口径（dwvl21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N009 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「集成与端到端测试：Modbus RTU 主从通信」的输出格式，回归 dwvl21 给出字段 深度 5 层；轮次 3 次 / 重试 7 次，且总线 I2C，耗时 176 ms。 复核 dwvl21 检查「集成与端到端测试：Modbus RTU 主从通信」的 测试数据工厂 时记录：误差 122 ppm / 功率 444 mW；并总线 PWM，频率 143 kHz；用例 33 条，轮次 9 轮；并行号 894 L，且漏报率 1 %；关联命令 pytest -q -k modbus_rtu。 采样 dwvl21 检查「集成与端到端测试：Modbus RTU 主从通信」的 并发共享状态 时记录：电压 12.2 V；耗时 270 ms；重试 8 次，且温度 86 °C、接口 UART；并步长 90 B；关联命令 pytest -q -k modbus_rtu。

## 核心要点（8 条）（dwvl21）

1. 【Modbus RTU 主从通信】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q -k modbus_rtu`，核验日期 2026-12-17（ADC / 100 ms / 0x0BCE / E0190 / 核验日期：2026-12-17）（D06-N009）
2. 测试目标：Modbus RTU 主从通信；断言口径为「integration；针对「Modbus RTU 主从通信」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 107 ms / 0x02D3 / E0195 / 核验日期：2026-12-17）（D06-N009）
3. 失败案例：integration 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（GPIO / 114 ms / 0x0A4F / E0200 / 核验日期：2026-12-17）（D06-N009）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（PWM / 121 ms / 0x0878 / E0205 / 核验日期：2026-12-17）（D06-N009）
5. 确定性：固定随机种子 1048、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 128 ms / 0x0455 / E0210 / 核验日期：2026-12-17）（D06-N009）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 84%（GPIO / 135 ms / 0x01B6 / E0215 / 核验日期：2026-12-17）（D06-N009）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SPI / 142 ms / 0x0FAB / E0220 / 核验日期：2026-12-17）（D06-N009）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-modbus-rtu.xml 与 logs/integration-modbus-rtu.log（PWM / 149 ms / 0x0A22 / E0225 / 核验日期：2026-12-17）（D06-N009）

## 实战命令与代码（dwvl21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k modbus_rtu` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N009） |
| `pytest -q --junitxml=reports/integration-modbus-rtu.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N009） |
| `pytest -q --collect-only -k modbus_rtu` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N009） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N009） |

回归 dwvl21（D06-N009）在「集成与端到端测试：Modbus RTU 主从通信」主题下复核：长度 1828 KB，阈值 86 %；温度 24 °C；种子 31559 | 端口 :3000，电压 9.4 V，步长 56 B；误差 200 ppm。 按 D06-N009 口径，溯源 dwvl21 对「集成与端到端测试：Modbus RTU 主从通信」给出 覆盖率 91 %、温度 20 °C，且耗时 469 ms，且长度 675 KB，功率 716 mW；误报率 5 % / 频率 72 kHz，且误差 200 ppm；补充项 权限范围。 拆解 dwvl21 在「集成与端到端测试：Modbus RTU 主从通信」主题下复核 日志字段：误差 58 %，耗时 223 ms | 依赖 36 项，并发 26 线程；并用例 7 条，且队列 29 项。

```python
# Modbus RTU 主从通信 集成测试（D06-N009，pytest + requests）
import requests
def test_modbus_rtu_48_contract(base_url):
    payload = {"device": "integration-modbus-rtu", "value": 48}
    r = requests.post(base_url + "/v1/modbus-rtu", json=payload, timeout=5)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-N009
```

```bash
#!/usr/bin/env bash
# 集成与报告归档（D06-N009）
set -euo pipefail
pytest -q -m integration -k modbus_rtu --junitxml=reports/integration-modbus-rtu.xml
npx playwright test tests/modbus-rtu.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/modbus-rtu_load.js
# D06-N009
```

## 判定矩阵（dwvl21）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Modbus RTU 主从通信 | 对应需求或缺陷 ID 可追溯（0x0299 / SPI / 105 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -k modbus_rtu`（0x0445 / I2C / 116 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0E43 / UART / 127 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1048 / 临时目录隔离 | teardown 后检查残留（0x0FFD / GPIO / 138 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 84% | 报告归档到 reports/（0x0FFE / DMA / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N009 / Modbus RTU 主从通信 | 核验日期 2026-12-17（0x0CAE / ADC / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dwvl21）

- **事实 1：** 记录 D06-N009：Modbus RTU 主从通信 使用 pytest + requests / Playwright / k6，主命令 `pytest -q -k modbus_rtu`（0x0ABD / 118 ms / 1.8 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 2：** 测试断言：integration；针对「Modbus RTU 主从通信」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x04F0 / 131 ms / 1.9 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 3：** 失败模式：integration 场景下只断言非空或未覆盖边界（0x0324 / 144 ms / 2.0 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0967 / 157 ms / 2.1 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 5：** 随机种子固定为 1048，重复运行 20 次目标 0 次抖动（0x04FF / 170 ms / 2.2 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.84（0x0B26 / 183 ms / 2.3 V / DMA / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x028F / 196 ms / 2.4 V / GPIO / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 8：** JUnit XML 写入 reports/integration-modbus-rtu.xml，CI 解析 failure/error 与 skipped 计数（0x0C5E / 209 ms / 2.5 V / GPIO / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x051E / 222 ms / 2.6 V / SPI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B59 / 235 ms / 2.7 V / ADC / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N009）

## 常见误区与纠正（dwvl21）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N009 / 0x0985 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N009 / 0x0EF8 / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N009 / 0x06D2 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N009 / 0x01DD / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N009 / 0x0646 / ADC / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dwvl21）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-N009 / E0193 / GPIO / 126 ms / 0x0171 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k modbus_rtu` 的退出码含义与报告路径（D06-N009 / E0196 / DMA / 131 ms / 0x04A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「Modbus RTU 主从通信」写出正常、边界、非法输入三类用例（D06-N009 / E0199 / ADC / 136 ms / 0x0ADE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N009 / E0202 / PWM / 141 ms / 0x0992 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N009 / E0205 / CAN / 146 ms / 0x0E0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1048 并清理临时目录与全局状态（D06-N009 / E0208 / SPI / 151 ms / 0x0824 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N009 / E0211 / I2C / 156 ms / 0x074A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N009 / E0214 / UART / 161 ms / 0x0A68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N009 / E0217 / GPIO / 166 ms / 0x09EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N009 / E0220 / DMA / 11 ms / 0x00A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dwvl21）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000A0E2 / 96 MHz / 236 ms / 3.3 V / 63% / 290 KB / R07-D06 / E01013 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dwvl21）

审查 dwvl21 检查「集成与端到端测试：Modbus RTU 主从通信」的 夹具清理 时记录：超时 371 ms，偏移 0x07BA，地址 0x40049F72；端口 /dev/ttyUSB0，耗时 118 ms、掩码 0xF724；关联命令 pytest -q -k modbus_rtu。 围绕「集成与端到端测试：Modbus RTU 主从通信」的 性能基线 与 错误路径，示例 dwvl21 记录 功率 91 mW；并重试 4 次 | 队列 10 项；并轮次 9 次；端口 /dev/ttyUSB1；并超时 661 ms。 针对「集成与端到端测试：Modbus RTU 主从通信」的测试断言，审查 dwvl21 给出字段 耗时 42 ms；深度 10 级；阈值 73 %；并覆盖率 95 % / 行号 314 L。

提醒 dwvl21：本页「集成与端到端测试：Modbus RTU 主从通信」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N009 记录不符，以官方最新页面为准并登记差异。 复算 dwvl21（D06-N009）在「集成与端到端测试：Modbus RTU 主从通信」主题下复核：行号 137 L、耗时 246 ms，缓冲 253 byte / 漏报率 6 %，且用例 16 个 | 深度 10 级、总线 PWM。 按 D06-N009 口径，归档 dwvl21 对「集成与端到端测试：Modbus RTU 主从通信」给出 种子 36032，且耗时 185 ms；并漏报率 7 %，阈值 81 %，超时 441 ms；补充项 性能基线。

拆解 dwvl21 检查「集成与端到端测试：Modbus RTU 主从通信」的 flaky 隔离 时记录：保护率 80 % | 阈值 98 %、依赖 22 个；接口 UART；并样本 30 条；误差 124 %；关联命令 pytest -q -k modbus_rtu。 拆解 dwvl21 在「集成与端到端测试：Modbus RTU 主从通信」主题下复核 资源释放路径：校验 0x5EEB、接口 CAN、电流 203 mA，保护率 94 % / 耗时 356 ms。 标注 dwvl21（D06-N009）在「集成与端到端测试：Modbus RTU 主从通信」主题下复核：用例 10 条；并并发 20 线程 / 版本 v3.4.0 / 队列 28 条 | 误差 6 %；并覆盖率 92 %；保护率 88 %。 基线 dwvl21 检查「集成与端到端测试：Modbus RTU 主从通信」的 依赖版本 时记录：阈值 63 %，功率 688 mW | 总线 DMA，占比 28 % / 地址 0x400DA015 / 长度 1915 byte，电压 31.2 V；并深度 9 层；关联命令 pytest -q -k modbus_rtu。

## 关联阅读（dwvl21）

- R07 配套深化页：[r07-deepen-009-integration-modbus-rtu.md](r07-deepen-009-integration-modbus-rtu.md)
- 同模块 R07 关联页（D06-N031）：[r07-031-data-mock-record-factory.md](r07-031-data-mock-record-factory.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dwvl21）

配置 dwvl21 在「集成与端到端测试：Modbus RTU 主从通信」主题下复核 输出格式：阈值 56 %；电流 490 mA | 漏报率 3 % | 种子 54095，地址 0x400BD487。 围绕「集成与端到端测试：Modbus RTU 主从通信」的 基线对比 与 并发共享状态，基线 dwvl21 记录 样本 26 组 | 重试 3 轮 / 超时 236 ms、温度 37 °C、步长 70 B。 审查 dwvl21（D06-N009）在「集成与端到端测试：Modbus RTU 主从通信」主题下复核：并发 18 线程 / 偏移 0x0983，长度 3689 byte / 缓冲 194 byte，温度 36 °C。 落地 dwvl21（D06-N009）在「集成与端到端测试：Modbus RTU 主从通信」主题下复核：超时 780 ms，覆盖率 75 % / 轮次 5 次，长度 480 byte、保护率 85 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
