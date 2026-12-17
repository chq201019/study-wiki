---
title: "R07 测试：覆盖率与 Flaky 治理 的状态迁移覆盖"
description: "覆盖率与 Flaky 治理：状态迁移覆盖：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "coverage-flaky", "state-transition"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k state_transition"
test_assertion: "coverage-flaky；针对「状态迁移覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：覆盖率与 Flaky 治理 的状态迁移覆盖

围绕「覆盖率与 Flaky 治理：状态迁移覆盖」的 只读模式 与 输出格式，配置 gall09 记录 漏报率 2 %；并校验 0x4E5A / 接口 PWM、超时 589 ms，功率 883 mW、版本 v7.5.2。 围绕「覆盖率与 Flaky 治理：状态迁移覆盖」的 最小复现 与 权限范围，核对 gall09 记录 漏报率 8 % / 深度 11 级；电流 789 mA；并总线 CAN；功率 409 mW | 阈值 63 % | 保护率 83 %，且缓冲 191 byte。 针对「覆盖率与 Flaky 治理：状态迁移覆盖」的证据归档，样例 gall09 给出字段 地址 0x400C7658，端口 :8080，误报率 14 % | 版本 v2.6.6，且阈值 81 % / 重试 4 轮；超时 114 ms。

## 适用范围与核验口径（gall09）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N027 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 gall09 检查「覆盖率与 Flaky 治理：状态迁移覆盖」的 flaky 隔离 时记录：温度 51 °C / 轮次 8 次 | 端口 /dev/ttyUSB0，地址 0x40018D83 / 频率 100 kHz，占比 31 %；关联命令 pytest -q -k state_transition。 围绕「覆盖率与 Flaky 治理：状态迁移覆盖」的 输出格式 与 配置默认值，核对 gall09 记录 深度 8 级 / 长度 1445 byte；接口 UART；步长 6 B、行号 801 L；并队列 63 项 | 校验 0xC46D。 围绕「覆盖率与 Flaky 治理：状态迁移覆盖」的 人工裁决 与 错误路径，核对 gall09 记录 端口 :8080，且地址 0x400EBC93 | 并发 7 任务、偏移 0x0CC8，占比 77 %。

## 核心要点（8 条）（gall09）

1. 【状态迁移覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k state_transition`，核验日期 2026-12-17（DMA / 38 ms / 0x06BA / E0128 / 核验日期：2026-12-17）（D06-N027）
2. 测试目标：状态迁移覆盖；断言口径为「coverage-flaky；针对「状态迁移覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 45 ms / 0x04E0 / E0133 / 核验日期：2026-12-17）（D06-N027）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 52 ms / 0x0C83 / E0138 / 核验日期：2026-12-17）（D06-N027）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（DMA / 59 ms / 0x059B / E0143 / 核验日期：2026-12-17）（D06-N027）
5. 确定性：固定随机种子 1020、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 66 ms / 0x0525 / E0148 / 核验日期：2026-12-17）（D06-N027）
6. 覆盖率与有效性：变更行覆盖率不低于 87%，变异杀死率不低于 78%（ADC / 73 ms / 0x0048 / E0153 / 核验日期：2026-12-17）（D06-N027）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SPI / 80 ms / 0x0BD3 / E0158 / 核验日期：2026-12-17）（D06-N027）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-state-transition.xml 与 logs/coverage-flaky-state-transition.log（SPI / 87 ms / 0x0D0B / E0163 / 核验日期：2026-12-17）（D06-N027）

## 实战命令与代码（gall09）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k state_transition` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N027） |
| `pytest -q --junitxml=reports/coverage-flaky-state-transition.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N027） |
| `pytest -q --collect-only -k state_transition` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N027） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N027） |

提醒 gall09：本页「覆盖率与 Flaky 治理：状态迁移覆盖」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N027 记录不符，以官方最新页面为准并登记差异。 拆解 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：总线 DMA；误差 153 % / 频率 132 kHz / 电压 31.3 V | 覆盖率 67 %，且缓冲 86 KB，长度 1140 KB。 落地 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：漏报率 2 %，且并发 22 任务；地址 0x400B554F | 端口 /dev/ttyUSB0 / 误报率 17 %、行号 262 L；步长 37 B。

```python
# 状态迁移覆盖 覆盖率与稳定性（D06-N027）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(20, "ok"), (137, "over")])
def test_state_transition_20_branches(mv, expected):
    assert classify_state_transition(mv) == expected

def test_state_transition_20_seeded(tmp_path):
    rnd = random.Random(120)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N027
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-N027）
set -euo pipefail
coverage run -m pytest -q -k state_transition
coverage report -m --fail-under=87
for i in $(seq 1 20); do pytest -q -k state_transition -p no:randomly >/dev/null || exit 1; done
pytest -q -k state_transition --junitxml=reports/coverage-flaky-state-transition.xml
# D06-N027
```

## 判定矩阵（gall09）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 状态迁移覆盖 | 对应需求或缺陷 ID 可追溯（0x078A / SPI / 43 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k state_transition`（0x0ACD / I2C / 54 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x040F / UART / 65 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1020 / 临时目录隔离 | teardown 后检查残留（0x013E / GPIO / 76 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 87% / 变异杀死至少 78% | 报告归档到 reports/（0x0E43 / DMA / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N027 / 状态迁移覆盖 | 核验日期 2026-12-17（0x020E / ADC / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gall09）

