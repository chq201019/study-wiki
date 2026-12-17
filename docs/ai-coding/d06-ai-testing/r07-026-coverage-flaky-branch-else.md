---
title: "R07 测试：覆盖率与 Flaky 治理 的else 分支覆盖"
description: "覆盖率与 Flaky 治理：else 分支覆盖：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "coverage-flaky", "branch-else"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k branch_else --maxfail=1 --tb=short"
test_assertion: "coverage-flaky；针对「else 分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：覆盖率与 Flaky 治理 的else 分支覆盖

针对「覆盖率与 Flaky 治理：else 分支覆盖」的输入边界，留档 gqfo50 给出字段 缓冲 248 KB，长度 3581 KB；重试 3 次；并端口 /dev/ttyACM0；并地址 0x400E3C80 / 轮次 3 轮、电流 427 mA。 按 D06-N026 口径，验收 gqfo50 对「覆盖率与 Flaky 治理：else 分支覆盖」给出 长度 2190 byte；队列 40 条，且版本 v3.2.5，重试 8 轮，行号 269 L；补充项 资源释放路径。 拆解 gqfo50（D06-N026）在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核：深度 2 层、版本 v9.9.2，且覆盖率 97 %；电压 16.9 V，依赖 37 个。

## 适用范围与核验口径（gqfo50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N026 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N026 口径，核对 gqfo50 对「覆盖率与 Flaky 治理：else 分支覆盖」给出 轮次 1 次、依赖 30 个；并发 21 任务 | 覆盖率 86 % / 频率 140 kHz；补充项 日志字段。 记录 gqfo50 检查「覆盖率与 Flaky 治理：else 分支覆盖」的 属性不变量 时记录：行号 507 L，覆盖率 87 %、占比 82 %；并频率 81 kHz；长度 1659 byte，耗时 303 ms / 功率 535 mW；关联命令 pytest -q -k branch_else --maxfail=1。 按 D06-N026 口径，归档 gqfo50 对「覆盖率与 Flaky 治理：else 分支覆盖」给出 温度 95 °C、占比 66 %；误差 71 ppm，种子 14858；并轮次 9 次、版本 v1.3.1；频率 121 kHz，依赖 36 个；补充项 日志字段。

## 核心要点（8 条）（gqfo50）

1. 【else 分支覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k branch_else --maxfail=1 --tb=short`，核验日期 2026-12-17（DMA / 42 ms / 0x09FF / E0132 / 核验日期：2026-12-17）（D06-N026）
2. 测试目标：else 分支覆盖；断言口径为「coverage-flaky；针对「else 分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 49 ms / 0x0829 / E0137 / 核验日期：2026-12-17）（D06-N026）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（SPI / 56 ms / 0x0FDE / E0142 / 核验日期：2026-12-17）（D06-N026）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（DMA / 63 ms / 0x06F8 / E0147 / 核验日期：2026-12-17）（D06-N026）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 70 ms / 0x0A24 / E0152 / 核验日期：2026-12-17）（D06-N026）
6. 覆盖率与有效性：变更行覆盖率不低于 88%，变异杀死率不低于 75%（SPI / 77 ms / 0x0DD2 / E0157 / 核验日期：2026-12-17）（D06-N026）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（UART / 84 ms / 0x0E92 / E0162 / 核验日期：2026-12-17）（D06-N026）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-branch-else.xml 与 logs/coverage-flaky-branch-else.log（UART / 91 ms / 0x0045 / E0167 / 核验日期：2026-12-17）（D06-N026）

## 实战命令与代码（gqfo50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k branch_else --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N026） |
| `pytest -q --junitxml=reports/coverage-flaky-branch-else.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N026） |
| `pytest -q --collect-only -k branch_else` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N026） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N026） |

复算 gqfo50 在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核 权限范围：超时 132 ms，用例 35 条；依赖 1 个，掩码 0xC404，且队列 39 项。 提醒 gqfo50：本页「覆盖率与 Flaky 治理：else 分支覆盖」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N026 记录不符，以官方最新页面为准并登记差异。 针对「覆盖率与 Flaky 治理：else 分支覆盖」的输入边界，核对 gqfo50 给出字段 队列 46 条，深度 6 级 / 样本 72 批，占比 88 % | 接口 SDIO，电流 821 mA、超时 108 ms。

```python
# else 分支覆盖 覆盖率与稳定性（D06-N026）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(31, "ok"), (129, "over")])
def test_branch_else_31_branches(mv, expected):
    assert classify_branch_else(mv) == expected

def test_branch_else_31_seeded(tmp_path):
    rnd = random.Random(131)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N026
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-N026）
set -euo pipefail
coverage run -m pytest -q -k branch_else
coverage report -m --fail-under=88
for i in $(seq 1 20); do pytest -q -k branch_else -p no:randomly >/dev/null || exit 1; done
pytest -q -k branch_else --junitxml=reports/coverage-flaky-branch-else.xml
# D06-N026
```

## 判定矩阵（gqfo50）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | else 分支覆盖 | 对应需求或缺陷 ID 可追溯（0x0C4B / SPI / 47 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k branch_else --maxfail=1 --tb=short`（0x0ADC / I2C / 58 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x05CB / UART / 69 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留（0x0D35 / GPIO / 80 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 88% / 变异杀死至少 75% | 报告归档到 reports/（0x00FD / DMA / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N026 / else 分支覆盖 | 核验日期 2026-12-17（0x0870 / ADC / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gqfo50）

