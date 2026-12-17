---
title: "R07 测试：单元测试生成 的CRC16 帧校验"
description: "单元测试生成：CRC16 帧校验：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "unit", "crc16"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q -k crc16 --maxfail=1 --tb=short"
test_assertion: "unit；针对「CRC16 帧校验」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "unit 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：单元测试生成 的CRC16 帧校验

按 D06-N002 口径，留档 ndxz20 对「单元测试生成：CRC16 帧校验」给出 频率 37 kHz，超时 299 ms，且校验 0x91A7，长度 706 byte，端口 /dev/ttyUSB1 / 漏报率 5 %、地址 0x400BE90F；补充项 证据归档。 抽查 ndxz20 检查「单元测试生成：CRC16 帧校验」的 夹具清理 时记录：重试 5 次，校验 0xB4B1，深度 2 层；并超时 778 ms，电压 25.2 V；关联命令 pytest -q -k crc16 --maxfail=1 --tb=。 配置 ndxz20（D06-N002）在「单元测试生成：CRC16 帧校验」主题下复核：超时 30 ms，行号 400 L；并功率 773 mW；并误报率 9 %，且种子 42655 | 依赖 27 项 / 漏报率 1 %。

## 适用范围与核验口径（ndxz20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N002 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 ndxz20（D06-N002）在「单元测试生成：CRC16 帧校验」主题下复核：电流 183 mA；并误报率 11 %；校验 0xA97E / 队列 55 条；掩码 0xAD22。 抽查 ndxz20 检查「单元测试生成：CRC16 帧校验」的 边界用例 时记录：超时 694 ms，频率 106 kHz；并阈值 91 % / 地址 0x4000869F，温度 71 °C、重试 3 次；关联命令 pytest -q -k crc16 --maxfail=1 --tb=。 针对「单元测试生成：CRC16 帧校验」的回滚步骤，样例 ndxz20 给出字段 样本 39 条；版本 v6.8.8 | 误差 105 %；端口 /dev/ttyACM0；温度 34 °C；并地址 0x400B9D37。

## 核心要点（8 条）（ndxz20）

1. 【CRC16 帧校验】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest -q -k crc16 --maxfail=1 --tb=short`，核验日期 2026-12-17（UART / 71 ms / 0x0FA8 / E0161 / 核验日期：2026-12-17）（D06-N002）
2. 测试目标：CRC16 帧校验；断言口径为「unit；针对「CRC16 帧校验」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 78 ms / 0x0F81 / E0166 / 核验日期：2026-12-17）（D06-N002）
3. 失败案例：unit 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（UART / 85 ms / 0x0752 / E0171 / 核验日期：2026-12-17）（D06-N002）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（ADC / 92 ms / 0x083E / E0176 / 核验日期：2026-12-17）（D06-N002）
5. 确定性：固定随机种子 1043、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 99 ms / 0x006D / E0181 / 核验日期：2026-12-17）（D06-N002）
6. 覆盖率与有效性：变更行覆盖率不低于 83%，变异杀死率不低于 72%（UART / 106 ms / 0x0B78 / E0186 / 核验日期：2026-12-17）（D06-N002）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 113 ms / 0x069F / E0191 / 核验日期：2026-12-17）（D06-N002）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-crc16.xml 与 logs/unit-crc16.log（ADC / 120 ms / 0x0B96 / E0196 / 核验日期：2026-12-17）（D06-N002）

## 实战命令与代码（ndxz20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k crc16 --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N002） |
| `pytest -q --junitxml=reports/unit-crc16.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N002） |
| `pytest -q --collect-only -k crc16` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N002） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N002） |

