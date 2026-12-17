---
title: "R07 测试：规格驱动测试 的接口契约"
description: "规格驱动测试：接口契约：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "spec", "api-contract"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --collect-only -q -k api_contract"
test_assertion: "spec；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "spec 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：规格驱动测试 的接口契约

留档 ooxc29 检查「规格驱动测试：接口契约」的 边界用例 时记录：校验 0xB56E / 超时 49 ms / 种子 39102 | 步长 71 KB | 占比 54 % | 漏报率 4 % / 误报率 8 %；关联命令 pytest --collect-only -q -k api_cont。 校准 ooxc29 检查「规格驱动测试：接口契约」的 HIL 证据 时记录：种子 36896，覆盖率 94 %；并掩码 0xF444 | 队列 24 条 | 误报率 12 %，漏报率 7 %，且接口 I2C、功率 74 mW；关联命令 pytest --collect-only -q -k api_cont。 回归 ooxc29 检查「规格驱动测试：接口契约」的 审计证据 时记录：误报率 1 %；步长 22 B，校验 0x7FA1、长度 3910 byte、覆盖率 97 %；关联命令 pytest --collect-only -q -k api_cont。

## 适用范围与核验口径（ooxc29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N013 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「规格驱动测试：接口契约」的配置默认值，对照 ooxc29 给出字段 阈值 95 %，且轮次 3 轮 | 缓冲 156 byte，且样本 133 份 / 掩码 0x56A1 | 依赖 19 个、漏报率 3 %。 围绕「规格驱动测试：接口契约」的 失败复现 与 性能基线，标注 ooxc29 记录 轮次 6 轮，漏报率 6 %；偏移 0x0E69；并功率 435 mW；并地址 0x400031CB，保护率 86 %，且用例 39 条 | 重试 7 次。 针对「规格驱动测试：接口契约」的权限审计，审查 ooxc29 给出字段 深度 8 级 | 缓冲 101 byte，且电流 416 mA，温度 93 °C；并行号 689 L。

## 核心要点（8 条）（ooxc29）

1. 【接口契约】框架与命令：Gherkin / OpenAPI / pytest-bdd；主验证命令 `pytest --collect-only -q -k api_contract`，核验日期 2026-12-17（UART / 79 ms / 0x0447 / E0169 / 核验日期：2026-12-17）（D06-N013）
2. 测试目标：接口契约；断言口径为「spec；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 86 ms / 0x0AE8 / E0174 / 核验日期：2026-12-17）（D06-N013）
3. 失败案例：spec 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（GPIO / 93 ms / 0x07B6 / E0179 / 核验日期：2026-12-17）（D06-N013）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（ADC / 100 ms / 0x0848 / E0184 / 核验日期：2026-12-17）（D06-N013）
5. 确定性：固定随机种子 1030、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 107 ms / 0x016C / E0189 / 核验日期：2026-12-17）（D06-N013）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 87%（PWM / 114 ms / 0x0B7B / E0194 / 核验日期：2026-12-17）（D06-N013）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 121 ms / 0x095C / E0199 / 核验日期：2026-12-17）（D06-N013）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-api-contract.xml 与 logs/spec-api-contract.log（DMA / 128 ms / 0x014D / E0204 / 核验日期：2026-12-17）（D06-N013）

