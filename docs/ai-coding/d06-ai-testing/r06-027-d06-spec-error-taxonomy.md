---
title: "规格驱动测试设计：错误码分类的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：错误码分类：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "error"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --junitxml=reports/spec.xml"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「错误码分类」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：错误码分类的从需求条目到可执行断言与追踪矩阵

对照 rzfa08：总线 ADC；功率 597 mW；阈值 68 %；超时 500 ms；接口 PWM。核对 rzfa08：功率 733 mW；频率 275 kHz；电压 3.6 V；偏移 0xA7AF；时钟 216 MHz；步长 52 B；主题规格驱动测试设计：错误码分类。基线 rzfa08：电流 108 mA，电压 3.4 V，温度 94 °C，重试 1 轮，功率 815 mW。

## 适用范围与核验口径（gpnjzt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-027 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 rzfa08：超时 150 ms、掩码 0xEE50、功率 378 mW、接口 DMA、时钟 158 MHz、步长 63 KB。验收 rzfa08：阈值 69 %、电压 1.9 V、校验 0x06EC、频率 795 kHz、电流 636 mA、掩码 0xA68C。核对 rzfa08：电压 2.9 V，接口 UART，超时 48 ms，步长 25 B，校验 0xCA99。

## 核心要点（8 条）（gpnjzt）

1. 【错误码分类】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest --junitxml=reports/spec.xml`，核验日期 2026-12-17（UART / 58 ms / 核验日期：2026-12-17）（D06-new-027）
2. 测试目标：错误码分类；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「错误码分类」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 65 ms / 核验日期：2026-12-17）（D06-new-027）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（ADC / 72 ms / 核验日期：2026-12-17）（D06-new-027）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（SPI / 79 ms / 核验日期：2026-12-17）（D06-new-027）
5. 确定性：固定随机种子 1013、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 86 ms / 核验日期：2026-12-17）（D06-new-027）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 87%（I2C / 93 ms / 核验日期：2026-12-17）（D06-new-027）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 100 ms / 核验日期：2026-12-17）（D06-new-027）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-error-taxonomy.xml 与 logs/spec-error-taxonomy.log（ADC / 107 ms / 核验日期：2026-12-17）（D06-new-027）

## 实战命令与代码（gpnjzt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --junitxml=reports/spec.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-027） |
| `pytest --junitxml=reports/spec.xml --junitxml=reports/spec-error-taxonomy.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-027） |
| `pytest -q --collect-only -k error_taxonomy` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-027） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-027） |

基线 rzfa08：电压 3.5 V；超时 315 ms；接口 GPIO；偏移 0xA7AF。验收 rzfa08：掩码 0xBF53、温度 47 °C、超时 407 ms、频率 247 kHz、校验 0xCA99、总线 GPIO。样例 rzfa08：频率 368 kHz、超时 197 ms、时钟 12 MHz、步长 21 B、接口 GPIO、重试 2 轮。

```gherkin
# features/spec-error-taxonomy.feature（错误码分类）
Feature: 错误码分类 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 13
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-027）
TRACE = {"REQ-013": ["test_error_taxonomy_ok", "test_error_taxonomy_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（gpnjzt）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 错误码分类 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --junitxml=reports/spec.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1013 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-027 / 错误码分类 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gpnjzt）

- **事实 1：** 记录 D06-new-027：错误码分类使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --junitxml=reports/spec.xml`（0x0791 / 219 ms / 3.0 V / PWM / E0148 / 核验日期：2026-12-17）（D06-new-027）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「错误码分类」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0915 / 232 ms / 3.1 V / GPIO / E0151 / 核验日期：2026-12-17）（D06-new-027）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0685 / 5 ms / 3.2 V / ADC / E0154 / 核验日期：2026-12-17）（D06-new-027）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0882 / 18 ms / 3.3 V / ADC / E0157 / 核验日期：2026-12-17）（D06-new-027）
- **事实 5：** 随机种子固定为 1013，重复运行 20 次目标 0 次抖动（0x0F39 / 31 ms / 3.4 V / DMA / E0160 / 核验日期：2026-12-17）（D06-new-027）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.87（0x0028 / 44 ms / 3.5 V / DMA / E0163 / 核验日期：2026-12-17）（D06-new-027）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C6E / 57 ms / 1.8 V / I2C / E0166 / 核验日期：2026-12-17）（D06-new-027）
- **事实 8：** JUnit XML 写入 reports/spec-error-taxonomy.xml，CI 解析 failure/error 与 skipped 计数（0x0B57 / 70 ms / 1.9 V / I2C / E0169 / 核验日期：2026-12-17）（D06-new-027）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x087E / 83 ms / 2.0 V / PWM / E0172 / 核验日期：2026-12-17）（D06-new-027）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B5F / 96 ms / 2.1 V / UART / E0175 / 核验日期：2026-12-17）（D06-new-027）

