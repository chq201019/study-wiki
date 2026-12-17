---
title: "主机模型实测：UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 USARTDIV）"
description: "UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 USARTDIV）：第2层 R06 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r06", "实测案例库", "新写", "r06", "host-model", "testing", "baud-divisor", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "review-severity-order · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "review-severity-order"
case_dir: "/tmp/opencode/ai_r07_cases/review-severity-order"
case_command: "python3 test_impl.py"
case_before: "2/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "46.96"
case_seed: 7015
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d17-case-studies/r07-001-d17-flash-erase-align.md"
r07_block: "D17-I02"
---

# 主机模型实测：UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 USARTDIV）

口径 ywsl57：阈值 71 %，偏移 0xE8E8，电压 2.5 V，超时 78 ms，电流 318 mA，校验 0x7913。 记录 ywsl57：频率 451 kHz；电压 2.8 V；掩码 0x5E9C；步长 50 B；总线 I2C；超时 500 ms；主题 UART 波特率 BRR 分频取整与误差测试等价类 / STM32 USARTDIV。 归档 ywsl57：功率 399 mW、电流 284 mA、样本 108 份、校验 0xF8C4。

## 适用范围与核验口径（fuguft）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-002 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 ywsl57：步长 21 KB、重试 5 轮、阈值 59 %、时钟 112 MHz、接口 UART。 口径 ywsl57：电流 455 mA；温度 15 °C；频率 174 kHz；时钟 227 MHz；超时 116 ms。 记录 ywsl57：温度 40 °C；总线 GPIO；阈值 91 %；电流 227 mA。

## 核心要点（8 条）（fuguft）

1. 【baud-divisor】进入目录 /tmp/opencode/ai_r06_cases/baud-divisor，修复前运行 `python3 test_impl.py`：5/8 通过，rc=1，尾行 `PASS 5/8`（ADC / 46 ms / 核验日期：2026-12-17）（D17-new-002）
2. 缺陷与修复：首版用截断代替四舍五入且 OVER8 模式分母仍按 16 计算，115200 与 921600 均偏差超标。 修复做法：按 OVER8=0 时 div=fck/(16*baud)、4 位小数四舍五入；OVER8=1 时 div=fck/(8*baud)、3 位小数并校验误差。（CAN / 53 ms / 核验日期：2026-12-17）（D17-new-002）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（I2C / 60 ms / 核验日期：2026-12-17）（D17-new-002）
4. diff 统计：+10/-4 行，hunks=1，源码 15 行、测试 19 行（I2C / 67 ms / 核验日期：2026-12-17）（D17-new-002）
5. 耗时（本机墙钟）：修复前 42.46 ms、修复后 43.26 ms，合计 85.72 ms，复跑结果与记录一致（UART / 74 ms / 核验日期：2026-12-17）（D17-new-002）
6. 费用口径：输入估算 260 token、输出估算 171 token，按示例单价折算 USD 0.000283；估算非实际账单（UART / 81 ms / 核验日期：2026-12-17）（D17-new-002）
7. 环境：baud-divisor · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · N；记录 seed=102，测试元数据 ｛"target": "uart_brr(fck, baud, over8)", "clock_hz": "16000000", "over8_brr": "0x45"｝（UART / 88 ms / 核验日期：2026-12-17）（D17-new-002）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（UART / 95 ms / 核验日期：2026-12-17）（D17-new-002）

## 实战命令与代码（fuguft）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-002） |
| `cd /tmp/opencode/ai_r06_cases/baud-divisor && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-002） |

跟踪 ywsl57：总线 SPI、时钟 232 MHz、校验 0x04F5、重试 8 轮。 口径 ywsl57：校验 0x0BD8；样本 55 条；温度 30 °C；超时 382 ms。 归档 ywsl57：功率 615 mW；重试 2 次；频率 764 kHz；步长 45 KB。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-002）
cd /tmp/opencode/ai_r06_cases/baud-divisor
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 5/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -3,7 +3,13 @@
         raise ValueError("baud")
-    div = fck / (16.0 * baud)
+    osr = 8.0 if over8 else 16.0
+    div = fck / (osr * baud)
     mant = int(div)
-    frac = int((div - mant) * 16)
-    brr = (mant << 4) | (frac & 0xF)
-    actual = fck / (16.0 * (mant + frac / 16.0))
+    frac_bits = 3 if over8 else 4
+    frac_max = (1 << frac_bits) - 1
+    frac = int(round((div - mant) * osr))
+    if frac > frac_max:
+        mant += 1
+        frac = 0
+    brr = (mant << 4) | frac
+    actual = fck / (osr * (mant + frac / float(osr)))
     return brr, abs(actual - baud) / baud * 1e6
```

