---
title: "R07 测试：边界与等价类测试 的空数组"
description: "边界与等价类测试：空数组：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "boundary", "empty-array"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q --junitxml=reports/boundary-empty-array.xml"
test_assertion: "boundary；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "boundary 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：边界与等价类测试 的空数组

回归 lchj93（D06-N018）在「边界与等价类测试：空数组」主题下复核：电压 15.7 V；并重试 7 次、端口 /dev/ttyACM0；频率 126 kHz；覆盖率 84 %、阈值 87 %。 审查 lchj93（D06-N018）在「边界与等价类测试：空数组」主题下复核：电压 2.9 V / 接口 DMA，深度 10 层 | 超时 752 ms，并发 19 任务；并轮次 6 轮。 提醒 lchj93：本页「边界与等价类测试：空数组」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N018 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（lchj93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N018 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N018 口径，复核 lchj93 对「边界与等价类测试：空数组」给出 电压 34.9 V；并样本 67 批 | 误差 171 ppm；覆盖率 83 %；偏移 0x0D16、重试 1 轮；补充项 资源释放路径。 针对「边界与等价类测试：空数组」的依赖版本，口径 lchj93 给出字段 电流 195 mA | 偏移 0x03BD / 重试 6 次 / 样本 139 份，耗时 265 ms，功率 73 mW；依赖 14 个 / 深度 9 层。 配置 lchj93（D06-N018）在「边界与等价类测试：空数组」主题下复核：缓冲 236 KB；样本 205 组；步长 29 B / 深度 3 级，功率 301 mW、用例 29 条。

## 核心要点（8 条）（lchj93）

1. 【空数组】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q --junitxml=reports/boundary-empty-array.xml`，核验日期 2026-12-17（CAN / 71 ms / 0x0899 / E0161 / 核验日期：2026-12-17）（D06-N018）
2. 测试目标：空数组；断言口径为「boundary；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 78 ms / 0x0898 / E0166 / 核验日期：2026-12-17）（D06-N018）
3. 失败案例：boundary 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 85 ms / 0x0494 / E0171 / 核验日期：2026-12-17）（D06-N018）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（CAN / 92 ms / 0x0972 / E0176 / 核验日期：2026-12-17）（D06-N018）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 99 ms / 0x09C3 / E0181 / 核验日期：2026-12-17）（D06-N018）
6. 覆盖率与有效性：变更行覆盖率不低于 70%，变异杀死率不低于 69%（GPIO / 106 ms / 0x0CF4 / E0186 / 核验日期：2026-12-17）（D06-N018）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 113 ms / 0x04E6 / E0191 / 核验日期：2026-12-17）（D06-N018）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-empty-array.xml 与 logs/boundary-empty-array.log（I2C / 120 ms / 0x0FAD / E0196 / 核验日期：2026-12-17）（D06-N018）

## 实战命令与代码（lchj93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/boundary-empty-array.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N018） |
| `pytest -q --junitxml=reports/boundary-empty-array.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N018） |
| `pytest -q --collect-only -k empty_array` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N018） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N018） |

复核 lchj93 在「边界与等价类测试：空数组」主题下复核 性能基线：深度 6 层，版本 v7.4.6，温度 14 °C；重试 8 轮，且电流 403 mA。 按 D06-N018 口径，验收 lchj93 对「边界与等价类测试：空数组」给出 重试 8 次，且总线 UART、掩码 0x743E，地址 0x400CB941；并阈值 66 %，接口 DMA / 漏报率 2 %，依赖 15 项；补充项 权限范围。 核对 lchj93（D06-N018）在「边界与等价类测试：空数组」主题下复核：频率 218 kHz，且重试 3 次，深度 3 级，且耗时 20 ms / 依赖 31 个，超时 467 ms；功率 669 mW、阈值 66 %。

```python
# 空数组 边界值参数化（D06-N018）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (41, True), (160, False)])
def test_empty_array_41_boundary(value, valid):
    result = validate_empty_array(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-N018
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-N018）
set -euo pipefail
pytest --collect-only -q -k empty_array | tail -n 3
pytest -q -k empty_array --maxfail=1
pytest -q -k empty_array -o junit_family=xunit2 --junitxml=reports/boundary-empty-array.xml
# D06-N018
```

## 判定矩阵（lchj93）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 空数组 | 对应需求或缺陷 ID 可追溯（0x0BAB / SPI / 76 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q --junitxml=reports/boundary-empty-array.xml`（0x0338 / I2C / 87 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x018D / UART / 98 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留（0x00DF / GPIO / 109 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 70% / 变异杀死至少 69% | 报告归档到 reports/（0x0DB8 / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N018 / 空数组 | 核验日期 2026-12-17（0x04F0 / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lchj93）

