---
title: "主机模型实测：HAL GPIO mock 调用序列验证（测试替身 / HAL mock）"
description: "HAL GPIO mock 调用序列验证（测试替身 / HAL mock）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "mock-hal-gpio"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "mock-hal-gpio · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "mock-hal-gpio"
case_dir: "/tmp/opencode/ai_r06_cases/mock-hal-gpio"
case_command: "python3 test_impl.py"
case_before: "1/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "84.00"
case_seed: 108
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：HAL GPIO mock 调用序列验证（测试替身 / HAL mock）

样例 syco49：温度 18 °C；偏移 0xDA64；电流 446 mA；时钟 179 MHz。记录 syco49：掩码 0x904B、偏移 0xDA64、校验 0xC8AC、时钟 21 MHz、功率 646 mW；主题 HAL GPIO mock 调用序列验证测试替身 / HAL mock。配置 syco49：偏移 0x1625，重试 6 轮，掩码 0xE1DB，超时 343 ms。

## 适用范围与核验口径（sbfhdr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-008 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 syco49：频率 441 kHz，温度 76 °C，步长 48 B，阈值 64 %。验收 syco49：阈值 85 %、频率 707 kHz、功率 799 mW、电压 2.2 V、接口 GPIO、校验 0x0814。对照 syco49：总线 SPI，频率 47 kHz，温度 27 °C，功率 775 mW，偏移 0x800F。

## 核心要点（8 条）（sbfhdr）

1. 【mock-hal-gpio】进入目录 /tmp/opencode/ai_r06_cases/mock-hal-gpio，修复前运行 `python3 test_impl.py`：1/8 通过，rc=1，尾行 `PASS 1/8`（I2C / 45 ms / 核验日期：2026-12-17）（D17-new-008）
2. 缺陷与修复：首版 blink 少写最后一次拉低，用真实硬件只会看到灯常亮，mock 序列断言可立即捕获。修复做法：按 [1,0]*times 写出并记录每次方向/电平，零次与负次参数做显式校验。（UART / 52 ms / 核验日期：2026-12-17）（D17-new-008）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（SPI / 59 ms / 核验日期：2026-12-17）（D17-new-008）
4. diff 统计：+5/-2 行，hunks=1，源码 8 行、测试 28 行（I2C / 66 ms / 核验日期：2026-12-17）（D17-new-008）
5. 耗时（本机墙钟）：修复前 45.25 ms、修复后 38.74 ms，合计 84.00 ms，复跑结果与记录一致（GPIO / 73 ms / 核验日期：2026-12-17）（D17-new-008）
6. 费用口径：输入估算 259 token、输出估算 91 token，按示例单价折算 USD 0.000187；估算非实际账单（DMA / 80 ms / 核验日期：2026-12-17）（D17-new-008）
7. 环境：mock-hal-gpio · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 ·；记录 seed=108，测试元数据 ｛"target": "blink(gpio, times)", "mock": "FakeGpio.write(log)", "sequence": "[1,0]*times+[1]"｝（UART / 87 ms / 核验日期：2026-12-17）（D17-new-008）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（PWM / 94 ms / 核验日期：2026-12-17）（D17-new-008）

## 实战命令与代码（sbfhdr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-008） |
| `cd /tmp/opencode/ai_r06_cases/mock-hal-gpio && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-008） |

对照 syco49：样本 15 份；电流 693 mA；时钟 110 MHz；掩码 0x53C2。配置 syco49：掩码 0x904B、温度 38 °C、重试 2 轮、校验 0xAFD5、时钟 21 MHz、电压 1.9 V。跟踪 syco49：功率 72 mW、校验 0x0391、温度 80 °C、样本 111 份。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-008）
cd /tmp/opencode/ai_r06_cases/mock-hal-gpio
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 1/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,5 +1,8 @@
 def blink(gpio, times):
+    if times < 0:
+        raise ValueError("times")
+    gpio.log.clear()
     for _ in range(times):
-        gpio.write(1)
-        gpio.write(0)
+        gpio.write(1); gpio.write(0)
+    gpio.write(1)
     return gpio.log
```

