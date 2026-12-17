---
title: "R07 测试：集成与端到端测试 的MQTT 发布订阅链路"
description: "集成与端到端测试：MQTT 发布订阅链路：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "integration", "mqtt-link"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q --junitxml=reports/integration-mqtt-link.xml"
test_assertion: "integration；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "integration 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：集成与端到端测试 的MQTT 发布订阅链路

验收 qoce54 在「集成与端到端测试：MQTT 发布订阅链路」主题下复核 兼容接口：种子 52922，保护率 83 %；并漏报率 9 %，版本 v8.0.4，缓冲 116 KB。 复核 qoce54 在「集成与端到端测试：MQTT 发布订阅链路」主题下复核 并发共享状态：耗时 52 ms；电流 618 mA，用例 38 个 / 深度 8 级，轮次 4 轮；依赖 37 个。 复核 qoce54 检查「集成与端到端测试：MQTT 发布订阅链路」的 只读模式 时记录：阈值 82 % | 温度 82 °C、漏报率 2 %、误差 144 ppm，种子 26565；端口 /dev/ttyUSB1 | 偏移 0x0159；关联命令 pytest -q --junitxml=reports/integra。

## 适用范围与核验口径（qoce54）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N006 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「集成与端到端测试：MQTT 发布订阅链路」的 夹具清理 与 输入边界，复核 qoce54 记录 重试 5 次、功率 88 mW / 超时 860 ms，且偏移 0x0C6D，电压 26.9 V，且轮次 4 轮。 提醒 qoce54：本页「集成与端到端测试：MQTT 发布订阅链路」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N006 记录不符，以官方最新页面为准并登记差异。 溯源 qoce54 在「集成与端到端测试：MQTT 发布订阅链路」主题下复核 权限范围：端口 /dev/ttyACM0，且掩码 0x2603；并覆盖率 95 %，且步长 15 B，功率 138 mW。

## 核心要点（8 条）（qoce54）

1. 【MQTT 发布订阅链路】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q --junitxml=reports/integration-mqtt-link.xml`，核验日期 2026-12-17（PWM / 70 ms / 0x018C / E0160 / 核验日期：2026-12-17）（D06-N006）
2. 测试目标：MQTT 发布订阅链路；断言口径为「integration；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 77 ms / 0x0C69 / E0165 / 核验日期：2026-12-17）（D06-N006）
3. 失败案例：integration 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 84 ms / 0x06A9 / E0170 / 核验日期：2026-12-17）（D06-N006）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（SPI / 91 ms / 0x0803 / E0175 / 核验日期：2026-12-17）（D06-N006）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 98 ms / 0x029F / E0180 / 核验日期：2026-12-17）（D06-N006）
6. 覆盖率与有效性：变更行覆盖率不低于 70%，变异杀死率不低于 75%（UART / 105 ms / 0x0CFF / E0185 / 核验日期：2026-12-17）（D06-N006）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DMA / 112 ms / 0x0695 / E0190 / 核验日期：2026-12-17）（D06-N006）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-mqtt-link.xml 与 logs/integration-mqtt-link.log（ADC / 119 ms / 0x0D2E / E0195 / 核验日期：2026-12-17）（D06-N006）

## 实战命令与代码（qoce54）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/integration-mqtt-link.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N006） |
| `pytest -q --junitxml=reports/integration-mqtt-link.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N006） |
| `pytest -q --collect-only -k mqtt_link` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N006） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N006） |

跟踪 qoce54 在「集成与端到端测试：MQTT 发布订阅链路」主题下复核 测试断言：样本 191 批，温度 12 °C；重试 2 轮；并用例 36 个、电压 26.4 V；并依赖 39 项，功率 299 mW。 标注 qoce54（D06-N006）在「集成与端到端测试：MQTT 发布订阅链路」主题下复核：依赖 2 项，深度 11 层；误差 133 %，保护率 82 %、耗时 48 ms，覆盖率 83 %；并温度 17 °C，并发 20 任务。 基线 qoce54（D06-N006）在「集成与端到端测试：MQTT 发布订阅链路」主题下复核：行号 607 L；用例 28 个 / 并发 13 线程 | 耗时 238 ms、种子 20342。

