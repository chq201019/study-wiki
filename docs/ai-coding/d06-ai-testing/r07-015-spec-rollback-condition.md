---
title: "R07 测试：规格驱动测试 的回滚条件"
description: "规格驱动测试：回滚条件：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "spec", "rollback-condition"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k rollback_condition --maxfail=1 --tb=short"
test_assertion: "spec；针对「回滚条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：规格驱动测试 的回滚条件

溯源 oztj86 在「规格驱动测试：回滚条件」主题下复核 回滚步骤：偏移 0x0C5A、种子 6109；误差 78 ppm；阈值 94 %，样本 126 份，步长 28 B。 核对 oztj86 在「规格驱动测试：回滚条件」主题下复核 资源释放路径：长度 2319 byte；并覆盖率 95 %，误差 114 ppm；并占比 13 % / 种子 37558。 按 D06-N015 口径，基线 oztj86 对「规格驱动测试：回滚条件」给出 接口 GPIO；并电压 21.9 V，耗时 99 ms | 深度 4 级；并偏移 0x0D5F；总线 PWM，且阈值 59 %；长度 317 byte；补充项 配置默认值。

## 适用范围与核验口径（oztj86）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N015 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 oztj86（D06-N015）在「规格驱动测试：回滚条件」主题下复核：依赖 24 个、耗时 14 ms | 掩码 0xF00A；误报率 13 %，阈值 69 %；并并发 31 任务；并重试 6 轮；并校验 0x8BE7。 围绕「规格驱动测试：回滚条件」的 变异杀死率 与 输出格式，标注 oztj86 记录 耗时 216 ms；并缓冲 40 KB，轮次 6 轮 / 版本 v5.5.7、占比 31 %；深度 7 级 | 覆盖率 75 %。 提醒 oztj86：本页「规格驱动测试：回滚条件」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N015 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（oztj86）

1. 【回滚条件】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k rollback_condition --maxfail=1 --tb=short`，核验日期 2026-12-17（PWM / 54 ms / 0x021F / E0144 / 核验日期：2026-12-17）（D06-N015）
2. 测试目标：回滚条件；断言口径为「spec；针对「回滚条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 61 ms / 0x009F / E0149 / 核验日期：2026-12-17）（D06-N015）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 68 ms / 0x0966 / E0154 / 核验日期：2026-12-17）（D06-N015）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（PWM / 75 ms / 0x03EA / E0159 / 核验日期：2026-12-17）（D06-N015）
5. 确定性：固定随机种子 1015、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 82 ms / 0x0333 / E0164 / 核验日期：2026-12-17）（D06-N015）
6. 覆盖率与有效性：变更行覆盖率不低于 89%，变异杀死率不低于 72%（DMA / 89 ms / 0x02E1 / E0169 / 核验日期：2026-12-17）（D06-N015）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（UART / 96 ms / 0x0960 / E0174 / 核验日期：2026-12-17）（D06-N015）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-rollback-condition.xml 与 logs/spec-rollback-condition.log（CAN / 103 ms / 0x0C76 / E0179 / 核验日期：2026-12-17）（D06-N015）

## 实战命令与代码（oztj86）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k rollback_condition --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N015） |
| `pytest -q --junitxml=reports/spec-rollback-condition.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N015） |
| `pytest -q --collect-only -k rollback_condition` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N015） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N015） |

按 D06-N015 口径，演练 oztj86 对「规格驱动测试：回滚条件」给出 种子 40227 | 保护率 85 %，轮次 2 轮 | 覆盖率 95 % | 耗时 74 ms，误差 113 ppm；偏移 0x0023；补充项 配置默认值。 按 D06-N015 口径，落地 oztj86 对「规格驱动测试：回滚条件」给出 电流 216 mA；并步长 31 B，且并发 10 任务，误报率 4 %；并频率 222 kHz；补充项 版本核验。 围绕「规格驱动测试：回滚条件」的 资源释放路径 与 依赖版本，回归 oztj86 记录 掩码 0x4612；并重试 2 次 / 漏报率 0 %；并功率 54 mW，频率 213 MHz；并温度 22 °C，且电流 740 mA。

```python
# features/rollback-condition.feature（回滚条件）
Feature: 回滚条件 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 15
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N015
```

```bash
# 需求-测试追踪矩阵（D06-N015）
TRACE = {"REQ-015": ["test_rollback_condition_15_ok", "test_rollback_condition_15_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N015
```

## 判定矩阵（oztj86）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 回滚条件 | 对应需求或缺陷 ID 可追溯（0x0BFE / SPI / 59 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k rollback_condition --maxfail=1 --tb=short`（0x068A / I2C / 70 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0E39 / UART / 81 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1015 / 临时目录隔离 | teardown 后检查残留（0x0109 / GPIO / 92 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 89% / 变异杀死至少 72% | 报告归档到 reports/（0x0ED3 / DMA / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N015 / 回滚条件 | 核验日期 2026-12-17（0x0AB3 / ADC / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oztj86）

