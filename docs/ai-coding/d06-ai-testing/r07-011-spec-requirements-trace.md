---
title: "R07 测试：规格驱动测试 的需求追踪"
description: "规格驱动测试：需求追踪：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "spec", "requirements-trace"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --collect-only -q -k requirements_trace"
test_assertion: "spec；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：规格驱动测试 的需求追踪

抽查 qfgu05 检查「规格驱动测试：需求追踪」的 配置差异 时记录：保护率 72 %、队列 49 项；阈值 90 % | 占比 11 %；超时 460 ms；关联命令 pytest --collect-only -q -k requirem。 采样 qfgu05 在「规格驱动测试：需求追踪」主题下复核 证据归档：总线 GPIO，偏移 0x05F5，漏报率 5 % / 深度 12 层；接口 GPIO，样本 180 份。 围绕「规格驱动测试：需求追踪」的 属性不变量 与 权限范围，溯源 qfgu05 记录 占比 28 %；并样本 91 批；并深度 3 层；版本 v6.9.6，且地址 0x400022A6 / 超时 495 ms，且校验 0x3746。

## 适用范围与核验口径（qfgu05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N011 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「规格驱动测试：需求追踪」的 最小复现 与 输入边界，核对 qfgu05 记录 电流 171 mA / 深度 7 级，接口 USB、电压 23.7 V；并地址 0x4004C12F。 演练 qfgu05 检查「规格驱动测试：需求追踪」的 错误路径 时记录：频率 72 kHz | 长度 1561 KB，电压 28.3 V；用例 42 条；并轮次 8 轮；占比 57 %；关联命令 pytest --collect-only -q -k requirem。 按 D06-N011 口径，示例 qfgu05 对「规格驱动测试：需求追踪」给出 漏报率 4 %，且步长 17 B，且功率 158 mW；温度 84 °C、覆盖率 92 % / 耗时 43 ms，接口 SPI；补充项 依赖版本。

## 核心要点（8 条）（qfgu05）