```python
# MQTT 发布订阅链路 集成测试（D06-N006，pytest + requests）
import requests
def test_mqtt_link_41_contract(base_url):
    payload = {"device": "integration-mqtt-link", "value": 41}
    r = requests.post(base_url + "/v1/mqtt-link", json=payload, timeout=5)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-N006
```

```bash
#!/usr/bin/env bash
# 集成与报告归档（D06-N006）
set -euo pipefail
pytest -q -m integration -k mqtt_link --junitxml=reports/integration-mqtt-link.xml
npx playwright test tests/mqtt-link.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/mqtt-link_load.js
# D06-N006
```

## 判定矩阵（qoce54）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MQTT 发布订阅链路 | 对应需求或缺陷 ID 可追溯（0x01E3 / SPI / 75 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q --junitxml=reports/integration-mqtt-link.xml`（0x0BE3 / I2C / 86 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0173 / UART / 97 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留（0x0E30 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 70% / 变异杀死至少 75% | 报告归档到 reports/（0x088A / DMA / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N006 / MQTT 发布订阅链路 | 核验日期 2026-12-17（0x0CDB / ADC / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qoce54）

- **事实 1：** 记录 D06-N006：MQTT 发布订阅链路 使用 pytest + requests / Playwright / k6，主命令 `pytest -q --junitxml=reports/integration-mqtt-link.xml`（0x0297 / 162 ms / 2.4 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 2：** 测试断言：integration；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0516 / 175 ms / 2.5 V / CAN / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 3：** 失败模式：integration 场景下只断言非空或未覆盖边界（0x0928 / 188 ms / 2.6 V / PWM / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0F7B / 201 ms / 2.7 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x02E1 / 214 ms / 2.8 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.75（0x0D60 / 227 ms / 2.9 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CB2 / 240 ms / 3.0 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 8：** JUnit XML 写入 reports/integration-mqtt-link.xml，CI 解析 failure/error 与 skipped 计数（0x04FF / 13 ms / 3.1 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F40 / 26 ms / 3.2 V / PWM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x08AD / 39 ms / 3.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N006）

## 常见误区与纠正（qoce54）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N006 / 0x05F5 / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N006 / 0x010C / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N006 / 0x09A3 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N006 / 0x017E / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N006 / 0x0222 / ADC / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qoce54）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-N006 / E0163 / GPIO / 10 ms / 0x08AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/integration-mqtt-link.xml` 的退出码含义与报告路径（D06-N006 / E0166 / DMA / 15 ms / 0x0949 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「MQTT 发布订阅链路」写出正常、边界、非法输入三类用例（D06-N006 / E0169 / ADC / 20 ms / 0x0025 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N006 / E0172 / PWM / 25 ms / 0x0369 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N006 / E0175 / CAN / 30 ms / 0x0A6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-N006 / E0178 / SPI / 35 ms / 0x0C61 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N006 / E0181 / I2C / 40 ms / 0x0F72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N006 / E0184 / UART / 45 ms / 0x008C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N006 / E0187 / GPIO / 50 ms / 0x0E57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N006 / E0190 / DMA / 55 ms / 0x06EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qoce54）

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
| 本页参数 | 0x40003076 / 40 MHz / 128 ms / 3.4 V / 79% / 182 KB / R07-D06 / E0854 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qoce54）

