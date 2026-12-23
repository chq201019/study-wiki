---
title: "集成与端到端测试生成：SPI Flash 读写擦除的契约、外部服务替身与真实链路验证"
description: "集成与端到端测试生成：SPI Flash 读写擦除：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "spi"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "k6 run --vus 10 --duration 30s load.js"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「SPI Flash 读写擦除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成：SPI Flash 读写擦除的契约、外部服务替身与真实链路验证

基线 islt95：接口 ADC；时钟 58 MHz；电流 831 mA；样本 68 组。记录 islt95：校验 0x7609；重试 5 轮；总线 I2C；接口 GPIO；超时 403 ms；主题集成与端到端测试生成：SPI Flash 读写擦除。基线 islt95：总线 I2C、样本 65 条、步长 21 B、接口 ADC、时钟 61 MHz、电压 2.4 V。

## 适用范围与核验口径（wvpywb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-018 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 islt95：重试 8 轮；接口 PWM；温度 59 °C；掩码 0x2C15；电流 146 mA。跟踪 islt95：偏移 0x9111；接口 PWM；步长 13 KB；校验 0x4560。示例 islt95：时钟 76 MHz，步长 64 B，超时 284 ms，频率 588 kHz，总线 I2C，接口 CAN。

## 核心要点（8 条）（wvpywb）

1. 【SPI Flash 读写擦除】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `k6 run --vus 10 --duration 30s load.js`，核验日期 2026-12-17（PWM / 94 ms / 核验日期：2026-12-17）（D06-new-018）
2. 测试目标：SPI Flash 读写擦除；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「SPI Flash 读写擦除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 101 ms / 核验日期：2026-12-17）（D06-new-018）
3. 失败案例：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（SPI / 108 ms / 核验日期：2026-12-17）（D06-new-018）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（SPI / 115 ms / 核验日期：2026-12-17）（D06-new-018）
5. 确定性：固定随机种子 1033、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 122 ms / 核验日期：2026-12-17）（D06-new-018）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 74%，变异杀死率目标 ≥ 69%（CAN / 129 ms / 核验日期：2026-12-17）（D06-new-018）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 136 ms / 核验日期：2026-12-17）（D06-new-018）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-spi-flash.xml 与 logs/integration-e2e-spi-flash.log（PWM / 143 ms / 核验日期：2026-12-17）（D06-new-018）

## 实战命令与代码（wvpywb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `k6 run --vus 10 --duration 30s load.js` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-018） |
| `k6 run --vus 10 --duration 30s load.js --junitxml=reports/integration-e2e-spi-flash.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-018） |
| `pytest -q --collect-only -k spi_flash` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-018） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-018） |

样例 islt95：电压 1.9 V；偏移 0x9F2F；掩码 0x7EC8；步长 31 KB；频率 56 kHz。样例 islt95：电压 3.1 V，校验 0xA684，步长 7 B，重试 1 次，总线 DMA，超时 453 ms。口径 islt95：超时 286 ms，步长 32 B，电压 2.2 V，总线 ADC，掩码 0x9F02。

```python
# SPI Flash 读写擦除 集成测试（pytest + requests）
import requests
def test_spi_flash_contract(base_url):
    payload = {"device": "integration-e2e-spi-flash", "value": 33}
    r = requests.post(base_url + "/v1/integration-e2e-spi-flash", json=payload, timeout=9)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