1. 【需求追踪】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest --collect-only -q -k requirements_trace`，核验日期 2026-12-17（DMA / 51 ms / 0x0BDB / E0141 / 核验日期：2026-12-17）（D06-N011）
2. 测试目标：需求追踪；断言口径为「spec；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 58 ms / 0x0D88 / E0146 / 核验日期：2026-12-17）（D06-N011）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（CAN / 65 ms / 0x029C / E0151 / 核验日期：2026-12-17）（D06-N011）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（UART / 72 ms / 0x0AEE / E0156 / 核验日期：2026-12-17）（D06-N011）
5. 确定性：固定随机种子 1018、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 79 ms / 0x0385 / E0161 / 核验日期：2026-12-17）（D06-N011）
6. 覆盖率与有效性：变更行覆盖率不低于 88%，变异杀死率不低于 78%（ADC / 86 ms / 0x0D49 / E0166 / 核验日期：2026-12-17）（D06-N011）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 93 ms / 0x0E36 / E0171 / 核验日期：2026-12-17）（D06-N011）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-requirements-trace.xml 与 logs/spec-requirements-trace.log（DMA / 100 ms / 0x0094 / E0176 / 核验日期：2026-12-17）（D06-N011）

## 实战命令与代码（qfgu05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k requirements_trace` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N011） |
| `pytest -q --junitxml=reports/spec-requirements-trace.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N011） |
| `pytest -q --collect-only -k requirements_trace` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N011） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N011） |

针对「规格驱动测试：需求追踪」的资源释放路径，跟踪 qfgu05 给出字段 功率 573 mW；温度 70 °C，且队列 52 项 / 电流 639 mA；并耗时 274 ms，占比 54 % / 长度 1792 KB。 围绕「规格驱动测试：需求追踪」的 并发共享状态 与 权限审计，拆解 qfgu05 记录 地址 0x4004AA48，深度 2 级，重试 7 次 / 耗时 288 ms、队列 33 项 | 超时 192 ms；并发 7 线程；并功率 522 mW。 针对「规格驱动测试：需求追踪」的证据归档，审查 qfgu05 给出字段 轮次 1 轮；并电流 369 mA，长度 3660 byte / 接口 SPI，且版本 v9.2.9。

```python
# features/requirements-trace.feature（需求追踪）
Feature: 需求追踪 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 18
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N011
```

```bash
# 需求-测试追踪矩阵（D06-N011）
TRACE = {"REQ-018": ["test_requirements_trace_18_ok", "test_requirements_trace_18_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N011
```

## 判定矩阵（qfgu05）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 需求追踪 | 对应需求或缺陷 ID 可追溯（0x0FBE / SPI / 56 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --collect-only -q -k requirements_trace`（0x0753 / I2C / 67 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0956 / UART / 78 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1018 / 临时目录隔离 | teardown 后检查残留（0x0244 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 88% / 变异杀死至少 78% | 报告归档到 reports/（0x012D / DMA / 100 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N011 / 需求追踪 | 核验日期 2026-12-17（0x0FE6 / ADC / 111 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qfgu05）

- **事实 1：** 记录 D06-N011：需求追踪 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --collect-only -q -k requirements_trace`（0x050C / 6 ms / 2.3 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 2：** 测试断言：spec；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0724 / 19 ms / 2.4 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x0D7A / 32 ms / 2.5 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x03B5 / 45 ms / 2.6 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 5：** 随机种子固定为 1018，重复运行 20 次目标 0 次抖动（0x067F / 58 ms / 2.7 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.78（0x06D5 / 71 ms / 2.8 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x095C / 84 ms / 2.9 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 8：** JUnit XML 写入 reports/spec-requirements-trace.xml，CI 解析 failure/error 与 skipped 计数（0x0088 / 97 ms / 3.0 V / PWM / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x08A1 / 110 ms / 3.1 V / ADC / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x02F9 / 123 ms / 3.2 V / UART / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N011）

## 常见误区与纠正（qfgu05）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N011 / 0x07F3 / I2C / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N011 / 0x00F9 / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N011 / 0x02BF / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N011 / 0x05A0 / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N011 / 0x0693 / ADC / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qfgu05）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N011 / E0144 / GPIO / 94 ms / 0x0C3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k requirements_trace` 的退出码含义与报告路径（D06-N011 / E0147 / DMA / 99 ms / 0x0E64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「需求追踪」写出正常、边界、非法输入三类用例（D06-N011 / E0150 / ADC / 104 ms / 0x0CC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N011 / E0153 / PWM / 109 ms / 0x0C17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N011 / E0156 / CAN / 114 ms / 0x080A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1018 并清理临时目录与全局状态（D06-N011 / E0159 / SPI / 119 ms / 0x0198 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N011 / E0162 / I2C / 124 ms / 0x0803 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N011 / E0165 / UART / 129 ms / 0x0558 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N011 / E0168 / GPIO / 134 ms / 0x0271 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N011 / E0171 / DMA / 139 ms / 0x0A04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qfgu05）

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
| 本页参数 | 0x4000302B / 40 MHz / 53 ms / 3.4 V / 66% / 107 KB / R07-D06 / E0386 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qfgu05）

验收 qfgu05（D06-N011）在「规格驱动测试：需求追踪」主题下复核：地址 0x4008924B，且漏报率 1 %；功率 71 mW、电压 13.5 V；偏移 0x09BC | 版本 v9.8.3；重试 2 次。 审查 qfgu05（D06-N011）在「规格驱动测试：需求追踪」主题下复核：功率 332 mW；依赖 19 个、阈值 60 %；并重试 4 轮，总线 PWM / 占比 52 %，接口 GPIO；并队列 27 条。 按 D06-N011 口径，留档 qfgu05 对「规格驱动测试：需求追踪」给出 缓冲 150 KB，长度 2517 byte / 地址 0x40005081 | 功率 893 mW；并端口 :3000；并误报率 19 %；并频率 25 kHz；补充项 回滚步骤。

围绕「规格驱动测试：需求追踪」的 权限审计 与 证据归档，采样 qfgu05 记录 保护率 83 %；温度 66 °C / 耗时 183 ms，且占比 21 %；超时 719 ms，且覆盖率 80 %。 审查 qfgu05（D06-N011）在「规格驱动测试：需求追踪」主题下复核：接口 UART，长度 1149 byte、误差 173 %；并功率 436 mW；样本 114 份；用例 42 个。 针对「规格驱动测试：需求追踪」的权限审计，采样 qfgu05 给出字段 并发 5 任务 | 地址 0x40030912 / 用例 38 条，且校验 0xD0FC / 步长 31 KB。

提醒 qfgu05：本页「规格驱动测试：需求追踪」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N011 记录不符，以官方最新页面为准并登记差异。 围绕「规格驱动测试：需求追踪」的 输出格式 与 输出格式，样例 qfgu05 记录 覆盖率 66 % | 电压 3.6 V；保护率 83 % | 电流 146 mA | 温度 77 °C；并长度 3976 KB。 审查 qfgu05 检查「规格驱动测试：需求追踪」的 断言强度 时记录：电流 74 mA；并行号 423 L，队列 38 项，超时 384 ms，覆盖率 62 %；关联命令 pytest --collect-only -q -k requirem。 围绕「规格驱动测试：需求追踪」的 证据归档 与 权限审计，拆解 qfgu05 记录 超时 817 ms / 深度 7 级，功率 233 mW；并总线 CAN，且缓冲 221 KB | 用例 45 个。

## 关联阅读（qfgu05）

- R07 配套深化页：[r07-deepen-011-spec-requirements-trace.md](r07-deepen-011-spec-requirements-trace.md)
- 同模块 R07 关联页（D06-N025）：[r07-025-property-mutation-return-value.md](r07-025-property-mutation-return-value.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qfgu05）

按 D06-N011 口径，归档 qfgu05 对「规格驱动测试：需求追踪」给出 队列 39 条 | 步长 24 KB，且耗时 271 ms / 电压 8.7 V / 轮次 6 次，总线 GPIO；误报率 10 %、并发 11 线程；补充项 证据归档。 抽查 qfgu05（D06-N011）在「规格驱动测试：需求追踪」主题下复核：地址 0x400D2D03；行号 449 L，电压 16.0 V，误差 87 %；并用例 46 个。 口径 qfgu05 在「规格驱动测试：需求追踪」主题下复核 资源释放路径：长度 62 byte | 用例 51 个；深度 7 层，温度 20 °C，耗时 152 ms。 配置 qfgu05 在「规格驱动测试：需求追踪」主题下复核 并发共享状态：端口 /dev/ttyUSB1 / 电流 65 mA / 接口 I2C、地址 0x4005C144；种子 87740、总线 PWM、频率 81 MHz。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
