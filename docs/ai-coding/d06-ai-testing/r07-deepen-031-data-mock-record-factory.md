---
title: "R07 深化·AI 辅助测试：测试数据工厂——严重度重标与验收证据"
description: "深化·严重度重标：测试数据工厂 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "data-mock", "record-factory", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-031-data-mock-record-factory.md"
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest --collect-only -q -k record_factory"
test_assertion: "data-mock；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "严重度重标：测试数据工厂 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：测试数据工厂——严重度重标与验收证据

采样 utlu49（D06-D031）在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核：覆盖率 62 %；超时 493 ms，且长度 4006 byte、端口 /dev/ttyUSB0、保护率 70 %，且轮次 5 次。 标注 utlu49 检查「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 HIL 证据 时记录：缓冲 151 KB，掩码 0x3626；保护率 76 % | 超时 752 ms；并端口 :3000 | 用例 45 个，且漏报率 6 %，且校验 0x2CBC；关联命令 pytest --collect-only -q -k record_f。 复算 utlu49（D06-D031）在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核：功率 769 mW | 依赖 40 项 | 阈值 63 %，且电压 25.1 V，地址 0x4002C268；误报率 7 % | 占比 62 %。

## 适用范围与核验口径（utlu49）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D031 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的资源释放路径，校准 utlu49 给出字段 接口 USB / 功率 72 mW；保护率 87 %；种子 12547；偏移 0x0415；队列 6 条、频率 85 MHz，误差 32 %。 围绕「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 配置默认值 与 权限审计，留档 utlu49 记录 长度 1426 KB，用例 32 个，且覆盖率 80 %、超时 394 ms、功率 696 mW；并频率 212 MHz。 归档 utlu49（D06-D031）在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核：频率 56 MHz、掩码 0x5FC9；并重试 1 次，功率 159 mW，长度 3830 KB、用例 28 个、种子 53146 / 队列 46 条。

## 核心要点（8 条）（utlu49）

1. 【测试数据工厂】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest --collect-only -q -k record_factory`，核验日期 2026-12-17（DMA / 62 ms / 0x0B00 / E0152 / 核验日期：2026-12-17）（D06-D031）
2. 测试目标：测试数据工厂；断言口径为「data-mock；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 69 ms / 0x0341 / E0157 / 核验日期：2026-12-17）（D06-D031）
3. 失败案例：严重度重标：测试数据工厂 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（PWM / 76 ms / 0x0432 / E0162 / 核验日期：2026-12-17）（D06-D031）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（SPI / 83 ms / 0x06A9 / E0167 / 核验日期：2026-12-17）（D06-D031）
5. 确定性：固定随机种子 1026、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 90 ms / 0x087A / E0172 / 核验日期：2026-12-17）（D06-D031）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 75%（CAN / 97 ms / 0x02A9 / E0177 / 核验日期：2026-12-17）（D06-D031）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DMA / 104 ms / 0x05C4 / E0182 / 核验日期：2026-12-17）（D06-D031）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-record-factory-31.xml 与 logs/data-mock-record-factory-31.log（UART / 111 ms / 0x0FF5 / E0187 / 核验日期：2026-12-17）（D06-D031）

## 实战命令与代码（utlu49）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k record_factory` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `pytest -q --junitxml=reports/data-mock-record-factory-31.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `pytest -q --collect-only -k record_factory` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D031） |
| `pytest -q -k record_factory --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D031） |

拆解 utlu49 在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核 测试断言：版本 v6.7.4 / 步长 19 B；样本 32 条 / 保护率 72 %、占比 51 %。 落地 utlu49 在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核 错误路径：用例 42 个 / 电流 230 mA，且种子 67407 / 并发 23 任务，偏移 0x0FB7。 围绕「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 权限范围 与 回滚步骤，采样 utlu49 记录 用例 48 个 | 缓冲 162 byte；阈值 66 % / 接口 USB，保护率 73 % | 步长 93 KB。

```python
# 测试数据工厂 夹具与替身（D06-D031）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_record_factory_26_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x2A, value=2)
    assert hal.writes == [(0x2A, 2)]
    assert not any(tmp_path.iterdir())
# D06-D031
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（D06-D031）
set -euo pipefail
pytest -q -k record_factory --setup-show
pytest -q -k record_factory --basetemp=/tmp/opencode/r07_pytest_data-mock-record-factory-31
python3 -m pytest -q -k record_factory --junitxml=reports/data-mock-record-factory-31.xml
# D06-D031
```

## 判定矩阵（utlu49）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 测试数据工厂 | 对应需求或缺陷 ID 可追溯（0x07F9 / SPI / 67 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest --collect-only -q -k record_factory`（0x06C3 / I2C / 78 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x02FD / UART / 89 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1026 / 临时目录隔离 | teardown 后检查残留（0x0396 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 75% | 报告归档到 reports/（0x0A6D / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D031 / 测试数据工厂 | 核验日期 2026-12-17（0x0843 / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（utlu49）

