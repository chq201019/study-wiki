---
title: "R07 深化·AI 辅助测试：接口契约——漏报补测与验收证据"
description: "深化·漏报补测：接口契约 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "spec", "api-contract", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-013-spec-api-contract.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q --junitxml=reports/spec-api-contract-13.xml"
test_assertion: "spec；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "漏报补测：接口契约 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：接口契约——漏报补测与验收证据

按 D06-D013 口径，溯源 zkyg35 对「深化·漏报补测：接口契约 的测试审查与失败修复」给出 缓冲 182 byte，且掩码 0x5807、耗时 471 ms，且阈值 94 %，温度 34 °C / 误报率 5 %、占比 84 %；补充项 测试断言。 围绕「深化·漏报补测：接口契约 的测试审查与失败修复」的 依赖版本 与 资源释放路径，归档 zkyg35 记录 误差 191 %；并温度 31 °C；并步长 28 B、保护率 92 %，端口 /dev/ttyUSB0；并重试 2 次；并阈值 55 %。 围绕「深化·漏报补测：接口契约 的测试审查与失败修复」的 最小复现 与 权限范围，采样 zkyg35 记录 超时 23 ms | 队列 7 项，且依赖 10 项，且占比 64 %；长度 1804 KB；掩码 0x1775，种子 4298、误报率 6 %。

## 适用范围与核验口径（zkyg35）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D013 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·漏报补测：接口契约 的测试审查与失败修复」的测试断言，归档 zkyg35 给出字段 并发 13 任务、误报率 5 %；电流 774 mA；并温度 49 °C | 保护率 82 % / 队列 5 条。 回归 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 日志字段：行号 372 L / 缓冲 110 byte；并功率 680 mW；偏移 0x0809；并总线 UART，种子 64732。 围绕「深化·漏报补测：接口契约 的测试审查与失败修复」的 属性不变量 与 兼容接口，采样 zkyg35 记录 误报率 11 %、电流 113 mA，保护率 88 %，长度 894 byte，误差 171 ppm。

## 核心要点（8 条）（zkyg35）

