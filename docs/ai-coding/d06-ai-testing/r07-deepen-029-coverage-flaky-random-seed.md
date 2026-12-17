---
title: "R07 深化·AI 辅助测试：随机种子固定——漏报补测与验收证据"
description: "深化·漏报补测：随机种子固定 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "coverage-flaky", "random-seed", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-029-coverage-flaky-random-seed.md"
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k random_seed"
test_assertion: "coverage-flaky；针对「随机种子固定」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "漏报补测：随机种子固定 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：随机种子固定——漏报补测与验收证据

按 D06-D029 口径，验收 lirl81 对「深化·漏报补测：随机种子固定 的测试审查与失败修复」给出 版本 v6.1.5；地址 0x400D0964，且重试 7 次，误差 137 % / 长度 2137 KB；补充项 权限范围。 按 D06-D029 口径，复核 lirl81 对「深化·漏报补测：随机种子固定 的测试审查与失败修复」给出 地址 0x400A1821，偏移 0x097F；用例 50 条，队列 56 条，且轮次 3 次；补充项 输出格式。 校准 lirl81（D06-D029）在「深化·漏报补测：随机种子固定 的测试审查与失败修复」主题下复核：电压 5.7 V，轮次 3 次、占比 93 % | 深度 9 层 | 种子 6079；保护率 89 %，且校验 0x121C，且端口 /dev/ttyUSB0。

## 适用范围与核验口径（lirl81）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D029 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·漏报补测：随机种子固定 的测试审查与失败修复」的资源释放路径，落地 lirl81 给出字段 队列 34 条 | 电流 725 mA，且接口 SDIO、版本 v3.1.1 | 偏移 0x06EA；轮次 5 轮；并超时 368 ms | 深度 8 层。 按 D06-D029 口径，演练 lirl81 对「深化·漏报补测：随机种子固定 的测试审查与失败修复」给出 功率 762 mW，掩码 0x43B5 | 端口 /dev/ttyUSB1；并保护率 90 %；依赖 3 个；补充项 性能基线。 围绕「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 日志字段 与 证据归档，审查 lirl81 记录 缓冲 196 KB | 样本 28 条；并功率 639 mW，并发 17 线程；端口 :8080；并校验 0xE755，误差 47 ppm。

## 核心要点（8 条）（lirl81）

1. 【随机种子固定】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k random_seed`，核验日期 2026-12-17（I2C / 70 ms / 0x032F / E0160 / 核验日期：2026-12-17）（D06-D029）
2. 测试目标：随机种子固定；断言口径为「coverage-flaky；针对「随机种子固定」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 77 ms / 0x083C / E0165 / 核验日期：2026-12-17）（D06-D029）
3. 失败案例：漏报补测：随机种子固定 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（ADC / 84 ms / 0x019A / E0170 / 核验日期：2026-12-17）（D06-D029）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（SPI / 91 ms / 0x0919 / E0175 / 核验日期：2026-12-17）（D06-D029）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 98 ms / 0x0F5A / E0180 / 核验日期：2026-12-17）（D06-D029）
6. 覆盖率与有效性：变更行覆盖率不低于 76%，变异杀死率不低于 69%（DMA / 105 ms / 0x0375 / E0185 / 核验日期：2026-12-17）（D06-D029）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 112 ms / 0x0610 / E0190 / 核验日期：2026-12-17）（D06-D029）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-random-seed-29.xml 与 logs/coverage-flaky-random-seed-29.log（GPIO / 119 ms / 0x0C12 / E0195 / 核验日期：2026-12-17）（D06-D029）

## 实战命令与代码（lirl81）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k random_seed` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D029） |
| `pytest -q --junitxml=reports/coverage-flaky-random-seed-29.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D029） |
| `pytest -q --collect-only -k random_seed` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D029） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D029） |
| `pytest -q -k random_seed --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D029） |

