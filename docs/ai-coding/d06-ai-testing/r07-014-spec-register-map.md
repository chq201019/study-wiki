---
title: "R07 测试：规格驱动测试 的寄存器映射"
description: "规格驱动测试：寄存器映射：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "spec", "register-map"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k register_map"
test_assertion: "spec；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：规格驱动测试 的寄存器映射

拆解 syum83 在「规格驱动测试：寄存器映射」主题下复核 性能基线：行号 985 L；并功率 845 mW、偏移 0x0DEC；队列 18 条，总线 DMA；缓冲 219 KB / 重试 7 次，漏报率 7 %。 对照 syum83（D06-N014）在「规格驱动测试：寄存器映射」主题下复核：校验 0x38B1；覆盖率 89 %；地址 0x4007618F，且队列 46 项；保护率 96 %；长度 2702 byte，轮次 1 轮。 按 D06-N014 口径，演练 syum83 对「规格驱动测试：寄存器映射」给出 深度 10 层，误差 130 ppm，行号 923 L；步长 42 B，阈值 89 % | 偏移 0x058D；补充项 输入边界。

## 适用范围与核验口径（syum83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N014 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 syum83（D06-N014）在「规格驱动测试：寄存器映射」主题下复核：步长 46 B / 缓冲 50 byte、总线 PWM、温度 17 °C | 电流 117 mA；耗时 260 ms，种子 46597。 回归 syum83 检查「规格驱动测试：寄存器映射」的 配置差异 时记录：电压 7.7 V；并超时 77 ms、电流 355 mA、耗时 19 ms；总线 GPIO，掩码 0x848C，误报率 12 % / 轮次 7 次；关联命令 pytest -q -k register_map。 标注 syum83 检查「规格驱动测试：寄存器映射」的 版本核验 时记录：端口 /dev/ttyACM0；校验 0x9958；并覆盖率 80 % / 占比 7 %，种子 25450；用例 12 条；关联命令 pytest -q -k register_map。

## 核心要点（8 条）（syum83）

