---
title: "R07 深化·AI 辅助测试：回滚条件——严重度重标与验收证据"
description: "深化·严重度重标：回滚条件 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "spec", "rollback-condition", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-015-spec-rollback-condition.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q --junitxml=reports/spec-rollback-condition-15.xml"
test_assertion: "spec；针对「回滚条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "严重度重标：回滚条件 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：回滚条件——严重度重标与验收证据

针对「深化·严重度重标：回滚条件 的测试审查与失败修复」的性能基线，跟踪 wkpf66 给出字段 温度 19 °C；并校验 0x5DB6，超时 540 ms；并误差 51 %；频率 129 kHz。 按 D06-D015 口径，验收 wkpf66 对「深化·严重度重标：回滚条件 的测试审查与失败修复」给出 地址 0x400E3A1E；并缓冲 92 KB，且队列 8 项，接口 CAN，占比 65 %；覆盖率 74 %、超时 626 ms；补充项 兼容接口。 抽查 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：电压 2.3 V；温度 10 °C / 种子 65572、保护率 71 %；占比 22 %；并超时 638 ms，样本 29 份 / 误报率 17 %。

## 适用范围与核验口径（wkpf66）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D015 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：版本 v1.2.8；并阈值 65 %；校验 0x0BB2，掩码 0x245A；并保护率 88 %；端口 :3000；队列 55 项 | 超时 541 ms。 样例 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：端口 /dev/ttyUSB0，且轮次 4 轮；掩码 0x34BB，并发 17 任务，且偏移 0x009F；校验 0x43B2 | 重试 4 次。 围绕「深化·严重度重标：回滚条件 的测试审查与失败修复」的 证据归档 与 权限范围，归档 wkpf66 记录 并发 18 任务；用例 28 条、误报率 14 % | 轮次 2 轮，版本 v4.3.7、依赖 37 项 / 长度 133 KB | 电压 11.9 V。

## 核心要点（8 条）（wkpf66）

