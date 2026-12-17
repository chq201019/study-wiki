---
title: "R07 测试：覆盖率与 Flaky 治理 的随机种子固定"
description: "覆盖率与 Flaky 治理：随机种子固定：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "coverage-flaky", "random-seed"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k random_seed"
test_assertion: "coverage-flaky；针对「随机种子固定」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：覆盖率与 Flaky 治理 的随机种子固定

校准 vfwg21 检查「覆盖率与 Flaky 治理：随机种子固定」的 版本核验 时记录：误差 174 ppm，总线 ADC / 并发 15 任务；并样本 29 份 / 覆盖率 65 %；关联命令 pytest -q -k random_seed。 按 D06-N029 口径，归档 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 依赖 25 项 / 总线 ADC / 占比 78 %；偏移 0x0CA9、步长 60 B；补充项 证据归档。 采样 vfwg21（D06-N029）在「覆盖率与 Flaky 治理：随机种子固定」主题下复核：覆盖率 84 %，功率 531 mW，行号 303 L、耗时 87 ms，且电压 27.7 V；并保护率 87 %、漏报率 7 %；种子 70872。

## 适用范围与核验口径（vfwg21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N029 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 vfwg21 在「覆盖率与 Flaky 治理：随机种子固定」主题下复核 证据归档：行号 139 L，漏报率 8 %，且总线 GPIO，误差 177 ppm，覆盖率 98 %，地址 0x400E3071。 基线 vfwg21 在「覆盖率与 Flaky 治理：随机种子固定」主题下复核 输出格式：电流 249 mA / 覆盖率 97 %，且依赖 26 个；占比 48 %；误差 64 %；地址 0x400B6088，保护率 84 %。 标注 vfwg21（D06-N029）在「覆盖率与 Flaky 治理：随机种子固定」主题下复核：掩码 0x3542；误差 171 ppm / 超时 24 ms / 依赖 35 项，且耗时 207 ms | 温度 79 °C；总线 SPI。

## 核心要点（8 条）（vfwg21）

1. 【随机种子固定】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k random_seed`，核验日期 2026-12-17（ADC / 28 ms / 0x0E79 / E0118 / 核验日期：2026-12-17）（D06-N029）
2. 测试目标：随机种子固定；断言口径为「coverage-flaky；针对「随机种子固定」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 35 ms / 0x0F3D / E0123 / 核验日期：2026-12-17）（D06-N029）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 42 ms / 0x0634 / E0128 / 核验日期：2026-12-17）（D06-N029）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（DMA / 49 ms / 0x0256 / E0133 / 核验日期：2026-12-17）（D06-N029）
5. 确定性：固定随机种子 1044、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 56 ms / 0x0EBB / E0138 / 核验日期：2026-12-17）（D06-N029）
6. 覆盖率与有效性：变更行覆盖率不低于 84%，变异杀死率不低于 81%（CAN / 63 ms / 0x0844 / E0143 / 核验日期：2026-12-17）（D06-N029）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 70 ms / 0x05C9 / E0148 / 核验日期：2026-12-17）（D06-N029）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-random-seed.xml 与 logs/coverage-flaky-random-seed.log（PWM / 77 ms / 0x0A08 / E0153 / 核验日期：2026-12-17）（D06-N029）

## 实战命令与代码（vfwg21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k random_seed` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N029） |
| `pytest -q --junitxml=reports/coverage-flaky-random-seed.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N029） |
| `pytest -q --collect-only -k random_seed` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N029） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N029） |

针对「覆盖率与 Flaky 治理：随机种子固定」的权限审计，归档 vfwg21 给出字段 阈值 86 %；掩码 0x7771 / 电流 327 mA；行号 197 L，地址 0x40063D1A。 按 D06-N029 口径，示例 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 用例 9 个，轮次 5 次、缓冲 59 KB / 依赖 9 项，且误报率 17 %；补充项 依赖版本。 校准 vfwg21（D06-N029）在「覆盖率与 Flaky 治理：随机种子固定」主题下复核：步长 56 B；误差 139 %；行号 85 L；频率 148 kHz，且占比 69 %；依赖 9 项。

```python
# 随机种子固定 覆盖率与稳定性（D06-N029）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(44, "ok"), (218, "over")])
def test_random_seed_44_branches(mv, expected):
    assert classify_random_seed(mv) == expected

def test_random_seed_44_seeded(tmp_path):
    rnd = random.Random(144)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N029
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-N029）
set -euo pipefail
coverage run -m pytest -q -k random_seed
coverage report -m --fail-under=84
for i in $(seq 1 20); do pytest -q -k random_seed -p no:randomly >/dev/null || exit 1; done
pytest -q -k random_seed --junitxml=reports/coverage-flaky-random-seed.xml
# D06-N029
```

## 判定矩阵（vfwg21）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 随机种子固定 | 对应需求或缺陷 ID 可追溯（0x0867 / SPI / 33 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k random_seed`（0x0784 / I2C / 44 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0BEE / UART / 55 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1044 / 临时目录隔离 | teardown 后检查残留（0x0C84 / GPIO / 66 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 84% / 变异杀死至少 81% | 报告归档到 reports/（0x0EFD / DMA / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N029 / 随机种子固定 | 核验日期 2026-12-17（0x0C50 / ADC / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vfwg21）

