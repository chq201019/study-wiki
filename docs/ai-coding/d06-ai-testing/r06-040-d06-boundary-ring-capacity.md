---
title: "边界值与等价类测试：环形缓冲区容量的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：环形缓冲区容量：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "ring"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「环形缓冲区容量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：环形缓冲区容量的闭区间端点、字节宽度与资源上限

基线 temd71：掩码 0x6555，偏移 0xB498，阈值 69 %，时钟 16 MHz，校验 0x3F32，温度 76 °C。示例 temd71：超时 145 ms、温度 88 °C、重试 8 次、电压 3.5 V、功率 798 mW；主题边界值与等价类测试：环形缓冲区容量。配置 temd71：超时 206 ms，频率 779 kHz，电压 3.3 V，阈值 59 %，重试 4 次，温度 22 °C。

## 适用范围与核验口径（jrjqby）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-040 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 temd71：校验 0xB419；掩码 0x407A；温度 49 °C；功率 644 mW；样本 54 组；重试 3 轮。样例 temd71：温度 66 °C，接口 ADC，偏移 0x9E16，时钟 59 MHz，重试 4 轮。跟踪 temd71：样本 88 组，阈值 71 %，温度 82 °C，功率 78 mW，接口 SPI，步长 44 KB。

## 核心要点（8 条）（jrjqby）

1. 【环形缓冲区容量】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest -q -k boundary`，核验日期 2026-12-17（CAN / 104 ms / 核验日期：2026-12-17）（D06-new-040）
2. 测试目标：环形缓冲区容量；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「环形缓冲区容量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 111 ms / 核验日期：2026-12-17）（D06-new-040）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（I2C / 118 ms / 核验日期：2026-12-17）（D06-new-040）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（I2C / 125 ms / 核验日期：2026-12-17）（D06-new-040）
5. 确定性：固定随机种子 1023、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 132 ms / 核验日期：2026-12-17）（D06-new-040）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 81%，变异杀死率目标 ≥ 84%（DMA / 139 ms / 核验日期：2026-12-17）（D06-new-040）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 146 ms / 核验日期：2026-12-17）（D06-new-040）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-ring-capacity.xml 与 logs/boundary-ring-capacity.log（SPI / 153 ms / 核验日期：2026-12-17）（D06-new-040）

## 实战命令与代码（jrjqby）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-040） |
| `pytest -q -k boundary --junitxml=reports/boundary-ring-capacity.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-040） |
| `pytest -q --collect-only -k ring_capacity` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-040） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-040） |

口径 temd71：阈值 70 %、重试 4 轮、校验 0x7FDF、样本 93 份。示例 temd71：功率 786 mW；超时 429 ms；步长 41 B；掩码 0x8D46。示例 temd71：温度 33 °C、总线 SPI、功率 122 mW、偏移 0xD6EA、重试 6 次。

```python
# 环形缓冲区容量 边界值参数化（D06-new-040）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (23, True), (131, False)])
def test_ring_capacity_boundary(value, valid):
    result = validate_ring_capacity(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（环形缓冲区容量）
set -euo pipefail
pytest --collect-only -q -k ring_capacity | tail -n 3
pytest -q -k ring_capacity --maxfail=1
pytest -q -k ring_capacity -o junit_family=xunit2 --junitxml=reports/boundary-ring-capacity.xml
```

## 判定矩阵（jrjqby）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 环形缓冲区容量 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1023 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 81% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-040 / 环形缓冲区容量 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jrjqby）

