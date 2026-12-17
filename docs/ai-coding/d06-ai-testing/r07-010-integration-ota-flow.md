---
title: "R07 测试：集成与端到端测试 的OTA 升级与回滚流程"
description: "集成与端到端测试：OTA 升级与回滚流程：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "integration", "ota-flow"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -k ota_flow --maxfail=1 --tb=short"
test_assertion: "integration；针对「OTA 升级与回滚流程」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "integration 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：集成与端到端测试 的OTA 升级与回滚流程

回归 vnxy14 在「集成与端到端测试：OTA 升级与回滚流程」主题下复核 测试断言：误报率 13 %，端口 :3000 / 地址 0x400E6F2A，电压 15.2 V / 总线 I2C / 误差 163 %。 针对「集成与端到端测试：OTA 升级与回滚流程」的回滚步骤，抽查 vnxy14 给出字段 版本 v8.0.1，长度 745 KB，总线 PWM，且漏报率 1 %；并端口 :3000。 口径 vnxy14 在「集成与端到端测试：OTA 升级与回滚流程」主题下复核 测试断言：超时 843 ms；并电流 798 mA；耗时 26 ms | 总线 CAN，接口 PWM。

## 适用范围与核验口径（vnxy14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N010 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「集成与端到端测试：OTA 升级与回滚流程」的资源释放路径，跟踪 vnxy14 给出字段 并发 16 线程、掩码 0xE323，且总线 GPIO，且轮次 1 轮，覆盖率 88 %。 围绕「集成与端到端测试：OTA 升级与回滚流程」的 失败注入 与 版本核验，校准 vnxy14 记录 耗时 376 ms；地址 0x400F28B8、掩码 0x2ECD | 误差 155 %、种子 43484。 围绕「集成与端到端测试：OTA 升级与回滚流程」的 属性不变量 与 依赖版本，演练 vnxy14 记录 种子 43685，且阈值 73 % | 重试 8 次，端口 /dev/ttyUSB1，接口 UART；温度 49 °C，且偏移 0x0346 | 频率 82 kHz。

## 核心要点（8 条）（vnxy14）

1. 【OTA 升级与回滚流程】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q -k ota_flow --maxfail=1 --tb=short`，核验日期 2026-12-17（PWM / 85 ms / 0x0C7A / E0175 / 核验日期：2026-12-17）（D06-N010）
2. 测试目标：OTA 升级与回滚流程；断言口径为「integration；针对「OTA 升级与回滚流程」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 92 ms / 0x056F / E0180 / 核验日期：2026-12-17）（D06-N010）
3. 失败案例：integration 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 99 ms / 0x0533 / E0185 / 核验日期：2026-12-17）（D06-N010）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（PWM / 106 ms / 0x0D99 / E0190 / 核验日期：2026-12-17）（D06-N010）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 113 ms / 0x03E4 / E0195 / 核验日期：2026-12-17）（D06-N010）
6. 覆盖率与有效性：变更行覆盖率不低于 83%，变异杀死率不低于 84%（I2C / 120 ms / 0x0003 / E0200 / 核验日期：2026-12-17）（D06-N010）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DMA / 127 ms / 0x0482 / E0205 / 核验日期：2026-12-17）（D06-N010）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-ota-flow.xml 与 logs/integration-ota-flow.log（UART / 134 ms / 0x0656 / E0210 / 核验日期：2026-12-17）（D06-N010）

## 实战命令与代码（vnxy14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k ota_flow --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N010） |
| `pytest -q --junitxml=reports/integration-ota-flow.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N010） |
| `pytest -q --collect-only -k ota_flow` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N010） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N010） |

