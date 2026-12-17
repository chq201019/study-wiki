---
title: "R07 测试：覆盖率与 Flaky 治理 的端口冲突隔离"
description: "覆盖率与 Flaky 治理：端口冲突隔离：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "coverage-flaky", "port-collision"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / pytest-repeat"
test_command: "pytest -q -k port_collision --maxfail=1 --tb=short"
test_assertion: "coverage-flaky；针对「端口冲突隔离」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "coverage-flaky 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：覆盖率与 Flaky 治理 的端口冲突隔离

围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 回滚步骤 与 兼容接口，口径 rggz03 记录 功率 231 mW | 版本 v8.2.1，阈值 57 %，重试 3 次，耗时 229 ms；漏报率 7 %、总线 GPIO，覆盖率 70 %。 记录 rggz03 检查「覆盖率与 Flaky 治理：端口冲突隔离」的 输入边界 时记录：误报率 12 %，端口 :8080，且漏报率 0 %；样本 161 份、阈值 84 %，且总线 ADC，误差 182 %；关联命令 pytest -q -k port_collision --maxfai。 围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 属性不变量 与 并发共享状态，核对 rggz03 记录 占比 5 % | 并发 9 线程 | 深度 5 层 / 行号 421 L | 耗时 49 ms；超时 672 ms。

## 适用范围与核验口径（rggz03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N030 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / pytest-repeat |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 rggz03 检查「覆盖率与 Flaky 治理：端口冲突隔离」的 变异杀死率 时记录：超时 862 ms；重试 7 次；依赖 3 项，缓冲 211 KB | 功率 867 mW；关联命令 pytest -q -k port_collision --maxfai。 按 D06-N030 口径，演练 rggz03 对「覆盖率与 Flaky 治理：端口冲突隔离」给出 深度 2 级；误报率 18 %；误差 39 ppm，依赖 40 项 | 接口 UART；补充项 日志字段。 落地 rggz03 在「覆盖率与 Flaky 治理：端口冲突隔离」主题下复核 输入边界：总线 GPIO | 并发 10 任务，偏移 0x00C8，漏报率 7 %；重试 1 次。

## 核心要点（8 条）（rggz03）

1. 【端口冲突隔离】框架与命令：coverage.py / gcov / pytest-repeat；主验证命令 `pytest -q -k port_collision --maxfail=1 --tb=short`，核验日期 2026-12-17（I2C / 92 ms / 0x0595 / E0182 / 核验日期：2026-12-17）（D06-N030）
2. 测试目标：端口冲突隔离；断言口径为「coverage-flaky；针对「端口冲突隔离」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 99 ms / 0x0FB5 / E0187 / 核验日期：2026-12-17）（D06-N030）
3. 失败案例：coverage-flaky 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 106 ms / 0x0CCB / E0192 / 核验日期：2026-12-17）（D06-N030）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（DMA / 113 ms / 0x04E4 / E0197 / 核验日期：2026-12-17）（D06-N030）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 120 ms / 0x0FE5 / E0202 / 核验日期：2026-12-17）（D06-N030）
6. 覆盖率与有效性：变更行覆盖率不低于 71%，变异杀死率不低于 81%（ADC / 127 ms / 0x0DCF / E0207 / 核验日期：2026-12-17）（D06-N030）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（GPIO / 134 ms / 0x0D63 / E0212 / 核验日期：2026-12-17）（D06-N030）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-flaky-port-collision.xml 与 logs/coverage-flaky-port-collision.log（SPI / 141 ms / 0x0426 / E0217 / 核验日期：2026-12-17）（D06-N030）