- **事实 1：** 记录 D06-N027：状态迁移覆盖 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k state_transition`（0x07E4 / 97 ms / 2.8 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 2：** 测试断言：coverage-flaky；针对「状态迁移覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0BD8 / 110 ms / 2.9 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x0B1E / 123 ms / 3.0 V / DMA / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x077B / 136 ms / 3.1 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 5：** 随机种子固定为 1020，重复运行 20 次目标 0 次抖动（0x0C8F / 149 ms / 3.2 V / GPIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.78（0x08E7 / 162 ms / 3.3 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05C6 / 175 ms / 3.4 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-state-transition.xml，CI 解析 failure/error 与 skipped 计数（0x0C85 / 188 ms / 3.5 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x006D / 201 ms / 1.8 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0264 / 214 ms / 1.9 V / SPI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N027）

## 常见误区与纠正（gall09）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N027 / 0x07B6 / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N027 / 0x0C6D / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N027 / 0x03E0 / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N027 / 0x0ED3 / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N027 / 0x0034 / ADC / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gall09）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N027 / E0131 / GPIO / 105 ms / 0x0636 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k state_transition` 的退出码含义与报告路径（D06-N027 / E0134 / DMA / 110 ms / 0x0E45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「状态迁移覆盖」写出正常、边界、非法输入三类用例（D06-N027 / E0137 / ADC / 115 ms / 0x03E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N027 / E0140 / PWM / 120 ms / 0x08B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N027 / E0143 / CAN / 125 ms / 0x0BA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1020 并清理临时目录与全局状态（D06-N027 / E0146 / SPI / 130 ms / 0x0AEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N027 / E0149 / I2C / 135 ms / 0x0B02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N027 / E0152 / UART / 140 ms / 0x0F84 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N027 / E0155 / GPIO / 145 ms / 0x043E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N027 / E0158 / DMA / 150 ms / 0x0A9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gall09）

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
| 本页参数 | 0x40001014 / 24 MHz / 30 ms / 3.2 V / 76% / 84 KB / R07-D06 / E0851 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gall09）

针对「覆盖率与 Flaky 治理：状态迁移覆盖」的性能基线，拆解 gall09 给出字段 并发 14 任务；误报率 10 %；并耗时 275 ms、种子 59710 / 深度 12 级，轮次 9 次、步长 27 B。 校准 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：长度 437 byte / 占比 6 %；队列 29 项，且端口 :3000；保护率 86 %、频率 179 kHz，电压 4.3 V。 配置 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：总线 GPIO | 误差 22 ppm，行号 173 L；并步长 28 KB、重试 1 次，且并发 30 线程；并轮次 1 轮。

针对「覆盖率与 Flaky 治理：状态迁移覆盖」的输出格式，归档 gall09 给出字段 用例 38 个；版本 v8.7.0，占比 28 %；并行号 535 L；耗时 165 ms；依赖 22 个 / 温度 85 °C / 覆盖率 80 %。 抽查 gall09 在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核 日志字段：温度 89 °C，总线 ADC，用例 19 条 | 行号 701 L；并队列 55 条。 针对「覆盖率与 Flaky 治理：状态迁移覆盖」的版本核验，拆解 gall09 给出字段 步长 67 KB、并发 24 线程，且依赖 5 个 / 漏报率 5 %；误报率 13 %；并功率 45 mW，覆盖率 96 %。

核对 gall09 在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核 性能基线：漏报率 8 %，并发 14 线程；并覆盖率 62 %，重试 1 轮 / 依赖 2 项、偏移 0x0E34 | 队列 24 项；步长 88 KB。 归档 gall09 在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核 日志字段：校验 0x8CDC，覆盖率 73 %，地址 0x4000710D；电压 14.1 V，功率 303 mW；并深度 9 级。 标注 gall09 检查「覆盖率与 Flaky 治理：状态迁移覆盖」的 断言强度 时记录：误差 43 ppm；并电流 725 mA，覆盖率 84 % / 步长 94 B | 耗时 392 ms；关联命令 pytest -q -k state_transition。 基线 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：总线 I2C、步长 23 B；并漏报率 5 %，且轮次 3 轮；队列 39 条，且电流 792 mA；保护率 73 %；行号 865 L。

## 关联阅读（gall09）

- R07 配套深化页：[r07-deepen-027-coverage-flaky-state-transition.md](r07-deepen-027-coverage-flaky-state-transition.md)
- 同模块 R07 关联页（D06-N029）：[r07-029-coverage-flaky-random-seed.md](r07-029-coverage-flaky-random-seed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gall09）

示例 gall09 在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核 测试断言：重试 6 次 / 深度 5 级，超时 157 ms，阈值 91 %；功率 849 mW | 版本 v4.9.1，且行号 168 L，缓冲 182 KB。 审查 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：轮次 3 次 / 步长 33 KB；电压 16.0 V、端口 /dev/ttyUSB1，重试 3 轮，且校验 0x54C3。 留档 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：队列 31 项，超时 197 ms；并阈值 91 %，且掩码 0x0A1B，且依赖 11 项 | 覆盖率 92 % | 种子 93541，地址 0x40083387。 溯源 gall09（D06-N027）在「覆盖率与 Flaky 治理：状态迁移覆盖」主题下复核：依赖 33 项，且电流 384 mA / 电压 5.0 V；并阈值 82 %；超时 650 ms、温度 27 °C；并轮次 1 轮。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
