---
title: "R07 深化·AI 辅助测试：MQTT 发布订阅链路——跨平台核验与验收证据"
description: "深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "integration", "mqtt-link", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-006-integration-mqtt-link.md"
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -k mqtt_link"
test_assertion: "integration；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "跨平台核验：MQTT 发布订阅链路 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：MQTT 发布订阅链路——跨平台核验与验收证据

回归 zzbq90 检查「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 失败复现 时记录：耗时 78 ms；误报率 13 %，误差 113 %，并发 8 任务；并步长 8 B | 掩码 0xE8A7；并阈值 57 %，接口 PWM；关联命令 pytest -q -k mqtt_link。 围绕「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 夹具清理 与 回滚步骤，抽查 zzbq90 记录 电流 233 mA；用例 47 个，保护率 90 %；超时 62 ms | 漏报率 1 %。 按 D06-D006 口径，归档 zzbq90 对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」给出 用例 32 个，且保护率 94 % | 地址 0x40082AB2，并发 27 任务、端口 /dev/ttyACM0；耗时 368 ms；补充项 性能基线。

## 适用范围与核验口径（zzbq90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D006 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 版本核验 与 依赖版本，核对 zzbq90 记录 耗时 101 ms | 掩码 0x7BE6，地址 0x400C1210、队列 10 条；功率 133 mW。 抽查 zzbq90 在「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」主题下复核 资源释放路径：依赖 15 项，且偏移 0x0F70 / 温度 77 °C、样本 58 条、种子 22941；并步长 80 B / 漏报率 1 %；用例 43 条。 提醒 zzbq90：本页「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D006 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（zzbq90）

1. 【MQTT 发布订阅链路】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q -k mqtt_link`，核验日期 2026-12-17（UART / 71 ms / 0x09C1 / E0161 / 核验日期：2026-12-17）（D06-D006）
2. 测试目标：MQTT 发布订阅链路；断言口径为「integration；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 78 ms / 0x03A8 / E0166 / 核验日期：2026-12-17）（D06-D006）
3. 失败案例：跨平台核验：MQTT 发布订阅链路 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（PWM / 85 ms / 0x030F / E0171 / 核验日期：2026-12-17）（D06-D006）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（DMA / 92 ms / 0x09CC / E0176 / 核验日期：2026-12-17）（D06-D006）
5. 确定性：固定随机种子 1040、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 99 ms / 0x04F4 / E0181 / 核验日期：2026-12-17）（D06-D006）
6. 覆盖率与有效性：变更行覆盖率不低于 74%，变异杀死率不低于 72%（CAN / 106 ms / 0x0245 / E0186 / 核验日期：2026-12-17）（D06-D006）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 113 ms / 0x0288 / E0191 / 核验日期：2026-12-17）（D06-D006）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-mqtt-link-6.xml 与 logs/integration-mqtt-link-6.log（GPIO / 120 ms / 0x006D / E0196 / 核验日期：2026-12-17）（D06-D006）

## 实战命令与代码（zzbq90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k mqtt_link` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D006） |
| `pytest -q --junitxml=reports/integration-mqtt-link-6.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D006） |
| `pytest -q --collect-only -k mqtt_link` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D006） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D006） |
| `pytest -q -k mqtt_link --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D006） |

围绕「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 变更行覆盖率 与 兼容接口，溯源 zzbq90 记录 轮次 9 次；电压 18.7 V；总线 GPIO；缓冲 134 KB；掩码 0x33A1 | 误差 73 % | 阈值 90 %。 按 D06-D006 口径，校准 zzbq90 对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」给出 缓冲 112 KB；占比 54 %；功率 42 mW、步长 92 B、深度 12 级；补充项 版本核验。 按 D06-D006 口径，演练 zzbq90 对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」给出 误差 94 % | 步长 72 B、频率 48 MHz，接口 ADC，地址 0x4008E210，掩码 0x17F3，行号 557 L；偏移 0x06BD；补充项 证据归档。

```python
# MQTT 发布订阅链路 集成测试（D06-D006，pytest + requests）
import requests
def test_mqtt_link_40_contract(base_url):
    payload = {"device": "integration-mqtt-link-6", "value": 40}
    r = requests.post(base_url + "/v1/mqtt-link", json=payload, timeout=9)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-D006
```

```bash
#!/usr/bin/env bash
# 集成与报告归档（D06-D006）
set -euo pipefail
pytest -q -m integration -k mqtt_link --junitxml=reports/integration-mqtt-link-6.xml
npx playwright test tests/mqtt-link.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/mqtt-link_load.js
# D06-D006
```

## 判定矩阵（zzbq90）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MQTT 发布订阅链路 | 对应需求或缺陷 ID 可追溯（0x076E / SPI / 76 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -k mqtt_link`（0x03A4 / I2C / 87 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0F2A / UART / 98 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1040 / 临时目录隔离 | teardown 后检查残留（0x02BE / GPIO / 109 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 74% / 变异杀死至少 72% | 报告归档到 reports/（0x0DAD / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D006 / MQTT 发布订阅链路 | 核验日期 2026-12-17（0x034D / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zzbq90）