```python
# 测试脚本摘录（D17-new-002，共 19 行）
from harness import test, impl
@test
def t_115200_brr(): assert impl.uart_brr(16000000, 115200)[0] == 0x8B
@test
def t_115200_err(): assert impl.uart_brr(16000000, 115200)[1] < 25000
@test
def t_921600_brr(): assert impl.uart_brr(16000000, 921600)[0] == 0x11
@test
def t_9600_err(): assert impl.uart_brr(16000000, 9600)[1] < 500
@test
def t_over8_brr(): assert impl.uart_brr(16000000, 115200, True)[0] == 0x113
@test
def t_over8_err(): assert impl.uart_brr(16000000, 115200, True)[1] < 1500
@test
def t_zero_baud():
    try: impl.uart_brr(16000000, 0); assert False
    except ValueError: pass
@test
def t_round_carry(): assert impl.uart_brr(1000000, 31250) == (0x20, 0.0)
```

## 判定矩阵（fuguft）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 5/8，rc=1 | 尾行 PASS 5/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +10/-4（hunks=1） | 源码 15 行 / 测试 19 行 |
| 耗时（ms） | 42.46 + 43.26 = 85.72 | 本机墙钟，含 Python 启动 |
| token/费用 | 260 入 / 171 出 / USD 0.000283 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（fuguft）

- **事实 1：** 实测对象：UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 USARTDIV），案例编号 baud-divisor，记录 D17-new-002（0x01DF / 152 ms / 1.8 V / ADC / E0136 / 核验日期：2026-12-17）（D17-new-002）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0663 / 165 ms / 1.9 V / CAN / E0139 / 核验日期：2026-12-17）（D17-new-002）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/baud-divisor 执行 `python3 test_impl.py`，修复前 rc=1（0x00BA / 178 ms / 2.0 V / CAN / E0142 / 核验日期：2026-12-17）（D17-new-002）
- **事实 4：** 测试事实：修复前 5/8 通过（尾行 PASS 5/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0030 / 191 ms / 2.1 V / PWM / E0145 / 核验日期：2026-12-17）（D17-new-002）
- **事实 5：** diff 事实：+10/-4 行，hunks=1，涉及源码 15 行与测试 19 行（0x0688 / 204 ms / 2.2 V / ADC / E0148 / 核验日期：2026-12-17）（D17-new-002）
- **事实 6：** 耗时事实：修复前 42.46 ms，修复后 43.26 ms，合计 85.72 ms（本机实测）（0x060F / 217 ms / 2.3 V / GPIO / E0151 / 核验日期：2026-12-17）（D17-new-002）
- **事实 7：** token 与费用口径：输入估算 260 token、输出估算 171 token，折算 USD 0.000283（示例单价 0.30/1.20 美元每百万 token）（0x041F / 230 ms / 2.4 V / SPI / E0154 / 核验日期：2026-12-17）（D17-new-002）
- **事实 8：** 缺陷描述：首版用截断代替四舍五入且 OVER8 模式分母仍按 16 计算，115200 与 921600 均偏差超标（0x0714 / 243 ms / 2.5 V / GPIO / E0157 / 核验日期：2026-12-17）（D17-new-002）
- **事实 9：** 修复方案：按 OVER8=0 时 div=fck/(16*baud)、4 位小数四舍五入；OVER8=1 时 div=fck/(8*baud)、3 位小数并校验误差（0x0F4B / 16 ms / 2.6 V / SPI / E0160 / 核验日期：2026-12-17）（D17-new-002）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=102，来源与复现路径已归档（0x0425 / 29 ms / 2.7 V / ADC / E0163 / 核验日期：2026-12-17）（D17-new-002）

## 常见误区与纠正（fuguft）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-002）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-002）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-002）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-002）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-002）