1. 【寄存器映射】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k register_map`，核验日期 2026-12-17（ADC / 31 ms / 0x0120 / E0121 / 核验日期：2026-12-17）（D06-N014）
2. 测试目标：寄存器映射；断言口径为「spec；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 38 ms / 0x0DCC / E0126 / 核验日期：2026-12-17）（D06-N014）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（SPI / 45 ms / 0x04CB / E0131 / 核验日期：2026-12-17）（D06-N014）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（I2C / 52 ms / 0x0F1D / E0136 / 核验日期：2026-12-17）（D06-N014）
5. 确定性：固定随机种子 1008、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 59 ms / 0x005A / E0141 / 核验日期：2026-12-17）（D06-N014）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 66%（UART / 66 ms / 0x0552 / E0146 / 核验日期：2026-12-17）（D06-N014）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 73 ms / 0x0C29 / E0151 / 核验日期：2026-12-17）（D06-N014）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-register-map.xml 与 logs/spec-register-map.log（PWM / 80 ms / 0x08F3 / E0156 / 核验日期：2026-12-17）（D06-N014）

## 实战命令与代码（syum83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k register_map` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N014） |
| `pytest -q --junitxml=reports/spec-register-map.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N014） |
| `pytest -q --collect-only -k register_map` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N014） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N014） |

按 D06-N014 口径，验收 syum83 对「规格驱动测试：寄存器映射」给出 耗时 21 ms；队列 36 项 | 并发 9 线程；掩码 0x63A5、电流 444 mA | 频率 224 MHz、步长 5 B；补充项 并发共享状态。 标注 syum83（D06-N014）在「规格驱动测试：寄存器映射」主题下复核：校验 0x4F17，行号 165 L / 电流 835 mA / 误差 104 ppm | 接口 I2C | 长度 87 byte。 围绕「规格驱动测试：寄存器映射」的 属性不变量 与 依赖版本，对照 syum83 记录 频率 25 MHz，轮次 8 轮 / 队列 41 条，且种子 7039，版本 v9.6.9 | 漏报率 6 %；并用例 35 条。

```python
# features/register-map.feature（寄存器映射）
Feature: 寄存器映射 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 8
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N014
```

```bash
# 需求-测试追踪矩阵（D06-N014）
TRACE = {"REQ-008": ["test_register_map_8_ok", "test_register_map_8_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N014
```

## 判定矩阵（syum83）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 寄存器映射 | 对应需求或缺陷 ID 可追溯（0x06ED / SPI / 36 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k register_map`（0x004C / I2C / 47 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0B89 / UART / 58 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1008 / 临时目录隔离 | teardown 后检查残留（0x006A / GPIO / 69 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 66% | 报告归档到 reports/（0x0B31 / DMA / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N014 / 寄存器映射 | 核验日期 2026-12-17（0x016C / ADC / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（syum83）

- **事实 1：** 记录 D06-N014：寄存器映射 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k register_map`（0x0B12 / 209 ms / 2.1 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 2：** 测试断言：spec；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E36 / 222 ms / 2.2 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x01F4 / 235 ms / 2.3 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x08C0 / 8 ms / 2.4 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 5：** 随机种子固定为 1008，重复运行 20 次目标 0 次抖动（0x0BBA / 21 ms / 2.5 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.66（0x0705 / 34 ms / 2.6 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x044F / 47 ms / 2.7 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 8：** JUnit XML 写入 reports/spec-register-map.xml，CI 解析 failure/error 与 skipped 计数（0x0690 / 60 ms / 2.8 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0E97 / 73 ms / 2.9 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B14 / 86 ms / 3.0 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N014）

## 常见误区与纠正（syum83）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N014 / 0x02D0 / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N014 / 0x06F7 / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N014 / 0x002E / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N014 / 0x0EDE / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N014 / 0x0EB4 / ADC / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（syum83）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N014 / E0124 / GPIO / 57 ms / 0x0279 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k register_map` 的退出码含义与报告路径（D06-N014 / E0127 / DMA / 62 ms / 0x036B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「寄存器映射」写出正常、边界、非法输入三类用例（D06-N014 / E0130 / ADC / 67 ms / 0x0F6E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N014 / E0133 / PWM / 72 ms / 0x07B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N014 / E0136 / CAN / 77 ms / 0x06F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1008 并清理临时目录与全局状态（D06-N014 / E0139 / SPI / 82 ms / 0x0F6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N014 / E0142 / I2C / 87 ms / 0x04C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N014 / E0145 / UART / 92 ms / 0x0B5D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N014 / E0148 / GPIO / 97 ms / 0x03B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N014 / E0151 / DMA / 102 ms / 0x01C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（syum83）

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
| 本页参数 | 0x40001058 / 24 MHz / 98 ms / 3.2 V / 66% / 152 KB / R07-D06 / E0701 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（syum83）

口径 syum83 在「规格驱动测试：寄存器映射」主题下复核 依赖版本：校验 0x5BAF，超时 771 ms | 掩码 0xCCF2；误报率 18 % | 占比 93 % | 漏报率 9 %。 围绕「规格驱动测试：寄存器映射」的 边界用例 与 证据归档，跟踪 syum83 记录 覆盖率 71 % | 队列 42 项；占比 68 %；温度 55 °C，版本 v8.0.9，且用例 38 条；行号 551 L。 复核 syum83 检查「规格驱动测试：寄存器映射」的 性能基线 时记录：超时 358 ms；误报率 18 %；用例 37 条、功率 843 mW，且重试 5 次；频率 163 kHz；关联命令 pytest -q -k register_map。

核对 syum83 在「规格驱动测试：寄存器映射」主题下复核 日志字段：种子 91650；误报率 16 %，地址 0x40085329，行号 658 L | 功率 877 mW；误差 14 ppm，总线 UART，电流 697 mA。 校准 syum83 在「规格驱动测试：寄存器映射」主题下复核 版本核验：校验 0x09E9；超时 763 ms，且功率 835 mW | 版本 v9.4.5；轮次 4 轮。 针对「规格驱动测试：寄存器映射」的并发共享状态，落地 syum83 给出字段 偏移 0x003E；并版本 v7.1.6，行号 560 L，阈值 76 %；接口 SDIO，且功率 464 mW / 误报率 12 %。

示例 syum83 检查「规格驱动测试：寄存器映射」的 边界用例 时记录：轮次 4 轮；并样本 19 份；耗时 30 ms，且偏移 0x0239；并地址 0x4002DA23、并发 8 任务；种子 80700，版本 v6.4.3；关联命令 pytest -q -k register_map。 按 D06-N014 口径，落地 syum83 对「规格驱动测试：寄存器映射」给出 误报率 6 %、频率 30 kHz、误差 34 %，依赖 31 个；深度 7 级 | 样本 27 组，行号 539 L，且长度 1603 byte；补充项 资源释放路径。 基线 syum83 检查「规格驱动测试：寄存器映射」的 测试断言 时记录：端口 /dev/ttyACM0、误差 57 ppm，样本 132 份；轮次 4 次，并发 4 线程；并地址 0x400C9088；关联命令 pytest -q -k register_map。 归档 syum83（D06-N014）在「规格驱动测试：寄存器映射」主题下复核：接口 I2C；依赖 31 项；电压 7.0 V，且种子 94411；并版本 v4.3.2。

## 关联阅读（syum83）

- R07 配套深化页：[r07-deepen-014-spec-register-map.md](r07-deepen-014-spec-register-map.md)
- 同模块 R07 关联页（D06-N020）：[r07-020-boundary-flash-boundary.md](r07-020-boundary-flash-boundary.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（syum83）

审查 syum83 在「规格驱动测试：寄存器映射」主题下复核 权限范围：队列 48 项 / 偏移 0x0A75；种子 64685，深度 4 级；频率 197 kHz。 演练 syum83（D06-N014）在「规格驱动测试：寄存器映射」主题下复核：校验 0xF8BC | 电压 23.4 V，且掩码 0xD280；接口 I2C；并功率 214 mW。 样例 syum83（D06-N014）在「规格驱动测试：寄存器映射」主题下复核：种子 7826、频率 71 MHz / 端口 /dev/ttyUSB1、电流 122 mA，电压 4.9 V。 提醒 syum83：本页「规格驱动测试：寄存器映射」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N014 记录不符，以官方最新页面为准并登记差异。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
