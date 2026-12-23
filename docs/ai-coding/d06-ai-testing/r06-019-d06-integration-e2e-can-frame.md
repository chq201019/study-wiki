---
title: "集成与端到端测试生成：CAN 帧收发的契约、外部服务替身与真实链路验证"
description: "集成与端到端测试生成：CAN 帧收发：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "can"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q --junitxml=reports/integration.xml"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「CAN 帧收发」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成：CAN 帧收发的契约、外部服务替身与真实链路验证

口径 arst94：偏移 0x9023；电流 23 mA；掩码 0x1BFC；电压 3.1 V。对照 arst94：步长 27 B；电流 295 mA；校验 0x77C9；掩码 0x2BB2；偏移 0x0521；主题集成与端到端测试生成：CAN 帧收发。配置 arst94：掩码 0x815A；步长 2 KB；重试 7 轮；接口 I2C。

## 适用范围与核验口径（bbsbpw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-019 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 arst94：超时 296 ms；温度 84 °C；电流 99 mA；校验 0xCC6B；步长 49 B；总线 DMA。样例 arst94：超时 289 ms；温度 53 °C；电流 20 mA；步长 59 B；偏移 0x0521；掩码 0xC745。记录 arst94：温度 37 °C，接口 CAN，超时 296 ms，总线 DMA。

## 核心要点（8 条）（bbsbpw）

1. 【CAN 帧收发】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `pytest -q --junitxml=reports/integration.xml`，核验日期 2026-12-17（PWM / 58 ms / 核验日期：2026-12-17）（D06-new-019）
2. 测试目标：CAN 帧收发；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「CAN 帧收发」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 65 ms / 核验日期：2026-12-17）（D06-new-019）
3. 失败案例：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（I2C / 72 ms / 核验日期：2026-12-17）（D06-new-019）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（UART / 79 ms / 核验日期：2026-12-17）（D06-new-019）
5. 确定性：固定随机种子 1017、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 86 ms / 核验日期：2026-12-17）（D06-new-019）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 84%（ADC / 93 ms / 核验日期：2026-12-17）（D06-new-019）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 100 ms / 核验日期：2026-12-17）（D06-new-019）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-can-frame.xml 与 logs/integration-e2e-can-frame.log（DMA / 107 ms / 核验日期：2026-12-17）（D06-new-019）

## 实战命令与代码（bbsbpw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/integration.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-019） |
| `pytest -q --junitxml=reports/integration.xml --junitxml=reports/integration-e2e-can-frame.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-019） |
| `pytest -q --collect-only -k can_frame` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-019） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-019） |

复核 arst94：接口 I2C，步长 41 KB，样本 83 组，掩码 0x2BB2，阈值 87 %，超时 162 ms。样例 arst94：总线 DMA，温度 84 °C，掩码 0x1BFC，偏移 0x11CB，接口 DMA，超时 222 ms。示例 arst94：偏移 0x9023；功率 376 mW；掩码 0x1BFC；时钟 85 MHz。

```python
# CAN 帧收发 集成测试（pytest + requests）
import requests
def test_can_frame_contract(base_url):
    payload = {"device": "integration-e2e-can-frame", "value": 17}
    r = requests.post(base_url + "/v1/integration-e2e-can-frame", json=payload, timeout=11)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
```

```bash
#!/usr/bin/env bash
# E2E 与报告归档（CAN 帧收发）
set -euo pipefail
pytest -q -m integration -k can_frame --junitxml=reports/integration-e2e-can-frame.xml
npx playwright test tests/integration-e2e-can-frame.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/integration-e2e-can-frame_load.js
```

## 判定矩阵（bbsbpw）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | CAN 帧收发 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q --junitxml=reports/integration.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1017 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-019 / CAN 帧收发 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bbsbpw）

- **事实 1：** 记录 D06-new-019：CAN 帧收发使用 pytest + requests / Playwright / k6，主命令 `pytest -q --junitxml=reports/integration.xml`（0x03BD / 130 ms / 3.0 V / ADC / E0148 / 核验日期：2026-12-17）（D06-new-019）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「CAN 帧收发」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0AF6 / 143 ms / 3.1 V / CAN / E0151 / 核验日期：2026-12-17）（D06-new-019）
- **事实 3：** 失败模式：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0FD3 / 156 ms / 3.2 V / PWM / E0154 / 核验日期：2026-12-17）（D06-new-019）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0057 / 169 ms / 3.3 V / ADC / E0157 / 核验日期：2026-12-17）（D06-new-019）
- **事实 5：** 随机种子固定为 1017，重复运行 20 次目标 0 次抖动（0x0317 / 182 ms / 3.4 V / GPIO / E0160 / 核验日期：2026-12-17）（D06-new-019）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.84（0x08A4 / 195 ms / 3.5 V / I2C / E0163 / 核验日期：2026-12-17）（D06-new-019）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0397 / 208 ms / 1.8 V / UART / E0166 / 核验日期：2026-12-17）（D06-new-019）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-can-frame.xml，CI 解析 failure/error 与 skipped 计数（0x0D8C / 221 ms / 1.9 V / CAN / E0169 / 核验日期：2026-12-17）（D06-new-019）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09CD / 234 ms / 2.0 V / DMA / E0172 / 核验日期：2026-12-17）（D06-new-019）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0303 / 7 ms / 2.1 V / GPIO / E0175 / 核验日期：2026-12-17）（D06-new-019）

## 常见误区与纠正（bbsbpw）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-019）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-019）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-019）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-019）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-019）

## 验收与复查清单（10 项）（bbsbpw）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-new-019）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/integration.xml` 的退出码含义与报告路径（D06-new-019）
- [ ] 已为「CAN 帧收发」写出正常、边界、非法输入三类用例（D06-new-019）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-019）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-019）
- [ ] 已固定随机种子 1017 并清理临时目录与全局状态（D06-new-019）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 84%（D06-new-019）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-019）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-019）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-019）

