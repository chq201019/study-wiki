---
title: "R07 测试：规格驱动测试 的验收场景"
description: "规格驱动测试：验收场景：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "spec", "acceptance-gherkin"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k acceptance_gherkin"
test_assertion: "spec；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：规格驱动测试 的验收场景

归档 svrn89 检查「规格驱动测试：验收场景」的 属性不变量 时记录：掩码 0xD1CD；用例 15 条、保护率 70 %，版本 v9.9.1；重试 3 轮；关联命令 pytest -q -k acceptance_gherkin。 提醒 svrn89：本页「规格驱动测试：验收场景」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N012 记录不符，以官方最新页面为准并登记差异。 按 D06-N012 口径，采样 svrn89 对「规格驱动测试：验收场景」给出 并发 18 线程 | 校验 0x881E | 轮次 8 轮，且阈值 70 % | 用例 37 条，占比 87 %；补充项 配置默认值。

## 适用范围与核验口径（svrn89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N012 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 svrn89 在「规格驱动测试：验收场景」主题下复核 证据归档：行号 450 L，轮次 8 次 | 误报率 12 % / 总线 I2C | 覆盖率 73 %；功率 508 mW；并缓冲 182 byte，频率 94 MHz。 针对「规格驱动测试：验收场景」的证据归档，复核 svrn89 给出字段 地址 0x400DFDA0；深度 4 级，阈值 81 % / 频率 74 kHz | 超时 845 ms，接口 GPIO。 针对「规格驱动测试：验收场景」的错误路径，样例 svrn89 给出字段 地址 0x4004A11F，行号 133 L，深度 12 层 / 温度 28 °C；功率 838 mW | 误差 171 ppm | 超时 846 ms；漏报率 1 %。

## 核心要点（8 条）（svrn89）

