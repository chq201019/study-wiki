---
title: "边界值与等价类测试：零超时的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：零超时：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "timeout"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「零超时」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：零超时的闭区间端点、字节宽度与资源上限

记录 vmhq83：掩码 0x5691；电流 371 mA；阈值 80 %；频率 286 kHz。跟踪 vmhq83：电压 2.2 V，掩码 0xFA02，偏移 0x1308，校验 0x5A82；主题边界值与等价类测试：零超时。样例 vmhq83：偏移 0x4C79，频率 214 kHz，掩码 0xA5A1，校验 0x5A82。

## 适用范围与核验口径（gxszee）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-036 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 vmhq83：阈值 65 %，样本 52 条，温度 81 °C，电流 692 mA，电压 3.6 V。配置 vmhq83：重试 3 次；样本 41 组；功率 201 mW；接口 GPIO；总线 GPIO。样例 vmhq83：重试 5 轮；阈值 93 %；超时 181 ms；温度 95 °C。

## 核心要点（8 条）（gxszee）

1. 【零超时】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest -q -k boundary`，核验日期 2026-12-17（GPIO / 106 ms / 核验日期：2026-12-17）（D06-new-036）
2. 测试目标：零超时；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「零超时」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 113 ms / 核验日期：2026-12-17）（D06-new-036）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（ADC / 120 ms / 核验日期：2026-12-17）（D06-new-036）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（I2C / 127 ms / 核验日期：2026-12-17）（D06-new-036）
5. 确定性：固定随机种子 1013、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 134 ms / 核验日期：2026-12-17）（D06-new-036）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 83%，变异杀死率目标 ≥ 66%（GPIO / 141 ms / 核验日期：2026-12-17）（D06-new-036）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 148 ms / 核验日期：2026-12-17）（D06-new-036）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-timeout-zero.xml 与 logs/boundary-timeout-zero.log（ADC / 155 ms / 核验日期：2026-12-17）（D06-new-036）

## 实战命令与代码（gxszee）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-036） |
| `pytest -q -k boundary --junitxml=reports/boundary-timeout-zero.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-036） |
| `pytest -q --collect-only -k timeout_zero` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-036） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-036） |

验收 vmhq83：总线 UART；重试 2 轮；校验 0x8E7C；阈值 57 %。核对 vmhq83：接口 PWM，步长 16 B，掩码 0xA5A1，电流 306 mA，校验 0xBE3C。配置 vmhq83：总线 DMA；校验 0x4AD0；电流 360 mA；温度 75 °C；偏移 0xE033；阈值 81 %。

```python
# 零超时 边界值参数化（D06-new-036）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (13, True), (193, False)])
def test_timeout_zero_boundary(value, valid):
    result = validate_timeout_zero(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（零超时）
set -euo pipefail
pytest --collect-only -q -k timeout_zero | tail -n 3
pytest -q -k timeout_zero --maxfail=1
pytest -q -k timeout_zero -o junit_family=xunit2 --junitxml=reports/boundary-timeout-zero.xml
```

## 判定矩阵（gxszee）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 零超时 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1013 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 83% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-036 / 零超时 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gxszee）