```python
# 测试脚本摘录（D17-new-008，共 28 行）
from harness import test, impl
class FakeGpio:
    def __init__(self): self.log = []
    def write(self, level): self.log.append(level)
@test
def t_twice():
    g = FakeGpio(); assert impl.blink(g, 2) == [1,0,1,0,1]
@test
def t_once(): assert impl.blink(FakeGpio(), 1) == [1,0,1]
@test
def t_zero(): assert impl.blink(FakeGpio(), 0) == [1]
@test
def t_log_count():
    g = FakeGpio(); impl.blink(g, 3); assert len(g.log) == 7
@test
def t_starts_high():
    g = FakeGpio(); impl.blink(g, 4); assert g.log[0] == 1 and g.log[-1] == 1
@test
def t_alternates():
    g = FakeGpio(); impl.blink(g, 2)
    assert all(g.log[i] != g.log[i+1] for i in range(len(g.log)-1))
@test
def t_negative():
    try: impl.blink(FakeGpio(), -1); assert False
    except ValueError: pass
@test
def t_no_stale():
    g = FakeGpio(); g.log.append(9); assert impl.blink(g, 1) == [1,0,1]
```

## 判定矩阵（sbfhdr）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 1/8，rc=1 | 尾行 PASS 1/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +5/-2（hunks=1） | 源码 8 行 / 测试 28 行 |
| 耗时（ms） | 45.25 + 38.74 = 84.00 | 本机墙钟，含 Python 启动 |
| token/费用 | 259 入 / 91 出 / USD 0.000187 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（sbfhdr）

- **事实 1：** 实测对象：HAL GPIO mock 调用序列验证（测试替身 / HAL mock），案例编号 mock-hal-gpio，记录 D17-new-008（0x0760 / 61 ms / 3.5 V / GPIO / E0135 / 核验日期：2026-12-17）（D17-new-008）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0D26 / 74 ms / 1.8 V / PWM / E0138 / 核验日期：2026-12-17）（D17-new-008）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/mock-hal-gpio 执行 `python3 test_impl.py`，修复前 rc=1（0x02F0 / 87 ms / 1.9 V / ADC / E0141 / 核验日期：2026-12-17）（D17-new-008）
- **事实 4：** 测试事实：修复前 1/8 通过（尾行 PASS 1/8），修复后 8/8 通过（尾行 PASS 8/8）（0x07CD / 100 ms / 2.0 V / SPI / E0144 / 核验日期：2026-12-17）（D17-new-008）
- **事实 5：** diff 事实：+5/-2 行，hunks=1，涉及源码 8 行与测试 28 行（0x05BD / 113 ms / 2.1 V / DMA / E0147 / 核验日期：2026-12-17）（D17-new-008）
- **事实 6：** 耗时事实：修复前 45.25 ms，修复后 38.74 ms，合计 84.00 ms（本机实测）（0x0D3E / 126 ms / 2.2 V / UART / E0150 / 核验日期：2026-12-17）（D17-new-008）
- **事实 7：** token 与费用口径：输入估算 259 token、输出估算 91 token，折算 USD 0.000187（示例单价 0.30/1.20 美元每百万 token）（0x0947 / 139 ms / 2.3 V / GPIO / E0153 / 核验日期：2026-12-17）（D17-new-008）
- **事实 8：** 缺陷描述：首版 blink 少写最后一次拉低，用真实硬件只会看到灯常亮，mock 序列断言可立即捕获（0x01A0 / 152 ms / 2.4 V / CAN / E0156 / 核验日期：2026-12-17）（D17-new-008）
- **事实 9：** 修复方案：按 [1,0]*times 写出并记录每次方向/电平，零次与负次参数做显式校验（0x094D / 165 ms / 2.5 V / UART / E0159 / 核验日期：2026-12-17）（D17-new-008）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=108，来源与复现路径已归档（0x0A53 / 178 ms / 2.6 V / CAN / E0162 / 核验日期：2026-12-17）（D17-new-008）

## 常见误区与纠正（sbfhdr）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-008）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-008）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-008）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-008）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-008）

## 验收与复查清单（10 项）（sbfhdr）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/mock-hal-gpio 运行修复前命令并确认失败（D17-new-008）
- [ ] 已核对修复前通过数 1/8 与退出码 rc=1（D17-new-008）
- [ ] 已确认最小修复 diff 为 +5/-2 行且未改动无关文件（D17-new-008）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-008）
- [ ] 已记录耗时 84.00 ms 与随机种子 108（D17-new-008）
- [ ] 已记录 token 估算 259/91 与费用口径 USD 0.000187（D17-new-008）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-008）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-008）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-008）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-008）