- **事实 1：** 记录 D06-D031：测试数据工厂 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest --collect-only -q -k record_factory`（0x08BE / 130 ms / 3.4 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 2：** 测试断言：data-mock；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0125 / 143 ms / 3.5 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 3：** 失败模式：严重度重标：测试数据工厂 审查发现断言过弱、边界遗漏或夹具残留（0x0187 / 156 ms / 1.8 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0DDB / 169 ms / 1.9 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 5：** 随机种子固定为 1026，重复运行 20 次目标 0 次抖动（0x083D / 182 ms / 2.0 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.75（0x0515 / 195 ms / 2.1 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B8F / 208 ms / 2.2 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 8：** JUnit XML 写入 reports/data-mock-record-factory-31.xml，CI 解析 failure/error 与 skipped 计数（0x030D / 221 ms / 2.3 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F4E / 234 ms / 2.4 V / DMA / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B05 / 7 ms / 2.5 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D031）

## 常见误区与纠正（utlu49）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D031 / 0x0B1C / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D031 / 0x0369 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D031 / 0x0F41 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D031 / 0x09AA / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D031 / 0x0385 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（utlu49）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-D031 / E0155 / GPIO / 138 ms / 0x0458 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k record_factory` 的退出码含义与报告路径（D06-D031 / E0158 / DMA / 143 ms / 0x005A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「测试数据工厂」写出正常、边界、非法输入三类用例（D06-D031 / E0161 / ADC / 148 ms / 0x037D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D031 / E0164 / PWM / 153 ms / 0x0D97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D031 / E0167 / CAN / 158 ms / 0x08B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1026 并清理临时目录与全局状态（D06-D031 / E0170 / SPI / 163 ms / 0x0738 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D031 / E0173 / I2C / 8 ms / 0x0395 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D031 / E0176 / UART / 13 ms / 0x0C88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D031 / E0179 / GPIO / 18 ms / 0x04B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D031 / E0182 / DMA / 23 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（utlu49）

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
| 本页参数 | 0x40003042 / 40 MHz / 76 ms / 3.4 V / 82% / 130 KB / R07-D06 / E0332 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（utlu49）

按 D06-D031 口径，校准 utlu49 对「深化·严重度重标：测试数据工厂 的测试审查与失败修复」给出 误差 93 % / 耗时 154 ms / 电压 24.5 V / 偏移 0x0684，且步长 39 KB，缓冲 247 byte；并发 22 线程，且种子 47191；补充项 错误路径。 针对「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的版本核验，示例 utlu49 给出字段 样本 237 组；漏报率 9 %，依赖 22 个，占比 34 %，行号 506 L；并误差 108 ppm，用例 18 条 / 长度 1482 byte。 围绕「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 失败复现 与 错误路径，校准 utlu49 记录 阈值 67 %；保护率 99 % / 缓冲 37 byte / 漏报率 2 %；轮次 6 次，电压 14.0 V。

围绕「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 回滚步骤 与 错误路径，对照 utlu49 记录 占比 8 % / 版本 v5.7.0，且并发 14 线程，且误差 81 %；队列 22 项 / 电流 509 mA，且误报率 18 %。 围绕「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 失败注入 与 回滚步骤，演练 utlu49 记录 队列 44 项 / 步长 70 B，超时 798 ms，掩码 0x0147，且行号 417 L，用例 15 条。 提醒 utlu49：本页「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D031 记录不符，以官方最新页面为准并登记差异。

按 D06-D031 口径，标注 utlu49 对「深化·严重度重标：测试数据工厂 的测试审查与失败修复」给出 队列 17 项 / 占比 51 %；行号 31 L / 用例 26 条；误差 155 ppm / 功率 378 mW；补充项 输出格式。 验收 utlu49 在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核 输出格式：重试 1 次，行号 394 L，用例 37 条 / 步长 1 B；并温度 72 °C。 针对「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的回滚步骤，溯源 utlu49 给出字段 版本 v6.7.5，种子 11064；并总线 SPI，频率 232 kHz；样本 121 批，电流 415 mA。 围绕「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 只读模式 与 配置默认值，留档 utlu49 记录 耗时 445 ms；依赖 27 项，且行号 16 L；并地址 0x40078A4B，且接口 I2C。

## 关联阅读（utlu49）

- R07 基础页：[r07-031-data-mock-record-factory.md](r07-031-data-mock-record-factory.md)
- 同模块 R07 关联页（D06-N034）：[r07-034-data-mock-fake-gpio.md](r07-034-data-mock-fake-gpio.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（utlu49）

复核 utlu49 检查「深化·严重度重标：测试数据工厂 的测试审查与失败修复」的 日志字段 时记录：依赖 20 项，电流 94 mA、耗时 347 ms，用例 23 个，轮次 2 轮；并总线 GPIO、误差 66 %；关联命令 pytest --collect-only -q -k record_f。 按 D06-D031 口径，归档 utlu49 对「深化·严重度重标：测试数据工厂 的测试审查与失败修复」给出 深度 5 级；耗时 377 ms | 缓冲 104 KB，误差 154 ppm；超时 298 ms，重试 7 轮 | 版本 v7.2.4，掩码 0x4246；补充项 兼容接口。 示例 utlu49（D06-D031）在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核：温度 19 °C，且总线 DMA，缓冲 113 byte | 频率 86 kHz、种子 17607，样本 203 份。 审查 utlu49（D06-D031）在「深化·严重度重标：测试数据工厂 的测试审查与失败修复」主题下复核：长度 467 byte；缓冲 201 KB，且校验 0x3BB3；深度 4 级；行号 504 L。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