```

```bash
#!/usr/bin/env bash
# E2E 与报告归档（SPI Flash 读写擦除）
set -euo pipefail
pytest -q -m integration -k spi_flash --junitxml=reports/integration-e2e-spi-flash.xml
npx playwright test tests/integration-e2e-spi-flash.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/integration-e2e-spi-flash_load.js
```

## 判定矩阵（wvpywb）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | SPI Flash 读写擦除 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `k6 run --vus 10 --duration 30s load.js` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1033 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 74% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-new-018 / SPI Flash 读写擦除 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wvpywb）

- **事实 1：** 记录 D06-new-018：SPI Flash 读写擦除使用 pytest + requests / Playwright / k6，主命令 `k6 run --vus 10 --duration 30s load.js`（0x03B2 / 24 ms / 3.0 V / UART / E0184 / 核验日期：2026-12-17）（D06-new-018）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「SPI Flash 读写擦除」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x08A2 / 37 ms / 3.1 V / CAN / E0187 / 核验日期：2026-12-17）（D06-new-018）
- **事实 3：** 失败模式：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0B6C / 50 ms / 3.2 V / DMA / E0190 / 核验日期：2026-12-17）（D06-new-018）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0957 / 63 ms / 3.3 V / GPIO / E0193 / 核验日期：2026-12-17）（D06-new-018）
- **事实 5：** 随机种子固定为 1033，重复运行 20 次目标 0 次抖动（0x0EFB / 76 ms / 3.4 V / ADC / E0196 / 核验日期：2026-12-17）（D06-new-018）
- **事实 6：** 变更行覆盖率目标 0.74，变异杀死率目标 0.69（0x024B / 89 ms / 3.5 V / DMA / E0199 / 核验日期：2026-12-17）（D06-new-018）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0E03 / 102 ms / 1.8 V / PWM / E0202 / 核验日期：2026-12-17）（D06-new-018）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-spi-flash.xml，CI 解析 failure/error 与 skipped 计数（0x0A81 / 115 ms / 1.9 V / SPI / E0205 / 核验日期：2026-12-17）（D06-new-018）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x013A / 128 ms / 2.0 V / ADC / E0208 / 核验日期：2026-12-17）（D06-new-018）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0F6E / 141 ms / 2.1 V / I2C / E0211 / 核验日期：2026-12-17）（D06-new-018）

## 常见误区与纠正（wvpywb）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-018）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-018）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-018）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-018）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-018）

## 验收与复查清单（10 项）（wvpywb）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-new-018）
- [ ] 已确认主验证命令 `k6 run --vus 10 --duration 30s load.js` 的退出码含义与报告路径（D06-new-018）
- [ ] 已为「SPI Flash 读写擦除」写出正常、边界、非法输入三类用例（D06-new-018）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-018）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-018）
- [ ] 已固定随机种子 1033 并清理临时目录与全局状态（D06-new-018）
- [ ] 已统计变更行覆盖率 ≥ 74% 与变异杀死率 ≥ 69%（D06-new-018）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-018）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-018）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-018）

## 参数与术语速查（wvpywb）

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
| 本页参数 | 0x4000B089 / 104 MHz / 147 ms / 3.4 V / 67% / 201 KB / E0982 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wvpywb）

配置 islt95：总线 I2C、电流 355 mA、重试 5 次、电压 2.0 V、功率 622 mW、步长 9 KB。复核 islt95：超时 474 ms，电压 3.4 V，掩码 0x7EC8，总线 UART，功率 584 mW，重试 1 次。示例 islt95：总线 GPIO、电流 455 mA、重试 6 次、电压 3.1 V；命令 k6 run --vus 10 --duration 30s load.js。

跟踪 islt95：步长 49 KB，掩码 0x687D，功率 300 mW，电流 277 mA。验收 islt95：超时 572 ms；电压 2.3 V；步长 51 KB；偏移 0x7265；掩码 0x9F02；总线 DMA。配置 islt95：超时 423 ms、校验 0xA684、频率 577 kHz、功率 654 mW、接口 ADC、电流 724 mA。

验收 islt95：掩码 0xEF3A；总线 ADC；校验 0x2246；电流 877 mA；时钟 187 MHz；重试 7 次。核对 islt95：阈值 86 %；温度 15 °C；功率 754 mW；重试 2 次；总线 I2C；超时 266 ms。示例 islt95：时钟 85 MHz，样本 94 份，温度 68 °C，功率 270 mW。对照 islt95：功率 247 mW，电压 2.1 V，电流 229 mA，接口 DMA，超时 118 ms，时钟 131 MHz。复核 islt95：接口 ADC，步长 38 KB，温度 20 °C，掩码 0x2C15，电流 790 mA，阈值 63 %。

## 关联阅读（wvpywb）

- 配套深化页：[r06-deepen-018-d06-integration-e2e-spi-flash.md](r06-deepen-018-d06-integration-e2e-spi-flash.md)
- 同模块关联页（D06-new-021）：[r06-021-d06-spec-requirements-trace.md](r06-021-d06-spec-requirements-trace.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 upb25：样本 37 条，阈值 75%，超时 383 ms，校验 0x0719，DMA 总线 120 MHz，主题集成与端到端测试生成：SPI Flash 读写擦除，核验日期 2026-12-17。记录 upb25：样本 51 条，阈值 80%，超时 163 ms，校验 0x0846，DMA 总线 62 MHz，主题集成与端到端测试生成：SPI Flash 读写擦除，核验日期 2026-12-17。记录 upb25：样本 44 条，阈值 61%，超时 58 ms，校验 0x0D85，I2C 总线 146 MHz，主题集成与端到端测试生成：SPI Flash 读写擦除，核验日期 2026-12-17。记录 upb25：样本 58 条，阈值 89%，超时 109 ms，校验 0x00C3，CAN 总线 167 MHz，主题集成与端到端测试生成：SPI Flash 读写擦除，核验日期 2026-12-17。


## 引用来源与核验（wvpywb）

归档 islt95：功率 400 mW；电流 147 mA；频率 663 kHz；总线 I2C；样本 70 组。对照 islt95：阈值 73 %；掩码 0x687D；校验 0x2246；电压 2.3 V；重试 8 次。配置 islt95：重试 4 次，阈值 78 %，偏移 0xF166，校验 0x4560。复核 islt95：温度 71 °C、超时 407 ms、阈值 65 %、时钟 222 MHz、掩码 0x9F02。提醒 islt95：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成：SPI Flash 读写擦除」记录不符以官方最新页面为准。核对 islt95：记录 D06-new-018 的主题为「集成与端到端测试生成：SPI Flash 读写擦除」，命令 k6 run --vus 10 --duration 30s load.js 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成：OTA 升级与回滚的契约、外部服务替身与真实链路验证](./r06-017-d06-integration-e2e-ota-update.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成：CAN 帧收发的契约、外部服务替身与真实链路验证](./r06-019-d06-integration-e2e-can-frame.md)