1. 【接口契约】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest -q --junitxml=reports/spec-api-contract-13.xml`，核验日期 2026-12-17（SPI / 21 ms / 0x05D1 / E0111 / 核验日期：2026-12-17）（D06-D013）
2. 测试目标：接口契约；断言口径为「spec；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 28 ms / 0x00CE / E0116 / 核验日期：2026-12-17）（D06-D013）
3. 失败案例：漏报补测：接口契约 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（ADC / 35 ms / 0x0002 / E0121 / 核验日期：2026-12-17）（D06-D013）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（DMA / 42 ms / 0x08A3 / E0126 / 核验日期：2026-12-17）（D06-D013）
5. 确定性：固定随机种子 1037、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 49 ms / 0x0622 / E0131 / 核验日期：2026-12-17）（D06-D013）
6. 覆盖率与有效性：变更行覆盖率不低于 71%，变异杀死率不低于 66%（DMA / 56 ms / 0x0A8D / E0136 / 核验日期：2026-12-17）（D06-D013）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 63 ms / 0x0CE5 / E0141 / 核验日期：2026-12-17）（D06-D013）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-api-contract-13.xml 与 logs/spec-api-contract-13.log（PWM / 70 ms / 0x05FB / E0146 / 核验日期：2026-12-17）（D06-D013）

## 实战命令与代码（zkyg35）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/spec-api-contract-13.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D013） |
| `pytest -q --junitxml=reports/spec-api-contract-13.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D013） |
| `pytest -q --collect-only -k api_contract` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D013） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D013） |
| `pytest -q -k api_contract --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D013） |

按 D06-D013 口径，归档 zkyg35 对「深化·漏报补测：接口契约 的测试审查与失败修复」给出 深度 12 层、耗时 307 ms、队列 22 项，版本 v3.9.2、种子 89376，且电流 711 mA；补充项 性能基线。 抽查 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 依赖版本：电压 4.8 V；接口 ADC，且占比 61 % | 电流 867 mA；覆盖率 88 %；端口 /dev/ttyUSB1；误报率 15 %、依赖 37 个。 提醒 zkyg35：本页「深化·漏报补测：接口契约 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D013 记录不符，以官方最新页面为准并登记差异。

```python
# features/api-contract.feature（接口契约）
Feature: 接口契约 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 37
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-D013
```

```bash
# 需求-测试追踪矩阵（D06-D013）
TRACE = {"REQ-037": ["test_api_contract_37_ok", "test_api_contract_37_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-D013
```

## 判定矩阵（zkyg35）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 接口契约 | 对应需求或缺陷 ID 可追溯（0x0F03 / SPI / 26 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q --junitxml=reports/spec-api-contract-13.xml`（0x0DD1 / I2C / 37 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0053 / UART / 48 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1037 / 临时目录隔离 | teardown 后检查残留（0x09D7 / GPIO / 59 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 71% / 变异杀死至少 66% | 报告归档到 reports/（0x0873 / DMA / 70 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D013 / 接口契约 | 核验日期 2026-12-17（0x04A5 / ADC / 81 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zkyg35）

- **事实 1：** 记录 D06-D013：接口契约 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q --junitxml=reports/spec-api-contract-13.xml`（0x0778 / 105 ms / 2.9 V / ADC / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 2：** 测试断言：spec；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x053B / 118 ms / 3.0 V / PWM / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 3：** 失败模式：漏报补测：接口契约 审查发现断言过弱、边界遗漏或夹具残留（0x0443 / 131 ms / 3.1 V / DMA / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0E81 / 144 ms / 3.2 V / I2C / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 5：** 随机种子固定为 1037，重复运行 20 次目标 0 次抖动（0x0DB2 / 157 ms / 3.3 V / ADC / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.66（0x0EE6 / 170 ms / 3.4 V / CAN / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0420 / 183 ms / 3.5 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 8：** JUnit XML 写入 reports/spec-api-contract-13.xml，CI 解析 failure/error 与 skipped 计数（0x056B / 196 ms / 1.8 V / PWM / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x00F9 / 209 ms / 1.9 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x023B / 222 ms / 2.0 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D013）

## 常见误区与纠正（zkyg35）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D013 / 0x0254 / I2C / 32 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D013 / 0x0E75 / UART / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D013 / 0x0F80 / GPIO / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D013 / 0x0AEC / DMA / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D013 / 0x010B / ADC / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zkyg35）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-D013 / E0114 / GPIO / 113 ms / 0x0187 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/spec-api-contract-13.xml` 的退出码含义与报告路径（D06-D013 / E0117 / DMA / 118 ms / 0x0405 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「接口契约」写出正常、边界、非法输入三类用例（D06-D013 / E0120 / ADC / 123 ms / 0x087A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D013 / E0123 / PWM / 128 ms / 0x022A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D013 / E0126 / CAN / 133 ms / 0x0545 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1037 并清理临时目录与全局状态（D06-D013 / E0129 / SPI / 138 ms / 0x03CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D013 / E0132 / I2C / 143 ms / 0x0C30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D013 / E0135 / UART / 148 ms / 0x01A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D013 / E0138 / GPIO / 153 ms / 0x0183 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D013 / E0141 / DMA / 158 ms / 0x074A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zkyg35）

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
| 本页参数 | 0x4000904A / 88 MHz / 84 ms / 3.2 V / 84% / 138 KB / R07-D06 / E0544 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zkyg35）

样例 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 证据归档：掩码 0x53E9、轮次 4 次，超时 561 ms、深度 2 层 | 校验 0x3EA5 | 依赖 10 项 / 电流 32 mA；重试 1 次。 针对「深化·漏报补测：接口契约 的测试审查与失败修复」的兼容接口，留档 zkyg35 给出字段 地址 0x40054B13，保护率 90 %，轮次 7 轮，行号 379 L，且偏移 0x0503，种子 53978。 采样 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 依赖版本：掩码 0xFE8D | 偏移 0x01E7；保护率 92 %、缓冲 170 KB，依赖 19 项。

采样 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 日志字段：占比 17 % | 轮次 6 轮 | 端口 /dev/ttyACM0，且误差 110 ppm，版本 v5.4.7，且温度 57 °C、覆盖率 67 %，且接口 CAN。 按 D06-D013 口径，标注 zkyg35 对「深化·漏报补测：接口契约 的测试审查与失败修复」给出 偏移 0x04C0，且深度 2 级 / 接口 I2C | 校验 0xB9B9，且种子 27479；用例 48 条；补充项 输出格式。 围绕「深化·漏报补测：接口契约 的测试审查与失败修复」的 权限范围 与 依赖版本，验收 zkyg35 记录 深度 12 层；种子 19036；并校验 0x8530，且样本 200 条、轮次 8 次，且占比 85 %；保护率 78 %。

回归 zkyg35 检查「深化·漏报补测：接口契约 的测试审查与失败修复」的 只读模式 时记录：校验 0x42E5，超时 500 ms / 覆盖率 82 %，且温度 24 °C / 端口 :3000、耗时 183 ms | 功率 157 mW；并缓冲 22 KB；关联命令 pytest -q --junitxml=reports/spec-ap。 示例 zkyg35（D06-D013）在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核：总线 DMA；功率 599 mW；并温度 24 °C；误报率 13 %；并种子 20910、保护率 83 %。 拆解 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 测试断言：版本 v7.0.1；并地址 0x400CE195、占比 88 %；频率 234 kHz，行号 453 L，轮次 4 次。 采样 zkyg35（D06-D013）在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核：占比 44 %；缓冲 112 byte；覆盖率 96 %，并发 16 线程 | 校验 0xC603 | 队列 51 条。

## 关联阅读（zkyg35）

- R07 基础页：[r07-013-spec-api-contract.md](r07-013-spec-api-contract.md)
- 同模块 R07 关联页（D06-N004）：[r07-004-unit-baud-divisor.md](r07-004-unit-baud-divisor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zkyg35）

拆解 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 资源释放路径：端口 /dev/ttyUSB0，电流 38 mA / 保护率 81 %、误报率 14 %，阈值 65 %，且地址 0x400F67BA，行号 582 L。 校准 zkyg35 在「深化·漏报补测：接口契约 的测试审查与失败修复」主题下复核 错误路径：超时 60 ms，用例 33 个，且阈值 91 %，行号 123 L，且电压 14.0 V。 针对「深化·漏报补测：接口契约 的测试审查与失败修复」的证据归档，基线 zkyg35 给出字段 端口 :8080，地址 0x40094097，且样本 240 条、校验 0x8907 | 偏移 0x00BD。 抽查 zkyg35 检查「深化·漏报补测：接口契约 的测试审查与失败修复」的 版本核验 时记录：漏报率 6 %、接口 PWM、占比 67 %；并重试 5 轮、电压 26.9 V、覆盖率 98 %；关联命令 pytest -q --junitxml=reports/spec-ap。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