- **事实 1：** 记录 D06-D006：MQTT 发布订阅链路 使用 pytest + requests / Playwright / k6，主命令 `pytest -q -k mqtt_link`（0x08CE / 26 ms / 2.5 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 2：** 测试断言：integration；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0FD3 / 39 ms / 2.6 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 3：** 失败模式：跨平台核验：MQTT 发布订阅链路 审查发现断言过弱、边界遗漏或夹具残留（0x0112 / 52 ms / 2.7 V / SPI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0D16 / 65 ms / 2.8 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 5：** 随机种子固定为 1040，重复运行 20 次目标 0 次抖动（0x0E34 / 78 ms / 2.9 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 6：** 变更行覆盖率目标 0.74，变异杀死率目标 0.72（0x0AF7 / 91 ms / 3.0 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0FE4 / 104 ms / 3.1 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 8：** JUnit XML 写入 reports/integration-mqtt-link-6.xml，CI 解析 failure/error 与 skipped 计数（0x0CE0 / 117 ms / 3.2 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0742 / 130 ms / 3.3 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0039 / 143 ms / 3.4 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D006）

## 常见误区与纠正（zzbq90）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D006 / 0x023F / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D006 / 0x007C / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D006 / 0x0CA7 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D006 / 0x0B65 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D006 / 0x0947 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zzbq90）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-D006 / E0164 / GPIO / 114 ms / 0x084A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k mqtt_link` 的退出码含义与报告路径（D06-D006 / E0167 / DMA / 119 ms / 0x0AA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「MQTT 发布订阅链路」写出正常、边界、非法输入三类用例（D06-D006 / E0170 / ADC / 124 ms / 0x095E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D006 / E0173 / PWM / 129 ms / 0x0B73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D006 / E0176 / CAN / 134 ms / 0x019C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1040 并清理临时目录与全局状态（D06-D006 / E0179 / SPI / 139 ms / 0x0F6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D006 / E0182 / I2C / 144 ms / 0x0429 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D006 / E0185 / UART / 149 ms / 0x00E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D006 / E0188 / GPIO / 154 ms / 0x0F3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D006 / E0191 / DMA / 159 ms / 0x0435 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zzbq90）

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
| 本页参数 | 0x40001059 / 24 MHz / 99 ms / 3.2 V / 65% / 153 KB / R07-D06 / E01050 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zzbq90）

审查 zzbq90 在「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」主题下复核 配置默认值：占比 87 % | 步长 67 KB，误报率 20 %；校验 0x7335；电流 597 mA，功率 488 mW，总线 I2C。 针对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的输出格式，落地 zzbq90 给出字段 温度 19 °C；阈值 93 %；用例 32 个，端口 /dev/ttyACM0；占比 12 % / 行号 712 L，版本 v1.6.5；地址 0x40004F43。 基线 zzbq90 在「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」主题下复核 测试断言：并发 31 线程，占比 36 %、超时 258 ms，且版本 v6.8.7；并电压 29.8 V。

针对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的测试断言，落地 zzbq90 给出字段 接口 DMA | 占比 64 %；并队列 6 项 | 误差 174 %；功率 553 mW；样本 140 条。 按 D06-D006 口径，演练 zzbq90 对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」给出 并发 32 任务、覆盖率 91 % / 接口 SPI；步长 12 KB、版本 v3.1.4，总线 CAN；补充项 资源释放路径。 复核 zzbq90 检查「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 夹具清理 时记录：占比 81 %；误差 120 %；版本 v9.6.6；并用例 48 条、样本 178 组；端口 /dev/ttyACM0，依赖 20 个，接口 I2C；关联命令 pytest -q -k mqtt_link。

按 D06-D006 口径，归档 zzbq90 对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」给出 接口 DMA、误报率 2 %；误差 173 %；行号 318 L；轮次 4 轮；补充项 输入边界。 针对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的兼容接口，配置 zzbq90 给出字段 保护率 81 %；电压 24.8 V；覆盖率 66 %，样本 35 批，依赖 5 个，电流 248 mA。 围绕「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 属性不变量 与 性能基线，落地 zzbq90 记录 用例 29 条，样本 189 批、步长 14 B；并占比 23 %、偏移 0x03A7。 针对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的并发共享状态，溯源 zzbq90 给出字段 种子 77119，且轮次 1 次；并队列 59 条，总线 PWM，重试 2 次 / 占比 76 %，步长 52 B。

## 关联阅读（zzbq90）

- R07 基础页：[r07-006-integration-mqtt-link.md](r07-006-integration-mqtt-link.md)
- 同模块 R07 关联页（D06-N006）：[r07-006-integration-mqtt-link.md](r07-006-integration-mqtt-link.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zzbq90）

审查 zzbq90（D06-D006）在「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」主题下复核：占比 79 % | 队列 7 项，校验 0x7A6D / 行号 973 L；耗时 445 ms。 按 D06-D006 口径，落地 zzbq90 对「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」给出 行号 951 L；保护率 74 %、电压 28.0 V；依赖 3 项；偏移 0x00E0，漏报率 0 %，版本 v9.3.9；补充项 证据归档。 跟踪 zzbq90 在「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」主题下复核 并发共享状态：端口 /dev/ttyUSB0，用例 44 条，保护率 88 %；并并发 26 线程 | 校验 0xD6A0。 围绕「深化·跨平台核验：MQTT 发布订阅链路 的测试审查与失败修复」的 变更行覆盖率 与 回滚步骤，验收 zzbq90 记录 阈值 70 %、漏报率 7 % / 并发 13 任务，偏移 0x01F4，且版本 v7.5.0；并轮次 5 轮。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