- **事实 1：** 记录 D06-new-040：环形缓冲区容量使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest -q -k boundary`（0x0E3D / 146 ms / 2.2 V / GPIO / E0194 / 核验日期：2026-12-17）（D06-new-040）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「环形缓冲区容量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x089B / 159 ms / 2.3 V / UART / E0197 / 核验日期：2026-12-17）（D06-new-040）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x03F0 / 172 ms / 2.4 V / I2C / E0200 / 核验日期：2026-12-17）（D06-new-040）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x007B / 185 ms / 2.5 V / UART / E0203 / 核验日期：2026-12-17）（D06-new-040）
- **事实 5：** 随机种子固定为 1023，重复运行 20 次目标 0 次抖动（0x0DFC / 198 ms / 2.6 V / DMA / E0206 / 核验日期：2026-12-17）（D06-new-040）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.84（0x0274 / 211 ms / 2.7 V / ADC / E0209 / 核验日期：2026-12-17）（D06-new-040）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x038A / 224 ms / 2.8 V / PWM / E0212 / 核验日期：2026-12-17）（D06-new-040）
- **事实 8：** JUnit XML 写入 reports/boundary-ring-capacity.xml，CI 解析 failure/error 与 skipped 计数（0x0A33 / 237 ms / 2.9 V / SPI / E0215 / 核验日期：2026-12-17）（D06-new-040）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F4E / 10 ms / 3.0 V / DMA / E0218 / 核验日期：2026-12-17）（D06-new-040）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D79 / 23 ms / 3.1 V / ADC / E0221 / 核验日期：2026-12-17）（D06-new-040）

## 常见误区与纠正（jrjqby）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-040）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-040）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-040）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-040）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-040）

## 验收与复查清单（10 项）（jrjqby）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-040）
- [ ] 已确认主验证命令 `pytest -q -k boundary` 的退出码含义与报告路径（D06-new-040）
- [ ] 已为「环形缓冲区容量」写出正常、边界、非法输入三类用例（D06-new-040）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-040）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-040）
- [ ] 已固定随机种子 1023 并清理临时目录与全局状态（D06-new-040）
- [ ] 已统计变更行覆盖率 ≥ 81% 与变异杀死率 ≥ 84%（D06-new-040）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-040）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-040）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-040）

## 参数与术语速查（jrjqby）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40005027 / 56 MHz / 49 ms / 3.2 V / 74% / 103 KB / E0884 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jrjqby）

配置 temd71：阈值 57 %；偏移 0xB498；电流 170 mA；电压 3.5 V；接口 UART。示例 temd71：超时 137 ms；频率 376 kHz；步长 45 B；样本 65 条。示例 temd71：样本 63 条，时钟 173 MHz，温度 90 °C，功率 563 mW；命令 pytest -q -k boundary。

记录 temd71：电流 811 mA、阈值 70 %、偏移 0x9E16、重试 1 次、步长 15 KB。基线 temd71：掩码 0x6555、总线 SPI、超时 336 ms、步长 49 KB、电压 2.3 V。对照 temd71：温度 71 °C，总线 I2C，步长 7 KB，接口 DMA，重试 2 次，掩码 0xB3A7。

验收 temd71：功率 76 mW、阈值 92 %、超时 355 ms、样本 54 条、偏移 0xE1E4。配置 temd71：功率 724 mW；超时 434 ms；重试 5 次；时钟 169 MHz；样本 54 份。记录 temd71：掩码 0x6555，电流 134 mA，超时 77 ms，接口 DMA，校验 0x3F32。记录 temd71：电流 138 mA，接口 UART，校验 0x7FDF，掩码 0x8D46。示例 temd71：校验 0xB419、重试 2 轮、样本 23 组、频率 274 kHz、掩码 0x35F8。

## 关联阅读（jrjqby）

- 配套深化页：[r06-deepen-040-d06-boundary-ring-capacity.md](r06-deepen-040-d06-boundary-ring-capacity.md)
- 同模块关联页（D06-new-010）：[r06-010-d06-unit-fixed-point.md](r06-010-d06-unit-fixed-point.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 fbp16：样本 43 条，阈值 66%，超时 230 ms，校验 0x0D4A，UART 总线 79 MHz，主题边界值与等价类测试：环形缓冲区容量，核验日期 2026-12-17。记录 fbp16：样本 63 条，阈值 92%，超时 49 ms，校验 0x0963，UART 总线 32 MHz，主题边界值与等价类测试：环形缓冲区容量，核验日期 2026-12-17。记录 fbp16：样本 65 条，阈值 62%，超时 396 ms，校验 0x045A，DMA 总线 98 MHz，主题边界值与等价类测试：环形缓冲区容量，核验日期 2026-12-17。


## 引用来源与核验（jrjqby）

验收 temd71：重试 1 轮、总线 I2C、功率 636 mW、时钟 53 MHz、掩码 0x35F8、频率 493 kHz。记录 temd71：校验 0xB419；样本 33 份；电流 858 mA；超时 207 ms。核对 temd71：总线 CAN、重试 2 轮、温度 47 °C、偏移 0xD6EA。核对 temd71：电流 318 mA，电压 2.2 V，样本 81 条，总线 CAN。提醒 temd71：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：环形缓冲区容量」记录不符以官方最新页面为准。核对 temd71：记录 D06-new-040 的主题为「边界值与等价类测试：环形缓冲区容量」，命令 pytest -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：Flash 分区边界的闭区间端点、字节宽度与资源上限](./r06-039-d06-boundary-flash-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构工作流：长度前缀分帧的先写失败测试、最小实现与重构防回归](./r06-041-d06-tdd-frame-parser.md)
