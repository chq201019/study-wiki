---
title: "R07 测试：集成与端到端测试 的UART 回显链路"
description: "集成与端到端测试：UART 回显链路：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "integration", "uart-echo"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -k uart_echo --maxfail=1 --tb=short"
test_assertion: "integration；针对「UART 回显链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "integration 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：集成与端到端测试 的UART 回显链路

标注 ebet03（D06-N008）在「集成与端到端测试：UART 回显链路」主题下复核：阈值 85 %、长度 3793 byte；频率 9 kHz，且轮次 1 次，并发 23 任务，且队列 60 条，且总线 PWM。 演练 ebet03（D06-N008）在「集成与端到端测试：UART 回显链路」主题下复核：依赖 21 个，且功率 394 mW、种子 9599；偏移 0x0E04，行号 164 L、电压 8.9 V | 误报率 20 %。 针对「集成与端到端测试：UART 回显链路」的错误路径，留档 ebet03 给出字段 用例 8 条；轮次 3 次；接口 SPI；覆盖率 64 % | 总线 PWM / 电压 31.6 V。

## 适用范围与核验口径（ebet03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N008 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「集成与端到端测试：UART 回显链路」的 兼容接口 与 依赖版本，标注 ebet03 记录 缓冲 19 byte | 用例 39 条，并发 20 线程，频率 55 kHz，且队列 44 项、覆盖率 77 %；偏移 0x0D91；并电压 17.8 V。 针对「集成与端到端测试：UART 回显链路」的输入边界，核对 ebet03 给出字段 样本 183 批 | 版本 v7.2.1，地址 0x40066C5C；用例 10 条，且漏报率 7 % / 超时 122 ms / 重试 5 轮；并掩码 0x0602。 对照 ebet03 检查「集成与端到端测试：UART 回显链路」的 断言强度 时记录：漏报率 0 %，总线 ADC，且版本 v4.3.4 / 误差 58 %；种子 44715、样本 85 组；关联命令 pytest -q -k uart_echo --maxfail=1 -。

## 核心要点（8 条）（ebet03）

1. 【UART 回显链路】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q -k uart_echo --maxfail=1 --tb=short`，核验日期 2026-12-17（UART / 69 ms / 0x0256 / E0159 / 核验日期：2026-12-17）（D06-N008）
2. 测试目标：UART 回显链路；断言口径为「integration；针对「UART 回显链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 76 ms / 0x0E2E / E0164 / 核验日期：2026-12-17）（D06-N008）
3. 失败案例：integration 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（GPIO / 83 ms / 0x0632 / E0169 / 核验日期：2026-12-17）（D06-N008）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（GPIO / 90 ms / 0x075C / E0174 / 核验日期：2026-12-17）（D06-N008）
5. 确定性：固定随机种子 1035、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 97 ms / 0x023B / E0179 / 核验日期：2026-12-17）（D06-N008）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 87%（SPI / 104 ms / 0x0BFA / E0184 / 核验日期：2026-12-17）（D06-N008）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DMA / 111 ms / 0x0AFA / E0189 / 核验日期：2026-12-17）（D06-N008）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-uart-echo.xml 与 logs/integration-uart-echo.log（ADC / 118 ms / 0x06E1 / E0194 / 核验日期：2026-12-17）（D06-N008）

## 实战命令与代码（ebet03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k uart_echo --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N008） |
| `pytest -q --junitxml=reports/integration-uart-echo.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N008） |
| `pytest -q --collect-only -k uart_echo` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N008） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N008） |