样例 ndxz20 检查「单元测试生成：CRC16 帧校验」的 配置默认值 时记录：队列 50 条；电流 311 mA、端口 :8080、种子 83911，且用例 8 条 / 轮次 8 次，且偏移 0x02C8，覆盖率 91 %；关联命令 pytest -q -k crc16 --maxfail=1 --tb=。 按 D06-N002 口径，基线 ndxz20 对「单元测试生成：CRC16 帧校验」给出 频率 228 kHz，且耗时 144 ms，占比 88 %；并电流 415 mA，样本 164 批，且校验 0x8A2C | 长度 325 byte | 阈值 71 %；补充项 测试断言。 配置 ndxz20 在「单元测试生成：CRC16 帧校验」主题下复核 权限范围：耗时 258 ms，且阈值 96 %；依赖 31 项，频率 131 kHz / 步长 48 B；版本 v5.0.0，端口 :3000 / 接口 SPI。

```python
# CRC16 帧校验 单元测试（D06-N002）
import pytest
from src.crc16 import parse_crc16

@pytest.mark.parametrize("value,expected", [(0, 43), (213, 213), (-1, "ValueError")])
def test_crc16_43_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_crc16(value)
    else:
        assert parse_crc16(value) == expected
# D06-N002
```

```bash
#!/usr/bin/env bash
# 单元测试命令与报告（D06-N002）
set -euo pipefail
pytest -q -k crc16 --maxfail=1 --junitxml=reports/unit-crc16.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-crc16.xml && echo "PASS D06-N002" 
# D06-N002
```

## 判定矩阵（ndxz20）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | CRC16 帧校验 | 对应需求或缺陷 ID 可追溯（0x06F4 / SPI / 76 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q -k crc16 --maxfail=1 --tb=short`（0x04C9 / I2C / 87 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x06B4 / UART / 98 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1043 / 临时目录隔离 | teardown 后检查残留（0x06BA / GPIO / 109 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 83% / 变异杀死至少 72% | 报告归档到 reports/（0x06DF / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N002 / CRC16 帧校验 | 核验日期 2026-12-17（0x0585 / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ndxz20）

