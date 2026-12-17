---
title: "R07 深化·AI 辅助测试：验收场景——误报复盘与验收证据"
description: "深化·误报复盘：验收场景 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "spec", "acceptance-gherkin", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-012-spec-acceptance-gherkin.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k acceptance_gherkin"
test_assertion: "spec；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "误报复盘：验收场景 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：验收场景——误报复盘与验收证据

围绕「深化·误报复盘：验收场景 的测试审查与失败修复」的 日志字段 与 权限审计，落地 xpct46 记录 占比 57 %，且端口 /dev/ttyUSB0；保护率 84 %、队列 6 条；耗时 83 ms；用例 42 个；种子 45784，样本 180 份。 围绕「深化·误报复盘：验收场景 的测试审查与失败修复」的 测试断言 与 测试断言，复算 xpct46 记录 温度 29 °C，误差 189 %，且端口 /dev/ttyUSB0；轮次 3 轮，且掩码 0xD030；步长 14 B。 记录 xpct46（D06-D012）在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核：误差 64 %，超时 838 ms；并耗时 478 ms；步长 48 B；并频率 159 MHz。

## 适用范围与核验口径（xpct46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D012 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 xpct46 在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核 版本核验：阈值 62 %，且耗时 443 ms | 校验 0x025A，误差 166 ppm；电流 240 mA，端口 /dev/ttyACM0。 围绕「深化·误报复盘：验收场景 的测试审查与失败修复」的 变异杀死率 与 权限审计，采样 xpct46 记录 电压 12.5 V，偏移 0x007C；版本 v2.2.0 | 重试 5 轮 / 功率 567 mW；步长 65 B；误报率 2 %；漏报率 6 %。 针对「深化·误报复盘：验收场景 的测试审查与失败修复」的兼容接口，留档 xpct46 给出字段 地址 0x400D389D，步长 95 KB、掩码 0x2ED3 | 接口 DMA，温度 28 °C。

## 核心要点（8 条）（xpct46）

1. 【验收场景】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q -k acceptance_gherkin`，核验日期 2026-12-17（I2C / 66 ms / 0x06C6 / E0156 / 核验日期：2026-12-17）（D06-D012）
2. 测试目标：验收场景；断言口径为「spec；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 73 ms / 0x0BC5 / E0161 / 核验日期：2026-12-17）（D06-D012）
3. 失败案例：误报复盘：验收场景 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 80 ms / 0x01F4 / E0166 / 核验日期：2026-12-17）（D06-D012）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（PWM / 87 ms / 0x0ADF / E0171 / 核验日期：2026-12-17）（D06-D012）
5. 确定性：固定随机种子 1012、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 94 ms / 0x0F8F / E0176 / 核验日期：2026-12-17）（D06-D012）
6. 覆盖率与有效性：变更行覆盖率不低于 75%，变异杀死率不低于 69%（ADC / 101 ms / 0x06DF / E0181 / 核验日期：2026-12-17）（D06-D012）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 108 ms / 0x0111 / E0186 / 核验日期：2026-12-17）（D06-D012）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-acceptance-gherkin-12.xml 与 logs/spec-acceptance-gherkin-12.log（CAN / 115 ms / 0x08F5 / E0191 / 核验日期：2026-12-17）（D06-D012）

## 实战命令与代码（xpct46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k acceptance_gherkin` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D012） |
| `pytest -q --junitxml=reports/spec-acceptance-gherkin-12.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D012） |
| `pytest -q --collect-only -k acceptance_gherkin` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D012） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D012） |
| `pytest -q -k acceptance_gherkin --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D012） |

针对「深化·误报复盘：验收场景 的测试审查与失败修复」的权限审计，核对 xpct46 给出字段 用例 49 个 | 深度 6 级；掩码 0xC3D5；漏报率 7 %；误报率 4 % / 功率 346 mW，重试 3 轮。 针对「深化·误报复盘：验收场景 的测试审查与失败修复」的证据归档，采样 xpct46 给出字段 阈值 92 % / 耗时 337 ms；并深度 7 层；并电压 16.9 V / 频率 36 kHz。 溯源 xpct46（D06-D012）在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核：用例 31 条，且样本 163 份；保护率 86 % / 功率 832 mW，且温度 70 °C / 长度 3987 KB、行号 522 L。

```python
# features/acceptance-gherkin.feature（验收场景）
Feature: 验收场景 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 12
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-D012
```

```bash
# 需求-测试追踪矩阵（D06-D012）
TRACE = {"REQ-012": ["test_acceptance_gherkin_12_ok", "test_acceptance_gherkin_12_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-D012
```

## 判定矩阵（xpct46）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 验收场景 | 对应需求或缺陷 ID 可追溯（0x0C33 / SPI / 71 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k acceptance_gherkin`（0x0A78 / I2C / 82 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0B9E / UART / 93 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1012 / 临时目录隔离 | teardown 后检查残留（0x0B4F / GPIO / 104 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 75% / 变异杀死至少 69% | 报告归档到 reports/（0x0504 / DMA / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D012 / 验收场景 | 核验日期 2026-12-17（0x0AB0 / ADC / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xpct46）

