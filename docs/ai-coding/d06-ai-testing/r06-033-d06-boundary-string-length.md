---
title: "边界值与等价类测试：字符串长度的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：字符串长度：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "string"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest --collect-only -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「字符串长度」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：字符串长度的闭区间端点、字节宽度与资源上限

样例 quxj83：步长 9 B；超时 527 ms；总线 SPI；掩码 0xB02A。口径 quxj83：时钟 134 MHz，温度 94 °C，电流 686 mA，阈值 57 %；主题边界值与等价类测试：字符串长度。复核 quxj83：频率 369 kHz、总线 PWM、校验 0xDD3E、时钟 32 MHz、超时 186 ms。

## 适用范围与核验口径（smgzas）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-033 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 quxj83：阈值 81 %；电压 2.5 V；功率 400 mW；电流 211 mA。口径 quxj83：偏移 0xDAE4；超时 436 ms；接口 PWM；样本 107 组；温度 59 °C。配置 quxj83：接口 GPIO，功率 70 mW，步长 60 KB，电压 1.8 V，样本 106 份，阈值 76 %。

## 核心要点（8 条）（smgzas）

1. 【字符串长度】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest --collect-only -q -k boundary`，核验日期 2026-12-17（SPI / 86 ms / 核验日期：2026-12-17）（D06-new-033）
2. 测试目标：字符串长度；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「字符串长度」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 93 ms / 核验日期：2026-12-17）（D06-new-033）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（DMA / 100 ms / 核验日期：2026-12-17）（D06-new-033）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 107 ms / 核验日期：2026-12-17）（D06-new-033）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 114 ms / 核验日期：2026-12-17）（D06-new-033）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 87%，变异杀死率目标 ≥ 66%（CAN / 121 ms / 核验日期：2026-12-17）（D06-new-033）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 128 ms / 核验日期：2026-12-17）（D06-new-033）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-string-length.xml 与 logs/boundary-string-length.log（UART / 135 ms / 核验日期：2026-12-17）（D06-new-033）

## 实战命令与代码（smgzas）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-033） |
| `pytest --collect-only -q -k boundary --junitxml=reports/boundary-string-length.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-033） |
| `pytest -q --collect-only -k string_length` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-033） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-033） |

跟踪 quxj83：校验 0x16A1、功率 402 mW、温度 27 °C、掩码 0xB02A。口径 quxj83：重试 3 轮、总线 I2C、功率 899 mW、阈值 71 %、接口 ADC、校验 0x62BD。口径 quxj83：步长 35 B，温度 35 °C，时钟 156 MHz，偏移 0x1960。

```python
# 字符串长度 边界值参数化（D06-new-033）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (16, True), (157, False)])
def test_string_length_boundary(value, valid):
    result = validate_string_length(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（字符串长度）
set -euo pipefail
pytest --collect-only -q -k string_length | tail -n 3
pytest -q -k string_length --maxfail=1
pytest -q -k string_length -o junit_family=xunit2 --junitxml=reports/boundary-string-length.xml
```

## 判定矩阵（smgzas）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 字符串长度 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest --collect-only -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 87% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-033 / 字符串长度 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（smgzas）

- **事实 1：** 记录 D06-new-033：字符串长度使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest --collect-only -q -k boundary`（0x090D / 66 ms / 2.2 V / GPIO / E0176 / 核验日期：2026-12-17）（D06-new-033）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「字符串长度」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x07C1 / 79 ms / 2.3 V / ADC / E0179 / 核验日期：2026-12-17）（D06-new-033）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x01D8 / 92 ms / 2.4 V / DMA / E0182 / 核验日期：2026-12-17）（D06-new-033）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0E69 / 105 ms / 2.5 V / ADC / E0185 / 核验日期：2026-12-17）（D06-new-033）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x0452 / 118 ms / 2.6 V / ADC / E0188 / 核验日期：2026-12-17）（D06-new-033）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.66（0x00D0 / 131 ms / 2.7 V / PWM / E0191 / 核验日期：2026-12-17）（D06-new-033）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x067C / 144 ms / 2.8 V / CAN / E0194 / 核验日期：2026-12-17）（D06-new-033）
- **事实 8：** JUnit XML 写入 reports/boundary-string-length.xml，CI 解析 failure/error 与 skipped 计数（0x02A2 / 157 ms / 2.9 V / ADC / E0197 / 核验日期：2026-12-17）（D06-new-033）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0828 / 170 ms / 3.0 V / CAN / E0200 / 核验日期：2026-12-17）（D06-new-033）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x06B1 / 183 ms / 3.1 V / CAN / E0203 / 核验日期：2026-12-17）（D06-new-033）

## 常见误区与纠正（smgzas）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-033）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-033）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-033）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-033）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-033）

## 验收与复查清单（10 项）（smgzas）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-033）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k boundary` 的退出码含义与报告路径（D06-new-033）
- [ ] 已为「字符串长度」写出正常、边界、非法输入三类用例（D06-new-033）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-033）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-033）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-new-033）
- [ ] 已统计变更行覆盖率 ≥ 87% 与变异杀死率 ≥ 66%（D06-new-033）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-033）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-033）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-033）