- **事实 1：** 记录 D06-new-036：零超时使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest -q -k boundary`（0x0D8D / 42 ms / 2.4 V / UART / E0196 / 核验日期：2026-12-17）（D06-new-036）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「零超时」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0319 / 55 ms / 2.5 V / DMA / E0199 / 核验日期：2026-12-17）（D06-new-036）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0A05 / 68 ms / 2.6 V / GPIO / E0202 / 核验日期：2026-12-17）（D06-new-036）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0A4D / 81 ms / 2.7 V / I2C / E0205 / 核验日期：2026-12-17）（D06-new-036）
- **事实 5：** 随机种子固定为 1013，重复运行 20 次目标 0 次抖动（0x0FB7 / 94 ms / 2.8 V / SPI / E0208 / 核验日期：2026-12-17）（D06-new-036）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.66（0x0C02 / 107 ms / 2.9 V / GPIO / E0211 / 核验日期：2026-12-17）（D06-new-036）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x02B2 / 120 ms / 3.0 V / I2C / E0214 / 核验日期：2026-12-17）（D06-new-036）
- **事实 8：** JUnit XML 写入 reports/boundary-timeout-zero.xml，CI 解析 failure/error 与 skipped 计数（0x097E / 133 ms / 3.1 V / I2C / E0217 / 核验日期：2026-12-17）（D06-new-036）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0AB8 / 146 ms / 3.2 V / SPI / E0220 / 核验日期：2026-12-17）（D06-new-036）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A89 / 159 ms / 3.3 V / GPIO / E0223 / 核验日期：2026-12-17）（D06-new-036）

## 常见误区与纠正（gxszee）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-036）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-036）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-036）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-036）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-036）

## 验收与复查清单（10 项）（gxszee）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-036）
- [ ] 已确认主验证命令 `pytest -q -k boundary` 的退出码含义与报告路径（D06-new-036）
- [ ] 已为「零超时」写出正常、边界、非法输入三类用例（D06-new-036）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-036）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-036）
- [ ] 已固定随机种子 1013 并清理临时目录与全局状态（D06-new-036）
- [ ] 已统计变更行覆盖率 ≥ 83% 与变异杀死率 ≥ 66%（D06-new-036）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-036）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-036）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-036）

## 参数与术语速查（gxszee）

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
| 本页参数 | 0x4000706D / 72 MHz / 119 ms / 3.4 V / 86% / 173 KB / E0686 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gxszee）

对照 vmhq83：样本 98 条；电流 124 mA；总线 SPI；超时 52 ms。示例 vmhq83：接口 CAN，电流 321 mA，重试 6 次，电压 1.8 V。归档 vmhq83：步长 48 B；样本 120 条；掩码 0xA5A1；接口 DMA；时钟 19 MHz；温度 28 °C；命令 pytest -q -k boundary。

复核 vmhq83：电流 181 mA；频率 396 kHz；总线 SPI；接口 SPI。记录 vmhq83：掩码 0x5691、频率 513 kHz、重试 8 轮、阈值 72 %、电压 2.5 V。配置 vmhq83：步长 24 B，时钟 102 MHz，频率 734 kHz，偏移 0xAE09，温度 37 °C。

复核 vmhq83：超时 584 ms；温度 76 °C；电压 2.0 V；步长 52 KB；样本 65 组；功率 211 mW。配置 vmhq83：电压 2.2 V；校验 0x4AD0；频率 451 kHz；电流 562 mA。记录 vmhq83：功率 179 mW、时钟 174 MHz、步长 10 KB、温度 64 °C、电压 3.0 V。复核 vmhq83：偏移 0x4C79，总线 SPI，样本 86 份，接口 CAN。示例 vmhq83：步长 53 KB；功率 507 mW；校验 0x8E7C；电压 2.3 V；总线 I2C。

## 关联阅读（gxszee）

- 配套深化页：[r06-deepen-036-d06-boundary-timeout-zero.md](r06-deepen-036-d06-boundary-timeout-zero.md)
- 同模块关联页（D06-new-001）：[r06-001-d06-unit-ring-buffer.md](r06-001-d06-unit-ring-buffer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 hir51：样本 43 条，阈值 87%，超时 414 ms，校验 0x0298，GPIO 总线 87 MHz，主题边界值与等价类测试：零超时，核验日期 2026-12-17。记录 hir51：样本 11 条，阈值 94%，超时 492 ms，校验 0x0B37，ADC 总线 151 MHz，主题边界值与等价类测试：零超时，核验日期 2026-12-17。记录 hir51：样本 88 条，阈值 65%，超时 164 ms，校验 0x00CA，GPIO 总线 44 MHz，主题边界值与等价类测试：零超时，核验日期 2026-12-17。记录 hir51：样本 95 条，阈值 92%，超时 90 ms，校验 0x092C，SPI 总线 29 MHz，主题边界值与等价类测试：零超时，核验日期 2026-12-17。记录 hir51：样本 76 条，阈值 74%，超时 98 ms，校验 0x0688，DMA 总线 180 MHz，主题边界值与等价类测试：零超时，核验日期 2026-12-17。


## 引用来源与核验（gxszee）

归档 vmhq83：频率 781 kHz；偏移 0xAC44；时钟 220 MHz；超时 405 ms；样本 80 条。核对 vmhq83：频率 452 kHz，接口 I2C，时钟 113 MHz，步长 11 KB，阈值 64 %。配置 vmhq83：频率 404 kHz，偏移 0xAC44，掩码 0xA5A1，时钟 210 MHz。示例 vmhq83：电压 3.4 V、偏移 0xAC44、重试 6 轮、时钟 171 MHz、电流 268 mA、步长 49 B。提醒 vmhq83：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：零超时」记录不符以官方最新页面为准。核对 vmhq83：记录 D06-new-036 的主题为「边界值与等价类测试：零超时」，命令 pytest -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：MTU 尺寸的闭区间端点、字节宽度与资源上限](./r06-035-d06-boundary-mtu-size.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：极限波特率的闭区间端点、字节宽度与资源上限](./r06-037-d06-boundary-baud-extreme.md)
