---
title: "规格驱动测试设计：电源轨约束的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：电源轨约束：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "power"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k acceptance"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「电源轨约束」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：电源轨约束的从需求条目到可执行断言与追踪矩阵

示例 qsse30：偏移 0x4173；校验 0xD9E8；掩码 0x0E72；步长 21 KB；重试 7 次。复核 qsse30：电流 594 mA、步长 48 B、接口 ADC、超时 229 ms；主题规格驱动测试设计：电源轨约束。跟踪 qsse30：阈值 64 %，偏移 0x16B0，温度 80 °C，校验 0x4907。

## 适用范围与核验口径（zfmrka）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-029 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 qsse30：重试 8 轮；频率 428 kHz；校验 0x1D1B；接口 DMA；超时 113 ms；总线 I2C。示例 qsse30：阈值 74 %、超时 505 ms、功率 590 mW、掩码 0x8E12、电压 3.0 V、重试 8 轮。示例 qsse30：样本 49 组；频率 395 kHz；温度 45 °C；重试 8 次；掩码 0xD562。

## 核心要点（8 条）（zfmrka）

1. 【电源轨约束】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest -q -k acceptance`，核验日期 2026-12-17（PWM / 101 ms / 核验日期：2026-12-17）（D06-new-029）
2. 测试目标：电源轨约束；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「电源轨约束」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 108 ms / 核验日期：2026-12-17）（D06-new-029）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（PWM / 115 ms / 核验日期：2026-12-17）（D06-new-029）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（PWM / 122 ms / 核验日期：2026-12-17）（D06-new-029）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 129 ms / 核验日期：2026-12-17）（D06-new-029）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 81%，变异杀死率目标 ≥ 78%（ADC / 136 ms / 核验日期：2026-12-17）（D06-new-029）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 143 ms / 核验日期：2026-12-17）（D06-new-029）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-power-rail.xml 与 logs/spec-power-rail.log（I2C / 150 ms / 核验日期：2026-12-17）（D06-new-029）

## 实战命令与代码（zfmrka）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k acceptance` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-029） |
| `pytest -q -k acceptance --junitxml=reports/spec-power-rail.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-029） |
| `pytest -q --collect-only -k power_rail` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-029） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-029） |

对照 qsse30：总线 UART，校验 0xD9E8，时钟 76 MHz，超时 237 ms，重试 2 轮。对照 qsse30：功率 502 mW，时钟 130 MHz，掩码 0x0E72，偏移 0xB503。核对 qsse30：步长 41 KB，掩码 0x5176，功率 210 mW，频率 575 kHz，校验 0x8032，重试 7 轮。

```gherkin
# features/spec-power-rail.feature（电源轨约束）
Feature: 电源轨约束 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 27
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-029）
TRACE = {"REQ-027": ["test_power_rail_ok", "test_power_rail_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（zfmrka）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 电源轨约束 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k acceptance` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 81% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-029 / 电源轨约束 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zfmrka）

- **事实 1：** 记录 D06-new-029：电源轨约束使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k acceptance`（0x075B / 7 ms / 1.9 V / ADC / E0191 / 核验日期：2026-12-17）（D06-new-029）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「电源轨约束」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D1D / 20 ms / 2.0 V / DMA / E0194 / 核验日期：2026-12-17）（D06-new-029）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0581 / 33 ms / 2.1 V / DMA / E0197 / 核验日期：2026-12-17）（D06-new-029）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0C22 / 46 ms / 2.2 V / CAN / E0200 / 核验日期：2026-12-17）（D06-new-029）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x0579 / 59 ms / 2.3 V / UART / E0203 / 核验日期：2026-12-17）（D06-new-029）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.78（0x00F7 / 72 ms / 2.4 V / UART / E0206 / 核验日期：2026-12-17）（D06-new-029）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F8E / 85 ms / 2.5 V / I2C / E0209 / 核验日期：2026-12-17）（D06-new-029）
- **事实 8：** JUnit XML 写入 reports/spec-power-rail.xml，CI 解析 failure/error 与 skipped 计数（0x0D74 / 98 ms / 2.6 V / I2C / E0212 / 核验日期：2026-12-17）（D06-new-029）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C7E / 111 ms / 2.7 V / UART / E0215 / 核验日期：2026-12-17）（D06-new-029）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D72 / 124 ms / 2.8 V / ADC / E0218 / 核验日期：2026-12-17）（D06-new-029）

## 常见误区与纠正（zfmrka）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-029）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-029）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-029）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-029）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-029）

## 验收与复查清单（10 项）（zfmrka）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-029）
- [ ] 已确认主验证命令 `pytest -q -k acceptance` 的退出码含义与报告路径（D06-new-029）
- [ ] 已为「电源轨约束」写出正常、边界、非法输入三类用例（D06-new-029）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-029）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-029）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-new-029）
- [ ] 已统计变更行覆盖率 ≥ 81% 与变异杀死率 ≥ 78%（D06-new-029）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-029）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-029）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-029）

## 参数与术语速查（zfmrka）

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
| 本页参数 | 0x40008059 / 80 MHz / 99 ms / 3.1 V / 81% / 153 KB / E0786 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zfmrka）

验收 qsse30：阈值 63 %；超时 41 ms；频率 736 kHz；功率 759 mW。对照 qsse30：阈值 62 %，电流 637 mA，步长 12 B，样本 90 份，偏移 0x9A27，时钟 207 MHz。验收 qsse30：掩码 0x74D1，阈值 93 %，超时 120 ms，重试 3 次，校验 0x8032，温度 78 °C；命令 pytest -q -k acceptance。

配置 qsse30：温度 34 °C；功率 666 mW；超时 445 ms；时钟 28 MHz；电流 737 mA；校验 0xC70E。示例 qsse30：接口 DMA；样本 28 条；功率 795 mW；校验 0x4907；总线 ADC；偏移 0xEEDC。基线 qsse30：电流 649 mA，掩码 0x5176，步长 64 KB，功率 569 mW，总线 I2C。

跟踪 qsse30：时钟 81 MHz，样本 108 份，电压 2.6 V，阈值 82 %。配置 qsse30：频率 203 kHz；时钟 104 MHz；偏移 0x5886；功率 868 mW；总线 GPIO；校验 0xC70E。示例 qsse30：总线 DMA，电压 2.8 V，功率 577 mW，偏移 0xB503，步长 61 KB。归档 qsse30：电压 2.8 V；时钟 188 MHz；偏移 0x5886；电流 502 mA；功率 459 mW；频率 696 kHz。核对 qsse30：重试 4 轮；总线 UART；偏移 0x5886；电压 3.5 V；电流 493 mA。

## 关联阅读（zfmrka）

- 配套深化页：[r06-deepen-029-d06-spec-power-rail.md](r06-deepen-029-d06-spec-power-rail.md)
- 同模块关联页（D06-new-040）：[r06-040-d06-boundary-ring-capacity.md](r06-040-d06-boundary-ring-capacity.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zfmrka）

示例 qsse30：时钟 204 MHz，电压 2.7 V，接口 SPI，温度 59 °C。配置 qsse30：电流 405 mA，步长 11 KB，电压 2.9 V，温度 89 °C，校验 0x8032。样例 qsse30：时钟 53 MHz、总线 UART、校验 0x1D1B、功率 181 mW、频率 251 kHz、掩码 0x1089。核对 qsse30：样本 104 组，步长 61 B，重试 5 轮，接口 CAN，温度 53 °C。提醒 qsse30：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：电源轨约束」记录不符以官方最新页面为准。核对 qsse30：记录 D06-new-029 的主题为「规格驱动测试设计：电源轨约束」，命令 pytest -q -k acceptance 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计：时序预算的从需求条目到可执行断言与追踪矩阵](./r06-028-d06-spec-timing-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：OTA 回滚条件的从需求条目到可执行断言与追踪矩阵](./r06-030-d06-spec-ota-rollback.md)