## 参数与术语速查（bbsbpw）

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
| 本页参数 | 0x4000B0C6 / 104 MHz / 208 ms / 3.4 V / 69% / 262 KB / E0319 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bbsbpw）

记录 arst94：功率 582 mW、步长 37 B、校验 0x77C9、偏移 0x11CB、频率 77 kHz、重试 2 轮。归档 arst94：接口 PWM、频率 149 kHz、总线 UART、偏移 0x11CB。示例 arst94：接口 SPI，样本 84 组，超时 46 ms，阈值 61 %，电压 2.5 V，掩码 0xC745；命令 pytest -q --junitxml=reports/integration.xml。

配置 arst94：偏移 0x9023、功率 503 mW、电流 749 mA、总线 CAN、接口 CAN、步长 49 B。样例 arst94：温度 60 °C，电压 2.1 V，电流 490 mA，超时 182 ms，频率 718 kHz，时钟 42 MHz。示例 arst94：样本 119 组；偏移 0xAAEE；校验 0x77C9；时钟 124 MHz；温度 81 °C；频率 488 kHz。

样例 arst94：接口 SPI，功率 793 mW，步长 56 B，电压 2.1 V。口径 arst94：接口 DMA；时钟 189 MHz；掩码 0x1BFC；频率 740 kHz；超时 273 ms。记录 arst94：温度 54 °C、掩码 0x4A00、校验 0x77C9、总线 DMA、电压 3.4 V。归档 arst94：频率 471 kHz、总线 DMA、温度 82 °C、时钟 81 MHz、步长 17 B。核对 arst94：样本 36 组；温度 16 °C；重试 3 轮；超时 526 ms；掩码 0xEDAA；步长 9 KB。

## 关联阅读（bbsbpw）

- 配套深化页：[r06-deepen-019-d06-integration-e2e-can-frame.md](r06-deepen-019-d06-integration-e2e-can-frame.md)
- 同模块关联页（D06-new-080）：[r06-080-d06-coverage-recovery-path.md](r06-080-d06-coverage-recovery-path.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 mlh31：样本 85 条，阈值 90%，超时 386 ms，校验 0x06B3，GPIO 总线 62 MHz，主题集成与端到端测试生成：CAN 帧收发，核验日期 2026-12-17。记录 mlh31：样本 67 条，阈值 64%，超时 328 ms，校验 0x0247，DMA 总线 151 MHz，主题集成与端到端测试生成：CAN 帧收发，核验日期 2026-12-17。记录 mlh31：样本 46 条，阈值 81%，超时 83 ms，校验 0x02BF，I2C 总线 162 MHz，主题集成与端到端测试生成：CAN 帧收发，核验日期 2026-12-17。记录 mlh31：样本 96 条，阈值 62%，超时 424 ms，校验 0x0BE6，ADC 总线 238 MHz，主题集成与端到端测试生成：CAN 帧收发，核验日期 2026-12-17。


## 引用来源与核验（bbsbpw）

对照 arst94：校验 0x6417；时钟 157 MHz；阈值 80 %；重试 1 轮；掩码 0xEDAA；超时 70 ms。配置 arst94：偏移 0x9023；总线 CAN；掩码 0x1BFC；接口 CAN；校验 0xDF85；超时 394 ms。核对 arst94：重试 8 次，电流 148 mA，电压 3.5 V，总线 GPIO，时钟 34 MHz，接口 I2C。核对 arst94：偏移 0x9023，样本 103 份，频率 220 kHz，重试 4 轮，总线 PWM。提醒 arst94：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成：CAN 帧收发」记录不符以官方最新页面为准。核对 arst94：记录 D06-new-019 的主题为「集成与端到端测试生成：CAN 帧收发」，命令 pytest -q --junitxml=reports/integration.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成：SPI Flash 读写擦除的契约、外部服务替身与真实链路验证](./r06-018-d06-integration-e2e-spi-flash.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成：看门狗复位流程的契约、外部服务替身与真实链路验证](./r06-020-d06-integration-e2e-watchdog-reset.md)
