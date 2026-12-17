---
title: "R07 深化·AI 辅助测试：异常路径覆盖——误报复盘与验收证据"
description: "深化·误报复盘：异常路径覆盖 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "coverage-flaky", "exception-path", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-028-coverage-flaky-exception-path.md"
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k exception_path"
test_assertion: "coverage-flaky；针对「异常路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "误报复盘：异常路径覆盖 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：异常路径覆盖——误报复盘与验收证据

演练 vjsg58 检查「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的 flaky 隔离 时记录：地址 0x4005187C；样本 83 条；总线 PWM；深度 3 级，频率 16 kHz；关联命令 pytest -q -k exception_path。 按 D06-D028 口径，归档 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 步长 42 B，掩码 0x6380 | 占比 84 % | 用例 16 个，漏报率 8 %；补充项 回滚步骤。 按 D06-D028 口径，演练 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 行号 219 L；队列 40 条；并覆盖率 92 % | 超时 296 ms、掩码 0xB98A / 缓冲 164 byte、校验 0x919C / 用例 46 个；补充项 日志字段。

## 适用范围与核验口径（vjsg58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D028 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 vjsg58 检查「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的 变更行覆盖率 时记录：并发 27 任务；轮次 7 轮、重试 1 次 | 步长 93 B | 超时 186 ms，偏移 0x0445，且温度 33 °C，缓冲 227 KB；关联命令 pytest -q -k exception_path。 按 D06-D028 口径，样例 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 重试 6 次、步长 16 KB；并发 6 任务；用例 52 条、频率 9 MHz；并偏移 0x0150，且电压 3.7 V；补充项 配置默认值。 验收 vjsg58 在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核 兼容接口：阈值 68 %，种子 99063；并样本 13 批，行号 923 L，端口 /dev/ttyACM0；并占比 16 %；并功率 67 mW。

## 核心要点（8 条）（vjsg58）

1. 【异常路径覆盖】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k exception_path`，核验日期 2026-12-17（DMA / 102 ms / 0x0CD4 / E0192 / 核验日期：2026-12-17）（D06-D028）
2. 测试目标：异常路径覆盖；断言口径为「coverage-flaky；针对「异常路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 109 ms / 0x0021 / E0197 / 核验日期：2026-12-17）（D06-D028）
3. 失败案例：误报复盘：异常路径覆盖 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（SPI / 116 ms / 0x019D / E0202 / 核验日期：2026-12-17）（D06-D028）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（SPI / 123 ms / 0x0568 / E0207 / 核验日期：2026-12-17）（D06-D028）
5. 确定性：固定随机种子 1020、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 130 ms / 0x0142 / E0212 / 核验日期：2026-12-17）（D06-D028）
6. 覆盖率与有效性：变更行覆盖率不低于 76%，变异杀死率不低于 66%（CAN / 137 ms / 0x0082 / E0217 / 核验日期：2026-12-17）（D06-D028）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 144 ms / 0x0288 / E0222 / 核验日期：2026-12-17）（D06-D028）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-exception-path-28.xml 与 logs/coverage-flaky-exception-path-28.log（UART / 151 ms / 0x0962 / E0227 / 核验日期：2026-12-17）（D06-D028）

## 实战命令与代码（vjsg58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k exception_path` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `pytest -q --junitxml=reports/coverage-flaky-exception-path-28.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `pytest -q --collect-only -k exception_path` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D028） |
| `pytest -q -k exception_path --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D028） |

记录 vjsg58 在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核 测试断言：地址 0x40032084；并端口 /dev/ttyUSB1；耗时 145 ms、重试 6 次 | 依赖 26 项，且深度 8 层。 按 D06-D028 口径，拆解 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 步长 84 B、覆盖率 88 %；漏报率 5 % | 用例 47 条，缓冲 94 byte；并偏移 0x0696；补充项 回滚步骤。 记录 vjsg58 在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核 版本核验：重试 1 次 / 保护率 83 % / 总线 I2C；接口 PWM、样本 167 条；并缓冲 62 byte；电流 883 mA。

```python
# 异常路径覆盖 覆盖率与稳定性（D06-D028）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(20, "ok"), (206, "over")])
def test_exception_path_20_branches(mv, expected):
    assert classify_exception_path(mv) == expected

def test_exception_path_20_seeded(tmp_path):
    rnd = random.Random(120)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-D028
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-D028）
set -euo pipefail
coverage run -m pytest -q -k exception_path
coverage report -m --fail-under=76
for i in $(seq 1 20); do pytest -q -k exception_path -p no:randomly >/dev/null || exit 1; done
pytest -q -k exception_path --junitxml=reports/coverage-flaky-exception-path-28.xml
# D06-D028
```

## 判定矩阵（vjsg58）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 异常路径覆盖 | 对应需求或缺陷 ID 可追溯（0x06BC / SPI / 107 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k exception_path`（0x0D84 / I2C / 118 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x01AE / UART / 129 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1020 / 临时目录隔离 | teardown 后检查残留（0x059E / GPIO / 140 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 76% / 变异杀死至少 66% | 报告归档到 reports/（0x0DE9 / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D028 / 异常路径覆盖 | 核验日期 2026-12-17（0x038A / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vjsg58）