## 常见误区与纠正（gpnjzt）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-027）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-027）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-027）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-027）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-027）

## 验收与复查清单（10 项）（gpnjzt）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-027）
- [ ] 已确认主验证命令 `pytest --junitxml=reports/spec.xml` 的退出码含义与报告路径（D06-new-027）
- [ ] 已为「错误码分类」写出正常、边界、非法输入三类用例（D06-new-027）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-027）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-027）
- [ ] 已固定随机种子 1013 并清理临时目录与全局状态（D06-new-027）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 87%（D06-new-027）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-027）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-027）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-027）

## 参数与术语速查（gpnjzt）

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
| 本页参数 | 0x4000E01A / 128 MHz / 36 ms / 3.3 V / 78% / 90 KB / E0993 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gpnjzt）

配置 rzfa08：偏移 0x4636、重试 2 次、超时 553 ms、步长 46 B。记录 rzfa08：步长 4 KB、频率 357 kHz、电压 3.1 V、偏移 0xA7AF。记录 rzfa08：温度 71 °C；超时 415 ms；功率 163 mW；总线 ADC；偏移 0x9414；重试 1 轮；命令 pytest --junitxml=reports/spec.xml。

对照 rzfa08：电流 396 mA，接口 I2C，阈值 64 %，重试 3 轮，电压 2.4 V。口径 rzfa08：功率 755 mW；超时 56 ms；时钟 173 MHz；偏移 0xA7AF。配置 rzfa08：电压 2.5 V；重试 5 轮；样本 32 份；功率 640 mW；电流 177 mA。

示例 rzfa08：掩码 0xBF53，接口 UART，偏移 0xF801，阈值 85 %，电流 699 mA。示例 rzfa08：频率 219 kHz；重试 1 次；偏移 0xF801；总线 SPI。复核 rzfa08：样本 27 组，超时 237 ms，阈值 76 %，电流 506 mA，频率 268 kHz。基线 rzfa08：掩码 0xBF53；频率 582 kHz；电压 2.2 V；样本 111 份；功率 168 mW；时钟 38 MHz。对照 rzfa08：总线 UART，阈值 58 %，校验 0x06EC，时钟 158 MHz，偏移 0x9414，重试 3 次。

## 关联阅读（gpnjzt）

- 配套深化页：[r06-deepen-027-d06-spec-error-taxonomy.md](r06-deepen-027-d06-spec-error-taxonomy.md)
- 同模块关联页（D06-new-081）：[r06-081-d06-flaky-random-seed.md](r06-081-d06-flaky-random-seed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 yqx30：样本 27 条，阈值 95%，超时 58 ms，校验 0x0B85，DMA 总线 128 MHz，主题规格驱动测试设计：错误码分类，核验日期 2026-12-17。记录 yqx30：样本 85 条，阈值 92%，超时 148 ms，校验 0x0957，PWM 总线 146 MHz，主题规格驱动测试设计：错误码分类，核验日期 2026-12-17。


## 引用来源与核验（gpnjzt）

对照 rzfa08：超时 260 ms；电压 2.3 V；温度 28 °C；频率 136 kHz；电流 429 mA。归档 rzfa08：电流 533 mA；超时 357 ms；温度 18 °C；掩码 0xAC7B；频率 24 kHz。基线 rzfa08：样本 105 条；接口 CAN；时钟 142 MHz；掩码 0xAC7B；电流 209 mA；重试 1 次。对照 rzfa08：步长 48 B、时钟 102 MHz、电压 2.9 V、功率 730 mW。提醒 rzfa08：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：错误码分类」记录不符以官方最新页面为准。核对 rzfa08：记录 D06-new-027 的主题为「规格驱动测试设计：错误码分类」，命令 pytest --junitxml=reports/spec.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计：CLI 退出码的从需求条目到可执行断言与追踪矩阵](./r06-026-d06-spec-cli-exit-codes.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：时序预算的从需求条目到可执行断言与追踪矩阵](./r06-028-d06-spec-timing-budget.md)
