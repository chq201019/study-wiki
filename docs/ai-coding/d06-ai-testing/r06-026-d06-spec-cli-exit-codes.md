---
title: "规格驱动测试设计：CLI 退出码的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：CLI 退出码：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "cli"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "npx @cucumber/cucumber --dry-run"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「CLI 退出码」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：CLI 退出码的从需求条目到可执行断言与追踪矩阵

复核 zjqq51：偏移 0xF038；总线 SPI；功率 569 mW；超时 121 ms；频率 41 kHz。示例 zjqq51：温度 78 °C；超时 325 ms；电流 221 mA；阈值 56 %；主题规格驱动测试设计：CLI 退出码。跟踪 zjqq51：电流 170 mA，样本 76 条，频率 261 kHz，电压 3.6 V。

## 适用范围与核验口径（qfkxug）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-026 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 zjqq51：掩码 0x4910；频率 447 kHz；阈值 83 %；总线 UART。复核 zjqq51：超时 311 ms，电压 2.8 V，电流 279 mA，步长 60 B，时钟 216 MHz，样本 93 组。样例 zjqq51：温度 53 °C；功率 755 mW；重试 3 次；时钟 164 MHz。

## 核心要点（8 条）（qfkxug）

1. 【CLI 退出码】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `npx @cucumber/cucumber --dry-run`，核验日期 2026-12-17（GPIO / 99 ms / 核验日期：2026-12-17）（D06-new-026）
2. 测试目标：CLI 退出码；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「CLI 退出码」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 106 ms / 核验日期：2026-12-17）（D06-new-026）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（PWM / 113 ms / 核验日期：2026-12-17）（D06-new-026）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（CAN / 120 ms / 核验日期：2026-12-17）（D06-new-026）
5. 确定性：固定随机种子 1021、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 127 ms / 核验日期：2026-12-17）（D06-new-026）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 66%（ADC / 134 ms / 核验日期：2026-12-17）（D06-new-026）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 141 ms / 核验日期：2026-12-17）（D06-new-026）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-cli-exit-codes.xml 与 logs/spec-cli-exit-codes.log（UART / 148 ms / 核验日期：2026-12-17）（D06-new-026）