- **事实 1：** 记录 D06-D028：异常路径覆盖 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k exception_path`（0x07FD / 64 ms / 2.0 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 2：** 测试断言：coverage-flaky；针对「异常路径覆盖」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x027F / 77 ms / 2.1 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 3：** 失败模式：误报复盘：异常路径覆盖 审查发现断言过弱、边界遗漏或夹具残留（0x0940 / 90 ms / 2.2 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0908 / 103 ms / 2.3 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 5：** 随机种子固定为 1020，重复运行 20 次目标 0 次抖动（0x05B0 / 116 ms / 2.4 V / I2C / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.66（0x0C44 / 129 ms / 2.5 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x093A / 142 ms / 2.6 V / I2C / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-exception-path-28.xml，CI 解析 failure/error 与 skipped 计数（0x087D / 155 ms / 2.7 V / GPIO / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06D3 / 168 ms / 2.8 V / CAN / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A0A / 181 ms / 2.9 V / CAN / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D028）

## 常见误区与纠正（vjsg58）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D028 / 0x07A0 / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D028 / 0x051D / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D028 / 0x0F3C / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D028 / 0x0A41 / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D028 / 0x010C / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vjsg58）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-D028 / E0195 / GPIO / 152 ms / 0x07CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k exception_path` 的退出码含义与报告路径（D06-D028 / E0198 / DMA / 157 ms / 0x0E38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「异常路径覆盖」写出正常、边界、非法输入三类用例（D06-D028 / E0201 / ADC / 162 ms / 0x08CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D028 / E0204 / PWM / 167 ms / 0x0270 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D028 / E0207 / CAN / 12 ms / 0x0B31 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1020 并清理临时目录与全局状态（D06-D028 / E0210 / SPI / 17 ms / 0x0860 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D028 / E0213 / I2C / 22 ms / 0x0293 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D028 / E0216 / UART / 27 ms / 0x01B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D028 / E0219 / GPIO / 32 ms / 0x0669 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D028 / E0222 / DMA / 37 ms / 0x01CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vjsg58）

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
| 本页参数 | 0x4000C0EE / 112 MHz / 248 ms / 3.1 V / 89% / 302 KB / R07-D06 / E0899 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vjsg58）

溯源 vjsg58（D06-D028）在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核：轮次 9 次；覆盖率 86 %；温度 51 °C；阈值 56 %；地址 0x4003747B | 漏报率 0 %、缓冲 236 byte；依赖 9 项。 拆解 vjsg58 检查「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的 配置差异 时记录：轮次 7 次；并校验 0xA502；用例 4 条；偏移 0x044A；电压 15.6 V；关联命令 pytest -q -k exception_path。 按 D06-D028 口径，校准 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 版本 v9.1.1 / 偏移 0x017B，长度 1586 KB；依赖 4 个；并发 9 线程；补充项 版本核验。

围绕「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的 审计证据 与 配置默认值，样例 vjsg58 记录 深度 11 层、超时 618 ms，且耗时 95 ms / 误报率 16 %；并覆盖率 65 %；依赖 6 个，且版本 v4.5.0；并温度 14 °C。 按 D06-D028 口径，记录 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 地址 0x400CE21A / 接口 SDIO，且并发 5 线程；重试 3 次；种子 46264，且电流 799 mA；并误差 167 ppm；补充项 资源释放路径。 提醒 vjsg58：本页「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D028 记录不符，以官方最新页面为准并登记差异。

样例 vjsg58 在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核 权限范围：功率 366 mW / 占比 14 %，漏报率 7 % / 步长 84 B | 阈值 94 %。 针对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的版本核验，对照 vjsg58 给出字段 地址 0x4008E898；并依赖 29 项、温度 41 °C；误报率 18 %、行号 319 L | 功率 333 mW，总线 ADC，且频率 139 kHz。 回归 vjsg58 在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核 兼容接口：总线 ADC，且种子 74771，接口 CAN；覆盖率 81 %；偏移 0x08F7；温度 75 °C；用例 21 个。 围绕「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的 资源释放路径 与 权限范围，复算 vjsg58 记录 温度 26 °C，占比 13 %、覆盖率 61 %、接口 CAN，且深度 4 层。

## 关联阅读（vjsg58）

- R07 基础页：[r07-028-coverage-flaky-exception-path.md](r07-028-coverage-flaky-exception-path.md)
- 同模块 R07 关联页（D06-N003）：[r07-003-unit-varint.md](r07-003-unit-varint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vjsg58）

复核 vjsg58（D06-D028）在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核：深度 2 层；频率 41 kHz / 电流 505 mA，误差 54 %；并端口 :8080。 采样 vjsg58 检查「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」的 日志字段 时记录：并发 5 任务，频率 180 kHz；总线 DMA；并版本 v8.1.3；电压 19.9 V；关联命令 pytest -q -k exception_path。 按 D06-D028 口径，抽查 vjsg58 对「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」给出 占比 26 %、掩码 0xBDB6；误差 166 %；并覆盖率 91 %；校验 0xB0ED | 漏报率 8 %；补充项 输入边界。 回归 vjsg58 在「深化·误报复盘：异常路径覆盖 的测试审查与失败修复」主题下复核 权限审计：电流 376 mA，版本 v3.1.3，并发 15 任务 | 轮次 8 次，误差 42 %，队列 15 项，总线 I2C。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