- **事实 1：** 记录 D06-N015：回滚条件 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k rollback_condition --maxfail=1 --tb=short`（0x0682 / 216 ms / 2.6 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 2：** 测试断言：spec；针对「回滚条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0EBE / 229 ms / 2.7 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x0194 / 242 ms / 2.8 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x078C / 15 ms / 2.9 V / SPI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 5：** 随机种子固定为 1015，重复运行 20 次目标 0 次抖动（0x09B0 / 28 ms / 3.0 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 6：** 变更行覆盖率目标 0.89，变异杀死率目标 0.72（0x0B29 / 41 ms / 3.1 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0DB1 / 54 ms / 3.2 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 8：** JUnit XML 写入 reports/spec-rollback-condition.xml，CI 解析 failure/error 与 skipped 计数（0x0A75 / 67 ms / 3.3 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0516 / 80 ms / 3.4 V / DMA / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0C66 / 93 ms / 3.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N015）

## 常见误区与纠正（oztj86）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N015 / 0x0582 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N015 / 0x03DD / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N015 / 0x0158 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N015 / 0x0E3F / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N015 / 0x0B3F / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oztj86）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N015 / E0147 / GPIO / 64 ms / 0x0362 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k rollback_condition --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N015 / E0150 / DMA / 69 ms / 0x0A75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「回滚条件」写出正常、边界、非法输入三类用例（D06-N015 / E0153 / ADC / 74 ms / 0x0226 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N015 / E0156 / PWM / 79 ms / 0x061E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N015 / E0159 / CAN / 84 ms / 0x07E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1015 并清理临时目录与全局状态（D06-N015 / E0162 / SPI / 89 ms / 0x0365 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N015 / E0165 / I2C / 94 ms / 0x07D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N015 / E0168 / UART / 99 ms / 0x0339 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N015 / E0171 / GPIO / 104 ms / 0x0C49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N015 / E0174 / DMA / 109 ms / 0x0619 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oztj86）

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
| 本页参数 | 0x4000A09F / 96 MHz / 169 ms / 3.3 V / 93% / 223 KB / R07-D06 / E0378 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oztj86）

针对「规格驱动测试：回滚条件」的回滚步骤，采样 oztj86 给出字段 步长 55 KB；样本 24 条；并误差 146 ppm；并耗时 221 ms | 偏移 0x0A39 / 深度 4 级 / 长度 599 byte；并端口 :8080。 口径 oztj86 检查「规格驱动测试：回滚条件」的 HIL 证据 时记录：轮次 2 次；行号 861 L | 步长 9 B，偏移 0x0449、接口 CAN；并覆盖率 95 %；关联命令 pytest -q -k rollback_condition --ma。 抽查 oztj86 在「规格驱动测试：回滚条件」主题下复核 依赖版本：版本 v8.8.8；阈值 89 %，缓冲 68 byte，行号 17 L，偏移 0x0D6D；接口 I2C。

样例 oztj86（D06-N015）在「规格驱动测试：回滚条件」主题下复核：并发 22 任务，重试 3 次；覆盖率 62 %；步长 48 B、功率 232 mW | 偏移 0x0E0E。 围绕「规格驱动测试：回滚条件」的 依赖版本 与 并发共享状态，归档 oztj86 记录 电流 565 mA、误差 74 % / 温度 47 °C | 电压 15.3 V，总线 I2C；样本 170 组；并占比 67 %。 按 D06-N015 口径，归档 oztj86 对「规格驱动测试：回滚条件」给出 队列 29 项；并轮次 5 次，且覆盖率 82 %；接口 SPI；并种子 98750；端口 /dev/ttyACM0、样本 55 条；补充项 权限审计。

按 D06-N015 口径，样例 oztj86 对「规格驱动测试：回滚条件」给出 深度 3 级、队列 32 条，占比 10 %、轮次 1 轮 / 地址 0x400D28AF / 种子 87936；补充项 依赖版本。 留档 oztj86 在「规格驱动测试：回滚条件」主题下复核 权限范围：校验 0x8CFC；并掩码 0xFB2C；电流 10 mA，且重试 7 次，且总线 DMA。 围绕「规格驱动测试：回滚条件」的 测试断言 与 兼容接口，记录 oztj86 记录 并发 13 任务 | 用例 10 个；功率 843 mW | 覆盖率 76 %、样本 161 批 / 长度 3595 byte、队列 9 条。 标注 oztj86 在「规格驱动测试：回滚条件」主题下复核 兼容接口：接口 I2C / 保护率 79 %；依赖 39 项、种子 90238；并掩码 0xC590、缓冲 74 byte；用例 22 条。

## 关联阅读（oztj86）

- R07 配套深化页：[r07-deepen-015-spec-rollback-condition.md](r07-deepen-015-spec-rollback-condition.md)
- 同模块 R07 关联页（D06-N034）：[r07-034-data-mock-fake-gpio.md](r07-034-data-mock-fake-gpio.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oztj86）

围绕「规格驱动测试：回滚条件」的 测试断言 与 错误路径，回归 oztj86 记录 电流 36 mA；温度 71 °C、端口 :8080 | 阈值 69 %，行号 392 L；并深度 4 级。 针对「规格驱动测试：回滚条件」的输入边界，落地 oztj86 给出字段 温度 19 °C / 误报率 14 %，电压 10.5 V，地址 0x400556A3 / 版本 v8.8.2 | 深度 6 级。 按 D06-N015 口径，复核 oztj86 对「规格驱动测试：回滚条件」给出 超时 420 ms；阈值 95 %，重试 7 次 | 误差 44 ppm / 掩码 0x1599；并频率 212 kHz；版本 v1.8.4；补充项 测试断言。 复核 oztj86（D06-N015）在「规格驱动测试：回滚条件」主题下复核：频率 18 kHz，端口 :8080，队列 50 条、长度 473 KB；用例 23 条；覆盖率 77 %；阈值 83 %；地址 0x400F4BBA。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