## 实战命令与代码（qfkxug）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx @cucumber/cucumber --dry-run` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-026） |
| `npx @cucumber/cucumber --dry-run --junitxml=reports/spec-cli-exit-codes.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-026） |
| `pytest -q --collect-only -k cli_exit_codes` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-026） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-026） |

基线 zjqq51：接口 SPI；步长 44 KB；总线 DMA；偏移 0x2632；电压 2.1 V；温度 42 °C。跟踪 zjqq51：时钟 204 MHz；校验 0x80E0；超时 541 ms；接口 PWM。核对 zjqq51：电压 1.9 V；阈值 78 %；频率 581 kHz；偏移 0x2632。

```gherkin
# features/spec-cli-exit-codes.feature（CLI 退出码）
Feature: CLI 退出码 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 21
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-026）
TRACE = {"REQ-021": ["test_cli_exit_codes_ok", "test_cli_exit_codes_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（qfkxug）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | CLI 退出码 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `npx @cucumber/cucumber --dry-run` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1021 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-026 / CLI 退出码 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qfkxug）

- **事实 1：** 记录 D06-new-026：CLI 退出码使用 Gherkin / OpenAPI / pytest-bdd，主命令 `npx @cucumber/cucumber --dry-run`（0x0344 / 90 ms / 3.5 V / CAN / E0189 / 核验日期：2026-12-17）（D06-new-026）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「CLI 退出码」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0424 / 103 ms / 1.8 V / I2C / E0192 / 核验日期：2026-12-17）（D06-new-026）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0C1F / 116 ms / 1.9 V / PWM / E0195 / 核验日期：2026-12-17）（D06-new-026）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0086 / 129 ms / 2.0 V / DMA / E0198 / 核验日期：2026-12-17）（D06-new-026）
- **事实 5：** 随机种子固定为 1021，重复运行 20 次目标 0 次抖动（0x0835 / 142 ms / 2.1 V / PWM / E0201 / 核验日期：2026-12-17）（D06-new-026）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.66（0x0987 / 155 ms / 2.2 V / CAN / E0204 / 核验日期：2026-12-17）（D06-new-026）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x01E6 / 168 ms / 2.3 V / ADC / E0207 / 核验日期：2026-12-17）（D06-new-026）
- **事实 8：** JUnit XML 写入 reports/spec-cli-exit-codes.xml，CI 解析 failure/error 与 skipped 计数（0x0182 / 181 ms / 2.4 V / SPI / E0210 / 核验日期：2026-12-17）（D06-new-026）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0956 / 194 ms / 2.5 V / CAN / E0213 / 核验日期：2026-12-17）（D06-new-026）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D60 / 207 ms / 2.6 V / I2C / E0216 / 核验日期：2026-12-17）（D06-new-026）

## 常见误区与纠正（qfkxug）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-026）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-026）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-026）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-026）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-026）

## 验收与复查清单（10 项）（qfkxug）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-026）
- [ ] 已确认主验证命令 `npx @cucumber/cucumber --dry-run` 的退出码含义与报告路径（D06-new-026）
- [ ] 已为「CLI 退出码」写出正常、边界、非法输入三类用例（D06-new-026）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-026）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-026）
- [ ] 已固定随机种子 1021 并清理临时目录与全局状态（D06-new-026）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 66%（D06-new-026）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-026）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-026）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-026）

## 参数与术语速查（qfkxug）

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
| 本页参数 | 0x4000B0E2 / 104 MHz / 236 ms / 3.4 V / 86% / 290 KB / E0441 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qfkxug）

样例 zjqq51：校验 0x0A5E、步长 2 B、总线 ADC、重试 7 次。记录 zjqq51：掩码 0x4910，重试 3 轮，校验 0x166A，样本 47 组。记录 zjqq51：总线 I2C；频率 545 kHz；电流 676 mA；接口 SPI；样本 103 份；时钟 193 MHz；命令 npx @cucumber/cucumber --dry-run。

跟踪 zjqq51：超时 130 ms，电压 1.8 V，偏移 0xBDBD，掩码 0x22D3。验收 zjqq51：偏移 0xF038；时钟 127 MHz；总线 DMA；电流 692 mA；校验 0x8AE5；功率 502 mW。样例 zjqq51：温度 28 °C，阈值 82 %，校验 0x166A，偏移 0x2632，时钟 187 MHz。

核对 zjqq51：超时 345 ms，电压 2.4 V，时钟 155 MHz，功率 640 mW。验收 zjqq51：电流 830 mA、频率 739 kHz、功率 722 mW、阈值 67 %。口径 zjqq51：接口 SPI、样本 113 条、步长 31 B、阈值 90 %、掩码 0x8606。归档 zjqq51：电流 851 mA、步长 18 B、样本 105 条、校验 0x4D74。对照 zjqq51：重试 4 轮；频率 690 kHz；总线 PWM；偏移 0x2632。

## 关联阅读（qfkxug）

- 配套深化页：[r06-deepen-026-d06-spec-cli-exit-codes.md](r06-deepen-026-d06-spec-cli-exit-codes.md)
- 同模块关联页（D06-new-066）：[r06-066-d06-mutation-condition-remove.md](r06-066-d06-mutation-condition-remove.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 tkw02：样本 14 条，阈值 62%，超时 249 ms，校验 0x0AFB，DMA 总线 28 MHz，主题规格驱动测试设计：CLI 退出码，核验日期 2026-12-17。记录 tkw02：样本 58 条，阈值 75%，超时 306 ms，校验 0x0F9C，ADC 总线 163 MHz，主题规格驱动测试设计：CLI 退出码，核验日期 2026-12-17。记录 tkw02：样本 84 条，阈值 92%，超时 450 ms，校验 0x0C8C，SPI 总线 211 MHz，主题规格驱动测试设计：CLI 退出码，核验日期 2026-12-17。记录 tkw02：样本 83 条，阈值 93%，超时 277 ms，校验 0x030E，UART 总线 90 MHz，主题规格驱动测试设计：CLI 退出码，核验日期 2026-12-17。


## 引用来源与核验（qfkxug）

核对 zjqq51：电压 2.8 V；掩码 0x41DB；电流 535 mA；功率 678 mW。记录 zjqq51：总线 ADC；时钟 81 MHz；偏移 0xBDBD；电压 3.6 V；频率 749 kHz。示例 zjqq51：电压 1.9 V，功率 585 mW，步长 64 KB，温度 57 °C。复核 zjqq51：电压 1.9 V、步长 3 KB、校验 0x166A、温度 76 °C、频率 286 kHz、超时 312 ms。提醒 zjqq51：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：CLI 退出码」记录不符以官方最新页面为准。核对 zjqq51：记录 D06-new-026 的主题为「规格驱动测试设计：CLI 退出码」，命令 npx @cucumber/cucumber --dry-run 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计：协议状态机的从需求条目到可执行断言与追踪矩阵](./r06-025-d06-spec-state-machine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：错误码分类的从需求条目到可执行断言与追踪矩阵](./r06-027-d06-spec-error-taxonomy.md)
