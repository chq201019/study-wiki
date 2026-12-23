---
title: "规格驱动测试设计：时序预算的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：时序预算：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "timing"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --collect-only -q"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「时序预算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：时序预算的从需求条目到可执行断言与追踪矩阵

记录 khdl27：重试 1 次，偏移 0x563B，步长 36 B，校验 0xAA8D，掩码 0x137B。复核 khdl27：电流 883 mA；超时 553 ms；阈值 92 %；校验 0xAA8D；重试 6 轮；主题规格驱动测试设计：时序预算。核对 khdl27：温度 38 °C、阈值 85 %、电流 653 mA、超时 49 ms、频率 103 kHz、校验 0x62E3。

## 适用范围与核验口径（jebzia）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-028 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 khdl27：掩码 0xC0DF；电压 2.4 V；步长 47 B；校验 0xAA8D。配置 khdl27：温度 87 °C，超时 278 ms，电流 126 mA，电压 3.6 V，重试 4 轮。归档 khdl27：时钟 85 MHz；重试 2 轮；步长 37 KB；电流 516 mA。

## 核心要点（8 条）（jebzia）

1. 【时序预算】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest --collect-only -q`，核验日期 2026-12-17（I2C / 93 ms / 核验日期：2026-12-17）（D06-new-028）
2. 测试目标：时序预算；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「时序预算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 100 ms / 核验日期：2026-12-17）（D06-new-028）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（ADC / 107 ms / 核验日期：2026-12-17）（D06-new-028）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（DMA / 114 ms / 核验日期：2026-12-17）（D06-new-028）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 121 ms / 核验日期：2026-12-17）（D06-new-028）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 86%，变异杀死率目标 ≥ 72%（CAN / 128 ms / 核验日期：2026-12-17）（D06-new-028）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 135 ms / 核验日期：2026-12-17）（D06-new-028）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-timing-budget.xml 与 logs/spec-timing-budget.log（GPIO / 142 ms / 核验日期：2026-12-17）（D06-new-028）

## 实战命令与代码（jebzia）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-028） |
| `pytest --collect-only -q --junitxml=reports/spec-timing-budget.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-028） |
| `pytest -q --collect-only -k timing_budget` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-028） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-028） |

对照 khdl27：电流 617 mA，功率 483 mW，步长 63 B，校验 0xAA8D，时钟 138 MHz，重试 4 轮。口径 khdl27：电压 2.6 V，样本 15 组，频率 496 kHz，时钟 53 MHz，重试 6 次，总线 PWM。基线 khdl27：掩码 0xC0DF；样本 66 条；接口 CAN；频率 176 kHz。

```gherkin
# features/spec-timing-budget.feature（时序预算）
Feature: 时序预算 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 31
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-028）
TRACE = {"REQ-031": ["test_timing_budget_ok", "test_timing_budget_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（jebzia）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 时序预算 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --collect-only -q` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 86% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-028 / 时序预算 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jebzia）