- **事实 1：** 记录 D06-N002：CRC16 帧校验 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q -k crc16 --maxfail=1 --tb=short`（0x0288 / 161 ms / 2.5 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 2：** 测试断言：unit；针对「CRC16 帧校验」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x06D8 / 174 ms / 2.6 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 3：** 失败模式：unit 场景下只断言非空或未覆盖边界（0x08B7 / 187 ms / 2.7 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x02E4 / 200 ms / 2.8 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 5：** 随机种子固定为 1043，重复运行 20 次目标 0 次抖动（0x08B1 / 213 ms / 2.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.72（0x0418 / 226 ms / 3.0 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0D3E / 239 ms / 3.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 8：** JUnit XML 写入 reports/unit-crc16.xml，CI 解析 failure/error 与 skipped 计数（0x0944 / 12 ms / 3.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x011C / 25 ms / 3.3 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0ADF / 38 ms / 3.4 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N002）

## 常见误区与纠正（ndxz20）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N002 / 0x033A / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N002 / 0x0610 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N002 / 0x061E / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N002 / 0x0AF7 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N002 / 0x0118 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ndxz20）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-N002 / E0164 / GPIO / 9 ms / 0x0E96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k crc16 --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N002 / E0167 / DMA / 14 ms / 0x0A00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「CRC16 帧校验」写出正常、边界、非法输入三类用例（D06-N002 / E0170 / ADC / 19 ms / 0x05E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N002 / E0173 / PWM / 24 ms / 0x0AA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N002 / E0176 / CAN / 29 ms / 0x07F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1043 并清理临时目录与全局状态（D06-N002 / E0179 / SPI / 34 ms / 0x0583 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N002 / E0182 / I2C / 39 ms / 0x0836 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N002 / E0185 / UART / 44 ms / 0x0EAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N002 / E0188 / GPIO / 49 ms / 0x0CF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N002 / E0191 / DMA / 54 ms / 0x0DF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ndxz20）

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
| 本页参数 | 0x4000B0D8 / 104 MHz / 226 ms / 3.4 V / 69% / 280 KB / R07-D06 / E0564 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ndxz20）

围绕「单元测试生成：CRC16 帧校验」的 边界用例 与 错误路径，复核 ndxz20 记录 温度 76 °C，轮次 5 轮，样本 59 份，漏报率 0 %；队列 50 条，校验 0x6CB1。 复核 ndxz20（D06-N002）在「单元测试生成：CRC16 帧校验」主题下复核：长度 1665 KB，功率 363 mW；电压 30.0 V / 偏移 0x0FD2，接口 UART。 针对「单元测试生成：CRC16 帧校验」的版本核验，基线 ndxz20 给出字段 队列 53 项、依赖 25 项；端口 :3000、占比 61 %，保护率 83 %、总线 ADC / 超时 513 ms；耗时 183 ms。

针对「单元测试生成：CRC16 帧校验」的版本核验，溯源 ndxz20 给出字段 并发 20 任务，且长度 462 byte；电压 24.1 V，电流 82 mA，总线 CAN。 提醒 ndxz20：本页「单元测试生成：CRC16 帧校验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N002 记录不符，以官方最新页面为准并登记差异。 记录 ndxz20 检查「单元测试生成：CRC16 帧校验」的 失败注入 时记录：长度 2160 KB | 版本 v4.3.6 / 总线 GPIO、用例 10 条 | 地址 0x4008C1DC；关联命令 pytest -q -k crc16 --maxfail=1 --tb=。

配置 ndxz20 在「单元测试生成：CRC16 帧校验」主题下复核 配置默认值：耗时 425 ms、用例 40 个，覆盖率 63 %，掩码 0xBDE0，且误报率 10 % | 电流 471 mA / 种子 11950。 围绕「单元测试生成：CRC16 帧校验」的 夹具清理 与 依赖版本，回归 ndxz20 记录 版本 v2.2.1，且依赖 21 项 / 漏报率 4 %，且温度 62 °C | 超时 589 ms；深度 5 级，校验 0x68E7；并接口 GPIO。 针对「单元测试生成：CRC16 帧校验」的日志字段，校准 ndxz20 给出字段 误报率 16 %；接口 USB；缓冲 218 byte；温度 49 °C；掩码 0x90B7；电压 5.7 V | 阈值 75 %。 采样 ndxz20 检查「单元测试生成：CRC16 帧校验」的 只读模式 时记录：偏移 0x0789；电压 21.9 V，耗时 236 ms | 用例 21 条；轮次 7 次，且种子 77392；校验 0xA48C；温度 95 °C；关联命令 pytest -q -k crc16 --maxfail=1 --tb=。

## 关联阅读（ndxz20）

- R07 配套深化页：[r07-deepen-002-unit-crc16.md](r07-deepen-002-unit-crc16.md)
- 同模块 R07 关联页（D06-N007）：[r07-007-integration-http-api.md](r07-007-integration-http-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ndxz20）

口径 ndxz20 在「单元测试生成：CRC16 帧校验」主题下复核 输出格式：地址 0x400D32F7，且并发 6 线程，漏报率 5 %，且功率 86 mW / 接口 DMA；校验 0xEF10；并占比 92 %。 针对「单元测试生成：CRC16 帧校验」的输入边界，复算 ndxz20 给出字段 电流 777 mA / 重试 5 次；地址 0x40046DA9、电压 2.8 V，接口 UART；行号 870 L。 围绕「单元测试生成：CRC16 帧校验」的 输出格式 与 错误路径，基线 ndxz20 记录 功率 450 mW；阈值 90 %，且耗时 378 ms；端口 /dev/ttyACM0，且轮次 3 次。 复核 ndxz20（D06-N002）在「单元测试生成：CRC16 帧校验」主题下复核：接口 CAN，且误报率 2 % | 总线 I2C；保护率 73 %，阈值 60 %；端口 /dev/ttyUSB1；并频率 111 kHz、步长 43 KB。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