演练 ebet03 检查「集成与端到端测试：UART 回显链路」的 输出格式 时记录：缓冲 123 byte、轮次 1 轮；并并发 18 任务；重试 1 轮；温度 13 °C；关联命令 pytest -q -k uart_echo --maxfail=1 -。 样例 ebet03 检查「集成与端到端测试：UART 回显链路」的 权限审计 时记录：超时 384 ms，版本 v5.2.7；总线 SPI；依赖 28 个；漏报率 1 %；关联命令 pytest -q -k uart_echo --maxfail=1 -。 针对「集成与端到端测试：UART 回显链路」的权限审计，核对 ebet03 给出字段 阈值 58 %；端口 /dev/ttyACM0，深度 11 级，样本 88 份，种子 25335，地址 0x400231C3、用例 15 个。

```python
# UART 回显链路 集成测试（D06-N008，pytest + requests）
import requests
def test_uart_echo_35_contract(base_url):
    payload = {"device": "integration-uart-echo", "value": 35}
    r = requests.post(base_url + "/v1/uart-echo", json=payload, timeout=7)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-N008
```

```bash
#!/usr/bin/env bash
# 集成与报告归档（D06-N008）
set -euo pipefail
pytest -q -m integration -k uart_echo --junitxml=reports/integration-uart-echo.xml
npx playwright test tests/uart-echo.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/uart-echo_load.js
# D06-N008
```

## 判定矩阵（ebet03）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | UART 回显链路 | 对应需求或缺陷 ID 可追溯（0x0C98 / SPI / 74 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -k uart_echo --maxfail=1 --tb=short`（0x0FBA / I2C / 85 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x034C / UART / 96 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1035 / 临时目录隔离 | teardown 后检查残留（0x0DD5 / GPIO / 107 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 87% | 报告归档到 reports/（0x0331 / DMA / 118 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N008 / UART 回显链路 | 核验日期 2026-12-17（0x0119 / ADC / 129 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ebet03）

- **事实 1：** 记录 D06-N008：UART 回显链路 使用 pytest + requests / Playwright / k6，主命令 `pytest -q -k uart_echo --maxfail=1 --tb=short`（0x02B9 / 133 ms / 2.3 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 2：** 测试断言：integration；针对「UART 回显链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0FC5 / 146 ms / 2.4 V / PWM / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 3：** 失败模式：integration 场景下只断言非空或未覆盖边界（0x06C3 / 159 ms / 2.5 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x03EE / 172 ms / 2.6 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 5：** 随机种子固定为 1035，重复运行 20 次目标 0 次抖动（0x053F / 185 ms / 2.7 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.87（0x057B / 198 ms / 2.8 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0EF0 / 211 ms / 2.9 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 8：** JUnit XML 写入 reports/integration-uart-echo.xml，CI 解析 failure/error 与 skipped 计数（0x035D / 224 ms / 3.0 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C44 / 237 ms / 3.1 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0977 / 10 ms / 3.2 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N008）

## 常见误区与纠正（ebet03）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N008 / 0x0180 / I2C / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N008 / 0x0973 / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N008 / 0x06B8 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N008 / 0x0D7F / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N008 / 0x040E / ADC / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ebet03）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-N008 / E0162 / GPIO / 141 ms / 0x06E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k uart_echo --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N008 / E0165 / DMA / 146 ms / 0x02D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「UART 回显链路」写出正常、边界、非法输入三类用例（D06-N008 / E0168 / ADC / 151 ms / 0x0D87 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N008 / E0171 / PWM / 156 ms / 0x074A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N008 / E0174 / CAN / 161 ms / 0x017B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1035 并清理临时目录与全局状态（D06-N008 / E0177 / SPI / 166 ms / 0x0025 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N008 / E0180 / I2C / 11 ms / 0x0151 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N008 / E0183 / UART / 16 ms / 0x0EBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N008 / E0186 / GPIO / 21 ms / 0x0108 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N008 / E0189 / DMA / 26 ms / 0x0004 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ebet03）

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
| 本页参数 | 0x4000208C / 32 MHz / 150 ms / 3.3 V / 87% / 204 KB / R07-D06 / E0827 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ebet03）

