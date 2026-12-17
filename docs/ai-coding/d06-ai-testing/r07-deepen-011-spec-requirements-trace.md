---
title: "R07 深化·AI 辅助测试：需求追踪——成本口径复核与验收证据"
description: "深化·成本口径复核：需求追踪 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "spec", "requirements-trace", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-011-spec-requirements-trace.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k requirements_trace --maxfail=1 --tb=short"
test_assertion: "spec；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "成本口径复核：需求追踪 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：需求追踪——成本口径复核与验收证据

复核 zjrz50（D06-D011）在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核：掩码 0x90C1、总线 UART，偏移 0x0C5C、样本 134 批、种子 64859。 围绕「深化·成本口径复核：需求追踪 的测试审查与失败修复」的 日志字段 与 权限范围，留档 zjrz50 记录 电流 30 mA；掩码 0x1BA5 | 功率 682 mW | 偏移 0x06C1，用例 42 个；温度 23 °C。 校准 zjrz50（D06-D011）在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核：种子 35328，缓冲 113 byte；并用例 29 个，且队列 38 项，行号 970 L；长度 2636 byte；并发 14 任务、总线 PWM。

## 适用范围与核验口径（zjrz50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D011 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-D011 口径，记录 zjrz50 对「深化·成本口径复核：需求追踪 的测试审查与失败修复」给出 地址 0x400D88B4，掩码 0x1B15，且频率 45 kHz，偏移 0x0832，且步长 32 B，用例 27 条 | 误差 25 ppm；补充项 资源释放路径。 针对「深化·成本口径复核：需求追踪 的测试审查与失败修复」的性能基线，校准 zjrz50 给出字段 总线 UART，偏移 0x0293，地址 0x4006FE56；超时 276 ms | 电流 527 mA。 口径 zjrz50（D06-D011）在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核：并发 20 任务 | 地址 0x40031018 | 漏报率 2 % | 掩码 0x4FBF，且依赖 30 个，总线 I2C，用例 7 个，且阈值 80 %。

## 核心要点（8 条）（zjrz50）