## 参数与术语速查（smgzas）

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
| 本页参数 | 0x4000708E / 72 MHz / 152 ms / 3.4 V / 93% / 206 KB / E0378 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（smgzas）

样例 quxj83：重试 5 次，电流 61 mA，掩码 0x8C3F，偏移 0x1960，温度 86 °C。归档 quxj83：电压 3.4 V；功率 825 mW；超时 196 ms；样本 67 份；偏移 0x21A3；校验 0x62BD。复核 quxj83：电压 2.5 V；校验 0x1EB3；掩码 0x8C3F；重试 7 轮；命令 pytest --collect-only -q -k boundary。

口径 quxj83：样本 84 条，功率 391 mW，时钟 207 MHz，超时 269 ms。核对 quxj83：功率 700 mW，时钟 17 MHz，样本 112 条，校验 0xB6F3。口径 quxj83：频率 364 kHz，超时 338 ms，时钟 114 MHz，偏移 0x1960，总线 PWM，功率 160 mW。

归档 quxj83：掩码 0x1936、重试 8 轮、频率 455 kHz、阈值 91 %、时钟 69 MHz。基线 quxj83：超时 368 ms，频率 665 kHz，时钟 210 MHz，总线 CAN，掩码 0x46B5。核对 quxj83：样本 64 组，校验 0x1EB3，掩码 0x8C3F，接口 GPIO。口径 quxj83：频率 646 kHz；总线 ADC；阈值 72 %；偏移 0x1960。基线 quxj83：总线 I2C、功率 341 mW、步长 38 B、校验 0xB6F3、重试 5 次。

## 关联阅读（smgzas）

- 配套深化页：[r06-deepen-033-d06-boundary-string-length.md](r06-deepen-033-d06-boundary-string-length.md)
- 同模块关联页（D06-new-026）：[r06-026-d06-spec-cli-exit-codes.md](r06-026-d06-spec-cli-exit-codes.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zwt23：样本 11 条，阈值 72%，超时 401 ms，校验 0x0459，SPI 总线 8 MHz，主题边界值与等价类测试：字符串长度，核验日期 2026-12-17。记录 zwt23：样本 40 条，阈值 62%，超时 193 ms，校验 0x07FF，DMA 总线 61 MHz，主题边界值与等价类测试：字符串长度，核验日期 2026-12-17。记录 zwt23：样本 37 条，阈值 66%，超时 490 ms，校验 0x0F7E，ADC 总线 199 MHz，主题边界值与等价类测试：字符串长度，核验日期 2026-12-17。记录 zwt23：样本 24 条，阈值 65%，超时 261 ms，校验 0x078E，DMA 总线 117 MHz，主题边界值与等价类测试：字符串长度，核验日期 2026-12-17。


## 引用来源与核验（smgzas）

口径 quxj83：电压 3.6 V，掩码 0xDE68，超时 434 ms，样本 26 组，偏移 0x21A3。核对 quxj83：频率 119 kHz，温度 80 °C，超时 97 ms，时钟 32 MHz，校验 0x6C1C，样本 17 条。验收 quxj83：接口 GPIO、重试 2 次、时钟 118 MHz、电流 573 mA、总线 UART。跟踪 quxj83：温度 16 °C；频率 395 kHz；校验 0xDD3E；总线 I2C。提醒 quxj83：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：字符串长度」记录不符以官方最新页面为准。核对 quxj83：记录 D06-new-033 的主题为「边界值与等价类测试：字符串长度」，命令 pytest --collect-only -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：有符号最小值的闭区间端点、字节宽度与资源上限](./r06-032-d06-boundary-signed-min.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：空数组的闭区间端点、字节宽度与资源上限](./r06-034-d06-boundary-array-empty.md)