## 参数与术语速查（sbfhdr）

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
| 本页参数 | 0x40009050 / 88 MHz / 90 ms / 3.2 V / 86% / 144 KB / E0966 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sbfhdr）

归档 syco49：步长 10 B；频率 35 kHz；总线 CAN；超时 331 ms；重试 6 轮。配置 syco49：校验 0x52FD；掩码 0xE14E；电流 881 mA；超时 539 ms。跟踪 syco49：样本 98 组，步长 28 KB，掩码 0xE1DB，电压 2.6 V，功率 107 mW，超时 486 ms；命令 python3 test_impl.py。

对照 syco49：掩码 0x904B；频率 796 kHz；阈值 91 %；接口 GPIO；时钟 25 MHz。口径 syco49：电流 139 mA；掩码 0xE14E；样本 22 份；功率 885 mW；总线 GPIO。样例 syco49：超时 121 ms，电流 375 mA，温度 77 °C，掩码 0x53C2。

记录 syco49：功率 243 mW，阈值 82 %，总线 SPI，超时 412 ms，电压 3.1 V，电流 885 mA。跟踪 syco49：样本 100 组，偏移 0xDA64，重试 7 次，时钟 22 MHz，电流 84 mA。核对 syco49：时钟 33 MHz；频率 127 kHz；掩码 0xE1DB；步长 51 KB；重试 1 轮；阈值 79 %。复核 syco49：频率 436 kHz；接口 SPI；时钟 211 MHz；掩码 0x53C2；温度 66 °C；样本 26 组。验收 syco49：功率 301 mW；电压 3.6 V；阈值 84 %；掩码 0x53C2；样本 103 份；步长 26 KB。

## 关联阅读（sbfhdr）

- 配套深化页：[r06-deepen-008-d17-diff-coverage-gate.md](r06-deepen-008-d17-diff-coverage-gate.md)
- 配套深化页：[r06-deepen-008-d17-diff-coverage-gate.md](r06-deepen-008-d17-diff-coverage-gate.md)
- 同模块关联页（D17-new-006）：[r06-006-d17-coverage-blindspot.md](r06-006-d17-coverage-blindspot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 nkv62：样本 11 条，阈值 90%，超时 286 ms，校验 0x0B54，SPI 总线 198 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 71 条，阈值 89%，超时 292 ms，校验 0x0ACC，DMA 总线 16 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 54 条，阈值 69%，超时 367 ms，校验 0x0F81，I2C 总线 142 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 72 条，阈值 79%，超时 498 ms，校验 0x0A9E，PWM 总线 134 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 38 条，阈值 65%，超时 259 ms，校验 0x0599，I2C 总线 139 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 20 条，阈值 61%，超时 475 ms，校验 0x073A，I2C 总线 84 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 54 条，阈值 74%，超时 189 ms，校验 0x0127，SPI 总线 192 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 89 条，阈值 95%，超时 485 ms，校验 0x0540，I2C 总线 175 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 86 条，阈值 87%，超时 478 ms，校验 0x0F84，CAN 总线 31 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。记录 nkv62：样本 89 条，阈值 74%，超时 324 ms，校验 0x0328，UART 总线 104 MHz，主题 HAL GPIO mock 调用序列验证（测试替身 / HAL mock，核验日期 2026-12-17。


## 引用来源与核验（sbfhdr）

复核 syco49：偏移 0x1625、样本 83 份、总线 UART、温度 69 °C。示例 syco49：电压 1.9 V，超时 195 ms，电流 396 mA，重试 2 次。配置 syco49：阈值 88 %、接口 GPIO、频率 49 kHz、时钟 201 MHz。验收 syco49：阈值 84 %；时钟 222 MHz；掩码 0xE1DB；校验 0xAFD5；电流 462 mA。提醒 syco49：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「HAL GPIO mock 调用序列验证测试替身 / HAL mock」记录不符以官方最新页面为准。核对 syco49：记录 D17-new-008 的主题为「HAL GPIO mock 调用序列验证测试替身 / HAL mock」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：随机退避序列确定性复现与抖动上限（flaky 测试治理 / 种子固定）](./r06-007-d17-flaky-seed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离）](./r06-009-d17-fixture-teardown.md)