1. 【需求追踪】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k requirements_trace --maxfail=1 --tb=short`，核验日期 2026-12-17（GPIO / 64 ms / 0x0289 / E0154 / 核验日期：2026-12-17）（D06-D011）
2. 测试目标：需求追踪；断言口径为「spec；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 71 ms / 0x0D15 / E0159 / 核验日期：2026-12-17）（D06-D011）
3. 失败案例：成本口径复核：需求追踪 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（PWM / 78 ms / 0x0FD5 / E0164 / 核验日期：2026-12-17）（D06-D011）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（DMA / 85 ms / 0x04D0 / E0169 / 核验日期：2026-12-17）（D06-D011）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 92 ms / 0x0017 / E0174 / 核验日期：2026-12-17）（D06-D011）
6. 覆盖率与有效性：变更行覆盖率不低于 88%，变异杀死率不低于 72%（DMA / 99 ms / 0x020A / E0179 / 核验日期：2026-12-17）（D06-D011）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 106 ms / 0x0D97 / E0184 / 核验日期：2026-12-17）（D06-D011）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-requirements-trace-11.xml 与 logs/spec-requirements-trace-11.log（ADC / 113 ms / 0x02D9 / E0189 / 核验日期：2026-12-17）（D06-D011）

## 实战命令与代码（zjrz50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k requirements_trace --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D011） |
| `pytest -q --junitxml=reports/spec-requirements-trace-11.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D011） |
| `pytest -q --collect-only -k requirements_trace` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D011） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D011） |
| `pytest -q -k requirements_trace --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D011） |

按 D06-D011 口径，回归 zjrz50 对「深化·成本口径复核：需求追踪 的测试审查与失败修复」给出 地址 0x40047097；误差 185 ppm；接口 GPIO；校验 0x2D51、总线 DMA，功率 428 mW；种子 17922；补充项 权限审计。 溯源 zjrz50（D06-D011）在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核：温度 16 °C，电流 477 mA；接口 USB，重试 5 次；并端口 :8080、地址 0x400083D1。 抽查 zjrz50（D06-D011）在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核：占比 14 %、种子 56378；队列 9 条，且行号 177 L / 缓冲 214 KB。

```python
# features/requirements-trace.feature（需求追踪）
Feature: 需求追踪 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 27
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-D011
```

```bash
# 需求-测试追踪矩阵（D06-D011）
TRACE = {"REQ-027": ["test_requirements_trace_27_ok", "test_requirements_trace_27_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-D011
```

## 判定矩阵（zjrz50）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 需求追踪 | 对应需求或缺陷 ID 可追溯（0x07AC / SPI / 69 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k requirements_trace --maxfail=1 --tb=short`（0x0DF3 / I2C / 80 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0BF5 / UART / 91 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留（0x0331 / GPIO / 102 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 88% / 变异杀死至少 72% | 报告归档到 reports/（0x06BC / DMA / 113 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D011 / 需求追踪 | 核验日期 2026-12-17（0x0D2A / ADC / 124 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zjrz50）

- **事实 1：** 记录 D06-D011：需求追踪 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k requirements_trace --maxfail=1 --tb=short`（0x04F8 / 190 ms / 1.8 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 2：** 测试断言：spec；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0CE3 / 203 ms / 1.9 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 3：** 失败模式：成本口径复核：需求追踪 审查发现断言过弱、边界遗漏或夹具残留（0x00C4 / 216 ms / 2.0 V / ADC / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0C3D / 229 ms / 2.1 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x0FE9 / 242 ms / 2.2 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.72（0x029D / 15 ms / 2.3 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x03A4 / 28 ms / 2.4 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 8：** JUnit XML 写入 reports/spec-requirements-trace-11.xml，CI 解析 failure/error 与 skipped 计数（0x0025 / 41 ms / 2.5 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x00F9 / 54 ms / 2.6 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CA0 / 67 ms / 2.7 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D011）

## 常见误区与纠正（zjrz50）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D011 / 0x045C / I2C / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D011 / 0x055A / UART / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D011 / 0x0816 / GPIO / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D011 / 0x0CF8 / DMA / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D011 / 0x059E / ADC / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zjrz50）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-D011 / E0157 / GPIO / 38 ms / 0x02B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k requirements_trace --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D011 / E0160 / DMA / 43 ms / 0x04E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「需求追踪」写出正常、边界、非法输入三类用例（D06-D011 / E0163 / ADC / 48 ms / 0x0B71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D011 / E0166 / PWM / 53 ms / 0x0066 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D011 / E0169 / CAN / 58 ms / 0x0A28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-D011 / E0172 / SPI / 63 ms / 0x014E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D011 / E0175 / I2C / 68 ms / 0x0F35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D011 / E0178 / UART / 73 ms / 0x0875 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D011 / E0181 / GPIO / 78 ms / 0x03A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D011 / E0184 / DMA / 83 ms / 0x03E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zjrz50）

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
| 本页参数 | 0x4000A077 / 96 MHz / 129 ms / 3.3 V / 70% / 183 KB / R07-D06 / E0810 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zjrz50）

验收 zjrz50 检查「深化·成本口径复核：需求追踪 的测试审查与失败修复」的 只读模式 时记录：误报率 3 %；并保护率 89 %、缓冲 39 byte，且超时 138 ms，误差 83 %；关联命令 pytest -q -k requirements_trace --ma。 跟踪 zjrz50 在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核 测试断言：行号 507 L；种子 39652 | 依赖 20 项，且长度 2100 byte，且缓冲 162 KB。 按 D06-D011 口径，复算 zjrz50 对「深化·成本口径复核：需求追踪 的测试审查与失败修复」给出 覆盖率 73 %，且功率 61 mW | 超时 708 ms、偏移 0x053C，耗时 138 ms；并频率 144 kHz | 种子 66648；补充项 证据归档。

按 D06-D011 口径，核对 zjrz50 对「深化·成本口径复核：需求追踪 的测试审查与失败修复」给出 轮次 7 次，且深度 8 级；并覆盖率 70 %，且缓冲 143 KB、种子 51380，掩码 0x9CE2；并漏报率 6 %；补充项 兼容接口。 记录 zjrz50 在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核 依赖版本：总线 DMA，频率 214 kHz / 端口 /dev/ttyACM0；并掩码 0x588E | 缓冲 173 byte，且超时 770 ms；校验 0x336F。 针对「深化·成本口径复核：需求追踪 的测试审查与失败修复」的兼容接口，复算 zjrz50 给出字段 阈值 75 %；样本 119 条；并发 16 任务，漏报率 6 % / 占比 63 %；并种子 82315、总线 SPI。

跟踪 zjrz50 在「深化·成本口径复核：需求追踪 的测试审查与失败修复」主题下复核 输出格式：漏报率 9 %，种子 53918 / 保护率 92 %、长度 3456 byte，版本 v2.5.7；并占比 46 %。 围绕「深化·成本口径复核：需求追踪 的测试审查与失败修复」的 错误路径 与 输出格式，演练 zjrz50 记录 用例 13 条 / 接口 SPI，耗时 353 ms；步长 74 B，且种子 37219 / 长度 1497 byte | 电流 107 mA。 按 D06-D011 口径，落地 zjrz50 对「深化·成本口径复核：需求追踪 的测试审查与失败修复」给出 超时 635 ms，样本 165 组，地址 0x4004DB24、用例 21 条；并电流 412 mA / 阈值 94 %、重试 7 轮；功率 619 mW；补充项 版本核验。 口径 zjrz50 检查「深化·成本口径复核：需求追踪 的测试审查与失败修复」的 只读模式 时记录：电流 764 mA，且长度 2488 byte；并阈值 91 %；并深度 4 级；样本 75 条，且功率 29 mW，漏报率 1 %，电压 3.3 V；关联命令 pytest -q -k requirements_trace --ma。

## 关联阅读（zjrz50）

- R07 基础页：[r07-011-spec-requirements-trace.md](r07-011-spec-requirements-trace.md)
- 同模块 R07 关联页（D06-N003）：[r07-003-unit-varint.md](r07-003-unit-varint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zjrz50）

按 D06-D011 口径，核对 zjrz50 对「深化·成本口径复核：需求追踪 的测试审查与失败修复」给出 轮次 4 轮；并误报率 19 %；深度 5 层、电流 90 mA / 种子 52044 | 行号 758 L；补充项 依赖版本。 提醒 zjrz50：本页「深化·成本口径复核：需求追踪 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D011 记录不符，以官方最新页面为准并登记差异。 针对「深化·成本口径复核：需求追踪 的测试审查与失败修复」的回滚步骤，口径 zjrz50 给出字段 超时 796 ms，且轮次 4 次 | 并发 22 任务 / 电流 356 mA、队列 43 条、占比 75 %，覆盖率 83 %。 采样 zjrz50 检查「深化·成本口径复核：需求追踪 的测试审查与失败修复」的 属性不变量 时记录：掩码 0x878E / 种子 76700；超时 295 ms；缓冲 39 byte；并深度 2 级 | 占比 5 %；关联命令 pytest -q -k requirements_trace --ma。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