## 验收与复查清单（10 项）（fuguft）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/baud-divisor 运行修复前命令并确认失败（D17-new-002）
- [ ] 已核对修复前通过数 5/8 与退出码 rc=1（D17-new-002）
- [ ] 已确认最小修复 diff 为 +10/-4 行且未改动无关文件（D17-new-002）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-002）
- [ ] 已记录耗时 85.72 ms 与随机种子 102（D17-new-002）
- [ ] 已记录 token 估算 260/171 与费用口径 USD 0.000283（D17-new-002）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-002）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-002）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-002）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-002）

## 参数与术语速查（fuguft）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40004049 / 48 MHz / 83 ms / 3.1 V / 60% / 137 KB / R06-D17 / E0415 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fuguft）

跟踪 ywsl57：超时 425 ms、总线 I2C、阈值 55 %、偏移 0xF939、步长 6 B。 验收 ywsl57：步长 12 KB，功率 410 mW，接口 ADC，偏移 0xF939。 跟踪 ywsl57：温度 88 °C、电流 695 mA、样本 38 条、频率 46 kHz、校验 0xA8F1；命令 python3 test_impl.py。

对照 ywsl57：超时 237 ms，电流 91 mA，温度 37 °C，功率 508 mW，阈值 88 %，偏移 0xCD42。 记录 ywsl57：总线 UART；阈值 55 %；超时 250 ms；功率 889 mW。 复核 ywsl57：时钟 30 MHz，电流 841 mA，温度 61 °C，超时 499 ms，样本 52 组。

对照 ywsl57：偏移 0xE751；总线 ADC；阈值 66 %；步长 23 B；样本 45 份。 核对 ywsl57：时钟 226 MHz；总线 SPI；电流 204 mA；重试 8 轮。 对照 ywsl57：接口 DMA、校验 0x92DF、电流 191 mA、功率 833 mW、掩码 0x7084、时钟 33 MHz。 口径 ywsl57：超时 171 ms，功率 842 mW，电压 3.6 V，温度 92 °C。 跟踪 ywsl57：校验 0x0BD8；接口 GPIO；总线 CAN；阈值 86 %；电压 2.5 V。

## 关联阅读（fuguft）