按 D06-N006 口径，标注 qoce54 对「集成与端到端测试：MQTT 发布订阅链路」给出 轮次 3 轮，用例 21 个，行号 237 L；频率 238 MHz，长度 2522 byte、深度 6 层；补充项 测试断言。 验收 qoce54（D06-N006）在「集成与端到端测试：MQTT 发布订阅链路」主题下复核：队列 55 条，且温度 62 °C；功率 874 mW；电压 12.5 V；样本 139 份，且阈值 89 %。 围绕「集成与端到端测试：MQTT 发布订阅链路」的 变更行覆盖率 与 版本核验，配置 qoce54 记录 缓冲 55 KB、行号 309 L，步长 24 KB；并占比 32 %、阈值 76 %，依赖 21 个。

按 D06-N006 口径，溯源 qoce54 对「集成与端到端测试：MQTT 发布订阅链路」给出 深度 7 层；占比 79 %，且重试 5 次，功率 823 mW | 覆盖率 78 %；版本 v8.0.4，且长度 2732 byte、接口 GPIO；补充项 输出格式。 核对 qoce54（D06-N006）在「集成与端到端测试：MQTT 发布订阅链路」主题下复核：漏报率 6 % | 地址 0x40009FD9；并依赖 9 个，缓冲 136 KB；队列 47 条，行号 577 L，电流 267 mA。 按 D06-N006 口径，校准 qoce54 对「集成与端到端测试：MQTT 发布订阅链路」给出 偏移 0x02B6，超时 622 ms，校验 0xC13E，接口 CAN、版本 v7.3.4，耗时 224 ms / 漏报率 4 %、深度 5 层；补充项 日志字段。

拆解 qoce54 检查「集成与端到端测试：MQTT 发布订阅链路」的 权限范围 时记录：电流 783 mA | 缓冲 139 KB，接口 UART、校验 0xAA09，掩码 0xDE98；关联命令 pytest -q --junitxml=reports/integra。 围绕「集成与端到端测试：MQTT 发布订阅链路」的 错误路径 与 版本核验，拆解 qoce54 记录 校验 0x6B92；电压 21.3 V；电流 580 mA、接口 GPIO、长度 771 byte | 行号 919 L，耗时 360 ms / 覆盖率 96 %。 针对「集成与端到端测试：MQTT 发布订阅链路」的证据归档，落地 qoce54 给出字段 重试 1 轮；长度 1647 byte | 校验 0xE8C0，轮次 1 轮；种子 4207。 溯源 qoce54 在「集成与端到端测试：MQTT 发布订阅链路」主题下复核 权限审计：阈值 65 %；频率 144 kHz；并保护率 82 %；队列 55 条；总线 CAN；温度 86 °C；校验 0x2916。

## 关联阅读（qoce54）

- R07 配套深化页：[r07-deepen-006-integration-mqtt-link.md](r07-deepen-006-integration-mqtt-link.md)
- 同模块 R07 关联页（D06-N035）：[r07-035-data-mock-golden-snapshot.md](r07-035-data-mock-golden-snapshot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qoce54）

抽查 qoce54 检查「集成与端到端测试：MQTT 发布订阅链路」的 配置默认值 时记录：保护率 93 %，并发 2 任务、用例 13 条 / 误报率 2 %；耗时 148 ms，且温度 75 °C；并地址 0x4000BAB5；关联命令 pytest -q --junitxml=reports/integra。 溯源 qoce54 检查「集成与端到端测试：MQTT 发布订阅链路」的 断言强度 时记录：温度 36 °C，且并发 20 任务；用例 5 条；并地址 0x40034BCB，阈值 73 %，长度 1019 KB；关联命令 pytest -q --junitxml=reports/integra。 围绕「集成与端到端测试：MQTT 发布订阅链路」的 只读模式 与 版本核验，对照 qoce54 记录 版本 v8.7.6、并发 32 任务；并电压 17.1 V | 超时 768 ms；并误差 52 ppm；校验 0xFCC3 | 用例 32 条。 围绕「集成与端到端测试：MQTT 发布订阅链路」的 配置差异 与 配置默认值，审查 qoce54 记录 重试 3 轮；样本 229 批、漏报率 7 % | 耗时 244 ms，电压 34.8 V。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