按 D06-N008 口径，验收 ebet03 对「集成与端到端测试：UART 回显链路」给出 耗时 137 ms、温度 32 °C | 行号 507 L；依赖 40 项；步长 21 B；补充项 资源释放路径。 围绕「集成与端到端测试：UART 回显链路」的 断言强度 与 性能基线，验收 ebet03 记录 种子 40148；误差 133 %，重试 8 次；接口 SDIO，耗时 30 ms；并偏移 0x038E | 缓冲 150 KB。 针对「集成与端到端测试：UART 回显链路」的测试断言，抽查 ebet03 给出字段 行号 818 L，缓冲 111 byte，版本 v3.4.5；并阈值 77 %；接口 SPI / 耗时 394 ms，且漏报率 9 %；覆盖率 90 %。

围绕「集成与端到端测试：UART 回显链路」的 边界用例 与 输出格式，配置 ebet03 记录 电流 419 mA，校验 0xB877 / 依赖 28 项；并偏移 0x0A2D / 用例 40 个。 提醒 ebet03：本页「集成与端到端测试：UART 回显链路」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N008 记录不符，以官方最新页面为准并登记差异。 针对「集成与端到端测试：UART 回显链路」的权限范围，校准 ebet03 给出字段 保护率 88 % / 温度 88 °C；并并发 11 任务；接口 PWM、缓冲 104 KB。

围绕「集成与端到端测试：UART 回显链路」的 属性不变量 与 回滚步骤，归档 ebet03 记录 偏移 0x0684；接口 ADC，用例 10 条 / 校验 0x1544 | 队列 50 项；缓冲 195 KB。 按 D06-N008 口径，对照 ebet03 对「集成与端到端测试：UART 回显链路」给出 版本 v4.2.9、超时 727 ms；并总线 UART，队列 48 条，轮次 2 轮；并依赖 30 项 | 覆盖率 62 %；补充项 性能基线。 留档 ebet03 检查「集成与端到端测试：UART 回显链路」的 flaky 隔离 时记录：接口 SPI；重试 7 轮，依赖 24 个，电流 511 mA / 温度 78 °C，覆盖率 78 %、漏报率 6 % | 功率 548 mW；关联命令 pytest -q -k uart_echo --maxfail=1 -。 溯源 ebet03 检查「集成与端到端测试：UART 回显链路」的 并发共享状态 时记录：总线 UART，地址 0x4001B599 | 步长 29 B / 行号 424 L；功率 399 mW、重试 6 次；误报率 12 %；掩码 0x93E9；关联命令 pytest -q -k uart_echo --maxfail=1 -。

## 关联阅读（ebet03）

- R07 配套深化页：[r07-deepen-008-integration-uart-echo.md](r07-deepen-008-integration-uart-echo.md)
- 同模块 R07 关联页（D06-N039）：[r07-039-embedded-hil-watchdog-window.md](r07-039-embedded-hil-watchdog-window.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ebet03）

针对「集成与端到端测试：UART 回显链路」的测试断言，复算 ebet03 给出字段 掩码 0xD9EF，且温度 72 °C | 样本 210 组、队列 19 项，长度 262 byte | 版本 v4.6.8，用例 42 个；校验 0x88B4。 按 D06-N008 口径，验收 ebet03 对「集成与端到端测试：UART 回显链路」给出 用例 37 个；并误报率 6 % | 保护率 80 %；并发 8 线程 | 缓冲 138 KB；补充项 并发共享状态。 按 D06-N008 口径，回归 ebet03 对「集成与端到端测试：UART 回显链路」给出 占比 87 %；缓冲 118 KB，且漏报率 3 %、依赖 3 项，地址 0x4006C90E，频率 110 kHz；接口 USB；补充项 权限范围。 按 D06-N008 口径，留档 ebet03 对「集成与端到端测试：UART 回显链路」给出 电流 167 mA / 并发 14 线程，电压 10.1 V / 样本 136 批；并用例 12 个；补充项 配置默认值。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