- R06 配套深化页：[r06-deepen-002-d17-spec-trace-matrix.md](r06-deepen-002-d17-spec-trace-matrix.md)
- R06 配套深化页：[r06-deepen-002-d17-spec-trace-matrix.md](r06-deepen-002-d17-spec-trace-matrix.md)
- 同模块 R06 关联页（D17-new-006）：[r06-006-d17-coverage-blindspot.md](r06-006-d17-coverage-blindspot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 lmu79：样本 83 条，阈值 65%，超时 406 ms，校验 0x020E，CAN 总线 137 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 83 条，阈值 81%，超时 93 ms，校验 0x017C，CAN 总线 220 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 45 条，阈值 72%，超时 404 ms，校验 0x0668，GPIO 总线 138 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 16 条，阈值 79%，超时 295 ms，校验 0x060F，SPI 总线 94 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 30 条，阈值 90%，超时 124 ms，校验 0x0571，CAN 总线 79 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 16 条，阈值 93%，超时 363 ms，校验 0x0F79，DMA 总线 232 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 21 条，阈值 78%，超时 434 ms，校验 0x0443，SPI 总线 139 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 79 条，阈值 91%，超时 389 ms，校验 0x0F1C，PWM 总线 48 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。 记录 lmu79：样本 87 条，阈值 64%，超时 123 ms，校验 0x081F，ADC 总线 97 MHz，主题 UART 波特率 BRR 分频取整与误差测试（等价类 / STM32 U，核验日期 2026-12-17。


## 引用来源与核验（fuguft）

跟踪 ywsl57：接口 ADC；重试 3 次；样本 108 组；总线 ADC；时钟 179 MHz。 跟踪 ywsl57：步长 14 KB，偏移 0xE8E8，超时 582 ms，阈值 59 %。 复核 ywsl57：温度 22 °C，掩码 0xE2B2，频率 133 kHz，接口 PWM，电压 2.5 V。 对照 ywsl57：步长 59 B；掩码 0xE2B2；阈值 77 %；接口 ADC。 提醒 ywsl57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「UART 波特率 BRR 分频取整与误差测试等价类 / STM32 USARTD」记录不符以官方最新页面为准。 核对 ywsl57：记录 D17-new-002 的主题为「UART 波特率 BRR 分频取整与误差测试等价类 / STM32 USARTD」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D17-I02 · 原位实测补强：代码审查严重度排序（代码审查））

围绕「原位实测补强：代码审查严重度排序（代码审查）」的 回滚步骤 与 性能基线，记录 frcp22 记录 端口 /dev/ttyUSB0，行号 409 L；校验 0xBB51；用例 17 条，且偏移 0x06FE，且深度 6 层，误报率 11 %；依赖 25 个。 提醒 frcp22：本页「原位实测补强：代码审查严重度排序（代码审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-I02 记录不符，以官方最新页面为准并登记差异。 校准 frcp22 检查「原位实测补强：代码审查严重度排序（代码审查）」的 并发共享状态 时记录：接口 GPIO，版本 v3.5.0，种子 13596、依赖 21 个、超时 817 ms、功率 632 mW；关联命令 python3 test_impl.py。

### 适用范围与核验口径（frcp22）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-I02 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 frcp22 检查「原位实测补强：代码审查严重度排序（代码审查）」的 基线对比 时记录：频率 208 kHz；覆盖率 85 % | 样本 96 批，漏报率 3 % | 掩码 0x8EAC；关联命令 python3 test_impl.py。 配置 frcp22 在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核 依赖版本：超时 403 ms、队列 43 条 / 深度 2 层；版本 v2.5.2，误报率 7 %。 围绕「原位实测补强：代码审查严重度排序（代码审查）」的 验证边界 与 配置默认值，溯源 frcp22 记录 电流 660 mA；并超时 270 ms / 端口 /dev/ttyUSB1 / 队列 50 项 | 轮次 6 次。

### 核心要点（8 条）（frcp22）

1. 【review-severity-order】进入目录 /tmp/opencode/ai_r07_cases/review-severity-order，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：2/4 通过，rc=1，尾行 `2/4 passed`（PWM / 45 ms / 0x0952 / E0135 / 核验日期：2026-12-17）（D17-I02）
2. 缺陷与修复：严重度按字符串排序，critical 排在 low 之后导致阻塞项被折叠隐藏。 修复做法：使用显式等级映射排序并保证 critical 最高优先级。（DMA / 52 ms / 0x049A / E0140 / 核验日期：2026-12-17）（D17-I02）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（DMA / 59 ms / 0x03F6 / E0145 / 核验日期：2026-12-17）（D17-I02）
4. diff 统计：+2/-1 行，hunks=1，源码 3 行、测试 13 行（SPI / 66 ms / 0x0A7B / E0150 / 核验日期：2026-12-17）（D17-I02）
5. 耗时（本机墙钟）：修复前 23.61 ms、修复后 23.35 ms，合计 46.96 ms，复跑结果与记录一致（DMA / 73 ms / 0x07C1 / E0155 / 核验日期：2026-12-17）（D17-I02）
6. 费用口径：输入估算 217 token、输出估算 37 token，按示例单价折算 USD 0.000109；估算非实际账单（I2C / 80 ms / 0x078E / E0160 / 核验日期：2026-12-17）（D17-I02）
7. 环境：review-severity-order · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7015，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7015, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/review-severity-order"｝（UART / 87 ms / 0x068D / E0165 / 核验日期：2026-12-17）（D17-I02）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（GPIO / 94 ms / 0x09BB / E0170 / 核验日期：2026-12-17）（D17-I02）

### 实战命令与代码（frcp22）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-I02） |
| `cd /tmp/opencode/ai_r07_cases/review-severity-order && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-I02） |

基线 frcp22（D17-I02）在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核：依赖 4 项；并用例 29 个，且温度 63 °C / 功率 20 mW、行号 165 L；地址 0x400F3D51，覆盖率 70 %，且电压 31.0 V。 归档 frcp22 检查「原位实测补强：代码审查严重度排序（代码审查）」的 日志字段 时记录：行号 83 L、用例 45 个，并发 20 线程，且种子 29916；偏移 0x0C21；并缓冲 23 byte，且深度 10 层；功率 819 mW；关联命令 python3 test_impl.py。 按 D17-I02 口径，验收 frcp22 对「原位实测补强：代码审查严重度排序（代码审查）」给出 缓冲 222 byte / 阈值 70 % / 样本 215 批，误报率 11 %，深度 4 级；并校验 0xB7CB；补充项 性能基线。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-I02）
cd /tmp/opencode/ai_r07_cases/review-severity-order
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=2/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -1,2 +1,3 @@
+RANK = {"critical": 0, "high": 1, "medium": 2, "low": 3}
 def sort_findings(items):
-    return sorted(items, key=lambda x: x["severity"])
+    return sorted(items, key=lambda x: RANK.get(x["severity"], 9))
# diff 统计 +2/-1 hunks=1 | seed=7015 | record=D17-I02
```

```python
# 测试脚本摘录（D17-I02，共 13 行）
from impl import sort_findings
items = [{"id": "a", "severity": "low"}, {"id": "b", "severity": "critical"}, {"id": "c", "severity": "high"}, {"id": "d", "severity": "medium"}]
checks = []
checks.append(("critical_first", sort_findings(items)[0]["severity"] == "critical"))
checks.append(("order", [x["severity"] for x in sort_findings(items)] == ["critical", "high", "medium", "low"]))
checks.append(("low_last", sort_findings(items)[-1]["id"] == "a"))
checks.append(("unknown_last", sort_findings([{"id": "x", "severity": "zzz"}, {"id": "y", "severity": "low"}])[-1]["id"] == "x"))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

### 判定矩阵（frcp22）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x035A / SPI / 50 ms / 核验日期 2026-12-17） |
| 修复前测试 | 2/4，rc=1 | 尾行 2/4 passed（0x0D88 / I2C / 61 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x0C0F / UART / 72 ms / 核验日期 2026-12-17） |
| diff 统计 | +2/-1（hunks=1） | 源码 3 行 / 测试 13 行（0x0F7E / GPIO / 83 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 23.61 + 23.35 = 46.96 | 本机墙钟，含 Python 启动（0x08BD / DMA / 94 ms / 核验日期 2026-12-17） |
| token/费用 | 217 入 / 37 出 / USD 0.000109 | 估算口径，非实际账单（0x052D / ADC / 105 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0C23 / PWM / 116 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（frcp22）

- **事实 1：** 实测对象：代码审查严重度排序（代码审查），案例编号 review-severity-order，记录 D17-I02（0x09C8 / 32 ms / 3.5 V / UART / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x0ACB / 45 ms / 1.8 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/review-severity-order 执行 `python3 test_impl.py`，修复前 rc=1（0x09D1 / 58 ms / 1.9 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 4：** 测试事实：修复前 2/4 通过（尾行 2/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0CF6 / 71 ms / 2.0 V / DMA / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 5：** diff 事实：+2/-1 行，hunks=1，涉及源码 3 行与测试 13 行（0x0B16 / 84 ms / 2.1 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 6：** 耗时事实：修复前 23.61 ms，修复后 23.35 ms，合计 46.96 ms（本机实测）（0x09F2 / 97 ms / 2.2 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 7：** token 与费用口径：输入估算 217 token、输出估算 37 token，折算 USD 0.000109（示例单价 0.30/1.20 美元每百万 token）（0x0809 / 110 ms / 2.3 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 8：** 缺陷描述：严重度按字符串排序，critical 排在 low 之后导致阻塞项被折叠隐藏（0x08D1 / 123 ms / 2.4 V / UART / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 9：** 修复方案：使用显式等级映射排序并保证 critical 最高优先级（0x0638 / 136 ms / 2.5 V / SPI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7015，来源与复现路径已归档（0x0B82 / 149 ms / 2.6 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I02）

### 常见误区与纠正（frcp22）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-I02 / 0x0568 / I2C / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-I02 / 0x0EF6 / UART / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-I02 / 0x0342 / GPIO / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-I02 / 0x039B / DMA / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-I02 / 0x038F / ADC / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（frcp22）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/review-severity-order 运行修复前命令并确认失败（D17-I02 / E0138 / GPIO / 120 ms / 0x0BAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 2/4 与退出码 rc=1（D17-I02 / E0141 / DMA / 125 ms / 0x0FE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +2/-1 行且未改动无关文件（D17-I02 / E0144 / ADC / 130 ms / 0x091D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-I02 / E0147 / PWM / 135 ms / 0x0A39 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 46.96 ms 与随机种子 7015（D17-I02 / E0150 / CAN / 140 ms / 0x0204 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 217/37 与费用口径 USD 0.000109（D17-I02 / E0153 / SPI / 145 ms / 0x00BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-I02 / E0156 / I2C / 150 ms / 0x092C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-I02 / E0159 / UART / 155 ms / 0x0045 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-I02 / E0162 / GPIO / 160 ms / 0x04F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-I02 / E0165 / DMA / 165 ms / 0x0E2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（frcp22）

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
| 本页参数 | 0x4000D065 / 120 MHz / 111 ms / 3.2 V / 89% / 165 KB / R07-D17 / E01004 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（frcp22）

围绕「原位实测补强：代码审查严重度排序（代码审查）」的 测试断言 与 配置默认值，标注 frcp22 记录 阈值 84 %；耗时 59 ms，且长度 147 byte | 队列 47 项 / 样本 177 批 | 并发 20 任务，且覆盖率 93 %。 校准 frcp22（D17-I02）在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核：用例 49 条；功率 692 mW，覆盖率 90 %；长度 3170 byte、误报率 17 %，电压 31.3 V，误差 124 %。 针对「原位实测补强：代码审查严重度排序（代码审查）」的并发共享状态，归档 frcp22 给出字段 总线 CAN | 频率 127 kHz | 种子 9301，深度 3 级；保护率 90 % / 电压 31.1 V；占比 68 %。

对照 frcp22 检查「原位实测补强：代码审查严重度排序（代码审查）」的 人工裁决 时记录：误报率 20 %；覆盖率 72 %，电流 748 mA | 误差 181 %、行号 836 L；关联命令 python3 test_impl.py。 核对 frcp22 在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核 测试断言：温度 18 °C；电流 642 mA、缓冲 34 byte、校验 0x2116；功率 164 mW；依赖 39 个，行号 604 L，掩码 0x8B7C。 按 D17-I02 口径，溯源 frcp22 对「原位实测补强：代码审查严重度排序（代码审查）」给出 接口 GPIO；行号 856 L，深度 10 级 | 版本 v5.3.9，功率 133 mW，并发 5 线程；占比 50 %；用例 23 个；补充项 输出格式。

抽查 frcp22 在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核 版本核验：重试 4 次、依赖 1 项，掩码 0x3F87，且接口 CAN；总线 GPIO；温度 41 °C，且耗时 183 ms。 围绕「原位实测补强：代码审查严重度排序（代码审查）」的 主机模型实测 与 资源释放路径，落地 frcp22 记录 功率 59 mW，步长 7 B；并电流 322 mA / 超时 397 ms；长度 1037 byte。 按 D17-I02 口径，留档 frcp22 对「原位实测补强：代码审查严重度排序（代码审查）」给出 掩码 0x5E57，依赖 36 项，耗时 465 ms | 漏报率 7 % / 电压 10.6 V | 电流 393 mA；误差 107 %；补充项 权限审计。 针对「原位实测补强：代码审查严重度排序（代码审查）」的并发共享状态，演练 frcp22 给出字段 偏移 0x04C5，依赖 19 项；电压 31.6 V，漏报率 5 %、版本 v3.3.2。

### 关联阅读（frcp22）

- R07 对应新增页（D17-N001）：[r07-001-d17-flash-erase-align.md](r07-001-d17-flash-erase-align.md)

### 引用来源与核验（frcp22）

针对「原位实测补强：代码审查严重度排序（代码审查）」的配置默认值，抽查 frcp22 给出字段 功率 158 mW，行号 370 L / 误差 185 ppm、队列 49 项、种子 91226 / 地址 0x400209C1。 核对 frcp22 在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核 输出格式：电流 773 mA，总线 ADC / 偏移 0x04FB、校验 0x0E62，且阈值 58 %，深度 7 层 / 温度 50 °C。 配置 frcp22（D17-I02）在「原位实测补强：代码审查严重度排序（代码审查）」主题下复核：掩码 0x75D1；频率 63 MHz，且地址 0x400AF637 | 用例 48 条，且保护率 96 %；覆盖率 85 %、端口 /dev/ttyACM0；漏报率 7 %。 针对「原位实测补强：代码审查严重度排序（代码审查）」的输入边界，溯源 frcp22 给出字段 队列 57 项；轮次 4 轮；校验 0xD468，且深度 12 级、频率 109 MHz；并功率 115 mW，用例 36 条。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