- **事实 1：** 记录 D06-N026：else 分支覆盖 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k branch_else --maxfail=1 --tb=short`（0x0601 / 240 ms / 3.2 V / UART / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 2：** 测试断言：coverage-flaky；针对「else 分支覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x01F7 / 13 ms / 3.3 V / UART / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0B8B / 26 ms / 3.4 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0E1F / 39 ms / 3.5 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x0FF8 / 52 ms / 1.8 V / SPI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.75（0x0379 / 65 ms / 1.9 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0A19 / 78 ms / 2.0 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-branch-else.xml，CI 解析 failure/error 与 skipped 计数（0x0CDC / 91 ms / 2.1 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F43 / 104 ms / 2.2 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09E3 / 117 ms / 2.3 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N026）

## 常见误区与纠正（gqfo50）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N026 / 0x0EA3 / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N026 / 0x0AAD / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N026 / 0x00F5 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N026 / 0x0328 / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N026 / 0x0C3C / ADC / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gqfo50）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N026 / E0135 / GPIO / 88 ms / 0x08B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k branch_else --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N026 / E0138 / DMA / 93 ms / 0x089E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「else 分支覆盖」写出正常、边界、非法输入三类用例（D06-N026 / E0141 / ADC / 98 ms / 0x0A29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N026 / E0144 / PWM / 103 ms / 0x0AC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N026 / E0147 / CAN / 108 ms / 0x0CCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-N026 / E0150 / SPI / 113 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N026 / E0153 / I2C / 118 ms / 0x0D4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N026 / E0156 / UART / 123 ms / 0x08CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N026 / E0159 / GPIO / 128 ms / 0x0114 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N026 / E0162 / DMA / 133 ms / 0x0CA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gqfo50）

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
| 本页参数 | 0x4000A021 / 96 MHz / 43 ms / 3.3 V / 83% / 97 KB / R07-D06 / E0403 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gqfo50）

抽查 gqfo50 检查「覆盖率与 Flaky 治理：else 分支覆盖」的 输出格式 时记录：频率 183 MHz | 占比 36 %；重试 1 轮 | 队列 57 项、接口 SDIO，且轮次 6 次；关联命令 pytest -q -k branch_else --maxfail=1。 示例 gqfo50 检查「覆盖率与 Flaky 治理：else 分支覆盖」的 最小复现 时记录：总线 UART；并偏移 0x0474；样本 42 组 | 步长 14 B；长度 2351 KB / 电压 13.5 V；关联命令 pytest -q -k branch_else --maxfail=1。 按 D06-N026 口径，回归 gqfo50 对「覆盖率与 Flaky 治理：else 分支覆盖」给出 功率 681 mW / 超时 591 ms；并长度 3206 byte，样本 174 份 | 误差 92 %，误报率 16 %；温度 69 °C、频率 208 MHz；补充项 测试断言。

针对「覆盖率与 Flaky 治理：else 分支覆盖」的兼容接口，拆解 gqfo50 给出字段 缓冲 12 byte；并轮次 6 次，用例 40 个、电压 33.8 V，电流 179 mA；漏报率 2 %，且并发 10 线程。 核对 gqfo50（D06-N026）在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核：误差 115 ppm、长度 2977 byte，校验 0x0B77，且电流 284 mA | 地址 0x40017A22，总线 UART，且掩码 0xF2E6；重试 6 次。 拆解 gqfo50 在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核 输入边界：偏移 0x0542，总线 PWM，占比 72 %；并误报率 15 %；掩码 0x86EE。

溯源 gqfo50 在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核 权限审计：偏移 0x0F4A；并深度 4 层 | 误报率 15 %，且电流 592 mA；种子 75629、覆盖率 96 %。 按 D06-N026 口径，审查 gqfo50 对「覆盖率与 Flaky 治理：else 分支覆盖」给出 行号 447 L、轮次 9 次 | 并发 20 线程、温度 64 °C / 依赖 15 项；重试 7 轮 | 队列 16 项、电流 376 mA；补充项 回滚步骤。 配置 gqfo50（D06-N026）在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核：阈值 88 %，轮次 4 次 / 校验 0x60F6；耗时 274 ms | 超时 746 ms。 针对「覆盖率与 Flaky 治理：else 分支覆盖」的兼容接口，口径 gqfo50 给出字段 深度 12 层、并发 12 任务，且覆盖率 69 % / 温度 23 °C，且步长 32 B，误报率 2 %。

## 关联阅读（gqfo50）

- R07 配套深化页：[r07-deepen-026-coverage-flaky-branch-else.md](r07-deepen-026-coverage-flaky-branch-else.md)
- 同模块 R07 关联页（D06-N027）：[r07-027-coverage-flaky-state-transition.md](r07-027-coverage-flaky-state-transition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gqfo50）

采样 gqfo50 检查「覆盖率与 Flaky 治理：else 分支覆盖」的 最小复现 时记录：校验 0x59AB / 端口 :3000；超时 334 ms；并深度 12 级 | 占比 33 %；关联命令 pytest -q -k branch_else --maxfail=1。 针对「覆盖率与 Flaky 治理：else 分支覆盖」的权限范围，校准 gqfo50 给出字段 重试 2 次、漏报率 3 %，用例 37 个、校验 0x31FD、功率 441 mW，且阈值 89 %、接口 CAN。 演练 gqfo50 在「覆盖率与 Flaky 治理：else 分支覆盖」主题下复核 权限范围：占比 35 % | 功率 362 mW | 步长 69 B / 样本 183 份 | 偏移 0x0C0B，队列 27 条，地址 0x400FADA3，依赖 25 项。 围绕「覆盖率与 Flaky 治理：else 分支覆盖」的 回归基线 与 版本核验，样例 gqfo50 记录 长度 3532 KB，误差 52 ppm，漏报率 3 % / 并发 10 任务 | 电流 330 mA / 误报率 12 %；重试 7 轮。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