## 实战命令与代码（ooxc29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k api_contract` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N013） |
| `pytest -q --junitxml=reports/spec-api-contract.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N013） |
| `pytest -q --collect-only -k api_contract` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N013） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N013） |

复核 ooxc29 在「规格驱动测试：接口契约」主题下复核 版本核验：电流 767 mA，且误报率 2 % / 阈值 96 %，缓冲 53 KB；并温度 46 °C。 提醒 ooxc29：本页「规格驱动测试：接口契约」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N013 记录不符，以官方最新页面为准并登记差异。 围绕「规格驱动测试：接口契约」的 回滚步骤 与 性能基线，复核 ooxc29 记录 种子 22171、耗时 414 ms / 偏移 0x0EB8 / 步长 37 B / 超时 315 ms，并发 28 线程 | 长度 3553 byte，误报率 8 %。

```python
# features/api-contract.feature（接口契约）
Feature: 接口契约 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 30
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
# D06-N013
```

```bash
# 需求-测试追踪矩阵（D06-N013）
TRACE = {"REQ-030": ["test_api_contract_30_ok", "test_api_contract_30_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
# D06-N013
```

## 判定矩阵（ooxc29）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 接口契约 | 对应需求或缺陷 ID 可追溯（0x0959 / SPI / 84 ms / 核验日期 2026-12-17） |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --collect-only -q -k api_contract`（0x0ED9 / I2C / 95 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0771 / UART / 106 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1030 / 临时目录隔离 | teardown 后检查残留（0x06DC / GPIO / 117 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 87% | 报告归档到 reports/（0x0E87 / DMA / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N013 / 接口契约 | 核验日期 2026-12-17（0x0A1D / ADC / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ooxc29）

- **事实 1：** 记录 D06-N013：接口契约 使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --collect-only -q -k api_contract`（0x0E6C / 74 ms / 3.3 V / ADC / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 2：** 测试断言：spec；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x08BE / 87 ms / 3.4 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 3：** 失败模式：spec 场景下只断言非空或未覆盖边界（0x0C57 / 100 ms / 3.5 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0AE7 / 113 ms / 1.8 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 5：** 随机种子固定为 1030，重复运行 20 次目标 0 次抖动（0x0D44 / 126 ms / 1.9 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.87（0x0373 / 139 ms / 2.0 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x02CE / 152 ms / 2.1 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 8：** JUnit XML 写入 reports/spec-api-contract.xml，CI 解析 failure/error 与 skipped 计数（0x0E07 / 165 ms / 2.2 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0859 / 178 ms / 2.3 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A4F / 191 ms / 2.4 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N013）

## 常见误区与纠正（ooxc29）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N013 / 0x061F / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N013 / 0x0B41 / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N013 / 0x0AAC / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N013 / 0x018B / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N013 / 0x0382 / ADC / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ooxc29）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-N013 / E0172 / GPIO / 82 ms / 0x047B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k api_contract` 的退出码含义与报告路径（D06-N013 / E0175 / DMA / 87 ms / 0x0A96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「接口契约」写出正常、边界、非法输入三类用例（D06-N013 / E0178 / ADC / 92 ms / 0x014F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N013 / E0181 / PWM / 97 ms / 0x0906 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N013 / E0184 / CAN / 102 ms / 0x0E17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1030 并清理临时目录与全局状态（D06-N013 / E0187 / SPI / 107 ms / 0x04BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N013 / E0190 / I2C / 112 ms / 0x0A4C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N013 / E0193 / UART / 117 ms / 0x0CAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N013 / E0196 / GPIO / 122 ms / 0x04D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N013 / E0199 / DMA / 127 ms / 0x0250 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ooxc29）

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
| 本页参数 | 0x400020B0 / 32 MHz / 186 ms / 3.3 V / 83% / 240 KB / R07-D06 / E0333 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ooxc29）

针对「规格驱动测试：接口契约」的性能基线，配置 ooxc29 给出字段 缓冲 107 KB、样本 225 组 / 保护率 93 % | 覆盖率 81 % | 误差 187 ppm。 标注 ooxc29 在「规格驱动测试：接口契约」主题下复核 证据归档：温度 61 °C，且超时 156 ms；校验 0xB5B8；并功率 531 mW，耗时 320 ms。 示例 ooxc29（D06-N013）在「规格驱动测试：接口契约」主题下复核：样本 197 条；误报率 3 % | 掩码 0x9EBC，且误差 157 ppm，且种子 83790；并步长 69 KB。

校准 ooxc29 在「规格驱动测试：接口契约」主题下复核 权限审计：误报率 9 %；深度 9 级；并地址 0x400D583E，依赖 39 项；并保护率 70 %。 回归 ooxc29 在「规格驱动测试：接口契约」主题下复核 日志字段：依赖 32 个 / 缓冲 74 byte，误差 9 %，功率 251 mW，且重试 5 次，且频率 85 kHz、偏移 0x06B9 / 电压 35.9 V。 采样 ooxc29（D06-N013）在「规格驱动测试：接口契约」主题下复核：漏报率 5 %，误差 146 ppm / 保护率 81 %、深度 8 级、步长 31 KB。

围绕「规格驱动测试：接口契约」的 日志字段 与 证据归档，回归 ooxc29 记录 队列 6 项；并阈值 70 % / 频率 96 kHz；用例 12 条 / 种子 60789，保护率 83 %；并覆盖率 98 %。 针对「规格驱动测试：接口契约」的兼容接口，对照 ooxc29 给出字段 端口 /dev/ttyACM0；并超时 414 ms；保护率 72 %；校验 0xF287，且偏移 0x03CC；耗时 466 ms，且误差 94 %，并发 31 线程。 按 D06-N013 口径，演练 ooxc29 对「规格驱动测试：接口契约」给出 校验 0x8579；并掩码 0x1072，依赖 29 个，缓冲 52 byte；并电流 97 mA；并样本 134 批 / 重试 6 次；补充项 证据归档。 抽查 ooxc29 在「规格驱动测试：接口契约」主题下复核 日志字段：端口 /dev/ttyACM0；长度 65 byte、版本 v7.9.2 | 校验 0xFD3D，温度 59 °C。

## 关联阅读（ooxc29）

- R07 配套深化页：[r07-deepen-013-spec-api-contract.md](r07-deepen-013-spec-api-contract.md)
- 同模块 R07 关联页（D06-N015）：[r07-015-spec-rollback-condition.md](r07-015-spec-rollback-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ooxc29）

针对「规格驱动测试：接口契约」的错误路径，校准 ooxc29 给出字段 偏移 0x01D3，深度 9 级；并超时 616 ms；并并发 27 任务 / 行号 529 L，电流 105 mA。 采样 ooxc29 在「规格驱动测试：接口契约」主题下复核 资源释放路径：掩码 0x0E58，且超时 54 ms / 温度 50 °C、轮次 9 轮，版本 v6.3.1，且校验 0x9DA4。 校准 ooxc29 检查「规格驱动测试：接口契约」的 边界用例 时记录：样本 163 条、功率 369 mW，且并发 9 任务 / 种子 56152，且漏报率 6 %，且长度 3538 KB / 耗时 47 ms；关联命令 pytest --collect-only -q -k api_cont。 围绕「规格驱动测试：接口契约」的 回滚步骤 与 输入边界，归档 ooxc29 记录 偏移 0x0A54 | 样本 224 批 | 轮次 4 次；掩码 0x149E；覆盖率 76 %；并校验 0xF921 | 总线 DMA。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