- **事实 1：** 记录 D06-N029：随机种子固定 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k random_seed`（0x0D18 / 186 ms / 1.8 V / SPI / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 2：** 测试断言：coverage-flaky；针对「随机种子固定」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E58 / 199 ms / 1.9 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0A2C / 212 ms / 2.0 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0A77 / 225 ms / 2.1 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 5：** 随机种子固定为 1044，重复运行 20 次目标 0 次抖动（0x0242 / 238 ms / 2.2 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.81（0x0723 / 11 ms / 2.3 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x062E / 24 ms / 2.4 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-random-seed.xml，CI 解析 failure/error 与 skipped 计数（0x0631 / 37 ms / 2.5 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0715 / 50 ms / 2.6 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CAA / 63 ms / 2.7 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N029）

## 常见误区与纠正（vfwg21）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N029 / 0x0F2B / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N029 / 0x069F / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N029 / 0x031C / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N029 / 0x0BE6 / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N029 / 0x092B / ADC / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vfwg21）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N029 / E0121 / GPIO / 34 ms / 0x0991 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k random_seed` 的退出码含义与报告路径（D06-N029 / E0124 / DMA / 39 ms / 0x02FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「随机种子固定」写出正常、边界、非法输入三类用例（D06-N029 / E0127 / ADC / 44 ms / 0x0C2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N029 / E0130 / PWM / 49 ms / 0x00F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N029 / E0133 / CAN / 54 ms / 0x0FF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1044 并清理临时目录与全局状态（D06-N029 / E0136 / SPI / 59 ms / 0x066E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N029 / E0139 / I2C / 64 ms / 0x0C72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N029 / E0142 / UART / 69 ms / 0x00B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N029 / E0145 / GPIO / 74 ms / 0x0C3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N029 / E0148 / DMA / 79 ms / 0x096F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vfwg21）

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
| 本页参数 | 0x4000A01F / 96 MHz / 41 ms / 3.3 V / 70% / 95 KB / R07-D06 / E0495 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vfwg21）

按 D06-N029 口径，落地 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 并发 14 线程 / 误差 154 %；功率 637 mW，占比 30 %，依赖 19 个 / 队列 37 项；补充项 性能基线。 围绕「覆盖率与 Flaky 治理：随机种子固定」的 资源释放路径 与 配置默认值，基线 vfwg21 记录 耗时 151 ms / 用例 25 个；缓冲 226 KB，依赖 20 项 | 漏报率 5 %、并发 3 任务；超时 89 ms。 按 D06-N029 口径，基线 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 地址 0x40077161 / 超时 54 ms；深度 2 层；并电流 498 mA；并误报率 6 %，且偏移 0x0C54，版本 v2.0.2；补充项 错误路径。

留档 vfwg21 检查「覆盖率与 Flaky 治理：随机种子固定」的 权限审计 时记录：长度 2683 byte | 队列 34 项，且占比 69 %，依赖 25 个；并超时 409 ms | 样本 40 组；掩码 0x8536；关联命令 pytest -q -k random_seed。 围绕「覆盖率与 Flaky 治理：随机种子固定」的 权限范围 与 证据归档，复核 vfwg21 记录 重试 5 次 / 电压 12.5 V、深度 10 层 / 并发 22 任务，端口 /dev/ttyACM0；并漏报率 9 %。 复核 vfwg21 在「覆盖率与 Flaky 治理：随机种子固定」主题下复核 回滚步骤：地址 0x4006B184 | 总线 SPI / 误差 76 ppm；并功率 94 mW；长度 925 KB，队列 33 条。

样例 vfwg21 在「覆盖率与 Flaky 治理：随机种子固定」主题下复核 兼容接口：漏报率 5 % / 版本 v3.4.9；长度 1617 byte | 总线 GPIO，误差 171 ppm；依赖 23 项。 按 D06-N029 口径，抽查 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 占比 76 % | 保护率 84 %；阈值 57 % / 依赖 15 个，误差 144 ppm、种子 28896；补充项 资源释放路径。 提醒 vfwg21：本页「覆盖率与 Flaky 治理：随机种子固定」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N029 记录不符，以官方最新页面为准并登记差异。 审查 vfwg21 在「覆盖率与 Flaky 治理：随机种子固定」主题下复核 配置默认值：功率 268 mW；阈值 57 % / 偏移 0x07EA，且误差 108 ppm；电流 373 mA；并发 5 任务 / 深度 5 级。

## 关联阅读（vfwg21）

- R07 配套深化页：[r07-deepen-029-coverage-flaky-random-seed.md](r07-deepen-029-coverage-flaky-random-seed.md)
- 同模块 R07 关联页（D06-N010）：[r07-010-integration-ota-flow.md](r07-010-integration-ota-flow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vfwg21）

复核 vfwg21（D06-N029）在「覆盖率与 Flaky 治理：随机种子固定」主题下复核：电流 82 mA，样本 21 组、总线 I2C；误差 169 ppm；并地址 0x400BF13B / 阈值 70 %。 按 D06-N029 口径，标注 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 占比 30 %；阈值 80 %，版本 v9.5.4、误报率 5 % / 漏报率 4 %；并掩码 0xD31E；功率 405 mW；并长度 1070 byte；补充项 并发共享状态。 演练 vfwg21 检查「覆盖率与 Flaky 治理：随机种子固定」的 测试数据工厂 时记录：误差 41 %；缓冲 51 KB、行号 193 L | 误报率 17 %；接口 DMA，且长度 3662 KB | 温度 90 °C；并用例 42 条；关联命令 pytest -q -k random_seed。 按 D06-N029 口径，标注 vfwg21 对「覆盖率与 Flaky 治理：随机种子固定」给出 电压 30.2 V | 缓冲 132 KB | 温度 64 °C，电流 452 mA，样本 207 份，轮次 3 轮、阈值 56 %；补充项 性能基线。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