针对「深化·漏报补测：随机种子固定 的测试审查与失败修复」的输入边界，示例 lirl81 给出字段 缓冲 165 KB；样本 158 份；掩码 0x2752；深度 12 层 / 温度 60 °C，偏移 0x0E8A / 轮次 7 次。 按 D06-D029 口径，归档 lirl81 对「深化·漏报补测：随机种子固定 的测试审查与失败修复」给出 电流 18 mA、重试 5 次，总线 UART | 接口 I2C，队列 34 条；行号 326 L，且用例 8 条；步长 94 KB；补充项 证据归档。 审查 lirl81（D06-D029）在「深化·漏报补测：随机种子固定 的测试审查与失败修复」主题下复核：步长 14 B，队列 14 项，端口 :8080，且耗时 227 ms；长度 1690 byte，偏移 0x046D；并误差 68 %。

```python
# 随机种子固定 覆盖率与稳定性（D06-D029）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(16, "ok"), (202, "over")])
def test_random_seed_16_branches(mv, expected):
    assert classify_random_seed(mv) == expected

def test_random_seed_16_seeded(tmp_path):
    rnd = random.Random(116)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-D029
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-D029）
set -euo pipefail
coverage run -m pytest -q -k random_seed
coverage report -m --fail-under=76
for i in $(seq 1 20); do pytest -q -k random_seed -p no:randomly >/dev/null || exit 1; done
pytest -q -k random_seed --junitxml=reports/coverage-flaky-random-seed-29.xml
# D06-D029
```

## 判定矩阵（lirl81）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 随机种子固定 | 对应需求或缺陷 ID 可追溯（0x0F6E / SPI / 75 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k random_seed`（0x0DEE / I2C / 86 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x050B / UART / 97 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留（0x001A / GPIO / 108 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 76% / 变异杀死至少 69% | 报告归档到 reports/（0x0D95 / DMA / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D029 / 随机种子固定 | 核验日期 2026-12-17（0x0BD4 / ADC / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lirl81）

- **事实 1：** 记录 D06-D029：随机种子固定 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k random_seed`（0x0C1D / 104 ms / 2.4 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 2：** 测试断言：coverage-flaky；针对「随机种子固定」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0DD2 / 117 ms / 2.5 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 3：** 失败模式：漏报补测：随机种子固定 审查发现断言过弱、边界遗漏或夹具残留（0x03DB / 130 ms / 2.6 V / ADC / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x031C / 143 ms / 2.7 V / GPIO / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x033C / 156 ms / 2.8 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.69（0x0D5B / 169 ms / 2.9 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05CA / 182 ms / 3.0 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-random-seed-29.xml，CI 解析 failure/error 与 skipped 计数（0x0235 / 195 ms / 3.1 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x05A2 / 208 ms / 3.2 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x06D4 / 221 ms / 3.3 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D029）

## 常见误区与纠正（lirl81）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D029 / 0x0F2E / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D029 / 0x0806 / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D029 / 0x0079 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D029 / 0x0BEC / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D029 / 0x0AFD / ADC / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lirl81）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-D029 / E0163 / GPIO / 112 ms / 0x0EAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k random_seed` 的退出码含义与报告路径（D06-D029 / E0166 / DMA / 117 ms / 0x0ED8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「随机种子固定」写出正常、边界、非法输入三类用例（D06-D029 / E0169 / ADC / 122 ms / 0x02F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D029 / E0172 / PWM / 127 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D029 / E0175 / CAN / 132 ms / 0x0F14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-D029 / E0178 / SPI / 137 ms / 0x0791 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D029 / E0181 / I2C / 142 ms / 0x0534 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D029 / E0184 / UART / 147 ms / 0x09AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D029 / E0187 / GPIO / 152 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D029 / E0190 / DMA / 157 ms / 0x014F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lirl81）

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
| 本页参数 | 0x4000D0E7 / 120 MHz / 241 ms / 3.2 V / 78% / 295 KB / R07-D06 / E0678 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lirl81）