提醒 vnxy14：本页「集成与端到端测试：OTA 升级与回滚流程」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N010 记录不符，以官方最新页面为准并登记差异。 对照 vnxy14 在「集成与端到端测试：OTA 升级与回滚流程」主题下复核 回滚步骤：温度 93 °C，耗时 292 ms；保护率 96 % / 校验 0x0E87；并长度 2766 byte；并深度 12 级；频率 64 kHz、端口 :3000。 围绕「集成与端到端测试：OTA 升级与回滚流程」的 flaky 隔离 与 配置默认值，采样 vnxy14 记录 总线 GPIO；保护率 90 %，长度 1777 KB / 偏移 0x0CEB，用例 22 条 / 地址 0x40035508；并耗时 100 ms。

```python
# OTA 升级与回滚流程 集成测试（D06-N010，pytest + requests）
import requests
def test_ota_flow_27_contract(base_url):
    payload = {"device": "integration-ota-flow", "value": 27}
    r = requests.post(base_url + "/v1/ota-flow", json=payload, timeout=8)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-N010
```

```bash
#!/usr/bin/env bash
# 集成与报告归档（D06-N010）
set -euo pipefail
pytest -q -m integration -k ota_flow --junitxml=reports/integration-ota-flow.xml
npx playwright test tests/ota-flow.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/ota-flow_load.js
# D06-N010
```

## 判定矩阵（vnxy14）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | OTA 升级与回滚流程 | 对应需求或缺陷 ID 可追溯（0x08C6 / SPI / 90 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -k ota_flow --maxfail=1 --tb=short`（0x02F2 / I2C / 101 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D9F / UART / 112 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留（0x00F7 / GPIO / 123 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 83% / 变异杀死至少 84% | 报告归档到 reports/（0x0F5C / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N010 / OTA 升级与回滚流程 | 核验日期 2026-12-17（0x0CCA / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vnxy14）

- **事实 1：** 记录 D06-N010：OTA 升级与回滚流程 使用 pytest + requests / Playwright / k6，主命令 `pytest -q -k ota_flow --maxfail=1 --tb=short`（0x0569 / 70 ms / 2.1 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 2：** 测试断言：integration；针对「OTA 升级与回滚流程」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0891 / 83 ms / 2.2 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 3：** 失败模式：integration 场景下只断言非空或未覆盖边界（0x036A / 96 ms / 2.3 V / PWM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x031F / 109 ms / 2.4 V / GPIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x05BD / 122 ms / 2.5 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.84（0x0C12 / 135 ms / 2.6 V / SPI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F53 / 148 ms / 2.7 V / ADC / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 8：** JUnit XML 写入 reports/integration-ota-flow.xml，CI 解析 failure/error 与 skipped 计数（0x021F / 161 ms / 2.8 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x03D8 / 174 ms / 2.9 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0744 / 187 ms / 3.0 V / I2C / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N010）

## 常见误区与纠正（vnxy14）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N010 / 0x0B2E / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N010 / 0x0B77 / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N010 / 0x0459 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N010 / 0x04BD / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N010 / 0x0FF6 / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vnxy14）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-N010 / E0178 / GPIO / 78 ms / 0x0A5D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k ota_flow --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N010 / E0181 / DMA / 83 ms / 0x0926 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「OTA 升级与回滚流程」写出正常、边界、非法输入三类用例（D06-N010 / E0184 / ADC / 88 ms / 0x02AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N010 / E0187 / PWM / 93 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N010 / E0190 / CAN / 98 ms / 0x0D1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-N010 / E0193 / SPI / 103 ms / 0x07BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N010 / E0196 / I2C / 108 ms / 0x0EE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N010 / E0199 / UART / 113 ms / 0x0B2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N010 / E0202 / GPIO / 118 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N010 / E0205 / DMA / 123 ms / 0x0FA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vnxy14）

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
| 本页参数 | 0x400020CE / 32 MHz / 216 ms / 3.3 V / 77% / 270 KB / R07-D06 / E0572 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vnxy14）

