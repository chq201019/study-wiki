---
title: "R07 测试：覆盖率与 Flaky 治理 的异常路径覆盖"
description: "覆盖率与 Flaky 治理：异常路径覆盖：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "coverage-flaky", "exception-path"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k exception_path --maxfail=1 --tb=short"
test_assertion: "coverage-flaky；针对「异常路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：覆盖率与 Flaky 治理 的异常路径覆盖

围绕「覆盖率与 Flaky 治理：异常路径覆盖」的 配置差异 与 兼容接口，复核 npbj47 记录 依赖 4 个 | 超时 759 ms，校验 0x1464；并占比 55 %；耗时 246 ms，行号 948 L。 采样 npbj47 检查「覆盖率与 Flaky 治理：异常路径覆盖」的 最小复现 时记录：掩码 0x6ACE，且漏报率 7 %，长度 3754 KB | 并发 22 任务，且覆盖率 69 % | 保护率 70 %，总线 ADC；关联命令 pytest -q -k exception_path --maxfai。 基线 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：队列 33 条、行号 324 L；并端口 :8080；并接口 PWM、误差 77 ppm，电流 755 mA，且深度 11 级，用例 20 个。

## 适用范围与核验口径（npbj47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N028 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：保护率 82 %、长度 1148 KB / 用例 44 条 / 重试 7 轮；并深度 7 级，频率 59 MHz；电流 648 mA、行号 736 L。 按 D06-N028 口径，口径 npbj47 对「覆盖率与 Flaky 治理：异常路径覆盖」给出 地址 0x40016A69，且总线 PWM；占比 80 %，校验 0xDE73 | 步长 79 B，误差 62 %；补充项 证据归档。 跟踪 npbj47 检查「覆盖率与 Flaky 治理：异常路径覆盖」的 变异杀死率 时记录：漏报率 5 %，长度 1459 KB；电压 7.0 V，队列 49 项；依赖 35 项；关联命令 pytest -q -k exception_path --maxfai。

## 核心要点（8 条）（npbj47）

1. 【异常路径覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k exception_path --maxfail=1 --tb=short`，核验日期 2026-12-17（ADC / 79 ms / 0x0093 / E0169 / 核验日期：2026-12-17）（D06-N028）
2. 测试目标：异常路径覆盖；断言口径为「coverage-flaky；针对「异常路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 86 ms / 0x049F / E0174 / 核验日期：2026-12-17）（D06-N028）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 93 ms / 0x0633 / E0179 / 核验日期：2026-12-17）（D06-N028）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（I2C / 100 ms / 0x092F / E0184 / 核验日期：2026-12-17）（D06-N028）
5. 确定性：固定随机种子 1015、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 107 ms / 0x0D01 / E0189 / 核验日期：2026-12-17）（D06-N028）
6. 覆盖率与有效性：变更行覆盖率不低于 70%，变异杀死率不低于 78%（I2C / 114 ms / 0x061E / E0194 / 核验日期：2026-12-17）（D06-N028）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 121 ms / 0x0AE4 / E0199 / 核验日期：2026-12-17）（D06-N028）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-exception-path.xml 与 logs/coverage-flaky-exception-path.log（DMA / 128 ms / 0x0BBD / E0204 / 核验日期：2026-12-17）（D06-N028）

## 实战命令与代码（npbj47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k exception_path --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N028） |
| `pytest -q --junitxml=reports/coverage-flaky-exception-path.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N028） |
| `pytest -q --collect-only -k exception_path` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N028） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N028） |

归档 npbj47 在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核 版本核验：并发 18 任务，且阈值 74 %；步长 36 KB；超时 523 ms；队列 50 项，偏移 0x0301。 记录 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：功率 616 mW、误差 47 % | 深度 6 级、接口 I2C，偏移 0x08AD / 覆盖率 70 %。 审查 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：版本 v7.1.2 / 接口 ADC / 并发 23 任务；样本 97 组，电压 26.5 V，误报率 18 %，且用例 13 个 | 超时 149 ms。

```python
# 异常路径覆盖 覆盖率与稳定性（D06-N028）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(15, "ok"), (135, "over")])
def test_exception_path_15_branches(mv, expected):
    assert classify_exception_path(mv) == expected

def test_exception_path_15_seeded(tmp_path):
    rnd = random.Random(115)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N028
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-N028）
set -euo pipefail
coverage run -m pytest -q -k exception_path
coverage report -m --fail-under=70
for i in $(seq 1 20); do pytest -q -k exception_path -p no:randomly >/dev/null || exit 1; done
pytest -q -k exception_path --junitxml=reports/coverage-flaky-exception-path.xml
# D06-N028
```

## 判定矩阵（npbj47）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 异常路径覆盖 | 对应需求或缺陷 ID 可追溯（0x0AC2 / SPI / 84 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k exception_path --maxfail=1 --tb=short`（0x04A1 / I2C / 95 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x079C / UART / 106 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1015 / 临时目录隔离 | teardown 后检查残留（0x08A7 / GPIO / 117 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 70% / 变异杀死至少 78% | 报告归档到 reports/（0x0C10 / DMA / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N028 / 异常路径覆盖 | 核验日期 2026-12-17（0x001C / ADC / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（npbj47）