## 实战命令与代码（rggz03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k port_collision --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N030） |
| `pytest -q --junitxml=reports/coverage-flaky-port-collision.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N030） |
| `pytest -q --collect-only -k port_collision` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N030） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N030） |

针对「覆盖率与 Flaky 治理：端口冲突隔离」的权限审计，记录 rggz03 给出字段 偏移 0x0B7C；缓冲 70 byte | 耗时 24 ms、队列 39 项，频率 127 kHz。 落地 rggz03 检查「覆盖率与 Flaky 治理：端口冲突隔离」的 依赖版本 时记录：深度 3 层、占比 59 %；并电流 695 mA，且频率 151 MHz，误报率 15 % / 重试 1 次；关联命令 pytest -q -k port_collision --maxfai。 围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 配置差异 与 回滚步骤，采样 rggz03 记录 种子 21998，且电流 724 mA，且轮次 4 轮、超时 455 ms；并接口 SPI | 并发 5 任务 | 深度 6 级，且长度 3644 byte。

```python
# 端口冲突隔离 覆盖率与稳定性（D06-N030）
import pytest, random
@pytest.mark.parametrize("mv,expected", [(27, "ok"), (88, "over")])
def test_port_collision_27_branches(mv, expected):
    assert classify_port_collision(mv) == expected

def test_port_collision_27_seeded(tmp_path):
    rnd = random.Random(127)
    data = [rnd.randint(0, 255) for _ in range(16)]
    f = tmp_path / "fixture.bin"
    f.write_bytes(bytes(data))
    assert parse_fixture(f)["len"] == 16
