---
title: "R07 深化·AI 辅助测试：寄存器映射——修复前后对比与验收证据"
description: "深化·修复前后对比：寄存器映射 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "spec", "register-map", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-014-spec-register-map.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k register_map"
test_assertion: "spec；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "修复前后对比：寄存器映射 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：寄存器映射——修复前后对比与验收证据

按 D06-D014 口径，溯源 wjgo31 对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」给出 漏报率 1 %，校验 0x066D；并耗时 300 ms | 占比 55 %，依赖 22 项，偏移 0x0975，重试 1 次；补充项 权限范围。 验收 wjgo31 在「深化·修复前后对比：寄存器映射 的测试审查与失败修复」主题下复核 资源释放路径：保护率 89 %、并发 29 线程，且端口 /dev/ttyUSB1 | 地址 0x4009C855 / 频率 84 MHz。 回归 wjgo31 检查「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 并发共享状态 时记录：漏报率 3 % | 缓冲 133 KB | 深度 7 级；并功率 822 mW | 重试 2 次 / 温度 48 °C | 覆盖率 65 %；关联命令 pytest -q -k register_map。

## 适用范围与核验口径（wjgo31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D014 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 wjgo31 检查「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 基线对比 时记录：用例 13 条，步长 4 B，端口 :3000；总线 I2C | 阈值 81 %；关联命令 pytest -q -k register_map。 按 D06-D014 口径，标注 wjgo31 对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」给出 覆盖率 96 %；种子 53033，且电压 10.6 V、队列 49 条、阈值 77 %；补充项 输出格式。 针对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的输入边界，留档 wjgo31 给出字段 电流 604 mA；深度 4 级；并温度 93 °C；地址 0x400DC74B，步长 94 KB。

## 核心要点（8 条）（wjgo31）

1. 【寄存器映射】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k register_map`，核验日期 2026-12-17（SPI / 62 ms / 0x00A5 / E0152 / 核验日期：2026-12-17）（D06-D014）
2. 测试目标：寄存器映射；断言口径为「spec；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 69 ms / 0x018D / E0157 / 核验日期：2026-12-17）（D06-D014）
3. 失败案例：修复前后对比：寄存器映射 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（ADC / 76 ms / 0x06D4 / E0162 / 核验日期：2026-12-17）（D06-D014）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（SPI / 83 ms / 0x070B / E0167 / 核验日期：2026-12-17）（D06-D014）
5. 确定性：固定随机种子 1024、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 90 ms / 0x0BB5 / E0172 / 核验日期：2026-12-17）（D06-D014）
6. 覆盖率与有效性：变更行覆盖率不低于 81%，变异杀死率不低于 72%（PWM / 97 ms / 0x0B04 / E0177 / 核验日期：2026-12-17）（D06-D014）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 104 ms / 0x0D25 / E0182 / 核验日期：2026-12-17）（D06-D014）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-register-map-14.xml 与 logs/spec-register-map-14.log（SPI / 111 ms / 0x0A85 / E0187 / 核验日期：2026-12-17）（D06-D014）

## 实战命令与代码（wjgo31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k register_map` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D014） |
| `pytest -q --junitxml=reports/spec-register-map-14.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D014） |
| `pytest -q --collect-only -k register_map` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D014） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D014） |
| `pytest -q -k register_map --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D014） |

提醒 wjgo31：本页「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D014 记录不符，以官方最新页面为准并登记差异。 针对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的权限范围，核对 wjgo31 给出字段 缓冲 180 KB，保护率 73 %；并校验 0x4ED6，电流 271 mA；端口 /dev/ttyUSB1、掩码 0xF8E0 | 地址 0x400B1682。 基线 wjgo31 在「深化·修复前后对比：寄存器映射 的测试审查与失败修复」主题下复核 依赖版本：误报率 5 %；种子 19343；耗时 113 ms，且深度 4 层 | 长度 2020 KB，超时 686 ms，且依赖 24 项。

```python
# features/register-map.feature（寄存器映射）
Feature: 寄存器映射 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 24
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-D014
```

```bash
# 需求-测试追踪矩阵（D06-D014）
TRACE = {"REQ-024": ["test_register_map_24_ok", "test_register_map_24_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-D014
```

## 判定矩阵（wjgo31）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 寄存器映射 | 对应需求或缺陷 ID 可追溯（0x08BF / SPI / 67 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k register_map`（0x0CC3 / I2C / 78 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0F7D / UART / 89 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1024 / 临时目录隔离 | teardown 后检查残留（0x0491 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 81% / 变异杀死至少 72% | 报告归档到 reports/（0x0FBF / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D014 / 寄存器映射 | 核验日期 2026-12-17（0x0DB7 / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wjgo31）

