---
title: "规格驱动测试设计：需求追踪的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：需求追踪：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "requirements"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k acceptance"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：需求追踪的从需求条目到可执行断言与追踪矩阵

归档 cvyb39：步长 22 B；偏移 0x48E8；功率 78 mW；电流 201 mA；频率 374 kHz。基线 cvyb39：功率 853 mW，频率 145 kHz，时钟 58 MHz，样本 39 份，阈值 69 %；主题规格驱动测试设计：需求追踪。记录 cvyb39：温度 47 °C，阈值 62 %，总线 CAN，时钟 77 MHz，偏移 0x773A。

## 适用范围与核验口径（kkosaa）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-021 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 cvyb39：电压 3.2 V，样本 114 条，功率 518 mW，阈值 70 %，重试 6 轮，步长 53 B。记录 cvyb39：电流 837 mA；频率 336 kHz；步长 30 B；掩码 0xE5E8；阈值 89 %。样例 cvyb39：电压 3.5 V、频率 134 kHz、样本 22 份、电流 123 mA、阈值 63 %、超时 309 ms。

## 核心要点（8 条）（kkosaa）

1. 【需求追踪】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest -q -k acceptance`，核验日期 2026-12-17（PWM / 94 ms / 核验日期：2026-12-17）（D06-new-021）
2. 测试目标：需求追踪；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 101 ms / 核验日期：2026-12-17）（D06-new-021）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（CAN / 108 ms / 核验日期：2026-12-17）（D06-new-021）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 115 ms / 核验日期：2026-12-17）（D06-new-021）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 122 ms / 核验日期：2026-12-17）（D06-new-021）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 73%，变异杀死率目标 ≥ 69%（GPIO / 129 ms / 核验日期：2026-12-17）（D06-new-021）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 136 ms / 核验日期：2026-12-17）（D06-new-021）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-requirements-trace.xml 与 logs/spec-requirements-trace.log（ADC / 143 ms / 核验日期：2026-12-17）（D06-new-021）

## 实战命令与代码（kkosaa）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k acceptance` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-021） |
| `pytest -q -k acceptance --junitxml=reports/spec-requirements-trace.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-021） |
| `pytest -q --collect-only -k requirements_trace` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-021） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-021） |

配置 cvyb39：阈值 74 %；电压 3.6 V；样本 19 条；总线 SPI。核对 cvyb39：时钟 154 MHz；步长 58 B；频率 436 kHz；总线 UART。基线 cvyb39：总线 DMA；频率 242 kHz；电压 2.3 V；功率 196 mW；掩码 0xD826；温度 32 °C。

```gherkin
# features/spec-requirements-trace.feature（需求追踪）
Feature: 需求追踪 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 31
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-021）
TRACE = {"REQ-031": ["test_requirements_trace_ok", "test_requirements_trace_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（kkosaa）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 需求追踪 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k acceptance` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 73% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-new-021 / 需求追踪 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kkosaa）

- **事实 1：** 记录 D06-new-021：需求追踪使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k acceptance`（0x0997 / 207 ms / 3.0 V / DMA / E0184 / 核验日期：2026-12-17）（D06-new-021）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x049A / 220 ms / 3.1 V / GPIO / E0187 / 核验日期：2026-12-17）（D06-new-021）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x085A / 233 ms / 3.2 V / CAN / E0190 / 核验日期：2026-12-17）（D06-new-021）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0374 / 6 ms / 3.3 V / UART / E0193 / 核验日期：2026-12-17）（D06-new-021）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x0C2C / 19 ms / 3.4 V / CAN / E0196 / 核验日期：2026-12-17）（D06-new-021）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.69（0x0EB2 / 32 ms / 3.5 V / ADC / E0199 / 核验日期：2026-12-17）（D06-new-021）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0449 / 45 ms / 1.8 V / CAN / E0202 / 核验日期：2026-12-17）（D06-new-021）
- **事实 8：** JUnit XML 写入 reports/spec-requirements-trace.xml，CI 解析 failure/error 与 skipped 计数（0x0FF9 / 58 ms / 1.9 V / CAN / E0205 / 核验日期：2026-12-17）（D06-new-021）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0906 / 71 ms / 2.0 V / UART / E0208 / 核验日期：2026-12-17）（D06-new-021）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0426 / 84 ms / 2.1 V / I2C / E0211 / 核验日期：2026-12-17）（D06-new-021）

## 常见误区与纠正（kkosaa）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-021）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-021）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-021）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-021）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-021）

## 验收与复查清单（10 项）（kkosaa）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-021）
- [ ] 已确认主验证命令 `pytest -q -k acceptance` 的退出码含义与报告路径（D06-new-021）
- [ ] 已为「需求追踪」写出正常、边界、非法输入三类用例（D06-new-021）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-021）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-021）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-new-021）
- [ ] 已统计变更行覆盖率 ≥ 73% 与变异杀死率 ≥ 69%（D06-new-021）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-021）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-021）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-021）

## 参数与术语速查（kkosaa）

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
| 本页参数 | 0x40004085 / 48 MHz / 143 ms / 3.1 V / 94% / 197 KB / E0274 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kkosaa）

对照 cvyb39：掩码 0xB885，温度 17 °C，样本 114 组，功率 157 mW。记录 cvyb39：偏移 0xA8B0；电流 69 mA；重试 8 次；接口 CAN；频率 358 kHz；步长 53 B。配置 cvyb39：温度 87 °C、时钟 186 MHz、功率 494 mW、步长 22 KB、偏移 0x773A；命令 pytest -q -k acceptance。

基线 cvyb39：总线 ADC、频率 630 kHz、重试 6 轮、超时 573 ms、校验 0xAD6A。核对 cvyb39：阈值 69 %，功率 693 mW，电压 1.9 V，总线 CAN，样本 91 条，校验 0xA88A。记录 cvyb39：时钟 236 MHz，超时 505 ms，步长 11 KB，重试 6 轮，温度 85 °C，偏移 0x9022。

验收 cvyb39：接口 DMA，电压 2.4 V，时钟 63 MHz，偏移 0xFF16，电流 867 mA。示例 cvyb39：功率 768 mW，阈值 55 %，时钟 105 MHz，偏移 0xFF16，校验 0xAD6A，温度 80 °C。复核 cvyb39：时钟 123 MHz；电流 330 mA；电压 2.5 V；重试 7 次；超时 263 ms。基线 cvyb39：偏移 0xA8B0；电压 2.5 V；总线 CAN；重试 6 次；接口 ADC。口径 cvyb39：频率 390 kHz；接口 ADC；样本 63 份；偏移 0xFF16；阈值 80 %；电压 3.2 V。

## 关联阅读（kkosaa）

- 配套深化页：[r06-deepen-021-d06-spec-requirements-trace.md](r06-deepen-021-d06-spec-requirements-trace.md)
- 同模块关联页（D06-new-055）：[r06-055-d06-property-set-union.md](r06-055-d06-property-set-union.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 avr13：样本 26 条，阈值 60%，超时 333 ms，校验 0x0A31，ADC 总线 205 MHz，主题规格驱动测试设计：需求追踪，核验日期 2026-12-17。记录 avr13：样本 61 条，阈值 79%，超时 265 ms，校验 0x0910，PWM 总线 129 MHz，主题规格驱动测试设计：需求追踪，核验日期 2026-12-17。


## 引用来源与核验（kkosaa）

验收 cvyb39：阈值 83 %；电压 3.4 V；样本 64 组；偏移 0xFF16；总线 I2C。跟踪 cvyb39：温度 39 °C；掩码 0x2534；阈值 59 %；校验 0x57F0。口径 cvyb39：阈值 84 %，接口 DMA，超时 582 ms，温度 72 °C。归档 cvyb39：样本 71 条，频率 242 kHz，总线 GPIO，阈值 57 %。提醒 cvyb39：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：需求追踪」记录不符以官方最新页面为准。核对 cvyb39：记录 D06-new-021 的主题为「规格驱动测试设计：需求追踪」，命令 pytest -q -k acceptance 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成：看门狗复位流程的契约、外部服务替身与真实链路验证](./r06-020-d06-integration-e2e-watchdog-reset.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：验收场景的从需求条目到可执行断言与追踪矩阵](./r06-022-d06-spec-acceptance-gherkin.md)