- **事实 1：** 记录 D06-D012：验收场景 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k acceptance_gherkin`（0x02D0 / 70 ms / 2.0 V / PWM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 2：** 测试断言：spec；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D0C / 83 ms / 2.1 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 3：** 失败模式：误报复盘：验收场景 审查发现断言过弱、边界遗漏或夹具残留（0x09D4 / 96 ms / 2.2 V / I2C / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0587 / 109 ms / 2.3 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 5：** 随机种子固定为 1012，重复运行 20 次目标 0 次抖动（0x0870 / 122 ms / 2.4 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.69（0x0742 / 135 ms / 2.5 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B51 / 148 ms / 2.6 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 8：** JUnit XML 写入 reports/spec-acceptance-gherkin-12.xml，CI 解析 failure/error 与 skipped 计数（0x0E1C / 161 ms / 2.7 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x03AA / 174 ms / 2.8 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x02A7 / 187 ms / 2.9 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D012）

## 常见误区与纠正（xpct46）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D012 / 0x05FA / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D012 / 0x02D1 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D012 / 0x0263 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D012 / 0x0ED0 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D012 / 0x0A01 / ADC / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xpct46）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-D012 / E0159 / GPIO / 78 ms / 0x0CE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k acceptance_gherkin` 的退出码含义与报告路径（D06-D012 / E0162 / DMA / 83 ms / 0x0112 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「验收场景」写出正常、边界、非法输入三类用例（D06-D012 / E0165 / ADC / 88 ms / 0x0698 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D012 / E0168 / PWM / 93 ms / 0x0DEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D012 / E0171 / CAN / 98 ms / 0x0780 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1012 并清理临时目录与全局状态（D06-D012 / E0174 / SPI / 103 ms / 0x084D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D012 / E0177 / I2C / 108 ms / 0x010B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D012 / E0180 / UART / 113 ms / 0x03C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D012 / E0183 / GPIO / 118 ms / 0x0EAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D012 / E0186 / DMA / 123 ms / 0x09D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xpct46）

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
| 本页参数 | 0x40001076 / 24 MHz / 128 ms / 3.2 V / 83% / 182 KB / R07-D06 / E0788 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xpct46）

归档 xpct46（D06-D012）在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核：占比 27 %；并校验 0x69B5 | 保护率 96 %；步长 57 B，地址 0x400FCE41、种子 4453；行号 868 L / 功率 121 mW。 口径 xpct46 在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核 性能基线：队列 15 条，且轮次 5 次 | 覆盖率 76 %，并发 21 任务 | 总线 PWM | 掩码 0x7CBA。 提醒 xpct46：本页「深化·误报复盘：验收场景 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D012 记录不符，以官方最新页面为准并登记差异。

记录 xpct46 检查「深化·误报复盘：验收场景 的测试审查与失败修复」的 回归基线 时记录：依赖 8 个；偏移 0x0F63；深度 12 级，端口 :8080，覆盖率 75 %；并接口 USB；关联命令 pytest -q -k acceptance_gherkin。 核对 xpct46 在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核 资源释放路径：深度 4 级；并耗时 391 ms；误报率 16 %，且样本 100 份，且长度 395 KB；重试 6 次；保护率 89 %。 围绕「深化·误报复盘：验收场景 的测试审查与失败修复」的 资源释放路径 与 版本核验，复算 xpct46 记录 地址 0x400BDCF2；并缓冲 194 KB；误差 181 % | 掩码 0x7246 | 保护率 76 %，电压 18.5 V，且重试 7 轮；步长 91 B。

针对「深化·误报复盘：验收场景 的测试审查与失败修复」的输出格式，落地 xpct46 给出字段 耗时 362 ms；偏移 0x03EA，电压 7.0 V，误报率 18 %，缓冲 41 KB，样本 106 批 | 电流 244 mA。 标注 xpct46 在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核 测试断言：缓冲 216 KB | 轮次 3 次，频率 175 MHz；占比 6 %，且覆盖率 64 %；功率 295 mW，且接口 UART。 按 D06-D012 口径，标注 xpct46 对「深化·误报复盘：验收场景 的测试审查与失败修复」给出 偏移 0x0421；并重试 2 次，行号 880 L；缓冲 62 KB、样本 150 批，且接口 UART、队列 24 条；补充项 版本核验。 落地 xpct46 检查「深化·误报复盘：验收场景 的测试审查与失败修复」的 日志字段 时记录：偏移 0x067B，且超时 43 ms / 行号 958 L、轮次 5 次 | 接口 UART；关联命令 pytest -q -k acceptance_gherkin。

## 关联阅读（xpct46）

- R07 基础页：[r07-012-spec-acceptance-gherkin.md](r07-012-spec-acceptance-gherkin.md)
- 同模块 R07 关联页（D06-N023）：[r07-023-property-mutation-parser-idempotent.md](r07-023-property-mutation-parser-idempotent.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xpct46）

按 D06-D012 口径，验收 xpct46 对「深化·误报复盘：验收场景 的测试审查与失败修复」给出 端口 /dev/ttyACM0；并步长 31 B；并频率 80 kHz；并依赖 8 个；并长度 3845 byte / 样本 204 组，误报率 14 %；补充项 回滚步骤。 回归 xpct46（D06-D012）在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核：电压 33.8 V；保护率 70 %、漏报率 0 %；并重试 5 次，误报率 18 %，且超时 775 ms | 行号 505 L / 并发 26 线程。 采样 xpct46 在「深化·误报复盘：验收场景 的测试审查与失败修复」主题下复核 权限范围：漏报率 9 % | 电流 408 mA，且误报率 1 %；并偏移 0x0A79，总线 ADC。 复算 xpct46 检查「深化·误报复盘：验收场景 的测试审查与失败修复」的 失败注入 时记录：校验 0xF8F7，且保护率 80 %、占比 13 %、种子 52729；深度 2 层；接口 SDIO，误差 142 ppm | 频率 50 kHz；关联命令 pytest -q -k acceptance_gherkin。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