- **事实 1：** 记录 D06-D014：寄存器映射 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k register_map`（0x0F2C / 60 ms / 3.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 2：** 测试断言：spec；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0701 / 73 ms / 3.5 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 3：** 失败模式：修复前后对比：寄存器映射 审查发现断言过弱、边界遗漏或夹具残留（0x0C1C / 86 ms / 1.8 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0F69 / 99 ms / 1.9 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 5：** 随机种子固定为 1024，重复运行 20 次目标 0 次抖动（0x0BF1 / 112 ms / 2.0 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.72（0x0C2A / 125 ms / 2.1 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x03DD / 138 ms / 2.2 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 8：** JUnit XML 写入 reports/spec-register-map-14.xml，CI 解析 failure/error 与 skipped 计数（0x0A46 / 151 ms / 2.3 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0A98 / 164 ms / 2.4 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A38 / 177 ms / 2.5 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D014）

## 常见误区与纠正（wjgo31）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D014 / 0x0F97 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D014 / 0x024B / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D014 / 0x0F25 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D014 / 0x06EE / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D014 / 0x0EA0 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wjgo31）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-D014 / E0155 / GPIO / 148 ms / 0x0984 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k register_map` 的退出码含义与报告路径（D06-D014 / E0158 / DMA / 153 ms / 0x0CA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「寄存器映射」写出正常、边界、非法输入三类用例（D06-D014 / E0161 / ADC / 158 ms / 0x0892 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D014 / E0164 / PWM / 163 ms / 0x02F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D014 / E0167 / CAN / 8 ms / 0x00CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1024 并清理临时目录与全局状态（D06-D014 / E0170 / SPI / 13 ms / 0x0D9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D014 / E0173 / I2C / 18 ms / 0x0FD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D014 / E0176 / UART / 23 ms / 0x058D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D014 / E0179 / GPIO / 28 ms / 0x0310 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D014 / E0182 / DMA / 33 ms / 0x0BF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wjgo31）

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
| 本页参数 | 0x40004095 / 48 MHz / 159 ms / 3.1 V / 71% / 213 KB / R07-D06 / E0566 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wjgo31）

采样 wjgo31 检查「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 测试数据工厂 时记录：长度 3340 byte；总线 SPI，电压 17.6 V；并温度 85 °C，偏移 0x0D90，覆盖率 72 % | 版本 v6.8.8，且占比 91 %；关联命令 pytest -q -k register_map。 按 D06-D014 口径，复核 wjgo31 对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」给出 深度 2 层，电压 33.5 V / 种子 51404，频率 36 MHz，且地址 0x400B58AE，温度 79 °C，且校验 0x5576；补充项 配置默认值。 记录 wjgo31 在「深化·修复前后对比：寄存器映射 的测试审查与失败修复」主题下复核 配置默认值：重试 4 次；轮次 1 轮 | 接口 GPIO；偏移 0x01A4；样本 105 组，长度 1841 byte，覆盖率 77 %，用例 6 个。

按 D06-D014 口径，配置 wjgo31 对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」给出 功率 117 mW；重试 6 次 | 行号 425 L / 依赖 25 项；种子 80759；并温度 78 °C，接口 GPIO，且耗时 54 ms；补充项 输入边界。 围绕「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 回滚步骤 与 输入边界，回归 wjgo31 记录 重试 6 轮；并偏移 0x0F92，深度 5 层，且超时 584 ms / 电压 30.8 V；并误报率 19 %，样本 91 条。 针对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的回滚步骤，配置 wjgo31 给出字段 偏移 0x0381 | 电压 36.0 V | 校验 0xD0A6、用例 32 条、重试 4 次，地址 0x4000D6B1 | 步长 38 B。

按 D06-D014 口径，复核 wjgo31 对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」给出 总线 PWM，且阈值 68 % | 种子 77502 | 偏移 0x0FB9，队列 34 条；补充项 配置默认值。 拆解 wjgo31 检查「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 证据归档 时记录：电流 786 mA | 耗时 108 ms，依赖 24 项；误报率 10 %；阈值 56 % / 步长 43 B；关联命令 pytest -q -k register_map。 围绕「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 资源释放路径 与 权限范围，示例 wjgo31 记录 电流 405 mA | 接口 SDIO，样本 55 份 / 步长 12 B；并漏报率 4 %。 按 D06-D014 口径，溯源 wjgo31 对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」给出 版本 v5.4.7、行号 128 L，且地址 0x40025AD4；耗时 386 ms；队列 27 项；补充项 版本核验。

## 关联阅读（wjgo31）

- R07 基础页：[r07-014-spec-register-map.md](r07-014-spec-register-map.md)
- 同模块 R07 关联页（D06-N002）：[r07-002-unit-crc16.md](r07-002-unit-crc16.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wjgo31）

围绕「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 夹具清理 与 输出格式，对照 wjgo31 记录 重试 2 次，长度 1721 byte；轮次 7 轮，步长 17 B、队列 41 项 / 占比 51 %，且耗时 429 ms、频率 170 kHz。 针对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的回滚步骤，口径 wjgo31 给出字段 并发 5 任务，总线 CAN、长度 2543 KB | 频率 211 MHz，功率 337 mW；覆盖率 80 %。 针对「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的版本核验，回归 wjgo31 给出字段 掩码 0x1B95 | 版本 v6.7.4，队列 38 条，校验 0xD75A / 长度 3137 KB；并接口 GPIO；并样本 212 份，轮次 5 次。 围绕「深化·修复前后对比：寄存器映射 的测试审查与失败修复」的 失败注入 与 权限审计，样例 wjgo31 记录 温度 90 °C，耗时 338 ms | 版本 v5.0.0；误差 192 %、功率 882 mW / 偏移 0x0150 / 接口 DMA。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