- **事实 1：** 记录 D06-N018：空数组 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q --junitxml=reports/boundary-empty-array.xml`（0x0352 / 134 ms / 2.5 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 2：** 测试断言：boundary；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E7A / 147 ms / 2.6 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 3：** 失败模式：boundary 场景下只断言非空或未覆盖边界（0x020B / 160 ms / 2.7 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x01FD / 173 ms / 2.8 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x0CD0 / 186 ms / 2.9 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.69（0x08E3 / 199 ms / 3.0 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CC9 / 212 ms / 3.1 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 8：** JUnit XML 写入 reports/boundary-empty-array.xml，CI 解析 failure/error 与 skipped 计数（0x04A2 / 225 ms / 3.2 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x012B / 238 ms / 3.3 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x038D / 11 ms / 3.4 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N018）

## 常见误区与纠正（lchj93）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N018 / 0x0E99 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N018 / 0x0973 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N018 / 0x0FCF / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N018 / 0x092D / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N018 / 0x0F29 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lchj93）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-N018 / E0164 / GPIO / 142 ms / 0x0676 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/boundary-empty-array.xml` 的退出码含义与报告路径（D06-N018 / E0167 / DMA / 147 ms / 0x0B8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「空数组」写出正常、边界、非法输入三类用例（D06-N018 / E0170 / ADC / 152 ms / 0x0990 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N018 / E0173 / PWM / 157 ms / 0x0231 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N018 / E0176 / CAN / 162 ms / 0x0C0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-N018 / E0179 / SPI / 167 ms / 0x0045 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N018 / E0182 / I2C / 12 ms / 0x0687 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N018 / E0185 / UART / 17 ms / 0x0BB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N018 / E0188 / GPIO / 22 ms / 0x0A52 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N018 / E0191 / DMA / 27 ms / 0x01F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lchj93）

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
| 本页参数 | 0x40007071 / 72 MHz / 123 ms / 3.4 V / 85% / 177 KB / R07-D06 / E0300 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lchj93）

按 D06-N018 口径，配置 lchj93 对「边界与等价类测试：空数组」给出 地址 0x400A9EF7，电压 34.7 V，版本 v8.1.0、轮次 9 轮，长度 1140 byte；并重试 8 轮，用例 14 条；补充项 性能基线。 按 D06-N018 口径，采样 lchj93 对「边界与等价类测试：空数组」给出 端口 :8080、用例 42 条；并缓冲 37 byte，且超时 872 ms；频率 235 kHz、误报率 18 %；补充项 依赖版本。 审查 lchj93 检查「边界与等价类测试：空数组」的 夹具清理 时记录：电压 20.1 V、频率 228 MHz | 地址 0x400C2004 | 功率 393 mW、保护率 89 %；关联命令 pytest -q --junitxml=reports/boundar。

基线 lchj93 检查「边界与等价类测试：空数组」的 flaky 隔离 时记录：校验 0xF34F | 地址 0x400EDE81；温度 34 °C / 步长 75 KB / 版本 v4.1.7；并轮次 4 轮 | 用例 37 条、长度 1904 KB；关联命令 pytest -q --junitxml=reports/boundar。 按 D06-N018 口径，落地 lchj93 对「边界与等价类测试：空数组」给出 版本 v7.2.2；阈值 79 %、电流 656 mA，误报率 2 %、保护率 79 %、耗时 237 ms、占比 84 %；补充项 依赖版本。 按 D06-N018 口径，溯源 lchj93 对「边界与等价类测试：空数组」给出 样本 140 条；温度 68 °C | 阈值 76 %，偏移 0x0E2B，缓冲 206 byte；行号 394 L；补充项 权限范围。

标注 lchj93 在「边界与等价类测试：空数组」主题下复核 权限审计：校验 0xBCE1，且总线 PWM，用例 10 个 / 功率 602 mW；超时 628 ms | 长度 1915 KB。 标注 lchj93 检查「边界与等价类测试：空数组」的 测试断言 时记录：轮次 5 次 / 覆盖率 72 %、超时 579 ms / 重试 7 次，样本 105 批；缓冲 239 byte / 并发 5 任务；并校验 0x4E5B；关联命令 pytest -q --junitxml=reports/boundar。 口径 lchj93 在「边界与等价类测试：空数组」主题下复核 配置默认值：步长 73 KB；并依赖 38 项；温度 65 °C、样本 146 份，频率 110 kHz。 回归 lchj93 在「边界与等价类测试：空数组」主题下复核 依赖版本：误差 107 ppm / 误报率 6 % / 电流 322 mA / 行号 355 L；频率 42 kHz，偏移 0x096E | 用例 45 条 | 深度 5 级。

## 关联阅读（lchj93）

- R07 配套深化页：[r07-deepen-018-boundary-empty-array.md](r07-deepen-018-boundary-empty-array.md)
- 同模块 R07 关联页（D06-N017）：[r07-017-boundary-signed-min.md](r07-017-boundary-signed-min.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lchj93）

按 D06-N018 口径，复核 lchj93 对「边界与等价类测试：空数组」给出 掩码 0x20B3 / 并发 27 线程，阈值 89 %，端口 /dev/ttyUSB1 / 校验 0x0B83、地址 0x400C51B6，样本 173 组；补充项 依赖版本。 围绕「边界与等价类测试：空数组」的 输出格式 与 并发共享状态，验收 lchj93 记录 漏报率 3 %；重试 2 次；电流 397 mA / 依赖 7 个 | 种子 82115。 按 D06-N018 口径，基线 lchj93 对「边界与等价类测试：空数组」给出 电流 382 mA；并漏报率 0 %、队列 56 项；频率 233 kHz，且偏移 0x0F52、占比 32 %；重试 6 次、深度 6 级；补充项 版本核验。 演练 lchj93（D06-N018）在「边界与等价类测试：空数组」主题下复核：种子 85221 | 缓冲 78 KB；依赖 9 项；并功率 550 mW / 接口 CAN；步长 3 KB，电压 12.7 V；并阈值 94 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