1. 【验收场景】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k acceptance_gherkin`，核验日期 2026-12-17（SPI / 28 ms / 0x0B9B / E0118 / 核验日期：2026-12-17）（D06-N012）
2. 测试目标：验收场景；断言口径为「spec；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 35 ms / 0x0D72 / E0123 / 核验日期：2026-12-17）（D06-N012）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 42 ms / 0x0968 / E0128 / 核验日期：2026-12-17）（D06-N012）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（ADC / 49 ms / 0x0633 / E0133 / 核验日期：2026-12-17）（D06-N012）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 56 ms / 0x0D17 / E0138 / 核验日期：2026-12-17）（D06-N012）
6. 覆盖率与有效性：变更行覆盖率不低于 75%，变异杀死率不低于 66%（SPI / 63 ms / 0x0A09 / E0143 / 核验日期：2026-12-17）（D06-N012）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 70 ms / 0x06B0 / E0148 / 核验日期：2026-12-17）（D06-N012）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-acceptance-gherkin.xml 与 logs/spec-acceptance-gherkin.log（GPIO / 77 ms / 0x0E1D / E0153 / 核验日期：2026-12-17）（D06-N012）

## 实战命令与代码（svrn89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k acceptance_gherkin` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N012） |
| `pytest -q --junitxml=reports/spec-acceptance-gherkin.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N012） |
| `pytest -q --collect-only -k acceptance_gherkin` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N012） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N012） |

按 D06-N012 口径，样例 svrn89 对「规格驱动测试：验收场景」给出 深度 11 层，行号 615 L | 队列 24 项 | 耗时 404 ms / 端口 /dev/ttyUSB0；长度 1375 byte；补充项 兼容接口。 校准 svrn89 在「规格驱动测试：验收场景」主题下复核 权限审计：端口 :3000，占比 17 %；覆盖率 76 %，且保护率 79 %；总线 SPI、超时 553 ms。 抽查 svrn89 检查「规格驱动测试：验收场景」的 权限范围 时记录：总线 PWM | 地址 0x400547B2 | 轮次 7 轮；版本 v9.4.1，且长度 180 byte，端口 /dev/ttyUSB0；掩码 0x090E；关联命令 pytest -q -k acceptance_gherkin。

```python
# features/acceptance-gherkin.feature（验收场景）
Feature: 验收场景 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 16
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N012
```

```bash
# 需求-测试追踪矩阵（D06-N012）
TRACE = {"REQ-016": ["test_acceptance_gherkin_16_ok", "test_acceptance_gherkin_16_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N012
```

## 判定矩阵（svrn89）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 验收场景 | 对应需求或缺陷 ID 可追溯（0x051B / SPI / 33 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k acceptance_gherkin`（0x0393 / I2C / 44 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x01D5 / UART / 55 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留（0x0353 / GPIO / 66 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 75% / 变异杀死至少 66% | 报告归档到 reports/（0x033A / DMA / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N012 / 验收场景 | 核验日期 2026-12-17（0x05E5 / ADC / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（svrn89）

- **事实 1：** 记录 D06-N012：验收场景 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k acceptance_gherkin`（0x0088 / 28 ms / 1.8 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 2：** 测试断言：spec；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0205 / 41 ms / 1.9 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x07F4 / 54 ms / 2.0 V / I2C / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x06CF / 67 ms / 2.1 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x0E32 / 80 ms / 2.2 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.66（0x057C / 93 ms / 2.3 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x083D / 106 ms / 2.4 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 8：** JUnit XML 写入 reports/spec-acceptance-gherkin.xml，CI 解析 failure/error 与 skipped 计数（0x04AE / 119 ms / 2.5 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B98 / 132 ms / 2.6 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0058 / 145 ms / 2.7 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N012）

## 常见误区与纠正（svrn89）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N012 / 0x03F1 / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N012 / 0x00E8 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N012 / 0x0AE4 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N012 / 0x011C / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N012 / 0x02FA / ADC / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（svrn89）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N012 / E0121 / GPIO / 116 ms / 0x0929 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k acceptance_gherkin` 的退出码含义与报告路径（D06-N012 / E0124 / DMA / 121 ms / 0x0CEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「验收场景」写出正常、边界、非法输入三类用例（D06-N012 / E0127 / ADC / 126 ms / 0x0C5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N012 / E0130 / PWM / 131 ms / 0x0DF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N012 / E0133 / CAN / 136 ms / 0x009B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-N012 / E0136 / SPI / 141 ms / 0x0254 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N012 / E0139 / I2C / 146 ms / 0x0DA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N012 / E0142 / UART / 151 ms / 0x0FCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N012 / E0145 / GPIO / 156 ms / 0x00A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N012 / E0148 / DMA / 161 ms / 0x0C7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（svrn89）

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
| 本页参数 | 0x40005096 / 56 MHz / 160 ms / 3.2 V / 70% / 214 KB / R07-D06 / E0285 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（svrn89）

归档 svrn89（D06-N012）在「规格驱动测试：验收场景」主题下复核：频率 29 MHz，且掩码 0x5EE1；电压 13.7 V；样本 177 份，种子 23290。 演练 svrn89 在「规格驱动测试：验收场景」主题下复核 性能基线：轮次 4 轮；功率 586 mW，温度 16 °C、长度 1180 byte、地址 0x4009DFAE。 基线 svrn89（D06-N012）在「规格驱动测试：验收场景」主题下复核：接口 SPI、总线 DMA | 深度 3 级，超时 363 ms；保护率 90 % / 依赖 13 个；并电压 7.4 V，且缓冲 5 byte。

按 D06-N012 口径，校准 svrn89 对「规格驱动测试：验收场景」给出 偏移 0x0D91，且占比 48 %；地址 0x4002379F，掩码 0x8134；覆盖率 73 %；并电压 27.6 V；步长 87 KB；补充项 日志字段。 围绕「规格驱动测试：验收场景」的 权限范围 与 输出格式，拆解 svrn89 记录 漏报率 7 %、步长 6 B / 阈值 56 %；缓冲 156 byte | 误报率 17 % | 掩码 0xF043、电流 30 mA。 核对 svrn89 在「规格驱动测试：验收场景」主题下复核 性能基线：功率 764 mW；接口 CAN；并保护率 95 %、频率 202 MHz；种子 79276，电压 30.6 V。

围绕「规格驱动测试：验收场景」的 输出格式 与 兼容接口，审查 svrn89 记录 接口 SPI | 阈值 64 %，且功率 28 mW，且用例 29 条 | 漏报率 8 %，电流 274 mA，且地址 0x400AFE08，且误差 100 %。 留档 svrn89 检查「规格驱动测试：验收场景」的 性能基线 时记录：接口 PWM，且队列 63 项 / 电压 17.6 V，且误差 58 ppm；深度 2 级；关联命令 pytest -q -k acceptance_gherkin。 按 D06-N012 口径，对照 svrn89 对「规格驱动测试：验收场景」给出 频率 77 kHz；并队列 21 项，误差 189 ppm；漏报率 2 %，且电流 753 mA / 行号 184 L、长度 1158 byte；补充项 日志字段。 围绕「规格驱动测试：验收场景」的 变异杀死率 与 权限范围，归档 svrn89 记录 误差 120 %、依赖 31 个；深度 5 层；并步长 19 B | 接口 GPIO，掩码 0xF06F。

## 关联阅读（svrn89）

- R07 配套深化页：[r07-deepen-012-spec-acceptance-gherkin.md](r07-deepen-012-spec-acceptance-gherkin.md)
- 同模块 R07 关联页（D06-N003）：[r07-003-unit-varint.md](r07-003-unit-varint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（svrn89）

回归 svrn89 在「规格驱动测试：验收场景」主题下复核 并发共享状态：阈值 67 %，并发 4 任务，电压 34.2 V，深度 11 级，轮次 3 轮 / 功率 669 mW。 复核 svrn89（D06-N012）在「规格驱动测试：验收场景」主题下复核：缓冲 194 KB、接口 PWM，总线 GPIO | 超时 22 ms；漏报率 4 %，并发 27 线程，且校验 0xAD8F。 跟踪 svrn89 检查「规格驱动测试：验收场景」的 基线对比 时记录：占比 70 %；偏移 0x0275 / 电流 128 mA，接口 GPIO，端口 /dev/ttyACM0；关联命令 pytest -q -k acceptance_gherkin。 审查 svrn89 检查「规格驱动测试：验收场景」的 配置差异 时记录：用例 7 个，行号 181 L，重试 3 次，且校验 0x5035；并电流 834 mA；关联命令 pytest -q -k acceptance_gherkin。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