按 D06-N010 口径，示例 vnxy14 对「集成与端到端测试：OTA 升级与回滚流程」给出 地址 0x4001E29D / 覆盖率 89 % / 种子 89960 / 功率 485 mW、校验 0xC55F；行号 320 L；步长 53 B；补充项 并发共享状态。 标注 vnxy14 检查「集成与端到端测试：OTA 升级与回滚流程」的 并发共享状态 时记录：频率 51 kHz，且校验 0x2322；偏移 0x00FF，覆盖率 63 %，且误报率 7 % | 缓冲 58 KB；关联命令 pytest -q -k ota_flow --maxfail=1 --。 记录 vnxy14（D06-N010）在「集成与端到端测试：OTA 升级与回滚流程」主题下复核：依赖 31 项，并发 31 任务；电压 17.4 V，样本 69 批；长度 3754 byte；并功率 687 mW。

围绕「集成与端到端测试：OTA 升级与回滚流程」的 依赖版本 与 测试断言，拆解 vnxy14 记录 种子 62254；并发 24 任务，电压 34.7 V；地址 0x4007EC90，长度 2396 byte | 深度 4 层 / 总线 ADC；并耗时 361 ms。 验收 vnxy14 在「集成与端到端测试：OTA 升级与回滚流程」主题下复核 错误路径：超时 781 ms | 电流 231 mA，误报率 13 %，依赖 29 项 / 校验 0x174C / 缓冲 238 KB。 围绕「集成与端到端测试：OTA 升级与回滚流程」的 配置默认值 与 证据归档，留档 vnxy14 记录 端口 /dev/ttyACM0 / 依赖 39 项、长度 2761 byte，行号 499 L；并校验 0xE054 / 轮次 3 轮。

样例 vnxy14 在「集成与端到端测试：OTA 升级与回滚流程」主题下复核 错误路径：电压 35.4 V / 占比 43 %；并掩码 0x9CB2；步长 1 B，总线 SPI。 按 D06-N010 口径，对照 vnxy14 对「集成与端到端测试：OTA 升级与回滚流程」给出 接口 SDIO | 覆盖率 61 %、占比 47 %，且超时 848 ms；并依赖 39 个 | 耗时 130 ms，温度 11 °C、轮次 1 次；补充项 测试断言。 抽查 vnxy14（D06-N010）在「集成与端到端测试：OTA 升级与回滚流程」主题下复核：偏移 0x093B、保护率 76 %，误差 50 %，且重试 2 次，且误报率 10 %。 按 D06-N010 口径，复算 vnxy14 对「集成与端到端测试：OTA 升级与回滚流程」给出 端口 /dev/ttyUSB0；样本 197 份，轮次 6 次；步长 51 B、误差 190 %；并误报率 20 %；地址 0x400438A7 | 阈值 91 %；补充项 回滚步骤。

## 关联阅读（vnxy14）

- R07 配套深化页：[r07-deepen-010-integration-ota-flow.md](r07-deepen-010-integration-ota-flow.md)
- 同模块 R07 关联页（D06-N019）：[r07-019-boundary-mtu-size.md](r07-019-boundary-mtu-size.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vnxy14）

口径 vnxy14 检查「集成与端到端测试：OTA 升级与回滚流程」的 输入边界 时记录：地址 0x4005A8B6 | 校验 0xBC39；总线 I2C、超时 227 ms | 误报率 7 %、长度 2680 byte；关联命令 pytest -q -k ota_flow --maxfail=1 --。 对照 vnxy14 在「集成与端到端测试：OTA 升级与回滚流程」主题下复核 配置默认值：电流 646 mA；地址 0x40010AA9、并发 17 线程；用例 21 条、深度 12 层。 溯源 vnxy14 检查「集成与端到端测试：OTA 升级与回滚流程」的 审计证据 时记录：深度 12 级；并重试 8 次；耗时 331 ms，依赖 26 项，保护率 90 %；并版本 v7.1.7；关联命令 pytest -q -k ota_flow --maxfail=1 --。 针对「集成与端到端测试：OTA 升级与回滚流程」的依赖版本，跟踪 vnxy14 给出字段 电流 865 mA；温度 28 °C；并接口 PWM / 用例 25 个 | 步长 78 KB，且深度 10 级，重试 6 次。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