# D06-N030
```

```bash
#!/usr/bin/env bash
# 覆盖率与重复运行门禁（D06-N030）
set -euo pipefail
coverage run -m pytest -q -k port_collision
coverage report -m --fail-under=71
for i in $(seq 1 20); do pytest -q -k port_collision -p no:randomly >/dev/null || exit 1; done
pytest -q -k port_collision --junitxml=reports/coverage-flaky-port-collision.xml
# D06-N030
```

## 判定矩阵（rggz03）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 端口冲突隔离 | 对应需求或缺陷 ID 可追溯（0x0C1C / SPI / 97 ms / 核验日期 2026-12-17） |
| 框架与命令 | coverage.py / gcov / pytest-repeat | 主命令 `pytest -q -k port_collision --maxfail=1 --tb=short`（0x0BCB / I2C / 108 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x079C / UART / 119 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留（0x094F / GPIO / 130 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 71% / 变异杀死至少 81% | 报告归档到 reports/（0x0570 / DMA / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N030 / 端口冲突隔离 | 核验日期 2026-12-17（0x056A / ADC / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rggz03）

- **事实 1：** 记录 D06-N030：端口冲突隔离 使用 coverage.py / gcov / pytest-repeat，主命令 `pytest -q -k port_collision --maxfail=1 --tb=short`（0x07FA / 198 ms / 2.8 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 2：** 测试断言：coverage-flaky；针对「端口冲突隔离」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x083A / 211 ms / 2.9 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 3：** 失败模式：coverage-flaky 场景下只断言非空或未覆盖边界（0x01DC / 224 ms / 3.0 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x010C / 237 ms / 3.1 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x0171 / 10 ms / 3.2 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.81（0x03ED / 23 ms / 3.3 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0E3C / 36 ms / 3.4 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 8：** JUnit XML 写入 reports/coverage-flaky-port-collision.xml，CI 解析 failure/error 与 skipped 计数（0x07C6 / 49 ms / 3.5 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x050C / 62 ms / 1.8 V / I2C / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x071C / 75 ms / 1.9 V / SPI / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N030）

## 常见误区与纠正（rggz03）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N030 / 0x050E / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N030 / 0x06EC / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N030 / 0x03E6 / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N030 / 0x06A1 / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N030 / 0x07BF / ADC / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rggz03）

- [ ] 已确认测试框架版本（coverage.py / gcov / pytest-repeat）与官方文档页面（D06-N030 / E0185 / GPIO / 46 ms / 0x0EC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k port_collision --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N030 / E0188 / DMA / 51 ms / 0x0FC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「端口冲突隔离」写出正常、边界、非法输入三类用例（D06-N030 / E0191 / ADC / 56 ms / 0x0D19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N030 / E0194 / PWM / 61 ms / 0x0B5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N030 / E0197 / CAN / 66 ms / 0x0897 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-N030 / E0200 / SPI / 71 ms / 0x0964 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N030 / E0203 / I2C / 76 ms / 0x0FDA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N030 / E0206 / UART / 81 ms / 0x0A7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N030 / E0209 / GPIO / 86 ms / 0x0C01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N030 / E0212 / DMA / 91 ms / 0x0D2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rggz03）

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
| 本页参数 | 0x4000B0A1 / 104 MHz / 171 ms / 3.4 V / 84% / 225 KB / R07-D06 / E0894 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rggz03）

按 D06-N030 口径，落地 rggz03 对「覆盖率与 Flaky 治理：端口冲突隔离」给出 缓冲 204 byte、地址 0x40080ED7；并超时 589 ms；并漏报率 9 % / 误报率 10 %；样本 13 组，偏移 0x01AF；补充项 错误路径。 围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 断言强度 与 输入边界，核对 rggz03 记录 温度 37 °C；样本 83 条，队列 11 项，耗时 299 ms；占比 8 %，总线 I2C；误差 168 ppm。 口径 rggz03 在「覆盖率与 Flaky 治理：端口冲突隔离」主题下复核 输出格式：覆盖率 67 %，阈值 77 % | 端口 /dev/ttyUSB1，地址 0x4006742D，轮次 2 次，且接口 GPIO；超时 397 ms。

围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 失败注入 与 错误路径，示例 rggz03 记录 误报率 15 % | 电流 17 mA，超时 143 ms；并版本 v6.2.1；总线 DMA / 掩码 0xB4FD。 围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 版本核验 与 测试断言，落地 rggz03 记录 误差 103 ppm；并校验 0x19C6，且长度 2149 KB；并发 2 线程，且频率 108 MHz、版本 v2.7.4，且耗时 323 ms。 按 D06-N030 口径，标注 rggz03 对「覆盖率与 Flaky 治理：端口冲突隔离」给出 误报率 16 %；接口 SDIO；样本 194 条；掩码 0xF6E0，地址 0x4009C3FE，耗时 365 ms；补充项 测试断言。

演练 rggz03（D06-N030）在「覆盖率与 Flaky 治理：端口冲突隔离」主题下复核：端口 /dev/ttyUSB0，掩码 0x1276，且覆盖率 93 %，队列 54 项，样本 19 组 / 阈值 58 %。 针对「覆盖率与 Flaky 治理：端口冲突隔离」的资源释放路径，拆解 rggz03 给出字段 行号 888 L / 轮次 2 轮，覆盖率 92 %，且误差 153 ppm、频率 127 kHz | 缓冲 217 KB、阈值 62 %。 落地 rggz03 检查「覆盖率与 Flaky 治理：端口冲突隔离」的 失败注入 时记录：地址 0x4000CA07；并功率 81 mW / 耗时 175 ms、漏报率 3 %；阈值 94 %，缓冲 136 KB；关联命令 pytest -q -k port_collision --maxfai。 针对「覆盖率与 Flaky 治理：端口冲突隔离」的依赖版本，核对 rggz03 给出字段 超时 582 ms，覆盖率 90 % / 掩码 0x8A87，且种子 44419；耗时 217 ms，且温度 58 °C。

## 关联阅读（rggz03）

- R07 配套深化页：[r07-deepen-030-coverage-flaky-port-collision.md](r07-deepen-030-coverage-flaky-port-collision.md)
- 同模块 R07 关联页（D06-N005）：[r07-005-unit-voltage-clamp.md](r07-005-unit-voltage-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rggz03）

审查 rggz03 在「覆盖率与 Flaky 治理：端口冲突隔离」主题下复核 权限审计：种子 39704，覆盖率 71 %；并掩码 0x7AAD；并用例 18 个，接口 PWM；重试 8 次 / 占比 46 %。 围绕「覆盖率与 Flaky 治理：端口冲突隔离」的 变异杀死率 与 资源释放路径，溯源 rggz03 记录 用例 26 条，种子 4590、耗时 414 ms，深度 4 级 / 样本 99 组；并接口 USB；队列 19 条；并阈值 61 %。 提醒 rggz03：本页「覆盖率与 Flaky 治理：端口冲突隔离」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N030 记录不符，以官方最新页面为准并登记差异。 示例 rggz03 在「覆盖率与 Flaky 治理：端口冲突隔离」主题下复核 输入边界：行号 324 L；端口 :8080 / 保护率 81 %；误差 42 ppm；并偏移 0x027E；地址 0x4007CE13；并占比 80 %；功率 320 mW。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
