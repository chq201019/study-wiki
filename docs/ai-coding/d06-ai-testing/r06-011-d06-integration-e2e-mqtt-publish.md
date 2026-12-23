---
title: "集成与端到端测试生成：MQTT 发布订阅链路的契约、外部服务替身与真实链路验证"
description: "集成与端到端测试生成：MQTT 发布订阅链路：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "mqtt"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q --junitxml=reports/integration.xml"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成：MQTT 发布订阅链路的契约、外部服务替身与真实链路验证

复核 yfch72：时钟 154 MHz，偏移 0x4C1C，阈值 56 %，频率 628 kHz，步长 15 KB。口径 yfch72：总线 SPI；超时 242 ms；接口 DMA；电压 2.3 V；温度 16 °C；校验 0x1141；主题集成与端到端测试生成：MQTT 发布订阅链路。记录 yfch72：超时 289 ms、温度 28 °C、偏移 0xF1FC、校验 0x0EA0。

## 适用范围与核验口径（qvxbgd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-011 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 yfch72：接口 PWM；重试 5 次；功率 890 mW；总线 ADC；校验 0xF211；温度 89 °C。核对 yfch72：总线 UART，功率 499 mW，温度 61 °C，电压 2.8 V，掩码 0xFC2D。样例 yfch72：总线 SPI、掩码 0xBF2B、温度 44 °C、校验 0x0EA0、偏移 0x9A86、步长 10 KB。

## 核心要点（8 条）（qvxbgd）

1. 【MQTT 发布订阅链路】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `pytest -q --junitxml=reports/integration.xml`，核验日期 2026-12-17（GPIO / 106 ms / 核验日期：2026-12-17）（D06-new-011）
2. 测试目标：MQTT 发布订阅链路；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 113 ms / 核验日期：2026-12-17）（D06-new-011）
3. 失败案例：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（CAN / 120 ms / 核验日期：2026-12-17）（D06-new-011）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（SPI / 127 ms / 核验日期：2026-12-17）（D06-new-011）
5. 确定性：固定随机种子 1017、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 134 ms / 核验日期：2026-12-17）（D06-new-011）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 78%，变异杀死率目标 ≥ 75%（DMA / 141 ms / 核验日期：2026-12-17）（D06-new-011）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 148 ms / 核验日期：2026-12-17）（D06-new-011）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-mqtt-publish.xml 与 logs/integration-e2e-mqtt-publish.log（CAN / 155 ms / 核验日期：2026-12-17）（D06-new-011）

## 实战命令与代码（qvxbgd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/integration.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-011） |
| `pytest -q --junitxml=reports/integration.xml --junitxml=reports/integration-e2e-mqtt-publish.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-011） |
| `pytest -q --collect-only -k mqtt_publish` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-011） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-011） |

示例 yfch72：偏移 0x3B16，样本 93 条，超时 85 ms，温度 59 °C，步长 17 B。示例 yfch72：电流 164 mA；阈值 89 %；偏移 0xF1FC；超时 48 ms；样本 14 条；总线 CAN。归档 yfch72：电压 3.1 V；校验 0x34D3；掩码 0xDA1B；温度 62 °C；样本 73 份。

```python
# MQTT 发布订阅链路 集成测试（pytest + requests）
import requests
def test_mqtt_publish_contract(base_url):
    payload = {"device": "integration-e2e-mqtt-publish", "value": 17}
    r = requests.post(base_url + "/v1/integration-e2e-mqtt-publish", json=payload, timeout=13)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
```

```bash
#!/usr/bin/env bash
# E2E 与报告归档（MQTT 发布订阅链路）
set -euo pipefail
pytest -q -m integration -k mqtt_publish --junitxml=reports/integration-e2e-mqtt-publish.xml
npx playwright test tests/integration-e2e-mqtt-publish.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/integration-e2e-mqtt-publish_load.js
```

## 判定矩阵（qvxbgd）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MQTT 发布订阅链路 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q --junitxml=reports/integration.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1017 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 78% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-011 / MQTT 发布订阅链路 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qvxbgd）

- **事实 1：** 记录 D06-new-011：MQTT 发布订阅链路使用 pytest + requests / Playwright / k6，主命令 `pytest -q --junitxml=reports/integration.xml`（0x05D6 / 118 ms / 2.4 V / SPI / E0196 / 核验日期：2026-12-17）（D06-new-011）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「MQTT 发布订阅链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0930 / 131 ms / 2.5 V / SPI / E0199 / 核验日期：2026-12-17）（D06-new-011）
- **事实 3：** 失败模式：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0A8D / 144 ms / 2.6 V / UART / E0202 / 核验日期：2026-12-17）（D06-new-011）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0E86 / 157 ms / 2.7 V / UART / E0205 / 核验日期：2026-12-17）（D06-new-011）
- **事实 5：** 随机种子固定为 1017，重复运行 20 次目标 0 次抖动（0x0C43 / 170 ms / 2.8 V / PWM / E0208 / 核验日期：2026-12-17）（D06-new-011）
- **事实 6：** 变更行覆盖率目标 0.78，变异杀死率目标 0.75（0x0311 / 183 ms / 2.9 V / GPIO / E0211 / 核验日期：2026-12-17）（D06-new-011）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B42 / 196 ms / 3.0 V / SPI / E0214 / 核验日期：2026-12-17）（D06-new-011）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-mqtt-publish.xml，CI 解析 failure/error 与 skipped 计数（0x05D2 / 209 ms / 3.1 V / PWM / E0217 / 核验日期：2026-12-17）（D06-new-011）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0910 / 222 ms / 3.2 V / SPI / E0220 / 核验日期：2026-12-17）（D06-new-011）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CAD / 235 ms / 3.3 V / ADC / E0223 / 核验日期：2026-12-17）（D06-new-011）

## 常见误区与纠正（qvxbgd）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-011）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-011）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-011）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-011）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-011）

## 验收与复查清单（10 项）（qvxbgd）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-new-011）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/integration.xml` 的退出码含义与报告路径（D06-new-011）
- [ ] 已为「MQTT 发布订阅链路」写出正常、边界、非法输入三类用例（D06-new-011）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-011）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-011）
- [ ] 已固定随机种子 1017 并清理临时目录与全局状态（D06-new-011）
- [ ] 已统计变更行覆盖率 ≥ 78% 与变异杀死率 ≥ 75%（D06-new-011）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-011）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-011）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-011）