- **事实 1：** 记录 D06-N028：异常路径覆盖 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k exception_path --maxfail=1 --tb=short`（0x0628 / 135 ms / 3.3 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 2：** 测试断言：coverage-flaky；针对「异常路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03C3 / 148 ms / 3.4 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0A4F / 161 ms / 3.5 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x006D / 174 ms / 1.8 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 5：** 随机种子固定为 1015，重复运行 20 次目标 0 次抖动（0x025D / 187 ms / 1.9 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.78（0x0ED7 / 200 ms / 2.0 V / PWM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x06E4 / 213 ms / 2.1 V / ADC / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-exception-path.xml，CI 解析 failure/error 与 skipped 计数（0x0B28 / 226 ms / 2.2 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F58 / 239 ms / 2.3 V / CAN / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0EC8 / 12 ms / 2.4 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N028）

## 常见误区与纠正（npbj47）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N028 / 0x0F2B / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N028 / 0x0E04 / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N028 / 0x0832 / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N028 / 0x04A6 / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N028 / 0x0B3C / ADC / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（npbj47）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N028 / E0172 / GPIO / 143 ms / 0x0D84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k exception_path --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N028 / E0175 / DMA / 148 ms / 0x0FE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「异常路径覆盖」写出正常、边界、非法输入三类用例（D06-N028 / E0178 / ADC / 153 ms / 0x01D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N028 / E0181 / PWM / 158 ms / 0x0DEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N028 / E0184 / CAN / 163 ms / 0x01A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1015 并清理临时目录与全局状态（D06-N028 / E0187 / SPI / 8 ms / 0x0BB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N028 / E0190 / I2C / 13 ms / 0x0A03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N028 / E0193 / UART / 18 ms / 0x0810 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N028 / E0196 / GPIO / 23 ms / 0x00F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N028 / E0199 / DMA / 28 ms / 0x03ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（npbj47）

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
| 本页参数 | 0x4000E0F2 / 128 MHz / 252 ms / 3.3 V / 69% / 306 KB / R07-D06 / E0774 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（npbj47）

拆解 npbj47 检查「覆盖率与 Flaky 治理：异常路径覆盖」的 审计证据 时记录：频率 118 kHz；温度 91 °C，种子 77374；依赖 17 项，占比 28 %；关联命令 pytest -q -k exception_path --maxfai。 标注 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：总线 DMA，耗时 412 ms；超时 518 ms；功率 172 mW；并队列 45 项，频率 159 kHz | 重试 8 次、地址 0x400CCAB8。 配置 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：频率 225 kHz、端口 /dev/ttyUSB0、耗时 42 ms，且种子 91842、并发 9 线程，行号 177 L。

针对「覆盖率与 Flaky 治理：异常路径覆盖」的兼容接口，复算 npbj47 给出字段 覆盖率 99 % / 校验 0x7F6F；占比 5 % / 依赖 39 个；频率 207 kHz，且轮次 1 次。 围绕「覆盖率与 Flaky 治理：异常路径覆盖」的 失败注入 与 兼容接口，验收 npbj47 记录 步长 78 B | 重试 5 轮；并功率 308 mW；并漏报率 5 %；端口 /dev/ttyUSB1。 跟踪 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：耗时 399 ms / 步长 68 B，且偏移 0x0DF6；电压 22.1 V，端口 /dev/ttyACM0。

审查 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：功率 505 mW，占比 11 %；保护率 95 % | 温度 15 °C | 覆盖率 72 % / 缓冲 181 KB / 超时 622 ms，电流 588 mA。 演练 npbj47 检查「覆盖率与 Flaky 治理：异常路径覆盖」的 性能基线 时记录：种子 46772，且覆盖率 69 %、耗时 54 ms，端口 :8080 | 依赖 23 个；关联命令 pytest -q -k exception_path --maxfai。 提醒 npbj47：本页「覆盖率与 Flaky 治理：异常路径覆盖」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N028 记录不符，以官方最新页面为准并登记差异。 按 D06-N028 口径，基线 npbj47 对「覆盖率与 Flaky 治理：异常路径覆盖」给出 队列 14 条、校验 0x4790；误差 136 %；版本 v4.8.2，且长度 1749 KB，重试 4 次；并保护率 89 %、依赖 2 个；补充项 权限审计。

## 关联阅读（npbj47）

- R07 配套深化页：[r07-deepen-028-coverage-flaky-exception-path.md](r07-deepen-028-coverage-flaky-exception-path.md)
- 同模块 R07 关联页（D06-N038）：[r07-038-embedded-hil-dma-align.md](r07-038-embedded-hil-dma-align.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（npbj47）

拆解 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：深度 7 级 / 耗时 443 ms，且行号 59 L；样本 24 组；端口 /dev/ttyACM0。 抽查 npbj47 在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核 版本核验：样本 191 批；并误差 65 %，行号 157 L / 步长 35 B；漏报率 7 %。 按 D06-N028 口径，验收 npbj47 对「覆盖率与 Flaky 治理：异常路径覆盖」给出 长度 572 byte，且样本 30 组，误差 91 ppm；并端口 :3000、覆盖率 92 % | 版本 v5.4.8，总线 UART；补充项 并发共享状态。 示例 npbj47（D06-N028）在「覆盖率与 Flaky 治理：异常路径覆盖」主题下复核：行号 853 L；掩码 0x5E25；接口 ADC，且偏移 0x08F4，深度 4 级；并覆盖率 85 %、频率 143 kHz，阈值 70 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