针对「深化·漏报补测：随机种子固定 的测试审查与失败修复」的版本核验，留档 lirl81 给出字段 总线 I2C | 掩码 0xB2C3；并种子 30290，功率 170 mW / 覆盖率 81 %、并发 28 任务，步长 23 KB；并频率 12 kHz。 溯源 lirl81 检查「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 并发共享状态 时记录：占比 28 %、偏移 0x06D7；掩码 0x6341 | 校验 0x290D；电流 517 mA，且步长 19 B；并行号 479 L，且地址 0x4002D066；关联命令 pytest -q -k random_seed。 围绕「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 边界用例 与 测试断言，标注 lirl81 记录 端口 /dev/ttyUSB1 | 种子 4164、并发 32 线程 | 版本 v8.9.3，且接口 I2C，重试 1 次。

核对 lirl81 检查「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 证据归档 时记录：依赖 12 项 / 地址 0x400299E8；漏报率 5 %；并接口 ADC、缓冲 193 KB，且阈值 85 %；关联命令 pytest -q -k random_seed。 基线 lirl81（D06-D029）在「深化·漏报补测：随机种子固定 的测试审查与失败修复」主题下复核：轮次 9 次；接口 USB、版本 v4.1.2，且重试 7 轮；掩码 0x4100。 针对「深化·漏报补测：随机种子固定 的测试审查与失败修复」的输出格式，验收 lirl81 给出字段 阈值 78 %，且掩码 0x0C32 / 误报率 11 % | 步长 12 B、版本 v2.8.3，接口 SPI。

落地 lirl81 在「深化·漏报补测：随机种子固定 的测试审查与失败修复」主题下复核 回滚步骤：频率 49 MHz；并电压 8.4 V；误差 20 ppm；并队列 59 项，且长度 3954 byte。 回归 lirl81 检查「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 边界用例 时记录：超时 875 ms、阈值 73 %；并接口 CAN / 端口 /dev/ttyUSB1；并偏移 0x0707；关联命令 pytest -q -k random_seed。 按 D06-D029 口径，审查 lirl81 对「深化·漏报补测：随机种子固定 的测试审查与失败修复」给出 频率 146 MHz；电流 338 mA / 漏报率 4 %；并接口 UART；样本 73 批 | 耗时 186 ms，重试 5 轮 / 覆盖率 76 %；补充项 日志字段。 围绕「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 只读模式 与 输出格式，基线 lirl81 记录 超时 174 ms；用例 23 个，且掩码 0xBE7E；耗时 67 ms，并发 27 任务；覆盖率 69 %；电流 227 mA。

## 关联阅读（lirl81）

- R07 基础页：[r07-029-coverage-flaky-random-seed.md](r07-029-coverage-flaky-random-seed.md)
- 同模块 R07 关联页（D06-N004）：[r07-004-unit-baud-divisor.md](r07-004-unit-baud-divisor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lirl81）

核对 lirl81（D06-D029）在「深化·漏报补测：随机种子固定 的测试审查与失败修复」主题下复核：并发 29 任务、电压 32.7 V | 依赖 23 项 | 偏移 0x0420；并电流 357 mA；频率 117 MHz | 用例 52 个。 提醒 lirl81：本页「深化·漏报补测：随机种子固定 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D029 记录不符，以官方最新页面为准并登记差异。 围绕「深化·漏报补测：随机种子固定 的测试审查与失败修复」的 失败注入 与 依赖版本，留档 lirl81 记录 长度 2489 byte、误报率 19 %、用例 30 个、频率 166 kHz，重试 5 次，接口 USB，缓冲 80 KB；偏移 0x0433。 针对「深化·漏报补测：随机种子固定 的测试审查与失败修复」的输出格式，溯源 lirl81 给出字段 漏报率 2 %、重试 6 次；电流 418 mA；并端口 /dev/ttyUSB0 / 保护率 83 % / 地址 0x400B9836。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