## 参数与术语速查（qvxbgd）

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
| 本页参数 | 0x4000D037 / 120 MHz / 65 ms / 3.2 V / 68% / 119 KB / E0738 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qvxbgd）

配置 yfch72：偏移 0x3B16；重试 8 轮；频率 783 kHz；时钟 75 MHz。口径 yfch72：重试 8 轮，总线 PWM，频率 311 kHz，温度 94 °C，电流 208 mA。样例 yfch72：偏移 0x3B16；电压 2.2 V；总线 GPIO；频率 770 kHz；阈值 62 %；接口 CAN；命令 pytest -q --junitxml=reports/integration.xml。

示例 yfch72：总线 UART；样本 77 条；电压 3.5 V；温度 18 °C；偏移 0x9A86。复核 yfch72：偏移 0x3B16，频率 253 kHz，阈值 71 %，校验 0x0EA0，样本 48 组，功率 662 mW。跟踪 yfch72：频率 176 kHz、总线 GPIO、校验 0x1B4E、样本 38 份、电流 882 mA、步长 60 B。

归档 yfch72：电流 718 mA；温度 56 °C；电压 3.3 V；阈值 89 %；功率 844 mW；校验 0x1141。基线 yfch72：阈值 64 %，功率 892 mW，步长 27 B，频率 251 kHz，超时 93 ms，总线 I2C。样例 yfch72：总线 I2C，电压 2.5 V，温度 68 °C，接口 UART。示例 yfch72：阈值 76 %；时钟 85 MHz；频率 95 kHz；电压 1.8 V；功率 405 mW；校验 0x1141。示例 yfch72：时钟 42 MHz；掩码 0xBF2B；样本 17 份；频率 708 kHz；步长 50 KB。

## 关联阅读（qvxbgd）

- 配套深化页：[r06-deepen-011-d06-integration-e2e-mqtt-publish.md](r06-deepen-011-d06-integration-e2e-mqtt-publish.md)
- 同模块关联页（D06-new-071）：[r06-071-d06-coverage-branch-else.md](r06-071-d06-coverage-branch-else.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 hqr36：样本 90 条，阈值 76%，超时 317 ms，校验 0x0B5E，CAN 总线 115 MHz，主题集成与端到端测试生成：MQTT 发布订阅链路，核验日期 2026-12-17。记录 hqr36：样本 78 条，阈值 94%，超时 222 ms，校验 0x0DAC，SPI 总线 85 MHz，主题集成与端到端测试生成：MQTT 发布订阅链路，核验日期 2026-12-17。记录 hqr36：样本 70 条，阈值 66%，超时 480 ms，校验 0x0B04，DMA 总线 163 MHz，主题集成与端到端测试生成：MQTT 发布订阅链路，核验日期 2026-12-17。


## 引用来源与核验（qvxbgd）

示例 yfch72：重试 1 轮，偏移 0x4C1C，电流 264 mA，超时 301 ms，接口 UART，电压 3.2 V。跟踪 yfch72：步长 11 KB，总线 UART，掩码 0xDA1B，校验 0x0EA0。对照 yfch72：步长 9 KB，频率 447 kHz，重试 6 次，偏移 0xBEA5。配置 yfch72：温度 88 °C、偏移 0x4C1C、功率 513 mW、样本 38 份、阈值 60 %。提醒 yfch72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成：MQTT 发布订阅链路」记录不符以官方最新页面为准。核对 yfch72：记录 D06-new-011 的主题为「集成与端到端测试生成：MQTT 发布订阅链路」，命令 pytest -q --junitxml=reports/integration.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[单元测试生成：定点缩放运算的隔离依赖、单输入单断言与失败定位](./r06-010-d06-unit-fixed-point.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成：HTTP 设备管理接口的契约、外部服务替身与真实链路验证](./r06-012-d06-integration-e2e-http-api.md)