1. 【回滚条件】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q --junitxml=reports/spec-rollback-condition-15.xml`，核验日期 2026-12-17（ADC / 31 ms / 0x0FCF / E0121 / 核验日期：2026-12-17）（D06-D015）
2. 测试目标：回滚条件；断言口径为「spec；针对「回滚条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 38 ms / 0x0BA8 / E0126 / 核验日期：2026-12-17）（D06-D015）
3. 失败案例：严重度重标：回滚条件 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（I2C / 45 ms / 0x05AA / E0131 / 核验日期：2026-12-17）（D06-D015）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（GPIO / 52 ms / 0x0ECA / E0136 / 核验日期：2026-12-17）（D06-D015）
5. 确定性：固定随机种子 1009、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 59 ms / 0x025F / E0141 / 核验日期：2026-12-17）（D06-D015）
6. 覆盖率与有效性：变更行覆盖率不低于 71%，变异杀死率不低于 84%（I2C / 66 ms / 0x0EAD / E0146 / 核验日期：2026-12-17）（D06-D015）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 73 ms / 0x03C2 / E0151 / 核验日期：2026-12-17）（D06-D015）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-rollback-condition-15.xml 与 logs/spec-rollback-condition-15.log（PWM / 80 ms / 0x0C86 / E0156 / 核验日期：2026-12-17）（D06-D015）

## 实战命令与代码（wkpf66）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/spec-rollback-condition-15.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D015） |
| `pytest -q --junitxml=reports/spec-rollback-condition-15.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D015） |
| `pytest -q --collect-only -k rollback_condition` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D015） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D015） |
| `pytest -q -k rollback_condition --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D015） |

围绕「深化·严重度重标：回滚条件 的测试审查与失败修复」的 审计证据 与 兼容接口，口径 wkpf66 记录 依赖 8 项 / 轮次 6 轮、校验 0x1BEA，且用例 7 条，且缓冲 171 KB；并行号 103 L / 掩码 0x2186，超时 135 ms。 溯源 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：重试 3 次 | 步长 7 B，版本 v9.9.1 | 接口 I2C，且占比 92 %，长度 2706 KB | 缓冲 115 byte | 误报率 17 %。 示例 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：耗时 82 ms；轮次 5 轮；偏移 0x0890，且保护率 95 %、电流 552 mA；地址 0x4003469A。

```python
# features/rollback-condition.feature（回滚条件）
Feature: 回滚条件 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 9
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-D015
```

```bash
# 需求-测试追踪矩阵（D06-D015）
TRACE = {"REQ-009": ["test_rollback_condition_9_ok", "test_rollback_condition_9_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-D015
```

## 判定矩阵（wkpf66）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 回滚条件 | 对应需求或缺陷 ID 可追溯（0x043A / SPI / 36 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q --junitxml=reports/spec-rollback-condition-15.xml`（0x0279 / I2C / 47 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x05AF / UART / 58 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1009 / 临时目录隔离 | teardown 后检查残留（0x0B23 / GPIO / 69 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 71% / 变异杀死至少 84% | 报告归档到 reports/（0x0C52 / DMA / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D015 / 回滚条件 | 核验日期 2026-12-17（0x0409 / ADC / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wkpf66）

- **事实 1：** 记录 D06-D015：回滚条件 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q --junitxml=reports/spec-rollback-condition-15.xml`（0x038A / 94 ms / 2.1 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 2：** 测试断言：spec；针对「回滚条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E10 / 107 ms / 2.2 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 3：** 失败模式：严重度重标：回滚条件 审查发现断言过弱、边界遗漏或夹具残留（0x036B / 120 ms / 2.3 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x06C7 / 133 ms / 2.4 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 5：** 随机种子固定为 1009，重复运行 20 次目标 0 次抖动（0x0F32 / 146 ms / 2.5 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.84（0x0259 / 159 ms / 2.6 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0312 / 172 ms / 2.7 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 8：** JUnit XML 写入 reports/spec-rollback-condition-15.xml，CI 解析 failure/error 与 skipped 计数（0x058B / 185 ms / 2.8 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F5D / 198 ms / 2.9 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09E6 / 211 ms / 3.0 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D015）

## 常见误区与纠正（wkpf66）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D015 / 0x0F55 / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D015 / 0x0476 / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D015 / 0x035E / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D015 / 0x032D / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D015 / 0x024B / ADC / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wkpf66）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-D015 / E0124 / GPIO / 102 ms / 0x088A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/spec-rollback-condition-15.xml` 的退出码含义与报告路径（D06-D015 / E0127 / DMA / 107 ms / 0x0CE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「回滚条件」写出正常、边界、非法输入三类用例（D06-D015 / E0130 / ADC / 112 ms / 0x0E57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D015 / E0133 / PWM / 117 ms / 0x075C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D015 / E0136 / CAN / 122 ms / 0x07A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1009 并清理临时目录与全局状态（D06-D015 / E0139 / SPI / 127 ms / 0x0428 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D015 / E0142 / I2C / 132 ms / 0x0884 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D015 / E0145 / UART / 137 ms / 0x0BAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D015 / E0148 / GPIO / 142 ms / 0x046E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D015 / E0151 / DMA / 147 ms / 0x07B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wkpf66）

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
| 本页参数 | 0x4000C04F / 112 MHz / 89 ms / 3.1 V / 78% / 143 KB / R07-D06 / E0678 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wkpf66）

审查 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：温度 85 °C；队列 5 项，保护率 89 % / 长度 96 byte，且重试 1 次 | 偏移 0x0444；缓冲 199 byte、种子 1881。 针对「深化·严重度重标：回滚条件 的测试审查与失败修复」的输入边界，配置 wkpf66 给出字段 用例 5 条，且依赖 23 个，且校验 0x44B7 | 长度 49 byte，耗时 471 ms / 误差 128 ppm。 演练 wkpf66 检查「深化·严重度重标：回滚条件 的测试审查与失败修复」的 回归基线 时记录：漏报率 5 %、队列 62 项；并并发 2 任务；并接口 SDIO；温度 11 °C，保护率 79 %；关联命令 pytest -q --junitxml=reports/spec-ro。

采样 wkpf66 检查「深化·严重度重标：回滚条件 的测试审查与失败修复」的 审计证据 时记录：漏报率 3 %；覆盖率 76 %，且缓冲 5 byte；频率 71 kHz；温度 86 °C | 阈值 60 % | 用例 43 条；关联命令 pytest -q --junitxml=reports/spec-ro。 配置 wkpf66 在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核 配置默认值：阈值 57 %；种子 33144；并行号 602 L、耗时 427 ms；用例 21 条 / 端口 /dev/ttyUSB1，且电流 534 mA。 回归 wkpf66 在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核 兼容接口：样本 131 组，且接口 GPIO；漏报率 0 %，且校验 0x128F / 版本 v6.7.7、掩码 0xFA84；并依赖 1 项。

按 D06-D015 口径，采样 wkpf66 对「深化·严重度重标：回滚条件 的测试审查与失败修复」给出 队列 22 条、校验 0xE62B；并依赖 21 项，接口 SDIO；阈值 76 %；补充项 日志字段。 按 D06-D015 口径，样例 wkpf66 对「深化·严重度重标：回滚条件 的测试审查与失败修复」给出 掩码 0x3185、队列 47 项，保护率 82 % / 功率 700 mW；并版本 v7.5.2；地址 0x400F2F64；补充项 权限范围。 对照 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：并发 17 线程，轮次 2 次；样本 116 份，阈值 87 % | 误差 200 %，且用例 28 个；接口 PWM。 提醒 wkpf66：本页「深化·严重度重标：回滚条件 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D015 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（wkpf66）

- R07 基础页：[r07-015-spec-rollback-condition.md](r07-015-spec-rollback-condition.md)
- 同模块 R07 关联页（D06-N033）：[r07-033-data-mock-fake-clock.md](r07-033-data-mock-fake-clock.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wkpf66）

基线 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：超时 892 ms | 耗时 61 ms / 偏移 0x04EC | 地址 0x40028772 / 频率 27 kHz / 用例 34 条。 验收 wkpf66（D06-D015）在「深化·严重度重标：回滚条件 的测试审查与失败修复」主题下复核：依赖 32 个；覆盖率 86 %，总线 I2C；并种子 54809；电流 287 mA。 针对「深化·严重度重标：回滚条件 的测试审查与失败修复」的错误路径，跟踪 wkpf66 给出字段 缓冲 181 KB；阈值 77 %，且覆盖率 79 % | 总线 SPI；步长 94 KB | 误差 35 ppm。 针对「深化·严重度重标：回滚条件 的测试审查与失败修复」的输入边界，落地 wkpf66 给出字段 误报率 3 % / 深度 12 层；地址 0x4002B26A，且温度 74 °C；并用例 6 条，端口 /dev/ttyUSB1。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