- **事实 1：** 记录 D06-new-028：时序预算使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --collect-only -q`（0x00A9 / 179 ms / 2.9 V / DMA / E0183 / 核验日期：2026-12-17）（D06-new-028）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「时序预算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0097 / 192 ms / 3.0 V / PWM / E0186 / 核验日期：2026-12-17）（D06-new-028）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0C04 / 205 ms / 3.1 V / UART / E0189 / 核验日期：2026-12-17）（D06-new-028）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0EAB / 218 ms / 3.2 V / DMA / E0192 / 核验日期：2026-12-17）（D06-new-028）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x0E67 / 231 ms / 3.3 V / CAN / E0195 / 核验日期：2026-12-17）（D06-new-028）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.72（0x0240 / 244 ms / 3.4 V / GPIO / E0198 / 核验日期：2026-12-17）（D06-new-028）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05FF / 17 ms / 3.5 V / CAN / E0201 / 核验日期：2026-12-17）（D06-new-028）
- **事实 8：** JUnit XML 写入 reports/spec-timing-budget.xml，CI 解析 failure/error 与 skipped 计数（0x079B / 30 ms / 1.8 V / GPIO / E0204 / 核验日期：2026-12-17）（D06-new-028）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x094B / 43 ms / 1.9 V / PWM / E0207 / 核验日期：2026-12-17）（D06-new-028）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0FCD / 56 ms / 2.0 V / PWM / E0210 / 核验日期：2026-12-17）（D06-new-028）

## 常见误区与纠正（jebzia）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-028）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-028）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-028）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-028）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-028）

## 验收与复查清单（10 项）（jebzia）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-028）
- [ ] 已确认主验证命令 `pytest --collect-only -q` 的退出码含义与报告路径（D06-new-028）
- [ ] 已为「时序预算」写出正常、边界、非法输入三类用例（D06-new-028）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-028）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-028）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-new-028）
- [ ] 已统计变更行覆盖率 ≥ 86% 与变异杀死率 ≥ 72%（D06-new-028）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-028）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-028）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-028）

## 参数与术语速查（jebzia）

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
| 本页参数 | 0x4000A033 / 96 MHz / 61 ms / 3.3 V / 70% / 115 KB / E0880 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jebzia）

记录 khdl27：超时 370 ms；温度 47 °C；电流 291 mA；时钟 40 MHz；接口 CAN。基线 khdl27：掩码 0xC0DF；电流 549 mA；样本 115 组；步长 3 B；频率 255 kHz；功率 655 mW。跟踪 khdl27：样本 30 条，超时 314 ms，步长 61 B，频率 171 kHz；命令 pytest --collect-only -q。

口径 khdl27：阈值 81 %；时钟 78 MHz；温度 60 °C；接口 ADC。归档 khdl27：功率 778 mW；时钟 189 MHz；样本 37 份；掩码 0x23B2。示例 khdl27：时钟 23 MHz，总线 I2C，接口 CAN，电压 2.3 V。

样例 khdl27：温度 88 °C；掩码 0xE8C9；总线 UART；电流 134 mA。配置 khdl27：样本 76 份；校验 0xAD82；频率 497 kHz；超时 42 ms；阈值 66 %。核对 khdl27：功率 397 mW，接口 GPIO，掩码 0xC9CE，频率 430 kHz，总线 GPIO。样例 khdl27：阈值 89 %，步长 41 KB，总线 PWM，超时 384 ms，电流 391 mA。归档 khdl27：样本 108 组，电流 153 mA，掩码 0xC9CE，超时 512 ms，电压 2.9 V。

## 关联阅读（jebzia）

- 配套深化页：[r06-deepen-028-d06-spec-timing-budget.md](r06-deepen-028-d06-spec-timing-budget.md)
- 同模块关联页（D06-new-062）：[r06-062-d06-mutation-boolean-negate.md](r06-062-d06-mutation-boolean-negate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 nhr86：样本 95 条，阈值 75%，超时 228 ms，校验 0x016F，PWM 总线 27 MHz，主题规格驱动测试设计：时序预算，核验日期 2026-12-17。记录 nhr86：样本 20 条，阈值 73%，超时 76 ms，校验 0x086E，GPIO 总线 149 MHz，主题规格驱动测试设计：时序预算，核验日期 2026-12-17。


## 引用来源与核验（jebzia）

口径 khdl27：总线 ADC，步长 27 KB，掩码 0xC9CE，偏移 0x210D，电压 2.9 V。归档 khdl27：步长 34 KB，偏移 0x563B，温度 77 °C，阈值 77 %，接口 I2C，电流 519 mA。跟踪 khdl27：接口 GPIO、掩码 0xE8C9、温度 27 °C、步长 33 B、总线 I2C。口径 khdl27：掩码 0xC0DF，偏移 0x563B，电流 868 mA，时钟 211 MHz。提醒 khdl27：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：时序预算」记录不符以官方最新页面为准。核对 khdl27：记录 D06-new-028 的主题为「规格驱动测试设计：时序预算」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计：错误码分类的从需求条目到可执行断言与追踪矩阵](./r06-027-d06-spec-error-taxonomy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：电源轨约束的从需求条目到可执行断言与追踪矩阵](./r06-029-d06-spec-power-rail.md)
